---
name: tt-video
description: Script one TikTok video end to end: spoken hook, on-screen hook, first frame, beats under four seconds, payoff and one ask. Use when the user wants a video, a script, or asks what to post today.
---

# tt-video

A TikTok video is three hooks at once - the first spoken line, the first on-screen card and the first frame - and then a chain of beats nobody is obliged to finish. This skill scripts all of it as one object, so the promise made in second one is the payoff delivered before the swipe.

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

- The topic and the one idea the video must land
- The job: reach, saves, comments, follows, LIVE viewers or Shop sales - pick one
- Any real detail only the user has: a number, a name, a demonstration
- Target length in seconds, and whether the face is on camera

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write three spoken hooks (a cost, a contradiction, a confession) and score them with tools/hookscore.py. Keep the winner; write its on-screen version in six words or fewer and describe the first frame separately.
2. Script beats of under four seconds each. Every beat adds a fact, a turn or a demonstration; a beat that only transitions is cut or merged. Run tools/beats.py on the script.
3. Name the open loop in the first beat and close it visibly near the end. The last line echoes the hook so a rewatch feels seamless, without withholding the payoff.
4. Write the caption with tt-caption rules: searchable words as plain language first, a few specific hashtags, no link in the caption body.
5. Score with tools/content_scorer.py --type video. Fix the weakest component, then re-run. A greeting opener is a rewrite, not a style choice.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Three scored spoken hooks, the winner, its on-screen card and the first frame
- The beat-by-beat script with seconds per beat
- The caption, ready to paste
- The one ask, named, matched to the job

## Example

Spoken hook: 'I stopped charging by the hour after one invoice embarrassed me.' On screen: 'The invoice that changed my pricing'. Beats: the invoice shown, the clause that caused it, the template that replaced it, the rule now used, closing on the hook's words.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Opening with a greeting, a name or 'in this video'
- Spoken hook, on-screen text and caption all saying the same sentence
- A payoff promised for part two that part one never earns
- Two asks, so the viewer does neither

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       spoken hooks, ranked
tools/beats.py                           beat pacing and timing
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/templates/output-receipt.md       the block to print
```
