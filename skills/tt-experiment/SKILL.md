---
name: tt-experiment
description: Design one-variable TikTok experiments judged on the user's own baseline: hook family, length, format, posting slot. Use when the user wants to test something instead of guessing.
---

# tt-experiment

An experiment changes one variable and decides the verdict rule before filming. This skill designs tests the account's own numbers can actually judge, and kills tests too small to mean anything.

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

- The question: what the user wants to learn
- Baseline numbers from recent comparable videos
- How many videos the user will honestly make for the test

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the variable and freeze everything else: same pillar, same format family, same ask.
2. Set the verdict metric and threshold from the user's baseline before filming. Moving the goalposts after is not a result.
3. Size the test honestly. If the account cannot make enough comparable videos, the answer is a smaller question, not a louder claim.
4. Record the result in brand memory or the hook bank so the lesson survives.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment design: variable, frozen elements, verdict rule
- Number of videos and schedule
- Where the result gets recorded

## Example

Two hook families across six demonstration videos, judged on saves per thousand views against the account's demonstration baseline. Whichever family wins becomes the series default; the loser is recorded, not retried monthly.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Changing hook, format and topic at once
- Verdict metric chosen after seeing results
- Two videos declared a finding
- Testing posting times with no baseline

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       baseline and verdict numbers
tools/hookscore.py                       hook families scored before filming
shared/templates/hook-bank.md            where results are kept
```
