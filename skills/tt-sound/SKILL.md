---
name: tt-sound
description: Choose and use TikTok sounds honestly: original audio versus trend audio, commercial use checks, and building a recognisable audio identity. Use when a video needs a sound or the account leans on trend audio for every post.
---

# tt-sound

Original audio never expires and trend audio is borrowed. This skill decides which one a video needs, checks the rights question before filming, and keeps the account from sounding like everyone else.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- The video's job and whether it sells anything
- Whether the account is a business account, from identity.md
- Sounds the user is considering, collected by hand

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Decide voice-first or sound-first. A demonstration or story usually wants the user's voice; a format trend wants the sound.
2. Check commercial use before filming: a sound available to a personal account may not be cleared for selling. When unsure, the skill says check in the app, not guess.
3. If trend audio is used, script the visual hook to survive muted autoplay; the sound is a bonus, not the hook.
4. Keep one recurring original-audio habit - a phrase, a format opening - so the account is recognisable with eyes closed.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Sound decision with the reason
- Rights check result or the exact check to run in the app
- Muted-autoplay hook check
- The recurring audio habit, if the account wants one

## Example

A Shop video uses original voiceover naming the product and price from products.md; the trending sound under it would risk the listing and add nothing the demonstration does not already say.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Filming a sales video on a sound not cleared for commercial use
- Letting the trend sound be the only hook
- Every video on borrowed audio, so the account has no voice
- Stating licensing rules from memory instead of checking

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/guidelines/platform-facts.md      sound mechanics and limits
tools/trend_analyzer.py                  sounds judged like trends
shared/brand-memory/products.md          what may be sold, exactly
```
