#!/usr/bin/env bash
# Hindi dub audio banao — Edge-TTS (hi-IN voices) se, dub-script.csv ki lines par.
#
# Zaroori: INTERNET chahiye (Microsoft Edge-TTS endpoint). Sandbox mein ye
# blocked hai (tested: "Cannot connect to host speech.platform.bing.com"),
# isliye ye script aapki normal internet wali machine par chalegi.
# Alternative: voice artist se record karke dub/XX_hindi_dub.wav rakh do —
# render_clips.sh dono tarah chalega.
#
# Usage:
#   bash generate_hindi_dub.sh          # sab clips (01-05)
#   bash generate_hindi_dub.sh 01 03    # sirf ye clips
set -euo pipefail
cd "$(dirname "$0")"
python3 - "$@" <<'PY'
import csv, shutil, subprocess, sys, tempfile
from pathlib import Path

ids = sys.argv[1:]
edge = shutil.which("edge-tts") or str(Path("../.venv/bin/edge-tts").resolve())
if not Path(edge).exists() and shutil.which("edge-tts") is None:
    sys.exit("ERROR: edge-tts nahi mila. Pehle repo root se install chala lo:\n"
             "  bash ../scripts/install_tools.sh   (ya)   pip install edge-tts")
ffmpeg = shutil.which("ffmpeg") or str(Path("../.newgen/bin/ffmpeg").resolve())
if not Path(ffmpeg).exists():
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

VOICES = {"male": "hi-IN-MadhurNeural", "female": "hi-IN-SwaraNeural"}
rows = list(csv.DictReader(open("dub-script.csv", encoding="utf-8")))
clips = {}
for r in rows:
    if ids and r["clip_id"] not in ids:
        continue
    clips.setdefault(r["clip_id"], []).append(r)

Path("dub").mkdir(exist_ok=True)
for cid, lines in sorted(clips.items()):
    print(f"Clip {cid}: {len(lines)} lines dub ho rahi hain...")
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        wavs = []
        for i, r in enumerate(lines, 1):
            mp3 = td / f"line{i:02d}.mp3"
            wav = td / f"line{i:02d}.wav"
            cmd = [edge, "-v", VOICES.get(r["voice"], VOICES["male"]),
                   "-t", r["hindi_devanagari"], "--write-media", str(mp3)]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0 or not mp3.exists() or mp3.stat().st_size == 0:
                sys.exit(f"ERROR clip {cid} line {i}: Edge-TTS fail "
                         f"(internet chahiye hoga):\n{res.stderr[-800:]}")
            subprocess.run([ffmpeg, "-hide_banner", "-y", "-i", str(mp3),
                            "-ac", "1", "-ar", "22050", str(wav)],
                           capture_output=True, check=True)
            wavs.append(wav)
            if i < len(lines):
                sil = td / f"sil{i:02d}.wav"
                subprocess.run([ffmpeg, "-hide_banner", "-y", "-f", "lavfi",
                                "-i", "anullsrc=r=22050:cl=mono:d=0.3", str(sil)],
                               capture_output=True, check=True)
                wavs.append(sil)
        lst = td / "concat.txt"
        lst.write_text("".join(f"file '{w}'\n" for w in wavs), encoding="utf-8")
        out = Path(f"dub/{cid}_hindi_dub.wav")
        subprocess.run([ffmpeg, "-hide_banner", "-y", "-f", "concat", "-safe", "0",
                        "-i", str(lst), str(out)], capture_output=True, check=True)
        print(f"  -> {out}")
print("Dub taiyaar hai. Ab: bash render_clips.sh")
PY
