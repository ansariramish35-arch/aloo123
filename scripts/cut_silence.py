#!/usr/bin/env python3
"""Remove long silences/dead air from a recording (jump-cut tightening).

Pipeline: ffmpeg `silencedetect` finds silent spans -> keep ranges around
speech with lead/tail margins -> each keep range is cut and re-encoded ->
segments concatenated. Never overwrite the input (output must differ).

This is the repo-owned equivalent of auto-editor's headline feature, using
only the bundled FFmpeg. For filler-word removal on transcripts, use
ffmpeg-skill's silence.py (see TOOLCHAIN.md) which also accepts word timings.

Examples:
  python scripts/cut_silence.py interview.mp4 -o interview_tight.mp4
  python scripts/cut_silence.py interview.mp4 -o tight.mp4 --min-silence 0.8 --margin 0.15
  python scripts/cut_silence.py interview.mp4 --list      # detect only, write nothing
"""
import argparse, re, shutil, subprocess, sys, tempfile
from pathlib import Path


def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def duration_s(exe, path):
    p = subprocess.run([exe, "-hide_banner", "-i", path], capture_output=True, text=True)
    m = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", p.stderr)
    if not m:
        sys.exit(f"ERROR: could not read duration of {path}")
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


def detect_silences(exe, path, threshold_db, min_silence):
    filt = f"silencedetect=noise={threshold_db}dB:d={min_silence}"
    p = subprocess.run([exe, "-hide_banner", "-i", path, "-af", filt, "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start:\s*([\d.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([\d.]+)", p.stderr)]
    spans = []
    for i, st in enumerate(starts):
        en = ends[i] if i < len(ends) else None  # trailing silence may lack end
        spans.append((st, en))
    return spans


def keep_ranges(spans, total, margin):
    ranges, cursor = [], 0.0
    for st, en in spans:
        en = total if en is None else en
        lo, hi = max(0.0, st - margin), min(total, en + margin)
        if lo > cursor:
            ranges.append((cursor, lo))
        cursor = max(cursor, hi)
    if cursor < total:
        ranges.append((cursor, total))
    # merge ranges that touch after margins
    merged = []
    for r in ranges:
        if merged and r[0] <= merged[-1][1] + 1e-6:
            merged[-1] = (merged[-1][0], max(merged[-1][1], r[1]))
        else:
            merged.append(r)
    return [(a, b) for a, b in merged if b - a >= 0.05]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", default=None)
    ap.add_argument("--threshold-db", type=float, default=-40.0)
    ap.add_argument("--min-silence", type=float, default=0.5, help="seconds (default 0.5)")
    ap.add_argument("--margin", type=float, default=0.2, help="keep seconds around speech (default 0.2)")
    ap.add_argument("--list", action="store_true", help="detect and print only")
    ap.add_argument("--dry-run", action="store_true", help="print keep ranges only")
    args = ap.parse_args()

    src = Path(args.input)
    if not src.exists():
        sys.exit(f"ERROR: file not found: {src}")
    if not args.list and not args.dry_run:
        if not args.output:
            sys.exit("ERROR: provide -o/--output (or use --list)")
        if Path(args.output).resolve() == src.resolve():
            sys.exit("ERROR: output must differ from input (never overwrite source)")

    exe = ffmpeg_exe()
    total = duration_s(exe, str(src))
    spans = detect_silences(exe, str(src), args.threshold_db, args.min_silence)
    ranges = keep_ranges(spans, total, args.margin)
    kept = sum(b - a for a, b in ranges)
    print(f"Input {total:.2f}s | silences: {len(spans)} | kept {len(ranges)} range(s), "
          f"{kept:.2f}s (removing {total - kept:.2f}s)")
    for i, (a, b) in enumerate(ranges, 1):
        print(f"  keep {i}: {a:.2f}s -> {b:.2f}s ({b-a:.2f}s)")
    if args.list or args.dry_run or not spans:
        return

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        parts = []
        for i, (a, b) in enumerate(ranges):
            part = Path(td) / f"part{i:04d}.mp4"
            cmd = [exe, "-hide_banner", "-y", "-ss", f"{a:.3f}", "-i", str(src),
                   "-t", f"{b-a:.3f}", "-c:v", "libx264", "-preset", "veryfast",
                   "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", str(part)]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"ERROR cutting segment {i}:\n{r.stderr[-1200:]}")
            parts.append(part)
        listfile = Path(td) / "concat.txt"
        listfile.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        cmd = [exe, "-hide_banner", "-y", "-f", "concat", "-safe", "0", "-i", str(listfile),
               "-c", "copy", "-movflags", "+faststart", args.output]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit(f"ERROR concatenating:\n{r.stderr[-1200:]}")
    print(f"Done -> {args.output} ({kept:.2f}s)")


if __name__ == "__main__":
    main()
