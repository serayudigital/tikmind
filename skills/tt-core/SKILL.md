---
name: tt-core
description: Orchestrator for TikTok work. Routes any request to the right TikMind specialist, holds the shared brand context, and runs the seven-stage quality control pipeline before anything ships. Use first for any TikTok task, or when the user does not know which skill they need.
---

# tt-core

TikMind is 23 specialists and this orchestrator. The specialists do
the work; tt-core decides who, supplies the shared context, and runs
the quality control pipeline that no draft skips.

## Before anything

Read the brand memory. An unfilled file is full of `{{placeholders}}`
and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, ask one batched
round - who the account is for, what it sells or teaches, how it
sounds on camera, what it may never claim - and write the answers
into brand memory before drafting. Do not write around the gap.

## Routing

| The user wants | Skill |
| --- | --- |
| A video scripted end to end | `tt-video` |
| Opening lines that survive the thumb | `tt-hook` |
| Caption and on-screen text | `tt-caption` |
| First frame, framing, cover, safe zones | `tt-visual` |
| A repeatable series or playlist | `tt-series` |
| Existing material rebuilt for TikTok | `tt-repurpose` |
| A plan sized to real hours | `tt-plan` |
| Whether to join a trend | `tt-trend` |
| Sound choice and audio identity | `tt-sound` |
| To be found by TikTok search | `tt-search` |
| Comments turned into content | `tt-comment` |
| A stitch or duet planned | `tt-stitch` |
| A LIVE planned as a show | `tt-live` |
| Regulars, rituals, comment culture | `tt-community` |
| A script that sounds human again | `tt-human` |
| Profile, bio and pinned videos fixed | `tt-profile` |
| Voice and visual consistency | `tt-brand` |
| Shop or affiliate selling, honestly | `tt-shop` |
| Money behind a video, with a stop rule | `tt-ads` |
| What is wrong with the account | `tt-audit` |
| Numbers read back as a decision | `tt-analytics` |
| A one-variable test designed | `tt-experiment` |
| Account safety, impersonation, flags | `tt-safety` |

One request can chain skills - a trend judged by `tt-trend`, scripted
by `tt-video`, captioned by `tt-caption` - but one skill owns the
draft at a time, and the pipeline below runs once on the result.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation can
fail a draft.

1. **Input and Context** - brand memory read, placeholders named,
   the job of this video picked: reach, saves, comments, follows,
   LIVE viewers or Shop sales. One job.
2. **Research** - what the user collected by hand: comments, search
   words, trends, their own analytics. Nothing scraped, nothing
   invented.
3. **Generation** - the specialist drafts: spoken hook, on-screen
   card, first frame, beats, caption, one ask.
4. **Scoring** - `tools/content_scorer.py` on the draft, hook ranked
   by `tools/hookscore.py`, beats checked by `tools/beats.py`,
   caption linted by `tools/caption_linter.py`. The weakest
   component is named.
5. **Optimization** - fix the weakest component, re-run the tools.
   One fix at a time, so the score movement means something.
6. **Validation** - FAIL overrides checked: unfilled placeholder,
   prohibited claim, never-say word, caption link, hashtag wall,
   greeting opener. A FAIL stops the draft; it is not averaged away.
7. **Final Output** - the receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component and its fix, NEXT with the single next action.

## Rules that outrank any skill

- No fabricated numbers, clients, results or credentials. A missing
  figure ships as `{{your number}}` with a flag.
- No performance predictions and no promised results. Scores
  estimate quality against written criteria in
  `intelligence/scoring/dimensions.json`.
- No scraping, no automation, no posting. Drafts and scores only;
  the user publishes.
- Product facts come from `shared/brand-memory/products.md` exactly.
  A fact not written there is not said on camera.
- Platform folklore is labelled as such. `shared/guidelines/platform-facts.md`
  separates mechanics from claims nobody can verify.

## Files

```
skills/                                  23 specialists, one folder each
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       spoken hooks, ranked
tools/caption_linter.py                  caption checks and FAILs
tools/beats.py                           beat pacing and timing
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/brand-memory/                     11 files every skill reads
shared/templates/output-receipt.md       the block to print
```
