---
name: mkt-content
description: Content marketing that answers buyer questions in buyer words and earns the next step. Use for articles, guides, videos and lead magnets.
---

# mkt-content

Content earns attention by answering a real question better than the alternatives, then offering one honest next step. Content written to fill a calendar teaches buyers to ignore the calendar.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `mkt-core` instead of writing around the gap.

## Inputs

- Buyer questions from support, sales, search terms already landing
- Content pillars and proof assets from brand memory
- The next step this piece earns: checklist, trial, call, reply
- Existing pieces on the topic, to refresh instead of duplicating

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Pick the question buyers already ask; write the answer in their words.
2. Teach the bounded method fully; hold back nothing the headline promised.
3. Use consented examples and own numbers, dated, or flag {{your number}}.
4. Place one next step where the answer naturally ends.
5. Check the piece against pillars: depth in owned problems, not topic tourism.
6. Score with tools/content_scorer.py and lint with tools/caption_linter.py.

## Output

Return the MarketMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Content piece answering one buyer question completely
- Next step placed once, honestly, where it belongs
- Refresh-or-new decision with the existing piece named
- Score receipt with weakest component fixed

## Example

An article titled 'Why stock counts break at the second warehouse' teaches the three reconciliation checks in full, uses a consented distributor example, and ends offering the dispatch checklist. The answer is complete whether or not anyone clicks.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Articles written for keywords no buyer ever searched
- Withholding the promised answer behind a form
- Invented statistics to sound authoritative
- Publishing to fill a calendar while buyer questions go unanswered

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
tools/content_scorer.py   seven-dimension score
tools/caption_linter.py   copy checks
shared/templates/output-receipt.md
```
