---
name: tt-live
description: Plan a TikTok LIVE: title, opening minutes, run of show, comment handling, Shop or offer segment, and the follow-up videos. Use when the user wants to go live or lives keep starting empty and drifting.
---

# tt-live

A LIVE is won in the first minutes and the title that brought people in. This skill plans the session as a show with segments, so late joiners always know what is happening and the best moments become tomorrow's videos.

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

- The LIVE's job: community, teaching, selling, or launch
- What the user can demonstrate or answer live
- Session length the user can honestly sustain

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the title as a promise with a topic, not 'come hang out'. The title is the hook for everyone who sees the LIVE badge.
2. Script the first two minutes: who this is for, what will be shown, when the main segment lands. Repeat the frame for late joiners at each segment change.
3. Build segments with comment breaks between them. Questions collected in comments become the Q and A segment, named as such.
4. Plan the follow-up before going live: which segment gets clipped or re-filmed as a video, and the pinned comment after.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- LIVE title and opening two minutes, scripted
- Run of show with segments and comment breaks
- Offer or Shop segment rules, if selling
- Follow-up video plan

## Example

Title: 'Pricing a logo live - bring your rate questions'. Opening names the audience and the demonstration, segment two answers collected questions, close names the next LIVE and the pinned breakdown.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Going live with no title promise and hoping the badge does it
- Reading comments silently for minutes at a time
- Selling for the whole session with no teaching segment
- No follow-up, so the best moment dies with the stream

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py                           segment timing
tools/caption_linter.py                  title and pinned text checks
shared/brand-memory/products.md          prices and claims allowed live
```
