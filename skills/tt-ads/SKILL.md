---
name: tt-ads
description: Plan Spark Ads and promoted TikTok posts as a budget with a stop rule: which organic video earns promotion, what the spend must prove, and when it stops. Use when the user wants to put money behind a video.
---

# tt-ads

Promotion amplifies a video; it does not fix one. This skill picks the candidate from the user's own analytics, sets the loss budget and stop rule first, and refuses to promise what spend will return.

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

- Candidate videos with the user's own metrics, pasted or in a table
- The goal the spend serves: follows, Shop sales, LIVE viewers
- Loss budget: the amount the user accepts losing to learn

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read candidates with tools/analytics.py. Promote the video that already earned saves, comments or sales per thousand views, not the one the user wishes had.
2. State what the spend must prove and by when: the metric, the threshold from the user's own baseline, the deadline.
3. Set the stop rule in writing before launch. Hitting it ends the promotion without a debate.
4. Plan the organic follow-up: comments on the promoted video get answered like any other, and the best question becomes a video.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Candidate ranking from the user's numbers
- Promotion plan: budget, proof threshold, deadline, stop rule
- Comment and follow-up plan

## Example

The demonstration video with the best saves per thousand views gets a small budget to prove it can sell the template. If sales do not cover the stated fraction by the deadline, it stops and the lesson is recorded.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Promoting a weak video to fix it
- No stop rule, so spend drifts
- Judging by views alone when the goal was sales
- Promising returns the platform never promised

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       candidates read against baseline
tools/trend_analyzer.py                  timing judged, not guessed
shared/brand-memory/products.md          margins and facts for sales goals
```
