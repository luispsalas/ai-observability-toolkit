# Governance metrics for a data catalog

Eight metrics that show how well a data catalog is governed, each with its formula and its trap, and a calculator that turns them into one readiness tier per table.

**Open the page:** [luispsalas.github.io/ai-observability-toolkit/data-quality/governance-metrics](https://luispsalas.github.io/ai-observability-toolkit/data-quality/governance-metrics/)

The examples come from a demonstration platform with synthetic data. The score is the author's own design, adapted from the toolkit's [Trust Tiers](../trust-tiers.md), and it has not been tested on real incidents. The page lists its limits first.

## Files

| File | What it holds |
|---|---|
| [`index.html`](index.html) | The page and its calculator. It loads nothing from other sites |
| [`readiness.py`](readiness.py) | The scoring rules. Needs only Python 3 |
| [`designed-constraints.csv`](designed-constraints.csv) | The 11 database constraints the platform is meant to have |
| [`snapshots/`](snapshots/) | The state of the catalog at five moments, one file per kind of evidence |

Run it from the root of the repository:

```bash
python3 data-quality/governance-metrics/readiness.py
```

## The snapshots

All five were taken on December 7, 2026. The faults are cumulative and were planted on purpose.

| Snapshot | Fault in place | What changes |
|---|---|---|
| t0 | None | Every table is Tier 1 |
| t1 | A column description removed | `gold.customer_segment_profile` drops to Tier 2 (97.9) |
| t2 | Also a classification label removed | `silver.customers` drops to Tier 3 (99.1) |
| t3 | Also a constraint dropped | `gold.revenue_by_region_month` drops to Tier 3 (85.0) |
| t4 | All three reversed | The same results as t0 |

- The person who owns `governance.audit_log` is written as `individual user`, and the identity that ran the checks as `[run identity]`.
- The check results for t2 and t3 are identical. That is expected, because those checks cannot see constraints, but the files alone do not prove the checks were run again for t3.
- Check A2 fails in every snapshot. It was not planted: the platform has a schema that is not in its design.
