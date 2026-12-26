---
name: mkt-audience
description: Audience and market research from the team's own buyers, support queue and sales calls, with segments and the not-for named. Use before targeting, campaigns and channel choices.
---

# mkt-audience

An audience copied from a template is a wish. An audience counted from people who bought, stayed and paid - and from the ones who refunded or never should have signed up - is a targeting instrument.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Buyers, churned and refunded customers, with segment and outcome
- Support, sales-call and review words, quoted where possible
- Offers, price shape and delivery capacity as they really are
- Segments the team already suspects are wrong, and why

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Count bought-and-stayed customers by segment, trigger and problem; do the same for refunded and churned.
2. Collect the audience's own words for the problem; marketing language comes from buyers, not brainstorms.
3. Write segments as checkable facts: situation, trigger, current way, budget shape.
4. Name the not-for with the same care, and where those people are sent instead.
5. Mark every pattern with its count and date range; thin evidence is labelled thin.
6. Hand the audience brief to mkt-positioning and mkt-channel as a gate, not decoration.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Audience brief: segments, triggers, problem in buyer words
- Not-for list with the refund or churn evidence behind each entry
- Counts and date ranges beside every pattern claimed
- Channels where this audience was actually observed paying attention

## Example

Buyers cluster in multi-site distributors whose stock counts broke at the second warehouse; single-site shops refunded because a spreadsheet was honestly enough. The audience brief names the second site as the trigger and single-site as the not-for, however large that segment looks.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Defining the audience as everyone with a budget, then wondering why refunds are high
- Personas invented in a workshop with no buyer ever quoted
- Segments nobody can verify, like 'growth-minded businesses'
- No not-for, so every campaign somehow targets everyone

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
tools/trend_analyzer.py   rank channel and topic opportunities
shared/templates/output-receipt.md
```
