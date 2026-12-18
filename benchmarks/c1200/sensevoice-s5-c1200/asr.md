# SenseVoice-Small · `sensevoice-s5-c1200`

Speech recognition (encoder) · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 5 of 6 (`s5`)

Parts in execution order: [`sensevoice-s1-c1200`](../../../benchmarks/c1200/sensevoice-s1-c1200/asr.md) → [`sensevoice-s2-c1200`](../../../benchmarks/c1200/sensevoice-s2-c1200/asr.md) → [`sensevoice-s3-c1200`](../../../benchmarks/c1200/sensevoice-s3-c1200/asr.md) → [`sensevoice-s4-c1200`](../../../benchmarks/c1200/sensevoice-s4-c1200/asr.md) → **`sensevoice-s5-c1200`** → [`sensevoice-s6-c1200`](../../../benchmarks/c1200/sensevoice-s6-c1200/asr.md)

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
| Latency (median) | **12.116 ms** (rounds: 12.118, 12.111, 12.116 ms, 50 inferences per round) |
| Equivalent rate | **82.54 FPS** |
| Probe latency | 12.075 ms |
| NPU memory | 46.4 MiB (weights 32.4 MiB, internal 13.9 MiB, I/O 0.1 MiB) |
| Stability | 413 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **84.931 ms / 11.77 FPS** |
| Model UID | `0x5281eea4` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/sensevoice-s5-c1200/`, compiled from [`conversion/configs/c1200/sensevoice-s5-c1200/asr.yaml`](../../../conversion/configs/c1200/sensevoice-s5-c1200/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s5.ModelGraph.bin` | 1,272 | `7a49cca2a69ee41daf75f1db5bef4e020d20714310ba86022442c6695e2d6a21` |
| `sensevoice_s5.ModelGraph.bin.txt` | 22,216 | `642977b5ca9978a8c67116f9b601cc3a396628e8af26a371b0be5269747fe21d` |
| `sensevoice_s5.meta` | 1,562 | `455c1b8d3167896c2e2ea7bcf84fbe598c958c88435fa890ce0073c03dd782ac` |
| `sensevoice_s5.sdag.bin` | 126,720 | `5be66d90d35f2bc9e807db02bbf547153e5c103714d236ef4072d346f772ddc6` |
| `weights.bin` | 33,942,400 | `95ec4f22de34471ce6b4c3cefcdb97d420081e33feb92505946ce598b64149ae` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip c1200
```
