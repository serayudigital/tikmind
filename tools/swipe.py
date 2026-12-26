#!/usr/bin/env python3
"""Rank collected TikTok videos against each author's own baseline.

Input TSV columns: author, format, hook, views, likes, comments,
shares, saves. Collected by hand from your feed, search and
comments; nothing is scraped. An outlier is a video that beat its
own author's median views, so small accounts are not buried.

Usage:
    python3 tools/swipe.py captured.tsv
    python3 tools/swipe.py captured.tsv --out swipe.md
"""
import argparse
import csv
import io
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hookscore  # noqa: E402


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse(text):
    rows = []
    reader = csv.DictReader(io.StringIO(text), delimiter="\t")
    for r in reader:
        try:
            row = {"author": r.get("author", "?"),
                   "format": r.get("format", "?"),
                   "hook": r.get("hook", "")}
            for k in ("views", "likes", "comments", "shares", "saves"):
                row[k] = float(r.get(k) or 0)
        except (TypeError, ValueError):
            continue
        if row["views"] > 0:
            rows.append(row)
    return rows


def rank(rows):
    by_author = {}
    for row in rows:
        by_author.setdefault(row["author"], []).append(row["views"])
    medians = {a: statistics.median(v) for a, v in by_author.items()}
    spec = {}
    if os.path.exists(hookscore.HOOKS):
        spec = json.load(open(hookscore.HOOKS, encoding="utf-8"))
    ranked = []
    for row in rows:
        multiple = row["views"] / medians[row["author"]] \
            if medians[row["author"]] else 0
        ranked.append(dict(row, multiple=round(multiple, 2),
                           author_median=medians[row["author"]],
                           family=hookscore.classify(row["hook"], spec),
                           saves_per_1k=round(
                               row["saves"] * 1000 / row["views"], 2)))
    return sorted(ranked, key=lambda r: -r["multiple"])


def report(ranked):
    lines = ["# Swipe file, ranked by outlier multiple", ""]
    for r in ranked:
        lines.append("- %.2fx  @%s  %s  [%s]  saves/1k %s  %s"
                     % (r["multiple"], r["author"], r["format"],
                        r["family"], r["saves_per_1k"], r["hook"]))
    lines.append("")
    lines.append("Multiple is views over the author's own median in "
                 "this collection. Study the hook family and the "
                 "first frame, not the topic alone.")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--out", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    rows = parse(read_input(args.input))
    if not rows:
        print("No usable rows.", file=sys.stderr)
        return 2
    ranked = rank(rows)
    if args.json:
        print(json.dumps(ranked, indent=2))
        return 0
    text = report(ranked)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print("Wrote " + args.out)
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
