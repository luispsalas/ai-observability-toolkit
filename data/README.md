# Metric catalog data

89 AI metrics in one CSV file, each placed in one area of an AI system and tagged with the trustworthiness characteristic it gives evidence for, and 13 evidence records in a second file. Every other item in the toolkit refers to a metric by its `id`, so this file is the shared vocabulary. To read the metrics, open [the catalog page](catalog.md).

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Files](#files) · [How the metrics are organized](#how-the-metrics-are-organized) · [Columns of `metrics.csv`](#columns-of-metricscsv) · [Evidence records](#evidence-records) · [Checking the data](#checking-the-data)

## What this does not do (read first)

- **The audit reflects research and tools as of its date.** The metrics' structure, formulas, targets and wording were reviewed in October 2026, and each was then checked against current research and tools between October and December 2026. [`metric-audit.csv`](metric-audit.csv) records the result, sources and date for all 89 (plus M14, which was merged into [M07](catalog.md#m07) and retired). Tools in this area change quickly, so read each row's date. Beyond the AI Risk Management Framework (AI RMF 1.0) and the Generative AI Profile of the US National Institute of Standards and Technology (NIST), and the EU AI Act, alignment with other standards is still planned.
- **Healthy targets are rules of thumb.** They suit a typical deployment and need to be set again for each system. Where no general number makes sense, the target says "Set per system" and gives the rule for setting it.
- **39 of the 89 metrics rest on a judgment.** Their formulas count things ("supported claims ÷ total claims"), but deciding what counts is done by an AI judge or a human rater. The `measurement_method` column says which, so read those scores as judgments with their own error. Rater agreement ([M81](catalog.md#m81)) is how to find out how large that error may be.
- **The `toolkit_use_cases` column is mostly empty.** It fills in as the use cases are written. The [privacy gate](../use-cases/privacy-gate/) uses [M27](catalog.md#m27) and [M28](catalog.md#m28), [AI-driven search](../use-cases/ai-search/) uses [M08](catalog.md#m08), [M10](catalog.md#m10), [M38](catalog.md#m38), [M43](catalog.md#m43) and [M44](catalog.md#m44), [prompt evaluation](../use-cases/prompt-evaluation/) uses [M12](catalog.md#m12), [M13](catalog.md#m13), [M60](catalog.md#m60), [M61](catalog.md#m61) and [M68](catalog.md#m68), and [runtime monitoring](../use-cases/runtime-monitoring/) uses [M35](catalog.md#m35), [M60](catalog.md#m60), [M61](catalog.md#m61) and [M73](catalog.md#m73).

## Files

| File | Holds |
|---|---|
| `metrics.csv` | One row per metric, 17 columns (below) |
| [`catalog.md`](catalog.md) | The metrics as a page to read, with a card for each. Generated from `metrics.csv` by `tools/build_catalog.py` |
| `areas.csv` | The 6 areas in display order, with a description of each and whether it is a known gap |
| `metric-audit.csv` | The audit result for each metric: `pending`, `assessed` (with its outcome: keep, revise, split, merge or retire) or `proposed` (a split, merge or retirement awaiting a decision), with the reason, the sources (ids in [`../sources/sources.csv`](../sources/sources.csv)) and the date |
| `evidence-records.csv` | The 13 evidence records: logs, registers and documents that must exist and be kept current ([below](#evidence-records)). Their links to the NIST AI RMF are in [`../crosswalk/evidence-records-crosswalk.csv`](../crosswalk/evidence-records-crosswalk.csv) |
| `business-questions.csv` | 21 questions, each under a business goal and with the metrics that answer it. Used by [Metrics and business goals](../business-goals/) |
| `nist-ai-rmf.csv` | The 19 categories and 72 subcategories of the NIST AI RMF 1.0, verbatim, extracted from [the PDF](../sources/) by `tools/extract_nist_rmf.py`. Used by the [crosswalk](../crosswalk/). |
| `nist-genai-profile-risks.csv` | The 12 risks of NIST's Generative AI Profile (AI 600-1) with their definitions, verbatim, each given an id (`R01` to `R12`) in the document's order |
| `eu-ai-act-application-dates.csv` | When each part of the EU AI Act applies, one row per date, each quoting the words of Article 113 that set it. The [EU AI Act crosswalk](../crosswalk/eu-ai-act-crosswalk.md) derives every link's date from it |
| `iso-42001-clauses.csv` | The numbers and headings of 70 clauses of ISO/IEC 42001:2023, with the source of each heading and the NIST AI RMF subcategories a public crosswalk ties it to. Headings only: the standard is sold, and none of its text is here. Used by the [ISO/IEC standards page](../crosswalk/iso-iec-standards.md) |
| `nist-genai-profile-actions.csv` | The Profile's 212 suggested actions, verbatim, each with NIST's action id, its AI RMF subcategory, its risk tags as printed (`risk_tags`) and resolved to risk ids (`risk_ids`), and the AI actor tasks listed for its subcategory. Extracted from [the PDF](../sources/) by `tools/extract_nist_genai_profile.py`. Used by the [Generative AI Profile crosswalk](../crosswalk/nist-genai-profile-crosswalk.md). |

## How the metrics are organized

Each metric sits in **one area**, chosen by the part of the AI system it measures. Five of the six areas take their names from the Organisation for Economic Co-operation and Development's [OECD Framework for the Classification of AI Systems](https://www.oecd.org/en/publications/oecd-framework-for-the-classification-of-ai-systems_cb6d9eca-en.html) (2022), which the NIST AI RMF adapts for its view of the AI lifecycle. The sixth covers the running service, which those frameworks do not separate out.

| Area | What it covers | Metrics |
|---|---|---|
| Data & Input | Source and training data, retrieved context, agent memory, incoming prompts and attacks that arrive through any of them, and whether deleted data is really gone | 21 |
| AI Model | Properties of the model itself: robustness, explainability, drift in its predictions, whether its stated confidence can be trusted, and how it copes with long input and with users who object | 6 |
| Task & Output | The quality and safety of outputs, the success of the actions the system takes, and how far the people or models that score it agree, and how far a test score holds beyond the test | 30 |
| Application Context | Whether human review takes place, how often people override or over-rely on the system, records of decisions, whether governance reviews, training, incident reports and recommended fixes happen as they should, appeals, adoption, satisfaction and business results | 13 |
| People & Planet | Effects on people, society and the environment, such as fairness and environmental impact | 5 (four on fairness, one on energy use) |
| Runtime Operations | Latency, availability, errors, detection and repair time, capacity and cost of the running service, whether its alerts and its stop work, and how much its monitoring sees and whether it can be switched off | 14 |

Each metric also carries a **`characteristic`**: the trustworthiness characteristic of the [NIST AI RMF](../sources/) (§3) it gives evidence for. The values are `valid_reliable`, `safe`, `secure_resilient`, `accountable_transparent`, `explainable_interpretable`, `privacy_enhanced` and `fair`, plus `environmental` (NIST's MEASURE 2.12) and `none` for metrics, such as cost or adoption, that bear on none of them. Four metrics are tagged `fair` ([M47](catalog.md#m47) to [M50](catalog.md#m50), added in November 2026). One is tagged `environmental`: energy per request ([M59](catalog.md#m59), added in December 2026).

And each carries a **`measurement_method`**, how the number is actually produced, one or more of:

| Value | Meaning | Metrics |
|---|---|---|
| `deterministic` | Counted or computed by fixed code from logs or data | 57 |
| `human_rating` | Rated by people, or scored against labels people made | 32 |
| `llm_judge` | Rated by an AI model following a rubric | 25 |
| `model_score` | Produced by a specialized model, such as an embedding or a toxicity classifier | 7 |
| `statistical` | A statistical test or divergence measure, or agreement between raters | 6 |

Counts add up to more than 89 because a metric can use more than one method.

## Columns of `metrics.csv`

| Column | Meaning |
|---|---|
| `id` | Permanent identifier (`M01`, `M02`, …). A merged or retired metric leaves this file but keeps its row in `metric-audit.csv`, and its id is never reused, so a reference to an id never changes meaning. |
| `name` | Metric name |
| `area` | One of the 6 areas in `areas.csv` |
| `goal` | Technical Quality, Governance & Risk, or Business Value |
| `tier` | Foundational, Intermediate or Advanced: how mature a team needs to be before the metric is worth running |
| `characteristic` | The NIST trustworthiness characteristic it gives evidence for, or `none` (semicolon-separated if more than one) |
| `measurement_method` | How the number is produced (values above, semicolon-separated if more than one) |
| `description` | What the metric tells you |
| `calculation` | How to compute it |
| `example` | A worked value |
| `applications` | Kinds of system where the metric is commonly used |
| `when_to_implement` | The point in a project where it starts to pay off |
| `healthy_target` | A typical target, or the rule for setting one per system |
| `pitfalls` | How the metric misleads when read on its own |
| `tools` | Tools that compute or track it, comma-separated |
| `prerequisites` | What has to exist before it can be measured |
| `toolkit_use_cases` | Which of this toolkit's use cases use it, semicolon-separated (empty where none does yet) |

`applications` and `toolkit_use_cases` answer different questions. The first says where a metric is generally useful, and the second says where this toolkit shows it at work.

## Evidence records

Some of what a team has to keep about an AI system is not a metric. A log of which system prompt was active, or a register of the laws that apply to each system, has no formula and no healthy target: it either exists and is current, or it does not. Forcing such things into a metric card produces a card with empty fields. So they have their own short file, `evidence-records.csv`.

The rule for telling the two apart: anything that yields a number takes the metric card, whether it measures the system (a refusal rate) or a governance activity (the share of reviews held on time). Anything that must exist and be kept is an evidence record. Several metrics are computed from a record, and the file says which.

| Column | Meaning |
|---|---|
| `id` | Permanent identifier (`E01`, `E02`, …), never reused |
| `name` | Name of the record |
| `holds` | What it records |
| `kept_by` | Who is usually responsible for keeping it |
| `retention_and_freshness` | How long it is kept and what keeps it current |
| `feeds_metrics` | The metrics computed from it, semicolon-separated (may be empty) |

Each record is linked to the NIST AI RMF subcategories it gives evidence for in [`../crosswalk/evidence-records-crosswalk.csv`](../crosswalk/evidence-records-crosswalk.csv), and every link quotes the NIST passage it rests on. The [crosswalk](../crosswalk/) lists them in its last summary table. Records are also linked to the duties of the EU AI Act, in the same file as the metrics: [`../crosswalk/eu-ai-act-crosswalk.csv`](../crosswalk/eu-ai-act-crosswalk.csv).

Two limits. The `kept_by` and `retention_and_freshness` cells are this toolkit's suggestions, not taken from a standard, and apart from one taken from the EU AI Act no retention period is given, because that depends on the law and policy that apply to you. And thirteen records are not the full list. E01 to E05, E11 and E12 came from the governance signals of the [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/notes/governance-and-observability.html) wiki, and E06 to E10 from duties in the EU AI Act that ask for a document or register. E13 closes a gap found while mapping ISO/IEC 42001. A template that covers most of it, with an example, is in the [AI Enablement Toolkit](https://github.com/luispsalas/ai-enablement-toolkit/blob/main/governance/risk-record.md). The one retention period stated, 10 years for technical documentation, is the Act's.

## Checking the data

```bash
python3 tools/test_check_data.py
python3 tools/check_data.py
```

The first command proves the checker works. Each of its 36 rules must catch a planted error and miss it when switched off, and the run ends with `ALL PASSED`. The second checks the data and the crosswalks, including that every area and method is one of the allowed values, that an area is empty only when marked as a known gap, that a metric's characteristic agrees with its primary links in the crosswalk, that a primary link to the Generative AI Profile resting on wording alone is marked uncertain, that every audit result cites registered sources, that every evidence record names real metrics and quotes NIST word for word, and that every EU AI Act link quotes the Act word for word, inside the article it names, with the date Article 113 gives that article. Links to the Code of Practice and the GDPR are checked the same way, against the section they name. Run both after any edit.
