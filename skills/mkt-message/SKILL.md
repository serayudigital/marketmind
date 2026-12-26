---
name: mkt-message
description: Message house and copy that says the position in buyer words: headline promise, proof, limits, one call to action. Use for ads, pages, emails and decks.
---

# mkt-message

A message is a promise with a structure: problem in their words, difference they can check, proof that is consented, limits named before signup, one small ask. Anything else is decoration competing with the ask.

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

- Positioning from mkt-positioning and audience words from mkt-audience
- Consented proof: stories, results, dates, logos with permission
- Offer and honest price shape, including what stays free
- The one action this piece must earn

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open with the problem in the reader's words, before introducing the company.
2. State the difference checkably; tie every feature to the named problem or cut it.
3. Place proof beside the claim it supports, consented and dated.
4. Name limits and price shape before the call to action, not after signup.
5. Write headline options by family and rank them with tools/hookscore.py.
6. Score the draft with tools/content_scorer.py; fix the weakest component, then ship.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Message house: promise, three proof points, limits, one ask
- Headline options ranked, truthful ones first
- Draft scored on the seven dimensions, weakest fixed
- Claims each tied to a consented source or flagged {{your number}}

## Example

Headline: 'Stock counts across two warehouses, reconciled by Friday.' The page opens on the spreadsheet ritual, shows a consented distributor workflow, names the manual returns check as a limit, states the price shape, and asks for one thing: see the checklist.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Headlines that promise what the page does not deliver
- Feature lists addressed to a job title instead of a problem
- Invented proof, logos or numbers to sound established
- Three calls to action competing until none is taken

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
tools/hookscore.py        rank headline options
tools/content_scorer.py   seven-dimension score
shared/templates/output-receipt.md
```
