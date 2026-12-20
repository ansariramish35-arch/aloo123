#!/usr/bin/env python3
"""Dialogue cleanup: spectral noise reduction (noisereduce) + LUFS report.

Extracts WAV with FFmpeg, reduces stationary noise, peak-normalizes to -1 dBFS,
and reports integrated loudness (pyloudnorm, BS.1770) before/after. This is
speech cleanup only — it cannot remove music/cross-talk reliably; flag those
for human review (Phase 5). For final delivery loudness, prefer -14 LUFS
(single-pass loudnorm in ffmpeg, or ffmpeg-skill loudness.py two-pass).

Examples:
  python scripts/enhance_audio.py interview.mp4            # -> interview_enhanced.wav
  python scripts/enhance_audio.py voice.wav -o voice_clean.wav --prop-decrease 0.7
"""
import argparse, shutil, subprocess, sys, tempfile
from pathlib import Path


def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def measure(y, sr):
    import pyloudnorm as pyln
    return pyln.Meter(sr).integrated_loudness(y)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", default=None)
    ap.add_argument("--prop-decrease", type=float, default=0.8,
                    help="noise reduction strength 0..1 (default 0.8)")
    args = ap.parse_args()

    src = Path(args.input)
    if not src.exists():
        sys.exit(f"ERROR: file not found: {src}")
    out = Path(args.output) if args.output else src.with_name(src.stem + "_enhanced.wav")
    if out.resolve() == src.resolve():
        sys.exit("ERROR: output must differ from input")

    import soundfile as sf
    import numpy as np
    import noisereduce as nr

    exe = ffmpeg_exe()
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "in.wav"
        r = subprocess.run([exe, "-hide_banner", "-y", "-i", str(src), "-vn",
                            "-ac", "1", "-ar", "16000", str(wav)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit(f"ERROR extracting audio:\n{r.stderr[-1000:]}")
        y, sr = sf.read(str(wav), always_2d=False)
        if y.ndim > 1:
            y = y.mean(axis=1)
        before = measure(y, sr)
        cleaned = nr.reduce_noise(y=y, sr=sr, prop_decrease=args.prop_decrease)
        peak = np.max(np.abs(cleaned)) or 1.0
        cleaned = cleaned * (10 ** (-1 / 20)) / peak  # normalize peak to -1 dBFS
        after = measure(cleaned, sr)
        out.parent.mkdir(parents=True, exist_ok=True)
        sf.write(str(out), cleaned, sr)
    print(f"Loudness before: {before:.1f} LUFS | after cleanup+peak-norm: {after:.1f} LUFS")
    print(f"Enhanced -> {out}")
    print("Reminder: loudness-normalize to your delivery target (e.g. -14 LUFS) "
          "at export; check speech is not over-processed by listening critically.")


if __name__ == "__main__":
    main()
