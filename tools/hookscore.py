#!/usr/bin/env python3
"""Rank spoken TikTok hooks on five properties.

Properties: length, specificity, stakes, frontload, address.
Classification uses shared/knowledge/hooks.json. Scores estimate
quality against written criteria; they do not predict views.

Usage:
    python3 tools/hookscore.py hooks.txt
    python3 tools/hookscore.py --hook "I stopped charging by the hour."
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOKS = os.path.join(REPO, "shared", "knowledge", "hooks.json")
GREETINGS = ("hi ", "hello", "hey ", "good morning", "welcome back",
             "in this video", "today i", "just sharing")
STAKES = ("stop", "never", "mistake", "cost", "wrong", "lost",
          "failed", "embarrassed", "wasted", "ruined")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def classify(hook, spec):
    by_name = {h["name"]: h for h in spec.get("hooks", [])}
    for name in spec.get("classify_order", []):
        h = by_name.get(name, {})
        pattern = h.get("match") or h.get("regex")
        if pattern:
            try:
                if re.search(pattern, hook, re.I):
                    return name
            except re.error:
                continue
    return "Unclassified"


def score_hook(hook, spec=None):
    words = re.findall(r"[A-Za-z']+", hook)
    low = hook.lower()
    greeting = low.startswith(GREETINGS)
    length = 95 if 5 <= len(words) <= 12 else \
        70 if len(words) <= 16 else 40
    if greeting:
        length = min(length, 25)
    specificity = 25 + (45 if re.search(r"\d", hook) else 0) + \
        (20 if re.search(r"\b(invoice|template|clause|price|screen|"
                         r"setting|client|mistake)\b", low) else 0)
    stakes = 40 + (40 if any(w in low for w in STAKES) else 0) + \
        (10 if "?" in hook else 0)
    frontload = 85 if len(words) <= 10 else 60 if \
        len(words) <= 14 else 35
    address = 45 + (35 if any(w in low for w in ("you ", "your "))
                    else 0)
    parts = {"length": length, "specificity": min(100, specificity),
             "stakes": min(100, stakes), "frontload": frontload,
             "address": min(100, address)}
    total = round(sum(parts.values()) / len(parts), 1)
    weakest = min(parts, key=parts.get)
    return {"hook": hook, "score": total, "parts": parts,
            "weakest": weakest,
            "family": classify(hook, spec) if spec else "Unclassified",
            "greeting": greeting}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--hook", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    spec = {}
    if os.path.exists(HOOKS):
        spec = json.load(open(HOOKS, encoding="utf-8"))
    if args.hook:
        hooks = [args.hook]
    else:
        hooks = [l.strip() for l in read_input(args.input).splitlines()
                 if l.strip()]
    if not hooks:
        print("No hooks.", file=sys.stderr)
        return 2
    ranked = sorted((score_hook(h, spec) for h in hooks),
                    key=lambda r: -r["score"])
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%5.1f  %-16s weakest=%s  %s"
                  % (r["score"], r["family"], r["weakest"], r["hook"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
