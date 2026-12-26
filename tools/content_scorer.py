#!/usr/bin/env python3
"""The seven-dimension score for a TikTok draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the spoken hook. Optional lines
"On screen: ..." and "Caption: ..." are read as those parts; the
rest is the script body, one beat per line.

Scores estimate quality against written criteria. They do not
predict views, sales, or distribution.

Usage:
    python3 tools/content_scorer.py draft.txt --type video --keywords "logo price,pricing template"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["video", "hook", "caption", "live", "shop", "series",
         "reply", "generic"]

FIXES = {
    "length": "Cut the spoken hook to 5-12 words. It must land inside "
              "the first two seconds.",
    "specificity": "Add the concrete thing: a number you own, a name, "
                   "or the exact object in frame one.",
    "stakes": "Name what is at stake: a cost, a mistake, a negation. "
              "Tension is what stops the thumb.",
    "frontload": "Move the payload word earlier. Position nine is "
                 "after the swipe.",
    "address": "Aim the hook at one viewer in one situation, not at "
               "everyone scrolling.",
    "value": "Add the thing only this video gives: a demonstration, "
             "a number, a worked example.",
    "clarity": "One idea per beat, shorter sentences. A stranger "
               "should repeat it back after one watch.",
    "originality": "Put the thing only you can say in it: your "
                   "number, your mistake, your position.",
    "structure": "Hold the shape: hook, stake, body, payoff. Name "
                 "the payoff before the end.",
    "pacing": "Beats under four seconds. Merge or cut any beat that "
              "only transitions.",
    "open_loop": "Name something early that resolves near the end, "
                 "and make sure it actually resolves.",
    "information_density": "Every beat adds a fact, turn or "
                           "demonstration. Cut restatements.",
    "loop": "Echo the hook in the last line so a rewatch feels "
            "seamless, without withholding the payoff.",
    "discussion": "Take a point of view somebody would argue with "
                  "fairly in the comments.",
    "relevance": "Aim at the stated audience. Name their situation "
                 "in the first two beats.",
    "interaction": "One ask, matched to the job: comment, save, "
                   "share, follow, LIVE or Shop.",
    "shareability": "Give viewers a line they would send to one "
                    "specific person.",
    "keyword": "Put the words viewers type into TikTok search in "
               "the caption and on-screen text, as plain language.",
    "topic_relevance": "Answer what the searcher typed, in the "
                       "words they typed it.",
    "discoverability": "Move searchable words early in the caption, "
                       "where they are read first.",
    "naturalness": "A few specific hashtags. Cut the wall; plain "
                   "language carries search.",
    "voice": "Match voice.md: pace, contractions, register, words "
             "used and avoided.",
    "consistency": "Make it sound like the same account as the last "
                   "five videos.",
    "positioning": "Reinforce the stated position instead of "
                   "drifting with the day's trend.",
    "claims_safety": "Remove any claim outside the allowed set and "
                     "any number you cannot source.",
    "cta": "Name one clear next step that matches the video's job.",
    "intent": "Write for a deciding viewer: demonstration, price "
              "honesty, who it is not for.",
    "audience_fit": "Fit the ask to this segment at this account "
                    "size.",
    "path": "Make the next step frictionless: profile, playlist, "
            "LIVE or Shop, named plainly.",
}

GREETINGS = ("hi ", "hello", "hey ", "good morning", "good evening",
             "welcome back", "in this video", "today i", "just sharing")
BAIT = ("like if", "follow for follow", "comment yes", "agree?",
        "watch till the end", "wait for it", "you won't believe",
        "part 2 if this blows up")
ASKS = ("comment", "save this", "share", "follow", "link in bio",
        "pinned", "playlist", "live", "shop", "profile",
        "what ", "which ", "how ", "when ", "where ", "why ")
CONCRETE = (r"\b(template|clause|invoice|contract|price|client|"
            r"example|step|checklist|screen|result|mistake|cost|"
            r"hour|week|day|name|setting|button|demo)\b")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_brand(brand_dir):
    out = {"never": [], "prohibited": [], "signature": []}

    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]

    grab("voice.md", "Words I would never say out loud", "never")
    grab("voice.md", "Signature phrases", "signature")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out


def signals(text, first, keywords):
    low = text.lower()
    words = re.findall(r"[A-Za-z']+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    first_words = re.findall(r"[A-Za-z']+", first)
    return {
        "low": low,
        "words": len(words),
        "avg_sent": (len(words) / len(sentences)) if sentences else 99,
        "asks": sum(1 for a in ASKS if a in low),
        "hashtags": len(re.findall(r"#\w+", text)),
        "has_number": bool(re.search(r"\d", text)),
        "first_number": bool(re.search(r"\d", first)),
        "first_words": len(first_words),
        "question": "?" in text,
        "keyword_hits": sum(1 for k in keywords if k and k in low),
        "keyword_first": sum(1 for k in keywords
                             if k and k in first.lower()),
        "greeting": first.lower().startswith(GREETINGS),
        "bait": any(b in low for b in BAIT),
        "lines": len([l for l in text.splitlines() if l.strip()]),
        "concrete": len(re.findall(CONCRETE, low)),
        "url": bool(re.search(r"https?://|www\.", low)),
        "echo": bool(first_words and
                     first_words[-1].lower() in
                     text.strip().lower().rsplit("\n", 1)[-1]),
    }


def component_score(name, sig):
    s = sig
    if name == "length":
        v = 95 if 5 <= s["first_words"] <= 12 else \
            70 if s["first_words"] <= 16 else 40
        if s["greeting"]:
            v = min(v, 25)
    elif name == "specificity":
        v = 25 + (45 if s["first_number"] else 0) + \
            min(30, s["concrete"] * 10)
    elif name == "stakes":
        v = 40 + (35 if any(w in s["low"] for w in
                            ("stop", "never", "mistake", "cost",
                             "wrong", "lost", "failed")) else 0) + \
            (15 if s["has_number"] else 0)
    elif name == "frontload":
        v = 85 if s["first_words"] <= 10 else 60 if \
            s["first_words"] <= 14 else 35
    elif name == "address":
        v = 45 + (30 if any(w in s["low"] for w in
                            ("you ", "your ")) else 0) + \
            (15 if s["keyword_hits"] else 0)
    elif name == "value":
        v = 35 + min(40, s["concrete"] * 10) + \
            (25 if s["has_number"] else 0)
    elif name == "clarity":
        v = 90 if s["avg_sent"] <= 14 else 70 if \
            s["avg_sent"] <= 20 else 45
    elif name == "originality":
        v = 40 + (30 if s["has_number"] else 0) + \
            (20 if any(w in s["low"] for w in ("i ", "my ", "we "))
             else 0)
    elif name == "structure":
        v = 50 + (25 if s["lines"] >= 4 else 0) + \
            (15 if s["asks"] else 0)
    elif name == "pacing":
        v = 80 if s["lines"] >= 4 else 55 if s["lines"] >= 3 else 40
    elif name == "open_loop":
        v = 45 + (30 if s["question"] else 0) + \
            (15 if s["lines"] >= 4 else 0)
    elif name == "information_density":
        ratio = s["words"] / max(1, s["lines"])
        v = 80 if 4 <= ratio <= 22 else 55
    elif name == "loop":
        v = 75 if s["echo"] else 45
    elif name == "discussion":
        v = 40 + (35 if s["question"] else 0) + \
            (15 if any(w in s["low"] for w in
                       ("wrong", "instead", "stop", "never")) else 0)
    elif name == "relevance":
        v = 50 + (30 if s["keyword_hits"] else 0) + \
            min(20, s["concrete"] * 5)
    elif name == "interaction":
        v = 85 if s["asks"] == 1 else 65 if s["asks"] == 2 else \
            35 if s["asks"] == 0 else 45
        if s["bait"]:
            v -= 30
    elif name == "shareability":
        v = 45 + (25 if s["first_words"] <= 12 else 0) + \
            (20 if s["has_number"] else 0)
    elif name == "keyword":
        v = 30 + min(60, s["keyword_hits"] * 30)
    elif name == "topic_relevance":
        v = 40 + min(50, s["keyword_hits"] * 25)
    elif name == "discoverability":
        v = 35 + min(55, s["keyword_first"] * 35)
    elif name == "naturalness":
        v = 90 if s["hashtags"] <= 3 else 65 if \
            s["hashtags"] <= 5 else 30
    elif name == "voice":
        v = 70
    elif name == "consistency":
        v = 70
    elif name == "positioning":
        v = 55 + (25 if s["keyword_hits"] else 0)
    elif name == "claims_safety":
        v = 90
    elif name == "cta":
        v = 85 if s["asks"] >= 1 else 20
    elif name == "intent":
        v = 45 + (30 if s["concrete"] else 0) + \
            (15 if s["has_number"] else 0)
    elif name == "audience_fit":
        v = 55 + (25 if s["keyword_hits"] else 0)
    elif name == "path":
        v = 40 + (40 if any(w in s["low"] for w in
                            ("profile", "pinned", "playlist",
                             "live", "shop", "bio")) else 0)
    else:
        v = 50
    return max(0, min(100, round(v)))


def score(text, dtype="video", keywords=None, dims=None, brand=None):
    keywords = [k.strip().lower() for k in (keywords or []) if k.strip()]
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    first = lines[0] if lines else ""
    sig = signals(text, first, keywords)
    brand = brand or {"never": [], "prohibited": [], "signature": []}
    fails, warns = [], []
    if "{{" in text:
        fails.append("Unfilled placeholder. Ask the user for the real "
                     "value, or cut the sentence.")
    for phrase in brand["prohibited"]:
        if phrase and phrase in sig["low"]:
            fails.append("Prohibited claim: %r. Remove it." % phrase)
    for word in brand["never"]:
        if word and re.search(r"\b" + re.escape(word) + r"\b",
                              sig["low"]):
            fails.append("Off-limits word: %r." % word)
    if sig["greeting"]:
        warns.append("Greeting opener. Start at second six; cut the "
                     "greeting.")
    if sig["hashtags"] > 5:
        warns.append("Hashtag wall. A few specific tags describe the "
                     "video; a wall describes nothing.")
    if sig["bait"]:
        warns.append("Engagement bait detected. Ask a real question "
                     "or none.")
    if sig["url"] and dtype in ("caption", "video"):
        warns.append("Link in the caption body. Name the path "
                     "instead: profile, playlist, LIVE or Shop.")
    dimensions = {}
    overall = 0.0
    weakest = None
    for dname, spec in dims["scores"].items():
        comps = {}
        dscore = 0.0
        for cname, cspec in spec["components"].items():
            value = component_score(cname, sig)
            if cname == "claims_safety" and fails:
                value = 0
            if cname == "voice" and brand["signature"] and \
                    any(p in sig["low"] for p in brand["signature"]):
                value = min(100, value + 15)
            comps[cname] = {"label": cspec["label"], "score": value,
                            "weight": cspec["weight"]}
            dscore += value * cspec["weight"]
            if weakest is None or value < weakest["score"]:
                weakest = {"dimension": dname, "component": cname,
                           "label": cspec["label"], "score": value,
                           "fix": FIXES.get(cname, "Rewrite this "
                                                   "component.")}
        dimensions[dname] = {"label": spec["label"],
                             "score": round(dscore, 1),
                             "weight": spec["weight"],
                             "components": comps}
        overall += dscore * spec["weight"]
    overall = round(overall, 1)
    verdict = "WEAK"
    for name, rule in sorted(dims["verdicts"].items(),
                             key=lambda kv: -kv[1]["min"]):
        if overall >= rule["min"]:
            verdict = name
            break
    return {"type": dtype, "overall": overall, "verdict": verdict,
            "dimensions": dimensions, "weakest": weakest,
            "fails": fails, "warns": warns}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-",
                    help="draft file, or - for stdin")
    ap.add_argument("--type", default="video", choices=TYPES)
    ap.add_argument("--keywords", default="",
                    help="comma-separated search words")
    ap.add_argument("--brand", default=DEFAULT_BRAND)
    ap.add_argument("--dimensions", default=DEFAULT_DIMS)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    dims = json.load(open(args.dimensions, encoding="utf-8"))
    result = score(text, args.type, args.keywords.split(","),
                   dims, parse_brand(args.brand))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Overall: %.1f  %s  (%s)"
              % (result["overall"], result["verdict"], result["type"]))
        for dname, d in result["dimensions"].items():
            print("  %-12s %5.1f" % (d["label"], d["score"]))
        w = result["weakest"]
        print("Weakest: %s (%s) %d" % (w["label"], w["dimension"],
                                       w["score"]))
        print("Fix: %s" % w["fix"])
        for f in result["fails"]:
            print("FAIL: %s" % f)
        for f in result["warns"]:
            print("WARN: %s" % f)
    return 1 if result["fails"] else 0


if __name__ == "__main__":
    sys.exit(main())
