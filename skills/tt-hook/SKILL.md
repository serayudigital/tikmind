---
name: tt-hook
description: Write and rank TikTok hooks: the first spoken line, the on-screen card and the first frame as three separate hooks. Use when a video idea exists but the opening is weak, or the user asks for hook options.
---

# tt-hook

The thumb decides before the second sentence. This skill treats the opening as three hooks that must agree without repeating each other: what is said, what is read and what is seen in the first frame.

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

- The video idea and the payoff it delivers
- Who the video is for, in one named situation
- Any number, name or object only the user can put in frame one

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Generate hooks from at least four families in shared/knowledge/hooks.json - cost, contradiction, confession, mistake named - never five versions of one line.
2. Score them with tools/hookscore.py. A hook that needs the rest of the video to make sense is cut, however clever it sounds.
3. For the winner, write the on-screen card in six words or fewer and the first frame as a shot description: motion, product or result already visible.
4. Check the promise against the payoff. If the video cannot deliver the hook's claim, weaken the hook, never inflate the video.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked spoken hooks with scores and the weakest property of each
- The winner with its on-screen card and first-frame shot
- One honest fallback hook if the winner cannot be filmed as written

## Example

Spoken: 'Three settings I changed before my first LIVE.' On screen: 'Before your first LIVE'. First frame: the LIVE setup screen already open, finger on the first setting.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A hook that would work for anyone in the niche unchanged
- On-screen text copying the spoken line word for word
- Curiosity that hides the topic instead of opening a gap inside it
- Promising a result the video only discusses

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py                       hooks, ranked
shared/knowledge/hooks.json              26 hook formulas
intelligence/hooks/hook-patterns.json    what openings must survive
shared/templates/hook-bank.md            where winners are kept
```
