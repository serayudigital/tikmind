---
name: tt-human
description: The AI-fingerprint pass for TikTok scripts and captions: stock phrases, uniform rhythm, corporate words spoken out loud. Use when a script reads generated or the user says it does not sound like them.
---

# tt-human

A script is spoken by a person on camera; generated rhythm is audible. This skill removes the fingerprints - slop phrases, even sentence lengths, words nobody says out loud - without touching facts or numbers.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- The script or caption draft
- Voice rules from voice.md, especially never-say words

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py and read the flags as prompts, not verdicts.
2. Replace slop with the plain word the user would say on camera, using tools/humanizer.py as the first pass.
3. Break uniform rhythm: one short sentence, one fragment, the way speech actually goes.
4. Read the result aloud in your head at speaking pace. Any line the user would stumble over gets rewritten.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The cleaned script or caption
- What changed and why, briefly
- Detector result before and after

## Example

'Unlock your pricing potential' becomes 'charge for the work, not the hours'. Same claim, words a person says.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Humanising by adding fake typos or slang the user does not use
- Changing a number or claim while cleaning rhythm
- Keeping corporate words because they sound professional
- Treating detector flags as proof of authorship

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/detector.py                        fingerprints, reported
tools/humanizer.py                       slop replaced, changes listed
shared/knowledge/slop.json               the lexicon, editable
```
