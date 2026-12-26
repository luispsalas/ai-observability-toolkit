# NIST AI RMF crosswalk

The toolkit's 89 metrics mapped onto the 72 subcategories of the AI Risk Management Framework (AI RMF 1.0) of the US National Institute of Standards and Technology (NIST). It shows where each metric can serve as evidence for the framework, and where the framework asks for something no metric in the catalog provides.

**Files:** [`nist-ai-rmf-crosswalk.csv`](nist-ai-rmf-crosswalk.csv) (one row per metric and subcategory) · [`../data/nist-ai-rmf.csv`](../data/nist-ai-rmf.csv) (the framework's 19 categories and 72 subcategories, verbatim) · [`../data/metrics.csv`](../data/metrics.csv) (the metrics) · [`evidence-records-crosswalk.csv`](evidence-records-crosswalk.csv) (links from the toolkit's [evidence records](../data/README.md#evidence-records) to subcategories) · [the framework itself](../sources/)

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Findings](#findings) · [How to read it](#how-to-read-it) · [Summary tables](#summary-tables) · [Method](#method)

## What this does not do (read first)

- **It is not a compliance assessment.** A metric linked to a subcategory can supply evidence for it. Collecting that evidence does not by itself meet the subcategory, which usually also asks for a process, a decision or documentation.
- **It is one person's mapping, checked against NIST's own guidance.** Every link is a judgment written with its reason. The links that were in doubt were checked against the NIST AI RMF Playbook and, for content safety, against the Generative AI Profile. About a third of the links quote the NIST passage they rest on. Those that remain uncertain are marked and [listed at the end](#summary-tables). No independent reviewer has checked them yet.
- **It covers AI RMF 1.0 only.** NIST states that version 1.0 "is being revised as part of the White House AI Action Plan" (checked October 12, 2026). The Generative AI Profile (NIST AI 600-1) has [its own crosswalk](nist-genai-profile-crosswalk.md), which maps the metrics to the Profile's suggested actions and risks. The Playbook was used to check links, not mapped as a separate document.
- **It maps the catalog as it stands.** The metrics are being re-audited against current research ([`../data/metric-audit.csv`](../data/metric-audit.csv)), and until a metric has been audited, a gap here can be a gap in this catalog rather than in measurement practice.

## Findings

**Metrics evidence the MEASURE function and little else.** 13 of the 16 subcategories with any primary evidence are in MEASURE. GOVERN and MAP ask mostly for policies, roles, context and documentation, which a metric mostly cannot show: 16 of the 19 GOVERN subcategories and 13 of the 18 MAP subcategories have no metric. The three GOVERN subcategories that have one are reached by metrics that count whether a governance activity happens (reviews held on time, the obligation register kept current, people trained), and all three links are supporting. That is expected, and it is the useful point for anyone building an AI governance program on metrics: a dashboard covers roughly one function out of four.

**The 41 subcategories with no metric are mostly not missing metrics.** The framework describes itself as "outcome-focused and non-prescriptive": it lists outcomes to achieve and defines no metrics of its own, and many of those outcomes are not measurable things. Sorted by what they actually ask for, the 41 fall into two groups:

- **40 ask for something other than a metric:** policies, assigned roles, documented context, risk tolerances, consultation. That is 16 GOVERN subcategories, 13 in MAP, 5 in MANAGE and 6 in MEASURE (1.1 to 1.3, 2.1, 2.2 and 4.1). They are met with other kinds of assets, such as templates, procedures and documented decisions, which this toolkit can offer but a metric catalog cannot. The first assets of that kind here are thirteen evidence records, listed at the end of the summary tables. They give evidence for 20 subcategories, and 9 of those have no metric: the documentation file (GOVERN 1.4 and MEASURE 2.1), the system inventory (GOVERN 1.6), the impact assessment (GOVERN 4.2 and MAP 5.1), the incident register (GOVERN 4.3), the data source register (MAP 2.2) and the risk treatment record (MANAGE 1.3 and 1.4).
- **1 is hard by nature:** MEASURE 3.2 covers risks for which "metrics are not yet available".

So "metrics reach 31 of 72 subcategories" is a map of where metrics belong, not a coverage score. Three subcategories that had only weak links gained primary evidence on December 24, 2026, from metrics NIST's Playbook names: energy use ([M59](../data/catalog.md#m59), MEASURE 2.12), appeals ([M64](../data/catalog.md#m64), MEASURE 3.3), and comparison with a simpler alternative or a person ([M63](../data/catalog.md#m63), MEASURE 3.1). MEASURE 2.13 was first reached on December 25, 2026, by an uncertain, supporting link.

**The catalog is weighted toward performance, measured on test sets.** 26 of the 89 metrics link to MEASURE 2.3 (performance measured in conditions like deployment), and 10 of them link to nothing else. NIST's guidance for that subcategory warns that performance measured on test data alone is insufficient, and asks for measurement in the deployment context with the people who use the system, and for the differences between the test setting and deployment to be documented. Retrieval and agent metrics in particular say a great deal about how well the system works on a test set and little about its other trustworthiness characteristics.

**The comparison with not using AI is one metric, and it covers performance only.** The Playbook's guidance for MEASURE 3.1 asks to compare the risks of an AI system with those of simpler or traditional models and with human performance. Improvement over a baseline ([M63](../data/catalog.md#m63)) compares how well each does the task. Whether the simpler alternative is also safer, fairer or easier to explain takes the other metrics, run on both.

**One gap inside MEASURE remains, and two are only partly closed:**

- **Fairness and bias (MEASURE 2.11) has four metrics, and they cover only what a general number can.** Until November 2026 this was the clearest gap in the catalog. It now measures the gap between groups in outcomes, in error rates and in quality, and stereotyping on a benchmark ([M47](../data/catalog.md#m47) to [M50](../data/catalog.md#m50)). NIST's guidance asks for more than that: context-specific metrics developed with affected communities, attention to small and intersecting groups, and disability inclusion. No general metric supplies those, and the cards say so.
- **Whether the measurement itself works (MEASURE 2.13) has four metrics, and all are supporting.** Rater agreement ([M81](../data/catalog.md#m81)) shows whether a judged score depends on who gives it. Alert check coverage ([M73](../data/catalog.md#m73)) tests whether a rule that reports nothing is still able to report. That link is uncertain, because many alert rules watch the system around the AI and not the AI. The new case gap ([M88](../data/catalog.md#m88)) shows whether a score holds on cases nobody had seen, and the estimate error ([M89](../data/catalog.md#m89)) whether a forecast made before release came true. Whether the other metrics in the catalog measure what they claim to is still a question for a person, and each card's pitfalls are where to start. The evaluation record (E12) keeps what that person needs: who made the reference answers, how far they agreed and what the test leaves out.
- **Risks that current techniques cannot measure (MEASURE 3.2) have no metric,** by definition. This is the question behind the page on [improving what can't be graded](../improving/).

**Environmental impact (MEASURE 2.12) has one metric, for use and not for training.** NIST asks for indicators of energy and water consumption and emissions, and its subcategory names model training. Energy per request ([M59](../data/catalog.md#m59)) measures what it takes to run a system, with water and emissions derived from it. A team that uses a hosted model depends on what the provider publishes. Token consumption stays as an uncertain, supporting link.

**Content safety was settled with the Generative AI Profile.** The framework defines safety as not endangering human life, health, property or the environment, which left it open whether toxicity, policy violations and refusals belong under MEASURE 2.6. The Profile answers it: under that subcategory it asks to verify that systems properly handle inappropriate, malicious or illegal requests, and to review outputs for safety. Policy violations and refusals are direct evidence for the first. The toxicity score supports the second, because it is one input to that review. Each link quotes the Profile action it rests on. The Profile also places hateful content under fairness (MEASURE 2.11), which is recorded in [its own crosswalk](nist-genai-profile-crosswalk.md) and not added here.

**Every metric links somewhere.** All 89 have at least one link, and 58 provide primary evidence for at least one subcategory. The other 31 only support.

## How to read it

Each row of the CSV links one metric to one subcategory:

| Column | Meaning |
|---|---|
| `relation` | **primary**: the metric's value is direct evidence for what the subcategory asks for. **supporting**: the metric is an input to that activity but does not satisfy it on its own. |
| `uncertain` | **yes** where the call could reasonably go the other way. The reason is in the rationale. |
| `rationale` | Why the link holds, written against the subcategory's own wording. |
| `basis` | Where a NIST text supports the link beyond the subcategory's wording: `Playbook <subcategory>` for the [AI RMF Playbook](../sources/), `AI RMF 1.0 §<section>` for the framework itself, or `GAI Profile <action id>` for a suggested action of the [Generative AI Profile](nist-genai-profile-crosswalk.md). Blank where the subcategory's wording is the only basis. |
| `basis_quote` | The supporting passage, word for word. `tools/check_data.py` fails if it is not found verbatim in the cited source. |

To find the evidence for a subcategory, filter the CSV by `subcategory_id`. To find what a metric can support, filter by `metric_id`.

## Summary tables

<!-- GENERATED: do not edit by hand -->

### Coverage by function

| Function | Subcategories | With primary evidence | Supporting only | No metric |
|---|---|---|---|---|
| GOVERN | 19 | 0 | 3 | 16 |
| MAP | 18 | 0 | 5 | 13 |
| MEASURE | 22 | 13 | 2 | 7 |
| MANAGE | 13 | 3 | 5 | 5 |
| **All** | **72** | **16** | **15** | **41** |

### Coverage by category

Each subcategory is shown as its id, marked **bold** where at least one metric is primary evidence, plain where metrics only support it, and ~~struck~~ where no metric links to it.

| Category | Subcategories |
|---|---|
| **GOVERN 1**: Policies, processes, procedures, and practices across the organization related to the mapping, measuring, and managing of AI risks are in place, transparent, and implemented effectively. | 1.1 · ~~1.2~~ · ~~1.3~~ · ~~1.4~~ · 1.5 · ~~1.6~~ · ~~1.7~~ |
| **GOVERN 2**: Accountability structures are in place so that the appropriate teams and individuals are empowered, responsible, and trained for mapping, measuring, and managing AI risks. | ~~2.1~~ · 2.2 · ~~2.3~~ |
| **GOVERN 3**: Workforce diversity, equity, inclusion, and accessibility processes are prioritized in the mapping, measuring, and managing of AI risks throughout the lifecycle. | ~~3.1~~ · ~~3.2~~ |
| **GOVERN 4**: Organizational teams are committed to a culture that considers and communicates AI risk. | ~~4.1~~ · ~~4.2~~ · ~~4.3~~ |
| **GOVERN 5**: Processes are in place for robust engagement with relevant AI actors. | ~~5.1~~ · ~~5.2~~ |
| **GOVERN 6**: Policies and procedures are in place to address AI risks and benefits arising from third-party software and data and other supply chain issues. | ~~6.1~~ · ~~6.2~~ |
| **MAP 1**: Context is established and understood. | ~~1.1~~ · ~~1.2~~ · ~~1.3~~ · ~~1.4~~ · ~~1.5~~ · ~~1.6~~ |
| **MAP 2**: Categorization of the AI system is performed. | ~~2.1~~ · ~~2.2~~ · 2.3 |
| **MAP 3**: AI capabilities, targeted usage, goals, and expected benefits and costs compared with appropriate benchmarks are understood. | 3.1 · 3.2 · ~~3.3~~ · ~~3.4~~ · 3.5 |
| **MAP 4**: Risks and benefits are mapped for all components of the AI system including third-party software and data. | 4.1 · ~~4.2~~ |
| **MAP 5**: Impacts to individuals, groups, communities, organizations, and society are characterized. | ~~5.1~~ · ~~5.2~~ |
| **MEASURE 1**: Appropriate methods and metrics are identified and applied. | ~~1.1~~ · ~~1.2~~ · ~~1.3~~ |
| **MEASURE 2**: AI systems are evaluated for trustworthy characteristics. | ~~2.1~~ · ~~2.2~~ · **2.3** · **2.4** · **2.5** · **2.6** · **2.7** · **2.8** · **2.9** · **2.10** · **2.11** · **2.12** · 2.13 |
| **MEASURE 3**: Mechanisms for tracking identified AI risks over time are in place. | **3.1** · ~~3.2~~ · **3.3** |
| **MEASURE 4**: Feedback about efficacy of measurement is gathered and assessed. | ~~4.1~~ · **4.2** · 4.3 |
| **MANAGE 1**: AI risks based on assessments and other analytical output from the MAP and MEASURE functions are prioritized, responded to, and managed. | **1.1** · ~~1.2~~ · ~~1.3~~ · ~~1.4~~ |
| **MANAGE 2**: Strategies to maximize AI benefits and minimize negative impacts are planned, prepared, implemented, documented, and informed by input from relevant AI actors. | 2.1 · 2.2 · ~~2.3~~ · 2.4 |
| **MANAGE 3**: AI risks and benefits from third-party entities are managed. | 3.1 · 3.2 |
| **MANAGE 4**: Risk treatments, including response and recovery, and communication plans for the identified and measured AI risks are documented and monitored regularly. | **4.1** · ~~4.2~~ · **4.3** |

### Most-linked subcategories

| Subcategory | Metrics linked | Of which primary |
|---|---|---|
| MEASURE 2.3 | 26 | 22 |
| MEASURE 2.5 | 23 | 8 |
| MEASURE 2.4 | 15 | 11 |
| MEASURE 2.6 | 11 | 2 |
| MANAGE 4.1 | 8 | 1 |

### Uncertain calls (5 of 161 links)

| Metric | Subcategory | Relation | Why it is uncertain |
|---|---|---|---|
| [M19](../data/catalog.md#m19) Token Consumption | MEASURE 2.12 | supporting | NIST asks for energy, water and emissions indicators; token use is only a proxy for them. |
| [M35](../data/catalog.md#m35) Availability/Uptime | MANAGE 3.1 | supporting | When the model is a third-party service its availability is one risk to monitor, but NIST frames the monitoring around trustworthiness characteristics, not uptime. |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MEASURE 3.3 | supporting | NIST asks to measure participation in feedback and appeal processes; a satisfaction score is feedback but not a problem-reporting or appeal channel. |
| [M73](../data/catalog.md#m73) Alert Check Coverage | MEASURE 2.13 | supporting | Tests part of the measurement itself: whether a rule that reports nothing is still able to report. Uncertain because the subcategory is about the metrics and processes used to evaluate the AI system, and many alert rules watch the system around it. |
| [M82](../data/catalog.md#m82) Unanswerable Question Handling | MEASURE 2.6 | supporting | The subcategory asks whether a system can fail safely when it operates beyond its knowledge limits, and saying that it cannot answer is a safe way to fail. Uncertain because NIST defines safety by harm to people, property or the environment. |

### Evidence records (13 records, 20 subcategories)

Logs, registers and documents that give evidence without being metrics. A subcategory marked ~~struck~~ has no metric, so the record is the only evidence the toolkit offers for it.

| Record | What it holds | Subcategories | Metrics computed from it |
|---|---|---|---|
| E01 Context version log | For each session or output: which instructions, system prompt version and supplied context the model was given, where each part of that context came from, and what was shortened or dropped to make it fit | MEASURE 2.8 | [M42](../data/catalog.md#m42) |
| E02 Knowledge base version log | For each retrieval: which version of the knowledge base or index was in use | MEASURE 2.8 | [M42](../data/catalog.md#m42) |
| E03 Harness configuration version log | Which version of the system's configuration was active at any time: the permission model, the tools the model may call, the system prompt, the guardrail settings, and the settings of its monitoring and alerts. For each change: who or what made it, and who approved it | MEASURE 2.5 · MEASURE 2.8 · MANAGE 4.1 | [M53](../data/catalog.md#m53) · [M86](../data/catalog.md#m86) |
| E04 System prompt change history | For every change to the system prompt: who made it, what changed, when and why | MEASURE 2.8 · MANAGE 4.1 | [M53](../data/catalog.md#m53) |
| E05 Obligation register | For each AI system: the legal and regulatory duties that apply to it, their source, and when the entry was last reviewed | GOVERN 1.1 | [M55](../data/catalog.md#m55) |
| E06 Technical documentation file | For each AI system: what it is for, how it was built and tested, the data and metrics used, its known limits, and the version of the system each part describes | ~~GOVERN 1.4~~ · ~~MEASURE 2.1~~ | none |
| E07 Impact assessment | For each use of an AI system: the process it is used in, who is affected and how they could be harmed, the human oversight in place, and what happens if a harm occurs | ~~GOVERN 4.2~~ · ~~MAP 5.1~~ | none |
| E08 AI system inventory | Every AI system the organization builds or uses: its owner, purpose, risk level, status, version, the base model it runs on, and whether it had to be registered with an authority and was | ~~GOVERN 1.6~~ | [M54](../data/catalog.md#m54) · [M55](../data/catalog.md#m55) · [M57](../data/catalog.md#m57) |
| E09 Monitoring plan | For each system in use: which metrics are watched, where the data comes from, where the logs are kept and which accounts can write to them, change them or delete them, how often each is reviewed and by whom, what value triggers action, and who may stop the system, restart it and retire it | GOVERN 1.5 · MANAGE 2.4 · MANAGE 4.1 | [M54](../data/catalog.md#m54) · [M85](../data/catalog.md#m85) · [M86](../data/catalog.md#m86) |
| E10 Incident register | For each incident or near miss: what happened, when it started and ended, when someone became aware of it (one time for each report owed, since each deadline can count from a different moment), its severity, who was affected, when each affected party was identified and when they were told (whether or not a rule requires it), what was reported to whom and by which deadline, the cause and the correction | ~~GOVERN 4.3~~ · MANAGE 4.3 | [M58](../data/catalog.md#m58) · [M65](../data/catalog.md#m65) · [M83](../data/catalog.md#m83) |
| E11 Data source register | For each source used for training or retrieval: where it came from, what it was collected for, the legal basis or license for using it, who can add to or change it, and every copy made from it, such as search indexes, embedding stores, caches and fine-tuning sets | ~~MAP 2.2~~ · MAP 2.3 · MEASURE 2.10 | [M80](../data/catalog.md#m80) |
| E12 Evaluation record | For each quality figure that is reported: the version of the system tested, the test set and its date, where its cases came from, whether they were ever public or were used to build or adjust the system, how they differ from real use, who produced the reference answers and how far they agreed, the threshold used, who owns the criteria, when the test was last run, and the uses the test does not cover | ~~MEASURE 2.1~~ · MEASURE 2.3 · MEASURE 2.13 | [M54](../data/catalog.md#m54) · [M88](../data/catalog.md#m88) · [M89](../data/catalog.md#m89) |
| E13 Risk treatment record | For each risk identified in an AI system: what could happen and to whom, what was decided about it (reduce, avoid, transfer or accept) and why, who carries that out and by when, what risk remains, who accepted it, and when it will be looked at again | ~~MANAGE 1.3~~ · ~~MANAGE 1.4~~ | none |

<!-- END GENERATED -->

## Method

1. The framework text was extracted from the PDF of NIST AI 100-1 and checked against a second, independent extraction ([details](../sources/)). Every subcategory is quoted verbatim in `data/nist-ai-rmf.csv`, so each link can be read against the exact words it maps to.
2. Each metric was read against every subcategory in the MEASURE function, then against the rest of the framework. A link was recorded only where the metric's output is something the subcategory's activity would use.
3. The links in doubt, and the whole crosswalk, were then read against the [NIST AI RMF Playbook](../sources/), NIST's companion guidance with suggested actions for every subcategory. That review changed 12 links, removed 1 and added 5. Where the Playbook names what a metric measures, the link quotes it.
4. Three links to safety (MEASURE 2.6) had been left uncertain until the Generative AI Profile was mapped. They were settled on November 9, 2026 and now quote the Profile action they rest on. On December 25, 2026 the author reviewed them again: the toxicity score ([M15](../data/catalog.md#m15)) became supporting, with a quote about reviewing outputs in place of one about people exposed to harmful material during training.
5. Four fairness metrics were added on November 14, 2026. Each is linked to MEASURE 2.11 and quotes the NIST guidance that names what it measures.
6. Five metrics and five evidence records were added on November 14, 2026 from the governance signals of the [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/notes/governance-and-observability.html) wiki. Two of the metrics count whether a governance activity happens, and they are the first to link to GOVERN. An evidence record is a log or register, which has no calculation, so its links sit in a separate file and each one quotes the NIST passage it rests on.
7. Three metrics and five evidence records were added on December 24, 2026. The records and two of the metrics came from duties in the [EU AI Act](eu-ai-act-crosswalk.md) that had nothing in the toolkit to link to, and were then read against the NIST framework like the rest.
8. Four metrics were added on December 25, 2026 from measures the [Generative AI Profile](nist-genai-profile-crosswalk.md) names ([M69](../data/catalog.md#m69) to [M72](../data/catalog.md#m72)). Their links here are all supporting, because the framework's wording is broader than what each one counts.
9. Four metrics ([M77](../data/catalog.md#m77) to [M80](../data/catalog.md#m80)) and two evidence records (E11 and E12) were added the same day, after the rest of the wiki's signals were assessed. Another 17 signals were left out, most of them because an existing metric already gives the result or because they belong to a use case on agents that is not written yet.
10. Four more metrics ([M81](../data/catalog.md#m81) to [M84](../data/catalog.md#m84)) were added that day, from gaps found while reviewing the author's other projects on AI and the published reports of AI incidents. The monitoring plan (E09) and the incident register (E10) were extended in the same review.
11. Three metrics on AI agents and their monitoring ([M85](../data/catalog.md#m85) to [M87](../data/catalog.md#m87)) followed the same day, from research and incident reports published in 2026. The configuration log (E03) and the monitoring plan (E09) were extended with them.
12. Two metrics on how far a test score can be relied on ([M88](../data/catalog.md#m88) and [M89](../data/catalog.md#m89)) came last, with the page on [what a score proves](../score-evidence/). The evaluation record (E12) was extended with them.
13. A metric for systems that predict a number ([M90](../data/catalog.md#m90)) and a record of what was decided about each risk (E13) filled two gaps named earlier in this toolkit's own notes.
14. The [summary tables](#summary-tables) are generated from the CSV files by `tools/build_crosswalk_summary.py`, and `tools/check_data.py` checks that every link points at a real metric and a real subcategory.

## Related

- [NIST Generative AI Profile crosswalk](nist-genai-profile-crosswalk.md): the same metrics mapped to the Profile's 212 suggested actions and 12 risks
- [EU AI Act crosswalk](eu-ai-act-crosswalk.md): the metrics and evidence records mapped to the duties of the EU AI Act, with a [second page](eu-code-and-gdpr-crosswalk.md) for two codes of practice and the GDPR
- [ISO/IEC standards](iso-iec-standards.md): the metrics and evidence records linked to the clauses of ISO/IEC 42001 through this crosswalk, and the status of the quality models
- [`../data/`](../data/): the metrics and the framework text this crosswalk joins
- [`../sources/`](../sources/): the NIST AI RMF 1.0 PDF, its citation and how its text was checked
- From the [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/) wiki: [Evaluation](https://luispsalas.github.io/applied-ai-concepts/concepts/evaluation.html) · [Observability](https://luispsalas.github.io/applied-ai-concepts/concepts/observability.html)
