#!/usr/bin/env python3
"""Report the AI fingerprints in a TikTok draft, without rewriting.

Counts stock phrases, slop words, sentence rhythm uniformity and
hedging. Optionally compares two drafts. A flag is a prompt to
rewrite in your voice, not a verdict on authorship.

Usage:
    python3 tools/detector.py draft.txt
    python3 tools/detector.py draft.txt other.txt
"""
import argparse
import json
import os
import re
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import humanizer  # noqa: E402

HEDGES = ("perhaps", "arguably", "it is important to note",
          "in today's world", "when it comes to", "at the end of "
          "the day", "needless to say")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def detect(text):
    low = text.lower()
    pairs = humanizer.load_slop()
    slop_hits = []
    for src, _dst in pairs:
        n = len(re.findall(r"\b" + re.escape(src) + r"\b", low, re.I))
        if n:
            slop_hits.append({"phrase": src, "count": n})
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    lengths = [len(re.findall(r"[A-Za-z']+", s)) for s in sentences]
    uniformity = None
    if len(lengths) >= 3 and statistics.mean(lengths):
        uniformity = round(statistics.pstdev(lengths) /
                           statistics.mean(lengths), 3)
    hedges = sum(low.count(h) for h in HEDGES)
    words = max(1, len(re.findall(r"[A-Za-z']+", text)))
    slop_total = sum(h["count"] for h in slop_hits)
    flags = []
    if slop_total:
        flags.append("%d slop phrase(s) to replace" % slop_total)
    if uniformity is not None and uniformity < 0.25:
        flags.append("sentence rhythm is uniform (%.3f); vary it "
                     "the way speech goes" % uniformity)
    if hedges:
        flags.append("%d hedge(s) to cut" % hedges)
    return {"words": words, "slop_hits": slop_hits,
            "slop_total": slop_total,
            "slop_per_100_words": round(slop_total * 100 / words, 2),
            "rhythm_uniformity": uniformity, "hedges": hedges,
            "flags": flags}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    results = []
    for path in args.inputs:
        text = read_input(path)
        if not text.strip():
            print("No input in %s." % path, file=sys.stderr)
            return 2
        results.append(dict(file=path, **detect(text)))
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print("%s: %d words, slop %d (%.2f/100 words), rhythm %s, "
                  "hedges %d"
                  % (r["file"], r["words"], r["slop_total"],
                     r["slop_per_100_words"], r["rhythm_uniformity"],
                     r["hedges"]))
            for f in r["flags"]:
                print("  flag: " + f)
            if not r["flags"]:
                print("  no fingerprints flagged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
