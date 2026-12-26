---
name: tt-series
description: Design a TikTok series or playlist: the promise, the repeatable shape, the naming, the cadence and the retirement rule. Use when one video worked and should become a series, or the account posts unrelated videos with no reason to follow.
---

# tt-series

A series is a promise a viewer can recognise in the first frame and a shape the creator can repeat without inventing a format every day. This skill designs both, plus the rule for ending it before it decays.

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

- The topic area and the audience it serves
- What one episode can reliably deliver
- How many episodes a week the user can honestly film

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the series by its promise, not its topic: what the viewer gets each time, in words that fit an on-screen label.
2. Fix the shape: same hook family, same beat structure, same closing ask, new material inside. Recognition is the point.
3. Plan the first five episodes before filming the first, so episode one can promise what episode three delivers.
4. Write the retirement rule now: the signal in the user's own analytics that says the series has run its course.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Series name, promise and on-screen label
- The repeatable episode shape, beat by beat
- First five episode hooks
- Cadence and the retirement rule

## Example

Series: 'Invoice autopsy'. Every episode opens on one real invoice line, names what it cost, shows the clause that replaced it, closes with the rule. Five episodes planned from the user's own past invoices, figures flagged where private.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A series name that is only a topic with 'part 1' attached
- Shape so loose that episodes share nothing but the label
- Cadence the user cannot sustain for a month
- No retirement rule, so the series dies by neglect

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py                       episode hooks, ranked
tools/analytics.py                       the series read against itself
shared/templates/hook-bank.md            episode hooks kept in one place
```
