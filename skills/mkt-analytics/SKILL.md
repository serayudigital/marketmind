---
name: mkt-analytics
description: Marketing analytics read back as decisions: channel economics, funnel leaks, score versus outcome. Use for reporting and budget reviews.
---

# mkt-analytics

Analytics earns its keep when a number changes a decision. Every report names its baseline, its sample and the decision it feeds; a dashboard nobody acts on is decoration with a login.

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

- Own exports: channel, spend, clicks, leads, customers, refunds, dates
- Decision each report must feed: kill, scale, fix, wait
- Baseline period and why it is comparable
- Score receipts if drafts were scored before launch

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Start from the decision, then choose the few numbers that decide it.
2. Compare to own baseline with dates and sample sizes named.
3. Read winners beside refunds, unsubscribes and support load.
4. Use tools/analytics.py on channel rows; name the largest leak.
5. Check score versus counted outcome to calibrate the rubric.
6. End with decisions, owners and dates - not with charts.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Decision report: numbers, baseline, sample, decision, owner
- Channel economics counted: cost per lead and per customer
- Largest funnel leak named with its fix
- Score-versus-outcome read for rubric calibration

## Example

Channel rows show partner newsletter customers costing less than search with refunds flat, while one paid channel's cheap leads refund at twice the rate. Budget moves on that read, and the report names the sample behind each claim.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarks imported from blogs instead of own baselines
- Clicks reported while refunds sit in another system
- Samples too small to conclude, presented as findings
- Dashboards maintained for meetings that decide nothing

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
tools/analytics.py        channel rows as decisions
tools/swipe.py            variant rates with guardrails
shared/templates/output-receipt.md
```
