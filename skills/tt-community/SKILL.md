---
name: tt-community
description: Build TikTok community habits: recognisable rituals, comment culture, follower milestones without bait, and turning viewers into regulars. Use when views exist but nobody feels like a regular.
---

# tt-community

Regulars are made by recognition: the same opening, the remembered commenter, the ritual they can join. This skill designs those habits without engagement bait or follow-for-follow.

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

- What regulars currently do: comment, duet, show up to LIVE, buy
- Rituals the account already has, even accidental ones
- Milestones coming up and how the user wants to mark them

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name one ritual viewers can join: a weekly question, a series they vote on, a comment the account always answers on camera.
2. Build recognition into scripts: answer regulars by name where appropriate, callback to earlier videos honestly.
3. Mark milestones with content that gives back - the best lessons, the mistakes - never a giveaway that trains bait comments.
4. Set the comment culture line: what gets pinned, what gets removed, what the account never rewards.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The ritual and how viewers join it
- Recognition habits for scripts and LIVE
- Milestone content plan without bait
- Comment culture rules

## Example

Every Friday the best pricing question from the comments becomes a video, credited by handle. Regulars start competing to ask the sharpest question, which is next month's scripts arriving free.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Follow-for-follow or engagement bait as community strategy
- Milestone posts that are only a number screenshot
- Rituals the user cannot sustain weekly
- Rewarding hostile comments with attention

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       regulars versus reach, read honestly
tools/swipe.py                           community comments, ranked
shared/templates/hook-bank.md            ritual hooks kept together
```
