#!/usr/bin/env bash
# Install the new-generation AI clipping tools evaluated in TOOLCHAIN.md.
# Idempotent. Core sections must succeed; binary/model downloads that the
# sandbox network blocks degrade to warnings with local instructions.
#
#   bash scripts/install_newgen.sh
#
# Assumes ./.venv from scripts/install_tools.sh (runs it if missing).
# Installs into: ./.venv (pip batch) and ./.newgen/ (cloned apps, isolated
# venvs, bin wrappers) — .newgen/ is git-ignored, never committed wholesale.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p .newgen/bin
warn() { echo "WARN: $*" >&2; }

[ -d .venv ] || { echo ">> .venv missing — running scripts/install_tools.sh first"; bash scripts/install_tools.sh; }
# shellcheck disable=SC1091
source .venv/bin/activate

echo ">> [1/6] New-gen pip batch into .venv"
python3 -m pip install -q "scenedetect==0.7.4" "rembg==2.0.57" "pysubs2>=1.7" \
  "noisereduce>=3.0" "pyloudnorm" "rank-bm25>=0.2" "auto-editor>=29" \
  "aiohttp" "watchdog" "filetype" || warn "pip batch had failures (see above)"

echo ">> Normalizing OpenCV to headless 4.11 (libGL-free; OpenCV 5 dropped CascadeClassifier)"
python3 -m pip uninstall -y -q opencv-python opencv-contrib-python 2>/dev/null || true
python3 -m pip install -q --force-reinstall --no-deps \
  "opencv-python-headless==4.11.0.86" "scenedetect==0.7.4" || warn "opencv normalization failed"
python3 -c "import cv2, scenedetect; print('   cv2', cv2.__version__, '| scenedetect', scenedetect.__version__)" \
  || warn "cv2/scenedetect import check failed"

echo ">> [2/6] ffmpeg wrapper + ffprobe shim -> .newgen/bin"
REALFF="$(python3 -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')"
printf '#!/bin/sh\nif [ "$1" = "-version" ] || [ "$1" = "--version" ]; then\n  "%s" "$@" | sed "1s/^ffmpeg version n/ffmpeg version /"\n  exit 0\nfi\nexec "%s" "$@"\n' \
  "$REALFF" "$REALFF" > .newgen/bin/ffmpeg && chmod +x .newgen/bin/ffmpeg
cp scripts/ffprobe_shim.py .newgen/bin/ffprobe && chmod +x .newgen/bin/ffprobe
sed -i "1s|.*|#!$ROOT/.venv/bin/python|" .newgen/bin/ffprobe
PATH="$ROOT/.newgen/bin:$PATH" ffmpeg -version 2>/dev/null | head -n 1 || warn "ffmpeg wrapper broken"

clone_or_pull() { # url dir
  if [ -d "$2/.git" ]; then git -C "$2" pull --ff-only -q || warn "pull failed for $2";
  else git clone --depth 1 -q "$1" "$2" || warn "clone failed for $2"; fi
}

echo ">> [3/6] kajisho5/ffmpeg-skill (18k stars, stdlib-only, needs ffmpeg+ffprobe)"
clone_or_pull https://github.com/kajisho5/ffmpeg-skill .newgen/ffmpeg-skill
PATH="$ROOT/.newgen/bin:$PATH" python3 .newgen/ffmpeg-skill/scripts/probe.py --help >/dev/null 2>&1 \
  && echo "   ffmpeg-skill probe.py OK" || warn "ffmpeg-skill smoke failed"

echo ">> [4/6] artbyjazi/autoclip (isolated venv; doctor-verified in sandbox)"
clone_or_pull https://github.com/artbyjazi/autoclip .newgen/autoclip
if [ ! -x .newgen/autoclip-venv/bin/autoclip ]; then
  python3 -m venv .newgen/autoclip-venv || warn "autoclip venv create failed"
  .newgen/autoclip-venv/bin/pip install -q --upgrade pip || warn "autoclip pip upgrade failed"
  .newgen/autoclip-venv/bin/pip install -q -e .newgen/autoclip || warn "autoclip install failed"
  .newgen/autoclip-venv/bin/pip uninstall -y -q opencv-python opencv-contrib-python 2>/dev/null || true
  .newgen/autoclip-venv/bin/pip install -q --force-reinstall --no-deps "opencv-python-headless>=4.8" || warn "autoclip opencv normalization failed"
fi
PATH="$ROOT/.newgen/bin:$PATH" .newgen/autoclip-venv/bin/autoclip doctor 2>&1 | tail -n 3 \
  || warn "autoclip doctor failed (needs an LLM key or Ollama for highlight stage)"

echo ">> [5/6] mutonby/OpenShorts source (Docker app: needs Docker + 8GB RAM + Gemini key)"
clone_or_pull https://github.com/mutonby/openshorts .newgen/openshorts
if command -v docker >/dev/null; then echo "   docker present: run 'cd .newgen/openshorts && docker compose up --build'";
else warn "docker not found here — OpenShorts installed as source only; run its docker-compose on your machine"; fi

echo ">> [6/6] Best-effort binary/model downloads (sandbox blocks release-asset hosts; warnings OK)"
# auto-editor real binary (pip shim downloads it on first run with internet)
curl -sL --max-time 180 -o .newgen/bin/auto-editor-real \
  "https://github.com/WyattBlue/auto-editor/releases/download/29.3.1/auto-editor-linux-x86_64" \
  && chmod +x .newgen/bin/auto-editor-real && echo "   auto-editor binary OK" \
  || warn "auto-editor binary download blocked (offline here). Locally: pip install auto-editor (first run fetches it), or curl the same URL."
# Ollama: discover latest linux asset via GitHub API
OLLAMA_URL="$(curl -s --max-time 30 https://api.github.com/repos/ollama/ollama/releases/latest \
  | python3 -c "import sys,json; d=json.load(sys.stdin); print(next((a['browser_download_url'] for a in d.get('assets',[]) if 'linux-amd64' in a['name'] and a['name'].endswith(('.tgz','.tar.zst'))),''))" 2>/dev/null || true)"
if [ -n "${OLLAMA_URL:-}" ]; then
  curl -sL --max-time 300 -o .newgen/ollama-archive "$OLLAMA_URL" \
    && echo "   ollama archive OK -> .newgen/ollama-archive (extract per ollama docs; model pulls need registry access)" \
    || warn "ollama download blocked. Locally: install from https://ollama.com/download"
else warn "ollama release discovery failed. Locally: install from https://ollama.com/download"; fi
# rembg u2net model (~170MB) for scripts/API use
mkdir -p ~/.u2net
curl -sL --max-time 300 -o ~/.u2net/u2net.onnx \
  "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx" \
  && echo "   rembg u2net model OK" \
  || warn "rembg model download blocked. Locally: curl -L -o ~/.u2net/u2net.onnx <same URL>"
PATH="$ROOT/.newgen/bin:$PATH" .newgen/autoclip-venv/bin/autoclip fetch-models >/dev/null 2>&1 \
  && echo "   autoclip models OK" || warn "autoclip fetch-models blocked/incomplete (manual path printed by 'autoclip fetch-models')"

echo ""
echo "Done. New-gen tools live in .newgen/ (git-ignored). See TOOLCHAIN.md."
echo "Quick smoke:  PATH=\$PWD/.newgen/bin:\$PATH python3 .newgen/ffmpeg-skill/scripts/probe.py --help"
