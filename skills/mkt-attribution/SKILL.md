---
name: mkt-attribution
description: Attribution read honestly: models named, limits stated, decisions triangulated. Use before budget shifts based on platform reports.
---

# mkt-attribution

Attribution is a model, not a fact. Last click flatters closers, first click flatters openers, and every platform grades its own homework. Decisions name which model they trusted and what it cannot see.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Channel reports as each platform states them, with windows named
- Own records: signups, customers, refunds, dates, source fields
- Customer words: how buyers say they found the offer
- Budget decision the attribution read must support

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List each model's blind spot before quoting its numbers.
2. Reconcile platform conversions against own customer records.
3. Triangulate with buyer words and bounded holdout or pause tests.
4. State the decision's sensitivity: what would change the call.
5. Never let a platform report be the only witness for its own budget.
6. Record the model trusted, so next quarter reads the same way.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Attribution read: models compared, blind spots named
- Platform numbers reconciled to own customer records
- Decision with sensitivity stated in plain words
- Model choice recorded for consistent future reads

## Example

A platform claims credit for customers the CRM shows arrived via the partner newsletter weeks earlier. The budget decision trusts reconciled customer records and buyer words, and says what evidence would reverse it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Last-click numbers treated as physical law
- Platforms grading their own homework unchallenged
- Attribution windows changed mid-quarter to flatter results
- Budget shifted on model output nobody can explain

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
tools/analytics.py        reconciled channel counts
shared/templates/output-receipt.md
```
