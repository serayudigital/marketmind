---
name: mkt-landing
description: Landing pages that keep the campaign promise: headline, proof, price shape, friction named, one ask. Use for campaign, product and signup pages.
---

# mkt-landing

A landing page has one job: keep the promise that earned the click and make the next step easy to take or decline. Every element either serves that job or competes with it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Campaign promise and headline that earned the click
- Audience, problem in their words, consented proof
- Offer, honest price shape, terms and effort to start
- The one conversion action and what happens after it

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Match the headline to the campaign promise word for word in meaning.
2. Open on the problem and difference; company history waits.
3. Place consented proof beside claims; name limits before the form.
4. Show price shape, terms and effort before asking for details.
5. Ask only for fields the next step genuinely needs.
6. Score with tools/content_scorer.py --type landing; fix the weakest component.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Landing page draft scored, promise matched to campaign
- Proof, limits and price shape placed before the ask
- Form fields each justified by the next step
- After-click path stated: what happens, when, from whom

## Example

The checklist page repeats the campaign headline, shows the three checks, names the manual returns limit, states the price shape, and asks for an email only because the checklist is sent there. Declining costs nothing and says so.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Headlines that change the promise after the click
- Forms harvesting fields the next step does not need
- Price hidden until after signup, discovered like a trap
- Fake countdowns, fake viewer counts and other theatre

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
tools/content_scorer.py   --type landing score
tools/caption_linter.py   copy checks
shared/templates/output-receipt.md
```
