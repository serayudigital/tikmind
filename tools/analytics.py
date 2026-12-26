#!/usr/bin/env python3
"""Read your own TikTok metrics back as a decision.

Input TSV columns: date, format, hook, views, likes, comments,
shares, saves, follows, and optionally score. Copied by hand from
your own analytics. Rates are per thousand views, formats are
compared inside your account only, and small samples are named
as such. There is no benchmark in here, because none is published.

Usage:
    python3 tools/analytics.py videos.tsv
    python3 tools/analytics.py videos.tsv --out report.md
"""
import argparse
import csv
import io
import json
import statistics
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
            row = {"date": r.get("date", ""), "format": r.get("format", "?"),
                   "hook": r.get("hook", "")}
            for k in ("views", "likes", "comments", "shares",
                      "saves", "follows"):
                row[k] = float(r.get(k) or 0)
            row["score"] = float(r["score"]) if r.get("score") else None
        except (TypeError, ValueError):
            continue
        if row["views"] > 0:
            rows.append(row)
    return rows


def rates(row):
    per = 1000.0 / row["views"]
    return {k: round(row[k] * per, 2)
            for k in ("likes", "comments", "shares", "saves",
                      "follows")}


def analyze(rows):
    if not rows:
        return {"videos": 0, "formats": {}, "notes":
                ["No usable rows. Check the TSV columns."]}
    formats = {}
    for row in rows:
        formats.setdefault(row["format"], []).append(row)
    summary = {}
    for fmt, group in formats.items():
        entry = {"videos": len(group),
                 "median_views": statistics.median(
                     g["views"] for g in group)}
        for k in ("likes", "comments", "shares", "saves", "follows"):
            entry[k + "_per_1k"] = round(statistics.median(
                rates(g)[k] for g in group), 2)
        summary[fmt] = entry
    notes = []
    if len(rows) < 6:
        notes.append("Small sample: %d videos. Treat every pattern "
                     "as a hint, not a finding." % len(rows))
    scored = [r for r in rows if r["score"] is not None]
    hook_verdict = None
    if len(scored) >= 6:
        med = statistics.median(r["score"] for r in scored)
        hi = [rates(r)["saves"] for r in scored if r["score"] >= med]
        lo = [rates(r)["saves"] for r in scored if r["score"] < med]
        if hi and lo:
            hook_verdict = {
                "high_score_saves_per_1k": round(statistics.median(hi), 2),
                "low_score_saves_per_1k": round(statistics.median(lo), 2)}
    best_saves = max(summary, key=lambda f: summary[f]["saves_per_1k"])
    best_comments = max(summary,
                        key=lambda f: summary[f]["comments_per_1k"])
    return {"videos": len(rows), "formats": summary,
            "best_for_saves": best_saves,
            "best_for_comments": best_comments,
            "hook_verdict": hook_verdict, "notes": notes}


def report(result):
    lines = ["# TikTok analytics, read back", ""]
    lines.append("Videos: %d" % result["videos"])
    for fmt, e in sorted(result["formats"].items()):
        lines.append("- %s: %d videos, median views %s, saves/1k %s, "
                     "comments/1k %s, shares/1k %s, follows/1k %s"
                     % (fmt, e["videos"], e["median_views"],
                        e["saves_per_1k"], e["comments_per_1k"],
                        e["shares_per_1k"], e["follows_per_1k"]))
    if result["formats"]:
        lines.append("")
        lines.append("Best format for saves: %s"
                     % result["best_for_saves"])
        lines.append("Best format for comments: %s"
                     % result["best_for_comments"])
    if result["hook_verdict"]:
        lines.append("Hook scores: high half saves/1k %s versus low "
                     "half %s."
                     % (result["hook_verdict"]
                        ["high_score_saves_per_1k"],
                        result["hook_verdict"]
                        ["low_score_saves_per_1k"]))
    for n in result["notes"]:
        lines.append("Note: " + n)
    lines.append("")
    lines.append("Compared inside this account only. No benchmark "
                 "exists to compare against, so none is used.")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--out", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    rows = parse(read_input(args.input))
    result = analyze(rows)
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    text = report(result)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print("Wrote " + args.out)
    else:
        print(text, end="")
    return 0 if rows else 2


if __name__ == "__main__":
    sys.exit(main())
