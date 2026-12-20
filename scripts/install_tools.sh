#!/usr/bin/env bash
# Idempotent installer for the Reels clipping toolchain.
# Usage:
#   bash scripts/install_tools.sh                 # core stack into ./.venv
#   bash scripts/install_tools.sh --with-optional # + requirements-optional.txt
# System ffmpeg is used if already present; otherwise the static binary from
# imageio-ffmpeg (PyPI) is used — apt repos may be unreachable in sandboxes.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -d .venv ]; then
  echo ">> Creating virtualenv in ./.venv"
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate

echo ">> Upgrading pip"
python3 -m pip install --upgrade pip

echo ">> Installing core requirements"
python3 -m pip install -r requirements.txt

echo ">> Normalizing OpenCV to headless 4.11 (scenedetect/mediapipe pull the GUI build,"
echo "   which needs libGL.so.1 absent in headless sandboxes; OpenCV 5 also dropped"
echo "   CascadeClassifier used by scripts/auto_reframe.py)"
python3 -m pip uninstall -y opencv-python opencv-contrib-python 2>/dev/null || true
python3 -m pip install -q --force-reinstall --no-deps "opencv-python-headless==4.11.0.86" "scenedetect==0.7.4" || true

if [[ "${1:-}" == "--with-optional" ]]; then
  echo ">> Installing optional requirements (heavy)"
  python3 -m pip install -r requirements-optional.txt
fi

echo ">> Verifying installs"
python3 - <<'PY'
import importlib, shutil, subprocess, sys
mods = ["yt_dlp", "faster_whisper", "imageio_ffmpeg", "moviepy", "cv2",
        "PIL", "numpy", "pandas", "sklearn", "matplotlib", "librosa",
        "soundfile", "pysrt", "webvtt"]
for m in mods:
    mod = importlib.import_module(m)
    print(f"OK  {m:16s} {getattr(mod, '__version__', '(no version attr)')}")
import imageio_ffmpeg
exe = imageio_ffmpeg.get_ffmpeg_exe()
print("ffmpeg (imageio-ffmpeg):", exe)
out = subprocess.run([exe, "-version"], capture_output=True, text=True)
print(out.stdout.splitlines()[0] if out.stdout else "ffmpeg version unreadable")
wrap = subprocess.run([exe, "-hide_banner", "-filters"], capture_output=True, text=True)
print("libass subtitles filter available:", " subtitles " in wrap.stdout)
print("system ffmpeg:", shutil.which("ffmpeg") or "(none — using imageio-ffmpeg build)")
print("system ffprobe:", shutil.which("ffprobe") or "(none — scripts parse ffmpeg/cv2 instead)")
print("ImageMagick convert:", shutil.which("convert") or "(none)")
PY

echo ">> yt-dlp version:"
.venv/bin/yt-dlp --version || python3 -m yt_dlp --version

echo ""
echo "Done. Activate with:  source .venv/bin/activate"
echo "First faster-whisper run downloads model weights (needs internet once)."
