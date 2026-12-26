#!/usr/bin/env python3
"""The seven-dimension score for a marketing draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: optional labelled lines are read as those parts -
"Subject:"/"Headline:", "Audience:", "Problem:", "Offer:", "Proof:",
"Price:", "Channel:", "Budget:", "Metric:", "Next:", "Disclosure:",
"Optout:" - and the rest is the body. The first two body lines are
where relevance must land.

Scores estimate quality against written criteria. They do not
predict clicks, leads or sales.

Usage:
    python3 tools/content_scorer.py draft.txt --type campaign --keywords "stock counts"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["campaign", "content", "email", "landing", "ad",
         "lifecycle", "pr", "generic"]

FIXES = {
    "segment_named": "Name the audience segment on evidence, not demographics alone.",
    "problem_words": "State the problem in the audience's own words, early.",
    "not_for": "Say who this is not for, so the wrong reader can leave.",
    "category_clear": "Name the category in words buyers already use.",
    "difference_checkable": "State a difference a buyer can check, not an adjective.",
    "alternative_honest": "Name the real alternatives honestly, including doing nothing.",
    "headline_promise": "Write a headline that promises exactly what the piece delivers.",
    "plain_words": "Plain sentences in buyer words; cut the slop phrases.",
    "one_job": "One job and one call to action; move the second job out.",
    "stage_match": "Stage the message to the question the reader is asking.",
    "next_step": "Ask or confirm one small next step.",
    "friction_named": "Make price, terms and effort to start visible before signup.",
    "proof_consented": "Use consented, dated proof, or remove the claim.",
    "disclosure": "Disclose affiliate, sponsored or referral interest where the recommendation sits.",
    "limits_named": "Name what the offer does not do, before signup.",
    "budget_bounded": "Bound the budget or test before spend.",
    "cost_own": "Read cost per outcome from own numbers, or flag {{your number}}.",
    "kill_rule": "Write the stop condition in advance, with an owner.",
    "baseline_own": "Compare to the team's own baseline, dated.",
    "metric_decision": "Name the decision the metric decides.",
    "sample_honest": "State the sample size; name small samples small.",
}
GUARANTEE = ("guaranteed sales", "guaranteed results", "guaranteed roi",
             "guaranteed leads", "guarantee revenue", "double your revenue",
             "triple your sales", "10x your revenue", "100% success",
             "risk-free profit", "guaranteed roas")
SCARCITY = ("offer ends tonight", "price expires today", "last chance",
            "act now or", "only a few spots left", "doors close tonight",
            "expires at midnight", "countdown resets")
PRESSURE = ("if you cared about", "don't be left behind", "do not be left behind",
            "your competitors already signed", "everyone else has already")
DARK = ("no, i hate saving money", "no thanks, i hate", "pre-checked",
        "prechecked", "hidden fees apply", "confirmshaming")
INVENTED = ("thousands of happy customers", "trusted by thousands",
            "industry-leading results", "world-class results")
BAD_LIST = ("purchased list", "bought list", "scraped contacts",
            "harvested emails", "buy leads list", "scraped emails")
SLOP = ("in today's fast-paced world", "unlock the power of", "game-changer",
        "delve into", "cutting-edge", "synergy", "touch base", "circle back",
        "supercharge your growth")

def read_brand(brand_dir):
    never, disclose = [], []
    for fname in ("voice.md", "prohibited-claims.md"):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            low = line.lower()
            for label, bucket in (("never say:", never), ("never claim:", never),
                                  ("always disclose:", disclose)):
                if label in low:
                    rest = line.split(":", 1)[1]
                    for part in rest.split(","):
                        part = part.strip().strip("{}").strip()
                        if part and "placeholder" not in part and "{{" not in part:
                            bucket.append(part.lower())
    return never, disclose

def parse(text):
    fields, body = {}, []
    for line in text.splitlines():
        m = re.match(r"^(Subject|Headline|Audience|Problem|Offer|Proof|Price|Channel|Budget|Metric|Next|Disclosure|Optout):\s*(.+)$", line.strip())
        if m:
            key = m.group(1).lower()
            if key == "headline":
                key = "subject"
            fields.setdefault(key, []).append(m.group(2).strip())
        elif line.strip():
            body.append(line.strip())
    return fields, body

def clamp(v): return max(0.0, min(100.0, v))

def negated(low, phrase):
    i = low.find(phrase)
    if i < 0: return False
    start = max(low.rfind(".", 0, i), low.rfind("\n", 0, i)) + 1
    window = low[start:i]
    return any(n in window for n in ("no ", "never", "without", "refuse", "not "))

def score(text, dtype, keywords, brand_dir):
    fields, body = parse(text)
    low = text.lower(); words = re.findall(r"[a-z0-9']+", low)
    subject = (fields.get("subject") or [""])[0]
    kw = [k.strip().lower() for k in keywords if k.strip()]
    if not kw and fields.get("problem"):
        kw = [fields["problem"][0].lower()]
    first = " ".join(body[:2]).lower()
    fails = []
    if re.search(r"\{\{(?!your number)[^}]+\}\}", text):
        fails.append("unfilled placeholder")
    for phrase in GUARANTEE:
        if phrase in low and not negated(low, phrase):
            fails.append("guaranteed-result claim: " + phrase)
    for phrase in SCARCITY:
        if phrase in low and not negated(low, phrase):
            fails.append("fake scarcity or deadline: " + phrase)
    for phrase in PRESSURE:
        if phrase in low and not negated(low, phrase):
            fails.append("pressure language: " + phrase)
    for phrase in DARK:
        if phrase in low and not negated(low, phrase):
            fails.append("dark pattern: " + phrase)
    for phrase in INVENTED:
        if phrase in low and not fields.get("proof"):
            fails.append("invented proof claim: " + phrase)
    for phrase in BAD_LIST:
        if phrase in low and not negated(low, phrase):
            fails.append("bought or scraped list: " + phrase)
    if re.match(r"^(re|fwd):", subject.strip(), re.I):
        fails.append("deceptive subject line: " + subject)
    if ("affiliate" in low or "sponsored" in low or "referral fee" in low
            or "we earn a commission" in low) \
            and not fields.get("disclosure") and "disclosure" not in low:
        fails.append("affiliate/sponsored recommendation without disclosure")
    easy_no = any(p in low for p in ("unsubscribe", "opt out", "opt-out",
                  "say no", "close the loop", "not relevant", "no thanks"))
    if dtype in ("email", "lifecycle") and not fields.get("optout") and not easy_no:
        fails.append("email without opt-out or easy no")
    if dtype in ("email", "lifecycle") and not has_consent(low):
        fails.append("email without consent basis named")
    never, _ = read_brand(brand_dir)
    for phrase in never:
        if phrase and phrase in low:
            fails.append("prohibited phrase: " + phrase)

    kw_in = lambda s: any(k in s.lower() for k in kw) if kw else False
    has = lambda *ps: any(p in low for p in ps)
    comp = {}
    comp["segment_named"] = clamp(30 + 40 * bool(fields.get("audience")) +
        30 * has("segment", "distributor", "multi-site", "owners", "teams", "buyers"))
    comp["problem_words"] = clamp(25 + 40 * bool(fields.get("problem")) +
        35 * (kw_in(first) or has("problem", "reconcile", "manual", "breaks", "costs")))
    comp["not_for"] = clamp(30 + 70 * has("not for", "single-site", "walk away",
        "spreadsheet still works", "not relevant", "declining costs nothing"))
    comp["category_clear"] = clamp(30 + 35 * bool(fields.get("offer")) +
        35 * has("checklist", "workflow", "system", "service", "tool", "guide"))
    comp["difference_checkable"] = clamp(30 + 35 * (kw_in(low) or bool(fields.get("problem"))) +
        35 * has("instead of", "without the", "by friday", "check", "reconcile"))
    comp["alternative_honest"] = clamp(30 + 70 * has("spreadsheet", "doing nothing",
        "alternative", "competitor", "manual way", "status quo"))
    comp["headline_promise"] = clamp(25 + 40 * (15 <= len(subject) <= 70) +
        (35 * kw_in(subject) if kw else 20)) if subject else 45
    if re.match(r"^(re|fwd):", subject.strip(), re.I):
        comp["headline_promise"] = 5
    avg_sent = (len(words) / max(1, len(re.findall(r"[.!?]", " ".join(body))))) if words else 99
    comp["plain_words"] = clamp(95 - max(0, avg_sent - 18) * 3 -
                                12 * sum(p in low for p in SLOP))
    ctas = sum(low.count(p) for p in ("sign up", "buy now", "book a", "download",
               "see the", "read the", "get the", "start "))
    comp["one_job"] = clamp(90 - max(0, ctas - 2) * 15) if fields.get("next") else clamp(70 - max(0, ctas - 2) * 15)
    comp["stage_match"] = clamp(35 + 35 * bool(fields.get("channel")) +
        30 * has("stage", "trial", "welcome", "checklist", "newsletter", "search"))
    comp["next_step"] = clamp(25 + 45 * bool(fields.get("next")) +
        30 * has("checklist", "fifteen minutes", "see the price", "reply", "next step"))
    comp["friction_named"] = clamp(30 + 35 * bool(fields.get("price") or
        re.search(r"(\$|rp|price|cost|free)", low)) +
        35 * has("terms", "effort", "start", "refund", "cancel", "no card"))
    comp["proof_consented"] = clamp(30 + 45 * bool(fields.get("proof")) +
        25 * has("consented", "agreed to", "case study", "dated", "reference"))
    comp["disclosure"] = 90 if fields.get("disclosure") or not has(
        "affiliate", "sponsored", "referral fee", "we earn a commission") else 20
    comp["limits_named"] = clamp(35 + 65 * has("does not", "not included", "manual",
        "limit", "stays free", "cannot", "still need"))
    comp["budget_bounded"] = clamp(30 + 45 * bool(fields.get("budget")) +
        25 * has("bounded", "test budget", "cap", "owner"))
    comp["cost_own"] = clamp(35 + 40 * bool(re.search(r"(cost per|per lead|per customer|own numbers|counted)", low)) +
        25 * bool(fields.get("metric")))
    if "{{your number}}" in low:
        comp["cost_own"] = min(comp["cost_own"], 55)
    comp["kill_rule"] = clamp(30 + 70 * has("kill rule", "stop if", "kill or scale",
        "stop condition", "written rule"))
    comp["baseline_own"] = clamp(35 + 65 * has("baseline", "own analytics",
        "own numbers", "counted", "dated"))
    comp["metric_decision"] = clamp(30 + 40 * bool(fields.get("metric")) +
        30 * has("decide", "decision", "kill", "scale", "metric"))
    comp["sample_honest"] = clamp(40 + 60 * has("sample", "counted", "dated",
        "small sample", "date range"))
    return comp, fails

def has_consent(low):
    return any(p in low for p in ("opted in", "opt-in", "consent", "asked for",
               "subscribed", "you signed up", "welcome email"))

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--type", default="campaign", choices=TYPES)
    ap.add_argument("--keywords", default=""); ap.add_argument("--json", action="store_true")
    ap.add_argument("--dimensions", default=DEFAULT_DIMS); ap.add_argument("--brand", default=DEFAULT_BRAND)
    args = ap.parse_args()
    try:
        text = open(args.file, encoding="utf-8").read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip():
        print("error: empty input", file=sys.stderr); return 2
    dims = json.load(open(args.dimensions, encoding="utf-8"))["dimensions"]
    comp, fails = score(text, args.type, args.keywords.split(","), args.brand)
    dim_scores, weakest = {}, None
    for d in dims:
        total_w = sum(c["weight"] for c in d["components"])
        s = sum(comp.get(c["id"], 50) * c["weight"] for c in d["components"]) / total_w
        dim_scores[d["name"]] = round(s, 1)
        for c in d["components"]:
            v = comp.get(c["id"], 50)
            if weakest is None or v < weakest[1]:
                weakest = (c["id"], v, d["name"])
    total = round(sum(dim_scores[d["name"]] * d["weight"] for d in dims) / 100.0, 1)
    band = "STRONG" if total >= 80 else "SOLID" if total >= 65 else "WEAK" if total >= 50 else "POOR"
    if args.json:
        print(json.dumps({"type": args.type, "total": total, "band": band,
                          "dimensions": dim_scores, "components": {k: round(v,1) for k,v in comp.items()},
                          "weakest": {"component": weakest[0], "score": round(weakest[1],1),
                                      "dimension": weakest[2], "fix": FIXES.get(weakest[0], "")},
                          "fails": fails}, indent=2))
    else:
        print("MarketMind score (%s): %.1f %s" % (args.type, total, band))
        for name, s in dim_scores.items():
            print("  %-12s %5.1f" % (name, s))
        print("Weakest: %s (%.1f, %s) - %s" % (weakest[0].upper(), weakest[1], weakest[2], FIXES.get(weakest[0], "")))
        for f in fails:
            print("FAIL: " + f)
        print("Scores estimate quality against written criteria; they do not predict sales.")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
