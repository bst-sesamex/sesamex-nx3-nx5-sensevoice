#!/bin/sh
set -e
cd "$(dirname "$0")"
REPO_ROOT="$(cd ../.. && pwd)"
ENGINE="${BST_BSNN_TARGET_ENGINE:-auto}"
# shellcheck source=/dev/null
. "$REPO_ROOT/tools/lib/prebuild_engine.sh"

DEVICE=""
while [ "$#" -gt 0 ]; do
    case "$1" in
        -A1000) DEVICE="A1000"; shift ;;
        -C1200) DEVICE="C1200"; shift ;;
        -A2000) DEVICE="A2000"; shift ;;
        --engine) ENGINE="$2"; shift 2 ;;
        -h|--help)
            echo "Usage: $0 [-A1000 | -C1200 | -A2000] [--engine auto|top|lite]"
            exit 0
            ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

if [ -z "$DEVICE" ]; then
    case "$(uname -a 2>/dev/null | tr '[:upper:]' '[:lower:]')" in
        *a1000*) DEVICE="A1000" ;;
        *) DEVICE="C1200" ;;
    esac
fi

PLATFORM=$(echo "$DEVICE" | tr '[:upper:]' '[:lower:]')
MODEL_DIR="../../model/${PLATFORM}/sensevoice-s1-${PLATFORM}"
if [ ! -d "$MODEL_DIR" ]; then
    echo "[Error] No sensevoice model package for $DEVICE ($MODEL_DIR)." >&2
    exit 1
fi

mkdir -p ./output
benchmark_engine_finalize
echo "[Info] Device: $DEVICE"
echo "============== Running SenseVoice =============="
./prebuild/app/sensevoice-infer -i ../../test_data/feats_100.npy -m "$MODEL_DIR" -e "$ENGINE" -o ./output/sensevoice_s1_out.bin
