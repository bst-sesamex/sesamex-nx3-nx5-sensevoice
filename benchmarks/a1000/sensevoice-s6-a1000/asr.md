# SenseVoice-Small · `sensevoice-s6-a1000`

Speech recognition (encoder) · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 6 of 6 (`s6`)

Parts in execution order: [`sensevoice-s1-a1000`](../../../benchmarks/a1000/sensevoice-s1-a1000/asr.md) → [`sensevoice-s2-a1000`](../../../benchmarks/a1000/sensevoice-s2-a1000/asr.md) → [`sensevoice-s3-a1000`](../../../benchmarks/a1000/sensevoice-s3-a1000/asr.md) → [`sensevoice-s4-a1000`](../../../benchmarks/a1000/sensevoice-s4-a1000/asr.md) → [`sensevoice-s5-a1000`](../../../benchmarks/a1000/sensevoice-s5-a1000/asr.md) → **`sensevoice-s6-a1000`**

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
| Latency (median) | **18.279 ms** (rounds: 18.279, 18.294, 18.273 ms, 20 inferences per round) |
| Equivalent rate | **54.71 FPS** |
| Probe latency | 18.285 ms |
| NPU memory | 49.5 MiB (weights 32.6 MiB, internal 16.7 MiB, I/O 0.1 MiB) |
| Stability | 274 inferences in 5.02 s, 0 failures |
| `sensevoice-small` (each package once) | **127.324 ms / 7.85 FPS** |
| Model UID | `0x6c0fc7a5` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/sensevoice-s6-a1000/`, compiled from [`conversion/configs/a1000/sensevoice-s6-a1000/asr.yaml`](../../../conversion/configs/a1000/sensevoice-s6-a1000/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s6.ModelGraph.bin` | 1,440 | `73f83680eccefc343eecb911a8a0440f946b3b6c72ab16159739a17b0547757e` |
| `sensevoice_s6.ModelGraph.bin.txt` | 25,267 | `1bb971ca4e68c5d9244c9144a661498c9cd9ea38bdf9b9c9be4c6e21548a288b` |
| `sensevoice_s6.meta` | 1,576 | `b3c0ddf71cacd30804396084de6bf090d881fd643526c055ced99eee3c6a6580` |
| `sensevoice_s6.sdag.bin` | 168,448 | `e5a638c8c8296e757811dc59a63c959dc8250a97ceb02f3ccd04fd6602ca8fc5` |
| `weights.bin` | 34,217,856 | `6f44c41c0b53f6c25b4aff159ddfee11cedaf1ec96567fe185b1bd4e1331d36e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip a1000
```
