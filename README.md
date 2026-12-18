English | [简体中文](./README_cn.md)

# SenseVoice-Small

Target platforms are NX-3 (Kalos board, A1000 chip) and NX-5 (Aura board, C1200 chip).

Speech recognition with SenseVoice-Small: the 70-block SANM encoder compiled as six NPU parts. The models are compiled with BSTNNX 8.3.1 for Black Sesame NX-3 (A1000) and NX-5 (C1200); this repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Speech recognition (encoder)
- **Paper**: https://arxiv.org/abs/2407.04051
- **Upstream**: [FunAudioLLM/SenseVoice](https://github.com/FunAudioLLM/SenseVoice)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Parts: `s1` (11 SANM blocks, `[1,560,1,100]` LFR features → `[1,512,1,100]`) followed by `s2` ... `s6` (remaining 59 blocks, `[1,512,1,100]` → `[1,512,1,100]`).
- Feature extraction (fbank + LFR) and CTC decoding run on the host; `test_data/feats_100.npy` is a sample feature input.

### Upstream pretrained weights

- Official SenseVoice-Small weights: https://huggingface.co/FunAudioLLM/SenseVoiceSmall / https://modelscope.cn/models/iic/SenseVoiceSmall (upstream: https://github.com/FunAudioLLM/SenseVoice)

## Supported models

| Model | Task | Input | Parts | NX-3 (A1000) equivalent calls/s | NX-5 (C1200) equivalent calls/s |
|-|-|-|-:|-:|-:|
| `sensevoice-small` | Speech recognition (encoder) | 1x560x1x100 | 6 | 7.85 ([1](benchmarks/a1000/sensevoice-s1-a1000/asr.md) + [2](benchmarks/a1000/sensevoice-s2-a1000/asr.md) + [3](benchmarks/a1000/sensevoice-s3-a1000/asr.md) + [4](benchmarks/a1000/sensevoice-s4-a1000/asr.md) + [5](benchmarks/a1000/sensevoice-s5-a1000/asr.md) + [6](benchmarks/a1000/sensevoice-s6-a1000/asr.md)) | 11.77 ([1](benchmarks/c1200/sensevoice-s1-c1200/asr.md) + [2](benchmarks/c1200/sensevoice-s2-c1200/asr.md) + [3](benchmarks/c1200/sensevoice-s3-c1200/asr.md) + [4](benchmarks/c1200/sensevoice-s4-c1200/asr.md) + [5](benchmarks/c1200/sensevoice-s5-c1200/asr.md) + [6](benchmarks/c1200/sensevoice-s6-c1200/asr.md)) |

Each encoder block contains 100 frames with 560 features per frame. This rate does not measure audio seconds processed per second.

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. The equivalent rate is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput. [Method](./evaluator/README.md)

## Model packages

| Chip | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| A1000 | `sensevoice-small` | `sensevoice-s1-a1000` → `sensevoice-s2-a1000` → `sensevoice-s3-a1000` → `sensevoice-s4-a1000` → `sensevoice-s5-a1000` → `sensevoice-s6-a1000` | 229.8 MiB | [1](conversion/configs/a1000/sensevoice-s1-a1000/asr.yaml) [2](conversion/configs/a1000/sensevoice-s2-a1000/asr.yaml) [3](conversion/configs/a1000/sensevoice-s3-a1000/asr.yaml) [4](conversion/configs/a1000/sensevoice-s4-a1000/asr.yaml) [5](conversion/configs/a1000/sensevoice-s5-a1000/asr.yaml) [6](conversion/configs/a1000/sensevoice-s6-a1000/asr.yaml) | [1](benchmarks/a1000/sensevoice-s1-a1000/asr.md) [2](benchmarks/a1000/sensevoice-s2-a1000/asr.md) [3](benchmarks/a1000/sensevoice-s3-a1000/asr.md) [4](benchmarks/a1000/sensevoice-s4-a1000/asr.md) [5](benchmarks/a1000/sensevoice-s5-a1000/asr.md) [6](benchmarks/a1000/sensevoice-s6-a1000/asr.md) |
| C1200 | `sensevoice-small` | `sensevoice-s1-c1200` → `sensevoice-s2-c1200` → `sensevoice-s3-c1200` → `sensevoice-s4-c1200` → `sensevoice-s5-c1200` → `sensevoice-s6-c1200` | 227.7 MiB | [1](conversion/configs/c1200/sensevoice-s1-c1200/asr.yaml) [2](conversion/configs/c1200/sensevoice-s2-c1200/asr.yaml) [3](conversion/configs/c1200/sensevoice-s3-c1200/asr.yaml) [4](conversion/configs/c1200/sensevoice-s4-c1200/asr.yaml) [5](conversion/configs/c1200/sensevoice-s5-c1200/asr.yaml) [6](conversion/configs/c1200/sensevoice-s6-c1200/asr.yaml) | [1](benchmarks/c1200/sensevoice-s1-c1200/asr.md) [2](benchmarks/c1200/sensevoice-s2-c1200/asr.md) [3](benchmarks/c1200/sensevoice-s3-c1200/asr.md) [4](benchmarks/c1200/sensevoice-s4-c1200/asr.md) [5](benchmarks/c1200/sensevoice-s5-c1200/asr.md) [6](benchmarks/c1200/sensevoice-s6-c1200/asr.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/run.sh sensevoice-small --chip c1200
sh tools/benchmark.sh sensevoice-small --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code | [FunAudioLLM/SenseVoice](https://github.com/FunAudioLLM/SenseVoice) | MIT |
| Model weights | [FunASR Model Open Source License Agreement v1.1](https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE) | FunASR model license |
