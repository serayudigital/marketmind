---
name: mkt-channel
description: Channel selection from audience evidence and own economics: where attention is rented, at what counted cost. Use before budget allocation and campaign plans.
---

# mkt-channel

Channels are rented attention with different rents. The right channel is where this audience was observed, at a cost per outcome the offer can honestly carry - not where competitors are loudest.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Audience brief: where buyers were observed paying attention
- Own channel counts: spend, clicks, leads, customers, refunds, dated
- Offer economics: price shape and margin that must carry acquisition
- Creative and production capacity per channel, honestly stated

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Rank channels by audience evidence first, fashion last.
2. Count cost per lead and per customer from own numbers, refunds included.
3. Check creative fit: can the team make what this channel rewards, weekly?
4. Bound a test per new channel with a kill rule before spend.
5. Name channels deliberately not used, and the evidence for waiting.
6. Hand mkt-budget the ranked channels with counted costs.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Channel ranking with audience evidence and counted costs
- Test bounds and kill rules for unproven channels
- Not-used channels named with reasons
- Creative capacity check per channel

## Example

Search and one partner newsletter rank first: buyers were observed there and counted cost per customer fits the price shape. Paid social waits; the audience evidence is thin and the team cannot yet produce weekly creative without dropping the checklist content that converts.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Choosing channels because competitors are visible there
- Cost per click celebrated while cost per customer goes uncounted
- Channels adopted with no creative capacity to feed them
- Every channel at once, so none reaches a readable sample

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
tools/analytics.py        channel economics
tools/trend_analyzer.py   rank channel opportunities
shared/templates/output-receipt.md
```
