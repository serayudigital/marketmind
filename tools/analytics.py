#!/usr/bin/env python3
"""Read a channel export back as decisions.

Input TSV with header: channel, spend, clicks, leads, customers
and optionally impressions, refunds and score (draft score recorded
when the campaign ran). Reports counted cost per lead and per
customer, conversion, where spend concentrates, refund cost beside
every channel, and score-versus-outcome bands. No benchmark is
imported; every comparison is internal and small samples are named.

Usage: python3 tools/analytics.py channels.tsv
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
            spend = float(r.get("spend") or 0); clicks = float(r.get("clicks") or 0)
            leads = float(r.get("leads") or 0); cust = float(r.get("customers") or 0)
            refunds = float(r.get("refunds") or 0)
            score = float(r["score"]) if r.get("score") else None
        except ValueError:
            continue
        if spend <= 0 and leads + cust <= 0: continue
        parsed.append({"channel": r.get("channel", "?"), "spend": spend,
                       "clicks": clicks, "leads": leads, "cust": cust,
                       "refunds": refunds, "score": score})
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    ts = sum(p["spend"] for p in parsed); tl = sum(p["leads"] for p in parsed)
    tc = sum(p["cust"] for p in parsed); tr = sum(p["refunds"] for p in parsed)
    print("Channels: %d  Spend: %g  Leads: %g  Customers: %g  Refunds: %g" %
          (len(parsed), ts, tl, tc, tr))
    if tl > 0: print("Counted cost per lead: %.0f%s" % (ts / tl, "  [small sample]" if tl < 20 else ""))
    if tc > 0: print("Counted cost per customer: %.0f%s" % (ts / tc, "  [small sample]" if tc < 20 else ""))
    if tl > 0: print("Lead to customer: %.1f%% over %g leads" % (100 * tc / tl, tl))
    top = max(parsed, key=lambda x: x["spend"])
    print("\nLargest spend: %s with %g (%.0f%% of spend)" %
          (top["channel"], top["spend"], 100 * top["spend"] / ts if ts else 0))
    for p in sorted(parsed, key=lambda x: -x["spend"]):
        cpl = p["spend"] / p["leads"] if p["leads"] else 0
        cpc = p["spend"] / p["cust"] if p["cust"] else 0
        print("  %-16s spend=%g clicks=%g leads=%g customers=%g refunds=%g cost/lead=%.0f cost/customer=%.0f" %
              (p["channel"], p["spend"], p["clicks"], p["leads"], p["cust"], p["refunds"], cpl, cpc))
    leaky = [p for p in parsed if p["cust"] > 0]
    if leaky:
        worst = max(leaky, key=lambda x: x["refunds"] / x["cust"])
        if worst["refunds"] > 0:
            print("\nHighest refund cost: %s at %.0f%% of its customers. Read it beside its cost per lead." %
                  (worst["channel"], 100 * worst["refunds"] / worst["cust"]))
    scored = [p for p in parsed if p["score"] is not None and p["leads"] > 0]
    if scored:
        print("\nScore versus outcome (counted lead-to-customer by score band):")
        for lo, hi in ((80, 101), (65, 80), (50, 65), (0, 50)):
            band = [p for p in scored if lo <= p["score"] < hi]
            leads = sum(p["leads"] for p in band); cust = sum(p["cust"] for p in band)
            if band and leads > 0:
                print("  score %d-%d: %g leads, %.1f%% became customers%s" %
                      (lo, hi - 1, leads, 100 * cust / leads,
                       "  [small sample]" if leads < 20 else ""))
    print("\nDecisions, not weather: fund what counted, kill on the written rule, fix the leak stage.")
    return 0
if __name__ == "__main__": sys.exit(main())
