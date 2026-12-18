# SenseVoice-Small · `sensevoice-s3-c1200`

Speech recognition (encoder) · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 3 of 6 (`s3`)

Parts in execution order: [`sensevoice-s1-c1200`](../../../benchmarks/c1200/sensevoice-s1-c1200/asr.md) → [`sensevoice-s2-c1200`](../../../benchmarks/c1200/sensevoice-s2-c1200/asr.md) → **`sensevoice-s3-c1200`** → [`sensevoice-s4-c1200`](../../../benchmarks/c1200/sensevoice-s4-c1200/asr.md) → [`sensevoice-s5-c1200`](../../../benchmarks/c1200/sensevoice-s5-c1200/asr.md) → [`sensevoice-s6-c1200`](../../../benchmarks/c1200/sensevoice-s6-c1200/asr.md)

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **15.716 ms** (rounds: 15.714, 15.716, 15.734 ms, 20 inferences per round) |
| Equivalent rate | **63.63 FPS** |
| Probe latency | 15.722 ms |
| NPU memory | 60.3 MiB (weights 42.1 MiB, internal 18.1 MiB, I/O 0.1 MiB) |
| Stability | 318 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **84.931 ms / 11.77 FPS** |
| Model UID | `0xbb8726e4` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/sensevoice-s3-c1200/`, compiled from [`conversion/configs/c1200/sensevoice-s3-c1200/asr.yaml`](../../../conversion/configs/c1200/sensevoice-s3-c1200/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s3.ModelGraph.bin` | 1,644 | `2ceb849b590edd50da41a361e6c3bc9229db6507df515f45a543eeb24444bcc1` |
| `sensevoice_s3.ModelGraph.bin.txt` | 28,894 | `618ade9fbb11928a90bfee0e383c95235fa87d4113667f1f2955b663a60206a2` |
| `sensevoice_s3.meta` | 1,561 | `814840d36a4eb4eac6a95f597928fde90c62633d836868d78df00b5c0ea32736` |
| `sensevoice_s3.sdag.bin` | 164,352 | `c22c4ed9aa52da35c80a971ed84f335bfc09c67e6e0787362a5bf9d2a0ba78a7` |
| `weights.bin` | 44,125,120 | `42f7445296b42572d5058500fd6f84b1f447fd832d916507c0f2d33f0341f410` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip c1200
```
