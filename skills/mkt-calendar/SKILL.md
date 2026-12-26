---
name: mkt-calendar
description: Campaign calendar that sequences production, launches and reviews against real capacity. Use to schedule quarters, launches and content.
---

# mkt-calendar

A calendar is capacity made visible. It sequences proof before spend, pages before campaigns, and reviews before renewals of budget - and it shows what will not happen, so the team stops pretending otherwise.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Plan from mkt-plan: bets, bounds, owners, kill rules
- Production capacity: who writes, designs, reviews, ships
- Fixed dates that are real: launches, events, seasonal demand observed
- Review rhythm for reading counts and killing or scaling bets

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Place dependencies first: proof, page, tracking, then campaign.
2. Load production against real people; overfull weeks move scope, not quality.
3. Mark decision dates where counts are read and kill rules applied.
4. Leave slack for the support question that becomes next month's content.
5. Publish the not-running list beside the calendar.
6. Review the calendar against counted results, not against effort spent.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Dated calendar: production, launch and decision dates
- Capacity load per owner, overfull weeks resolved by scope
- Dependencies ordered: proof and page before spend
- Not-running list kept visible

## Example

March shows the checklist page shipping before the partner campaign, the trial-leak fix before new spend, and a decision date where the partner test is killed or scaled on its written rule. Two requested campaigns sit on the not-running list with reasons.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Calendars that schedule spend before the page exists
- Every week full, so quality quietly becomes the slack
- Seasonal dates invented instead of observed in own data
- No decision dates, so weak campaigns renew by inertia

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
tools/beats.py            brief structure check per campaign
shared/templates/output-receipt.md
```
