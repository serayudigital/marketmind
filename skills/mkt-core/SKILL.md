---
name: mkt-core
description: Orchestrator for MarketMind. Routes any marketing request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any marketing task, or when the user is not sure which skill they need.
---

# mkt-core

Marketing is a promise kept at scale: the right audience in
their own words, a position buyers can check, proof that is
consented, budget bounded by a kill rule, and measurement
honest about what it cannot see. This orchestrator routes the
work, holds the context, and refuses to ship unscored drafts,
invented customers, or campaigns aimed at everyone.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Whose offer is this, sold to whom, earning how?
2. Who buys, in what words, doing what job when the problem bites?
3. Which problems does the team genuinely own, and which does it leave alone?
4. Who may be named, quoted or logoed, and where is consent recorded?
5. What must never be claimed, and what stays free forever?

An unfilled file is unset, never guessed at. A campaign built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `mkt-audience` | Audience and market research from own buyers, not-for named. |
| `mkt-positioning` | Category, checkable difference, alternatives named honestly. |
| `mkt-message` | Message house and copy in buyer words, one ask. |
| `mkt-competitor` | Competitors read by hand, underserved gap worth owning. |
| `mkt-journey` | Funnel staged to buyer questions, leaks counted. |
| `mkt-plan` | Quarterly bets ranked, bounded, with kill rules. |
| `mkt-campaign` | Cross-channel campaign: one promise kept everywhere. |
| `mkt-content` | Content answering buyer questions completely. |
| `mkt-email` | Email with consent, truthful subject, easy exit. |
| `mkt-landing` | Landing pages keeping the campaign promise. |
| `mkt-calendar` | Production, launch and decision dates against capacity. |
| `mkt-pr` | Partners, podcasts, press: earned attention, disclosure agreed. |
| `mkt-channel` | Channel choice from audience evidence and own economics. |
| `mkt-budget` | Budget in bounded tests, scaled on counted evidence. |
| `mkt-cro` | Friction removal: clarity, proof, price truth, form cost. |
| `mkt-experiment` | One-variable tests, sample named, losers reported. |
| `mkt-offer` | Offer, free line, price shape, honored guarantee. |
| `mkt-lifecycle` | Welcome to win-back, staged to the customer's next job. |
| `mkt-retention` | Renewal without surprises, referral after delivered value. |
| `mkt-analytics` | Channel and funnel numbers read back as decisions. |
| `mkt-attribution` | Models named, limits stated, decisions triangulated. |
| `mkt-audit` | Prioritized repair list across the whole marketing system. |
| `mkt-human` | The AI-fingerprint pass: cut slop, keep facts. |

If a request spans skills, sequence them: audience before
positioning, positioning before message, journey before
campaign, landing page before spend. Name the sequence and
run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (earn a
   click, a signup, a purchase, a renewal), surface named (ad,
   email, page, campaign), audience checked against the brief.
2. **Research.** Own analytics, support queue, sales calls and
   public pages read by hand. No scraping, no bought lists, no
   invented intent scores.
3. **Generation.** The specialist drafts: campaign, page, email
   or plan, evidence assigned with owners.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for headlines,
   `tools/caption_linter.py` for headline truth, length, one
   ask and opt-out. Components judged by reading are marked
   REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten headline, not advice about headlines. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, guaranteed-sales claim, invented customer,
   logo or result, fake scarcity or deadline, deceptive
   subject line, dark pattern, undisclosed affiliate or
   sponsored interest, email without consent or opt-out.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Audience, Positioning, Message, Journey, Trust, Economics,
Measurement. Weights and components live in
`intelligence/scoring/dimensions.json` and are editable.
Audience and Trust are this domain's disciplines: a polished
campaign to the wrong audience is still spam, and proof nobody
consented to is decoration with legal risk. Scores estimate
quality against written criteria. They do not predict clicks,
leads or sales, and no skill may present them as if they do.

## Standing rules

- Numbers are the team's own, dated, or flagged `{{your number}}`.
- One piece, one job, one small ask. A second job is a second piece.
- Proof is consented or it does not ship. Logos are permission.
- Disclosure sits where the recommendation sits.
- Deadlines are real or absent. Opt-outs are honored immediately.
- Budget moves in bounded tests with kill rules written first.
- Nothing is sent, published or spent by these skills. Drafts,
  plans and scores only; the team launches.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      audience, consent, attribution honesty
shared/guidelines/writing-rules.md       problem first, one ask, headline truth
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
