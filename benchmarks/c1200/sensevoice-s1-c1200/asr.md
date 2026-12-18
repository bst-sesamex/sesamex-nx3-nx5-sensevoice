# SenseVoice-Small · `sensevoice-s1-c1200`

Speech recognition (encoder) · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 1 of 6 (`s1`)

Parts in execution order: **`sensevoice-s1-c1200`** → [`sensevoice-s2-c1200`](../../../benchmarks/c1200/sensevoice-s2-c1200/asr.md) → [`sensevoice-s3-c1200`](../../../benchmarks/c1200/sensevoice-s3-c1200/asr.md) → [`sensevoice-s4-c1200`](../../../benchmarks/c1200/sensevoice-s4-c1200/asr.md) → [`sensevoice-s5-c1200`](../../../benchmarks/c1200/sensevoice-s5-c1200/asr.md) → [`sensevoice-s6-c1200`](../../../benchmarks/c1200/sensevoice-s6-c1200/asr.md)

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
| Latency (median) | **13.327 ms** (rounds: 13.338, 13.322, 13.327 ms, 50 inferences per round) |
| Equivalent rate | **75.04 FPS** |
| Probe latency | 13.300 ms |
| NPU memory | 51.2 MiB (weights 35.7 MiB, internal 15.3 MiB, I/O 0.2 MiB) |
| Stability | 375 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **84.931 ms / 11.77 FPS** |
| Model UID | `0x4f556880` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `feats` | 1x560x1x100 | INT16 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/sensevoice-s1-c1200/`, compiled from [`conversion/configs/c1200/sensevoice-s1-c1200/asr.yaml`](../../../conversion/configs/c1200/sensevoice-s1-c1200/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s1.ModelGraph.bin` | 1,396 | `0aa011c80d0c0d2514d49efa0e8bd62cfdd7c54b076d73531cb5869d1a8496a6` |
| `sensevoice_s1.ModelGraph.bin.txt` | 24,438 | `67f13f43928073a2d23db45b0b0cbc2fcf286f731793d611e3b95c14bb2cad5d` |
| `sensevoice_s1.meta` | 1,559 | `730bdeefb0ba203f939595bcd853ee629768cbff44a43c973d2301b01c13d9e3` |
| `sensevoice_s1.sdag.bin` | 139,264 | `189ec6cf08351ea378d103a6adaff4bce9653f4775038711a6f6f43c51cea7a6` |
| `weights.bin` | 37,402,688 | `6dfe1be5a36e7ff0ecd7587b6618ca3690063ec1593ca5a1c6faeec617c2e773` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip c1200
```
