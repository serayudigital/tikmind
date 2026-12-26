---
name: tt-audit
description: Audit a TikTok account from the user's own numbers and recent videos: what earns saves and comments, where viewers leave, ranked repairs. Use when growth stalls or the user asks what is wrong.
---

# tt-audit

An audit compares the account to itself, not to a benchmark nobody published. This skill reads the user's table and recent scripts, names the weakest lever, and ranks repairs by effort.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- Recent video metrics table, copied by the user
- Scripts or hooks of the last several videos
- Profile text as it currently stands

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py and read formats against each other: saves, comments, shares and follows per thousand views.
2. Score recent hooks with tools/hookscore.py. A pattern of greeting openers is a finding, not a taste opinion.
3. Check the profile with tt-profile's rubric and the comment loop: are questions becoming videos?
4. Rank repairs: the one change this week, the one this month, and what to stop doing.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Findings ranked by evidence strength
- Weakest lever named with the numbers behind it
- Repairs: this week, this month, stop doing

## Example

Demonstrations earn four times the saves of talking-head tips, but three of the last five videos were tips. Repair one is format mix, not a new hook formula.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarking against invented niche averages
- Auditing from vibes with no table
- Ten repairs with no ranking
- Blaming the algorithm where the hook pattern is visible

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       the account read against itself
tools/hookscore.py                       recent hooks, ranked
shared/knowledge/profile_rubric.json     profile element scores
```
