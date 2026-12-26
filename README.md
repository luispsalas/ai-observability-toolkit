<p>
  <img src="assets/banner.svg" alt="AI Observability Toolkit: What to measure in AI systems, and how to improve what can't be graded" width="760">
</p>

**Metrics and observability for AI systems, worked through real use cases: what to watch, how to read it, and what to do when no single score says whether the answer was right.**

> [!NOTE]
> **Work in progress.** 14 of 16 items are available today. The other 2 are listed below with their status, so you can see where the toolkit is going. Each available item stands on its own.

## At a glance

| | |
|---|---|
| **Goal** | Give teams that run AI systems a way to tell whether those systems are working, and to improve them when the answer is a judgment rather than a pass or fail. |
| **What it offers** | Assets for measuring and observing AI systems: reference data and framework crosswalks, data quality extended to generated output, methods for improving results that have no exact grade, and worked use cases on real systems, from privacy gates and AI search to agents. |
| **Governance** | Every framework or standard is quoted from its primary document and kept in the repository. Every judgment states its reason, and calls that could go either way are marked uncertain rather than settled. |
| **Measurement** | Every asset says what it was tested on and how many cases, and what that cannot show. Every check script is seen to catch a planted error, and to miss it when switched off, before it is trusted. |

## What's in the toolkit

Status: **available** · **next** (the next batch being built) · **planned**. Nothing marked next or planned exists yet.

### Reference

| Item | What it does | Status |
|---|---|---|
| [**Metric catalog data**](data/) | The toolkit's 83 metrics as one data file, each placed in an area of the AI system, tagged with the trustworthiness characteristic it gives evidence for, as defined by NIST (the US National Institute of Standards and Technology), and with how it is measured. Beside them, 12 evidence records: the logs, registers and documents a system has to keep, which are not metrics | **available** |
| [**NIST AI RMF crosswalk**](crosswalk/) | Maps the metrics to NIST's AI Risk Management Framework (AI RMF 1.0) and its four functions (Govern, Map, Measure, Manage) and shows where the framework asks for evidence no metric provides | **available** |
| [**NIST Generative AI Profile crosswalk**](crosswalk/nist-genai-profile-crosswalk.md) | Maps the metrics to the 212 actions NIST's Generative AI Profile (AI 600-1) suggests for twelve risks of generative systems, such as confabulation and harmful content, and shows which of those risks no metric speaks to | **available** |
| [**EU AI Act crosswalk**](crosswalk/eu-ai-act-crosswalk.md) | Maps the metrics, and the records a system has to keep, to the duties of the European Union's AI Act as amended in 2026, by role (provider or deployer) and risk tier, quoting each provision from the official text. It records when each duty applies, and shows which duties call for a metric the toolkit does not have yet. A [second page](crosswalk/eu-code-and-gdpr-crosswalk.md) links two codes of practice, on general-purpose AI models and on marking AI-generated content, and the data protection law (GDPR) | **available** |
| [**ISO/IEC standards**](crosswalk/iso-iec-standards.md) | Links the metrics and records to the clauses of ISO/IEC 42001, the standard for AI management systems, by heading only, because the standard is sold and was not read. It also says where the ISO/IEC quality models for AI and data stand, and why they are not mapped yet | **available** |
| [**Data quality dimensions for AI**](data-quality/) | Starts from the six classic dimensions (accuracy, completeness, uniqueness, consistency, timeliness, validity), shows what each becomes when the system's output is generated and which metrics give evidence for it, and adds the one AI needs: whether the data represents the people the system is used on | **available** |
| [**Data trust score and Trust Tiers**](data-quality/trust-tiers.md) | A design for deciding every day whether a dataset is fit to feed reporting and AI: a score from five signals, tiers with hard conditions, an agreed time to fix each kind of problem, a daily exception view and a leadership risk-indicator view, with a [worked example on synthetic data](data-quality/example/). Not yet run on real data | **available** (design) |
| [**Governance metrics for a data catalog**](data-quality/governance-metrics/) | Eight metrics that show how well a data catalog is governed, each with its formula and its trap, and a [page with a calculator](https://luispsalas.github.io/ai-observability-toolkit/data-quality/governance-metrics/) that turns them into one readiness tier per table. Worked on synthetic data, with the snapshots and the script to run it again | **available** |
| [**Metrics and business goals**](business-goals/) | Starts from the questions the people who fund a system ask, links each to the metrics that answer it, and turns them into a scorecard with an owner, a target and a review cadence per metric, with a labeled fictional example | **available** |
| [**Improving what can't be graded**](improving/) | How to make an AI system better when its output has no exact score, using the way a professional editor improves a book as the model: mark what is wrong, fix the biggest problem, compare versions blind. With the evidence, an invented worked example and a [comparison tool](https://luispsalas.github.io/ai-observability-toolkit/improving/) that runs in the browser | **available** |

### Use cases

| Item | What it does | Status |
|---|---|---|
| [**Privacy gate**](use-cases/privacy-gate/) | Fixed rules or an AI model as the check that keeps personal data out of a workflow: what each can prove to an auditor. The rules are scored on the requests they were written for and on new ones, with the code and both sets of requests to run it again | **available** |
| [**AI-driven search**](use-cases/ai-search/) | When a search system writes the answer itself, a click says little about whether the answer was good. How to rate whether people got what they came for, with the evidence, an invented worked example and the reasons cheaper measures fall short | **available** |
| [**Prompt evaluation**](use-cases/prompt-evaluation/) | Did the prompt change help? Three real changes from the [Prompt Portfolio](https://github.com/luispsalas/prompt-portfolio), read for what one score left out: new cases, false alarms, and errors that go in opposite directions. With all 1,135 answers and a script to count them again | **available** |
| Retrieval pipeline | Retrieval quality and run logs for a local document question-answering pipeline, tested end to end | planned |
| [**Runtime monitoring**](use-cases/runtime-monitoring/) | When a monitor reports nothing, is the system safe or has the monitor stopped seeing? A security monitor broken in six ways, which checks noticed, and what its default rules catch of a scripted agent. With every alert and a script to count them again | **available** |
| Agent observability | What to record when an AI agent acts on its own, and how to review it afterwards | planned |

## What this does not do (read first)

- **It is not a compliance checklist, and it is not legal advice.** The crosswalks show where metrics can supply evidence. Metrics reach 31 of the NIST framework's 72 subcategories and 64 of the Generative AI Profile's 212 suggested actions, and meeting either takes policies, roles and documentation as well. The EU AI Act crosswalk links items to 44 provisions of the Act and gives no verdict on whether any system complies. The ISO/IEC 42001 links rest on clause headings, not on the text of the standard.
- **The use cases are small.** Most run on a lab built for this purpose, not on a production system, and each will say so with its sample size.
- **The metrics were checked against research and tools as of October to December 2026.** All 83 have an audit result with its sources ([`data/metric-audit.csv`](data/metric-audit.csv)). Tools in this area change quickly, so each row's date matters. The ISO/IEC quality models for AI systems and data are not mapped yet.

## Why it matters

Traditional data quality and software testing assume that the same input gives the same output, so a check either passes or fails. Many AI systems break that assumption. A rule can be read, signed off and proven on a test set, while an AI judgment may answer differently tomorrow and cannot hand an auditor a list of what it will catch. Teams still need to know whether these systems work and how to make them better. This toolkit collects the metrics, the methods and the worked cases for doing that, starting with what can be shown on real systems.

## Quick start

```bash
python3 tools/test_check_data.py
```

This proves the checker works: each of its 35 rules must catch a planted error, and miss it when switched off. It should end with `ALL PASSED`. Then check the data and the crosswalks:

```bash
python3 tools/check_data.py
```

Python 3, standard library only. The data is plain CSV, so it opens in any spreadsheet. Re-extracting the NIST texts from their PDFs (`tools/extract_nist_rmf.py`, `tools/extract_nist_genai_profile.py`) also needs `pdftotext`.

## Repository map

```
data/       metrics.csv (83 metrics), evidence-records.csv (12 records), areas.csv (6 areas), business-questions.csv (19 questions), metric-audit.csv, nist-ai-rmf.csv (72 subcategories),
            nist-genai-profile-risks.csv (12 risks), nist-genai-profile-actions.csv (212 suggested actions), eu-ai-act-application-dates.csv,
            iso-42001-clauses.csv (70 clause headings)
business-goals/  questions to metrics to scorecard: a README, the generated scorecard template and the Atlas example
data-quality/  data quality dimensions for AI, the Trust Tiers design and its synthetic worked example, and governance metrics for a data catalog (a web page, its script and five snapshots)
improving/  how to improve output that has no exact score: the method and its evidence (README), and a blind comparison tool (a web page)
crosswalk/  the NIST AI RMF crosswalk (README), the NIST Generative AI Profile crosswalk, the EU AI Act crosswalk and the ISO/IEC standards page: for each, one CSV of links and a page with findings; plus the links from evidence records to the NIST framework
sources/    the NIST AI RMF 1.0, its Playbook, the Generative AI Profile and the EU AI Act with its 2026 amendment, with citations and how their text was checked, and the registry of every source cited
use-cases/  privacy-gate: the page, the gate's code and two sets of synthetic requests; ai-search: the page, with an invented worked example; prompt-evaluation: the page, 1,135 answers and the script that counts them
tools/      check_data.py (35 rules) and its tests, the two NIST extractors, the summary and scorecard generators, the Trust Tiers example generator, the comparison tool's tests (needs Node.js)
assets/     the banner
```

## How it was built

Written in plain Markdown, with data in CSV. AI-assisted: an AI coding agent drafts from briefs I write, and I review and edit the result. For the crosswalks, the agent extracted the NIST and EU texts, proposed every link with its reason, and wrote the checks. I review every link before it is published.

## Companion projects

This toolkit covers what to measure in an AI system, what to record about it, and how to read the results. Three other projects cover what it leaves out:

- [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/) explains what the terms mean and why they matter. Definitions here are kept to a line.
- [AI Enablement Toolkit](https://github.com/luispsalas/ai-enablement-toolkit) has guides and templates for the people side: adoption, training, who decides, and what to do when something goes wrong.
- [Autonomous AI Casebook](https://github.com/luispsalas/autonomous-ai-casebook) reconstructs real security incidents where an AI system acted on its own.

## Related concepts

From the [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/) wiki: [Observability](https://luispsalas.github.io/applied-ai-concepts/concepts/observability.html) · [Evaluation](https://luispsalas.github.io/applied-ai-concepts/concepts/evaluation.html) · [Determinism vs Probabilism](https://luispsalas.github.io/applied-ai-concepts/concepts/determinism-vs-probabilism.html) · [Data Quality](https://luispsalas.github.io/applied-ai-concepts/concepts/data-quality.html) · [LLM-as-Judge](https://luispsalas.github.io/applied-ai-concepts/concepts/llm-as-judge.html) · [Model/Data Drift](https://luispsalas.github.io/applied-ai-concepts/concepts/model-data-drift.html)

## License

Code (`tools/` and the scripts in `use-cases/`): [MIT](LICENSE). Documents, data and examples: [CC BY 4.0](LICENSE-docs). © 2026 Luis P. Salas.
