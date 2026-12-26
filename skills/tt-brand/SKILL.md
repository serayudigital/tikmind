---
name: tt-brand
description: Keep the TikTok account recognisable: voice, visual identity, series labels and brand memory maintenance. Use when videos drift, a rebrand is planned, or brand memory files are stale.
---

# tt-brand

Recognition is a growth asset a trend cannot give. This skill keeps voice, visuals and labels consistent across videos and keeps the brand memory files true, so every other skill reads current facts.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- What feels inconsistent: voice, visuals, topics, labels
- Recent videos or scripts that show the drift
- Any deliberate change the user wants to make

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Compare recent scripts against voice.md: never-say words, signature phrases, pace. Name the drift precisely.
2. Check visual recognition: first frame, text style, series label, cover frames. A stranger should know whose video it is muted.
3. Decide what changes deliberately and update brand memory in the same pass, so skills stop reading stale rules.
4. Write the one-page recognition checklist the user checks before posting.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Drift report with examples
- Brand memory updates, file by file
- Pre-post recognition checklist

## Example

Scripts drifted into corporate words after a month of trend videos. Voice.md gains the three phrases to avoid, and the checklist adds: read the hook aloud, would I say this to a client?

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Rebranding by changing everything at once with no announcement video
- Brand memory left stale while habits change
- Consistency so rigid every video is identical
- Copying a bigger account's identity wholesale

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/detector.py                        voice drift, measured
shared/brand-memory/voice.md             the voice record
shared/brand-memory/visual-guidelines.md the visual record
```
