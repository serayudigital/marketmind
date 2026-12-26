---
name: mkt-plan
description: Marketing plan with priorities, budget bounds and kill rules: what runs, what waits, what stops. Use for quarterly planning and campaign calendars.
---

# mkt-plan

A plan is a list of refusals with dates. Everything cannot run; the plan names the few bets, the budget bound on each, the metric that decides, and the kill rule written before enthusiasm spends the money.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Audience, positioning and journey from the strategy skills
- Own baseline numbers: channel costs, conversion, refunds, dated
- Budget total and who may approve exceptions
- Capacity truth: who produces, reviews and ships, and how fast

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Rank bets by audience evidence and journey leak, not by channel fashion.
2. Bound each bet: budget, time, owner, decision metric, kill rule.
3. Sequence so proof and landing pages exist before spend points at them.
4. Name what will not run this quarter, so it stays not running.
5. Set the review rhythm: when counts are read and bets are killed or scaled.
6. Hand mkt-calendar the dated plan and mkt-budget the bounds.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Quarter plan: bets ranked, each bounded with owner and kill rule
- Not-running list, named so scope stays honest
- Review rhythm with decision dates
- Capacity check: production load against real people

## Example

Three bets run: fix the trial leak, one search content cluster, one bounded partner test. Paid social waits until the landing page converts organic visitors at the team's own baseline; the plan says so in writing, with the date it is revisited.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Plans that list channels instead of bets with kill rules
- Budget spread thin across everything so nothing can be judged
- Spend scheduled before the page it points to exists
- No not-running list, so every request becomes urgent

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
tools/analytics.py        baseline counts behind the plan
shared/templates/output-receipt.md
```
