---
name: tt-visual
description: Direct the visual side of a TikTok video: first frame, framing, on-screen text placement, cover frame and safe zones. Use when a script exists and needs shooting direction, or videos look fine on the camera roll and broken in the feed.
---

# tt-visual

The feed covers the lower frame with caption and handle and the right edge with buttons. This skill directs the shot for the frame the viewer actually sees, not the clean frame in the camera app.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- The script or beat list
- Face on camera, hands only, screen recording, or product shot
- Any brand visual rules from visual-guidelines.md

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Describe the first frame as a still: subject, motion already happening, hook card placed clear of the caption and button zones.
2. Place every on-screen text line with its safe zone named. Faces, products and prices never sit under interface elements.
3. Choose the cover frame from inside the video where possible: the result, the product or the reaction, with the series label if one exists.
4. List the shots in filming order with the one prop or screen each beat needs, so shooting is one pass, not five.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- First-frame and cover-frame descriptions
- Shot list in filming order with text placement per beat
- What to check on the phone before posting: safe zones, captions readable, sound off still clear

## Example

First frame: hands holding the printed invoice, red circle already drawn around the clause. Hook card top third. Cover: the template on screen with 'my pricing template' in the series label position.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Hook text sitting where the caption will cover it
- A static talking head for a demonstration video
- Cover frame chosen from a blink
- Designing for the camera roll instead of the feed

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/guidelines/platform-facts.md      interface zones and framing
shared/brand-memory/visual-guidelines.md the account's visual rules
tools/beats.py                           beat timing for the shot list
```
