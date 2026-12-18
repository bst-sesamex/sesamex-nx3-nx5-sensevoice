# SenseVoice-Small · `sensevoice-s4-a1000`

Speech recognition (encoder) · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 4 of 6 (`s4`)

Parts in execution order: [`sensevoice-s1-a1000`](../../../benchmarks/a1000/sensevoice-s1-a1000/asr.md) → [`sensevoice-s2-a1000`](../../../benchmarks/a1000/sensevoice-s2-a1000/asr.md) → [`sensevoice-s3-a1000`](../../../benchmarks/a1000/sensevoice-s3-a1000/asr.md) → **`sensevoice-s4-a1000`** → [`sensevoice-s5-a1000`](../../../benchmarks/a1000/sensevoice-s5-a1000/asr.md) → [`sensevoice-s6-a1000`](../../../benchmarks/a1000/sensevoice-s6-a1000/asr.md)

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **23.687 ms** (rounds: 23.697, 23.687, 23.684 ms, 20 inferences per round) |
| Equivalent rate | **42.22 FPS** |
| Probe latency | 23.698 ms |
| NPU memory | 64.3 MiB (weights 42.4 MiB, internal 21.7 MiB, I/O 0.1 MiB) |
| Stability | 211 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **127.324 ms / 7.85 FPS** |
| Model UID | `0x332453e5` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/sensevoice-s4-a1000/`, compiled from [`conversion/configs/a1000/sensevoice-s4-a1000/asr.yaml`](../../../conversion/configs/a1000/sensevoice-s4-a1000/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s4.ModelGraph.bin` | 1,860 | `bfb07aaa600511f5ad88d038c6493dad35050b7f410f8eef7f92ef7116234c43` |
| `sensevoice_s4.ModelGraph.bin.txt` | 32,815 | `4a04cd4a5bfcaaebe76c706dfb32338a7da31457646ebd762485a7fe3c8f1825` |
| `sensevoice_s4.meta` | 1,575 | `ce0c90bfd324ef3c5d5675ce5ccd3314524134e5801e2874a446b79f590df136` |
| `sensevoice_s4.sdag.bin` | 218,368 | `c12f2a02fc6b1be29b1328b5b3346133dfb95a2d1373616a5714bbb06806dd6a` |
| `weights.bin` | 44,481,984 | `604d90b251703fb2305d3bc9bb626eea08adaa4aac75afb16c9b290dd1be2764` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip a1000
```
