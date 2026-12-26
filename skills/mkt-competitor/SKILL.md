---
name: mkt-competitor
description: Competitor reading by hand: where they win, where buyers are underserved, and the honest gap worth owning. Use before positioning and campaign angles.
---

# mkt-competitor

Competitors are read to find the underserved buyer, not to copy the loudest claim. What they do better is named without flinching; what they do worse is only useful where a real buyer feels it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Competitor names buyers actually mention, from sales and support notes
- Their public pages, pricing and reviews, read directly by hand
- Win and loss reasons from the team's own deals, counted
- The status quo buyers compare against, named plainly

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read each competitor's public promise, price shape and proof as a buyer would.
2. Count win and loss reasons from own deals; separate product gaps from message gaps.
3. Name where each competitor genuinely wins, so campaigns stop fighting there.
4. Find the underserved segment or problem their position leaves behind.
5. Date every observation; competitor pages change and stale notes mislead.
6. Hand mkt-positioning the gap worth owning, with evidence.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Competitor map: promise, price shape, proof, where they win
- Underserved gap with the buyer evidence behind it
- Angles to stop using because the competitor owns them honestly
- Observations dated with sources

## Example

The largest competitor wins on integrations and says so with proof. Loss notes show small multi-site distributors churn from its setup cost. The gap worth owning is Friday reconciliation for two-site teams, not another integration list.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Scraping competitor data or buying their keyword lists as research
- Disparaging competitors instead of serving the underserved buyer
- Copying their headline and changing the logo
- Undated observations reused quarters later as if current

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
tools/trend_analyzer.py   rank gaps worth owning
shared/templates/output-receipt.md
```
