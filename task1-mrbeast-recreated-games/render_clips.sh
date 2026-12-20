#!/usr/bin/env bash
# FINAL RENDER — source.mp4 + Hindi dub audio + English subtitles (burn-in)
# = 1080x1920 vertical clips (clips/) + covers (covers/, jab cover_at bhara ho).
#
# Pehle ye bharna zaroori hai:
#   1) is folder mein source.mp4 rakho
#   2) timecodes.json mein har clip ke in/out (seconds) bharo
#      (locate_phrase YouTube transcript mein search karke)
#   3) Hindi dub banao: bash generate_hindi_dub.sh  (ya apni recording dub/ mein rakho)
#
# Usage:
#   bash render_clips.sh            # timecodes bhare hue sab clips
#   bash render_clips.sh 01 03      # sirf ye clips
# Repo root override (test ke liye): REPO_ROOT=/path/to/repo bash render_clips.sh 01
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"
export TASK_DIR="$SCRIPT_DIR"
python3 - "$@" <<'PY'
import json, os, shutil, subprocess, sys
from datetime import date
from pathlib import Path

task = Path(os.environ["TASK_DIR"])
repo = Path(os.environ.get("REPO_ROOT") or task.parent)
ids = sys.argv[1:]

def ffmpeg_exe():
    for cand in [task / ".newgen/bin/ffmpeg", repo / ".newgen/bin/ffmpeg"]:
        if cand.exists():
            return str(cand)
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

exe = ffmpeg_exe()
src = task / "source.mp4"
if not src.exists():
    src = task / "source" / "source.mp4"
if not src.exists():
    sys.exit("ERROR: source.mp4 nahi mila.\n"
             f"Video file yahan rakho (is naam se): {task}/source.mp4\n"
             "Sandbox se YouTube download blocked hai isliye file aapko upload karni padegi.")

data = json.loads((task / "timecodes.json").read_text(encoding="utf-8"))
today = date.today().isoformat()
(task / "clips").mkdir(exist_ok=True)
(task / "covers").mkdir(exist_ok=True)
done, skipped = [], []

for c in data["clips"]:
    cid = c["id"]
    if ids and cid not in ids:
        continue
    if c.get("in") is None or c.get("out") is None:
        print(f"SKIP clip {cid}: timecodes.json mein in/out null hai "
              f"(locate phrase: {c['locate_phrase']!r})")
        skipped.append(cid)
        continue
    start, end = float(c["in"]), float(c["out"])
    if end <= start:
        print(f"SKIP clip {cid}: out <= in ({start} -> {end})")
        skipped.append(cid)
        continue
    dub = task / c["dub_file"]
    if not dub.exists():
        print(f"SKIP clip {cid}: Hindi dub nahi mili ({dub}). Pehle chalao:\n"
              "  bash generate_hindi_dub.sh")
        skipped.append(cid)
        continue
    subs = (task / c["subs_file"]).resolve()
    sub_esc = str(subs).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
    dur = end - start
    if c.get("mode") == "crop":
        fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
              f"crop=1080:1920,subtitles='{sub_esc}',setsar=1[v]")
    else:  # blurpad default
        fc = (f"[0:v]split=2[bg0][fg0];"
              f"[bg0]scale=1080:1920:force_original_aspect_ratio=increase,"
              f"crop=1080:1920,boxblur=20:5[bg];"
              f"[fg0]scale=1080:1920:force_original_aspect_ratio=decrease[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,subtitles='{sub_esc}',setsar=1[v]")
    out = task / "clips" / f"mrbeast_{cid}_{c['label'].lower()}_{today}.mp4"
    cmd = [exe, "-hide_banner", "-y", "-ss", f"{start:.3f}", "-i", str(src),
           "-t", f"{dur:.3f}", "-i", str(dub),
           "-filter_complex", fc, "-map", "[v]", "-map", "1:a:0",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,apad,aresample=48000",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k",
           "-t", f"{dur:.3f}", "-movflags", "+faststart", str(out)]
    print(f"RENDER clip {cid} ({c['label']}): {start}s -> {end}s, mode={c.get('mode','blurpad')}")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  FAIL clip {cid}:\n{r.stderr[-1500:]}")
        skipped.append(cid)
        continue
    print(f"  -> {out}")
    done.append(cid)
    # Cover (optional): cover_at = source ka absolute second
    if c.get("cover_at") is not None and c.get("cover_text"):
        cover_out = task / "covers" / f"mrbeast_{cid}_cover_{today}.jpg"
        maker = repo / "scripts" / "make_cover.py"
        py = repo / ".venv" / "bin" / "python"
        if maker.exists() and py.exists():
            r2 = subprocess.run([str(py), str(maker), str(src), "--at", str(c["cover_at"]),
                                 "--text", c["cover_text"], "--out", str(cover_out)],
                                capture_output=True, text=True)
            print(f"  cover -> {cover_out}" if r2.returncode == 0
                  else f"  cover FAIL clip {cid}: {r2.stderr[-500:]}")

print(f"\nDone clips: {done or 'koi nahi'} | Skip/fail: {skipped or 'koi nahi'}")
if skipped and not done:
    sys.exit(2)
PY
