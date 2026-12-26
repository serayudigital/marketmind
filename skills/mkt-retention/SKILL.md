---
name: mkt-retention
description: Retention and referral marketing: promise kept, renewal without surprises, advocacy earned. Use for renewal, loyalty and referral programs.
---

# mkt-retention

Retention is the promise staying kept after signup. Renewal without surprise terms, price changes warned early, and referrals asked only after value is delivered - advocacy is earned, then invited, never extracted.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Renewal terms and price-change history as customers experienced them
- Outcome evidence: customers who can name the value in their words
- Support and churn reasons, counted and dated
- Referral terms and disclosure, if a program exists

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit renewal experience: warnings, terms, price changes, exit ease.
2. Fix the top counted churn reason before asking anyone to refer.
3. Ask for referrals after delivered value, with disclosure in the ask.
4. Reward advocacy without buying fake reviews or testimonials.
5. Make leaving easy and kind; a trapped customer is an anti-referral.
6. Read retention beside refunds and support load, not beside revenue alone.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Renewal audit: warnings, terms, exit path, surprises removed
- Churn reasons counted with the fix for the top one
- Referral ask with disclosure, timed after delivered value
- Retention read beside refunds and support load

## Example

Renewal warnings move to thirty days with the price stated plainly, and the referral ask goes only to customers who completed a month of Friday reconciliations. Churn from surprise billing - the top counted reason - is designed out instead of discounted over.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Surprise renewals and price rises discovered on a statement
- Referral bribes for reviews that pretend to be independent
- Rescue discounts that train customers to threaten leaving
- Exit flows designed as obstacle courses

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
tools/analytics.py        retention counts beside refunds
shared/templates/output-receipt.md
```
