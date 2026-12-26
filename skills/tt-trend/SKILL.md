---
name: tt-trend
description: Judge a TikTok trend or sound: what type it is, how fast it decays, how crowded it is, and whether this account has an honest angle. Use when the user asks whether to join a trend.
---

# tt-trend

Trends are borrowed reach with a decay date. This skill judges the trend against the account's pillars and the user's own collected evidence, and is willing to answer: skip it.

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

- The trend or sound, described or linked by the user
- When the user first saw it and how many versions they have seen
- Which pillar it would have to serve

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Classify the trend: sound, format, phrase, challenge or news moment. Each decays at a different speed and asks a different price.
2. Score freshness, momentum, crowding and pillar fit with tools/trend_analyzer.py from rows the user collected by hand.
3. Find the honest angle: the version only this account can make. If the angle is 'do the trend but in my niche', it is not an angle yet.
4. Decide join, adapt or skip, with the decay deadline stated. A late join is worse than a skip.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Trend classification and decay read
- The honest angle, or the reason there is none
- Join, adapt or skip, with the deadline
- If joining: the hook and first frame that make it this account's

## Example

A sound at day six with every niche already on it: skip, unless the account's demonstration fits the sound's structure exactly. The same sound at day one with a pillar match: film today or not at all.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Joining because it is trending, with no pillar it serves
- Copying the biggest version's script with nouns swapped
- Building a series on a sound that may not stay available
- Claiming the trend will perform; nobody knows that

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py                  collected trends, ranked
intelligence/trends/trend-signals.json   decay and crowding signals
shared/guidelines/platform-facts.md      sound availability and rights
```
