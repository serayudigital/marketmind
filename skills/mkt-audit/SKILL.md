---
name: mkt-audit
description: Marketing audit across audience, message, funnel, channels and measurement, prioritized by counted impact. Use for quarterly reviews and new-team handovers.
---

# mkt-audit

An audit is a prioritized repair list, not a tour of everything. It reads audience evidence, message truth, funnel leaks, channel economics and measurement honesty, then ranks fixes by counted impact and effort.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Brand memory, plan, calendar and budget as they stand
- Own analytics: channels, funnel stages, refunds, dated
- Live pages, emails and ads as buyers actually see them
- Consent, disclosure and opt-out handling as implemented

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check audience evidence: segments counted or merely asserted?
2. Check message truth: promises kept, proof consented, price visible?
3. Count funnel leaks and channel economics from own numbers.
4. Verify consent, disclosure and opt-out work as implemented, not as intended.
5. Rank fixes by counted impact against effort; name the top three.
6. Assign owners and dates; an audit without them is a lecture.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Audit report ranked by counted impact and effort
- Top three fixes with owners and dates
- Consent and disclosure gaps listed plainly
- What to stop doing, named so it stops

## Example

The audit finds strong search content, a trial leak at stock import, and one paid channel whose cheap leads refund heavily. Fixes rank: import help first, kill the channel second, refresh the top article third - each with an owner and date.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Audits that list fifty findings and prioritize none
- Checking intentions instead of the live page buyers see
- Recommendations with no owner, date or counted impact
- New channels proposed while consent handling is broken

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
tools/analytics.py        counted leaks and economics
tools/content_scorer.py   score live pieces
shared/templates/output-receipt.md
```
