# SenseVoice-Small · `sensevoice-s4-c1200`

Speech recognition (encoder) · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `sensevoice-small` · part 4 of 6 (`s4`)

Parts in execution order: [`sensevoice-s1-c1200`](../../../benchmarks/c1200/sensevoice-s1-c1200/asr.md) → [`sensevoice-s2-c1200`](../../../benchmarks/c1200/sensevoice-s2-c1200/asr.md) → [`sensevoice-s3-c1200`](../../../benchmarks/c1200/sensevoice-s3-c1200/asr.md) → **`sensevoice-s4-c1200`** → [`sensevoice-s5-c1200`](../../../benchmarks/c1200/sensevoice-s5-c1200/asr.md) → [`sensevoice-s6-c1200`](../../../benchmarks/c1200/sensevoice-s6-c1200/asr.md)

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
| Latency (median) | **15.838 ms** (rounds: 15.838, 15.823, 15.839 ms, 20 inferences per round) |
| Equivalent rate | **63.14 FPS** |
| Probe latency | 15.791 ms |
| NPU memory | 60.4 MiB (weights 42.1 MiB, internal 18.1 MiB, I/O 0.1 MiB) |
| Stability | 316 inferences in 5.00 s, 0 failures |
| `sensevoice-small` (each package once) | **84.931 ms / 11.77 FPS** |
| Model UID | `0x29ee18f2` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `hidden_in` | 1x512x1x100 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/sensevoice-s4-c1200/`, compiled from [`conversion/configs/c1200/sensevoice-s4-c1200/asr.yaml`](../../../conversion/configs/c1200/sensevoice-s4-c1200/asr.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `sensevoice_s4.ModelGraph.bin` | 1,652 | `74a599cc9f6a5c8da53689e2b407ed46cb1d072b10dcc081a4094b65e7c04235` |
| `sensevoice_s4.ModelGraph.bin.txt` | 29,039 | `8c9a3a8cad4e0ba18e299a88855fb0db1081a606105a797649829b85f3976d25` |
| `sensevoice_s4.meta` | 1,572 | `d557682baa376184ed4173e5a072fd1cf912059f66122533e319c5ba87bc1428` |
| `sensevoice_s4.sdag.bin` | 165,120 | `f221aaa5971f1bc5d9cdc44b3549754a9f313dbeb08f42624c039db2cc0b0bc5` |
| `weights.bin` | 44,129,216 | `26140f1e8f5b3353417b3671f2bf5ba89e90cff83eb5e879c8e796c2bafebfee` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip c1200
```
