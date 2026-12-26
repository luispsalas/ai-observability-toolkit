"""Check the toolkit's data and crosswalk before anything is published from them.

Usage:
  python3 tools/check_data.py            # checks this repository
  python3 tools/check_data.py ROOT       # checks ROOT/data/ and ROOT/crosswalk/

Prints one line per problem and exits 1 if there are any. Standard library only.
"""
import csv
import html
import json
import re
import sys
from pathlib import Path

METRIC_COLUMNS = [
    "id", "name", "area", "goal", "tier", "characteristic", "measurement_method", "description",
    "calculation", "example", "applications", "when_to_implement", "healthy_target", "pitfalls",
    "tools", "prerequisites", "toolkit_use_cases",
]
AREA_COLUMNS = ["order", "area", "known_gap", "description"]
OPTIONAL = {"toolkit_use_cases"}  # filled in as use cases are written

# How many rows the checks expect to see. A check that inspects fewer rows than
# this fails loudly instead of passing quietly on an empty or truncated file.
EXPECTED_METRICS = 89
EXPECTED_AREAS = 6
EXPECTED_NIST = (19, 72)  # AI RMF 1.0 categories, subcategories

NIST_COLUMNS = ["function", "category_id", "category", "subcategory_id", "subcategory"]
CROSSWALK_COLUMNS = ["metric_id", "subcategory_id", "relation", "uncertain", "rationale", "basis", "basis_quote"]

# NIST AI 600-1, the Generative AI Profile: its 12 risks and its suggested actions, and the
# number of AI RMF subcategories those actions are listed under.
EXPECTED_PROFILE = (12, 212, 49)
PROFILE_RISK_COLUMNS = ["risk_id", "risk", "definition"]
PROFILE_ACTION_COLUMNS = ["action_id", "subcategory_id", "action", "risk_ids", "risk_tags", "ai_actor_tasks"]
PROFILE_CROSSWALK_COLUMNS = ["metric_id", "action_id", "relation", "uncertain", "risk_ids", "rationale"]
FUNCTION_CODES = {"GOVERN": "GV", "MAP": "MP", "MEASURE": "MS", "MANAGE": "MG"}

# Evidence records: logs and registers that must exist and be kept current. They have no
# calculation and no target, so they do not take the metric card.
EXPECTED_RECORDS = 13
RECORD_COLUMNS = ["id", "name", "holds", "kept_by", "retention_and_freshness", "feeds_metrics"]
RECORD_LINK_COLUMNS = ["record_id", "subcategory_id", "rationale", "basis", "basis_quote"]

# EU AI Act crosswalk. Quotes are taken from the consolidated text (S90, no legal effect) and
# must also appear in the authentic act the link cites: S73, the Act as published in 2024, or
# S89, the Digital Omnibus on AI, for wording it changed. Application dates are derived from
# the dates table, whose rows quote Article 113.
EU_ACTS = {
    "S73": "sources/eu-ai-act-2024-1689.xhtml",
    "S89": "sources/eu-digital-omnibus-2026-1744.xhtml",
}
EU_CONSOLIDATED = "sources/eu-ai-act-consolidated-2026-07-27.xhtml"
GPAI_CODE = {
    "S163": "sources/eu-gpai-code-transparency.txt",
    "S164": "sources/eu-gpai-code-copyright.txt",
    "S165": "sources/eu-gpai-code-safety.txt",
    "S166": "sources/eu-gpai-code-model-documentation-form.txt",
}
MARKING_CODE = ("S169", "sources/eu-marking-code.txt")
GDPR = "S167"
GDPR_ACT, GDPR_CONSOLIDATED = "sources/eu-gdpr-2016-679.xhtml", "sources/eu-gdpr-consolidated-2016-05-04.xhtml"
CODE_GDPR_COLUMNS = ["item_id", "source", "provision", "act_duty", "relation", "uncertain", "rationale", "basis_quote"]
EU_DATE_COLUMNS = ["id", "articles", "applies_from", "scope", "basis", "basis_quote"]
EU_LINK_COLUMNS = ["item_id", "provision", "role", "risk_tier", "applies_from", "relation", "uncertain",
                   "rationale", "basis", "basis_quote"]
EU_ROLES = {"provider", "deployer"}
EU_TIERS = {"high_risk", "gpai", "gpai_systemic_risk", "transparency", "all_ai_systems"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]

# ISO/IEC 42001 crosswalk. The standard is paid, so links rest on clause headings: each goes through
# a NIST subcategory that a public crosswalk (S113) maps to the clause, or is marked as this toolkit's
# own reading, which is always uncertain.
EXPECTED_ISO_CLAUSES = 70
ISO_CLAUSE_COLUMNS = ["clause", "heading", "part", "heading_from", "nist_subcategories"]
ISO_LINK_COLUMNS = ["item_id", "clause", "route", "uncertain", "rationale"]
OWN_READING = "own reading"

GOALS = {"Technical Quality", "Governance & Risk", "Business Value"}
TIERS = {"Foundational", "Intermediate", "Advanced"}
# NIST AI RMF 1.0 trustworthiness characteristics (§3), plus environmental impact
# (MEASURE 2.12); "none" when a metric gives evidence for none of them.
CHARACTERISTICS = {
    "valid_reliable", "safe", "secure_resilient", "accountable_transparent",
    "explainable_interpretable", "privacy_enhanced", "fair", "environmental", "none",
}
# Which crosswalk subcategory stands for which characteristic.
CHARACTERISTIC_OF = {
    "MEASURE 2.5": "valid_reliable", "MEASURE 2.6": "safe", "MEASURE 2.7": "secure_resilient",
    "MEASURE 2.8": "accountable_transparent", "MEASURE 2.9": "explainable_interpretable",
    "MEASURE 2.10": "privacy_enhanced", "MEASURE 2.11": "fair", "MEASURE 2.12": "environmental",
}
MEASUREMENT_METHODS = {"deterministic", "model_score", "llm_judge", "human_rating", "statistical"}

AUDIT_COLUMNS = ["metric_id", "status", "outcome", "reason", "sources", "assessed_on"]
AUDIT_STATUSES = {"pending", "proposed", "assessed"}  # proposed = a split, merge or retirement awaiting a decision
AUDIT_OUTCOMES = {"keep", "revise", "split", "merge", "retire"}
SOURCE_COLUMNS = ["id", "title", "authors", "year", "identifier", "url", "kind"]
SOURCE_KINDS = {"standard", "preprint", "paper", "regulation", "documentation", "report"}
TOOLKIT_USE_CASES = {  # folder in use-cases/ -> the name readers see
    "privacy-gate": "Privacy gate", "ai-search": "AI-driven search", "prompt-evaluation": "Prompt evaluation",
    "retrieval-pipeline": "Retrieval pipeline", "runtime-monitoring": "Runtime monitoring", "agent-observability": "Agent observability",
}
NOT_MEASURED = "not measured here"  # marks a metric a use case recommends and did not try

QUESTION_COLUMNS = ["id", "goal", "question", "metric_ids", "how_the_metrics_answer"]
# The scorecard template is derived from metrics.csv and business-questions.csv by
# tools/build_scorecard.py; rule r24 checks the file on disk still matches.
# Ownership columns follow NIST's Playbook (a team and an individual), the SRE workbook
# (an owner with authority over the target, approval and next-review dates) and the EU AI Act
# Art. 26(2) (oversight assigned to natural persons): see business-goals/README.md.
PLANNING_COLUMNS = ["system_target", "target_approved_on", "current_value", "owner", "accountable", "next_review", "notes"]
TEMPLATE_COLUMNS = [
    "tier", "metric_id", "metric_name", "definition", "area", "characteristic", "answers_questions", "card_target",
] + PLANNING_COLUMNS
ATLAS_COLUMNS = ["question_id", "metric_id", "metric_name", "system_target", "target_approved_on", "current_value",
                 "status", "owner", "accountable", "next_review", "notes"]
ATLAS_STATUSES = {"on track", "watch", "off track"}


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        return header, [dict(zip(header, row)) | {"_len": len(row)} for row in reader]


# Each rule takes the loaded tables (metrics, areas, NIST, crosswalks) and yields messages.
def r01_headers(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    if mh != METRIC_COLUMNS:
        yield f"metrics.csv header is {mh}, expected {METRIC_COLUMNS}"
    if lh != AREA_COLUMNS:
        yield f"areas.csv header is {lh}, expected {AREA_COLUMNS}"
    if d["nh"] != NIST_COLUMNS:
        yield f"nist-ai-rmf.csv header is {d['nh']}, expected {NIST_COLUMNS}"
    if d["xh"] != CROSSWALK_COLUMNS:
        yield f"nist-ai-rmf-crosswalk.csv header is {d['xh']}, expected {CROSSWALK_COLUMNS}"


def r02_row_counts(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    if len(m) != EXPECTED_METRICS:
        yield f"metrics.csv has {len(m)} rows, expected {EXPECTED_METRICS} (update EXPECTED_METRICS when adding metrics)"
    if len(l) != EXPECTED_AREAS:
        yield f"areas.csv has {len(l)} rows, expected {EXPECTED_AREAS}"


def r03_row_width(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    for i, row in enumerate(m, 2):
        if row["_len"] != len(mh):
            yield f"metrics.csv line {i}: {row['_len']} fields, header has {len(mh)}"


def r04_ids(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    seen = set()
    for i, row in enumerate(m, 2):
        mid = row.get("id", "")
        if not re.fullmatch(r"M\d{2,}", mid):
            yield f"metrics.csv line {i}: id {mid!r} is not of the form M01"
        elif mid in seen:
            yield f"metrics.csv line {i}: id {mid} is used twice (an id names one metric forever)"
        seen.add(mid)


def r05_unique_names(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    seen = {}
    for row in m:
        key = row.get("name", "").casefold()
        if key and key in seen:
            yield f"{row['id']}: name {row['name']!r} duplicates {seen[key]}"
        seen.setdefault(key, row.get("id"))


def r06_required_fields(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    for row in m:
        for col in METRIC_COLUMNS:
            if col not in OPTIONAL and not row.get(col, "").strip():
                yield f"{row.get('id', '?')}: {col} is blank"


def r07_area_known(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    areas = {x.get("area") for x in l}
    for row in m:
        if row.get("area") and row["area"] not in areas:
            yield f"{row['id']}: area {row['area']!r} is not in areas.csv"


def r08_goal_and_tier(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    for row in m:
        if row.get("goal") and row["goal"] not in GOALS:
            yield f"{row['id']}: goal {row['goal']!r} is not one of {sorted(GOALS)}"
        if row.get("tier") and row["tier"] not in TIERS:
            yield f"{row['id']}: tier {row['tier']!r} is not one of {sorted(TIERS)}"


def r09_areas_used_or_known_gaps(d):
    """An area is empty exactly when it is marked as a known gap, so a metric moved
    out by mistake, or a gap that has since been filled, is reported."""
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    used = {row.get("area") for row in m}
    for x in l:
        gap = x.get("known_gap")
        if gap not in ("yes", "no"):
            yield f"area {x.get('area')!r}: known_gap {gap!r} is not yes or no"
        elif gap == "no" and x.get("area") not in used:
            yield f"area {x.get('area')!r} has no metrics but is not marked as a known gap"
        elif gap == "yes" and x.get("area") in used:
            yield f"area {x.get('area')!r} is marked as a known gap but has metrics"


def r10_toolkit_use_cases(d):
    mh, m, lh, l = d["mh"], d["m"], d["lh"], d["l"]
    for row in m:
        for tag in filter(None, (t.strip() for t in row.get("toolkit_use_cases", "").split(";"))):
            if tag not in TOOLKIT_USE_CASES:
                yield f"{row['id']}: toolkit use case {tag!r} is not one of {sorted(TOOLKIT_USE_CASES)}"


def r11_clean_whitespace(d):
    for name, rows in (("metrics.csv", d["m"]), ("areas.csv", d["l"]), ("nist-ai-rmf.csv", d["n"]), ("nist-ai-rmf-crosswalk.csv", d["x"]),
                       ("metric-audit.csv", d["a"]), ("sources.csv", d["s"]),
                       ("nist-genai-profile-risks.csv", d["pr"]), ("nist-genai-profile-actions.csv", d["pa"]),
                       ("nist-genai-profile-crosswalk.csv", d["px"]),
                       ("evidence-records.csv", d["er"]), ("evidence-records-crosswalk.csv", d["ex"])):
        for i, row in enumerate(rows, 2):
            for col, val in row.items():
                if col != "_len" and isinstance(val, str) and (val != val.strip() or "\n" in val or "​" in val):
                    yield f"{name} line {i}: {col} has stray whitespace, a line break or a zero-width space"


def r12_nist_table(d):
    cats = {r.get("category_id") for r in d["n"]}
    subs = [r.get("subcategory_id") for r in d["n"]]
    if (len(cats), len(subs)) != EXPECTED_NIST:
        yield f"nist-ai-rmf.csv has {len(cats)} categories and {len(subs)} subcategories, expected {EXPECTED_NIST}"
    for s in {s for s in subs if subs.count(s) > 1}:
        yield f"nist-ai-rmf.csv: subcategory {s} appears more than once"


def r13_crosswalk_references(d):
    metrics = {r.get("id") for r in d["m"]}
    subs = {r.get("subcategory_id") for r in d["n"]}
    for i, r in enumerate(d["x"], 2):
        if r.get("metric_id") not in metrics:
            yield f"crosswalk line {i}: metric {r.get('metric_id')!r} is not in metrics.csv"
        if r.get("subcategory_id") not in subs:
            yield f"crosswalk line {i}: subcategory {r.get('subcategory_id')!r} is not in nist-ai-rmf.csv"


def r14_crosswalk_values(d):
    for i, r in enumerate(d["x"], 2):
        if r.get("relation") not in ("primary", "supporting"):
            yield f"crosswalk line {i}: relation {r.get('relation')!r} is not primary or supporting"
        if r.get("uncertain") not in ("yes", "no"):
            yield f"crosswalk line {i}: uncertain {r.get('uncertain')!r} is not yes or no"
        if not r.get("rationale", "").strip():
            yield f"crosswalk line {i}: rationale is blank"


def r15_crosswalk_duplicates(d):
    seen = set()
    for i, r in enumerate(d["x"], 2):
        key = (r.get("metric_id"), r.get("subcategory_id"))
        if key in seen:
            yield f"crosswalk line {i}: {key[0]} is linked to {key[1]} twice"
        seen.add(key)


def r16_every_metric_mapped(d):
    mapped = {r.get("metric_id") for r in d["x"]}
    for r in d["m"]:
        if r.get("id") not in mapped:
            yield f"{r.get('id')} has no link in the crosswalk"


def _ws(s):
    return re.sub(r"\s+", " ", s).strip()


def _basis_text(d, basis):
    """The text of the NIST source a `basis` cell names, or None if it names no known source."""
    if basis.startswith("Playbook "):
        entry = d["playbook"].get(basis[len("Playbook "):])
        return _ws(" ".join(entry[k] for k in ("description", "section_about", "section_actions", "section_doc"))) if entry else ""
    if basis.startswith("AI RMF 1.0 "):
        return d["framework"]
    if basis.startswith("GAI Profile "):
        return _ws(next((a.get("action", "") for a in d["pa"] if a.get("action_id") == basis[len("GAI Profile "):]), ""))
    return None


def _xhtml_text(raw):
    return _ws(html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def _eu_articles(raw):
    """Article number -> text, from the consolidated XHTML (one heading per article)."""
    heads = list(re.finditer(r'<p class="title-article-norm"[^>]*>\s*Article\s+(\d+[a-z]?)\s*</p>', raw))
    out = {}
    for k, m in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(raw)
        out[m.group(1)] = _xhtml_text(raw[m.end():end])
    return out


def _code_sections(raw, form=False):
    """Section name -> text. Chapters are cut at each Commitment, Measure and Appendix heading; the form at each field label."""
    pattern = r"^[ \t]*([A-Z][^\n:]{4,80}):[ \t]*$" if form else r"^\f?((?:Commitment|Measure|Appendix) \d+(?:\.\d+)*)\b(?=[ \t]+[A-Z])"
    heads = list(re.finditer(pattern, raw, re.M))
    out = {}
    for k, m in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(raw)
        out.setdefault(("Form, " if form else "") + _ws(m.group(1)), _ws(raw[m.end():end]))
    return out


def _marking_sections(raw):
    """Section name -> text, for the code on marking content. Its two sections number their measures alike,
    so each name carries its section. The table of contents, which repeats every heading, and the glossary are skipped."""
    cuts = [raw.index("Section 1: Marking and detection of AI-generated"), raw.index("Section 2: Labelling deep fakes"), raw.index("\fAnnex\n")]
    out = {}
    for n in (1, 2):
        part = raw[cuts[n - 1]:cuts[n]].split("Glossary\n")[0]
        heads = list(re.finditer(r"^\f?((?:Commitment|Measure|Sub-measure) \d+(?:\.\d+)*)(?::|(?<=\.\d)\.(?= Making)) ", part, re.M))
        for k, m in enumerate(heads):
            name = f"Section {n}, {m.group(1)}"
            if name in out:
                raise ValueError(f"{name} appears twice in the code on marking content")
            out[name] = _ws(part[m.end():heads[k + 1].start() if k + 1 < len(heads) else len(part)])
    return out


def _covers(spec, n):
    """Whether an `articles` cell such as '50;72-94' covers article number n."""
    for part in _parts(spec):
        lo, _, hi = part.partition("-")
        if int(lo) <= n <= int(hi or lo):
            return True
    return False


def eu_applies_from(provision, dates):
    """The application date(s) of a provision, derived from the dates table: 'YYYY-MM-DD' or two joined by ' or '."""
    m = re.match(r"Art\. (\d+)", provision)
    if not m:
        return ""
    return " or ".join(r["applies_from"] for r in dates if _covers(r.get("articles", ""), int(m.group(1))))


def r17_quotes_verbatim(d):
    """Every quoted basis must appear word for word in the NIST file it cites."""
    checked = 0
    for i, r in enumerate(d["x"], 2):
        basis, quote = r.get("basis", ""), r.get("basis_quote", "")
        if bool(basis) != bool(quote):
            yield f"crosswalk line {i}: basis and basis_quote must both be filled or both be blank"
            continue
        if not basis:
            continue
        checked += 1
        text = _basis_text(d, basis)
        if text is None:
            yield f"crosswalk line {i}: basis {basis!r} names no known source"
            continue
        if _ws(quote) not in text:
            yield f"crosswalk line {i}: the quote is not word for word in {basis}"
    if d["x"] and not checked:
        yield "no quoted basis was checked: the crosswalk should have some"


def _parts(value):
    return [p.strip() for p in value.split(";") if p.strip()]


def r18_characteristics(d):
    for row in d["m"]:
        parts = _parts(row.get("characteristic", ""))
        for p in parts:
            if p not in CHARACTERISTICS:
                yield f"{row.get('id')}: characteristic {p!r} is not one of {sorted(CHARACTERISTICS)}"
        if "none" in parts and len(parts) > 1:
            yield f"{row.get('id')}: characteristic 'none' cannot be combined with others"


def r19_measurement_methods(d):
    for row in d["m"]:
        for p in _parts(row.get("measurement_method", "")):
            if p not in MEASUREMENT_METHODS:
                yield f"{row.get('id')}: measurement_method {p!r} is not one of {sorted(MEASUREMENT_METHODS)}"


def r20_characteristic_matches_crosswalk(d):
    """A primary crosswalk link to a characteristic's MEASURE subcategory means the
    metric must carry that characteristic."""
    tags = {row.get("id"): set(_parts(row.get("characteristic", ""))) for row in d["m"]}
    for i, r in enumerate(d["x"], 2):
        want = CHARACTERISTIC_OF.get(r.get("subcategory_id"))
        if want and r.get("relation") == "primary" and want not in tags.get(r.get("metric_id"), {want}):
            yield f"crosswalk line {i}: {r.get('metric_id')} is primary evidence for {r.get('subcategory_id')} but its characteristic does not include {want}"


def r21_metric_audit(d):
    """One audit row per metric; a decided or proposed row has an outcome, a reason,
    sources that exist in sources.csv, and a date."""
    if d["ah"] != AUDIT_COLUMNS:
        yield f"metric-audit.csv header is {d['ah']}, expected {AUDIT_COLUMNS}"
        return
    ids = [r.get("metric_id") for r in d["a"]]
    known = {r.get("id") for r in d["s"]}
    for m in d["m"]:
        n = ids.count(m.get("id"))
        if n != 1:
            yield f"{m.get('id')} has {n} rows in metric-audit.csv, expected 1"
    # A metric merged or retired leaves metrics.csv but keeps its audit row, so its id is never reused.
    active = {m.get("id") for m in d["m"]}
    for r in d["a"]:
        gone = r.get("outcome") in ("merge", "retire")
        if r.get("metric_id") not in active and not gone:
            yield f"metric-audit: {r.get('metric_id')} is not in metrics.csv and is not recorded as merged or retired"
        if r.get("metric_id") in active and gone:
            yield f"metric-audit: {r.get('metric_id')} is recorded as {r.get('outcome')}d but is still in metrics.csv (a retired id is never reused)"
    for mid in {x for x in ids if ids.count(x) > 1}:
        yield f"metric-audit: {mid} has more than one row"
    for i, r in enumerate(d["a"], 2):
        st, out = r.get("status"), r.get("outcome", "")
        if st not in AUDIT_STATUSES:
            yield f"metric-audit line {i}: status {st!r} is not one of {sorted(AUDIT_STATUSES)}"
        elif st == "pending":
            if out or r.get("reason") or r.get("sources") or r.get("assessed_on"):
                yield f"metric-audit line {i}: a pending row must be blank apart from its id and status"
        else:
            if out not in AUDIT_OUTCOMES:
                yield f"metric-audit line {i}: outcome {out!r} is not one of {sorted(AUDIT_OUTCOMES)}"
            if not r.get("reason", "").strip():
                yield f"metric-audit line {i}: a {st} row needs a reason"
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r.get("assessed_on", "")):
                yield f"metric-audit line {i}: assessed_on {r.get('assessed_on')!r} is not a date"
            srcs = _parts(r.get("sources", ""))
            if not srcs:
                yield f"metric-audit line {i}: a {st} row needs at least one source"
            for s in srcs:
                if s not in known:
                    yield f"metric-audit line {i}: source {s!r} is not in sources/sources.csv"


def r22_sources_registry(d):
    if d["sh"] != SOURCE_COLUMNS:
        yield f"sources.csv header is {d['sh']}, expected {SOURCE_COLUMNS}"
        return
    seen = set()
    for i, r in enumerate(d["s"], 2):
        sid = r.get("id", "")
        if not re.fullmatch(r"S\d{2,}", sid):
            yield f"sources.csv line {i}: id {sid!r} is not of the form S01"
        elif sid in seen:
            yield f"sources.csv line {i}: id {sid} is used twice (an id names one source forever)"
        seen.add(sid)
        if not r.get("url", "").startswith("https://"):
            yield f"sources.csv line {i}: url {r.get('url')!r} is not an https link"
        if r.get("kind") not in SOURCE_KINDS:
            yield f"sources.csv line {i}: kind {r.get('kind')!r} is not one of {sorted(SOURCE_KINDS)}"



def scorecard_rows(metrics, questions):
    """The scorecard template, derived: Foundational metrics first, the planning columns left empty."""
    asked = {}
    for q in questions:
        for mid in q.get("metric_ids", "").split(";"):
            asked.setdefault(mid, []).append(q.get("id", ""))
    order = {t: i for i, t in enumerate(["Foundational", "Intermediate", "Advanced"])}
    rows = sorted(metrics, key=lambda r: (order.get(r.get("tier"), 9), int(r.get("id", "M0")[1:] or 0)))
    return [[r.get("tier", ""), r.get("id", ""), r.get("name", ""), r.get("description", ""), r.get("area", ""),
             r.get("characteristic", ""),
             ";".join(asked.get(r.get("id"), [])), r.get("healthy_target", "")] + [""] * len(PLANNING_COLUMNS) for r in rows]


METHOD_WORDS = {"deterministic": "counted by code", "human_rating": "rated by people", "llm_judge": "rated by an AI model",
                "model_score": "scored by a specialized model", "statistical": "statistical test or coefficient"}
CARD_FIELDS = [("How to calculate it", "calculation"), ("Example", "example"), ("Target", "healthy_target"), ("How it misleads", "pitfalls"),
               ("When to start", "when_to_implement"), ("What it needs", "prerequisites"), ("Where it is used", "applications"), ("Tools", "tools")]


def _slug(text):
    """The anchor GitHub gives a heading."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def catalog_page(metrics, areas):
    """data/catalog.md, derived: the metrics by area, an index first and then one card each."""
    known = {m.get("id") for m in metrics}
    by_area = {a.get("area", ""): [m for m in metrics if m.get("area") == a.get("area")] for a in areas}
    out = ["# The metrics", "",
           f"All {len(metrics)} metrics in the toolkit, grouped by the part of the AI system they measure. Each card says how to calculate the metric, what a healthy value looks like and how the number misleads. "
           "Not sure which ones you need? [Start from a question](../business-goals/) instead.", "",
           "**Areas:** " + " · ".join(f"[{a}](#{_slug(a)}) ({len(ms)})" for a, ms in by_area.items()), "",
           "- **Targets are rules of thumb.** Set your own for each system.",
           "- **Tiers** say how much a team needs in place first: Foundational metrics suit a system from its first release, Intermediate and Advanced ones come later.",
           "- **This page is generated** from [`metrics.csv`](metrics.csv) by `tools/build_catalog.py`, so edit the data and not the page. [How the data is organized](README.md) and [what each metric was checked against](metric-audit.csv) are kept beside it."]
    for a in areas:
        name = a.get("area", "")
        ms = by_area[name]
        out += ["", f"## {name}", "", a.get("description", "")]
        if not ms:
            continue
        out += ["", "| Metric | What it tells you | Tier |", "|---|---|---|"]
        out += [f"| [{m.get('id')} {m.get('name')}](#{m.get('id', '').lower()}) | {m.get('description')} | {m.get('tier')} |" for m in ms]
        for m in ms:
            methods = ", ".join(METHOD_WORDS.get(x, x) for x in m.get("measurement_method", "").split(";"))
            out += ["", f"### <a id=\"{m.get('id', '').lower()}\"></a>{m.get('id')} {m.get('name')}", "", f"{m.get('description')}.", "",
                    f"*{m.get('tier')} · {m.get('goal')} · {methods}*", ""]
            out += [f"- **{label}:** " + re.sub(r"\bM\d{2}\b", lambda x: f"[{x[0]}](#{x[0].lower()})" if x[0] in known else x[0], m.get(field) or "")
                    for label, field in CARD_FIELDS]
            used = [f"[{TOOLKIT_USE_CASES[t]}](../use-cases/{t}/)" for t in m.get("toolkit_use_cases", "").split(";") if t in TOOLKIT_USE_CASES]
            out += ["- **See it used:** " + " · ".join(used)] if used else []
        out += ["", "[Back to the areas](#the-metrics)"]
    return "\n".join(out) + "\n"


def r23_business_questions(d):
    """Every question is well formed and names real metrics, and every metric answers at least one question."""
    if d["qh"] != QUESTION_COLUMNS:
        yield f"business-questions.csv header is {d['qh']}, expected {QUESTION_COLUMNS}"
        return
    metrics = {r.get("id") for r in d["m"]}
    seen, answered = set(), set()
    for i, q in enumerate(d["q"], 2):
        qid = q.get("id", "")
        if not re.fullmatch(r"Q\d{2,}", qid) or qid in seen:
            yield f"business-questions.csv line {i}: id {qid!r} is malformed or used twice"
        seen.add(qid)
        if q.get("goal") not in GOALS:
            yield f"business-questions.csv line {i}: goal {q.get('goal')!r} is not one of {sorted(GOALS)}"
        ids = [x for x in q.get("metric_ids", "").split(";") if x]
        if not ids or len(ids) != len(set(ids)):
            yield f"business-questions.csv line {i}: metric_ids is empty or names a metric twice"
        for mid in ids:
            if mid not in metrics:
                yield f"business-questions.csv line {i}: {mid} is not a metric in metrics.csv"
            answered.add(mid)
    for mid in sorted(metrics - answered, key=lambda x: int(x[1:] or 0)):
        yield f"{mid} answers no question in business-questions.csv"


def r24_scorecard_template(d):
    """The template on disk must equal the one derived from the data (run tools/build_scorecard.py)."""
    if d["th"] != TEMPLATE_COLUMNS:
        yield f"scorecard-template.csv header is {d['th']}, expected {TEMPLATE_COLUMNS}"
        return
    expected = scorecard_rows(d["m"], d["q"])
    actual = [[r.get(c, "") for c in TEMPLATE_COLUMNS] for r in d["t"]]
    if len(actual) != len(expected):
        yield f"scorecard-template.csv has {len(actual)} rows, the data gives {len(expected)}: run tools/build_scorecard.py"
        return
    for i, (a, e) in enumerate(zip(actual, expected), 2):
        if a != e:
            yield f"scorecard-template.csv line {i} ({a[1]}) differs from the data: run tools/build_scorecard.py"


def r25_atlas_example(d):
    """The worked example names real metrics under their current names, under a question that lists them."""
    if d["eh"] != ATLAS_COLUMNS:
        yield f"atlas-example.csv header is {d['eh']}, expected {ATLAS_COLUMNS}"
        return
    ids = [r.get("id") for r in d["m"]]
    names = {r.get("id"): r.get("name") for r in d["m"] if ids.count(r.get("id")) == 1}  # duplicates are r04's job
    asks = {q.get("id"): set(q.get("metric_ids", "").split(";")) for q in d["q"]}
    for i, r in enumerate(d["e"], 2):
        mid, qid = r.get("metric_id"), r.get("question_id")
        if mid not in ids:
            yield f"atlas-example.csv line {i}: {mid} is not a metric in metrics.csv"
        elif mid in names and r.get("metric_name") != names[mid]:
            yield f"atlas-example.csv line {i}: {mid} is named {r.get('metric_name')!r}, metrics.csv says {names[mid]!r}"
        if mid not in asks.get(qid, set()):
            yield f"atlas-example.csv line {i}: question {qid} does not list {mid}"
        if r.get("status") not in ATLAS_STATUSES:
            yield f"atlas-example.csv line {i}: status {r.get('status')!r} is not one of {sorted(ATLAS_STATUSES)}"
        if not r.get("accountable", "").strip():
            yield f"atlas-example.csv line {i}: no accountable role for {mid}"
        for col in ("target_approved_on", "next_review"):
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r.get(col, "")):
                yield f"atlas-example.csv line {i}: {col} {r.get(col)!r} is not a YYYY-MM-DD date"


def r26_profile_tables(d):
    """The Generative AI Profile's risks and actions are complete and refer to each other correctly."""
    if d["prh"] != PROFILE_RISK_COLUMNS:
        yield f"nist-genai-profile-risks.csv header is {d['prh']}, expected {PROFILE_RISK_COLUMNS}"
        return
    if d["pah"] != PROFILE_ACTION_COLUMNS:
        yield f"nist-genai-profile-actions.csv header is {d['pah']}, expected {PROFILE_ACTION_COLUMNS}"
        return
    risks = [r.get("risk_id") for r in d["pr"]]
    ids = [a.get("action_id") for a in d["pa"]]
    counts = (len(set(risks)), len(set(ids)), len({a.get("subcategory_id") for a in d["pa"]}))
    if counts != EXPECTED_PROFILE or len(risks) != len(set(risks)) or len(ids) != len(set(ids)):
        yield f"the Generative AI Profile files hold {counts} distinct risks, actions and subcategories, expected {EXPECTED_PROFILE}, each id once"
    subs = {r.get("subcategory_id") for r in d["n"]}
    for i, r in enumerate(d["pr"], 2):
        if not r.get("risk", "").strip() or not r.get("definition", "").strip():
            yield f"nist-genai-profile-risks.csv line {i}: risk or definition is blank"
    for i, a in enumerate(d["pa"], 2):
        aid, sub = a.get("action_id", ""), a.get("subcategory_id", "")
        if sub not in subs:
            yield f"nist-genai-profile-actions.csv line {i}: subcategory {sub!r} is not in nist-ai-rmf.csv"
        else:
            function, number = sub.split(" ")
            if not re.fullmatch(re.escape(f"{FUNCTION_CODES[function]}-{number}-") + r"\d{3}", aid):
                yield f"nist-genai-profile-actions.csv line {i}: id {aid!r} does not belong to {sub}"
        tagged = _parts(a.get("risk_ids", ""))
        if not tagged or not a.get("action", "").strip() or not a.get("risk_tags", "").strip():
            yield f"nist-genai-profile-actions.csv line {i}: action, risk_ids or risk_tags is blank"
        for rid in tagged:
            if rid not in risks:
                yield f"nist-genai-profile-actions.csv line {i}: risk {rid!r} is not in nist-genai-profile-risks.csv"


def r27_profile_crosswalk(d):
    """Every link names a real metric and a real action, and only risks NIST tagged on that action."""
    if d["pxh"] != PROFILE_CROSSWALK_COLUMNS:
        yield f"nist-genai-profile-crosswalk.csv header is {d['pxh']}, expected {PROFILE_CROSSWALK_COLUMNS}"
        return
    if not d["px"]:
        yield "nist-genai-profile-crosswalk.csv has no links"
    metrics = {r.get("id") for r in d["m"]}
    tags = {a.get("action_id"): set(_parts(a.get("risk_ids", ""))) for a in d["pa"]}
    seen = set()
    for i, r in enumerate(d["px"], 2):
        mid, aid = r.get("metric_id"), r.get("action_id")
        if mid not in metrics:
            yield f"profile crosswalk line {i}: metric {mid!r} is not in metrics.csv"
        if aid not in tags:
            yield f"profile crosswalk line {i}: action {aid!r} is not in nist-genai-profile-actions.csv"
        if (mid, aid) in seen:
            yield f"profile crosswalk line {i}: {mid} is linked to {aid} twice"
        seen.add((mid, aid))
        if r.get("relation") not in ("primary", "supporting"):
            yield f"profile crosswalk line {i}: relation {r.get('relation')!r} is not primary or supporting"
        if r.get("uncertain") not in ("yes", "no"):
            yield f"profile crosswalk line {i}: uncertain {r.get('uncertain')!r} is not yes or no"
        if not r.get("rationale", "").strip():
            yield f"profile crosswalk line {i}: rationale is blank"
        for rid in _parts(r.get("risk_ids", "")):
            if rid not in tags.get(aid, {rid}):
                yield f"profile crosswalk line {i}: NIST does not tag {aid} with risk {rid}"


def wording_only(link, metrics, actions):
    """Two measurable signs that a Profile link rests on the action's wording alone. Returns
    (outside, no_risk): `outside` when the action sits under a subcategory that stands for one
    trustworthiness characteristic and the metric is not tagged with it; `no_risk` when the
    link names none of the risks NIST tagged on the action."""
    want = CHARACTERISTIC_OF.get(actions.get(link.get("action_id"), {}).get("subcategory_id"))
    tagged = _parts(metrics.get(link.get("metric_id"), {}).get("characteristic", ""))
    return bool(want) and want not in tagged, not _parts(link.get("risk_ids", ""))


def r28_wording_only_primary(d):
    """A primary link that rests on the action's wording alone must be marked uncertain
    (or be recorded as supporting)."""
    metrics = {r.get("id"): r for r in d["m"]}
    actions = {a.get("action_id"): a for a in d["pa"]}
    for i, r in enumerate(d["px"], 2):
        outside, no_risk = wording_only(r, metrics, actions)
        if r.get("relation") == "primary" and (outside or no_risk) and r.get("uncertain") != "yes":
            why = " and ".join(w for w, on in (("its action sits under another characteristic", outside), ("it names none of the action's risks", no_risk)) if on)
            yield f"profile crosswalk line {i}: {r.get('metric_id')} is primary for {r.get('action_id')} but {why}: mark it uncertain or supporting"


def r29_evidence_records(d):
    """Every evidence record is complete, has a permanent id, and names only real metrics."""
    if d["erh"] != RECORD_COLUMNS:
        yield f"evidence-records.csv header is {d['erh']}, expected {RECORD_COLUMNS}"
        return
    if len(d["er"]) != EXPECTED_RECORDS:
        yield f"evidence-records.csv has {len(d['er'])} rows, expected {EXPECTED_RECORDS} (update EXPECTED_RECORDS when adding records)"
    metrics = {r.get("id") for r in d["m"]}
    seen = set()
    for i, r in enumerate(d["er"], 2):
        rid = r.get("id", "")
        if not re.fullmatch(r"E\d{2,}", rid) or rid in seen:
            yield f"evidence-records.csv line {i}: id {rid!r} is malformed or used twice"
        seen.add(rid)
        for col in ("name", "holds", "kept_by", "retention_and_freshness"):
            if not r.get(col, "").strip():
                yield f"evidence-records.csv line {i}: {col} is blank"
        for mid in _parts(r.get("feeds_metrics", "")):
            if mid not in metrics:
                yield f"evidence-records.csv line {i}: {mid} is not a metric in metrics.csv"


def r30_evidence_record_links(d):
    """Every record is linked to at least one real subcategory, and every link quotes NIST word for word."""
    if d["exh"] != RECORD_LINK_COLUMNS:
        yield f"evidence-records-crosswalk.csv header is {d['exh']}, expected {RECORD_LINK_COLUMNS}"
        return
    records = {r.get("id") for r in d["er"]}
    subs = {r.get("subcategory_id") for r in d["n"]}
    seen = set()
    for i, r in enumerate(d["ex"], 2):
        rid, sub, basis = r.get("record_id"), r.get("subcategory_id"), r.get("basis", "")
        if rid not in records:
            yield f"evidence-records-crosswalk line {i}: record {rid!r} is not in evidence-records.csv"
        if sub not in subs:
            yield f"evidence-records-crosswalk line {i}: subcategory {sub!r} is not in nist-ai-rmf.csv"
        if (rid, sub) in seen:
            yield f"evidence-records-crosswalk line {i}: {rid} is linked to {sub} twice"
        seen.add((rid, sub))
        if not r.get("rationale", "").strip():
            yield f"evidence-records-crosswalk line {i}: rationale is blank"
        text = _basis_text(d, basis)
        if not text or not r.get("basis_quote", "").strip() or _ws(r.get("basis_quote", "")) not in text:
            yield f"evidence-records-crosswalk line {i}: the link needs a quote found word for word in {basis or 'a NIST source'}"
    for rid in sorted(records - {r.get("record_id") for r in d["ex"]}):
        yield f"{rid} has no link in evidence-records-crosswalk.csv"


def r31_eu_application_dates(d):
    """Every application date quotes Article 113 word for word, in force and in the authentic act it cites."""
    if d["edh"] != EU_DATE_COLUMNS:
        yield f"eu-ai-act-application-dates.csv header is {d['edh']}, expected {EU_DATE_COLUMNS}"
        return
    if not d["ed"]:
        yield "eu-ai-act-application-dates.csv has no rows"
    seen = set()
    for i, r in enumerate(d["ed"], 2):
        rid, quote, basis = r.get("id", ""), _ws(r.get("basis_quote", "")), r.get("basis", "")
        if not re.fullmatch(r"D\d{2,}", rid) or rid in seen:
            yield f"eu-ai-act-application-dates line {i}: id {rid!r} is malformed or used twice"
        seen.add(rid)
        if not re.fullmatch(r"\d+(-\d+)?(;\d+(-\d+)?)*", r.get("articles", "")):
            yield f"eu-ai-act-application-dates line {i}: articles {r.get('articles')!r} is not like '50;72-94'"
        if basis not in d["eu_acts"]:
            yield f"eu-ai-act-application-dates line {i}: basis {basis!r} is not an authentic act ({sorted(EU_ACTS)})"
        elif not quote or quote not in d["eu_acts"][basis]:
            yield f"eu-ai-act-application-dates line {i}: the quote is not word for word in {basis}"
        if quote and quote not in d["eu_consolidated"]:
            yield f"eu-ai-act-application-dates line {i}: the quote is not in the consolidated text, so it may no longer be in force"
        said = re.search(r"(\d{1,2}) (" + "|".join(MONTHS) + r") (\d{4})", quote)
        written = f"{said.group(3)}-{MONTHS.index(said.group(2)) + 1:02d}-{int(said.group(1)):02d}" if said else None
        if said and written != r.get("applies_from"):
            yield f"eu-ai-act-application-dates line {i}: applies_from {r.get('applies_from')} but the quote says {written}"
        if not said and r.get("applies_from") != "2026-08-02":
            yield f"eu-ai-act-application-dates line {i}: the quote names no date, which only the general rule (2026-08-02) may do"


def r32_eu_ai_act_crosswalk(d):
    """Every EU AI Act link names a real metric or record and a provision in force, quotes that article
    word for word in the consolidated text and in the authentic act it cites, and carries the derived date."""
    if d["euh"] != EU_LINK_COLUMNS:
        yield f"eu-ai-act-crosswalk.csv header is {d['euh']}, expected {EU_LINK_COLUMNS}"
        return
    if not d["eu"]:
        yield "eu-ai-act-crosswalk.csv has no links"
    items = {r.get("id") for r in d["m"]} | {r.get("id") for r in d["er"]}
    seen = set()
    for i, r in enumerate(d["eu"], 2):
        item, prov, basis, quote = r.get("item_id"), r.get("provision", ""), r.get("basis", ""), _ws(r.get("basis_quote", ""))
        where = f"eu-ai-act-crosswalk line {i}"
        if item not in items:
            yield f"{where}: {item!r} is not a metric or an evidence record"
        m = re.fullmatch(r"Art\. (\d+[a-z]?)(\(\w+\))+", prov)
        if not m or m.group(1) not in d["eu_articles"]:
            yield f"{where}: provision {prov!r} is not like 'Art. 12(1)' or names no article in force"
        elif not quote or quote not in d["eu_articles"][m.group(1)]:
            yield f"{where}: the quote is not word for word in Article {m.group(1)} as in force (consolidated text)"
        if basis not in d["eu_acts"]:
            yield f"{where}: basis {basis!r} is not an authentic act ({sorted(EU_ACTS)})"
        elif quote and quote not in d["eu_acts"][basis]:
            yield f"{where}: the quote is not word for word in {basis}"
        for col, allowed in (("role", EU_ROLES), ("risk_tier", EU_TIERS), ("relation", {"primary", "supporting"}),
                             ("uncertain", {"yes", "no"})):
            if r.get(col) not in allowed:
                yield f"{where}: {col} {r.get(col)!r} is not one of {sorted(allowed)}"
        derived = eu_applies_from(prov, d["ed"])
        if not derived or r.get("applies_from") != derived:
            yield f"{where}: applies_from {r.get('applies_from')!r}, but the dates table gives {derived!r}"
        key = (item, prov, r.get("role"))  # one duty can fall on both the provider and the deployer
        if key in seen:
            yield f"{where}: {item} is linked to {prov} twice for the same role"
        seen.add(key)
        if not r.get("rationale", "").strip():
            yield f"{where}: rationale is blank"



def r33_iso_42001_crosswalk(d):
    """Every ISO/IEC 42001 link names a real item and clause, and its route holds: the item is linked to that
    NIST subcategory in this toolkit, and the public crosswalk maps the subcategory to the clause."""
    if d["ich"] != ISO_CLAUSE_COLUMNS or d["ixh"] != ISO_LINK_COLUMNS:
        yield f"iso-42001 headers are {d['ich']} and {d['ixh']}"
        return
    if len(d["ic"]) != EXPECTED_ISO_CLAUSES:
        yield f"iso-42001-clauses.csv has {len(d['ic'])} rows, expected {EXPECTED_ISO_CLAUSES}"
    if not d["ix"]:
        yield "iso-42001-crosswalk.csv has no links"
    subs, nist = {}, {r.get("subcategory_id") for r in d["n"]}
    for i, r in enumerate(d["ic"], 2):
        if r["clause"] in subs or not r["heading"].strip():
            yield f"iso-42001-clauses line {i}: {r['clause']!r} is repeated or has no heading"
        subs[r["clause"]] = set(_parts(r["nist_subcategories"]))
        if subs[r["clause"]] - nist:
            yield f"iso-42001-clauses line {i}: {sorted(subs[r['clause']] - nist)} not in nist-ai-rmf.csv"
    own = {(r.get("metric_id"), r.get("subcategory_id")) for r in d["x"]} | {(r.get("record_id"), r.get("subcategory_id")) for r in d["ex"]}
    items = {r.get("id") for r in d["m"]} | {r.get("id") for r in d["er"]}
    seen = set()
    for i, r in enumerate(d["ix"], 2):
        where, item, clause, route = f"iso-42001-crosswalk line {i}", r["item_id"], r["clause"], r["route"]
        if item not in items:
            yield f"{where}: {item!r} is not a metric or an evidence record"
        if clause not in subs:
            yield f"{where}: {clause!r} is not in iso-42001-clauses.csv"
        elif route == OWN_READING:
            if r["uncertain"] != "yes":
                yield f"{where}: an own reading must be marked uncertain"
        else:
            if route not in subs[clause]:
                yield f"{where}: the public crosswalk does not map {route!r} to {clause}"
            if (item, route) not in own:
                yield f"{where}: {item} is not linked to {route!r} in this toolkit"
        if r["uncertain"] not in ("yes", "no"):
            yield f"{where}: uncertain {r['uncertain']!r} is not yes or no"
        if not r["rationale"].strip():
            yield f"{where}: rationale is blank"
        if (item, clause) in seen:
            yield f"{where}: {item} is linked to {clause} twice"
        seen.add((item, clause))


def r34_readme_item_count(d):
    """The README's "N of M items are available today" agrees with its item tables: a linked name is available, *(planned)* is not."""
    said = re.search(r"(\d+) of (\d+) items are available today\. The other (\d+) ", d["readme"])
    if not said:
        yield "README.md does not state how many items are available"
        return
    ready = len(re.findall(r"^\| \[\*\*[^\]]+\*\*\]\([^)]+\) \|", d["readme"], re.M))
    planned = len(re.findall(r"^\| [^|\[]+ \*\(planned\)\* \|", d["readme"], re.M))
    if tuple(map(int, said.groups())) != (ready, ready + planned, planned):
        yield f"README.md says {said.group(0).strip()!r}, but its tables list {ready} available and {planned} planned"


def r35_eu_code_and_gdpr_crosswalk(d):
    """Every Code of Practice and GDPR link names a real item and section, quotes that section word for word
    (the GDPR in both the authentic act and the consolidated text), and a Code link names an article of the Act that is in force."""
    if d["cgh"] != CODE_GDPR_COLUMNS:
        yield f"eu-code-and-gdpr-crosswalk.csv header is {d['cgh']}, expected {CODE_GDPR_COLUMNS}"
        return
    if not d["cg"]:
        yield "eu-code-and-gdpr-crosswalk.csv has no links"
    items = {r.get("id") for r in d["m"]} | {r.get("id") for r in d["er"]}
    seen = set()
    for i, r in enumerate(d["cg"], 2):
        where, src, prov, quote = f"eu-code-and-gdpr-crosswalk line {i}", r["source"], r["provision"], _ws(r["basis_quote"])
        if r["item_id"] not in items:
            yield f"{where}: {r['item_id']!r} is not a metric or an evidence record"
        if src == GDPR:
            m = re.fullmatch(r"Art\. (\d+)(\(\w+\))+", prov)
            text = d["gdpr_articles"].get(m.group(1), "") if m else ""
            if quote not in d["gdpr_act"]:
                yield f"{where}: the quote is not word for word in the GDPR as published"
            if r["act_duty"]:
                yield f"{where}: a GDPR link names no duty of the AI Act"
        else:
            text = d["code"].get(src, {}).get(prov, "")
            m = re.fullmatch(r"Art\. (\d+)(\(\w+\))+", r["act_duty"])
            if not m or m.group(1) not in d["eu_articles"]:
                yield f"{where}: act_duty {r['act_duty']!r} names no article of the Act in force"
        if not text:
            yield f"{where}: {prov!r} is not a section of {src}"
        elif not quote or quote not in text:
            yield f"{where}: the quote is not word for word in {prov} of {src}"
        if r["relation"] not in ("primary", "supporting") or r["uncertain"] not in ("yes", "no"):
            yield f"{where}: relation {r['relation']!r} or uncertain {r['uncertain']!r} is not allowed"
        if not r["rationale"].strip():
            yield f"{where}: rationale is blank"
        key = (r["item_id"], src, prov)
        if key in seen:
            yield f"{where}: {r['item_id']} is linked to {prov} twice"
        seen.add(key)


def r36_catalog_page(d):
    """The readable catalog on disk must equal the one derived from the data (run tools/build_catalog.py)."""
    if d["catalog"] != catalog_page(d["m"], d["l"]):
        yield "data/catalog.md differs from the data: run tools/build_catalog.py"


def r37_use_case_tags(d):
    """A metric is tagged with a use case exactly when that page's "What to measure" section links to it, unless the line says it was not measured."""
    if "toolkit_use_cases" not in d["mh"]:
        return  # r01 reports the missing column
    tagged = {(r.get("id"), t) for r in d["m"] for t in r.get("toolkit_use_cases", "").split(";") if t in TOOLKIT_USE_CASES}
    used = set()
    for case, text in d["use_cases"].items():
        section = re.search(r"^## What to measure\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        lines = section.group(1).splitlines() if section else []
        found = {("M" + i, case) for line in lines if NOT_MEASURED not in line for i in re.findall(r"catalog\.md#m(\d+)", line)}
        if not found:
            yield f"use-cases/{case}/README.md names no metric under 'What to measure'"
        used |= found
    for mid, case in sorted(used - tagged):
        yield f"{mid} is used in use-cases/{case}/ and not tagged with it in metrics.csv"
    for mid, case in sorted(tagged - used):
        yield f"{mid} is tagged {case} and that page does not use it"


RULES = {f.__name__.split("_")[0]: f for f in (
    r01_headers, r02_row_counts, r03_row_width, r04_ids, r05_unique_names, r06_required_fields,
    r07_area_known, r08_goal_and_tier, r09_areas_used_or_known_gaps, r10_toolkit_use_cases, r11_clean_whitespace,
    r12_nist_table, r13_crosswalk_references, r14_crosswalk_values, r15_crosswalk_duplicates, r16_every_metric_mapped,
    r17_quotes_verbatim, r18_characteristics, r19_measurement_methods, r20_characteristic_matches_crosswalk,
    r21_metric_audit, r22_sources_registry, r23_business_questions, r24_scorecard_template, r25_atlas_example,
    r26_profile_tables, r27_profile_crosswalk, r28_wording_only_primary,
    r29_evidence_records, r30_evidence_record_links, r31_eu_application_dates, r32_eu_ai_act_crosswalk, r33_iso_42001_crosswalk,
    r34_readme_item_count, r35_eu_code_and_gdpr_crosswalk, r36_catalog_page, r37_use_case_tags,
)}


def check(root, disabled=()):
    """Return a list of (rule id, message). `disabled` switches rules off, for the tests."""
    root = Path(root)
    d = {}
    d["mh"], d["m"] = read(root / "data/metrics.csv")
    d["lh"], d["l"] = read(root / "data/areas.csv")
    d["nh"], d["n"] = read(root / "data/nist-ai-rmf.csv")
    d["xh"], d["x"] = read(root / "crosswalk/nist-ai-rmf-crosswalk.csv")
    d["ah"], d["a"] = read(root / "data/metric-audit.csv")
    d["sh"], d["s"] = read(root / "sources/sources.csv")
    d["qh"], d["q"] = read(root / "data/business-questions.csv")
    d["th"], d["t"] = read(root / "business-goals/scorecard-template.csv")
    d["eh"], d["e"] = read(root / "business-goals/atlas-example.csv")
    d["prh"], d["pr"] = read(root / "data/nist-genai-profile-risks.csv")
    d["pah"], d["pa"] = read(root / "data/nist-genai-profile-actions.csv")
    d["pxh"], d["px"] = read(root / "crosswalk/nist-genai-profile-crosswalk.csv")
    d["erh"], d["er"] = read(root / "data/evidence-records.csv")
    d["exh"], d["ex"] = read(root / "crosswalk/evidence-records-crosswalk.csv")
    d["edh"], d["ed"] = read(root / "data/eu-ai-act-application-dates.csv")
    d["euh"], d["eu"] = read(root / "crosswalk/eu-ai-act-crosswalk.csv")
    d["ich"], d["ic"] = read(root / "data/iso-42001-clauses.csv")
    d["ixh"], d["ix"] = read(root / "crosswalk/iso-42001-crosswalk.csv")
    d["cgh"], d["cg"] = read(root / "crosswalk/eu-code-and-gdpr-crosswalk.csv")
    d["code"] = {k: _code_sections((root / v).read_text(encoding="utf-8"), form=k == "S166") for k, v in GPAI_CODE.items()}
    d["code"][MARKING_CODE[0]] = _marking_sections((root / MARKING_CODE[1]).read_text(encoding="utf-8"))
    d["gdpr_act"] = _xhtml_text((root / GDPR_ACT).read_text(encoding="utf-8"))
    d["gdpr_articles"] = _eu_articles((root / GDPR_CONSOLIDATED).read_text(encoding="utf-8"))
    d["catalog"] = (root / "data/catalog.md").read_text(encoding="utf-8")
    d["readme"] = (root / "README.md").read_text(encoding="utf-8")
    d["use_cases"] = {p.parent.name: p.read_text(encoding="utf-8") for p in sorted((root / "use-cases").glob("*/README.md"))}
    d["eu_acts"] = {k: _xhtml_text((root / v).read_text(encoding="utf-8")) for k, v in EU_ACTS.items()}
    consolidated = (root / EU_CONSOLIDATED).read_text(encoding="utf-8")
    d["eu_consolidated"], d["eu_articles"] = _xhtml_text(consolidated), _eu_articles(consolidated)
    with open(root / "sources/NIST-AI-RMF-Playbook.json", encoding="utf-8") as f:
        d["playbook"] = {x["title"].strip(): x for x in json.load(f)}
    # Words split across lines in the PDF text are rejoined before matching.
    d["framework"] = _ws(re.sub(r"-\n(?=[a-z])", "", (root / "sources/NIST.AI.100-1.txt").read_text(encoding="utf-8")))
    return [(rid, msg) for rid, rule in RULES.items() if rid not in disabled for msg in rule(d)]


def main():
    data_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    problems = check(data_dir)
    for rid, msg in problems:
        print(f"[{rid}] {msg}")
    print(f"{len(problems)} problem(s) in {data_dir}" if problems else f"OK: {data_dir} passes all {len(RULES)} rules")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
