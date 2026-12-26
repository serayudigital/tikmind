---
name: tt-plan
description: Build a TikTok content plan sized to the hours the user really has: pillars, formats, filming batches and comment-reply windows. Use when posting is random, or the user asks for a calendar.
---

# tt-plan

A plan that needs more hours than the week contains is a guilt document. This skill sizes the plan to real filming time and builds the comment loop into the schedule, because on TikTok the comments are next week's scripts.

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

- Hours per week honestly available for filming and editing
- Content pillars and the job of the account this month
- Formats the user can actually produce: talking head, demonstration, screen, LIVE

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Set the cadence from hours, not ambition: videos per week the batch session can really produce.
2. Assign each slot a pillar and a format in rotation, so no week is five of the same video.
3. Schedule the comment pass: when comments are read, which become reply videos, which become pinned answers.
4. Leave one slot unplanned for a trend or a comment that deserves a fast answer, with tt-trend as the judge.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Weekly cadence with pillar and format per slot
- Filming batch plan: what is shot in one session
- Comment-reply windows and the reply-video rule
- The one flexible slot and what may fill it

## Example

Three videos a week from one two-hour batch: one demonstration, one story, one comment reply. Comments read the same evening; the best question becomes next week's third video.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A daily cadence on a two-hour week
- Every slot the same format because it is easiest
- No comment window, so questions die unanswered
- A calendar with topics but no hooks

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       what the plan produced, read back
tools/trend_analyzer.py                  the flexible slot, judged
shared/templates/content-brief.md        one brief per planned video
```
