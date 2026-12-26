---
name: tt-search
description: TikTok search words without stuffing: what viewers type, where the words belong - spoken, on-screen, caption - and how a video answers the query. Use when videos should be found by search, not only by the feed.
---

# tt-search

Viewers search TikTok like a search engine and read captions like answers. This skill puts the typed words in the three texts a video has, as language a person would say, and checks the video actually answers the query.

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

- The topic and the question a viewer would type
- Words the user has seen in their own search suggestions or comments
- The job: be found once, or own a recurring query

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the query list from the viewer's side: problem words, not product words. 'Logo price' beats 'brand identity package'.
2. Place the primary query in the spoken hook or first beat, the on-screen card and the caption's first sentence - varied, not pasted three times.
3. Answer the query inside the video. A video that ranks for a question it dodges teaches viewers to skip the account.
4. Lint the caption with tools/caption_linter.py --keywords and fix stuffing flags.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Query list ranked by intent
- Where each query sits: spoken, on-screen, caption
- The answer the video gives, in one sentence
- Caption lint result

## Example

Query: 'how much charge logo'. Spoken hook names the mistake, on-screen card reads 'Logo pricing, honestly', caption opens with the searchable sentence. Hashtags stay specific and few.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Keyword stuffing that reads like a tag list with verbs
- Search words only inside hashtags
- Optimising for a query the video does not answer
- Copying a competitor's caption words without their video

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/caption_linter.py                  keyword and stuffing checks
intelligence/seo/seo-rules.json          placement without stuffing
tools/content_scorer.py                  search dimension, scored
```
