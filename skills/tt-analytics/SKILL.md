---
name: tt-analytics
description: Read TikTok analytics the user copied by hand: which format earns saves, comments, shares and follows per thousand views, and whether hook scores paid off. Use when the user brings numbers and wants a decision.
---

# tt-analytics

Numbers copied by hand are enough if they are compared honestly. This skill reads the user's table, compares formats inside the account only, and says when the sample is too small to conclude anything.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- Metrics table: date, format, hook, views, likes, comments, shares, saves, follows, optionally score
- The decision the numbers should inform

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py and read per-thousand-view rates, not raw totals. A big video and a good video are different claims.
2. Compare formats and pillars inside the account. Name small samples as small; three videos is a hint, not a finding.
3. Check whether higher hook scores actually earned more for this account, and say so either way.
4. End with one recommendation and the next table to collect.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Format and pillar comparison per thousand views
- Hook score verdict for this account
- One recommendation and what to measure next

## Example

Saves per thousand views say demonstrations are the account's asset; comments say story videos start conversations. The plan needs both, in that ratio, and the table to prove it next month is named.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Comparing raw views across formats with different reach
- Conclusions from three videos stated as facts
- Benchmarks imported from strangers
- Reporting numbers with no decision attached

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       metrics in, decision out
intelligence/performance/performance-model.json what each metric can claim
tools/swipe.py                           collected videos, ranked
```
