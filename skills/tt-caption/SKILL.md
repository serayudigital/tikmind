---
name: tt-caption
description: Write the TikTok caption and on-screen text: searchable words as plain language, a few specific hashtags, no link in the body, one ask. Use when a video exists and needs its caption, or captions keep reading like hashtag walls.
---

# tt-caption

The caption is the text search can read and a viewer can scan with the sound off. This skill writes it as language first and labels second, and keeps the spoken hook, the on-screen card and the caption as three different texts doing three different jobs.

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

- What the video actually shows and delivers
- The words a viewer would type to find it
- The one ask, if any, and the path it names: profile, playlist, LIVE or Shop

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Lead with the searchable sentence: the topic in the words a searcher types, written as plain language, not stuffed keywords.
2. Add at most a handful of specific hashtags that describe this video. Generic tags that fit every video describe none of them.
3. Name the path instead of pasting a link: profile link, pinned video, playlist, LIVE or Shop, in words.
4. Lint with tools/caption_linter.py and fix every FAIL before the caption ships.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The caption, ready to paste, with its character count
- The hashtag set and why each tag earned its place
- The on-screen text lines, separate from the caption

## Example

Caption: 'How I price a logo project without charging by the hour - the clause I removed and the template I use now. Full breakdown is pinned on my profile. #freelancepricing #logodesign'.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A hashtag wall where one searchable sentence belongs
- A URL pasted into the caption body
- Caption repeating the spoken hook instead of adding searchable words
- Engagement bait dressed as a question

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/caption_linter.py                  caption checks and FAILs
intelligence/seo/seo-rules.json          search words without stuffing
shared/guidelines/platform-facts.md      caption and search mechanics
```
