#!/usr/bin/env python3
"""Rank variants by conversions per 100 reached.

Input TSV with header: variant, reached, conversions and optionally
unsubscribes and refunds. Raw counts sit beside every winner,
unsubscribes and refunds are read beside conversions, and small
samples are named small, because a rate on 30 reached is a coin
flip wearing a percentage.

Usage: python3 tools/swipe.py variants.tsv
Exit code: 0, or 2 on no usable rows.
"""
import argparse, csv, sys
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try:
        rows = list(csv.DictReader(open(args.file, encoding="utf-8"), delimiter="\t"))
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    parsed = []
    for r in rows:
        try:
            reached = float(r.get("reached") or 0); conv = float(r.get("conversions") or 0)
            unsub = float(r.get("unsubscribes") or 0); refunds = float(r.get("refunds") or 0)
        except ValueError:
            continue
        if reached <= 0: continue
        parsed.append({"variant": r.get("variant", "?"), "reached": reached,
                       "conv": conv, "unsub": unsub, "refunds": refunds,
                       "rate": 100.0 * conv / reached,
                       "urate": 100.0 * unsub / reached})
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    parsed.sort(key=lambda x: -x["rate"])
    rates = sorted(p["rate"] for p in parsed)
    median = rates[len(rates) // 2] if len(rates) % 2 else (rates[len(rates)//2 - 1] + rates[len(rates)//2]) / 2
    print("Median: %.1f conversions per 100 reached over %d variants" % (median, len(parsed)))
    for p in parsed:
        flag = "  [small sample]" if p["reached"] < 100 else ""
        print("%6.1f/100  conversions=%g unsubscribes=%g refunds=%g reached=%g  %s%s" %
              (p["rate"], p["conv"], p["unsub"], p["refunds"], p["reached"], p["variant"], flag))
    worst = max(parsed, key=lambda x: x["urate"])
    if worst["unsub"] > 0:
        print("Highest unsubscribe cost: %s at %.1f per 100 reached. Read it beside the winner." %
              (worst["variant"], worst["urate"]))
    print("Copy the cause, not the surface: audience fit and promise kept, not word count.")
    return 0
if __name__ == "__main__": sys.exit(main())
