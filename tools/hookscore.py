#!/usr/bin/env python3
"""Rank headlines as promises a page must keep.

Families come from shared/knowledge/hooks.json. A line scores on
problem words, length fit, specificity (workflow, place, condition)
and family shape. Deceptive, guaranteed and pressure language
sinks a line.

Usage: python3 tools/hookscore.py headlines.txt --keywords "stock counts"
Exit code: 0, or 2 on no input.
"""
import argparse, re, sys
SINK = ("guaranteed", "double your", "10x", "last chance", "act now", "urgent",
        "you won't believe", "secret", "free money", "risk-free")
FAMILIES = [
    ("peer_story", re.compile(r"\bdistributor your size\b|\bcustomer\b.*\bstory\b|\bpeer\b", re.I)),
    ("checklist_tool", re.compile(r"\bchecklist\b|\btemplate\b|\bcalculator\b|\bguide\b", re.I)),
    ("honest_comparison", re.compile(r"\bversus\b|\bvs\.?\b|\bor\b.*\bwhere each\b|\bspreadsheet or\b", re.I)),
    ("how_to", re.compile(r"^how\b", re.I)),
    ("problem_question", re.compile(r"^(how|what|when|where|why)\b.*\?$", re.I)),
    ("specific_outcome", re.compile(r"\bwithout\b|\bby friday\b|\bacross\b|\breconcile", re.I)),
]
def score_line(t, kw):
    low = t.lower(); s = 40.0; notes = []
    if kw and any(k in low for k in kw): s += 25; notes.append("problem words present")
    elif kw: notes.append("problem words missing")
    if 15 <= len(t) <= 70: s += 15; notes.append("length fits its surface")
    elif len(t) > 70: s -= 10; notes.append("long for its surface")
    if re.search(r"\d", t): s += 8; notes.append("number the page must deliver")
    if "," in t or ":" in t: s += 7; notes.append("qualifier present")
    fam = next((name for name, rx in FAMILIES if rx.search(t)), "plain")
    if fam != "plain": s += 5
    if re.match(r"^(re|fwd):", t.strip(), re.I):
        s -= 45; notes.append("deceptive subject prefix")
    for c in SINK:
        if c in low: s -= 35; notes.append("pressure/guarantee: " + c)
    return max(0.0, min(100.0, s)), fam, notes
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--keywords", default="")
    args = ap.parse_args()
    try: lines = [l.strip() for l in open(args.file, encoding="utf-8") if l.strip()]
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not lines: print("error: empty input", file=sys.stderr); return 2
    kw = [args.keywords.strip().lower()] if args.keywords.strip() else []
    ranked = sorted(((score_line(t, kw), t) for t in lines), key=lambda x: -x[0][0])
    for (s, fam, notes), t in ranked:
        print("%5.1f  [%s] %s" % (s, fam, t))
        if notes: print("       " + "; ".join(notes))
    print("Weakest fix: name the problem in buyer words, keep the promise truthful and checkable.")
    return 0
if __name__ == "__main__": sys.exit(main())
