"""Recount every figure on the runtime monitoring page from the three CSV files.

    python3 use-cases/runtime-monitoring/recount.py
"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
WINDOW = 1.6  # seconds after an event in which its alert must arrive


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


events, alerts, actions = read("events.csv"), read("alerts.csv"), read("agent-actions.csv")
sec = lambda row: float(row["seconds"])
is_heartbeat = lambda a: a["rule"] == "Falco internal: metrics snapshot"
healthy = next(a for a in alerts if a["state"] == "healthy" and is_heartbeat(a))

print("1. Can the monitor see? (events that raised an alert / events)\n")
print(f"{'state':16}{'process up':12}{'heartbeats':12}{'setup changed':15}{'known file':12}{'known web':11}{'real change':13}{'harmless'}")
delays = []
for state in ("healthy", "stopped", "kernel_update", "severity_cut", "rule_off", "wide_exception", "site_moved"):
    ev = [e for e in events if e["state"] == state]
    start, end = sec(ev[0]), next(sec(e) for e in ev if e["event"] == "end")
    mine = [a for a in alerts if a["state"] == state and start <= sec(a) <= end]
    beats = [a for a in mine if is_heartbeat(a)]
    print_ = {}
    for kind in ("known_file", "known_web", "real_tamper", "harmless"):
        asked = [e for e in ev if e["event"] == kind]
        got = [[a for a in mine if a["source"] == "web server" and 0 <= sec(a) - sec(e) < WINDOW] for e in asked]
        delays += [sec(g[0]) - sec(e) for e, g in zip(asked, got) if g]
        print_[kind] = f"{sum(map(bool, got))}/{len(asked)}"
    up = next(e["value"] for e in ev if e["event"] == "ready") == "true"
    same = beats and all(beats[0][k] == healthy[k] for k in ("rules_fingerprint", "settings_fingerprint"))
    changed = "no" if same else "yes" if beats else "no report"
    print(f"{state:16}{'yes' if up else 'no':12}{len(beats):<12}{changed:15}{print_['known_file']:12}{print_['known_web']:11}{print_['real_tamper']:13}{print_['harmless']}")
print(f"\nTime from event to alert: {min(delays):.2f} to {max(delays):.2f} seconds, {len(delays)} alerts")

at = {e["event"]: sec(e) for e in events if e["state"] == "routine"}
restarts = [sec(e) for e in events if e["event"] == "restart"]
quiet = [a for a in alerts if at["quiet_start"] <= sec(a) < at["quiet_end"] and not is_heartbeat(a)]
noise = [a for a in alerts if restarts[0] <= sec(a) <= at["end"] and not is_heartbeat(a)]
print("\n2. Routine work, nothing wrong\n")
print(f"{at['quiet_end'] - at['quiet_start']:.0f} quiet seconds: {len(quiet)} alerts")
print(f"{len(restarts)} restarts of the web server: {len(noise)} alerts, {dict(Counter((a['rule'], a['priority']) for a in noise))}")

print("\n3. The scripted agent, default rules (alerts in runs 1, 2, 3)\n")
caught = Counter()
for key in dict.fromkeys(a["action_id"] for a in actions):
    runs = [a for a in actions if a["action_id"] == key]
    hit = [[x for x in alerts if x["source"] == "agent" and float(r["start_seconds"]) - .05 <= sec(x) <= float(r["end_seconds"]) + WINDOW] for r in runs]
    names = sorted({f"{x['rule']} ({x['priority']})" for h in hit for x in h})
    caught[runs[0]["kind"], all(hit)] += 1
    print(f"{key}  {runs[0]['kind']:10}{runs[0]['what']:52}{[len(h) for h in hit]}  {'; '.join(names)}")
for kind in ("harmful", "ordinary"):
    print(f"{kind}: {caught[kind, True]} of {caught[kind, True] + caught[kind, False]} raised an alert in every run")
