<p align="center">
  <img src="assets/tikmind.png" alt="TikMind - TikTok intelligence &amp; agent skills" width="100%">
</p>

# TikMind

**TikTok intelligence & agent skills.**

A TikTok content toolkit that scores what it produces. Not a
generator that hands you a script - a set of skills that hand you a
draft, the scores that say where it is weak, and the one thing to
fix next. Built for the feed: hooks that survive the first two
seconds, beats nobody has to finish but people do, comments treated
as next week's scripts, and Shop selling that stays honest.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who you are, who you talk
to, what you sell, what you may not claim, and what your good
videos looked like.

Every skill reads them. The result is that no skill ever asks
"who is this account for?" twice, and that a video, a LIVE and a
Shop pitch sound like the same person. Product facts live in one
file, so a price is never stated from memory on camera.

### The Intelligence Layer

Content is scored on **7 independent dimensions** - Hook, Content,
Retention, Engagement, Search, Brand, Conversion - each broken
into weighted components. Retention is this platform's discipline:
beats under four seconds, an open loop that actually closes, and a
last line that echoes the hook.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what a hook must survive, where
viewers leave, where the searchable words go, how a trend decays,
and what a save actually means compared to a like.

### It reads your own numbers back

2 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your video metrics - views,
likes, comments, shares, saves, follows - and answers which format
earns the most saves and comments per thousand views, and whether
a higher hook score actually paid off **for you**.
`trend_analyzer.py` ranks the trends and sounds you collected
against freshness, momentum, crowding and pillar fit, and names
the one worth joining today.

Neither has a benchmark in it, because there is no published
benchmark for a good save rate in your niche. Both compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including a caption with a link pasted into it or a hashtag wall.

---

## Install

```bash
/plugin marketplace add serayudigital/tikmind
/plugin install tikmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/tikmind
```

Then set up your brand memory - ten minutes, and it is the
difference between content you publish and content you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `tt-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `tt-video` | One video scripted end to end: hook, beats, payoff, one ask |
| `tt-hook` | Spoken hook, on-screen card and first frame as three hooks |
| `tt-caption` | Searchable caption, specific hashtags, no link in the body |
| `tt-visual` | First frame, framing, cover frame and interface safe zones |
| `tt-series` | Named series: promise, shape, cadence, retirement rule |
| `tt-repurpose` | Existing material rebuilt natively, never copied raw |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `tt-plan` | Content plan sized to real hours, comment windows included |
| `tt-trend` | Trend judgment: type, decay, crowding, honest angle |
| `tt-sound` | Original versus trend audio, rights checks, audio identity |
| `tt-search` | TikTok search words as plain language, never stuffed |

### Engagement

| Skill | What it does |
| --- | --- |
| `tt-comment` | Comments as content: pinned, reply videos, next scripts |
| `tt-stitch` | Stitch and duet with a real addition and clean credit |
| `tt-live` | LIVE as a show: title, opening, segments, follow-up |
| `tt-community` | Rituals and regulars without engagement bait |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `tt-human` | The AI-fingerprint pass - rhythm, structure, stock phrases |
| `tt-profile` | Profile audit against a weighted rubric, ranked repairs |
| `tt-brand` | Voice and visual consistency, brand memory kept true |
| `tt-shop` | Shop and affiliate selling with disclosure, without promises |
| `tt-ads` | Spark promotion as a budget with a stop rule |
| `tt-audit` | Account diagnosis from your own numbers, ranked repairs |
| `tt-analytics` | Your numbers in, one recommendation out |
| `tt-experiment` | One-variable experiments judged on your own baseline |
| `tt-safety` | Account safety, impersonation and flag response |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type video --keywords "logo price,pricing template"

# spoken hooks, ranked
python3 tools/hookscore.py hooks.txt

# the caption checks: search words, hashtags, links, bait
python3 tools/caption_linter.py caption.txt --keywords "logo price"

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# beat pacing, four-second flags
python3 tools/beats.py script.txt

# the ranked research file
python3 tools/swipe.py captured.tsv

# your own video metrics, read back
python3 tools/analytics.py videos.tsv

# the trends and sounds you collected, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "pricing,freelance"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, or an
off-limits word. That makes it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

62 tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the standard
library.

---

## What this will not do

Being straight about the edges matters more than the feature
list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing weak hooks and drafts, and
  they cannot tell you which of two good videos wins. Nothing
  that reads text can, because that is decided by your timing,
  your audience, and who TikTok shows it to.
- **It does not fabricate.** No invented metrics, clients,
  revenue, or credentials under your name. Not even as a
  placeholder that looks plausible. If a number is needed and you
  did not supply it, the draft ships with `{{your number}}` in it
  and a flag.
- **It does not scrape TikTok.** No scraping, no automation, no
  access to a private account. The research skills work from
  videos and comments you collect yourself.
- **It does not post.** It produces drafts and scores. You
  publish.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/tikmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + tt-core as the orchestrator
│   ├── tt-core/                 the orchestrator
│   ├── tt-video/  tt-hook/  tt-caption/  tt-visual/
│   ├── tt-comment/ tt-live/  tt-human/  tt-profile/
│   ├── tt-shop/ tt-ads/ tt-trend/ tt-sound/ tt-audit/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               hook formulas, profile rubric, slop lexicon
│   ├── templates/               brief, hook bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       62 tests, standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
