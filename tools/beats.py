#!/usr/bin/env python3
"""Beat pacing for a TikTok script or LIVE run of show.

Splits a draft into beats (one per line, or separated by ---),
estimates spoken seconds per beat, and flags beats over four
seconds and transition-only beats. For a LIVE, each block is a
segment and --wpm/--target size the session.

Usage:
    python3 tools/beats.py script.txt
    python3 tools/beats.py live.txt --wpm 130 --target 1800
"""
import argparse
import json
import re
import sys

TRANSITIONS = ("so anyway", "moving on", "next up", "as i said",
               "like i mentioned", "before we start")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_beats(text):
    if re.search(r"^\s*---\s*$", text, re.M):
        parts = re.split(r"^\s*---\s*$", text, flags=re.M)
        return [p.strip().replace("\n", " ") for p in parts if p.strip()]
    return [l.strip() for l in text.splitlines() if l.strip()]


def analyze(text, wpm=150):
    beats = []
    for i, beat in enumerate(split_beats(text), 1):
        words = len(re.findall(r"[A-Za-z']+", beat))
        seconds = round(words / wpm * 60, 1)
        flags = []
        if seconds > 4:
            flags.append("over 4s")
        if beat.lower().startswith(TRANSITIONS):
            flags.append("transition-only")
        if words == 0:
            flags.append("no spoken words")
        beats.append({"n": i, "text": beat, "words": words,
                      "seconds": seconds, "flags": flags})
    total = round(sum(b["seconds"] for b in beats), 1)
    return {"beats": beats, "total_seconds": total,
            "long_beats": sum(1 for b in beats
                              if "over 4s" in b["flags"])}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--wpm", type=int, default=150)
    ap.add_argument("--target", type=int, default=0,
                    help="target total seconds, 0 for none")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    result = analyze(text, args.wpm)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for b in result["beats"]:
            flag = ("  [" + ", ".join(b["flags"]) + "]") \
                if b["flags"] else ""
            print("%2d  %4.1fs  %s%s"
                  % (b["n"], b["seconds"], b["text"][:70], flag))
        print("Total: %.1fs across %d beats, %d over 4s"
              % (result["total_seconds"], len(result["beats"]),
                 result["long_beats"]))
        if args.target:
            diff = result["total_seconds"] - args.target
            print("Target %ds: %+.1fs" % (args.target, diff))
    return 0


if __name__ == "__main__":
    sys.exit(main())
