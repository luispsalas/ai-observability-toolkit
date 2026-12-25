#!/usr/bin/env python3
"""Score every table in the five snapshots: a number from 0 to 100, a tier and a reason.

Run it from anywhere: python3 readiness.py        all five snapshots
                      python3 readiness.py t2     one of them

The rules are explained on the page (index.html). The calculator there uses the same rules.
"""
import csv, math, sys
from pathlib import Path

HERE = Path(__file__).parent
WEIGHTS = {"quality": 45, "classification": 15, "definitions": 15, "ownership": 15, "lineage": 10}
GATES = ("A1", "C0")   # checks that prove the run could see; if one fails, nothing is scored
SUITE_CHECKS = {       # the tables people read, and the suite checks that test each one
    "silver.customers": ["D1"], "silver.orders": ["D2"],
    "gold.revenue_by_region_month": ["D3"], "gold.customer_segment_profile": ["D4"],
    "gold.customer_profile_anonymized": ["D5", "D6"]}
GROUP_SIZE_CHECK = {"gold.revenue_by_region_month": "D3", "gold.customer_segment_profile": "D4",
                    "gold.customer_profile_anonymized": "D5"}


def grade(checks_total, checks_failing, columns, unclassified, undescribed, owned, lineage, margin=None):
    """The rules, on plain counts. Returns (score, tier, reason)."""
    if checks_total == 0:
        return None, "Unrated", "no quality check covers it"
    value = {"quality": (checks_total - checks_failing) / checks_total,
             "classification": (columns - unclassified) / columns,
             "definitions": (columns - undescribed) / columns,
             "ownership": int(owned), "lineage": int(lineage)}
    total = sum(WEIGHTS[k] * v for k, v in value.items())
    score = math.floor(total * 10 + 0.5) / 10   # halves round up, as in the page's calculator

    blocking, short = [], []
    if checks_failing: blocking.append(f"{checks_failing} of {checks_total} checks failing")
    if not owned: blocking.append("no group owner")
    if unclassified: blocking.append("columns without a label")
    if undescribed: short.append("columns without a description")
    if not lineage: short.append("no lineage recorded")

    if blocking or score < 70:
        tier, why = "Tier 3", blocking or [f"score {score} below 70"]
    elif short or score < 90:
        tier, why = "Tier 2", short or [f"score {score} below 90"]
    else:
        tier, why = "Tier 1", ["every condition met"]
    if margin == 0: why = why + ["watch: smallest group is exactly at the limit"]
    return score, tier, "; ".join(why)


def read(name, snapshot):
    with open(HERE / "snapshots" / f"{name}.csv", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["snapshot"] == snapshot]


def by_table(rows):
    return {f"{r['table_schema']}.{r['table_name']}": r for r in rows}


def counts(snapshot):
    """What grade() needs for each table, or None if the run could not see what it checks."""
    suite = {r["id"]: r for r in read("checks", snapshot)}
    if any(suite.get(g, {}).get("status") != "PASS" for g in GATES):
        return None
    columns, owners, lineage = (by_table(read(n, snapshot)) for n in ("columns", "owners", "lineage"))
    found = {(r["table"], r["constraint"]): r["expression"] for r in read("constraints", snapshot)}
    with open(HERE / "designed-constraints.csv", encoding="utf-8") as f:
        designed = list(csv.DictReader(f))

    result = {}
    for table, ids in SUITE_CHECKS.items():
        passed = [suite.get(i, {}).get("status") == "PASS" for i in ids]
        # A missing or weakened constraint is a failing check, never a smaller total.
        passed += [found.get((table, d["constraint"])) == d["expression"] for d in designed if d["table"] == table]
        c, check = columns[table], GROUP_SIZE_CHECK.get(table)
        total = int(c["columns_total"])
        result[table] = dict(
            checks_total=len(passed), checks_failing=passed.count(False), columns=total,
            unclassified=total - int(c["columns_classified"]), undescribed=total - int(c["columns_described"]),
            owned=owners[table]["owner_ok"] == "1", lineage=lineage[table]["lineage_known"] == "1",
            margin=int(suite[check]["actual"]) - 5 if check else None)
    return result


if __name__ == "__main__":
    for snap in sys.argv[1:] or ["t0", "t1", "t2", "t3", "t4"]:
        tables = counts(snap)
        print(f"\n{snap}")
        if tables is None:
            print("  Unrated: the run could not see what it checks, so nothing is scored.")
            continue
        for table, c in tables.items():
            score, tier, reason = grade(**c)
            print(f"  {table:<34}{score!s:>6}  {tier}  {reason}")
