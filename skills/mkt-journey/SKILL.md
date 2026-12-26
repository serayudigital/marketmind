---
name: mkt-journey
description: Funnel and customer journey staged to the question the reader is actually asking, with leaks counted from own analytics. Use before campaigns and content plans.
---

# mkt-journey

The funnel is a diagnostic, not a law of nature. People loop, skip and return weeks later. Stage the message to the question being asked - what is this, is it for me, what does it cost, can I trust it - and count where readers actually leave.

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

- Own analytics by stage: visits, signups, trials, customers, refunds
- Questions buyers ask at each stage, from support and sales
- Existing pages and emails mapped to the stage they serve
- Price shape and friction points: forms, terms, onboarding effort

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List the questions in the order buyers ask them, not the order marketing wishes.
2. Map each existing asset to one question; assets answering none are candidates to retire.
3. Count stage conversion from own analytics, sample sizes named.
4. Find the largest leak and the question left unanswered there.
5. Design the smallest fix for that leak before adding new top-of-funnel spend.
6. Hand mkt-campaign a journey with one job per stage.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Journey map: questions, assets, counted conversion per stage
- Largest leak named with its unanswered question
- Assets to retire, merge or rewrite, with reasons
- Next fix sized small enough to test

## Example

Traffic converts to trials, but trials stall before first reconciliation. Support notes show the unanswered question is who imports opening stock. One onboarding email and a checklist answer it; more ad spend would only fill a leaking bucket faster.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Drawing a funnel nobody measured and calling it strategy
- Buying top-of-funnel traffic while the trial leak is uncounted
- Assets that answer three questions badly instead of one well
- Stage conversion quoted without sample sizes or dates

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
tools/analytics.py        funnel and channel counts as decisions
shared/templates/output-receipt.md
```
