import json, subprocess
from pathlib import Path
import numpy as np
import onnxruntime as ort
import torch
import torch.nn as nn
import torch.nn.functional as F

WORK = Path("./work")

def lin_to_conv(w, b=None):
    conv = nn.Conv2d(w.shape[1], w.shape[0], 1, bias=(b is not None))
    conv.weight.data.copy_(w[:, :, None, None])
    if b is not None:
        conv.bias.data.copy_(b)
    return conv

class LayerNorm4D(nn.Module):
    def __init__(self, w, b):
        super().__init__()
        self.w = nn.Parameter(w.clone())
        self.b = nn.Parameter(b.clone())
        self.dim = w.shape[0]
    def forward(self, x):
        y = x.permute(0, 2, 3, 1)
        y = F.layer_norm(y, (self.dim,), self.w, self.b, 1e-5)
        return y.permute(0, 3, 1, 2)

class SANMBlock4D(nn.Module):
    def __init__(self, sd, prefix, in_size, size=512, heads=4):
        super().__init__()
        self.in_size, self.size, self.h, self.dk = in_size, size, heads, size // heads
        self.norm1 = LayerNorm4D(sd[f"{prefix}.norm1.weight"], sd[f"{prefix}.norm1.bias"])
        self.norm2 = LayerNorm4D(sd[f"{prefix}.norm2.weight"], sd[f"{prefix}.norm2.bias"])
        self.qkv = lin_to_conv(sd[f"{prefix}.self_attn.linear_q_k_v.weight"], sd[f"{prefix}.self_attn.linear_q_k_v.bias"])
        self.out = lin_to_conv(sd[f"{prefix}.self_attn.linear_out.weight"], sd[f"{prefix}.self_attn.linear_out.bias"])
        fw = sd[f"{prefix}.self_attn.fsmn_block.weight"]
        self.fsmn_mid = nn.Conv2d(size, size, (1, 7), padding=(0, 3), groups=size, bias=False)
        self.fsmn_mid.weight.data.copy_(fw[:, :, None, 2:9])
        self.fsmn_left = nn.Conv2d(size, size, (1, 3), padding=(0, 1), groups=size, bias=False)
        wl = torch.zeros(size, 1, 1, 3); wl[:, :, 0, 0:2] = fw[:, :, 0:2]
        self.fsmn_left.weight.data.copy_(wl)
        self.fsmn_right = nn.Conv2d(size, size, (1, 3), padding=(0, 1), groups=size, bias=False)
        wr = torch.zeros(size, 1, 1, 3); wr[:, :, 0, 1:3] = fw[:, :, 9:11]
        self.fsmn_right.weight.data.copy_(wr)
        self.register_buffer("z4", torch.zeros(1, size, 1, 4))
        self.w1 = lin_to_conv(sd[f"{prefix}.feed_forward.w_1.weight"], sd[f"{prefix}.feed_forward.w_1.bias"])
        self.w2 = lin_to_conv(sd[f"{prefix}.feed_forward.w_2.weight"], sd[f"{prefix}.feed_forward.w_2.bias"])

    def forward(self, x):
        T = x.shape[3]
        res = x
        h = self.norm1(x)
        q, k, v = torch.split(self.qkv(h), self.size, dim=1)
        vl = torch.cat([self.z4, v[:, :, :, :T-4]], dim=3)
        vr = torch.cat([v[:, :, :, 4:], self.z4], dim=3)
        fsmn = self.fsmn_mid(v) + self.fsmn_left(vl) + self.fsmn_right(vr) + v
        qh = q.reshape(1, self.h, self.dk, T).transpose(2, 3) * (self.dk ** -0.5)
        kh = k.reshape(1, self.h, self.dk, T)
        vh = v.reshape(1, self.h, self.dk, T)
        attn = torch.softmax(torch.matmul(qh, kh), dim=-1)
        ctx = torch.matmul(vh, attn.transpose(2, 3)).reshape(1, self.size, 1, T)
        att_out = self.out(ctx) + fsmn
        x = (res + att_out) if self.in_size == self.size else att_out
        return x + self.w2(F.relu(self.w1(self.norm2(x))))

sd = torch.load(str(WORK / "pretrained/82_sensevoice_small/SenseVoiceSmall/model.pt"), map_location="cpu")
onnx_dir = WORK / "model/SENSEVOICE_A1000/onnx"
stages = [
    ("s2", [SANMBlock4D(sd, f"encoder.encoders.{i}", 512, 512) for i in range(10, 23)]),
    ("s3", [SANMBlock4D(sd, f"encoder.encoders.{i}", 512, 512) for i in range(23, 36)]),
    ("s4", [SANMBlock4D(sd, f"encoder.encoders.{i}", 512, 512) for i in range(36, 49)] + [LayerNorm4D(sd["encoder.after_norm.weight"], sd["encoder.after_norm.bias"])]),
    ("s5", [SANMBlock4D(sd, f"encoder.tp_encoders.{i}", 512, 512) for i in range(0, 10)]),
    ("s6", [SANMBlock4D(sd, f"encoder.tp_encoders.{i}", 512, 512) for i in range(10, 20)] + [LayerNorm4D(sd["encoder.tp_norm.weight"], sd["encoder.tp_norm.bias"])]),
]
x_dummy = torch.randn(1, 512, 1, 100)
for sname, mods in stages:
    p = onnx_dir / f"sensevoice_{sname}.onnx"
    if not p.exists():
        m = nn.Sequential(*mods).eval()
        torch.onnx.export(m, x_dummy, str(p), opset_version=17, input_names=["hidden_in"], output_names=["hidden_out"], do_constant_folding=True)
        print(f"Exported {sname}: {p.stat().st_size/1e6:.1f} MB", flush=True)

def pseudo_quant(meta_path, onnx_path, in_files, out_dir):
    meta = json.loads(meta_path.read_text())
    t = meta["out_tensors"]["tensor_0"]
    ds = t["dequant_scale"]
    scale = float(ds[0] if isinstance(ds, list) else ds)
    qmin, qmax = (-32768, 32767) if "16" in str(t.get("dtype", "INT8")) else (-128, 127)
    sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    in_name = sess.get_inputs()[0].name
    out_dir.mkdir(parents=True, exist_ok=True)
    for idx, f in enumerate(in_files):
        arr = np.load(f)
        y = sess.run(None, {in_name: arr})[0]
        q = np.clip(np.floor(y / scale + 0.5), qmin, qmax) * scale
        np.save(out_dir / f"{idx:03d}.npy", q.astype(np.float32))

for chip, folder in [("A1000B0", "SENSEVOICE_A1000"), ("C1200", "SENSEVOICE_C1200")]:
    base = WORK / "model" / folder
    prev_onnx = onnx_dir / "sensevoice_s1_11blk.onnx"
    prev_calib = WORK / "model/SENSEVOICE_A1000/calib_s1"
    s1_metas = sorted((base / "output/s1").rglob("sensevoice_s1.meta"))
    assert s1_metas, f"Missing s1 meta for {chip}"
    prev_meta = s1_metas[0]
    for sname, _ in stages:
        cur_calib = base / f"calib_{sname}"
        in_files = sorted(prev_calib.glob("*.npy"))
        pseudo_quant(prev_meta, prev_onnx, in_files, cur_calib)
        cur_onnx = onnx_dir / f"sensevoice_{sname}.onnx"
        cdir = base / "conversion" / sname
        odir = base / "output" / sname
        cdir.mkdir(parents=True, exist_ok=True)
        cfg = cdir / f"{sname}.yaml"
        cfg.write_text(f"""model_path: {cur_onnx}
model_name: sensevoice_{sname}
result_dir: {odir}
device_engine: {chip}
license_free: true
logging_level: INFO
Quant:
  inputs:
  - name: hidden_in
    data_reader_method: npy_folder_data_reader
    input_data_set_path: {cur_calib}
  size_limit: 10
  accuracy_level: 1
Backend:
  net_batch_size: 1
  partition:
    partition_method: partition_greedy
  emulation:
    profiling_mode: 2
""")
        p = subprocess.run(["bash", "-lc", f"cd {cdir} && bstnnx_run --config {sname}.yaml > {sname}.log 2>&1"])
        ok = "Compiling model done!" in (cdir / f"{sname}.log").read_text(errors="ignore")
        print(f"[SenseVoice {chip}] {sname}: ok={ok} rc={p.returncode}", flush=True)
        if not ok:
            break
        prev_onnx = cur_onnx
        prev_calib = cur_calib
        prev_meta = sorted(odir.rglob(f"sensevoice_{sname}.meta"))[0]
