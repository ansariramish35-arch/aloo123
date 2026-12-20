#!/usr/bin/env python3
"""Convert SRT to styled ASS subtitles (pysubs2) for libass burn-in.

Presets set font/colour/outline/alignment for vertical delivery. --karaoke
splits each line word-by-word with ASS \\kf timing (duration-weighted by
character count) for the popular one-word-at-a-time caption look.
The .srt words/timing are never altered — styling only; verify text against
audio before burning (Phase 5 rules).

Examples:
  python scripts/style_subtitles.py subs.srt --preset hormozi --karaoke -o subs_styled.ass
  python scripts/style_subtitles.py subs.srt --preset minimal -o subs.ass
Burn with: python scripts/make_vertical_clip.py ... --burn-subtitles subs_styled.ass
"""
import argparse, sys
from pathlib import Path

# ASS colours are &HAABBGGRR (alpha, blue, green, red)
PRESETS = {
    "hormozi": dict(fontsize=54, primary="&H00FFFFFF", secondary="&H0000FFFF",
                    outlinecolour="&H00000000", outline=3, shadow=1, bold=True),
    "minimal": dict(fontsize=44, primary="&H00FFFFFF", secondary="&H00FFFFFF",
                    outlinecolour="&H00000000", outline=2, shadow=1, bold=False),
    "boxed": dict(fontsize=48, primary="&H00FFFFFF", secondary="&H00FFFFFF",
                  outlinecolour="&HC0000000", outline=4, shadow=0, bold=True),
}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("srt")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--preset", choices=sorted(PRESETS), default="hormozi")
    ap.add_argument("--karaoke", action="store_true", help="word-by-word \\kf timing")
    ap.add_argument("--font", default="DejaVu Sans")
    args = ap.parse_args()

    if not Path(args.srt).exists():
        sys.exit(f"ERROR: file not found: {args.srt}")
    import pysubs2

    subs = pysubs2.load(args.srt)
    subs.info["PlayResX"] = "1080"
    subs.info["PlayResY"] = "1920"
    st = subs.styles["Default"]
    p = PRESETS[args.preset]
    st.fontname = args.font
    st.fontsize = p["fontsize"]
    st.primarycolor = p["primary"]
    st.secondarycolor = p["secondary"]
    st.outlinecolor = p["outlinecolour"]
    st.outline = p["outline"]
    st.shadow = p["shadow"]
    st.bold = p["bold"]
    st.alignment = 2  # bottom-center
    st.marginv = 90
    st.marginl = st.marginr = 60

    if args.karaoke:
        for ev in subs.events:
            words = ev.text.split()
            if len(words) < 2:
                continue
            total_chars = sum(len(w) + 1 for w in words)
            # pysubs2 event times are milliseconds; ASS \\kf takes centiseconds
            dur_cs = max(1, int((ev.end - ev.start) / 10))
            parts = []
            for w in words:
                cs = max(4, round(dur_cs * (len(w) + 1) / total_chars))
                parts.append(f"{{\\kf{cs}}}{w} ")
            ev.text = "".join(parts).strip()

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    subs.save(str(out))
    print(f"Styled ASS -> {out} (preset={args.preset}, karaoke={args.karaoke}, "
          f"{len(subs.events)} events). Burn via make_vertical_clip.py --burn-subtitles.")


if __name__ == "__main__":
    main()
