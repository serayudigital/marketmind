---
name: mkt-human
description: The AI-fingerprint pass for marketing copy: cut slop, keep facts, sound like the people behind the offer. Use on any draft before it ships.
---

# mkt-human

Marketing copy fails when it sounds like every other company's copy. This pass cuts fingerprint phrases, restores buyer words and specific proof, and refuses to polish drafts carrying guarantees or dark patterns.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Draft copy: ad, email, page or post
- Voice file: words used, words never used, headline habit
- Buyer words and consented proof the draft may use
- Facts that must survive editing exactly: price, terms, limits

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py; note slop density and flat rhythm.
2. Cut fingerprint phrases; replace adjectives with checkable specifics.
3. Restore buyer words for the problem and plain verbs for the ask.
4. Refuse drafts with guarantees, fake scarcity or dark patterns; delete, do not polish.
5. Read aloud as the named human who signs it.
6. Re-score with tools/content_scorer.py after the pass.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Revised draft with slop cut and facts intact
- Edits listed: what was cut and what replaced it
- Refusal with reason when the draft carries prohibited claims
- Score before and after, weakest component named

## Example

A landing draft full of 'unlock the power of synergy' becomes: 'Stock counts across two warehouses, reconciled by Friday. Returns still need a manual check.' Specific, checkable, and signed by a person who exists.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Polishing a guarantee until it sounds respectable
- Swapping slop for different slop with a thesaurus
- Editing out limits and price truth to sound smoother
- Copy no named human would say out loud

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
tools/detector.py         slop density and rhythm
tools/humanizer.py        the fingerprint pass
shared/templates/output-receipt.md
```
