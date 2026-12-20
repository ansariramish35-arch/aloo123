#!/usr/bin/env python3
"""Apply a .cube LUT to a video/image with FFmpeg `lut3d` (color grading).

Only use LUTs you created or are licensed to use (supplied/licensed assets
only, per brief). --intensity blends graded vs original (0=original, 1=full LUT).

Examples:
  python scripts/apply_lut.py src.mp4 -o graded.mp4 --lut film.cube
  python scripts/apply_lut.py clip.mp4 -o clip_soft.mp4 --lut film.cube --intensity 0.6
  python scripts/apply_lut.py frame.jpg -o frame_graded.jpg --lut709.cube  (image-safe: first frame)
"""
import argparse, shlex, shutil, subprocess, sys
from pathlib import Path


def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--lut", required=True, help="path to .cube LUT (user-supplied/licensed)")
    ap.add_argument("--intensity", type=float, default=1.0, help="0..1 blend (default 1.0)")
    ap.add_argument("--interp", default="tetrahedral", choices=["nearest", "trilinear", "tetrahedral"])
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    src, lut, out = Path(args.input), Path(args.lut), Path(args.output)
    if not src.exists():
        sys.exit(f"ERROR: input not found: {src}")
    if not lut.exists():
        sys.exit(f"ERROR: LUT not found: {lut}")
    if not (0.0 <= args.intensity <= 1.0):
        sys.exit("ERROR: --intensity must be 0..1")
    if out.resolve() == src.resolve():
        sys.exit("ERROR: output must differ from input")

    exe = ffmpeg_exe()
    lut_esc = str(lut.resolve()).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
    if args.intensity >= 0.999:
        vf = f"lut3d=file='{lut_esc}':interp={args.interp}"
        cmd = [exe, "-hide_banner", "-y", "-i", str(src), "-vf", vf,
               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
               "-c:a", "copy", str(out)]
    else:
        fc = (f"[0:v]split=2[orig][grad];[grad]lut3d=file='{lut_esc}':interp={args.interp}[lut];"
              f"[orig][lut]blend=all_opacity={args.intensity:.3f},format=yuv420p[v]")
        cmd = [exe, "-hide_banner", "-y", "-i", str(src), "-filter_complex", fc,
               "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium",
               "-crf", "18", "-c:a", "aac", "-b:a", "160k", str(out)]
    print("Command:\n  " + " ".join(shlex.quote(c) for c in cmd))
    if args.dry_run:
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ERROR applying LUT:\n{r.stderr[-1500:]}")
    print(f"Done -> {out} (LUT {lut.name}, intensity {args.intensity})")


if __name__ == "__main__":
    main()
