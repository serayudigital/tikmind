---
name: tt-profile
description: Audit and rewrite the TikTok profile: handle, name field, bio, pinned videos, playlist order and the first screen a stranger sees. Use when videos get views but follows and profile clicks stay flat.
---

# tt-profile

The profile is where a viewer decides whether the account is a series or an accident. This skill audits it against a rubric and rewrites the bio and pinned set as one argument.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- Current handle, name field and bio, pasted by the user
- The three videos a stranger should see first, and why
- The one action the profile should drive: follow, LIVE, Shop or link

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score the profile with shared/knowledge/profile_rubric.json and name the weakest element first.
2. Rewrite the name field with searchable words and the bio as who it helps, what it posts, and the one path - in the user's voice.
3. Choose pinned videos as an argument: proof, best demonstration, start-here. Not simply the three most viewed.
4. Order playlists by viewer intent, and name them by promise.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Profile score with weakest element named
- Rewritten name field and bio, ready to paste
- Pinned set and playlist order with reasons

## Example

Bio before: 'Designer | DM for work'. After: 'Logo pricing without the hourly trap. New breakdown every week. Template pinned below.' The pinned set proves each line.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Bio that lists job titles instead of viewer outcomes
- Pinned videos chosen only by view count
- Three calls to action competing in four lines
- Searchable words nowhere in name or bio

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json     the weighted rubric
tools/caption_linter.py                  bio text checks
shared/guidelines/platform-facts.md      profile surfaces
```
