<p>
  <img src="assets/banner.svg" alt="AI Observability Toolkit: What to measure in AI systems, and how to improve what can't be graded" width="760">
</p>

**Metrics and observability for AI systems, with worked use cases: what to watch, how to read it, and what to do when no single score says whether the answer was right.**

| Choose what to measure | See how it works |
|---|---|
| **[Start from a question →](business-goals/)**<br>21 questions people ask about an AI system, each with the metrics that answer it. | **[Quiet, or blind? →](use-cases/runtime-monitoring/)**<br>A security monitor broken in six ways, and which checks noticed. |
| **[Browse the metrics →](data/catalog.md)**<br>89 metrics by area, each with its formula, its target and how it misleads. | **[Improve what can't be graded →](improving/)**<br>What to do when no score says which answer is better. |

> [!IMPORTANT]
> **Nothing here certifies a system or gives legal advice,** and the tests are small. [What this does not do →](#what-this-does-not-do)

## What's in the toolkit

15 of 17 items are available today. The other 2 are marked *planned* and do not exist yet. Each item stands on its own.

### Metrics and methods

| Item | What it does |
|---|---|
| [**Metric catalog**](data/) | The 89 metrics as a [page to read](data/catalog.md) and a data file, plus 13 records a system has to keep, such as logs and registers |
| [**Metrics and business goals**](business-goals/) | Goes from the questions people ask to a scorecard with an owner, a target and a review date for each metric |
| [**What does this score prove?**](score-evidence/) | Five questions to ask before relying on a benchmark or test result, and what a forecast made before release is worth |
| [**Improving what can't be graded**](improving/) | A method taken from book editing, with a [comparison tool](https://luispsalas.github.io/ai-observability-toolkit/improving/) that runs in the browser |

### Data quality

| Item | What it does |
|---|---|
| [**Data quality dimensions for AI**](data-quality/) | What accuracy, completeness and the other classic dimensions become when the output is generated |
| [**Data trust score and Trust Tiers**](data-quality/trust-tiers.md) | A design for deciding every day whether a dataset can feed reports and AI, with an [example on synthetic data](data-quality/example/) |
| [**Governance metrics for a data catalog**](data-quality/governance-metrics/) | Eight metrics for how well a data catalog is governed, with a [calculator](https://luispsalas.github.io/ai-observability-toolkit/data-quality/governance-metrics/), worked on synthetic data |

### Frameworks, laws and standards

Each page links the metrics to one text, and shows what that text asks for that no metric provides.

| Item | What it does |
|---|---|
| [**NIST AI RMF crosswalk**](crosswalk/) | The AI Risk Management Framework of the US National Institute of Standards and Technology (NIST) |
| [**NIST Generative AI Profile crosswalk**](crosswalk/nist-genai-profile-crosswalk.md) | The 212 actions NIST suggests for twelve risks of generative AI |
| [**EU AI Act crosswalk**](crosswalk/eu-ai-act-crosswalk.md) | The duties in the Act, by role and date, with a [second page](crosswalk/eu-code-and-gdpr-crosswalk.md) for two codes of practice and the data protection law (GDPR) |
| [**ISO/IEC standards**](crosswalk/iso-iec-standards.md) | The clauses of ISO/IEC 42001, by heading only, because the standard is sold and was not read |

### Use cases

| Item | What it does |
|---|---|
| [**Privacy gate**](use-cases/privacy-gate/) | Fixed rules or an AI model to keep personal data out of a workflow, and what each can prove |
| [**AI-driven search**](use-cases/ai-search/) | What to measure when the system writes the answer and nobody clicks, with an invented example |
| [**Prompt evaluation**](use-cases/prompt-evaluation/) | Three real prompt changes, and what a single score hid in each |
| [**Runtime monitoring**](use-cases/runtime-monitoring/) | Whether a silent monitor means that all is well or that it has stopped seeing |
| Retrieval pipeline *(planned)* | Retrieval quality and run logs for a system that answers questions from local documents |
| Agent observability *(planned)* | What to record when an AI agent acts on its own, and how to review it afterwards |

## Why it matters

Traditional data quality and software testing assume that the same input gives the same output, so a check either passes or fails. Many AI systems break that assumption. A rule can be read, signed off and proven on a test set, while an AI judgment may answer differently tomorrow and cannot hand an auditor a list of what it will catch. Teams still need to know whether these systems work and how to make them better. This toolkit collects the metrics, the methods and the worked cases for doing that.

## What this does not do

- **It is not a compliance checklist, and it is not legal advice.** The crosswalks show where metrics can supply evidence. Metrics reach 31 of the NIST framework's 72 subcategories and 64 of the Generative AI Profile's 212 suggested actions, and meeting either takes policies, roles and documentation as well. The EU AI Act crosswalk links items to 44 provisions of the Act and gives no verdict on whether any system complies. The ISO/IEC 42001 links rest on clause headings, not on the text of the standard.
- **The use cases are small.** None ran on a production system. Two were tested in a lab, one reads the results of earlier prompt tests, and one is a method with an invented example. Each page says how much was tested and what that cannot show.
- **The metrics were checked against research and tools as of October to December 2026.** All 89 have an audit result with its sources ([`data/metric-audit.csv`](data/metric-audit.csv)). Tools in this area change quickly, so each row's date matters. The ISO/IEC quality models for AI systems and data are not mapped yet.

## Quick start

1. [Pick one or two questions](business-goals/#questions-and-the-metrics-that-answer-them) you need answered about your system.
2. Open the card of each metric listed there and read how it misleads before you use it.
3. Copy the [scorecard template](business-goals/scorecard-template.csv) into a spreadsheet, keep the rows you chose, and write down an owner, a target and a review date.

**To check the data yourself,** clone the repository and run these two commands. They need Python 3 and nothing else.

```bash
python3 tools/test_check_data.py
```

This proves the checker works: each of its 37 rules must catch a planted error, and miss it when switched off. It should end with `ALL PASSED`. Then check the data and the crosswalks:

```bash
python3 tools/check_data.py
```

## Repository map

| Folder | Holds |
|---|---|
| [`data/`](data/) | The metrics, the evidence records, their audit, and the NIST and ISO tables they are linked to |
| [`business-goals/`](business-goals/) | Questions, the scorecard template and a fictional example |
| [`improving/`](improving/) | The editing method and its comparison tool |
| [`data-quality/`](data-quality/) | Dimensions, Trust Tiers and governance metrics |
| [`crosswalk/`](crosswalk/) | One page and one CSV file of links per framework, law or standard |
| [`use-cases/`](use-cases/) | One folder per use case, with its data and code |
| [`sources/`](sources/) | The NIST and EU texts, and a register of every source cited |
| `tools/` | The checks, their tests and the scripts that generate tables |

## How it was built

- **Sources.** The NIST and EU texts are quoted word for word and kept in the repository. Every link gives its reason, and the ones that could go either way are marked uncertain.
- **Checks.** Every rule in the check script has been seen to catch a planted error, and to miss it when switched off.
- **Authorship.** Written in plain Markdown, with data in CSV. An AI coding agent reads the sources, drafts the text, data and code, proposes every link with its reason, and writes and runs the checks. I choose the work, decide between the options it brings me, and approve each release, mostly from a summary and not by rereading every line. The [authorship declaration](#authorship) shows this stage by stage.

## Authorship

How much of this toolkit came from a person and how much from an AI model, for each stage of the work:

<a href="https://luispsalas.github.io/authorship-meter/declarations/ai-observability-toolkit.html">
  <img src="https://luispsalas.github.io/authorship-meter/declarations/ai-observability-toolkit.svg" width="460" alt="Current Authorship Meter reading for the AI Observability Toolkit. Click for the interactive version with the reason for each stage.">
</a>

**[See the reason for each stage →](https://luispsalas.github.io/authorship-meter/declarations/ai-observability-toolkit.html)** The [Authorship Meter](https://github.com/luispsalas/authorship-meter) is a format for disclosing AI involvement, made by the same author. The reading is a statement by the author, and nobody has verified it independently.

## Companion projects

This toolkit covers what to measure in an AI system, what to record about it, and how to read the results. Three other projects cover what it leaves out:

- [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/) explains what the terms mean and why they matter. Definitions here are kept to a line.
- [AI Enablement Toolkit](https://github.com/luispsalas/ai-enablement-toolkit) has guides and templates for the people side: adoption, training, who decides, and what to do when something goes wrong.
- [Autonomous AI Casebook](https://github.com/luispsalas/autonomous-ai-casebook) reconstructs real security incidents where an AI system acted on its own.

## Related concepts

From the [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/) wiki: [Observability](https://luispsalas.github.io/applied-ai-concepts/concepts/observability.html) · [Evaluation](https://luispsalas.github.io/applied-ai-concepts/concepts/evaluation.html) · [Determinism vs Probabilism](https://luispsalas.github.io/applied-ai-concepts/concepts/determinism-vs-probabilism.html) · [Data Quality](https://luispsalas.github.io/applied-ai-concepts/concepts/data-quality.html) · [LLM-as-Judge](https://luispsalas.github.io/applied-ai-concepts/concepts/llm-as-judge.html) · [Model/Data Drift](https://luispsalas.github.io/applied-ai-concepts/concepts/model-data-drift.html)

## License

Code (`tools/` and the scripts in `use-cases/`): [MIT](LICENSE). Documents, data and examples: [CC BY 4.0](LICENSE-docs). © 2026 Luis P. Salas.
