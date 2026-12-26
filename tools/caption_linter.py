#!/usr/bin/env python3
"""Copy lint for a marketing draft.

Checks headline/subject truth and length, copy length, one ask,
links, paragraph walls, placeholders, pressure language and, with
--email, consent plus opt-out; with --ad, disclosure. Labelled
lines Subject:/Headline:/Optout:/Disclosure: are read as those parts.

Usage: python3 tools/caption_linter.py email.txt --email
       python3 tools/caption_linter.py offer.txt --ad
Exit code: 1 when a check fails, 0 when READY, 2 on no input.
"""
import argparse, re, sys
PRESSURE = ("offer ends tonight", "last chance", "act now or",
            "guaranteed sales", "double your revenue", "10x your revenue",
            "don't be left behind", "no, i hate saving money")
FIELDS = r"^(Subject|Headline|Audience|Problem|Offer|Proof|Price|Channel|Budget|Metric|Next|Disclosure|Optout):\s*(.+)$"
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--keywords", default="")
    ap.add_argument("--email", action="store_true", help="require consent and opt-out")
    ap.add_argument("--ad", action="store_true", help="require disclosure")
    args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    fields = {}
    for line in text.splitlines():
        m = re.match(FIELDS, line.strip())
        if m:
            key = m.group(1).lower()
            if key == "headline": key = "subject"
            fields.setdefault(key, []).append(m.group(2).strip())
    words = re.findall(r"[a-z0-9']+", text.lower())
    problems, warnings = [], []
    subject = (fields.get("subject") or [""])[0]
    if args.email and not subject:
        problems.append("email draft without Subject: line")
    if subject and re.match(r"^(re|fwd):", subject.strip(), re.I):
        problems.append("deceptive subject prefix: " + subject)
    if len(subject) > 70:
        warnings.append("headline %d chars, long for its surface" % len(subject))
    kw = [k.strip().lower() for k in args.keywords.split(",") if k.strip()]
    for k in kw:
        if subject and k not in subject.lower():
            warnings.append("problem words '%s' missing from headline" % k)
    if re.search(r"\{\{(?!your number)[^}]+\}\}", text):
        problems.append("unfilled placeholder")
    for phrase in PRESSURE:
        if phrase in text.lower():
            problems.append("pressure or dark-pattern language: " + phrase)
    questions = text.count("?")
    if questions > 2:
        warnings.append("%d questions; one piece, one ask" % questions)
    links = re.findall(r"https?://\S+", text)
    if len(links) > 3:
        warnings.append("%d links; a link farm reads as spam" % len(links))
    body = "\n".join(l for l in text.splitlines() if not re.match(FIELDS, l.strip()))
    for para in body.split("\n\n"):
        if len(para.split()) > 120:
            warnings.append("paragraph wall: %d words" % len(para.split()))
    low = text.lower()
    easy_no = any(p in low for p in ("unsubscribe", "opt out", "opt-out",
                  "say no", "close the loop", "not relevant", "no thanks"))
    if args.email and not fields.get("optout") and not easy_no:
        problems.append("--email draft without Optout: line or easy no")
    if args.email and not any(p in low for p in ("opted in", "opt-in", "consent",
            "asked for", "subscribed", "you signed up", "welcome email")):
        problems.append("--email draft without consent basis named")
    if args.ad and not fields.get("disclosure") and "disclosure" not in low:
        problems.append("--ad draft without Disclosure: line")
    for p in problems: print("FAIL: " + p)
    for wn in warnings: print("WARN: " + wn)
    print("READY" if not problems else "NOT READY: %d failure(s)" % len(problems))
    return 1 if problems else 0
if __name__ == "__main__": sys.exit(main())
