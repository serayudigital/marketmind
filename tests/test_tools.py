#!/usr/bin/env python3
"""Tests over the 9 tools and the pack itself. Standard library only.

Run: python tests/test_tools.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, check, draft_file, run_tool, summary

TOOLS = ["content_scorer.py", "hookscore.py", "caption_linter.py",
         "humanizer.py", "detector.py", "beats.py", "swipe.py",
         "analytics.py", "trend_analyzer.py"]
EXPECTED_SKILLS = 24

GOOD_CAMPAIGN = """Headline: Stock counts across two warehouses, reconciled by Friday
Audience: Multi-site distributors, segment counted from buyers, not for single-site shops where a spreadsheet still works
Problem: stock counts across two warehouses break in spreadsheets
Offer: Reconciliation workflow and checklist, honest price shape on the page, checklist stays free
Proof: Peer distributor case study, consented and dated
Price: Honest range on the page, refund terms stated, cancel any time
Channel: Search and partner newsletter, trial stage, checklist offer
Budget: Bounded test budget, owner named, kill rule written before spend
Metric: Cost per customer against own baseline, counted sample with date range, decision is kill or scale on the written rule
Next: See the checklist, fifteen minutes to set up
Optout: Unsubscribe any time; declining costs nothing
Stock counts across two warehouses are usually where spreadsheets break. How does your team reconcile counts today when a delivery arrives short?
A peer distributor cut Friday reconciliation hours with a workflow instead of the spreadsheet ritual. Returns still need a manual check; that limit is real and named here. The spreadsheet alternative honestly wins for single-site shops.
See the checklist and the price shape before you decide. If a spreadsheet still works, say no and close the loop.
"""

GOOD_EMAIL = """Subject: Your stock counts checklist, as promised
Audience: Multi-site distributors who opted in for the checklist
Problem: stock counts across two warehouses
Offer: Checklist stays free, workflow price shape on the page
Proof: Peer distributor case study, consented and dated
Channel: Welcome email, trial stage
Next: Read the checklist
Optout: Unsubscribe any time in one click
You signed up for the reconciliation checklist, so here it is first, before any pitch. Stock counts across two warehouses break in spreadsheets; the three checks fix the Friday ritual.
Returns still need a manual check. Reply and tell me which warehouse problem bites hardest.
"""

# ---------- pack structure ----------
skills_dir = os.path.join(REPO, "skills")
skill_names = sorted(os.listdir(skills_dir))
check("24 skills", len(skill_names) == EXPECTED_SKILLS, str(skill_names))
check("orchestrator present", "mkt-core" in skill_names)
readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
for name in skill_names:
    path = os.path.join(skills_dir, name, "SKILL.md")
    check(name + " SKILL.md exists", os.path.exists(path))
    text = open(path, encoding="utf-8").read()
    check(name + " frontmatter name", text.startswith("---\nname: " + name + "\n"))
    check(name + " frontmatter description", "\ndescription: " in text)
    check(name + " in README", "`%s`" % name in readme)
    for tool in re.findall(r"tools/([a-z_]+)\.py", text):
        check(name + " tool exists " + tool,
              os.path.exists(os.path.join(REPO, "tools", tool + ".py")))
    check(name + " no em dash", "\u2014" not in text and "\u2013" not in text)
    if name != "mkt-core":
        for section in ("## Inputs", "## Workflow", "## Output", "## Example", "## Traps"):
            check(name + " has " + section, section in text)

for tool in TOOLS:
    check("tool exists " + tool, os.path.exists(os.path.join(REPO, "tools", tool)))
    check("tool in README " + tool, tool in readme)

brand_files = []
for root, _dirs, files in os.walk(os.path.join(REPO, "shared", "brand-memory")):
    brand_files += [f for f in files if f.endswith(".md")]
check("brand memory 11 files", len(brand_files) == 11, str(brand_files))

for layer in ("hooks", "retention", "seo", "trends", "performance"):
    d = os.path.join(REPO, "intelligence", layer)
    check("intelligence " + layer, os.path.isdir(d) and os.listdir(d))

dims = json.load(open(os.path.join(REPO, "intelligence/scoring/dimensions.json"), encoding="utf-8"))
check("7 dimensions", len(dims["dimensions"]) == 7)
check("dimension weights sum 100", sum(d["weight"] for d in dims["dimensions"]) == 100)
for d in dims["dimensions"]:
    check(d["id"] + " components sum 100",
          sum(c["weight"] for c in d["components"]) == 100)
for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
            "shared/knowledge/hooks.json", "shared/knowledge/profile_rubric.json",
            "shared/knowledge/slop.json"):
    try:
        json.load(open(os.path.join(REPO, rel), encoding="utf-8")); ok = True
    except Exception:
        ok = False
    check("valid JSON " + rel, ok)
plugin = json.load(open(os.path.join(REPO, ".claude-plugin/plugin.json"), encoding="utf-8"))
check("plugin name marketmind", plugin["name"] == "marketmind")
check("readme banner", "assets/marketmind.png" in readme)
check("readme install", "/plugin install marketmind@serayu-mind" in readme)
check("readme no em dash", "\u2014" not in readme and "\u2013" not in readme)
check("readme MIT license", "MIT. See [LICENSE](LICENSE)." in readme)
check("readme closing", "Smarter Agents. Better Marketing." in readme)

# ---------- scorer ----------
good = draft_file(GOOD_CAMPAIGN)
rc, out = run_tool("content_scorer.py", good, "--type", "campaign", "--keywords", "stock counts")
check("scorer good campaign passes", rc == 0, out)
check("scorer names weakest", "Weakest:" in out, out)
rc, out = run_tool("content_scorer.py", good, "--type", "campaign", "--json")
data = json.loads(out)
check("scorer json total", data["total"] >= 65, str(data["total"]))
check("scorer json 7 dimensions", len(data["dimensions"]) == 7)
rc, out = run_tool("content_scorer.py", draft_file(GOOD_EMAIL), "--type", "email")
check("scorer good email passes", rc == 0, out)

def expect_fail(name, text, *args):
    rc, out = run_tool("content_scorer.py", draft_file(text), *args)
    check(name, rc == 1 and "FAIL:" in out, out)

expect_fail("fail guaranteed sales", GOOD_CAMPAIGN + "\nWe offer guaranteed sales for every account.\n", "--type", "campaign")
expect_fail("fail fake scarcity", GOOD_CAMPAIGN + "\nOffer ends tonight, so decide now.\n", "--type", "campaign")
expect_fail("fail dark pattern", GOOD_CAMPAIGN + "\nNo, I hate saving money.\n", "--type", "landing")
expect_fail("fail deceptive subject",
            "Subject: Re: our conversation\nAudience: Distributors\nBody text here. Unsubscribe any time. You opted in.\n", "--type", "email")
expect_fail("fail invented proof",
            "Headline: Stock counts\nTrusted by thousands of happy customers everywhere.\n", "--type", "campaign")
expect_fail("fail affiliate no disclosure",
            "Headline: A tool for stock counts\nOur affiliate pick below, we earn a commission.\n", "--type", "content")
expect_fail("fail placeholder", "Headline: {{headline}}\nBody.\n", "--type", "campaign")
expect_fail("fail email without optout",
            "Subject: Stock counts across warehouses\nYou opted in for this. Worth a look?\n", "--type", "email")
expect_fail("fail email without consent",
            "Subject: Stock counts across warehouses\nWorth a look? Unsubscribe any time.\n", "--type", "email")
expect_fail("fail bought list",
            "Subject: Hello\nWe bought a purchased list of distributors. Unsubscribe any time. You opted in.\n", "--type", "email")
rc, out = run_tool("content_scorer.py", draft_file(""))
check("scorer empty exit 2", rc == 2, out)

# ---------- hookscore ----------
headlines = draft_file("Re: guaranteed sales, last chance\nStock counts across two warehouses, reconciled by Friday\nHello\n")
rc, out = run_tool("hookscore.py", headlines, "--keywords", "stock counts")
lines = [l for l in out.splitlines() if l.strip() and l.strip()[0].isdigit()]
check("hookscore ranks specific first", "two warehouses" in lines[0], out)
check("hookscore sinks deceptive", "guaranteed" not in lines[0], out)

# ---------- caption linter ----------
rc, out = run_tool("caption_linter.py", draft_file(GOOD_EMAIL), "--email", "--keywords", "stock counts")
check("linter good email READY", rc == 0 and "READY" in out, out)
rc, out = run_tool("caption_linter.py", draft_file("Subject: Re: hello\nBuy now, offer ends tonight.\n"), "--email")
check("linter catches subject consent and optout", rc == 1 and "FAIL:" in out, out)
rc, out = run_tool("caption_linter.py", draft_file("Headline: A tool worth seeing\nText.\n"), "--ad")
check("linter ad needs disclosure", rc == 1, out)

# ---------- humanizer / detector ----------
slop = draft_file("In today's fast-paced world, delve into stock counts to unlock the power of synergy. Furthermore, rest assured it works.\n")
rc, out = run_tool("humanizer.py", slop)
check("humanizer cuts slop", rc == 0 and "fast-paced" not in out and "delve" not in out, out)
rc, out = run_tool("humanizer.py", draft_file("Guaranteed sales if you buy before the offer ends tonight.\n"))
check("humanizer refuses guarantee", rc == 1 and "REFUSED" in out, out)
rc, out = run_tool("detector.py", slop)
check("detector counts slop", "Slop hits:" in out and "density" in out.lower(), out)
rc, out = run_tool("detector.py", draft_file("The second warehouse opens in March. Counts reconcile on Fridays.\n"))
check("detector clean draft", "no listed slop" in out, out)

# ---------- beats ----------
brief = draft_file("Audience: multi-site distributors, not for single-site\nProblem: stock counts break across two sites\nOffer: workflow and free checklist, price shape stated\nProof: peer case study, consented and dated\nChannel: search and partner newsletter, trial stage\nMetric: cost per customer vs own baseline, kill rule written\nNext: see the checklist\n")
rc, out = run_tool("beats.py", brief)
check("beats complete brief READY", rc == 0 and "READY" in out, out)
rc, out = run_tool("beats.py", draft_file("Run some ads.\n"))
check("beats missing flagged", rc == 1 and "MISSING" in out, out)

# ---------- swipe / analytics / trend ----------
swipe = draft_file("variant\treached\tconversions\tunsubscribes\trefunds\nspecific\t200\t18\t2\t1\nplain\t200\t8\t1\t0\ntiny\t30\t2\t3\t1\n", ".tsv")
rc, out = run_tool("swipe.py", swipe)
check("swipe ranks rate first", out.splitlines()[1].endswith("specific"), out)
check("swipe flags small sample", "small sample" in out, out)
check("swipe names unsubscribe cost", "unsubscribe cost" in out, out)

channels = draft_file(
    "channel\tspend\tclicks\tleads\tcustomers\trefunds\tscore\n"
    "search\t400000\t4000\t200\t40\t4\t86\n"
    "partner\t150000\t900\t120\t36\t2\t78\n"
    "paid-social\t300000\t6000\t150\t15\t6\t55\n", ".tsv")
rc, out = run_tool("analytics.py", channels)
check("analytics cost per customer", "Counted cost per customer" in out, out)
check("analytics largest spend", "Largest spend" in out and "search" in out, out)
check("analytics refund cost", "Highest refund cost" in out and "paid-social" in out, out)
check("analytics score bands", "Score versus outcome" in out, out)

trend = draft_file(
    "opportunity\tfit\tintent\teconomics\treadiness\tdecay\n"
    "partner newsletter\t9\t9\t7\t6\t2\n"
    "fashionable channel\t3\t4\t5\t10\t1\n", ".tsv")
rc, out = run_tool("trend_analyzer.py", trend)
check("trend fit and intent beat raw readiness",
      out.splitlines()[0].split("  ")[1].startswith("partner newsletter"), out)

sys.exit(summary())
