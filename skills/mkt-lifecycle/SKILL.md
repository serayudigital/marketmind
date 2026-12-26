---
name: mkt-lifecycle
description: Lifecycle marketing staged to the customer's next job: welcome, activation, habit, expansion, win-back. Use for onboarding and retention sequences.
---

# mkt-lifecycle

Lifecycle messages serve the customer's next job, not the sender's calendar. Welcome delivers the promise, activation reaches first value, and every later message earns its place by being useful at that stage.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Customer stages and the job at each, from support and product notes
- Time to first value as counted, and where customers stall
- Consent record and contact preferences per stage
- Offers that genuinely fit later stages, with terms

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Map stages by customer job: start, first value, habit, expand, return.
2. Deliver the signup promise in the first message, before any ask.
3. Trigger messages on observed behavior or its absence, with consent.
4. Cap frequency per person across all sequences, not per sequence.
5. Make exit from each sequence as easy as entry was.
6. Read stage conversion beside unsubscribes and support load.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Lifecycle map: stages, jobs, triggers, frequency cap
- Welcome and activation messages scored, promise delivered first
- Stall points named with the help that answers them
- Exit paths checked as easy as entry

## Example

New customers get the checklist immediately, then one message when opening stock import stalls - the counted stall point - offering the import help. No pitch arrives until first reconciliation is done.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Calendar blasts dressed as lifecycle because they are automated
- Welcome emails that pitch before delivering the promise
- Five sequences emailing the same person in one week
- Win-back pressure on people who already said no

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
tools/caption_linter.py   --email checks per message
tools/beats.py            sequence structure check
shared/templates/output-receipt.md
```
