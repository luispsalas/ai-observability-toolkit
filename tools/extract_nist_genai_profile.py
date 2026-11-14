"""Extract the risks and suggested actions of the NIST Generative AI Profile
(NIST AI 600-1) from the PDF in sources/, into data/nist-genai-profile-risks.csv
and data/nist-genai-profile-actions.csv.

Reads word positions (`pdftotext -tsv`). Each table of suggested actions has three
columns (Action ID, Suggested Action, GAI Risks); a word goes to a column by its
horizontal position, and to a table row by the vertical gap between rows.

Checks before writing:
  - every line of the table pages is accounted for (none silently skipped)
  - action ids are numbered without gaps inside each subcategory
  - every risk tag is one of the 12 risks the document defines
  - every subcategory named is one of the 72 in data/nist-ai-rmf.csv
  - a second, independent extraction (`pdftotext -raw`, which follows the document's
    own content order) contains each risk definition and each action, letter for letter

Needs pdftotext (poppler). Run: python3 tools/extract_nist_genai_profile.py
"""
import collections
import csv
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "sources/NIST.AI.600-1.pdf"
RISKS_OUT = ROOT / "data/nist-genai-profile-risks.csv"
ACTIONS_OUT = ROOT / "data/nist-genai-profile-actions.csv"
FRAMEWORK = ROOT / "data/nist-ai-rmf.csv"

FUNCTIONS = {"GOVERN": "GV", "MAP": "MP", "MEASURE": "MS", "MANAGE": "MG"}
EXPECTED_RISKS = 12
RISK_COLUMN = 427     # points from the left edge: the GAI Risks column starts at 430 to 434
ROW_GAP = 20          # lines inside one table row are at most 13.2 points apart
FOOTER = 720          # page numbers sit below this
LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}
ACTORS = re.compile(r"^AI Actors?( Tasks)?:")  # one table says "AI Actors:"
ACTION_ID = re.compile(r"^(GV|MP|MS|MG)-?(\d)\.(\d+)-+(\d{3})$")  # also reads the misprint "GV4.3--001"


def clean(word):
    for k, v in LIGATURES.items():
        word = word.replace(k, v)
    return word


def words():
    out = subprocess.run(["pdftotext", "-tsv", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
    rows = csv.DictReader(out.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
    for r in rows:
        if r["level"] == "5":
            yield {"page": int(r["page_num"]), "left": float(r["left"]), "top": float(r["top"]),
                   "height": float(r["height"]), "text": clean(r["text"])}


def page_lines(page_words, report):
    """Lines of one page, top to bottom, without the page number, footnotes and footnote marks."""
    lines = []
    for w in sorted(page_words, key=lambda w: (w["top"], w["left"])):
        if w["top"] > FOOTER:
            continue
        if lines and abs(lines[-1][0]["top"] - w["top"]) <= 1.5:
            lines[-1].append(w)
        else:
            lines.append([w])
    kept = []
    for line in lines:
        line.sort(key=lambda w: w["left"])
        if line[0]["height"] < 10 and line[0]["text"].isdigit() and line[0]["left"] < 80:
            report["footnote blocks dropped"] += 1
            break  # a footnote starts here and runs to the bottom of the page
        marks = [w for w in line if w["height"] < 10]
        if marks:
            report["footnote marks dropped"] += len(marks)
            line = [w for w in line if w["height"] >= 10]
        if line:
            kept.append(line)
    return kept


def join(ws):
    """Words of one cell in reading order. A line that ends in a hyphen continues without a space."""
    by_line = collections.OrderedDict()
    for w in sorted(ws, key=lambda w: (w["page"], round(w["top"]), w["left"])):
        by_line.setdefault((w["page"], round(w["top"])), []).append(w["text"])
    out = ""
    for line in by_line.values():
        text = " ".join(line)
        out = out + text if out.endswith("-") else (out + " " + text).strip()
    # A dropped footnote mark can leave a closing bracket standing alone: "Schemas )" -> "Schemas)".
    return re.sub(r" \)", ")", out)


def extract_risks(all_words, report):
    """The numbered list in section 2: '1. Name: definition' for each of the 12 risks."""
    lines = []
    for page in sorted({w["page"] for w in all_words}):
        lines += page_lines([w for w in all_words if w["page"] == page], report)
    start = next(i for i, l in enumerate(lines) if l[0]["text"] == "1." and l[1]["text"] == "CBRN")
    end = next(i for i, l in enumerate(lines) if i > start and l[0]["text"] == "2.1.")
    items, cur = [], None
    for line in lines[start:end]:
        if re.fullmatch(r"\d+\.", line[0]["text"]) and line[0]["left"] < 100:
            cur = []
            items.append(cur)
            line = line[1:]
        cur.append(" ".join(w["text"] for w in line))
    risks = []
    for i, parts in enumerate(items, 1):
        text = ""
        for p in parts:
            text = text + p if text.endswith("-") and not text.endswith(" -") else (text + " " + p).strip()
        name, definition = text.split(": ", 1)
        risks.append([f"R{i:02d}", name, definition])
    return risks


def extract_actions(all_words, report):
    by_page = collections.defaultdict(list)
    for w in all_words:
        by_page[w["page"]].append(w)
    first = min(w["page"] for w in all_words if ACTION_ID.match(w["text"]) and w["left"] < 60)
    last = max(w["page"] for w in all_words if ACTION_ID.match(w["text"]) and w["left"] < 60)

    tables, state, cur, unread = [], None, None, []
    prev_top = None
    for page in range(first, last + 1):
        for line in page_lines(by_page[page], report):
            text = " ".join(w["text"] for w in line)
            top = line[0]["top"]
            m = re.match(r"^(GOVERN|MAP|MEASURE|MANAGE) (\d+\.\d+):", text)
            if m and line[0]["left"] < 60:
                cur = {"sub": f"{m.group(1)} {m.group(2)}", "heading": [text[m.end():].strip()], "words": [], "actors": []}
                tables.append(cur)
                state = "heading"
            elif text.startswith("Action ID Suggested Action"):
                assert state in ("heading", "table"), f"page {page}: table header outside a table"
                state = "table"
            elif ACTORS.match(text) and line[0]["left"] < 60 and state == "table":
                if not text.startswith("AI Actor Tasks:"):
                    report["actor lines labeled differently"].append(f"{cur['sub']}: {ACTORS.match(text).group(0)!r}")
                cur["actors"].append(text[ACTORS.match(text).end():].strip())
                state = "actors"
            elif state == "heading":
                cur["heading"].append(text)
            elif state == "table":
                cur["words"] += line
            elif state == "actors" and top - prev_top < ROW_GAP:
                cur["actors"].append(text)
            elif tables:  # before the first table, the lines are the section's introduction
                unread.append((page, text))
            prev_top = top
    return tables, unread, first, last


def table_rows(table, report):
    """Split a table's words into rows (by vertical gaps), each into id, action and risk tags."""
    ws = sorted(table["words"], key=lambda w: (w["page"], w["top"], w["left"]))
    clusters = []
    for w in ws:
        if clusters and clusters[-1][-1]["page"] == w["page"] and w["top"] - clusters[-1][-1]["top"] <= ROW_GAP:
            clusters[-1].append(w)
        else:
            clusters.append([w])
    rows = []
    for c in clusters:
        ids = [w for w in c if w["left"] < 60 and ACTION_ID.match(w["text"])]
        if not ids:
            assert rows and c[0]["page"] != rows[-1][-1]["page"], f"{table['sub']}: a row without an action id: {join(c)[:60]!r}"
            rows[-1] += c  # a row that continues on the next page
            report["rows continued across a page"] += 1
            continue
        assert len(ids) == 1, f"{table['sub']}: two ids in one row"
        rows.append(c)
    for c in rows:
        idw = next(w for w in c if w["left"] < 60 and ACTION_ID.match(w["text"]))
        m = ACTION_ID.match(idw["text"])
        aid = f"{m.group(1)}-{m.group(2)}.{m.group(3)}-{m.group(4)}"
        if aid != idw["text"]:
            report["misprinted ids"].append(f"{idw['text']} read as {aid}")
        stray = [w for w in c if w is not idw and w["left"] < 60]
        assert not stray, f"{aid}: words in the id column: {[w['text'] for w in stray]}"
        action = join([w for w in c if w is not idw and w["left"] < RISK_COLUMN])
        tags = [t.strip() for t in join([w for w in c if w["left"] >= RISK_COLUMN]).split(";") if t.strip()]
        yield aid, idw["text"], action, tags


def letters(s):
    return re.sub(r"[^0-9A-Za-z]", "", s)


def found_in(raw, text):
    """True if `text` is in `raw`; 'split' if it is there in two pieces (with a footnote
    mark, a page number or a footnote between them); False otherwise."""
    if text in raw:
        return True
    lo, hi = 0, len(text)
    while lo < hi:  # longest prefix present
        mid = (lo + hi + 1) // 2
        lo, hi = (mid, hi) if text[:mid] in raw else (lo, mid - 1)
    return "split" if lo >= 20 and len(text) - lo >= 5 and text[lo:] in raw else False


def main():
    report = collections.defaultdict(int)
    report["misprinted ids"] = []
    report["actor lines labeled differently"] = []
    all_words = list(words())
    framework = {r["subcategory_id"]: r["subcategory"] for r in csv.DictReader(open(FRAMEWORK, newline="", encoding="utf-8"))}

    risks = extract_risks(all_words, collections.defaultdict(int))  # its footnotes are counted with the tables' below
    assert len(risks) == EXPECTED_RISKS, f"{len(risks)} risks, expected {EXPECTED_RISKS}"
    names = {r[1]: r[0] for r in risks}

    tables, unread, first, last = extract_actions(all_words, report)
    assert not unread, f"lines on the table pages that were not read: {unread[:5]}"

    rows, variants, unknown = [], collections.Counter(), []
    for t in tables:
        assert t["sub"] in framework, f"{t['sub']} is not an AI RMF subcategory"
        heading = " ".join(t["heading"])
        if letters(heading) != letters(framework[t["sub"]]):
            same_words = letters(heading).lower() == letters(framework[t["sub"]]).lower()
            report["headings that differ from AI RMF 1.0 " + ("in capitals only" if same_words else "in wording")] += 1
        actors = " ".join(t["actors"])
        prefix = FUNCTIONS[t["sub"].split()[0]] + "-" + t["sub"].split()[1] + "-"
        n = 0
        for aid, printed, action, tags in table_rows(t, report):
            n += 1
            assert aid == f"{prefix}{n:03d}", f"{t['sub']}: expected {prefix}{n:03d}, found {aid}"
            assert action and tags, f"{aid}: empty action or no risk tag"
            ids = []
            for tag in tags:
                if tag in TAG_FIXES:
                    variants[tag] += 1
                for canonical in TAG_FIXES.get(tag, [tag]):
                    if canonical not in names:
                        unknown.append(f"{aid}: {tag!r}")
                        continue
                    ids.append(names[canonical])
            assert ids, f"{aid}: no tag resolves to one of the 12 risks"
            assert len(ids) == len(set(ids)), f"{aid}: a risk tagged twice"
            rows.append({"row": [aid, t["sub"], action, ";".join(ids), "; ".join(tags), actors], "printed": printed, "tags": tags})
        assert n, f"{t['sub']}: a table with no actions"
    assert len({r["row"][0] for r in rows}) == len(rows), "an action id appears twice"
    assert not unknown, f"risk tags that are not one of the 12 risks: {unknown}"

    # Cross-check against the second extraction, in the document's content order.
    raw = subprocess.run(["pdftotext", "-raw", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
    raw = letters(clean(raw))
    outcome = collections.Counter()
    for rid, name, definition in risks:
        outcome[found_in(raw, letters(name + definition))] += 1
    for r in rows:
        aid, sub, action = r["row"][:3]
        outcome[found_in(raw, letters(r["printed"] + action + "".join(r["tags"])))] += 1
    assert not outcome[False], f"{outcome[False]} texts are not in the second extraction"

    for path, header, data in (
        (RISKS_OUT, ["risk_id", "risk", "definition"], risks),
        (ACTIONS_OUT, ["action_id", "subcategory_id", "action", "risk_ids", "risk_tags", "ai_actor_tasks"], [r["row"] for r in rows]),
    ):
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(header)
            w.writerows(data)

    subs = collections.OrderedDict((r["row"][1], None) for r in rows)
    print(f"{len(risks)} risks and {len(rows)} suggested actions in {len(subs)} subcategories written (pages {first} to {last})")
    by_fn = collections.Counter(r["row"][0][:2] for r in rows)
    print("actions by function:", dict(by_fn))
    print(f"second extraction: {outcome[True]} texts found whole, {outcome['split']} found in two pieces, around a footnote mark or a page break")
    print("risk tags printed differently from the section 2 list:", dict(variants))
    for k, v in report.items():
        print(f"{k}: {v}")


# Risk tags as printed -> the risk names in the section 2 list, where they differ.
# The tags are kept as printed in the `risk_tags` column; `risk_ids` holds what they resolve to.
TAG_FIXES = {
    "Harmful Bias and Homogenization": ["Harmful Bias or Homogenization"],  # the list says "or"; section 2.6 and every tag say "and"
    "CBRN Information and Capability": ["CBRN Information or Capabilities"],
    "Human AI Configuration": ["Human-AI Configuration"],
    "Environmental": ["Environmental Impacts"],
    # a comma where the other tags have a semicolon
    "Human-AI Configuration, Dangerous, Violent, or Hateful Content": ["Human-AI Configuration", "Dangerous, Violent, or Hateful Content"],
    "Civil Rights violations": [],  # printed as a tag on GV-1.4-002; not one of the 12 risks
}

if __name__ == "__main__":
    main()
