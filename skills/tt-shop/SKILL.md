---
name: tt-shop
description: Plan TikTok Shop and affiliate videos honestly: product demonstration, price and stock accuracy, disclosure, and the loss budget for promoted posts. Use when selling on TikTok or promoting products for commission.
---

# tt-shop

Shop videos live or die on the demonstration and the accuracy of every claim. This skill scripts the demo, locks price and stock to products.md, and plans spend with a stop rule instead of hope.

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

- The product and its exact price, stock and shipping facts from products.md
- Whether it is the user's product or an affiliate product
- Budget the user can afford to lose on promotion, stated plainly

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Script the demonstration first: the product doing the thing, in frame, before any claim about it.
2. State price, stock and shipping only as written in products.md. A fact not written there is not said on camera.
3. Disclose affiliate or paid relationships plainly in the video and caption, in words a viewer understands.
4. If promoting: set the loss budget and the stop rule before spending. No rule, no spend.

## Output

Return the TikMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Demonstration script with claim check against products.md
- Disclosure line for video and caption
- Promotion plan with loss budget and stop rule, or the decision not to promote

## Example

The template is shown filling a real invoice on screen before the price is named. Affiliate disclosure is spoken, not buried in hashtags. Promotion stops at the stated budget whatever the first day looks like.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Claims the product page does not support
- Price or stock stated from memory
- Disclosure hidden where nobody reads it
- Promoting with no stop rule and calling it testing

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape TikTok or read a private account. Research
  works from what the user collects by hand.
- It does not predict views, sales or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/products.md          the only source of product facts
tools/content_scorer.py                  conversion dimension, scored
shared/brand-memory/prohibited-claims.md claims that never ship
```
