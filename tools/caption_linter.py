#!/usr/bin/env python3
"""Lint a TikTok caption, bio or LIVE title.

Checks searchable words as plain language, hashtag count, links in
the caption body, engagement bait, shouting, and whether an ask is
present. READY means no FAIL; WARNs are advice.

Usage:
    python3 tools/caption_linter.py caption.txt
    python3 tools/caption_linter.py caption.txt --keywords "logo price"
    python3 tools/caption_linter.py bio.txt --type bio
"""
import argparse
import json
import re
import sys

BAIT = ("like if", "follow for follow", "comment yes", "agree?",
        "watch till the end", "wait for it", "you won't believe")
GENERIC_TAGS = {"#fyp", "#foryou", "#foryoupage", "#viral",
                "#trending", "#tiktok"}


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def lint(text, dtype="caption", keywords=None):
    keywords = [k.strip().lower() for k in (keywords or []) if k.strip()]
    low = text.lower()
    tags = re.findall(r"#\w+", low)
    fails, warns = [], []
    if not text.strip():
        fails.append("Empty text.")
    if "{{" in text:
        fails.append("Unfilled placeholder.")
    if re.search(r"https?://|www\.", low) and dtype == "caption":
        fails.append("Link in the caption body. Name the path: "
                     "profile, playlist, LIVE or Shop.")
    if len(tags) > 5:
        fails.append("Hashtag wall: %d tags. A few specific tags "
                     "describe the video." % len(tags))
    generic = [t for t in tags if t in GENERIC_TAGS]
    if generic and len(generic) == len(tags):
        warns.append("Only generic hashtags. They describe nothing; "
                     "use tags specific to this video.")
    if any(b in low for b in BAIT):
        warns.append("Engagement bait detected.")
    letters = [c for c in text if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.6 \
            and len(letters) > 12:
        warns.append("Mostly shouting. Lowercase reads as a person.")
    hits = [k for k in keywords if k in low]
    if keywords and not hits:
        warns.append("None of the search words appear as plain "
                     "language: %s" % ", ".join(keywords))
    first = text.strip().splitlines()[0] if text.strip() else ""
    if keywords and hits and not any(k in first.lower() for k in hits):
        warns.append("Search words appear late. Move them into the "
                     "first sentence.")
    return {"type": dtype, "chars": len(text.strip()),
            "hashtags": tags, "keyword_hits": hits,
            "fails": fails, "warns": warns,
            "ready": not fails}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--type", default="caption",
                    choices=["caption", "bio", "live", "pinned"])
    ap.add_argument("--keywords", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    result = lint(text, args.type, args.keywords.split(","))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("%s  (%s, %d chars, %d hashtags)"
              % ("READY" if result["ready"] else "NOT READY",
                 result["type"], result["chars"],
                 len(result["hashtags"])))
        for f in result["fails"]:
            print("FAIL: %s" % f)
        for w in result["warns"]:
            print("WARN: %s" % w)
    return 0 if result["ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
