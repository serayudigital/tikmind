---
name: tt-comment
description: Work the TikTok comments as content: pinned comments, reply videos, answering with the next script, and handling hostile threads. Use when comments pile up, a question keeps repeating, or a video needs its comment plan before posting.
---

# tt-comment

On TikTok the comment section is a second content surface and the cheapest research there is. This skill turns comments into pinned answers, reply videos and next scripts, and keeps hostile threads from setting the account's tone.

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

- The comments, pasted by the user, or the video about to post
- Which questions repeat and which are one-offs
- Topics the account will not engage, from prohibited-claims.md

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Sort comments into answer now, reply video, next script, and ignore. A repeated question is a video the audience already titled.
2. Write the pinned comment before posting: the one clarification, correction or question that improves the thread.
3. Draft reply videos that stand alone for strangers, with the original question shown or restated in the hook.
4. For hostile comments: one calm factual reply or silence. Never a thread war under the account's own video.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Sorted comment plan with the reply-video candidates ranked
- Pinned comment draft
- Reply video hooks for the top questions
- The ignore list and why

## Example

Three comments ask what the template costs. That is not three replies; it is one reply video opening on the question, pinned under the original, with the price stated from products.md.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Answering every comment individually while a reply video waits
- Reply videos that only make sense to the commenter
- Arguing in the comments of your own video
- Pinning a comment that begs for engagement

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py                       reply-video hooks, ranked
tools/swipe.py                           collected comments and videos, ranked
shared/guidelines/writing-rules.md       tone under pressure
```
