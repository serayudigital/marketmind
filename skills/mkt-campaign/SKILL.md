---
name: mkt-campaign
description: Cross-channel campaign built as one promise kept everywhere: audience, offer, proof, landing page, budget bound, kill rule. Use to design and launch campaigns.
---

# mkt-campaign

A campaign is one promise repeated honestly across channels, landing on a page that keeps it. Channels differ in format, never in facts: same audience, same offer, same price story, same limits.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Campaign brief: audience, problem, promise, proof, offer, price shape
- Landing page that keeps the headline promise, checked before spend
- Budget bound, decision metric, baseline and kill rule
- Channel list with the job each channel does in the journey

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the brief first; a campaign without a brief is spend looking for a reason.
2. Check the landing page keeps every headline promise before any channel launches.
3. Adapt format per channel while keeping facts, price and limits identical.
4. Bound the test: budget, dates, owner, kill rule written in advance.
5. Score each piece with tools/content_scorer.py; FAIL overrides stop the launch.
6. Launch small, read counts against own baseline, then scale or kill on the rule.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Campaign brief and channel plan with one job per channel
- Pieces scored, weakest components fixed before launch
- Budget bound, decision metric and kill rule in writing
- Launch checklist: page, proof, disclosure, tracking, opt-out

## Example

A two-site distributor campaign runs search and one partner newsletter, both promising Friday reconciliation, both landing on the checklist page with consented proof and price shape. The test bound and kill rule are written before the first click is bought.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Different promises per channel landing on a page that keeps none
- Launching spend before the landing page is checked
- No kill rule, so weak campaigns die slowly and expensively
- Scaling on clicks while refunds go unread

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
tools/content_scorer.py   score every piece before launch
tools/beats.py            campaign brief structure check
shared/templates/output-receipt.md
```
