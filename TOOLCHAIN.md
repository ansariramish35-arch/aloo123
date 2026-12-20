# Clipping Toolchain — Installed & Verified (2026-12-20)

Everything needed to work the Reels-clipping brief in `REELS_CLIPPING_PACKAGE.md`
is installed in this sandbox's `.venv` (Python 3.11) and pinned in
`requirements-lock.txt`. On any fresh machine, reproduce it with:

```bash
bash scripts/install_tools.sh            # core stack -> ./.venv, then verifies itself
source .venv/bin/activate
```

`.venv/` is git-ignored (1.6 GB here) — the committed `requirements.txt` +
`requirements-lock.txt` + `scripts/install_tools.sh` are the portable install.

## Already present on the system (not installed by us)

| Tool | Version / location |
|---|---|
| Debian 12 (bookworm), 2 CPU, ~4 GB RAM, 20 GB disk | sandbox |
| Python | 3.11.2 |
| Node.js / npm | v22.22.3 / 10.9.8 |
| ImageMagick `convert` | `/usr/bin/convert` |
| DejaVu fonts | `/usr/share/fonts/truetype/dejavu/` (used by cover script) |
| System `ffmpeg` / `ffprobe` | **absent and uninstallable here** — `apt-get update` cannot reach `deb.debian.org` (sandbox network allows only PyPI/npm/GitHub). The static PyPI build below replaces them; scripts fall back to it automatically |

## Installed Python packages (key versions, full pin list in `requirements-lock.txt`)

| Package | Version | Used for |
|---|---|---|
| `imageio-ffmpeg` | 0.8.2 → **FFmpeg n9.0.2** binary | All cutting/encoding; includes **libx264** and **libass** (subtitle burn-in verified) |
| `yt-dlp` | 2026.12.12 | Downloading *authorized* source videos (`--version` verified) |
| `faster-whisper` (+ `ctranslate2` 4.9.4, `PyAV` 18.1.1) | 1.2.1 | Offline speech → SRT/VTT/TXT/JSON (`scripts/transcribe.py`) — see model-download note below |
| `moviepy` | 1.0.3 (pinned: classic API) | Programmatic editing/inspection |
| `opencv-python-headless` | 5.1.0.95 | Frame grabs, resolution/fps checks, reframing analysis |
| `imageio` | 2.38.2 | Frame I/O |
| `librosa` / `soundfile` | 0.11.0 / 0.14.0 | Audio analysis (levels, silence) |
| `pysrt` / `webvtt-py` | 1.1.2 / 1.0.0 | Subtitle parsing/writing |
| `Pillow` | 13.0.0 | Cover-tile composition (`scripts/make_cover.py`) |
| `numpy` / `pandas` | 1.26.4 / 3.0.6 | Data work (water-potability project) |
| `scikit-learn` / `scipy` / `joblib` | 1.9.1 / 1.17.1 / 1.6.0 | Project ML pipeline (brief: median imputation + scaling, Logistic Regression / Decision Tree / Random Forest) |
| `matplotlib` / `seaborn` | 3.11.2 / 0.13.2 | Project charts |
| `jupyterlab` / `ipykernel` | 4.7.0 / 7.4.0 | Project notebook deliverable (`jupyter lab --version` verified) |
| `tqdm` / `requests` | 4.70.2 / 2.34.2 | Progress / HTTP helpers |

`pip check` result: **No broken requirements found.**

## Helper scripts in this repo

| Script | What it does |
|---|---|
| `scripts/install_tools.sh` | Idempotent install + self-verification (above) |
| `scripts/probe_media.py <file>` | Duration, resolution, fps, codecs via ffprobe → ffmpeg-parse → OpenCV (reports *unknown*, never invents) |
| `scripts/transcribe.py <file> [--model small] [--language en]` | faster-whisper (CPU/int8, VAD) → `.srt/.vtt/.txt/.json` with segment timestamps |
| `scripts/make_vertical_clip.py <src> --start … --end/--duration … --out … [--mode blurpad\|crop\|pad] [--burn-subtitles subs.srt]` | Cut + reframe to 1080×1920 H.264/AAC MP4 (`+faststart`), source fps preserved unless `--fps`; `--dry-run` prints the command |
| `scripts/make_cover.py <src> --at … --text … [--subtext …] --out cover.jpg` | Frame grab → 9:16 crop-fill → bottom gradient → bold stroked text (auto-shrinks to fit safe margins) |

## Verification performed (synthetic test file, not project footage)

Generated a 6 s 1280×720@30 test video with FFmpeg `testsrc2` + tone, then:

- ✅ `probe_media.py` — correctly reported 6.00 s, 1280×720, 30 fps, h264
- ✅ `make_vertical_clip.py` — **all three modes** (`blurpad`, `crop`, `pad`) produced valid 1080×1920 h264/AAC clips of exactly the requested duration. *(Testing caught and fixed a bug where crop/pad mapped audio only — now fixed and re-verified.)*
- ✅ Subtitle burn-in — `.srt` burned via libass; output probed clean
- ✅ `make_cover.py` — cover JPEG generated and visually inspected: text readable, contrast gradient working, safe-area placement OK
- ✅ ML stack — pandas read `water_potability.csv` (3,276×10) and a scikit-learn imputation pipeline trained end-to-end. *(Internal stack check only — no metric from this check is a project result and none is published in the clipping package.)*
- ⚠️ `transcribe.py` — library loads, but first-run model download **fails in this sandbox**: Hugging Face is outside the sandbox network allowlist (`ConnectError: TLS/SSL connection has been closed`). The script exits with a clear hint instead of partial/bad output. **One-time fix on an internet-enabled machine:** run any transcription once (weights cache locally), or pre-place a model folder and pass `--model <path>`. After that, transcription is fully offline.

## Deliberately NOT installed here (and why)

| Item | Reason | How to get it locally |
|---|---|---|
| `openai-whisper` + PyTorch | Dry-run resolved to torch + full NVIDIA CUDA 13 stack (many GB) for a GPU-less 2-CPU box; redundant with faster-whisper. Listed in `requirements-optional.txt` with CPU-only instructions | `pip install torch --index-url https://download.pytorch.org/whl/cpu && pip install openai-whisper` |
| `mediapipe` | Attempted: import needs system `libGL.so.1` (apt unreachable here) and conflicted with working headless OpenCV; removed, environment restored (`pip check` clean) | Install `libgl1`, then `pip install mediapipe` |
| System `ffprobe` / `mediainfo` / `sox` | apt unreachable in sandbox; scripts work without them (ffmpeg-parse + OpenCV + librosa) | `apt install ffmpeg mediainfo sox` on a normal machine |
| CapCut / Premiere / DaVinci Resolve | Commercial GUI editors cannot run/install headless in this sandbox. FFmpeg/MoviePy exports already meet the brief's spec (9:16, 1080×1920, H.264/AAC); edit in your GUI editor of choice afterward if preferred | Install from vendor site locally |
| Whisper **model weights** | Hugging Face blocked here (see ⚠️ above) | One online run of `scripts/transcribe.py --model tiny` (or `small`) caches them |

## New-generation pass (2026-12-20, second install — `scripts/install_newgen.sh`)

Reproduce everything below with `bash scripts/install_newgen.sh` (idempotent;
clones into git-ignored `.newgen/`, ≈1.3 GB total here). Star counts are from
the GitHub API on 2026-12-20.

### New-gen apps installed in `.newgen/`

| Tool | Stars | Status in this sandbox |
|---|---|---|
| **kajisho5/ffmpeg-skill** → `.newgen/ffmpeg-skill` + `.newgen/bin/{ffmpeg,ffprobe}` | 18,044 | ✅ **Working.** Stdlib-only skill scripts (probe/cut/silence/fit/caption/export/loudness/scenes…). It requires `ffmpeg`+`ffprobe` on PATH: supplied by our wrapper (normalizes the static build's version string) and `scripts/ffprobe_shim.py` (PyAV-based `-show_format/-show_streams -of json` subset — honest metadata, not a full ffprobe). Verified: `probe.py` full parse; `fit.py --aspect 9:16 --fit crop` verified output; `silence.py` detected synthetic silences at exactly 1-3s and 5-6s and produced a verified 5.8s (from 8.0s) tightened file. Caveat: it warns our FFmpeg build version is "untested" (parser vs `9.0.2-17-g…` suffix) — warning only |
| **artbyjazi/autoclip** → `.newgen/autoclip` + isolated `.newgen/autoclip-venv` | 685 | ✅ **Installed, `doctor` says "Ready. The core pipeline can run on this machine."** MediaPipe import OK after headless-OpenCV normalization; libass/libx264/fontconfig OK; NVENC absent → CPU encode. ❌ Blocked *stages* here: highlight detection needs an LLM (no API key stored; Ollama not running — binary download blocked, see below), `fetch-models` cannot reach `storage.googleapis.com` (manual fix: place `face_landmarker.task` in `~/.autoclip/models/`), Whisper weights as before. Locally: `autoclip init`, add a provider key or Ollama, `autoclip fetch-models`, `autoclip clip <video>` |
| **mutonby/OpenShorts** → `.newgen/openshorts` (177 MB source) | 10,708 | ⚠️ **Source installed, cannot run here:** its README requires Docker + 8 GB RAM + your own Gemini/ElevenLabs/fal.ai keys; this sandbox has no Docker and ~3.8 GB RAM. Locally: `cd .newgen/openshorts && docker compose up --build` (expect slow CPU renders) |
| **xixihhhh/HotClip** (AGPL) | 598 | ⚠️ Evaluated, not installed: v0.38.0 is a 279.7 MB Linux AppImage GUI (release-asset host blocked here + headless). Locally: download from its GitHub releases; optional local Ollama pipeline |
| **MakeMyClip/editor** | 119 | ⚠️ Evaluated, not installed: CLI/MCP over FFmpeg + whisper.cpp (silence/transcript captions/reframe/FCPXML export). Duplicative here — ffmpeg-skill + our scripts cover the same functions; whisper.cpp model host blocked |

### New-gen pip batch in `.venv` (+ repo-owned scripts using them)

| Package | Version | Script / use | Verified on synthetic test |
|---|---|---|---|
| `scenedetect` | 0.7.4 | `scripts/detect_scenes.py` | Detected exactly 3 scenes (0-2/2-4/4-6s) in hard-cut test video |
| `auto-editor` | 29.3.1 (shim) | Silence cutting | ⚠️ Real binary download blocked (`curl` exit 35, release-asset SSL). Covered here by `scripts/cut_silence.py` + ffmpeg-skill `silence.py`. Locally `pip install auto-editor` works online |
| `rembg` | 2.0.57 | Background removal for covers (API) | ⚠️ `u2net.onnx` (~170 MB) download blocked (SSL). Locally: `curl -L -o ~/.u2net/u2net.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx`. CLI server command additionally needs `gradio` (not installed; `aiohttp/watchdog/filetype` added) |
| `pysubs2` | 1.8.1 | `scripts/style_subtitles.py` (styled ASS + karaoke `\kf`) | ✅ ASS generated; burn-in verified. Testing fixed a ms→centisecond bug (now `\kf38` etc., correct) |
| `noisereduce` + `pyloudnorm` | 3.0.3 / 0.2.0 | `scripts/enhance_audio.py` | ✅ Bursts test: -22.3 → -14.3 LUFS after cleanup + peak norm |
| `rank-bm25` | 0.2.2 | `scripts/find_moments.py` | ✅ On a fabricated transcript it top-ranked the "lab testing/prediction" window — retrieval aid only, **not** a virality score |
| `scripts/cut_silence.py` | — | Repo-owned dead-air removal (ffmpeg silencedetect + concat) | ✅ Silences 1-3s/5-6s found; 8.0s → 4.2s kept (0.2s margins) |
| `scripts/auto_reframe.py` | — | Haar-cascade face-tracked 9:16 crop (smoothed trajectory) | ✅ Renders verified 1080×1920; on faceless `testsrc2` it honestly reported `CENTER FALLBACK (no faces)`. Face-tracked path itself untested here (no real-face footage available) — verify on first real source |
| `make_vertical_clip.py --loudnorm` | — | Single-pass -14 LUFS at export | ✅ Clip with burn-in + loudnorm verified |

Environment notes from this pass: OpenCV pinned to **4.11** (`<5`) because
OpenCV 5 removed `CascadeClassifier`; `scenedetect 0.7.4`'s metadata still
asks for `opencv-python` (GUI) — we substitute headless deliberately, so
`pip check` prints that single metadata line while `import cv2/scenedetect`
works (no `libGL.so.1` in this sandbox). **Ollama** (needed by AutoClip's
local-LLM stage): release discovery via the GitHub API works, but the binary
asset download is blocked here — install locally from ollama.com/download.

## Still blocked (unchanged by installing tools)

Tooling does not unblock the clipping package itself: there is still **no
authorized source video, transcript, rights confirmation, or campaign brief**
in this repo, so per `REELS_CLIPPING_PACKAGE.md` the status remains
**BLOCKED — Needs permission confirmation**, with zero clips qualified. The
moment a source file + Appendix-1 intake are supplied, the workflow is:
`probe_media.py` → `transcribe.py` → scored shortlist → `make_vertical_clip.py`
per timecode → `make_cover.py` per clip → QC checklist.
