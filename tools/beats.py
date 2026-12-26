#!/usr/bin/env python3
"""Campaign brief structure checks.

Reads a campaign brief, landing draft or email sequence and checks
the beats marketing work needs: audience named, problem in buyer
words, offer with price shape, consented proof, channel and stage,
metric with kill rule, one next step. Labelled lines Audience:,
Problem:, Offer:, Proof:, Channel:, Metric:, Next: are read as
those beats.

Usage: python3 tools/beats.py brief.txt
Exit code: 1 when a required beat is missing, 0 when READY, 2 on no input.
"""
import argparse, re, sys
BEATS = [
    ("audience", r"^Audience:\s*\S+", "name the segment and who this is not for"),
    ("problem", r"^Problem:\s*\S+", "name the problem in the audience's words"),
    ("offer", r"^Offer:\s*\S+", "state the offer and honest price shape"),
    ("proof", r"^Proof:\s*\S+", "attach consented, dated proof or none on purpose"),
    ("channel", r"^Channel:\s*\S+", "name the channel and journey stage it serves"),
    ("metric", r"^Metric:\s*\S+", "name the decision metric, baseline and kill rule"),
    ("next", r"^(Next|Ask):\s*\S+", "one small next step, or none on purpose"),
]
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    missing = []
    for name, pattern, fix in BEATS:
        ok = bool(re.search(pattern, text, re.I | re.M))
        print("%-9s %s" % (name, "ok" if ok else "MISSING - " + fix))
        if not ok: missing.append(name)
    if "kill rule" not in text.lower() and "stop if" not in text.lower():
        print("WARN: no kill rule named; write the stop condition before spend")
        missing.append("kill-rule")
    print("READY" if not missing else "NOT READY: missing " + ", ".join(missing))
    return 1 if missing else 0
if __name__ == "__main__": sys.exit(main())
