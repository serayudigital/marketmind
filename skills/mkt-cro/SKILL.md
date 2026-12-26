---
name: mkt-cro
description: Conversion rate optimization as friction removal: clarity, proof, price truth, form cost. Use to improve landing, signup and checkout pages.
---

# mkt-cro

CRO is removing reasons to leave, not adding pressure to stay. The honest levers are clarity of promise, proof beside claims, price visible early, and forms that ask only what the next step needs.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Page analytics: visits, conversions, where readers leave, dated
- Buyer questions and objections from support and sales
- Current page promise versus campaign promise, compared
- Price shape, terms and effort to start, as buyers see them

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the page as a first-time buyer: promise, proof, price, ask, in order.
2. List friction: unclear headline, unproven claim, hidden price, long form.
3. Fix clarity before persuasion; most leaks are confusion, not resistance.
4. Change one variable per test and name the sample in advance.
5. Read conversions beside refunds; pressure that converts and refunds is failure.
6. Keep winners, document losers, and retire dark patterns on sight.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Friction audit ranked by counted leak and buyer questions
- One-variable test plan with sample named in advance
- Conversion read beside refunds and unsubscribes
- Dark patterns found and removed, listed plainly

## Example

The signup page hid price until after account creation. Showing the price shape beside the form and cutting four unused fields lifted trial starts in the team's own counts, with refunds flat - clarity, not pressure, did the work.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Countdown timers and confirmshaming dressed as optimization
- Testing button colors while the promise stays unclear
- Winners declared on samples too small to conclude anything
- Conversion gains bought with refunds nobody counted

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
tools/swipe.py            variant rates with guardrails
tools/content_scorer.py   page score
shared/templates/output-receipt.md
```
