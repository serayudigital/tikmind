---
name: tt-stitch
description: Plan stitch and duet videos: whose video, what your opening adds, credit and consent, and when to skip. Use when the user wants to respond to another creator's video.
---

# tt-stitch

A stitch borrows someone else's opening and owes them a real addition. This skill plans the response so the first frame is yours, the credit is clean, and a disabled stitch is treated as an answer.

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

- The original video, described by the user, and whether stitch/duet is enabled
- What the user adds: correction, demonstration, counter-example, completion
- The relationship: peer, bigger account, stranger, critic

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the addition in one sentence before scripting. 'Reacting' is not an addition; showing the missing step is.
2. Script your opening to stand alone: a stranger who never saw the original still gets the point.
3. Credit plainly in caption and on screen. If the original disabled stitching, do not re-upload their video to route around it.
4. For duets, plan the visual split: what your half does while theirs plays, beyond nodding.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The one-sentence addition
- Your opening hook and beat script
- Credit line and caption
- Skip conditions checked: consent setting, tone, accuracy

## Example

Stitch a pricing claim with your own invoice on screen: 'That rate works until this clause shows up.' The original is credited, the addition is the clause, the video stands alone.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Stitching to mock a smaller account
- A duet that is only facial reactions
- Routing around a disabled stitch by re-uploading
- Correcting a claim the original never made

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py                       your opening, ranked
tools/content_scorer.py                  the response, scored
shared/guidelines/platform-facts.md      stitch and duet mechanics
```
