---
name: mkt-email
description: Email marketing with consent: welcome, nurture and campaign emails people asked for, with opt-out honored. Use for lists, sequences and newsletters.
---

# mkt-email

Email is borrowed inbox trust. People opted in for a promise; every send either keeps that promise or spends the trust. Consent, relevance and an easy exit are the whole strategy; volume is not.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- List consent record: how people joined and what they were promised
- Audience segment and the problem this email serves
- Offer, proof and price shape if anything is sold
- Sender identity and reply path a human actually reads

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Segment by problem and stage, not by who has not unsubscribed yet.
2. Write a subject line that tells the truth about the email.
3. Deliver the promised value before any ask; one email, one job.
4. Disclose affiliate or sponsored content where the recommendation sits.
5. Make unsubscribe one click and honor it immediately, everywhere.
6. Lint with tools/caption_linter.py --email and score before sending.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Email draft scored, subject truthful, one job
- Segment definition with consent basis named
- Unsubscribe and reply path checked working
- Send decision: who gets it, who is deliberately excluded

## Example

A welcome email delivers the promised reconciliation checklist in the first lines, asks which warehouse problem bites hardest, and signs with a named human who reads replies. No pitch until the promise is kept.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Buying or scraping lists and calling it email marketing
- Fake Re: subject lines and other borrowed familiarity
- Blasting the whole list because segmentation takes effort
- Unsubscribe links that require a login, a form or a phone call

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
tools/caption_linter.py   --email consent and opt-out checks
tools/content_scorer.py   seven-dimension score
shared/templates/output-receipt.md
```
