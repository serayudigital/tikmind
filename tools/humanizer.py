#!/usr/bin/env python3
"""The AI-fingerprint pass for TikTok scripts and captions.

Replaces slop words and stock phrases from
shared/knowledge/slop.json and reports what it changed. A prompt
to rewrite in your voice, not a disguise: facts, numbers and
position are never touched.

Usage:
    python3 tools/humanizer.py draft.txt
    python3 tools/humanizer.py draft.txt --report
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_slop(path=SLOP):
    if not os.path.exists(path):
        return []
    data = json.load(open(path, encoding="utf-8"))
    pairs = []
    for key in ("replacements", "phrases", "words",
                "stock_phrases", "slop"):
        for item in data.get(key, []):
            if isinstance(item, dict):
                src = item.get("phrase") or item.get("word") or \
                    item.get("from")
                dst = item.get("replacement", item.get("to", ""))
            else:
                src, dst = item, ""
            if src:
                pairs.append((src, dst or ""))
    return sorted(pairs, key=lambda p: -len(p[0]))


def humanize(text, pairs=None):
    pairs = load_slop() if pairs is None else pairs
    changes = []
    out = text
    for src, dst in pairs:
        pattern = re.compile(r"\b" + re.escape(src) + r"\b", re.I)
        found = pattern.findall(out)
        if found:
            out = pattern.sub(dst, out)
            changes.append({"from": src, "to": dst,
                            "count": len(found)})
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r" +([,.!?])", r"\1", out)
    return out, changes


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    out, changes = humanize(text)
    if args.json:
        print(json.dumps({"text": out, "changes": changes}, indent=2))
        return 0
    print(out)
    if args.report:
        print("\n--- changes ---", file=sys.stderr)
        for c in changes:
            print("%r -> %r x%d" % (c["from"], c["to"], c["count"]),
                  file=sys.stderr)
        if not changes:
            print("none", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
