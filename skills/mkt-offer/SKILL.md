---
name: mkt-offer
description: Offer design: what is sold, what stays free, price shape and guarantee that is actually honored. Use before campaigns, pricing pages and promotions.
---

# mkt-offer

An offer is the promise plus its terms. What is included, what stays free, what it costs and what happens if it fails - stated before signup, honored after. Discounts cannot rescue an offer buyers do not understand.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Product truth: delivery, capacity, limits, support reality
- Audience problem and the outcome they value, in their words
- Price shape, margin and discount authority
- Refund or guarantee the company actually honors, with its record

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the offer in one sentence a buyer can repeat back.
2. Draw the free line exactly; free means free, not a trap with a timer.
3. Show price shape and terms before the ask, including renewal terms.
4. Write the guarantee only as far as it is honored in practice.
5. Check capacity: an offer that oversells delivery creates refunds.
6. Hand mkt-message and mkt-landing the offer with its terms attached.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Offer statement with inclusions, free line and price shape
- Guarantee wording matched to honored practice
- Capacity check signed by whoever delivers
- Discount rules: authority, floor, expiry that is real

## Example

The checklist stays free forever, named exactly. The paid offer is the reconciliation workflow with setup help, price shape on the page, and a refund honored within the stated window - counted in the team's own records, not promised from a template.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Free offers that are really form-harvesting traps
- Guarantees marketing writes and support cannot honor
- Discounts invented weekly until list price means nothing
- Offers sold beyond delivery capacity, refunded at scale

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
tools/content_scorer.py   score the offer as a draft
shared/templates/output-receipt.md
```
