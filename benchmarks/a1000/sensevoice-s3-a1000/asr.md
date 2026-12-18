# SenseVoice-Small · `sensevoice-s3-a1000`

Speech recognition (encoder) · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 3 of 6 (`s3`)

Parts in execution order: [`sensevoice-s1-a1000`](../../../benchmarks/a1000/sensevoice-s1-a1000/asr.md) → [`sensevoice-s2-a1000`](../../../benchmarks/a1000/sensevoice-s2-a1000/asr.md) → **`sensevoice-s3-a1000`** → [`sensevoice-s4-a1000`](../../../benchmarks/a1000/sensevoice-s4-a1000/asr.md) → [`sensevoice-s5-a1000`](../../../benchmarks/a1000/sensevoice-s5-a1000/asr.md) → [`sensevoice-s6-a1000`](../../../benchmarks/a1000/sensevoice-s6-a1000/asr.md)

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
| Latency (median) | **23.582 ms** (rounds: 23.580, 23.582, 23.582 ms, 20 inferences per round) |
| Equivalent rate | **42.41 FPS** |
| Probe latency | 23.606 ms |
| NPU memory | 64.3 MiB (weights 42.4 MiB, internal 21.7 MiB, I/O 0.1 MiB) |
| Stability | 212 inferences in 5.00 s, 0 failures |
| `sensevoice-small` (each package once) | **127.324 ms / 7.85 FPS** |
| Model UID | `0xe9478934` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/sensevoice-s3-a1000/`, compiled from [`conversion/configs/a1000/sensevoice-s3-a1000/asr.yaml`](../../../conversion/configs/a1000/sensevoice-s3-a1000/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s3.ModelGraph.bin` | 1,852 | `2ef377ec736d5ccc19852aa8ce02e314bfaf01a80583cca12035c90c6934bbed` |
| `sensevoice_s3.ModelGraph.bin.txt` | 32,670 | `799ef8bd2df14e1a2f82261eb42a373ef2286d6ef2faf9c6bffdecadb886b08c` |
| `sensevoice_s3.meta` | 1,564 | `999694b75d099ad64e40b07899c6c97912b87c9b8d2c647917c6039b619ea7c7` |
| `sensevoice_s3.sdag.bin` | 217,600 | `7e26ac5958856c1e1b39342932ff7ca682d545ad1ab776d79adf08cce069cca3` |
| `weights.bin` | 44,477,888 | `ce6870b60d778595e513549ada955e3370d8bb8ed09b81177fc068c5f90c1904` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip a1000
```
