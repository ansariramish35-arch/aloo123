#!/usr/bin/env python3
"""Probe a video/audio file: duration, resolution, fps, codecs.

Tries ffprobe first, then parses `ffmpeg -i` output, then OpenCV.
Never invents values: anything undetermined is reported as unknown.

Usage: python scripts/probe_media.py path/to/source.mp4 [--json]
"""
import argparse, json, re, shutil, subprocess, sys

def probe_ffprobe(path):
    info = {"tool": "ffprobe"}
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True)
    data = json.loads(out.stdout)
    fmt = data.get("format", {})
    info["duration_s"] = float(fmt.get("duration", 0)) or None
    info["format"] = fmt.get("format_name")
    for s in data.get("streams", []):
        if s.get("codec_type") == "video" and "width" in s:
            info.update(width=s.get("width"), height=s.get("height"),
                        video_codec=s.get("codec_name"), fps_raw=s.get("r_frame_rate"))
        if s.get("codec_type") == "audio" and "audio_codec" not in info:
            info.update(audio_codec=s.get("codec_name"),
                        sample_rate=s.get("sample_rate"),
                        channels=s.get("channels"))
    return info

def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def probe_ffmpeg(path):
    info = {"tool": "ffmpeg -i parse"}
    p = subprocess.run([ffmpeg_exe(), "-hide_banner", "-i", path],
                       capture_output=True, text=True)
    err = p.stderr
    m = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", err)
    if m:
        h, mi, s = m.groups()
        info["duration_s"] = int(h) * 3600 + int(mi) * 60 + float(s)
    m = re.search(r"Stream #\d+:\d+.*Video:\s*(\w+).*?(\d{2,5})x(\d{2,5})", err)
    if m:
        info.update(video_codec=m.group(1), width=int(m.group(2)), height=int(m.group(3)))
        fps = re.search(r"(\d+(?:\.\d+)?)\s*fps", err[m.start():m.start() + 300])
        if fps:
            info["fps"] = float(fps.group(1))
    m = re.search(r"Stream #\d+:\d+.*Audio:\s*(\w+),\s*(\d+)\s*Hz", err)
    if m:
        info.update(audio_codec=m.group(1), sample_rate=m.group(2))
    return info

def probe_cv2(path):
    import cv2
    cap = cv2.VideoCapture(path)
    info = {"tool": "opencv"}
    if cap.isOpened():
        info.update(
            width=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) or None,
            height=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or None,
            fps=cap.get(cv2.CAP_PROP_FPS) or None,
            frames=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or None)
        fps = info.get("fps")
        if fps and info.get("frames"):
            info["duration_s"] = info["frames"] / fps
    cap.release()
    return info

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    info = {"file": args.path}
    errors = []
    probed = None
    if shutil.which("ffprobe"):
        try:
            probed = probe_ffprobe(args.path)
        except Exception as e:  # noqa: BLE001
            errors.append(f"ffprobe failed: {e}")
    if not probed or not probed.get("duration_s"):
        try:
            p2 = probe_ffmpeg(args.path)
            if p2.get("duration_s"):
                probed = p2
        except Exception as e:  # noqa: BLE001
            errors.append(f"ffmpeg parse failed: {e}")
    if not probed or not probed.get("width"):
        try:
            p3 = probe_cv2(args.path)
            if p3.get("width"):
                base = probed or {}
                base.update({k: v for k, v in p3.items() if v})
                base["tool"] = (base.get("tool", "") + " + opencv").strip(" +")
                probed = base
        except Exception as e:  # noqa: BLE001
            errors.append(f"opencv failed: {e}")
    if probed:
        info.update(probed)
    if errors:
        info["errors"] = errors
    if not probed:
        print(f"ERROR: could not probe {args.path}: {errors}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(info, indent=2))
        return
    dur = info.get("duration_s")
    print(f"File:        {args.path}")
    print(f"Duration:    {f'{dur:.2f}s' if dur else 'unknown'}")
    if info.get("width"):
        print(f"Resolution:  {info['width']}x{info['height']}")
    if info.get("fps"):
        print(f"Frame rate:  {info['fps']}")
    if info.get("video_codec"):
        print(f"Video codec: {info['video_codec']}")
    if info.get("audio_codec"):
        print(f"Audio:       {info['audio_codec']} @ {info.get('sample_rate')} Hz"
              f" x{info.get('channels')}ch")
    print(f"Probed via:  {info.get('tool')}")

if __name__ == "__main__":
    main()
