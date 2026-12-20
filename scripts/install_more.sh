#!/usr/bin/env bash
# Third-pass installs: downloading / editing / frames / coloring / audio tools,
# plus GitHub-source routes for software whose release binaries are blocked
# in this sandbox (git clone + sparse checkout via github.com works;
# release-asset downloads via objects.githubusercontent.com do not).
# Idempotent; existing clones/builds are skipped. See TOOLCHAIN.md (third pass).
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
warn() { echo "WARN: $*" >&2; }
[ -d .venv ] || { echo ">> .venv missing — running scripts/install_tools.sh first"; bash scripts/install_tools.sh; }
# shellcheck disable=SC1091
source .venv/bin/activate
# ffmpeg (wrapper) + ffprobe shim from install_newgen.sh, for pydub etc.
[ -d .newgen/bin ] && export PATH="$ROOT/.newgen/bin:$PATH"

echo ">> [1/5] cmake first (needed to build whisper.cpp / llama-cpp-python)"
python3 -m pip install -q cmake || warn "cmake install failed"

echo ">> [2/5] Downloading/editing/frames/color/audio pip batch"
python3 -m pip install -q gallery-dl instaloader ffmpeg-python imagehash \
  colour-science scikit-image pedalboard pydub edge-tts piper-tts \
  || warn "batch2 pip had failures (see above)"
echo ">> llama-cpp-python (builds from sdist with pip-cmake; ~5 min on 2 CPU, cached after)"
export PATH="$ROOT/.venv/bin:$PATH" CMAKE_BUILD_PARALLEL_LEVEL=2
python3 -m pip install -q llama-cpp-python || warn "llama-cpp-python build failed (needs g++ + cmake on PATH)"
python3 -c "import llama_cpp; print('   llama_cpp', llama_cpp.__version__)" 2>/dev/null \
  || warn "llama_cpp import failed — no chat GGUF is bundled (drop a .gguf locally to use it)"

clone_skip() { # url dir [branch]
  local url="$1" dir="$2" branch="${3:-}"
  if [ -d "$dir/.git" ]; then echo "   exists: $dir (skip)";
  elif [ -n "$branch" ]; then git clone --depth 1 --branch "$branch" -q "$url" "$dir" || warn "clone failed: $dir";
  else git clone --depth 1 -q "$url" "$dir" || warn "clone failed: $dir"; fi
}

echo ">> [3/5] GitHub sparse clones: test images + face models (committed in-tree)"
if [ ! -d .newgen/ultralytics-assets/.git ]; then
  git clone --depth 1 --filter=blob:none --sparse -q https://github.com/ultralytics/ultralytics .newgen/ultralytics-assets || warn "ultralytics clone failed"
  git -C .newgen/ultralytics-assets sparse-checkout set ultralytics/assets || warn "ultralytics sparse failed"
fi
ls .newgen/ultralytics-assets/ultralytics/assets/ 2>/dev/null | sed 's/^/   assets: /'

if [ ! -f .newgen/mediapipe-face-task/face_landmarker.task ]; then
  git clone --depth 1 --filter=blob:none --sparse -q https://github.com/eryzaimatong/aura .newgen/_aura-tmp || warn "aura clone failed"
  git -C .newgen/_aura-tmp sparse-checkout set web/public/mediapipe || warn "aura sparse failed"
  mkdir -p .newgen/mediapipe-face-task
  cp .newgen/_aura-tmp/web/public/mediapipe/face_landmarker.task .newgen/mediapipe-face-task/ 2>/dev/null || warn "face_landmarker copy failed"
  rm -rf .newgen/_aura-tmp
fi
if [ -f .newgen/mediapipe-face-task/face_landmarker.task ]; then
  echo "   face_landmarker sha256: $(sha256sum .newgen/mediapipe-face-task/face_landmarker.task | cut -d' ' -f1)"
  echo "   expected (Google float16/1): 64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"
  mkdir -p ~/.autoclip/models && cp .newgen/mediapipe-face-task/face_landmarker.task ~/.autoclip/models/ || warn "autoclip model placement failed"
fi

echo ">> OpenCV DNN face model (official branch) + prototxt (sparse, text file)"
clone_skip https://github.com/opencv/opencv_3rdparty .newgen/opencv_face_caffe dnn_samples_face_detector_20170830
if [ ! -f .newgen/opencv_face_caffe/res10_300x300_ssd_iter_140000.prototxt ]; then
  git clone --depth 1 --filter=blob:none --sparse -q https://github.com/haroonshakeel/opencv_face_detection .newgen/_proto-tmp || warn "prototxt clone failed"
  git -C .newgen/_proto-tmp sparse-checkout set --skip-checks res10_300x300_ssd_iter_140000.prototxt || warn "prototxt sparse failed"
  cp .newgen/_proto-tmp/res10_300x300_ssd_iter_140000.prototxt .newgen/opencv_face_caffe/ 2>/dev/null || warn "prototxt copy failed"
  rm -rf .newgen/_proto-tmp
fi
[ -f .newgen/opencv_face_caffe/res10_300x300_ssd_iter_140000.caffemodel ] && \
  echo "   caffemodel sha1: $(sha1sum .newgen/opencv_face_caffe/res10_300x300_ssd_iter_140000.caffemodel | cut -d' ' -f1) (expected 15aa726b4d46d9f023526d85537db81cbc8dd566)"
clone_skip https://github.com/opencv/opencv_3rdparty .newgen/opencv_3rdparty_uint8 dnn_samples_face_detector_20180220_uint8

echo ">> [4/5] GitHub-source builds: whisper.cpp (builds here); auto-editor/LosslessCut (source only)"
clone_skip https://github.com/ggml-org/whisper.cpp .newgen/whisper.cpp
if [ ! -x .newgen/whisper.cpp/build/bin/whisper-cli ]; then
  (cd .newgen/whisper.cpp && "$ROOT/.venv/bin/cmake" -B build -DCMAKE_BUILD_TYPE=Release \
     && "$ROOT/.venv/bin/cmake" --build build -j2) \
    || warn "whisper.cpp build failed (needs g++/make; pip-cmake installed in step 1)"
fi
[ -x .newgen/whisper.cpp/build/bin/whisper-cli ] && echo "   whisper-cli built OK (bundled for-tests weights are CI dummies; real models via models/download-ggml-model.sh online)" \
  || warn "whisper-cli not built"
clone_skip https://github.com/WyattBlue/auto-editor .newgen/auto-editor-src
warn "auto-editor source cloned only: building needs the Nim toolchain (absent here). Locally: install Nim, then follow its README; or pip install auto-editor (binary download needs internet)."
clone_skip https://github.com/mifi/lossless-cut .newgen/losslesscut-src
warn "LosslessCut source cloned only: Electron binary download + GUI needed locally (npm install / official builds)."

echo ">> [5/5] Smoke checks"
python3 - <<'PY'
import importlib
for m in ["gallery_dl","instaloader","ffmpeg","imagehash","colour","skimage",
          "pedalboard","pydub","llama_cpp"]:
    try:
        mod=importlib.import_module(m); print("OK ",m,getattr(mod,"__version__","(imported)"))
    except Exception as e:
        print("FAIL",m,type(e).__name__,str(e)[:120])
PY
python3 scripts/auto_reframe.py --help >/dev/null 2>&1 && echo "OK  auto_reframe.py --help (detectors: auto/dnn/haar)" || echo "FAIL auto_reframe"
ls .newgen/opencv_face_caffe/ 2>/dev/null | sed 's/^/   face model: /'
echo ""
echo "Done. See TOOLCHAIN.md third-pass section for what runs here vs locally."
echo "Note: YOLO/ultralytics weights are GitHub release assets only (blocked here);"
echo "      torch CPU index is also blocked (curl exit 35) — see TOOLCHAIN.md."
