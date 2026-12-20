#!/usr/bin/env python3
"""Make an Instagram cover tile: extract a frame, reframe 9:16, add cover text.

Design defaults (change via the brief/brand kit when supplied):
  1080x1920, frame center-cropped fill, dark gradient at bottom,
  bold white text with black stroke in the lower safe area,
  >=64px margins so text stays clear of the Reel UI / grid crop.
Always preview the result at small phone size before publishing.

Examples:
  python scripts/make_cover.py src.mp4 --at 12 --text "Prediction != Lab Proof" \
      --out covers/creator_01_cover.jpg
  python scripts/make_cover.py src.mp4 --at 00:00:45 --text "3,276 rows," \
      --subtext "61% non-potable" --out cover.jpg
"""
import argparse, shutil, subprocess, sys, textwrap
from pathlib import Path

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
]
W, H = 1080, 1920


def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def parse_pos(s):
    if ":" not in str(s):
        return float(s)
    vals = [float(p) for p in str(s).split(":")]
    while len(vals) < 3:
        vals.insert(0, 0.0)
    h, m, sec = vals[-3:]
    return h * 3600 + m * 60 + sec


def find_font(explicit=None, size=92):
    from PIL import ImageFont
    paths = [explicit] if explicit else FONT_CANDIDATES
    for p in paths:
        if p and Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source")
    ap.add_argument("--at", default="1", help="frame time HH:MM:SS or seconds")
    ap.add_argument("--text", required=True, help="exact primary cover wording")
    ap.add_argument("--subtext", default=None, help="optional secondary line")
    ap.add_argument("--font", default=None)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    src = Path(args.source)
    if not src.exists():
        sys.exit(f"ERROR: source not found: {src}")
    at = parse_pos(args.at)

    from PIL import Image, ImageDraw, ImageFilter

    tmp = Path(args.out).with_suffix(".frame.png")
    tmp.parent.mkdir(parents=True, exist_ok=True)
    cmd = [ffmpeg_exe(), "-hide_banner", "-y", "-ss", f"{at:.3f}", "-i", str(src),
           "-frames:v", "1", str(tmp)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not tmp.exists():
        sys.exit(f"ERROR: could not extract frame at {at}s:\n{r.stderr[-1500:]}")

    img = Image.open(tmp).convert("RGB")
    tmp.unlink(missing_ok=True)

    # center-crop fill to 9:16
    scale = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    x = (img.width - W) // 2
    y = (img.height - H) // 2
    img = img.crop((x, y, x + W, y + H))

    # dark gradient across the bottom 55% for text contrast
    overlay = Image.new("L", (1, H), 0)
    for yy in range(H):
        overlay.putpixel((0, yy), int(190 * max(0.0, (yy - H * 0.45) / (H * 0.55))))
    overlay = overlay.resize((W, H))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    img = Image.composite(black, img, overlay)

    draw = ImageDraw.Draw(img)
    small = find_font(args.font, 54)

    lines = []
    for para in args.text.split("\n"):
        lines += textwrap.wrap(para, width=18) or [para]

    # shrink primary font until the widest line fits inside safe margins
    font = find_font(args.font, 92)
    for size in range(92, 39, -4):
        font = find_font(args.font, size)
        widest = max((draw.textbbox((0, 0), ln, font=font, stroke_width=3)[2]
                      for ln in lines), default=0)
        if widest <= W - 128:
            break
    block_h = len(lines) * 104 + (70 if args.subtext else 0)
    top = H - 260 - block_h  # bottom safe area, above Reel UI buttons

    y = top
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font, stroke_width=3)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) // 2, y), line, font=font, fill="white",
                  stroke_width=3, stroke_fill="black")
        y += 104
    if args.subtext:
        bbox = draw.textbbox((0, 0), args.subtext, font=small, stroke_width=2)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) // 2, y + 8), args.subtext, font=small,
                  fill=(255, 230, 150), stroke_width=2, stroke_fill="black")

    out = Path(args.out)
    img.save(out, quality=90)
    print(f"Cover -> {out}  (frame @ {at:.1f}s, text: {args.text!r})")
    print("Check: preview at small phone size; keep text/faces in safe area; "
          "cover wording must match what the clip actually delivers.")


if __name__ == "__main__":
    main()
