#!/usr/bin/env python3
"""Cut a clip from a source and reframe it vertical (default 1080x1920, 9:16).

Modes:
  blurpad  blurred-fill background + full frame centered (default, safest)
  crop     scale-to-fill + center crop (check faces/action are not cut off)
  pad      letterbox on black (full frame always visible)

Examples:
  python scripts/make_vertical_clip.py src.mp4 --start 00:01:23 --end 00:02:05 \
      --out clips/creator_01_topic_2026-12-20.mp4
  python scripts/make_vertical_clip.py src.mp4 --start 83 --duration 35 --mode crop
  ... --burn-subtitles subs.srt        (only if ffmpeg has libass; checked at runtime)

Output: MP4/H.264/AAC, +faststart. Source frame rate is preserved
unless --fps is given.
"""
import argparse, shlex, shutil, subprocess, sys
from pathlib import Path


def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def has_subtitles_filter(exe):
    p = subprocess.run([exe, "-hide_banner", "-filters"], capture_output=True, text=True)
    return " subtitles " in p.stdout


def parse_pos(s):
    """Accept seconds (float) or HH:MM:SS / MM:SS."""
    if ":" not in str(s):
        return float(s)
    vals = [float(p) for p in str(s).split(":")]
    while len(vals) < 3:
        vals.insert(0, 0.0)
    h, m, sec = vals[-3:]
    return h * 3600 + m * 60 + sec


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source")
    ap.add_argument("--start", required=True, help="HH:MM:SS or seconds")
    ap.add_argument("--end", default=None, help="HH:MM:SS or seconds")
    ap.add_argument("--duration", type=float, default=None, help="seconds (alternative to --end)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", choices=["blurpad", "crop", "pad"], default="blurpad")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--fps", type=int, default=None, help="default: keep source fps")
    ap.add_argument("--burn-subtitles", default=None, help="path to .srt to burn in (if supported)")
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--loudnorm", action="store_true",
                    help="single-pass loudnorm to -14 LUFS (TP -1.5, LRA 11)")
    ap.add_argument("--dry-run", action="store_true", help="print ffmpeg command only")
    args = ap.parse_args()

    if not Path(args.source).exists():
        sys.exit(f"ERROR: source not found: {args.source}")
    if not args.end and not args.duration:
        sys.exit("ERROR: provide --end or --duration")
    start = parse_pos(args.start)
    dur = (parse_pos(args.end) - start) if args.end else args.duration
    if dur <= 0:
        sys.exit("ERROR: end must be after start")

    exe = ffmpeg_exe()
    W, H = args.width, args.height

    # --- decide subtitle handling up front -------------------------------
    sub_filter = ""
    if args.burn_subtitles:
        if has_subtitles_filter(exe):
            path = str(Path(args.burn_subtitles).resolve()).replace("\\", "/").replace(":", "\\:")
            sub_filter = f",subtitles='{path}'"
            print("Burning subtitles into video (libass available).")
        else:
            print("WARNING: this ffmpeg build has no libass 'subtitles' filter; "
                  "NOT burning. Keep the .srt as sidecar and burn in your editor.")
            sidecar = Path(args.out).with_suffix(".srt")
            shutil.copyfile(args.burn_subtitles, sidecar)
            print(f"Copied subtitle sidecar -> {sidecar}")

    # --- build video filter chain ----------------------------------------
    fps_part = f"fps={args.fps}," if args.fps else ""
    if args.mode == "crop":
        chain = f"{fps_part}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}{sub_filter},setsar=1"
        video_args = ["-map", "0:v:0", "-vf", chain]
    elif args.mode == "pad":
        chain = f"{fps_part}scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black{sub_filter},setsar=1"
        video_args = ["-map", "0:v:0", "-vf", chain]
    else:  # blurpad
        fc = (f"[0:v]split=2[bg0][fg0];"
              f"[bg0]scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},boxblur=20:5[bg];"
              f"[fg0]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2"
              f"{',' + fps_part[:-1] if fps_part else ''}"
              f"{sub_filter},setsar=1[v]")
        video_args = ["-filter_complex", fc, "-map", "[v]"]

    cmd = [exe, "-hide_banner", "-y", "-ss", f"{start:.3f}", "-i", args.source,
           "-t", f"{dur:.3f}"] + video_args
    if not args.no_audio:
        cmd += ["-map", "0:a?", "-c:a", "aac", "-b:a", "160k"]
        if args.loudnorm:
            cmd += ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", args.out]

    print("Command:\n  " + " ".join(shlex.quote(c) for c in cmd))
    print(f"Clip: start={start:.2f}s duration={dur:.2f}s mode={args.mode} -> {args.out}")
    if args.dry_run:
        return

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print("libx264 unavailable/failed; retrying with native mpeg4 encoder...")
        cmd2 = [c if c != "libx264" else "mpeg4" for c in cmd]
        r = subprocess.run(cmd2)
        if r.returncode != 0:
            sys.exit("ERROR: ffmpeg failed twice; inspect output above")
    print(f"Done -> {args.out}")


if __name__ == "__main__":
    main()
