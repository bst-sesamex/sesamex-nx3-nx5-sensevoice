#!/usr/bin/env python3
"""PyBSNN demo for SenseVoice-Small Stage-1 (11 SANM blocks) on BST A1000."""
import argparse
import sys
import time
from pathlib import Path
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime/common"))
from pybsnn_paths import resolve_model_dir  # noqa: E402
try:
    from pybsnn import BSNNLite as _BSNN  # noqa: E402
    _USE_LITE = True
except ImportError:
    from pybsnn import BSNNModel as _BSNN  # noqa: E402
    _USE_LITE = False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--model",
        default=None,
        help="Path to compiled BSNN model directory",
    )
    ap.add_argument(
        "--input",
        default=str(Path(__file__).resolve().parents[2] / "test_data/feats_100.npy"),
        help="Path to float32 LFR input npy [1, 560, 1, 100]",
    )
    ap.add_argument("--out", default="sensevoice_s1_out.npy", help="Output hidden npy path")
    args = ap.parse_args()

    model_dir = args.model or resolve_model_dir(str(BASE_DIR), "sensevoice-s1")
    x = np.load(args.input).astype(np.float32)
    m = _BSNN(model_dir)
    if _USE_LITE:
        x_u8 = np.ascontiguousarray(np.clip(np.round(x), -128, 127).astype(np.int8).view(np.uint8))
        _ = m.inference([x_u8])
        t0 = time.perf_counter()
        out = m.inference([x_u8])[0]
        print(f"-> bsnn model inference time : {(time.perf_counter() - t0) * 1000.0:.3f} ms")
    else:
        t0 = time.perf_counter()
        out = m.infer([x])[0]
        print(f"-> bsnn model inference time : {(time.perf_counter() - t0) * 1000.0:.3f} ms")
    np.save(args.out, out)
    print(f"Saved {args.out}: shape={out.shape}, min={out.min():.4f}, max={out.max():.4f}")


if __name__ == "__main__":
    main()
