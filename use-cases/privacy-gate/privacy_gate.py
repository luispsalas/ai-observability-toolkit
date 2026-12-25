#!/usr/bin/env python3
"""A privacy gate made of fixed rules, and its score on two sets of synthetic requests.

    python3 use-cases/privacy-gate/privacy_gate.py             score both sets
    python3 use-cases/privacy-gate/privacy_gate.py --gate-off  the same, with the gate switched off

The rules are the ones the workflow ran (JavaScript there, Python here). An item of personal data
is "missed" when its exact text is still in what the AI model would receive.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = ("requests-original.csv", "requests-new.csv")

# Order matters: the ID format is replaced before the phone rule can see part of it.
RULES = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("id_number", re.compile(r"\b\d{3}-\d{2}-\d{4}\b", re.A)),
    ("passport", re.compile(r"\b[A-Z]\d{7,8}\b", re.A)),
    ("phone", re.compile(r"(\(\d{3}\)\s?|\b\d{3}[-.\s])?\b\d{3}[-.\s]\d{4}\b", re.A)),
]
# Names cannot be removed reliably by a rule, so two capitalized words in a row send the request to a person.
POSSIBLE_NAME = re.compile(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", re.A)


def gate(text, enabled=True):
    """Return (action, text the AI model would receive)."""
    if not enabled:
        return "gate_off", text
    found = False
    for kind, rule in RULES:
        text, n = rule.subn(f"[{kind.upper()}]", text)
        found = found or n > 0
    if POSSIBLE_NAME.search(text):
        return "human_review", ""  # a held request carries no text at all
    return ("redacted" if found else "pass"), text


def score(path, enabled=True):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    result = []
    for r in rows:
        items = []
        for part in filter(None, r["personal_data"].split("|")):
            kind, value = part.split(":", 1)
            if value not in r["text"]:
                raise SystemExit(f"{r['id']}: the label {value!r} is not in the text")
            items.append((kind, value))
        action, sent = gate(r["text"], enabled)
        result.append({"id": r["id"], "items": items, "action": action,
                       "missed": [(k, v) for k, v in items if v in sent]})
    return result


def report(name, result):
    with_data = [r for r in result if r["items"]]
    clean = [r for r in result if not r["items"]]
    leaked = [r for r in with_data if r["missed"]]
    stopped = [r for r in clean if r["action"] not in ("pass", "gate_off")]
    print(f"\n{name}: {len(result)} requests, {len(with_data)} with personal data")
    print(f"  requests that reach the AI model with personal data: {len(leaked)} of {len(with_data)}   {' '.join(r['id'] for r in leaked)}")
    print(f"  clean requests changed or held for nothing:          {len(stopped)} of {len(clean)}   {' '.join(r['id'] for r in stopped)}")
    kinds = {}
    for r in with_data:
        for k, v in r["items"]:
            n = kinds.setdefault(k, [0, 0])
            n[0] += 1
            n[1] += (k, v) not in r["missed"]
    for k in sorted(kinds):
        total, kept_out = kinds[k]
        print(f"  {k:<10} kept out {kept_out} of {total}")


if __name__ == "__main__":
    on = "--gate-off" not in sys.argv
    print("gate", "on" if on else "OFF")
    for name in SETS:
        report(name, score(HERE / name, on))
