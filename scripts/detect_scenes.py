#!/usr/bin/env python3
"""Detect scene cuts with PySceneDetect and emit timestamps (JSON + table).

Useful before reframing: crop paths must never interpolate across a cut
(framing one shot should not pan into the next). Pair scene boundaries with
transcript segments when choosing clip in/out points.

Examples:
  python scripts/detect_scenes.py podcast.mp4
  python scripts/detect_scenes.py podcast.mp4 --threshold 27 --out scenes.json

Requires scenedetect + headless OpenCV (see install_tools.sh normalization).
"""
import argparse, json, sys
from pathlib import Path


def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:05.2f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--threshold", type=float, default=27.0,
                    help="ContentDetector threshold (lower = more cuts, default 27)")
    ap.add_argument("--min-scene-len", type=int, default=15,
                    help="minimum scene length in frames (default 15)")
    ap.add_argument("--out", default=None, help="JSON output path (default: <video>.scenes.json)")
    args = ap.parse_args()

    if not Path(args.video).exists():
        sys.exit(f"ERROR: file not found: {args.video}")
    try:
        from scenedetect import open_video, SceneManager
        from scenedetect.detectors import ContentDetector
    except ImportError as e:
        sys.exit(f"ERROR: scenedetect unavailable ({e}). Run bash scripts/install_tools.sh")

    video = open_video(args.video)
    sm = SceneManager()
    sm.add_detector(ContentDetector(threshold=args.threshold,
                                    min_scene_len=args.min_scene_len))
    sm.detect_scenes(video, show_progress=False)
    scene_list = sm.get_scene_list()
    scenes = []
    for i, (start, end) in enumerate(scene_list, 1):
        scenes.append({"index": i, "start_s": round(start.get_seconds(), 3),
                       "end_s": round(end.get_seconds(), 3),
                       "start": fmt(start.get_seconds()), "end": fmt(end.get_seconds())})
    out = Path(args.out) if args.out else Path(args.video).with_suffix(".scenes.json")
    out.write_text(json.dumps({"file": args.video, "threshold": args.threshold,
                               "scenes": scenes}, indent=2), encoding="utf-8")
    print(f"{len(scenes)} scene(s) in {args.video}:")
    for s in scenes:
        print(f"  {s['index']:>3}. {s['start']} -> {s['end']}  ({s['end_s']-s['start_s']:.1f}s)")
    print(f"JSON -> {out}")


if __name__ == "__main__":
    main()
