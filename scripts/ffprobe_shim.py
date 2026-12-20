#!/usr/bin/env python3
"""Minimal ffprobe replacement built on PyAV (main .venv).

Why: this sandbox has a static ffmpeg (imageio-ffmpeg) but no ffprobe binary,
and apt cannot install one (deb.debian.org unreachable). Tools such as
kajisho5/ffmpeg-skill and autoclip shell out to `ffprobe -show_format
-show_streams -of json <file>`; this shim answers that subset honestly from
PyAV-decoded container/stream metadata. It is NOT a general ffprobe.

Install:  ln -s "$PWD/scripts/ffprobe_shim.py" ~/.local/bin/ffprobe  (chmod +x)
Requires: PyAV (`av`, installed as a faster-whisper dependency).
"""
import json, sys
from fractions import Fraction


def stream_info(s):
    cc = s.codec_context
    info = {
        "index": s.index,
        "codec_name": cc.name if cc.codec else None,
        "codec_long_name": getattr(cc.codec, "long_name", None) if cc.codec else None,
        "codec_type": s.type,
        "profile": getattr(cc, "profile", None),
        "width": getattr(cc, "width", None),
        "height": getattr(cc, "height", None),
        "sample_rate": getattr(cc, "sample_rate", None),
        "channels": getattr(cc, "channels", None),
        "channel_layout": (getattr(cc.layout, "name", None) or str(cc.layout))
        if getattr(cc, "layout", None) else None,
        "bit_rate": getattr(cc, "bit_rate", None),
        "duration": None,
        "nb_frames": getattr(s, "frames", None),
    }
    # frame rate as ffprobe-style rational string
    for attr in ("average_rate", "base_rate"):
        rate = getattr(s, attr, None)
        if rate:
            fr = Fraction(rate).limit_denominator(100000)
            info["avg_frame_rate"] = f"{fr.numerator}/{fr.denominator}"
            info["r_frame_rate"] = info["avg_frame_rate"]
            break
    if s.duration is not None and s.time_base is not None:
        info["duration"] = str(float(s.duration * s.time_base))
    if getattr(cc, "width", None) and getattr(cc, "coded_width", None):
        info["coded_width"] = cc.coded_width
        info["coded_height"] = cc.coded_height
    # drop Nones for compactness where ffprobe would omit/zero them
    return {k: v for k, v in info.items() if v is not None}


def main(argv):
    if "-h" in argv or "--help" in argv:
        print("ffprobe shim (PyAV-based subset: -show_format/-show_streams -of json <file>)\n"
              "Usage: ffprobe [flags] <file>")
        return 0
    # last non-flag argument is the input file (ffprobe convention)
    files = [a for a in argv[1:] if not a.startswith("-")]
    # flags with values (e.g. -show_entries fmt) would leak values as files;
    # our target tools pass simple flags, and we take the final token.
    if not files:
        print("ffprobe shim: no input file", file=sys.stderr)
        return 1
    path = files[-1]
    try:
        import av
    except ImportError:
        print("ffprobe shim requires PyAV: pip install av", file=sys.stderr)
        return 1
    try:
        container = av.open(path)
    except Exception as e:  # noqa: BLE001
        print(f"ffprobe shim: cannot open {path}: {e}", file=sys.stderr)
        return 1
    _fmt_obj = getattr(container, "format_name", None) or getattr(container, "format", None)
    fmt = {
        "filename": path,
        "format_name": str(getattr(_fmt_obj, "name", _fmt_obj)) if _fmt_obj else None,
        "duration": str(container.duration / 1_000_000) if container.duration else None,
        "size": None,
        "bit_rate": str(container.bit_rate) if getattr(container, "bit_rate", None) else None,
    }
    try:
        import os
        fmt["size"] = str(os.path.getsize(path))
    except OSError:
        pass
    out = {
        "streams": [stream_info(s) for s in container.streams],
        "format": {k: v for k, v in fmt.items() if v is not None},
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
