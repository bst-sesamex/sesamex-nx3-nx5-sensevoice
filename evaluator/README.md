English | [简体中文](./README_cn.md)

# SenseVoice-Small evaluation

This document describes how the performance and accuracy figures of this repository are produced.

## Prerequisites

- Board: NX-3000-D008-M or NX-5000-D016-M with libbsnnrt 0.13.0 and PyBSNN.
- Model packages under `model/<chip>/` checked with `sh tools/verify.sh --chip <chip>`.

## NPU inference benchmark

2026-12-18 · libbsnnrt 0.13.0 · firmware master-v8.0.0 · automatic engine selection.

| Board | System | Kernel | bstnpu driver |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

One encoder block contains 100 frames of 560 features each. Feature extraction, LFR and CTC decoding are excluded. The rate applies to this unit of work. Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. The equivalent rate is 1000 divided by latency in milliseconds. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput.

An independent two-call probe sets N to 50 below 15 ms, 20 from 15 to under 80 ms, 8 from 80 to under 300 ms, or 3 at 300 ms and above. Single-package rates use unrounded latency. Split estimates add the reported millisecond values. A separate stability test runs for at least five seconds and counts calls by completion status. Numbered links lead to the reports. Timing does not verify accuracy.

| Model | Packages | NX-3000-D008-M (ms / calls/s) | NX-5000-D016-M (ms / calls/s) |
|---|---:|---:|---:|
| `sensevoice-small` | 6 | 127.324 / 7.85 ([1](../benchmarks/a1000/sensevoice-s1-a1000/asr.md) [2](../benchmarks/a1000/sensevoice-s2-a1000/asr.md) [3](../benchmarks/a1000/sensevoice-s3-a1000/asr.md) [4](../benchmarks/a1000/sensevoice-s4-a1000/asr.md) [5](../benchmarks/a1000/sensevoice-s5-a1000/asr.md) [6](../benchmarks/a1000/sensevoice-s6-a1000/asr.md)) | 84.931 / 11.77 ([1](../benchmarks/c1200/sensevoice-s1-c1200/asr.md) [2](../benchmarks/c1200/sensevoice-s2-c1200/asr.md) [3](../benchmarks/c1200/sensevoice-s3-c1200/asr.md) [4](../benchmarks/c1200/sensevoice-s4-c1200/asr.md) [5](../benchmarks/c1200/sensevoice-s5-c1200/asr.md) [6](../benchmarks/c1200/sensevoice-s6-c1200/asr.md)) |

### Reproduce on the board

Install g++ with C++17 support and the libbsnnrt and libbsrpc development files on the board. Start Bash at the repository root and select the target platform.

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" sensevoice-small
sh tools/benchmark.sh sensevoice-small --chip "$CHIP"
```
