---
name: tt-safety
description: TikTok account safety and recovery hygiene: login protection, impersonation response, scam patterns aimed at creators, and what to do when a video is flagged. Use when the account is targeted, copied, or a video gets a warning.
---

# tt-safety

Creator accounts get phished, copied and flagged. This skill sets the hygiene before trouble and the calm sequence during it, without inventing platform policy it cannot verify.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tt-core` instead of writing around the gap.

## Inputs

- What happened, or what the user wants to prevent
- Account type and whether Shop or LIVE income depends on it

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Set the basics: strong unique password, two-step verification on, recovery details current, sessions reviewed. Written as a checklist the user ticks in the app.
2. For impersonation: collect links and screenshots, report through the app's own flow, warn followers in one pinned video, never pay a 'recovery service'.
3. For a flagged video: read the notice exactly, appeal with facts if it is wrong, and do not re-upload the same video to dodge the decision.
4. Name the scam patterns: fake brand deals asking for login codes, fake verification sellers, off-platform payment pressure.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Safety checklist for the account
- Impersonation or flag response sequence
- Scam patterns to refuse, in plain words

## Example

A 'brand deal' arrives asking for a login code to 'verify the account'. The answer is refusal and a report; real brands never need the code, and the checklist says so before the message arrives.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Sharing login codes with anyone claiming to be support or a brand
- Paying for verification or recovery services
- Re-uploading flagged videos unchanged
- Stating policy thresholds from memory

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/guidelines/platform-facts.md      what is fact and what is folklore
shared/brand-memory/identity.md          account facts on record
tools/caption_linter.py                  warning text for followers, checked
```
