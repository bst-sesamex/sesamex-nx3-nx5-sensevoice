// Copyright (c) 2026 Black Sesame Technologies Inc.
// SPDX-License-Identifier: MIT
// PiperTTS BSNN C++ inference runner (no <filesystem>).
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

#include "benchmark_timing.h"
#include "bsnn_model_load.h"

namespace {

bool load_npy_or_raw_to_int8(const std::string& path, size_t expected_bytes, std::vector<uint8_t>& out) {
    std::ifstream ifs(path, std::ios::binary | std::ios::ate);
    if (!ifs.is_open()) return false;
    const size_t fsize = static_cast<size_t>(ifs.tellg());
    ifs.seekg(0, std::ios::beg);
    std::vector<uint8_t> raw(fsize);
    if (!ifs.read(reinterpret_cast<char*>(raw.data()), static_cast<std::streamsize>(fsize))) return false;

    out.assign(expected_bytes, 0);
    // Detect NumPy .npy magic "\x93NUMPY"
    if (fsize > 10 && raw[0] == 0x93 && std::memcmp(raw.data() + 1, "NUMPY", 5) == 0) {
        const uint8_t major = raw[6];
        size_t hdr_len = 0;
        size_t data_off = 0;
        if (major == 1) {
            hdr_len = static_cast<size_t>(raw[8]) | (static_cast<size_t>(raw[9]) << 8);
            data_off = 10 + hdr_len;
        } else {
            hdr_len = static_cast<size_t>(raw[8]) | (static_cast<size_t>(raw[9]) << 8) |
                      (static_cast<size_t>(raw[10]) << 16) | (static_cast<size_t>(raw[11]) << 24);
            data_off = 12 + hdr_len;
        }
        if (data_off >= fsize) return false;
        const size_t n_floats = (fsize - data_off) / sizeof(float);
        const float* fp = reinterpret_cast<const float*>(raw.data() + data_off);
        const size_t n = std::min(n_floats, expected_bytes);
        for (size_t i = 0; i < n; ++i) {
            int v = static_cast<int>(std::lround(fp[i]));
            if (v < -128) v = -128;
            if (v > 127) v = 127;
            out[i] = static_cast<uint8_t>(static_cast<int8_t>(v));
        }
        return true;
    }
    std::memcpy(out.data(), raw.data(), std::min(fsize, expected_bytes));
    return true;
}

}  // namespace

int main(int argc, char* argv[]) {
    std::string input_path;
    std::string model_dir = "./model";
    std::string out_path;
    const char* engine_cli = nullptr;
    for (int i = 1; i < argc; ++i) {
        if (bst_bsnn::parse_engine_cli(argc, argv, i, &engine_cli)) continue;
        const bool has_val = i + 1 < argc;
        if (!std::strcmp(argv[i], "-i") && has_val) input_path = argv[++i];
        else if (!std::strcmp(argv[i], "-m") && has_val) model_dir = argv[++i];
        else if (!std::strcmp(argv[i], "-o") && has_val) out_path = argv[++i];
        else if (!std::strcmp(argv[i], "-h") || !std::strcmp(argv[i], "--help")) {
            std::printf("Usage: %s -m MODEL_DIR [-i INPUT.npy|bin] [-o OUT.bin] [--engine auto|top|lite]\n", argv[0]);
            return 0;
        }
    }

    BSNN_MODEL model(model_dir, 1, bst_bsnn::resolve_target_engine(engine_cli));
    if (!model.model_init_succ_ || model.GetInputAttrs().empty() || model.GetOutputAttrs().empty()) {
        std::cerr << "Error: model initialization failed for " << model_dir << "\n";
        return 1;
    }

    const size_t in_bytes = model.GetInputs()[0]->size;
    std::vector<uint8_t> in_buf(in_bytes, 0);
    if (!input_path.empty()) {
        if (!load_npy_or_raw_to_int8(input_path, in_bytes, in_buf)) {
            std::cerr << "Error: failed to load input " << input_path << "\n";
            return 1;
        }
    }

    if (!model.Run(in_buf.data(), in_buf.size())) {
        std::cerr << "Error: inference failed\n";
        return 1;
    }

    bst_benchmark::print_engine_inference_stats(model.engine_label(), model.LastInferUs());
    const auto& outs = model.GetOutputs();
    const auto out0 = outs[0];
    std::printf("-> Output[0] bytes: %lu\n", static_cast<unsigned long>(out0->size));
    if (!out_path.empty() && out0->va != nullptr && out0->size > 0) {
        std::ofstream ofs(out_path, std::ios::binary);
        ofs.write(reinterpret_cast<const char*>(out0->va), static_cast<std::streamsize>(out0->size));
        std::printf("-> Saved: %s\n", out_path.c_str());
    }
    return 0;
}
