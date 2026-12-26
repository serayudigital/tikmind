#!/usr/bin/env python3
"""Rank TikTok trends and sounds you collected by hand.

Input TSV columns: trend, type, age_hours, posts_seen, momentum
(1-5, your read), pillar (optional). Nothing is scraped, and
nothing here claims what TikTok will distribute. Freshness decays,
crowding costs, pillar fit decides whether joining is honest.

Usage:
    python3 tools/trend_analyzer.py trends.tsv --pillars "pricing,freelance"
"""
import argparse
import csv
import io
import json
import math
import sys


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
            row = {"trend": r.get("trend", "?"),
                   "type": r.get("type", "?"),
                   "age_hours": float(r.get("age_hours") or 0),
                   "posts_seen": float(r.get("posts_seen") or 0),
                   "momentum": float(r.get("momentum") or 3),
                   "pillar": (r.get("pillar") or "").strip().lower()}
        except (TypeError, ValueError):
            continue
        rows.append(row)
    return rows


def score(row, pillars):
    freshness = 100 * math.exp(-row["age_hours"] / 72.0)
    crowding = max(0.0, 100 - row["posts_seen"] * 4)
    momentum = max(0.0, min(100.0, row["momentum"] * 20))
    fit = 100.0 if pillars and row["pillar"] in pillars else \
        40.0 if pillars else 60.0
    total = (freshness * 0.35 + momentum * 0.3 + crowding * 0.15
             + fit * 0.2)
    if total >= 65 and fit >= 100:
        verdict = "join today or not at all"
    elif total >= 50:
        verdict = "adapt only with an honest angle"
    else:
        verdict = "skip"
    return dict(row, freshness=round(freshness, 1),
                crowding=round(crowding, 1),
                momentum_score=round(momentum, 1),
                pillar_fit=fit, score=round(total, 1),
                verdict=verdict)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--pillars", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    rows = parse(read_input(args.input))
    if not rows:
        print("No usable rows.", file=sys.stderr)
        return 2
    pillars = [p.strip().lower() for p in args.pillars.split(",")
               if p.strip()]
    ranked = sorted((score(r, pillars) for r in rows),
                    key=lambda r: -r["score"])
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%5.1f  %-28s %-10s age=%gh seen=%g  %s"
                  % (r["score"], r["trend"], r["type"],
                     r["age_hours"], r["posts_seen"], r["verdict"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
