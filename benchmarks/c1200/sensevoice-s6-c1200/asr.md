# SenseVoice-Small · `sensevoice-s6-c1200`

Speech recognition (encoder) · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 6 of 6 (`s6`)

Parts in execution order: [`sensevoice-s1-c1200`](../../../benchmarks/c1200/sensevoice-s1-c1200/asr.md) → [`sensevoice-s2-c1200`](../../../benchmarks/c1200/sensevoice-s2-c1200/asr.md) → [`sensevoice-s3-c1200`](../../../benchmarks/c1200/sensevoice-s3-c1200/asr.md) → [`sensevoice-s4-c1200`](../../../benchmarks/c1200/sensevoice-s4-c1200/asr.md) → [`sensevoice-s5-c1200`](../../../benchmarks/c1200/sensevoice-s5-c1200/asr.md) → **`sensevoice-s6-c1200`**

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
| Latency (median) | **12.208 ms** (rounds: 12.208, 12.207, 12.218 ms, 50 inferences per round) |
| Equivalent rate | **81.91 FPS** |
| Probe latency | 12.191 ms |
| NPU memory | 46.5 MiB (weights 32.4 MiB, internal 13.9 MiB, I/O 0.1 MiB) |
| Stability | 409 inferences in 5.00 s, 0 failures |
| `sensevoice-small` (each package once) | **84.931 ms / 11.77 FPS** |
| Model UID | `0xeddf5f55` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/sensevoice-s6-c1200/`, compiled from [`conversion/configs/c1200/sensevoice-s6-c1200/asr.yaml`](../../../conversion/configs/c1200/sensevoice-s6-c1200/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s6.ModelGraph.bin` | 1,280 | `31562b1a8466d294cdd1ddcf125bd68a6905c4e66fdc623a88ecba567772a42e` |
| `sensevoice_s6.ModelGraph.bin.txt` | 22,361 | `926275292e649d38f23bb3a02fdd27273a4bc16cccfef1753d78d7214c66f55e` |
| `sensevoice_s6.meta` | 1,573 | `8b2c58fdef693f7969e1ef24da98d2bae68a39be411904ca6a0eff4be0cd0659` |
| `sensevoice_s6.sdag.bin` | 127,488 | `5f029d44fbbe07644522122ffe5f2c172b5a59e025c85b99889a23e6ec0f2aba` |
| `weights.bin` | 33,946,496 | `2d2cd0140f75a0bbc90aa2e69c972efda36f4656b261fcd1317a2834b81ce09e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip c1200
```
