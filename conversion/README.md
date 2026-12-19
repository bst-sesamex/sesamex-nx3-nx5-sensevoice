English | [简体中文](./README_cn.md)

# SenseVoice-Small model conversion

The packages under `model/` are compiled from the configs in `configs/` with the BSTNNX 8.3.1 toolchain (`bstnnx_run`, compiler version `8.3.1-de1720ad`). Training code is not part of this repository.

## Upstream pretrained weights

- Official SenseVoice-Small weights: https://huggingface.co/FunAudioLLM/SenseVoiceSmall / https://modelscope.cn/models/iic/SenseVoiceSmall (upstream: https://github.com/FunAudioLLM/SenseVoice)

## Steps

1. **Float model.** The float ONNX used for every released package is included under `assets/` and referenced by `model_path` in its config. The scripts below export it again from the upstream checkpoint if needed.
2. **Calibration data.** Calibration data is not included. Place the calibration data in the directory specified by `input_data_set_path` (column *Calibration input* below): images for `image_folder_data_reader`, `.npy` files for `npy_folder_data_reader`. Configs marked *random* use `random_data_reader` and need no data. For split models, the calibration data of a later part is the quantized output of the previous part on the same inputs.
3. **Compile**　Run the following commands from the repository root on a host with BSTNNX 8.3.1.

```bash
cd conversion
bstnnx_run --config configs/a1000/sensevoice-s1-a1000/asr.yaml
bstnnx_run --config configs/a1000/sensevoice-s2-a1000/asr.yaml
```

4. **Verify the output**　Test the new package in a separate directory. Keep the distributed files and checksums intact. When publishing a new version, update the packages, configs, checksum records and test reports together.

Paths in the scripts and configs are relative to `conversion/`; the export scripts expect the upstream code, checkpoints and intermediate files under `./work/`. Adjust them to your environment.

## Scripts

- [`export_sensevoice_4d.py`](./export_sensevoice_4d.py): Export 4D NCHW-native SenseVoice-Small SANM blocks from model.pt for SesameX NX-3000-D008-M (BSTNNX 8.3.1).
- [`run_sensevoice_full.py`](./run_sensevoice_full.py): Export SenseVoice-Small encoder stages as 4D ONNX, build per-stage calibration data and compile each stage with `bstnnx_run`.

## Configs

| Platform | Package | Config | Float model (`model_path`) | Shipped | Calibration input |
|-|-|-|-|-|-|
| NX-3000-D008-M | `sensevoice-s1-a1000` | [configs/a1000/sensevoice-s1-a1000/asr.yaml](configs/a1000/sensevoice-s1-a1000/asr.yaml) | `./assets/sensevoice-s1/sensevoice_s1_11blk.onnx` | yes | .npy `./calib/feats_100` |
| NX-3000-D008-M | `sensevoice-s2-a1000` | [configs/a1000/sensevoice-s2-a1000/asr.yaml](configs/a1000/sensevoice-s2-a1000/asr.yaml) | `./assets/sensevoice-s2/sensevoice_s2.onnx` | yes | .npy `./calib/feats_100` |
| NX-3000-D008-M | `sensevoice-s3-a1000` | [configs/a1000/sensevoice-s3-a1000/asr.yaml](configs/a1000/sensevoice-s3-a1000/asr.yaml) | `./assets/sensevoice-s3/sensevoice_s3.onnx` | yes | .npy `./calib/feats_100` |
| NX-3000-D008-M | `sensevoice-s4-a1000` | [configs/a1000/sensevoice-s4-a1000/asr.yaml](configs/a1000/sensevoice-s4-a1000/asr.yaml) | `./assets/sensevoice-s4/sensevoice_s4.onnx` | yes | .npy `./calib/feats_100` |
| NX-3000-D008-M | `sensevoice-s5-a1000` | [configs/a1000/sensevoice-s5-a1000/asr.yaml](configs/a1000/sensevoice-s5-a1000/asr.yaml) | `./assets/sensevoice-s5/sensevoice_s5.onnx` | yes | .npy `./calib/feats_100` |
| NX-3000-D008-M | `sensevoice-s6-a1000` | [configs/a1000/sensevoice-s6-a1000/asr.yaml](configs/a1000/sensevoice-s6-a1000/asr.yaml) | `./assets/sensevoice-s6/sensevoice_s6.onnx` | yes | .npy `./calib/feats_100` |
| NX-5000-D016-M | `sensevoice-s1-c1200` | [configs/c1200/sensevoice-s1-c1200/asr.yaml](configs/c1200/sensevoice-s1-c1200/asr.yaml) | `./assets/sensevoice-s1/sensevoice_s1_11blk.onnx` | yes | .npy `./calib/feats_100` |
| NX-5000-D016-M | `sensevoice-s2-c1200` | [configs/c1200/sensevoice-s2-c1200/asr.yaml](configs/c1200/sensevoice-s2-c1200/asr.yaml) | `./assets/sensevoice-s2/sensevoice_s2.onnx` | yes | .npy `./calib/feats_100` |
| NX-5000-D016-M | `sensevoice-s3-c1200` | [configs/c1200/sensevoice-s3-c1200/asr.yaml](configs/c1200/sensevoice-s3-c1200/asr.yaml) | `./assets/sensevoice-s3/sensevoice_s3.onnx` | yes | .npy `./calib/feats_100` |
| NX-5000-D016-M | `sensevoice-s4-c1200` | [configs/c1200/sensevoice-s4-c1200/asr.yaml](configs/c1200/sensevoice-s4-c1200/asr.yaml) | `./assets/sensevoice-s4/sensevoice_s4.onnx` | yes | .npy `./calib/feats_100` |
| NX-5000-D016-M | `sensevoice-s5-c1200` | [configs/c1200/sensevoice-s5-c1200/asr.yaml](configs/c1200/sensevoice-s5-c1200/asr.yaml) | `./assets/sensevoice-s5/sensevoice_s5.onnx` | yes | .npy `./calib/feats_100` |
| NX-5000-D016-M | `sensevoice-s6-c1200` | [configs/c1200/sensevoice-s6-c1200/asr.yaml](configs/c1200/sensevoice-s6-c1200/asr.yaml) | `./assets/sensevoice-s6/sensevoice_s6.onnx` | yes | .npy `./calib/feats_100` |

## Input format

`Quant.inputs[].image_process_config` in each config defines the color conversion, mean and scale that the compiled model applies on the NPU. The runtimes feed the raw planar uint8 image described by the package `.meta`; they must not repeat these steps.
