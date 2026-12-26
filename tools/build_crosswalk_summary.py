"""Generate the summary tables of the crosswalks from the CSV files:
crosswalk/README.md (AI RMF 1.0), crosswalk/nist-genai-profile-crosswalk.md
(Generative AI Profile, AI 600-1), crosswalk/eu-ai-act-crosswalk.md (EU AI Act),
crosswalk/eu-code-and-gdpr-crosswalk.md (Code of Practice and GDPR) and
crosswalk/iso-iec-standards.md (ISO/IEC 42001).

Rewrites only the text between the two GENERATED markers in each file, so the
numbers there always match the data. Run after any change to a crosswalk:
  python3 tools/build_crosswalk_summary.py
"""
import collections
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_data  # noqa: E402  (the two wording-only conditions are defined once, there)

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "crosswalk/README.md"
PROFILE = ROOT / "crosswalk/nist-genai-profile-crosswalk.md"
EU_PAGE = ROOT / "crosswalk/eu-ai-act-crosswalk.md"
CODE_GDPR_PAGE = ROOT / "crosswalk/eu-code-and-gdpr-crosswalk.md"
ISO_PAGE = ROOT / "crosswalk/iso-iec-standards.md"
START, END = "<!-- GENERATED: do not edit by hand -->", "<!-- END GENERATED -->"
FUNCTIONS = ["GOVERN", "MAP", "MEASURE", "MANAGE"]


def rows(path):
    with open(ROOT / path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    metrics = {r["id"]: r["name"] for r in rows("data/metrics.csv")}
    nist = rows("data/nist-ai-rmf.csv")
    links = rows("crosswalk/nist-ai-rmf-crosswalk.csv")
    by_sub = collections.defaultdict(list)
    for l in links:
        by_sub[l["subcategory_id"]].append(l)

    def level(sid):
        rels = {l["relation"] for l in by_sub[sid]}
        return "primary" if "primary" in rels else "supporting" if rels else "none"

    out = [START, "", "### Coverage by function", "",
           "| Function | Subcategories | With primary evidence | Supporting only | No metric |",
           "|---|---|---|---|---|"]
    for f in FUNCTIONS:
        subs = [r["subcategory_id"] for r in nist if r["function"] == f]
        c = collections.Counter(level(s) for s in subs)
        out.append(f"| {f} | {len(subs)} | {c['primary']} | {c['supporting']} | {c['none']} |")
    total = collections.Counter(level(r["subcategory_id"]) for r in nist)
    out.append(f"| **All** | **{len(nist)}** | **{total['primary']}** | **{total['supporting']}** | **{total['none']}** |")

    out += ["", "### Coverage by category", "",
            "Each subcategory is shown as its id, marked **bold** where at least one metric is primary evidence, plain where metrics only support it, and ~~struck~~ where no metric links to it.", "",
            "| Category | Subcategories |", "|---|---|"]
    cats = collections.OrderedDict()
    for r in nist:
        cats.setdefault((r["category_id"], r["category"]), []).append(r["subcategory_id"])
    for (cid, ctext), subs in cats.items():
        marks = []
        for s in subs:
            n = s.split(" ")[1]
            marks.append(f"**{n}**" if level(s) == "primary" else n if level(s) == "supporting" else f"~~{n}~~")
        out.append(f"| **{cid}**: {ctext} | {' · '.join(marks)} |")

    out += ["", "### Most-linked subcategories", "", "| Subcategory | Metrics linked | Of which primary |", "|---|---|---|"]
    top = sorted(by_sub, key=lambda s: (-len(by_sub[s]), s))[:5]
    for s in top:
        out.append(f"| {s} | {len(by_sub[s])} | {sum(l['relation'] == 'primary' for l in by_sub[s])} |")

    unc = [l for l in links if l["uncertain"] == "yes"]
    out += ["", f"### Uncertain calls ({len(unc)} of {len(links)} links)", "",
            "| Metric | Subcategory | Relation | Why it is uncertain |", "|---|---|---|---|"]
    for l in unc:
        out.append(f"| {l['metric_id']} {metrics[l['metric_id']]} | {l['subcategory_id']} | {l['relation']} | {l['rationale']} |")
    records = rows("data/evidence-records.csv")
    record_links = rows("crosswalk/evidence-records-crosswalk.csv")
    order = {r["subcategory_id"]: i for i, r in enumerate(nist)}
    reached = {l["subcategory_id"] for l in record_links}
    out += ["", f"### Evidence records ({len(records)} records, {len(reached)} subcategories)", "",
            "Logs, registers and documents that give evidence without being metrics. A subcategory marked ~~struck~~ has no metric, so the record is the only evidence the toolkit offers for it.", "",
            "| Record | What it holds | Subcategories | Metrics computed from it |", "|---|---|---|---|"]
    for r in records:
        subs = sorted({l["subcategory_id"] for l in record_links if l["record_id"] == r["id"]}, key=order.get)
        cell = " · ".join(s if by_sub[s] else f"~~{s}~~" for s in subs)
        out.append(f"| {r['id']} {r['name']} | {r['holds']} | {cell} | {r['feeds_metrics'].replace(';', ' · ') or 'none'} |")
    out += ["", END]

    write(README, out)
    print(f"AI RMF summary written: {len(links)} links, {total['none']} subcategories with no metric, {len(unc)} uncertain calls")
    profile(metrics, nist, links)
    eu_act(metrics)
    eu_code_and_gdpr(metrics)
    iso_42001(metrics)


def write(path, out):
    text = path.read_text(encoding="utf-8")
    assert text.count(START) == 1 and text.count(END) == 1, f"{path.name}: markers must appear exactly once"
    before, rest = text.split(START)
    _, after = rest.split(END)
    # Every metric id in the tables links to its card.
    known = {r["id"] for r in rows("data/metrics.csv")}
    body = re.sub(r"\bM\d{2}\b", lambda m: f"[{m[0]}](../data/catalog.md#{m[0].lower()})" if m[0] in known else m[0], "\n".join(out))
    path.write_text(before + body + after, encoding="utf-8")


def profile(metrics, nist, rmf_links):
    risks = rows("data/nist-genai-profile-risks.csv")
    actions = rows("data/nist-genai-profile-actions.csv")
    links = rows("crosswalk/nist-genai-profile-crosswalk.csv")
    area = {r["id"]: r["area"] for r in rows("data/metrics.csv")}
    action = {a["action_id"]: a for a in actions}
    by_action = collections.defaultdict(list)
    for l in links:
        by_action[l["action_id"]].append(l)
    num = lambda mid: int(mid[1:])

    def level(aid):
        rels = {l["relation"] for l in by_action[aid]}
        return "primary" if "primary" in rels else "supporting" if rels else "none"

    out = [START, "", "### Coverage by risk", "",
           "An action counts for a risk when NIST tags it with that risk. A metric counts for a risk only where its link says it gives evidence on that risk, so a metric linked to an action for another reason is not counted here. Metrics in **bold** are primary evidence for at least one action tagged with the risk.", "",
           "| Risk | Actions tagged | Actions with a metric on this risk | Metrics |", "|---|---|---|---|"]
    for r in risks:
        rid = r["risk_id"]
        tagged = [a for a in actions if rid in a["risk_ids"].split(";")]
        mine = [l for l in links if rid in l["risk_ids"].split(";")]
        prim = {l["metric_id"] for l in mine if l["relation"] == "primary"}
        ms = sorted({l["metric_id"] for l in mine}, key=num)
        cell = " · ".join(f"**{m}**" if m in prim else m for m in ms) or "none"
        out.append(f"| {r['risk']} | {len(tagged)} | {len({l['action_id'] for l in mine})} | {cell} |")

    out += ["", "### Coverage by function", "",
            "| Function | Subcategories with actions | Suggested actions | With primary evidence | Supporting only | No metric |", "|---|---|---|---|---|---|"]
    total = collections.Counter()
    for f in FUNCTIONS:
        acts = [a for a in actions if a["subcategory_id"].startswith(f + " ")]
        c = collections.Counter(level(a["action_id"]) for a in acts)
        total += c
        out.append(f"| {f} | {len({a['subcategory_id'] for a in acts})} | {len(acts)} | {c['primary']} | {c['supporting']} | {c['none']} |")
    out.append(f"| **All** | **{len({a['subcategory_id'] for a in actions})}** | **{len(actions)}** | **{total['primary']}** | **{total['supporting']}** | **{total['none']}** |")

    out += ["", "### Linked actions", "",
            "Every action with at least one metric, with NIST's wording. **Bold** metrics are primary evidence.", "",
            "| Action | NIST's suggested action | Metrics |", "|---|---|---|"]
    for a in actions:
        ls = sorted(by_action[a["action_id"]], key=lambda l: num(l["metric_id"]))
        if ls:
            cell = " · ".join(f"**{l['metric_id']}**" if l["relation"] == "primary" else l["metric_id"] for l in ls)
            out.append(f"| {a['action_id']} | {a['action'].replace('|', '/')} | {cell} |")

    rmf = {(l["metric_id"], l["subcategory_id"]) for l in rmf_links}
    new = collections.defaultdict(set)
    for l in links:
        pair = (l["metric_id"], action[l["action_id"]]["subcategory_id"])
        if pair not in rmf:
            new[pair].add(l["action_id"])
    order = {r["subcategory_id"]: i for i, r in enumerate(nist)}
    out += ["", f"### Where the Profile sends a metric that the AI RMF crosswalk does not ({len(new)} pairs)", "",
            "Each action sits under an AI RMF subcategory. These metrics are linked to an action under a subcategory that the [AI RMF crosswalk](README.md) does not link them to.", "",
            "| Metric | Subcategory | Through |", "|---|---|---|"]
    for (mid, sub) in sorted(new, key=lambda p: (num(p[0]), order[p[1]])):
        out.append(f"| {mid} {metrics[mid]} | {sub} | {' · '.join(sorted(new[(mid, sub)]))} |")

    linked = {l["metric_id"] for l in links}
    out += ["", f"### Metrics with no link ({len(metrics) - len(linked)} of {len(metrics)})", "", "| Area | Metrics |", "|---|---|"]
    by_area = collections.OrderedDict()
    for mid in metrics:
        if mid not in linked:
            by_area.setdefault(area[mid], []).append(f"{mid} {metrics[mid]}")
    for a, ms in by_area.items():
        out.append(f"| {a} | {' · '.join(ms)} |")

    full = {r["id"]: r for r in rows("data/metrics.csv")}
    flagged = [(l, check_data.wording_only(l, full, action)) for l in links]
    flagged = [(l, c) for l, c in flagged if any(c)]
    out += ["", f"### Links that rest on the action's wording ({len(flagged)} of {len(links)})", "",
            "Computed from the data, not judged. **Other characteristic**: the action sits under a subcategory that stands for one trustworthiness characteristic (MEASURE 2.5 to 2.12), and the metric is not tagged with it. **No tagged risk**: the link names none of the risks NIST tagged on the action. A primary link with either sign must be marked uncertain, which `tools/check_data.py` enforces. A supporting link with either sign is listed here so it can be weighed.", "",
            "| Metric | Action | Under | Relation | Other characteristic | No tagged risk | Uncertain |", "|---|---|---|---|---|---|---|"]
    for l, (outside, no_risk) in flagged:
        out.append(f"| {l['metric_id']} {metrics[l['metric_id']]} | {l['action_id']} | {action[l['action_id']]['subcategory_id']} | {l['relation']} | {'yes' if outside else ''} | {'yes' if no_risk else ''} | {'yes' if l['uncertain'] == 'yes' else ''} |")

    unc = [l for l in links if l["uncertain"] == "yes"]
    out += ["", f"### Uncertain calls ({len(unc)} of {len(links)} links)", "",
            "| Metric | Action | Relation | Why it is uncertain |", "|---|---|---|---|"]
    for l in unc:
        out.append(f"| {l['metric_id']} {metrics[l['metric_id']]} | {l['action_id']} | {l['relation']} | {l['rationale']} |")
    out += ["", END]
    write(PROFILE, out)
    print(f"Profile summary written: {len(links)} links from {len(linked)} metrics to {len({l['action_id'] for l in links})} of {len(actions)} actions, "
          f"{len(new)} metric and subcategory pairs not in the AI RMF crosswalk, {len(unc)} uncertain calls")


def eu_act(metrics):
    import html
    import re
    records = {r["id"]: r["name"] for r in rows("data/evidence-records.csv")}
    names = {**metrics, **records}
    links = rows("crosswalk/eu-ai-act-crosswalk.csv")
    dates = rows("data/eu-ai-act-application-dates.csv")
    raw = (ROOT / check_data.EU_CONSOLIDATED).read_text(encoding="utf-8")
    title = {m.group(1): html.unescape(m.group(2)).strip() for m in re.finditer(
        r'<p class="title-article-norm"[^>]*>\s*Article\s+(\d+[a-z]?)\s*</p>\s*<div class="eli-title"[^>]*>\s*<p class="stitle-article-norm">(.*?)</p>', raw, re.S)}
    art = lambda l: re.match(r"Art\. (\d+[a-z]?)", l["provision"]).group(1)
    by_art = collections.defaultdict(list)
    for l in links:
        by_art[art(l)].append(l)
    label = lambda i: f"{i} {names[i]}"
    tiers = collections.Counter(l["risk_tier"] for l in links)
    roles = collections.Counter(l["role"] for l in links)
    items = {l["item_id"] for l in links}
    out = [START, "", f"{len(links)} links from {len({i for i in items if i.startswith('M')})} metrics and {len({i for i in items if i.startswith('E')})} evidence records "
           f"to {len({l['provision'] for l in links})} provisions in {len(by_art)} articles. "
           f"By role: {roles['provider']} provider, {roles['deployer']} deployer. "
           f"By risk tier: {tiers['high_risk']} high-risk, {tiers['all_ai_systems']} every AI system, {tiers['gpai']} general-purpose AI model, {tiers['gpai_systemic_risk']} general-purpose AI model with systemic risk, "
           f"{tiers['transparency']} system that generates content.", "",
           "### Coverage by article", "",
           "Article titles are taken from the consolidated text. An item in **bold** is primary evidence for at least one provision of the article.", "",
           "| Article | Title | Applies from | Role | Provisions | Items linked |", "|---|---|---|---|---|---|"]
    for a in sorted(by_art, key=lambda a: (int(re.match(r"\d+", a).group()), a)):
        ls = by_art[a]
        prim = {l["item_id"] for l in ls if l["relation"] == "primary"}
        its = sorted({l["item_id"] for l in ls}, key=lambda i: (i[0] != "M", int(i[1:])))
        provs = sorted({l["provision"][len("Art. "):] for l in ls})
        out.append(f"| {a} | {title[a]} | {' or '.join(sorted({l['applies_from'] for l in ls}))} | "
                   f"{' · '.join(sorted({l['role'] for l in ls}, reverse=True))} | {' · '.join(provs)} | "
                   f"{' · '.join(f'**{label(i)}**' if i in prim else label(i) for i in its)} |")
    out += ["", "### Application dates", "",
            "Each row quotes Article 113 of the Act, in its 2024 text or as amended in 2026, and `tools/check_data.py` checks that the date in the quote equals the date in the row.", "",
            "| Articles | Applies from | Scope | Source |", "|---|---|---|---|"]
    for r in dates:
        out.append(f"| {r['articles'].replace(';', ', ').replace('-', ' to ')} | {r['applies_from']} | {r['scope']} | {r['basis']} |")
    unc = [l for l in links if l["uncertain"] == "yes"]
    out += ["", f"### Uncertain calls ({len(unc)} of {len(links)} links)", "",
            "| Item | Provision | Relation | Why it is uncertain |", "|---|---|---|---|"]
    for l in unc:
        out.append(f"| {label(l['item_id'])} | {l['provision']} | {l['relation']} | {l['rationale']} |")
    out += ["", END]
    write(EU_PAGE, out)
    print(f"EU AI Act summary written: {len(links)} links to {len(by_art)} articles, {len(unc)} uncertain calls")


def eu_code_and_gdpr(metrics):
    names = {**metrics, **{r["id"]: r["name"] for r in rows("data/evidence-records.csv")}}
    links = rows("crosswalk/eu-code-and-gdpr-crosswalk.csv")
    chapter = {"S163": "Transparency", "S164": "Copyright", "S165": "Safety and Security", "S166": "Transparency"}
    marking = [l for l in links if l["source"] == check_data.MARKING_CODE[0]]
    code = [l for l in links if l["source"] in chapter]
    gdpr = [l for l in links if l["source"] == check_data.GDPR]
    mark = lambda l: l["relation"] + (", uncertain" if l["uncertain"] == "yes" else "")
    out = [START, "", f"### General-Purpose AI Code of Practice ({len(code)} links)", "",
           "| Chapter | Section | Duty in the Act | Item | Relation | Why |", "|---|---|---|---|---|---|"]
    out += [f"| {chapter[l['source']]} | {l['provision']} | {l['act_duty']} | {l['item_id']} {names[l['item_id']]} | {mark(l)} | {l['rationale']} |" for l in code]
    out += ["", f"### Code of Practice on marking AI-generated content ({len(marking)} links)", "",
            "| Section | Duty in the Act | Item | Relation | Why |", "|---|---|---|---|---|"]
    out += [f"| {l['provision']} | {l['act_duty']} | {l['item_id']} {names[l['item_id']]} | {mark(l)} | {l['rationale']} |" for l in marking]
    out += ["", f"### GDPR ({len(gdpr)} links)", "", "| Provision | Item | Relation | Why |", "|---|---|---|---|"]
    out += [f"| {l['provision']} | {l['item_id']} {names[l['item_id']]} | {mark(l)} | {l['rationale']} |" for l in gdpr]
    out += ["", END]
    write(CODE_GDPR_PAGE, out)
    print(f"Code of Practice and GDPR summary written: {len(code)}, {len(marking)} and {len(gdpr)} links")


def iso_42001(metrics):
    names = {**metrics, **{r["id"]: r["name"] for r in rows("data/evidence-records.csv")}}
    clauses, links = rows("data/iso-42001-clauses.csv"), rows("crosswalk/iso-42001-crosswalk.csv")
    by_clause = collections.defaultdict(list)
    for l in links:
        by_clause[l["clause"]].append(l)
    label = lambda l: f"{l['item_id']} {names[l['item_id']]}" + ("?" if l["uncertain"] == "yes" else "")
    items = {l["item_id"] for l in links}
    unc = [l for l in links if l["uncertain"] == "yes"]
    out = [START, "", f"{len(links)} links from {sum(i[0] == 'M' for i in items)} metrics and {sum(i[0] == 'E' for i in items)} evidence records "
           f"to {len(by_clause)} of {len(clauses)} clauses. {len(unc)} are marked uncertain, "
           f"{sum(l['route'] == check_data.OWN_READING for l in links)} of them because they are this toolkit's own reading.", ""]
    for part, title in (("requirement", "Requirements (clauses 4 to 10)"), ("guidance", "Guidance on the controls (Annex B)")):
        cs = [c for c in clauses if c["part"] == part]
        out += [f"### {title}: {sum(c['clause'] in by_clause for c in cs)} of {len(cs)} with an item", "",
                "A question mark means the link is uncertain.", "", "| Clause | Heading | Items to bring |", "|---|---|---|"]
        out += [f"| {c['clause']} | {c['heading']} | {' · '.join(label(l) for l in by_clause.get(c['clause'], [])) or 'none'} |" for c in cs]
        out.append("")
    out += [f"### Uncertain calls ({len(unc)} of {len(links)} links)", "", "| Item | Clause | Route | Why it is uncertain |", "|---|---|---|---|"]
    out += [f"| {l['item_id']} {names[l['item_id']]} | {l['clause']} | {l['route']} | {l['rationale']} |" for l in unc]
    out += ["", END]
    write(ISO_PAGE, out)
    print(f"ISO/IEC 42001 summary written: {len(links)} links to {len(by_clause)} of {len(clauses)} clauses, {len(unc)} uncertain calls")


if __name__ == "__main__":
    main()
