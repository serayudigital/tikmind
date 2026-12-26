---
name: tt-repurpose
description: Rebuild one piece of content natively for TikTok: a post, article, long video or podcast moment re-scripted as a short video, never copied raw. Use when the user has existing material and wants TikTok versions.
---

# tt-repurpose

Repurposing fails when the original's shape is pasted into a vertical frame. This skill finds the one moment inside the source that can stand alone in under a minute and rebuilds it as a native video.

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

- The source piece, pasted or summarised by the user
- The job of the TikTok version
- What must not be carried over: private figures, other people's words, dated claims

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Mine the source for standalone moments: a confession, a number, a mistake, a demonstration. Rank them by whether a stranger needs the source to care.
2. Re-script the winner with tt-video rules. The source's introduction is almost never the hook.
3. Write fresh caption and on-screen text for TikTok search; do not reuse the source's title as the caption.
4. Note what the video deliberately leaves for the source, and name the path to it in words.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked standalone moments from the source
- The rebuilt script, hook card, first frame and caption
- What was cut and why

## Example

From a pricing article, the moment is not the framework summary; it is the invoice story in paragraph four. The video tells that story and names the pinned breakdown for the framework.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Reading the article's first paragraph at the camera
- A clip that only makes sense with the long version watched
- Reusing the source title as hook, caption and on-screen text
- Carrying over figures the user cannot show

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  the rebuilt draft, scored
tools/hookscore.py                       candidate openings, ranked
shared/guidelines/writing-rules.md       the rules for every word
```
