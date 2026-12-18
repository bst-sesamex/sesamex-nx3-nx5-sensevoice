# SenseVoice-Small · `sensevoice-s5-a1000`

Speech recognition (encoder) · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 5 of 6 (`s5`)

Parts in execution order: [`sensevoice-s1-a1000`](../../../benchmarks/a1000/sensevoice-s1-a1000/asr.md) → [`sensevoice-s2-a1000`](../../../benchmarks/a1000/sensevoice-s2-a1000/asr.md) → [`sensevoice-s3-a1000`](../../../benchmarks/a1000/sensevoice-s3-a1000/asr.md) → [`sensevoice-s4-a1000`](../../../benchmarks/a1000/sensevoice-s4-a1000/asr.md) → **`sensevoice-s5-a1000`** → [`sensevoice-s6-a1000`](../../../benchmarks/a1000/sensevoice-s6-a1000/asr.md)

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
| Latency (median) | **18.170 ms** (rounds: 18.170, 18.163, 18.171 ms, 20 inferences per round) |
| Equivalent rate | **55.04 FPS** |
| Probe latency | 18.183 ms |
| NPU memory | 49.4 MiB (weights 32.6 MiB, internal 16.7 MiB, I/O 0.1 MiB) |
| Stability | 275 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **127.324 ms / 7.85 FPS** |
| Model UID | `0xe174f4cc` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/sensevoice-s5-a1000/`, compiled from [`conversion/configs/a1000/sensevoice-s5-a1000/asr.yaml`](../../../conversion/configs/a1000/sensevoice-s5-a1000/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s5.ModelGraph.bin` | 1,432 | `b6666a2761fa8fc9fa5b55024835af4bee65384bdef7b1a703eed2356b61348a` |
| `sensevoice_s5.ModelGraph.bin.txt` | 25,122 | `ecd480cbaa46f441449426c92f264d2fc99642261de179000ccb7d6c82adbbe2` |
| `sensevoice_s5.meta` | 1,565 | `aaf6befafd7a2873567268de40d2e6073a7809371c1ecff1e396cd4db3179241` |
| `sensevoice_s5.sdag.bin` | 167,680 | `cd097c6fd5b1ca014cd41b1c081df0c9370b0f07b6b637bf2cdcb30238b2f084` |
| `weights.bin` | 34,213,760 | `4d2da8075ce61bc4900315ebc9155368d26a2ee1d08ab7187823b1be159d2fe1` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip a1000
```
