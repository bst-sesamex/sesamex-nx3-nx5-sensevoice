"""Export 4D NCHW-native SenseVoice-Small SANM blocks from model.pt for BST A1000B0 (BSTNNX 8.3.1).
Rewrites:
- Linear(C_in, C_out) -> Conv2d(C_in, C_out, 1x1) on [1, C, 1, T]
- 1D depthwise FSMN (1x11) -> Concat(zeros, v, zeros) + Conv2d(1x7, pad=(0,3)) + Conv2d(1x3, pad=(0,1)) x2 (zero Pad op)
"""
import argparse
from pathlib import Path
import torch
import torch.nn as nn
import torch.nn.functional as F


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
        self.in_size = in_size
        self.size = size
        self.h = heads
        self.dk = size // heads
        self.norm1 = LayerNorm4D(sd[f"{prefix}.norm1.weight"], sd[f"{prefix}.norm1.bias"])
        self.norm2 = LayerNorm4D(sd[f"{prefix}.norm2.weight"], sd[f"{prefix}.norm2.bias"])
        self.qkv = lin_to_conv(sd[f"{prefix}.self_attn.linear_q_k_v.weight"], sd[f"{prefix}.self_attn.linear_q_k_v.bias"])
        self.out = lin_to_conv(sd[f"{prefix}.self_attn.linear_out.weight"], sd[f"{prefix}.self_attn.linear_out.bias"])
        fw = sd[f"{prefix}.self_attn.fsmn_block.weight"]
        self.fsmn_mid = nn.Conv2d(size, size, (1, 7), padding=(0, 3), groups=size, bias=False)
        self.fsmn_mid.weight.data.copy_(fw[:, :, None, 2:9])
        self.fsmn_left = nn.Conv2d(size, size, (1, 3), padding=(0, 1), groups=size, bias=False)
        wl = torch.zeros(size, 1, 1, 3)
        wl[:, :, 0, 0:2] = fw[:, :, 0:2]
        self.fsmn_left.weight.data.copy_(wl)
        self.fsmn_right = nn.Conv2d(size, size, (1, 3), padding=(0, 1), groups=size, bias=False)
        wr = torch.zeros(size, 1, 1, 3)
        wr[:, :, 0, 1:3] = fw[:, :, 9:11]
        self.fsmn_right.weight.data.copy_(wr)
        self.register_buffer("z4", torch.zeros(1, size, 1, 4))
        self.w1 = lin_to_conv(sd[f"{prefix}.feed_forward.w_1.weight"], sd[f"{prefix}.feed_forward.w_1.bias"])
        self.w2 = lin_to_conv(sd[f"{prefix}.feed_forward.w_2.weight"], sd[f"{prefix}.feed_forward.w_2.bias"])

    def forward(self, x):
        T = x.shape[3]
        res = x
        h = self.norm1(x)
        qkv = self.qkv(h)
        q, k, v = torch.split(qkv, self.size, dim=1)
        vl = torch.cat([self.z4, v[:, :, :, : T - 4]], dim=3)
        vr = torch.cat([v[:, :, :, 4:], self.z4], dim=3)
        fsmn = self.fsmn_mid(v) + self.fsmn_left(vl) + self.fsmn_right(vr) + v
        qh = q.reshape(1, self.h, self.dk, T).transpose(2, 3) * (self.dk ** -0.5)
        kh = k.reshape(1, self.h, self.dk, T)
        vh = v.reshape(1, self.h, self.dk, T)
        attn = torch.softmax(torch.matmul(qh, kh), dim=-1)
        ctx = torch.matmul(vh, attn.transpose(2, 3)).reshape(1, self.size, 1, T)
        att_out = self.out(ctx) + fsmn
        x = (res + att_out) if self.in_size == self.size else att_out
        x = x + self.w2(F.relu(self.w1(self.norm2(x))))
        return x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pt", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--len", type=int, default=100)
    args = ap.parse_args()

    sd = torch.load(str(args.pt), map_location="cpu")
    blocks_s1 = nn.Sequential(
        SANMBlock4D(sd, "encoder.encoders0.0", 560, 512),
        *[SANMBlock4D(sd, f"encoder.encoders.{i}", 512, 512) for i in range(10)],
    ).eval()
    x = torch.randn(1, 560, 1, args.len)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(blocks_s1, x, str(args.out), opset_version=17, input_names=["feats"], output_names=["hidden"], do_constant_folding=True)


if __name__ == "__main__":
    main()
