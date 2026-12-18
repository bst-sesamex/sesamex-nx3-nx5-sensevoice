# SenseVoice-Small · `sensevoice-s2-c1200`

Speech recognition (encoder) · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 2 of 6 (`s2`)

Parts in execution order: [`sensevoice-s1-c1200`](../../../benchmarks/c1200/sensevoice-s1-c1200/asr.md) → **`sensevoice-s2-c1200`** → [`sensevoice-s3-c1200`](../../../benchmarks/c1200/sensevoice-s3-c1200/asr.md) → [`sensevoice-s4-c1200`](../../../benchmarks/c1200/sensevoice-s4-c1200/asr.md) → [`sensevoice-s5-c1200`](../../../benchmarks/c1200/sensevoice-s5-c1200/asr.md) → [`sensevoice-s6-c1200`](../../../benchmarks/c1200/sensevoice-s6-c1200/asr.md)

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
| Latency (median) | **15.726 ms** (rounds: 15.726, 15.742, 15.715 ms, 20 inferences per round) |
| Equivalent rate | **63.59 FPS** |
| Probe latency | 15.711 ms |
| NPU memory | 60.3 MiB (weights 42.1 MiB, internal 18.1 MiB, I/O 0.1 MiB) |
| Stability | 318 inferences in 5.01 s, 0 failures |
| `sensevoice-small` (each package once) | **84.931 ms / 11.77 FPS** |
| Model UID | `0xf69d4a19` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/sensevoice-s2-c1200/`, compiled from [`conversion/configs/c1200/sensevoice-s2-c1200/asr.yaml`](../../../conversion/configs/c1200/sensevoice-s2-c1200/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s2.ModelGraph.bin` | 1,644 | `2ceb849b590edd50da41a361e6c3bc9229db6507df515f45a543eeb24444bcc1` |
| `sensevoice_s2.ModelGraph.bin.txt` | 28,894 | `618ade9fbb11928a90bfee0e383c95235fa87d4113667f1f2955b663a60206a2` |
| `sensevoice_s2.meta` | 1,559 | `429572282027298295d4199f6cc00e0cc0f8396e6812c3f1de67f062ff1eedce` |
| `sensevoice_s2.sdag.bin` | 164,352 | `de7938ce889fa7689b34a5bffab63232882464e3bdcf1cbac54c3fc18adec279` |
| `weights.bin` | 44,125,120 | `cfd60a36aeb27bc2067bc09c6454f3622317a8dc34a5d268d92d6c9c46891bda` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip c1200
```
