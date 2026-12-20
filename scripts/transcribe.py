#!/usr/bin/env python3
"""Transcribe a video/audio file with faster-whisper (CPU, int8).

Outputs sidecar files next to the source (or in --out-dir):
  <name>.srt  <name>.vtt  <name>.txt  <name>.json   (timestamped segments)

Examples:
  python scripts/transcribe.py interview.mp4                     # auto language, 'small' model
  python scripts/transcribe.py interview.mp4 --model medium --language en
  python scripts/transcribe.py interview.mp4 --model tiny        # quick smoke test
  python scripts/transcribe.py interview.mp4 --model ./models/whisper-small  # local weights

First run downloads model weights from Hugging Face (one-time, needs internet);
after that it runs fully offline. Timestamps are segment-level — always verify
opening/closing lines against the audio before finalizing clip timecodes.
"""
import argparse, json, sys
from pathlib import Path


def fmt_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def fmt_vtt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("media", help="video or audio file")
    ap.add_argument("--model", default="small",
                    help="model name (tiny/base/small/medium/large-v3) or local folder path")
    ap.add_argument("--language", default=None, help="e.g. en, hi (default: auto-detect)")
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--compute-type", default="int8")
    args = ap.parse_args()

    src = Path(args.media)
    if not src.exists():
        sys.exit(f"ERROR: file not found: {src}")
    out_dir = Path(args.out_dir) if args.out_dir else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = src.stem

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("ERROR: faster-whisper not installed. Run: bash scripts/install_tools.sh")

    print(f"Loading model '{args.model}' on {args.device}/{args.compute_type} "
          "(first run downloads weights once)...")
    try:
        model = WhisperModel(args.model, device=args.device,
                             compute_type=args.compute_type)
    except Exception as e:  # noqa: BLE001
        sys.exit(f"ERROR: could not load model '{args.model}': {e}\n"
                 "Hint: this sandbox blocks Hugging Face. On a machine with "
                 "internet, run once to cache weights, or pass --model <local-folder>.")

    segments, info = model.transcribe(str(src), language=args.language, vad_filter=True)
    segments = list(segments)
    print(f"Language: {info.language} (p={info.language_probability:.2f}) | "
          f"duration {info.duration:.1f}s | segments {len(segments)}")

    srt = out_dir / f"{stem}.srt"
    vtt = out_dir / f"{stem}.vtt"
    txt = out_dir / f"{stem}.txt"
    js = out_dir / f"{stem}.json"

    with srt.open("w", encoding="utf-8") as f:
        for i, s in enumerate(segments, 1):
            f.write(f"{i}\n{fmt_srt(s.start)} --> {fmt_srt(s.end)}\n{s.text.strip()}\n\n")
    with vtt.open("w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for s in segments:
            f.write(f"{fmt_vtt(s.start)} --> {fmt_vtt(s.end)}\n{s.text.strip()}\n\n")
    txt.write_text("\n".join(s.text.strip() for s in segments), encoding="utf-8")
    js.write_text(json.dumps({
        "file": str(src), "model": args.model,
        "language": info.language, "language_probability": info.language_probability,
        "duration_s": info.duration,
        "segments": [{"start": s.start, "end": s.end, "text": s.text.strip(),
                      "avg_logprob": s.avg_logprob} for s in segments],
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Wrote: {srt}\n       {vtt}\n       {txt}\n       {js}")
    print("Reminder: verify wording/timestamps against the audio; mark unclear words [unclear].")


if __name__ == "__main__":
    main()
