#!/usr/bin/env python3
"""Rank likely clip moments in a transcript with BM25 keyword retrieval.

Retrieval aid for Phase 3 (not a virality oracle): give it the topics you care
about and it returns the transcript segments/windows that best match, with
timestamps, so a human can listen, verify context, and score A-G properly.

Inputs: transcribe.py JSON ({"segments":[{start,end,text}]}) or any .srt.
Windows merge neighbouring segments (wider --context = more standalone clip
candidates). Overlapping windows are de-duplicated keeping the best score.

Examples:
  python scripts/find_moments.py interview.json --query "prediction lab testing" --query "missing values"
  python scripts/find_moments.py interview.srt --query "water quality" --top 10 --context 2
"""
import argparse, json, re, sys
from pathlib import Path


def load_segments(path):
    p = Path(path)
    if p.suffix.lower() == ".json":
        data = json.loads(p.read_text(encoding="utf-8"))
        segs = data.get("segments", data if isinstance(data, list) else [])
        return [{"start": float(s["start"]), "end": float(s["end"]),
                 "text": str(s["text"]).strip()} for s in segs if str(s.get("text", "")).strip()]
    import pysrt
    return [{"start": s.start.total_seconds(), "end": s.end.total_seconds(),
             "text": " ".join(s.text.split())} for s in pysrt.open(str(p))]


def tokens(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:04.1f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("transcript", help="transcribe.py JSON or .srt file")
    ap.add_argument("--query", action="append", required=True,
                    help="topic keywords (repeatable), e.g. --query \"lab testing\"")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--context", type=int, default=1,
                    help="neighbour segments to merge into each candidate (default 1)")
    ap.add_argument("--out", default=None, help="JSON output path")
    args = ap.parse_args()

    segs = load_segments(args.transcript)
    if not segs:
        sys.exit("ERROR: no segments found in transcript")
    from rank_bm25 import BM25Okapi
    corpus = [tokens(s["text"]) for s in segs]
    bm25 = BM25Okapi(corpus)

    candidates = {}  # (start_idx,end_idx) -> best (score, query)
    for q in args.query:
        scores = bm25.get_scores(tokens(q))
        for i, score in enumerate(scores):
            if score <= 0:
                continue
            a, b = max(0, i - args.context), min(len(segs) - 1, i + args.context)
            key = (a, b)
            if key not in candidates or score > candidates[key][0]:
                candidates[key] = (float(score), q)
    ranked = sorted(candidates.items(), key=lambda kv: kv[1][0], reverse=True)[:args.top]

    out_rows = []
    print(f"{len(segs)} segments | ranked candidates:")
    for rank, ((a, b), (score, q)) in enumerate(ranked, 1):
        start, end = segs[a]["start"], segs[b]["end"]
        text = " ".join(segs[k]["text"] for k in range(a, b + 1))
        print(f"\n#{rank} score={score:.2f} query={q!r}  {fmt(start)} -> {fmt(end)} ({end-start:.1f}s)")
        print(f"   {text[:300]}")
        out_rows.append({"rank": rank, "score": round(score, 4), "query": q,
                         "start_s": round(start, 3), "end_s": round(end, 3),
                         "start": fmt(start), "end": fmt(end),
                         "segment_range": [a, b], "text": text})
    if args.out:
        Path(args.out).write_text(json.dumps(out_rows, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nJSON -> {args.out}")
    print("\nNext: listen to each window in the source, verify standalone context + "
          "qualifiers, then score A-G (Phase 3) before making any clip.")


if __name__ == "__main__":
    main()
