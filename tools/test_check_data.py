"""Prove check_data.py works: every rule must catch a planted error, and the
error must go unnoticed when that rule alone is switched off (which shows the
rule is needed, not just that it fires).

Run: python3 tools/test_check_data.py   (ends with ALL PASSED)
"""
import csv
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_data  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FILES = ["use-cases/ai-search/README.md", "use-cases/privacy-gate/README.md", "use-cases/prompt-evaluation/README.md", "use-cases/runtime-monitoring/README.md",
         "README.md", "data/catalog.md", "data/metrics.csv", "data/areas.csv", "data/nist-ai-rmf.csv", "crosswalk/nist-ai-rmf-crosswalk.csv",
         "sources/NIST-AI-RMF-Playbook.json", "sources/NIST.AI.100-1.txt",
         "data/metric-audit.csv", "sources/sources.csv", "data/business-questions.csv",
         "business-goals/scorecard-template.csv", "business-goals/atlas-example.csv",
         "data/nist-genai-profile-risks.csv", "data/nist-genai-profile-actions.csv",
         "crosswalk/nist-genai-profile-crosswalk.csv",
         "data/evidence-records.csv", "crosswalk/evidence-records-crosswalk.csv",
         "data/eu-ai-act-application-dates.csv", "crosswalk/eu-ai-act-crosswalk.csv",
         "data/iso-42001-clauses.csv", "crosswalk/iso-42001-crosswalk.csv",
         "sources/eu-ai-act-2024-1689.xhtml", "sources/eu-digital-omnibus-2026-1744.xhtml",
         "sources/eu-ai-act-consolidated-2026-07-27.xhtml",
         "crosswalk/eu-code-and-gdpr-crosswalk.csv", "sources/eu-gpai-code-transparency.txt",
         "sources/eu-gpai-code-copyright.txt", "sources/eu-gpai-code-safety.txt",
         "sources/eu-gpai-code-model-documentation-form.txt", "sources/eu-marking-code.txt",
         "sources/eu-gdpr-2016-679.xhtml", "sources/eu-gdpr-consolidated-2016-05-04.xhtml"]


def edit_rows(name, change):
    def apply(d):
        path = next(d / f for f in FILES if f.endswith("/" + name))
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        change(rows)
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
    return apply


def edit_text(name, old, new):
    def apply(d):
        text = (d / name).read_text(encoding="utf-8")
        assert text.count(old) >= 1, (name, old)
        (d / name).write_text(text.replace(old, new, 1), encoding="utf-8")
    return apply


def set_cell(name, row, col, value):
    def change(rows):
        rows[row][rows[0].index(col)] = value
    return edit_rows(name, change)


def regenerate_template(d):
    """Rebuild the derived template after a planted change, as an author would with tools/build_scorecard.py."""
    _, metrics = check_data.read(d / "data/metrics.csv")
    _, questions = check_data.read(d / "data/business-questions.csv")
    with open(d / "business-goals/scorecard-template.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(check_data.TEMPLATE_COLUMNS)
        w.writerows(check_data.scorecard_rows(metrics, questions))


def regenerate_catalog(d):
    """Rebuild the readable catalog after a planted change, as tools/build_catalog.py does."""
    _, metrics = check_data.read(d / "data/metrics.csv")
    _, areas = check_data.read(d / "data/areas.csv")
    (d / "data/catalog.md").write_text(check_data.catalog_page(metrics, areas), encoding="utf-8")


def drop_metric_from_questions(mid):
    return edit_rows("business-questions.csv", lambda r: [x.__setitem__(3, ";".join(i for i in x[3].split(";") if i != mid)) for x in r[1:]])


# The id of the last metric in the file, so a fixture deletes a row by identity, not by position.
with open(ROOT / "data/metrics.csv", newline="", encoding="utf-8") as _f:
    LAST = list(csv.reader(_f))[-1][0]

# A subcategory with no crosswalk link and no Generative AI Profile action, so only the
# row-count rule can notice it is gone.
def _column(path, col):
    with open(ROOT / path, newline="", encoding="utf-8") as f:
        return {row[col] for row in csv.DictReader(f)}


UNUSED = sorted(_column("data/nist-ai-rmf.csv", "subcategory_id")
                - _column("crosswalk/nist-ai-rmf-crosswalk.csv", "subcategory_id")
                - _column("data/nist-genai-profile-actions.csv", "subcategory_id"))[0]

# A Profile action with no link and no quotation resting on it, so only the row-count rule can notice it is gone.
UNUSED_ACTION = sorted(_column("data/nist-genai-profile-actions.csv", "action_id")
                       - _column("crosswalk/nist-genai-profile-crosswalk.csv", "action_id")
                       - {b[len("GAI Profile "):] for f in ("crosswalk/nist-ai-rmf-crosswalk.csv", "crosswalk/evidence-records-crosswalk.csv")
                          for b in _column(f, "basis")})[0]

# Rule id -> (what is planted, how). Row 1 is the first data row.
FAULTS = {
    "r01": ("a renamed column", edit_rows("metrics.csv", lambda r: r[0].__setitem__(r[0].index("toolkit_use_cases"), "use_cases"))),
    "r02": ("a metric deleted along with its links and audit row", lambda d: (
             edit_rows("metrics.csv", lambda r: r.pop())(d),
             edit_rows("nist-ai-rmf-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == LAST]])(d),
             edit_rows("nist-genai-profile-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == LAST]])(d),
             edit_rows("eu-ai-act-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == LAST]])(d),
             edit_rows("iso-42001-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == LAST]])(d),
             edit_rows("eu-code-and-gdpr-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == LAST]])(d),
             edit_rows("metric-audit.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == LAST]])(d),
             drop_metric_from_questions(LAST)(d),
             edit_rows("evidence-records.csv", lambda r: [x.__setitem__(5, ";".join(i for i in x[5].split(";") if i != LAST)) for x in r[1:]])(d),
             edit_rows("atlas-example.csv", lambda r: [r.remove(x) for x in [x for x in r if x[1] == LAST]])(d))),
    "r03": ("a row with an extra field", edit_rows("metrics.csv", lambda r: r[5].append("stray"))),
    "r04": ("a duplicated id, with its links renamed and its audit row removed", lambda d: (
             edit_text("use-cases/prompt-evaluation/README.md", "catalog.md#m13", "catalog.md")(d),
             edit_rows("metrics.csv", lambda r: [x.__setitem__(-1, "") for x in r if x[0] == "M13"])(d),  # its use case tag
             edit_rows("metrics.csv", lambda r: [x.__setitem__(0, "M01") for x in r if x[0] == "M13"])(d),
             edit_rows("nist-ai-rmf-crosswalk.csv", lambda r: [x.__setitem__(0, "M01") for x in r if x[0] == "M13"])(d),
             edit_rows("nist-genai-profile-crosswalk.csv", lambda r: [x.__setitem__(0, "M01") for x in r if x[0] == "M13"])(d),
             edit_rows("eu-ai-act-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == "M13"]])(d),
             edit_rows("eu-code-and-gdpr-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == "M13"]])(d),
             edit_rows("metric-audit.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == "M13"]])(d),
             drop_metric_from_questions("M13")(d))),
    "r05": ("a duplicated name", set_cell("metrics.csv", 3, "name", "context precision")),
    "r06": ("a blank required field", set_cell("metrics.csv", 4, "pitfalls", "")),
    "r07": ("an area that does not exist", set_cell("metrics.csv", 5, "area", "Retrieval")),
    "r08": ("a tier outside the scale", set_cell("metrics.csv", 6, "tier", "Expert")),
    "r09": ("an area left with no metrics", edit_rows("metrics.csv", lambda r: [row.__setitem__(2, "AI Model") for row in r[1:] if row[2] == "Runtime Operations"])),
    "r10": ("an unknown use-case tag", set_cell("metrics.csv", 26, "toolkit_use_cases", "privacy-gate;search")),
    "r11": ("a line break inside a field", set_cell("metrics.csv", 8, "example", "two\nlines")),
    # Every subcategory appears in the ISO/IEC 42001 clause table, so the fixture takes it out of there too.
    "r12": ("a subcategory that nothing else refers to, deleted", lambda d: (
             edit_rows("nist-ai-rmf.csv", lambda r: [r.remove(x) for x in r if x[3] == UNUSED])(d),
             edit_rows("iso-42001-clauses.csv", lambda r: [x.__setitem__(4, ";".join(s for s in x[4].split(";") if s != UNUSED)) for x in r[1:]])(d))),
    "r13": ("a link to a subcategory that does not exist", set_cell("nist-ai-rmf-crosswalk.csv", 3, "subcategory_id", "MEASURE 2.14")),
    "r14": ("a blank rationale", set_cell("nist-ai-rmf-crosswalk.csv", 4, "rationale", "")),
    "r15": ("a link entered twice", edit_rows("nist-ai-rmf-crosswalk.csv", lambda r: r.insert(6, list(r[5])))),
    "r17": ("one word changed inside a NIST quote", edit_rows("nist-ai-rmf-crosswalk.csv",
             lambda r: [x.__setitem__(6, x[6].replace("frequency", "rate")) for x in r if x[0] == "M37" and x[1] == "MEASURE 4.2"])),
    "r18": ("a characteristic outside the list", set_cell("metrics.csv", 18, "characteristic", "trustworthy")),
    "r19": ("a measurement method outside the list", set_cell("metrics.csv", 19, "measurement_method", "vibes")),
    # M32 has a primary AI RMF link under its characteristic and only supporting Profile links, so r28 stays silent.
    "r20": ("a characteristic that contradicts the crosswalk", edit_rows("metrics.csv",
             lambda r: [x.__setitem__(r[0].index("characteristic"), "valid_reliable") for x in r if x[0] == "M32"])),
    "r21": ("an assessed row citing a source that is not registered", set_cell("metric-audit.csv", 7, "sources", "S03;S999")),
    "r22": ("a source registered twice under one id", set_cell("sources.csv", 16, "id", "S15")),
    "r23": ("a question naming a metric that does not exist", set_cell("business-questions.csv", 1, "metric_ids", "M41;M38;M99")),
    "r24": ("a hand edit to the generated template", set_cell("scorecard-template.csv", 1, "card_target", "≥ 0.5")),
    "r25": ("an example row with a status outside the scale", set_cell("atlas-example.csv", 1, "status", "great")),
    "r26": ("a suggested action that nothing refers to, deleted", edit_rows("nist-genai-profile-actions.csv", lambda r: [r.remove(x) for x in r if x[0] == UNUSED_ACTION])),
    "r27": ("a link naming a risk NIST does not tag on that action", edit_rows("nist-genai-profile-crosswalk.csv",
             lambda r: [x.__setitem__(4, "R05") for x in r if x[0] == "M10" and x[1] == "MS-2.5-003"])),
    "r28": ("a primary link that names none of its action's risks, no longer marked uncertain", edit_rows("nist-genai-profile-crosswalk.csv",
             lambda r: [x.__setitem__(3, "no") for x in r if x[0] == "M37" and x[1] == "MS-4.2-004"])),
    "r29": ("an evidence record that feeds a metric that does not exist", set_cell("evidence-records.csv", 1, "feeds_metrics", "M42;M99")),
    "r30": ("one word changed inside a NIST quote on an evidence record's link", edit_rows("evidence-records-crosswalk.csv",
             lambda r: [x.__setitem__(4, x[4].replace("histories", "records")) for x in r if x[0] == "E01"])),
    "r31": ("one word changed inside an Article 113 quote", edit_rows("eu-ai-act-application-dates.csv",
             lambda r: [x.__setitem__(5, x[5].replace("shall apply", "will apply")) for x in r if x[0] == "D05"])),
    "r32": ("an EU AI Act link moved to an article that does not hold its quote", edit_rows("eu-ai-act-crosswalk.csv",
             lambda r: [x.__setitem__(1, "Art. 13(1)") for x in r if x[0] == "M42" and x[1] == "Art. 12(1)"])),
    "r33": ("a link routed through a subcategory the public crosswalk does not map to that clause", edit_rows("iso-42001-crosswalk.csv",
             lambda r: [x.__setitem__(2, "MEASURE 2.3") for x in r if x[0] == "M18" and x[1] == "9.1"])),
    "r35": ("a Code of Practice link moved to a measure that does not hold its quote", edit_rows("eu-code-and-gdpr-crosswalk.csv",
             lambda r: [x.__setitem__(2, "Measure 9.2") for x in r if x[0] == "M58" and x[2] == "Measure 9.3"])),
    "r34": ("a planned item marked available without updating the README's count", edit_text("README.md", "| Retrieval pipeline *(planned)* |", "| [**Retrieval pipeline**](use-cases/) |")),
    "r36": ("a hand edit to the readable catalog", edit_text("data/catalog.md", "### <a id=\"m83\"></a>M83 Time to Detect", "### <a id=\"m83\"></a>M83 Time to Notice")),
    "r37": ("a metric used on a use case page and not tagged", set_cell("metrics.csv", 26, "toolkit_use_cases", "")),
    "r16": ("a metric's only link deleted", edit_rows("nist-ai-rmf-crosswalk.csv", lambda r: [r.remove(x) for x in [x for x in r if x[0] == "M11"]])),
}


def main():
    failures = 0
    clean = check_data.check(ROOT)
    if clean:
        print(f"FAIL: the real data is not clean to start with: {clean[:3]}")
        sys.exit(1)
    if set(FAULTS) != set(check_data.RULES):
        print(f"FAIL: rules without a test: {sorted(set(check_data.RULES) - set(FAULTS))}")
        sys.exit(1)
    for rid, (what, plant) in FAULTS.items():
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            for f in FILES:
                (d / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / f, d / f)
            plant(d)
            if rid != "r24":
                regenerate_template(d)
            if rid != "r36":
                regenerate_catalog(d)
            fired = {r for r, _ in check_data.check(d)}
            without = check_data.check(d, disabled={rid})
        caught, missed = rid in fired, not without
        ok = caught and missed
        failures += not ok
        note = "" if ok else ("  <- rule did not fire" if not caught else f"  <- also caught by {sorted({r for r, _ in without})}")
        print(f"{'ok  ' if ok else 'FAIL'} {rid}: {what}: caught={caught}, unnoticed when off={missed}{note}")
    print("ALL PASSED" if not failures else f"{failures} FAILED")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
