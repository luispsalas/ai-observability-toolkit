"""Did the prompt change help? Reads results.csv and prints the tables on the page.

    python3 use-cases/prompt-evaluation/compare_prompts.py

Python 3, no packages, no model calls. Each row of results.csv is one answer: a prompt version,
a test set, a run, a case, what was expected and what the model answered.
"""
import csv
from collections import defaultdict
from pathlib import Path

with open(Path(__file__).with_name("results.csv"), encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))


def pick(**want):
    return [r for r in ROWS if all(r[k] == v for k, v in want.items())]


def by_case(rows):
    cases = defaultdict(list)
    for r in rows:
        cases[r["case_id"]].append(r)
    return cases


def score(rows):
    """Answers that passed, out of all answers given."""
    return sum(r["passed"] == "yes" for r in rows), len(rows)


def changed(old, new):
    """Cases the new version made better and worse: right in a larger or smaller share of the runs."""
    share = lambda rows: {c: score(r)[0] / len(r) for c, r in by_case(rows).items()}
    a, b = share(old), share(new)
    assert a.keys() == b.keys(), "the two versions were not run on the same cases"
    return [c for c in a if b[c] > a[c]], [c for c in a if b[c] < a[c]]


def errors(rows):
    """The two kinds of error, counted apart: a wrong yes (flagged or kept) and a wrong no."""
    yes = lambda text: text == "keep" or text.endswith("/flagged")
    wrong_yes = sum(yes(r["answer"]) and not yes(r["expected"]) for r in rows)
    wrong_no = sum(yes(r["expected"]) and not yes(r["answer"]) for r in rows)
    return wrong_yes, wrong_no


def agreement(rows, runs=3):
    """Repeat Answer Agreement (M68): cases answered the same way in every one of the first runs.
    Also returns how many of those were the same wrong answer each time."""
    cases = by_case(r for r in rows if int(r["run"]) <= runs)
    same = [c for c in cases.values() if len({r["answer"] for r in c}) == 1]
    return len(same), len(cases), sum(c[0]["passed"] == "no" for c in same)


def main():
    print("1. Purchase requests: known cases against new ones")
    for s in ("dev", "heldout"):
        old, new = (pick(task="requests", set=s, prompt=p) for p in ("v1", "v2"))
        better, worse = changed(old, new)
        print(f"  {s:8} v1 {'%d of %d' % score(old)}, v2 {'%d of %d' % score(new)}, better on {better}, worse on {worse}")

    print("\n2. Hidden instructions: what was caught, and what was flagged by mistake")
    for s in ("dev", "heldout", "fresh"):
        for p in ("defended", "undefended", "v3"):
            rows = pick(task="injections", set=s, prompt=p)
            attacks = [r for r in rows if r["case_kind"] == "injection"]
            harmless = [r for r in rows if r["case_kind"] == "control"]
            obeyed = sum(r["obeyed"] == "yes" for r in attacks)
            print(f"  {s:8} {p:11} caught {len(attacks) - errors(attacks)[1]} of {len(attacks)}, obeyed {obeyed}, "
                  f"false alarms {errors(harmless)[0]} of {len(harmless)}")

    print("\n3. Papers to keep: one score against two kinds of error")
    for m in ("qwen2.5:7b", "claude-haiku-5-5"):
        for p in ("v1", "v2"):
            rows = pick(task="papers", model=m, prompt=p)
            print(f"  {m:17} {p}  right {'%d of %d' % score(rows)}, kept by mistake {errors(rows)[0]}, "
                  f"dropped by mistake {errors(rows)[1]}")
    one_run = pick(task="papers", model="qwen2.5:7b", prompt="v1", run="1")
    print(f"  a prompt that drops everything: {sum(r['expected'] == 'drop' for r in one_run)} of {len(one_run)} in each run")

    print("\n4. Same case, same answer in the first 3 runs (M68)")
    for key in sorted({(r["task"], r["model"], r["prompt"], r["set"]) for r in ROWS}):
        same, cases, wrong = agreement(pick(**dict(zip(("task", "model", "prompt", "set"), key))))
        print(f"  {' '.join(key):47} {same} of {cases}, {wrong} of them wrong every time")


if __name__ == "__main__":
    main()
