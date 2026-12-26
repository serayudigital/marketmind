---
name: mkt-positioning
description: Positioning as a choice with a cost: category, difference buyers can check, alternatives named honestly including doing nothing. Use before messaging, pricing pages and campaigns.
---

# mkt-positioning

Positioning is deciding who the offer is for, what it replaces and who should walk away. A difference stated as an adjective - better, faster, smarter - is not a position; it is a hope with a logo.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Audience brief from mkt-audience, with the not-for
- What the offer genuinely does better, with consented proof
- Alternatives buyers actually compare: competitors and the status quo
- Price shape and delivery limits as they really are

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the category in words buyers already use to shop.
2. State the difference as something a buyer can check before paying.
3. Name the alternatives honestly, including where each one wins.
4. Write who should walk away, and make that sentence easy to find.
5. Test the position against proof: every claim needs a consented, dated source.
6. Hand mkt-message a position it can say in one breath.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Positioning statement: category, audience, difference, proof
- Alternative map: where competitors and doing nothing honestly win
- Walk-away line for the wrong buyer, written kindly
- Claims audit: each claim with its consented source or removed

## Example

Against spreadsheet stock counts, the position is not 'smarter inventory'. It is: counts that reconcile across two warehouses on Friday without the manual ritual - a difference a distributor can test in a trial, with the spreadsheet honestly winning for single-site shops.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Positioning against a competitor buyers never consider
- Differences stated as adjectives nobody can check
- Hiding the status quo, which is usually the real competitor
- A position so broad the wrong buyers keep signing up and refunding

## What this skill does not do

- It does not send, publish, spend or automate anything. It produces
  drafts, plans and scores; the user launches from their own accounts.
- It does not scrape, buy lists or read private competitor data.
  Research works from the team's own numbers and public pages read
  by hand.
- It does not predict clicks, leads, sales or ROAS, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py   score the position as a draft
shared/templates/output-receipt.md
```
