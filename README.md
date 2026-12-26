<p align="center">
  <img src="assets/marketmind.png" alt="MarketMind - Marketing intelligence &amp; agent skills" width="100%">
</p>

# MarketMind

**Marketing intelligence & agent skills.**

A marketing toolkit that scores what it produces. Not a generator
that hands you a campaign template - a set of skills that hand
you an audience brief, a position, a campaign or a budget, the
scores that say where it is weak, and the one thing to fix next.
Built for how buying actually works: the right audience in their
own words, a difference buyers can check, consented proof,
budget bounded by a kill rule, and measurement honest about
what it cannot see.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold whose offer this is,
who buys and in what words, which problems the team genuinely
owns, who consented to be named or quoted, what stays free,
and what may never be claimed.

Every skill reads them. The result is that no skill ever asks
"what do we sell?" twice, and an ad, an email and a landing
page sound like the same company. Consent and the
prohibited-claims list live in one place, so neither is
improvised under quarter-end pressure.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Audience,
Positioning, Message, Journey, Trust, Economics, Measurement -
each broken into weighted components. Audience and Trust are
this domain's disciplines: a polished campaign to the wrong
audience is still spam, and proof nobody consented to is
decoration with legal risk. A guaranteed-sales claim, an
invented customer or logo, fake scarcity, a dark pattern, a
bought list or an undisclosed affiliate fee fails validation
outright; it is not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what the headline must carry, why
a customer renews, how an offer is checked before the first
click, which channel signals a team can observe itself, and how
to read campaign counts without inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you export yourself and give them back
as a decision. `analytics.py` reads your channel rows - spend,
clicks, leads, customers, refunds - and answers what a lead and
a customer actually cost, where the funnel leaks, and which
channel's cheap leads refund. `swipe.py` ranks variants by
conversions per 100 reached, with unsubscribes beside every
winner and small samples named as small. `trend_analyzer.py`
ranks channel and topic opportunities you observed against
audience fit, intent, economics, readiness and decay.

None has a benchmark in it, because there is no published
benchmark for a healthy funnel in your segment. They compare
your rows to each other and tell you when the sample is too
small to conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a
draft - including a campaign aimed at everyone, proof nobody
consented to, or a deadline marketing invented.

---

## Install

```bash
/plugin marketplace add serayudigital/marketmind
/plugin install marketmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/marketmind
```

Then set up your brand memory - ten minutes, and it is the
difference between campaigns you ship and campaigns you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `mkt-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `mkt-audience` | Audience and market research from own buyers, not-for named. |
| `mkt-positioning` | Category, checkable difference, alternatives named honestly. |
| `mkt-message` | Message house and copy in buyer words, one ask. |
| `mkt-competitor` | Competitors read by hand, underserved gap worth owning. |
| `mkt-journey` | Funnel staged to buyer questions, leaks counted. |
| `mkt-plan` | Quarterly bets ranked, bounded, with kill rules. |

### Campaign and content

| Skill | What it does |
| --- | --- |
| `mkt-campaign` | Cross-channel campaign: one promise kept everywhere. |
| `mkt-content` | Content answering buyer questions completely. |
| `mkt-email` | Email with consent, truthful subject, easy exit. |
| `mkt-landing` | Landing pages keeping the campaign promise. |
| `mkt-calendar` | Production, launch and decision dates against capacity. |
| `mkt-pr` | Partners, podcasts, press: earned attention, disclosure agreed. |

### Growth and conversion

| Skill | What it does |
| --- | --- |
| `mkt-channel` | Channel choice from audience evidence and own economics. |
| `mkt-budget` | Budget in bounded tests, scaled on counted evidence. |
| `mkt-cro` | Friction removal: clarity, proof, price truth, form cost. |
| `mkt-experiment` | One-variable tests, sample named, losers reported. |

### Lifecycle and measurement

| Skill | What it does |
| --- | --- |
| `mkt-offer` | Offer, free line, price shape, honored guarantee. |
| `mkt-lifecycle` | Welcome to win-back, staged to the customer's next job. |
| `mkt-retention` | Renewal without surprises, referral after delivered value. |
| `mkt-analytics` | Channel and funnel numbers read back as decisions. |
| `mkt-attribution` | Models named, limits stated, decisions triangulated. |
| `mkt-audit` | Prioritized repair list across the whole marketing system. |
| `mkt-human` | The AI-fingerprint pass: cut slop, keep facts. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type campaign --keywords "stock counts"

# headlines, ranked as promises the page must keep
python3 tools/hookscore.py headlines.txt --keywords "stock counts"

# the copy checks: headline truth, length, one ask, opt-out
python3 tools/caption_linter.py email.txt --email
python3 tools/caption_linter.py offer.txt --ad

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# campaign brief structure checks
python3 tools/beats.py brief.txt

# variants, ranked by conversions per 100 reached
python3 tools/swipe.py variants.tsv

# your channel export, read back
python3 tools/analytics.py channels.tsv

# channel and topic opportunities, ranked with decay
python3 tools/trend_analyzer.py opportunities.tsv
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a guaranteed-sales claim,
an invented customer or result, fake scarcity or a fake
deadline, a deceptive subject line, a dark pattern, email
without consent or opt-out, or an affiliate recommendation
without disclosure. That makes it usable as a gate, not just
a report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict sales.** Every score estimates quality
  against written criteria. The tools are checklists with
  weights: they are good at killing campaigns aimed at everyone
  and invented proof, and they cannot tell you which of two
  good campaigns converts. Nothing that reads text can, because
  that is decided by the buyer, the budget and the timing.
- **It does not fabricate.** No invented customers, logos,
  results or statistics under your name. Not even as a
  placeholder that looks plausible. If a number is needed and
  you did not supply it, the draft ships with
  `{{your number}}` in it and a flag.
- **It does not scrape or buy lists.** No harvested contacts,
  no purchased intent data, no reading a competitor's private
  data. Research works from your analytics, your support queue
  and public pages you read by hand.
- **It does not send, publish or spend.** It produces drafts,
  plans and scores. You launch, from your own accounts, and
  opt-outs are honored the moment they arrive.
- **It does not do pressure marketing.** No fake scarcity, fake
  deadlines, dark patterns or deceptive subject lines. Growth
  here means being the clearest honest answer to a real problem.
- **It does not promise a result.** It measures, and it tells
  you what it measured.

---

## Repository layout

```
serayudigital/marketmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + mkt-core as the orchestrator
│   ├── mkt-core/                the orchestrator
│   ├── mkt-audience/  mkt-positioning/  mkt-message/
│   ├── mkt-campaign/  mkt-content/  mkt-email/
│   ├── mkt-channel/   mkt-budget/   mkt-cro/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              marketing facts and writing rules
│   ├── knowledge/               headline families, campaign rubric, slop lexicon
│   ├── templates/               campaign brief, headline bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Marketing.
