---
name: mkt-experiment
description: Honest A/B and marketing experiments: one variable, sample named in advance, losers reported. Use to test headlines, pages, emails and offers.
---

# mkt-experiment

An experiment is a question with a stop rule. One variable changes, the sample and decision metric are named before launch, and the result - including the embarrassing loser - is written where the next team will find it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Hypothesis: change, audience, expected direction, reason
- Baseline from own analytics, dated, with sample size
- Decision metric and the guardrail metric beside it
- Traffic or list size available, honestly stated

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the hypothesis and kill/keep rule before building variants.
2. Change one variable; everything else stays identical, including price truth.
3. Name the sample in advance; small samples are labelled small, not spun.
4. Run to the named sample without peeking-and-stopping on a good day.
5. Read the winner beside guardrails: refunds, unsubscribes, support load.
6. Record the result and the decision in the headline bank or state notes.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment brief: hypothesis, variable, sample, decision rule
- Result with counts, sample size and guardrails read together
- Keep, kill or retest decision with owner and date
- Loser documented beside the winner

## Example

Two checklist headlines run to a sample named in advance. The specific warehouse headline wins on signups with unsubscribes flat; the clever one is recorded as the loser with its counts, so nobody re-tests it next quarter.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Five variables changed, winner credited to the favorite
- Stopping early on a lucky day and calling it significance
- Guardrails ignored while the headline metric is celebrated
- Losers deleted, so the team pays to learn them again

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
tools/swipe.py            variant rates, small samples named
shared/templates/output-receipt.md
```
