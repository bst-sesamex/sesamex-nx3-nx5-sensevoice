[English](./README.md) | 简体中文

# SenseVoice-Small

适用平台为 **NX-3000-D008-M** 和 **NX-5000-D016-M**。

SenseVoice-Small 语音识别：70 个 SANM block 的编码器，在 NPU 上按 6 段部署。模型由 BSTNNX 8.3.1 为这两个平台编译。本仓库提供编译后的模型包、Python 与 C++ 示例、转换配置和测试报告。

## 概述

- **任务**：语音识别（编码器）
- **论文**：https://arxiv.org/abs/2407.04051
- **上游实现**：[FunAudioLLM/SenseVoice](https://github.com/FunAudioLLM/SenseVoice)
- **工具链**：BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **板端运行时**：libbsnnrt 0.13.0
训练代码不包含在本仓库中。

### 部署说明

- 分段：`s1`（11 个 SANM block，`[1,560,1,100]` LFR 特征 → `[1,512,1,100]`），随后为 `s2` …… `s6`（其余 59 个 block，`[1,512,1,100]` → `[1,512,1,100]`）。
- 特征提取（fbank + LFR）与 CTC 解码在主机侧完成；`test_data/feats_100.npy` 为示例特征输入。

### 上游预训练权重下载

- 官方 SenseVoice-Small 预训练权重：https://huggingface.co/FunAudioLLM/SenseVoiceSmall / https://modelscope.cn/models/iic/SenseVoiceSmall （上游：https://github.com/FunAudioLLM/SenseVoice ）

## 支持的模型

| 模型 | 任务 | 输入 | 段数 | NX-3000-D008-M (次/秒) | NX-5000-D016-M (次/秒) |
|-|-|-|-:|-:|-:|
| `sensevoice-small` | 语音识别（编码器） | 1x560x1x100 | 6 | 7.85 ([1](benchmarks/a1000/sensevoice-s1-a1000/asr.md) + [2](benchmarks/a1000/sensevoice-s2-a1000/asr.md) + [3](benchmarks/a1000/sensevoice-s3-a1000/asr.md) + [4](benchmarks/a1000/sensevoice-s4-a1000/asr.md) + [5](benchmarks/a1000/sensevoice-s5-a1000/asr.md) + [6](benchmarks/a1000/sensevoice-s6-a1000/asr.md)) | 11.77 ([1](benchmarks/c1200/sensevoice-s1-c1200/asr.md) + [2](benchmarks/c1200/sensevoice-s2-c1200/asr.md) + [3](benchmarks/c1200/sensevoice-s3-c1200/asr.md) + [4](benchmarks/c1200/sensevoice-s4-c1200/asr.md) + [5](benchmarks/c1200/sensevoice-s5-c1200/asr.md) + [6](benchmarks/c1200/sensevoice-s6-c1200/asr.md)) |

每个特征块包含 100 帧，每帧 560 维。折算次数不代表每秒处理的音频时长。

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。每秒折算次数为 1000 除以时延（毫秒）。单包速率采用工具未舍入的时延换算，分段合计采用报告中各段的毫秒值。稳定性测试独立计数。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。 [测试方法](./evaluator/README_cn.md)

## 模型包

| 平台 | 模型 | 包目录（按执行顺序） | 大小 | 编译配置 | 测试报告 |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `sensevoice-small` | `sensevoice-s1-a1000` → `sensevoice-s2-a1000` → `sensevoice-s3-a1000` → `sensevoice-s4-a1000` → `sensevoice-s5-a1000` → `sensevoice-s6-a1000` | 229.8 MiB | [1](conversion/configs/a1000/sensevoice-s1-a1000/asr.yaml) [2](conversion/configs/a1000/sensevoice-s2-a1000/asr.yaml) [3](conversion/configs/a1000/sensevoice-s3-a1000/asr.yaml) [4](conversion/configs/a1000/sensevoice-s4-a1000/asr.yaml) [5](conversion/configs/a1000/sensevoice-s5-a1000/asr.yaml) [6](conversion/configs/a1000/sensevoice-s6-a1000/asr.yaml) | [1](benchmarks/a1000/sensevoice-s1-a1000/asr.md) [2](benchmarks/a1000/sensevoice-s2-a1000/asr.md) [3](benchmarks/a1000/sensevoice-s3-a1000/asr.md) [4](benchmarks/a1000/sensevoice-s4-a1000/asr.md) [5](benchmarks/a1000/sensevoice-s5-a1000/asr.md) [6](benchmarks/a1000/sensevoice-s6-a1000/asr.md) |
| NX-5000-D016-M | `sensevoice-small` | `sensevoice-s1-c1200` → `sensevoice-s2-c1200` → `sensevoice-s3-c1200` → `sensevoice-s4-c1200` → `sensevoice-s5-c1200` → `sensevoice-s6-c1200` | 227.7 MiB | [1](conversion/configs/c1200/sensevoice-s1-c1200/asr.yaml) [2](conversion/configs/c1200/sensevoice-s2-c1200/asr.yaml) [3](conversion/configs/c1200/sensevoice-s3-c1200/asr.yaml) [4](conversion/configs/c1200/sensevoice-s4-c1200/asr.yaml) [5](conversion/configs/c1200/sensevoice-s5-c1200/asr.yaml) [6](conversion/configs/c1200/sensevoice-s6-c1200/asr.yaml) | [1](benchmarks/c1200/sensevoice-s1-c1200/asr.md) [2](benchmarks/c1200/sensevoice-s2-c1200/asr.md) [3](benchmarks/c1200/sensevoice-s3-c1200/asr.md) [4](benchmarks/c1200/sensevoice-s4-c1200/asr.md) [5](benchmarks/c1200/sensevoice-s5-c1200/asr.md) [6](benchmarks/c1200/sensevoice-s6-c1200/asr.md) |

模型包在本仓库 `model/<芯片>/<包目录>/` 下，克隆后可直接在板端使用。执行 `sh tools/verify.sh --chip <芯片> <模型>` 按 `manifest.yaml` 校验每个文件的 SHA256。

## 目录结构

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT 许可
├── manifest.yaml                          # 模型索引与逐文件 SHA256
├── model/<chip>/<package>/                # 编译后的模型包
├── conversion/                            # 导出脚本与编译配置
├── benchmarks/<chip>/<package>/<task>.md  # 逐包测试报告
├── runtime/{common,cpp,python}/           # Python 与 C++ 示例、公共头文件
├── evaluator/                             # 性能与精度评测说明
├── test_data/                             # 示例输入与参考输出
├── tools/                                 # zoo.py、校验 / 运行 / 测速脚本、bsnn_bench
```

## 快速开始

板端需要：libbsnnrt 0.13.0 与 PyBSNN，Python 3 及 numpy、opencv-python、PyYAML，C++ 示例需要 g++ / CMake。

在板端执行 `python3 -c "import pybsnn"` 检查依赖。若未安装，请从目标板系统镜像配套的 SDK 发布包获取匹配 Python ABI 和 libbsnnrt 的 wheel，复制到板端后执行以下命令。仓库不含 wheel。

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# 板端，在仓库根目录执行（在 NX-3000-D008-M 平台上使用 --chip a1000）
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 sensevoice-small
sh tools/run.sh sensevoice-small --chip c1200
sh tools/benchmark.sh sensevoice-small --chip c1200

# Python 示例（PyBSNN）
(cd runtime/python && python3 pybsnn_demo.py)

# C++ 示例（板端原生编译）
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

自行转换与编译模型见 [conversion/README_cn.md](./conversion/README_cn.md)。

## 许可

本仓库的代码与文档采用 MIT 许可，见 [LICENSE](./LICENSE)。

模型源自下列第三方项目与数据集，使用、再分发编译后的模型时须同时遵守其许可：

| 组件 | 来源 | 许可 |
|-|-|-|
| 模型代码 | [FunAudioLLM/SenseVoice](https://github.com/FunAudioLLM/SenseVoice) | MIT |
| 模型权重 | [FunASR Model Open Source License Agreement v1.1](https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE) | FunASR model license |
