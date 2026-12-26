---
name: mkt-pr
description: Collaboration and PR earned with a real story: partners, podcasts, press and communities, with disclosure. Use for outreach to collaborators and media.
---

# mkt-pr

Earned attention is borrowed trust. A partner, podcast or publication lends its audience because the story serves that audience first. Pitches that serve only the sender are spam with a subject line.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Audience overlap evidence: who they reach and why it fits
- A story or artifact their audience genuinely benefits from
- Consented proof and a named human who will show up
- Disclosure terms: affiliate, sponsorship, reciprocal promotion

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Research the outlet or partner by hand: audience, recent work, fit.
2. Lead with what their audience gets, not with the product.
3. Offer a bounded artifact or story, with proof consented and dated.
4. Agree disclosure before anything runs: affiliate, sponsored, reciprocal.
5. Make declining easy and final; one follow-up that adds value, then stop.
6. Measure replies and downstream signups against own baseline, refunds included.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Pitch scored, audience benefit first, disclosure agreed
- Partner fit evidence with sources and dates
- Artifact or story offered, bounded and real
- Follow-up plan: one value-adding touch, then stop

## Example

A warehouse-operations newsletter is offered the reconciliation checklist its readers keep asking about, with a consented distributor story and affiliate terms disclosed in the pitch itself. The editor can say no in one word and the sequence ends.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Mass pitches with the outlet name mail-merged in
- Undisclosed affiliate or reciprocal deals dressed as editorial
- Borrowed logos implying endorsement that never happened
- Follow-ups that add pressure instead of value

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
tools/content_scorer.py   score the pitch
tools/caption_linter.py   --ad disclosure checks
shared/templates/output-receipt.md
```
