---
name: mkt-budget
description: Marketing budget allocated in bounded tests with kill rules, scaled on counted evidence. Use for budget planning and spend reviews.
---

# mkt-budget

Budget follows evidence in small steps. Each allocation is a bounded test with a decision metric and a stop condition written before the money moves; scaling is earned by counts, not by enthusiasm or quarter-end pressure.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Total budget and who approves exceptions
- Own channel economics: cost per lead, per customer, refunds, dated
- Offer margin and the acquisition cost it can honestly carry
- Plan bets from mkt-plan with owners and decision dates

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Fund proven channels to their counted capacity first.
2. Bound every test: amount, dates, metric, kill rule, owner.
3. Reserve a small exploration slice; label it exploration in writing.
4. Read spend beside refunds and unsubscribes, not beside clicks alone.
5. Kill on the rule even when the creative team loves the campaign.
6. Reallocate killed budget to the next ranked bet, not to the loudest request.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Budget table: allocation, bound, metric, kill rule, owner
- Exploration slice labelled and capped
- Scale and kill decisions with counted evidence
- Spend read beside refunds and unsubscribes

## Example

Proven search and partner channels are funded to counted capacity. A new channel gets a bounded test with a written cost-per-customer kill rule. When the test misses the rule, budget moves to the trial-leak fix instead of a second, larger test.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Budget allocated by last year's percentages and habit
- Tests with no kill rule, dying slowly at full spend
- Scaling on platform-reported conversions nobody reconciled
- Quarter-end spend to protect next year's budget line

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
tools/analytics.py        channel economics behind allocations
shared/templates/output-receipt.md
```
