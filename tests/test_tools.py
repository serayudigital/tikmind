#!/usr/bin/env python3
"""62 tests over the 9 tools and the pack itself.

Standard library only. Run: python3 tests/test_tools.py
"""
import glob
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, load_tool, run_tool, temp_file  # noqa: E402

scorer = load_tool("content_scorer")
hookscore = load_tool("hookscore")
linter = load_tool("caption_linter")
beats = load_tool("beats")
analytics = load_tool("analytics")
swipe = load_tool("swipe")
trend = load_tool("trend_analyzer")
humanizer = load_tool("humanizer")
detector = load_tool("detector")

DIMS = json.load(open(os.path.join(
    REPO, "intelligence", "scoring", "dimensions.json")))
GOOD = ("I stopped charging by the hour after one invoice "
        "embarrassed me.\n"
        "On screen: The invoice that changed my pricing\n"
        "Here is the clause that caused it, on screen now.\n"
        "This template replaced it for every logo project.\n"
        "What line on your invoice would embarrass you?\n"
        "Caption: logo price without charging by the hour, "
        "full breakdown pinned on my profile #freelancepricing")
TSV = ("date\tformat\thook\tviews\tlikes\tcomments\tshares\t"
       "saves\tfollows\tscore\n"
       "2026-12-01\tdemo\tHook one\t10000\t500\t40\t30\t200\t25\t80\n"
       "2026-12-02\tdemo\tHook two\t8000\t400\t32\t24\t160\t20\t78\n"
       "2026-12-03\tdemo\tHook three\t12000\t600\t48\t36\t240\t30\t82\n"
       "2026-12-04\ttalk\tHook four\t9000\t450\t90\t10\t45\t12\t55\n"
       "2026-12-05\ttalk\tHook five\t7000\t350\t70\t8\t35\t9\t52\n"
       "2026-12-06\ttalk\tHook six\t11000\t550\t110\t12\t55\t14\t58\n")


class TestScorer(unittest.TestCase):
    def test_good_draft_scores_solid_or_better(self):
        r = scorer.score(GOOD, "video", ["logo price"], DIMS)
        self.assertGreaterEqual(r["overall"], 60)
        self.assertEqual(r["fails"], [])

    def test_seven_dimensions_present(self):
        r = scorer.score(GOOD, "video", [], DIMS)
        self.assertEqual(len(r["dimensions"]), 7)

    def test_weakest_named_with_fix(self):
        r = scorer.score(GOOD, "video", [], DIMS)
        self.assertIn("label", r["weakest"])
        self.assertTrue(r["weakest"]["fix"])

    def test_placeholder_fails(self):
        r = scorer.score("Hook line here.\nPrice is {{your price}}.",
                         "video", [], DIMS)
        self.assertTrue(r["fails"])

    def test_prohibited_claim_fails(self):
        brand = {"never": [], "prohibited": ["guaranteed results"],
                 "signature": []}
        r = scorer.score("This gives guaranteed results fast.",
                         "video", [], DIMS, brand)
        self.assertTrue(any("Prohibited" in f for f in r["fails"]))

    def test_never_word_fails(self):
        brand = {"never": ["leverage"], "prohibited": [],
                 "signature": []}
        r = scorer.score("Leverage this pricing trick today.",
                         "video", [], DIMS, brand)
        self.assertTrue(any("Off-limits" in f for f in r["fails"]))

    def test_greeting_warns(self):
        r = scorer.score("Hi guys welcome back to my channel today.",
                         "video", [], DIMS)
        self.assertTrue(any("Greeting" in w for w in r["warns"]))

    def test_hashtag_wall_warns(self):
        r = scorer.score(GOOD + " #a #b #c #d #e #f", "video", [],
                         DIMS)
        self.assertTrue(any("Hashtag" in w for w in r["warns"]))

    def test_link_in_caption_warns(self):
        r = scorer.score(GOOD + "\nhttps://example.com/x", "caption",
                         [], DIMS)
        self.assertTrue(any("Link" in w for w in r["warns"]))

    def test_cli_exit_zero_on_good(self):
        path = temp_file(GOOD)
        r = run_tool("content_scorer", [path, "--type", "video",
                                        "--keywords", "logo price"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Weakest:", r.stdout)

    def test_cli_exit_one_on_fail(self):
        path = temp_file("Hook.\n{{your number}}")
        r = run_tool("content_scorer", [path])
        self.assertEqual(r.returncode, 1)

    def test_cli_json(self):
        path = temp_file(GOOD)
        r = run_tool("content_scorer", [path, "--json"])
        data = json.loads(r.stdout)
        self.assertIn("dimensions", data)

    def test_cli_no_input_exit_two(self):
        r = run_tool("content_scorer", ["-"], stdin="")
        self.assertEqual(r.returncode, 2)


class TestHookscore(unittest.TestCase):
    def test_specific_hook_beats_greeting(self):
        good = hookscore.score_hook(
            "I stopped charging by the hour after one invoice.")
        bad = hookscore.score_hook(
            "Hi guys welcome back, today we will talk about pricing "
            "and many other things in this video.")
        self.assertGreater(good["score"], bad["score"])

    def test_greeting_caps_length(self):
        r = hookscore.score_hook("Hello everyone, welcome back.")
        self.assertLessEqual(r["parts"]["length"], 25)
        self.assertTrue(r["greeting"])

    def test_weakest_named(self):
        r = hookscore.score_hook("Pricing tips for designers.")
        self.assertIn(r["weakest"], r["parts"])

    def test_cli_ranks(self):
        path = temp_file("Pricing tips.\n"
                         "Three settings I changed before my first "
                         "LIVE.\n")
        r = run_tool("hookscore", [path])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Three settings", r.stdout.splitlines()[0])

    def test_cli_single_hook_json(self):
        r = run_tool("hookscore", ["--hook", "Stop charging hourly.",
                                   "--json"])
        data = json.loads(r.stdout)
        self.assertEqual(len(data), 1)


class TestLinter(unittest.TestCase):
    def test_good_caption_ready(self):
        r = linter.lint("Logo price without charging by the hour. "
                        "Full breakdown pinned. #freelancepricing",
                        "caption", ["logo price"])
        self.assertTrue(r["ready"])

    def test_link_fails_caption(self):
        r = linter.lint("See https://example.com now", "caption")
        self.assertFalse(r["ready"])

    def test_hashtag_wall_fails(self):
        r = linter.lint("Caption #a #b #c #d #e #f", "caption")
        self.assertFalse(r["ready"])

    def test_generic_tags_warn(self):
        r = linter.lint("My video #fyp #viral", "caption")
        self.assertTrue(r["warns"])

    def test_missing_keyword_warns(self):
        r = linter.lint("A caption about things.", "caption",
                        ["logo price"])
        self.assertTrue(any("search words" in w for w in r["warns"]))

    def test_bait_warns(self):
        r = linter.lint("Watch till the end for the secret.",
                        "caption")
        self.assertTrue(any("bait" in w for w in r["warns"]))

    def test_cli_exit_codes(self):
        good = temp_file("Logo price breakdown pinned on profile.")
        bad = temp_file("Go to https://example.com")
        self.assertEqual(run_tool("caption_linter",
                                  [good]).returncode, 0)
        self.assertEqual(run_tool("caption_linter",
                                  [bad]).returncode, 1)


class TestBeats(unittest.TestCase):
    def test_long_beat_flagged(self):
        text = ("Short hook here.\n"
                "This beat keeps talking and talking with many "
                "words that push it well past four seconds of "
                "speech for any normal speaking pace at all.\n")
        r = beats.analyze(text)
        self.assertEqual(r["long_beats"], 1)

    def test_transition_flagged(self):
        r = beats.analyze("So anyway, here is the thing.")
        self.assertIn("transition-only", r["beats"][0]["flags"])

    def test_total_seconds(self):
        r = beats.analyze("One two three four five.", wpm=150)
        self.assertAlmostEqual(r["total_seconds"], 2.0, places=1)

    def test_dash_separator(self):
        r = beats.analyze("First beat here.\n---\nSecond beat here.")
        self.assertEqual(len(r["beats"]), 2)

    def test_cli(self):
        path = temp_file("Hook line here.\nSecond beat follows.")
        r = run_tool("beats", [path])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Total:", r.stdout)


class TestAnalytics(unittest.TestCase):
    def test_parse_rows(self):
        self.assertEqual(len(analytics.parse(TSV)), 6)

    def test_best_format_for_saves(self):
        r = analytics.analyze(analytics.parse(TSV))
        self.assertEqual(r["best_for_saves"], "demo")

    def test_best_format_for_comments(self):
        r = analytics.analyze(analytics.parse(TSV))
        self.assertEqual(r["best_for_comments"], "talk")

    def test_hook_verdict_present(self):
        r = analytics.analyze(analytics.parse(TSV))
        self.assertIsNotNone(r["hook_verdict"])
        self.assertGreater(
            r["hook_verdict"]["high_score_saves_per_1k"],
            r["hook_verdict"]["low_score_saves_per_1k"])

    def test_small_sample_noted(self):
        rows = analytics.parse(TSV)[:2]
        r = analytics.analyze(rows)
        self.assertTrue(any("Small sample" in n for n in r["notes"]))

    def test_empty_rows(self):
        r = analytics.analyze([])
        self.assertEqual(r["videos"], 0)

    def test_cli_report(self):
        path = temp_file(TSV, suffix=".tsv")
        r = run_tool("analytics", [path])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Best format for saves: demo", r.stdout)


class TestSwipe(unittest.TestCase):
    SWIPE = ("author\tformat\thook\tviews\tlikes\tcomments\t"
             "shares\tsaves\n"
             "ana\tdemo\tStop charging by the hour\t50000\t"
             "2000\t100\t50\t900\n"
             "ana\tdemo\tPricing tips\t5000\t200\t10\t5\t40\n"
             "ana\tdemo\tMore pricing\t6000\t240\t12\t6\t48\n"
             "big\ttalk\tHello everyone\t200000\t8000\t300\t"
             "100\t500\n"
             "big\ttalk\tAnother talk\t180000\t7200\t280\t90\t450\n"
             "big\ttalk\tThird talk\t190000\t7600\t290\t95\t475\n")

    def test_outlier_beats_big_account(self):
        ranked = swipe.rank(swipe.parse(self.SWIPE))
        self.assertEqual(ranked[0]["author"], "ana")
        self.assertGreater(ranked[0]["multiple"], 5)

    def test_saves_per_1k(self):
        ranked = swipe.rank(swipe.parse(self.SWIPE))
        self.assertEqual(ranked[0]["saves_per_1k"], 18.0)

    def test_cli(self):
        path = temp_file(self.SWIPE, suffix=".tsv")
        r = run_tool("swipe", [path])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("@ana", r.stdout.splitlines()[2])


class TestTrend(unittest.TestCase):
    TRENDS = ("trend\ttype\tage_hours\tposts_seen\tmomentum\tpillar\n"
              "fresh sound\tsound\t6\t3\t5\tpricing\n"
              "old challenge\tchallenge\t200\t40\t2\tpricing\n"
              "off pillar format\tformat\t10\t5\t4\tcooking\n")

    def test_fresh_on_pillar_wins(self):
        rows = trend.parse(self.TRENDS)
        ranked = sorted((trend.score(r, ["pricing"]) for r in rows),
                        key=lambda r: -r["score"])
        self.assertEqual(ranked[0]["trend"], "fresh sound")
        self.assertEqual(ranked[0]["verdict"],
                         "join today or not at all")

    def test_old_crowded_skips(self):
        rows = trend.parse(self.TRENDS)
        old = [r for r in rows if r["trend"] == "old challenge"][0]
        self.assertEqual(trend.score(old, ["pricing"])["verdict"],
                         "skip")

    def test_cli(self):
        path = temp_file(self.TRENDS, suffix=".tsv")
        r = run_tool("trend_analyzer", [path, "--pillars", "pricing"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("fresh sound", r.stdout.splitlines()[0])


class TestHumanizerDetector(unittest.TestCase):
    def test_slop_replaced(self):
        out, changes = humanizer.humanize(
            "We leverage this game-changer daily.")
        self.assertNotIn("leverage", out.lower())
        self.assertTrue(changes)

    def test_numbers_untouched(self):
        out, _ = humanizer.humanize("We leverage 42 templates.")
        self.assertIn("42", out)

    def test_detector_flags_slop(self):
        r = detector.detect("In conclusion, we leverage synergy.")
        self.assertGreater(r["slop_total"], 0)
        self.assertTrue(r["flags"])

    def test_detector_clean_text(self):
        r = detector.detect("I charged for the formatting. "
                            "Four hours a week of it. "
                            "The clause caused it.")
        self.assertEqual(r["slop_total"], 0)

    def test_cli_humanizer(self):
        path = temp_file("Let's dive in and leverage this.")
        r = run_tool("humanizer", [path, "--report"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("leverage", r.stdout.lower())

    def test_cli_detector_compare(self):
        a = temp_file("In conclusion, leverage synergy daily.")
        b = temp_file("I charged for the formatting, not the work.")
        r = run_tool("detector", [a, b])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("flag:", r.stdout)


class TestPack(unittest.TestCase):
    def skill_files(self):
        return sorted(glob.glob(os.path.join(
            REPO, "skills", "*", "SKILL.md")))

    def test_24_skills(self):
        self.assertEqual(len(self.skill_files()), 24)

    def test_frontmatter_parses(self):
        for path in self.skill_files():
            text = open(path, encoding="utf-8").read()
            m = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---",
                         text, re.S)
            self.assertIsNotNone(m, path)
            self.assertEqual(m.group(1),
                             os.path.basename(os.path.dirname(path)))

    def test_skill_tool_paths_exist(self):
        for path in self.skill_files():
            text = open(path, encoding="utf-8").read()
            for tool in set(re.findall(r"tools/(\w+)\.py", text)):
                self.assertTrue(os.path.exists(os.path.join(
                    REPO, "tools", tool + ".py")), (path, tool))

    def test_nine_tools(self):
        tools = glob.glob(os.path.join(REPO, "tools", "*.py"))
        self.assertEqual(len(tools), 9)

    def test_brand_memory_11_files(self):
        files = glob.glob(os.path.join(
            REPO, "shared", "brand-memory", "**", "*.md"),
            recursive=True)
        self.assertEqual(len(files), 11)

    def test_intelligence_specs_exist(self):
        for layer in ("scoring", "hooks", "retention", "seo",
                      "trends", "performance"):
            files = glob.glob(os.path.join(
                REPO, "intelligence", layer, "*.json"))
            self.assertTrue(files, layer)

    def test_all_json_valid(self):
        for path in glob.glob(os.path.join(REPO, "**", "*.json"),
                              recursive=True):
            json.load(open(path, encoding="utf-8"))

    def test_dimension_weights_sum_to_one(self):
        total = sum(s["weight"] for s in DIMS["scores"].values())
        self.assertAlmostEqual(total, 1.0, places=6)
        for spec in DIMS["scores"].values():
            ctotal = sum(c["weight"]
                         for c in spec["components"].values())
            self.assertAlmostEqual(ctotal, 1.0, places=6)

    def test_plugin_and_marketplace(self):
        plugin = json.load(open(os.path.join(
            REPO, ".claude-plugin", "plugin.json")))
        market = json.load(open(os.path.join(
            REPO, ".claude-plugin", "marketplace.json")))
        self.assertEqual(plugin["name"], "tikmind")
        self.assertEqual(market["name"], "serayu-mind")
        self.assertEqual(market["plugins"][0]["name"], "tikmind")

    def test_readme_references_banner_and_install(self):
        text = open(os.path.join(REPO, "README.md"),
                    encoding="utf-8").read()
        self.assertIn("assets/tikmind.png", text)
        self.assertIn("/plugin marketplace add serayudigital/tikmind",
                      text)
        self.assertIn("/plugin install tikmind@serayu-mind", text)
        self.assertIn("ko-fi.com/serayudigital", text)

    def test_no_em_or_en_dash_in_public_text(self):
        for path in glob.glob(os.path.join(REPO, "**", "*.md"),
                              recursive=True):
            if "brand-memory" in path:
                continue
            text = open(path, encoding="utf-8").read()
            self.assertNotIn("\u2014", text, path)
            self.assertNotIn("\u2013", text, path)

    def test_no_other_platform_leftovers(self):
        bad = ("instagram", "youtube", "facebook", "linkedin",
               "instamind", "tubemind", "facemind", "threadmind",
               "xmind", "linkedmind", "ig-core", "yt-core",
               "fb-core", "th-core", "x-core", "li-core")
        for path in self.skill_files():
            text = open(path, encoding="utf-8").read().lower()
            for word in bad:
                self.assertNotIn(word, text, (path, word))

    def test_every_skill_has_workflow_and_traps(self):
        for path in self.skill_files():
            text = open(path, encoding="utf-8").read()
            if "tt-core" in path:
                self.assertIn("quality control pipeline", text.lower())
                continue
            for section in ("## Inputs", "## Workflow", "## Output",
                            "## Example", "## Traps",
                            "## What this skill does not do"):
                self.assertIn(section, text, (path, section))


if __name__ == "__main__":
    unittest.main(verbosity=2)
