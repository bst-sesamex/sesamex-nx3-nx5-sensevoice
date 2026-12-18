# SenseVoice-Small · `sensevoice-s1-a1000`

Speech recognition (encoder) · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 1 of 6 (`s1`)

Parts in execution order: **`sensevoice-s1-a1000`** → [`sensevoice-s2-a1000`](../../../benchmarks/a1000/sensevoice-s2-a1000/asr.md) → [`sensevoice-s3-a1000`](../../../benchmarks/a1000/sensevoice-s3-a1000/asr.md) → [`sensevoice-s4-a1000`](../../../benchmarks/a1000/sensevoice-s4-a1000/asr.md) → [`sensevoice-s5-a1000`](../../../benchmarks/a1000/sensevoice-s5-a1000/asr.md) → [`sensevoice-s6-a1000`](../../../benchmarks/a1000/sensevoice-s6-a1000/asr.md)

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
| Latency (median) | **20.028 ms** (rounds: 20.089, 20.028, 19.971 ms, 20 inferences per round) |
| Equivalent rate | **49.93 FPS** |
| Probe latency | 20.148 ms |
| NPU memory | 54.5 MiB (weights 36.0 MiB, internal 18.4 MiB, I/O 0.2 MiB) |
| Stability | 250 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **127.324 ms / 7.85 FPS** |
| Model UID | `0x2473b6ab` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `feats` | 1x560x1x100 | INT16 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/sensevoice-s1-a1000/`, compiled from [`conversion/configs/a1000/sensevoice-s1-a1000/asr.yaml`](../../../conversion/configs/a1000/sensevoice-s1-a1000/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s1.ModelGraph.bin` | 1,572 | `de302122580a5373065050d93d8fc6da19015d0c6eea6ddb150d512888a55371` |
| `sensevoice_s1.ModelGraph.bin.txt` | 27,634 | `0b411e2355fe0a968d1b73d68823909a6c8251ff2187ffe4be92d46d2adf72eb` |
| `sensevoice_s1.meta` | 1,561 | `14c7d7b5f341e1acb1eb1b65b5b972dbda27e5f7ea56d425b29d3cb2328a2c89` |
| `sensevoice_s1.sdag.bin` | 184,320 | `26ba743268d071a80bc2485e22b0fa5402497b3b614bae1520036ab1922639ea` |
| `weights.bin` | 37,700,928 | `48f56c8f8d92caa98ace87a59465f1b3b70a0ebc223e042bbe474cfadea0316e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip a1000
```
