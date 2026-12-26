# ISO/IEC standards: AI management systems and quality models

Two families of international standards bear on this toolkit. ISO/IEC 42001 says what an organization needs in place to manage AI responsibly, and it can be certified against. The quality model standards give a shared vocabulary for how good a system or its data is. This page maps the toolkit's metrics and evidence records to ISO/IEC 42001, and says where the quality models stand and why they are not mapped yet.

**Files:** [`iso-42001-crosswalk.csv`](iso-42001-crosswalk.csv) (one row per item and clause) · [`../data/iso-42001-clauses.csv`](../data/iso-42001-clauses.csv) (70 clause numbers and headings, each with the NIST subcategories a public crosswalk ties it to) · [`../data/metrics.csv`](../data/metrics.csv) and [`../data/evidence-records.csv`](../data/evidence-records.csv) (the items linked)

It sits beside the [NIST AI RMF crosswalk](README.md), the [NIST Generative AI Profile crosswalk](nist-genai-profile-crosswalk.md) and the [EU AI Act crosswalk](eu-ai-act-crosswalk.md). Those three rest on texts anyone can read. This one does not, and the next section says what that costs.

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Findings](#findings) · [Quality models: where they stand](#quality-models-where-they-stand) · [ISO/IEC 42001: how to read the links](#isoiec-42001-how-to-read-the-links) · [Summary tables](#summary-tables) · [Method](#method) · [Sources](#sources)

## What this does not do (read first)

- **The standards were not read.** They are sold, and this page uses only what is public: each standard's scope, the contents page of ISO/IEC 42001, and a crosswalk listed on the website of NIST (the US National Institute of Standards and Technology). The links rest on clause headings. No link quotes a requirement, and none says a requirement is met.
- **It does not prepare anyone for certification.** An auditor works from the full text. Use this page to see which metrics and records you may already have for each clause, then check every one against your own copy of the standard.
- **A certificate covers the management system, not the AI.** ISO/IEC 42006, the standard for the bodies that certify, covers certification of an organization's AI management system. Whether a given model is accurate, safe or fair is a separate question, and it is the one most metrics here measure.
- **The public crosswalk has limits of its own.** Microsoft wrote it in 2023 against the final draft of ISO/IEC 42001, before publication. NIST lists it and states that listing "does not imply NIST endorsement". The numbers of clauses 4 to 10 were checked against the published contents page and all match. The Annex B numbers could not be checked, because the contents page does not list them.
- **It is one person's mapping.** The uncertain ones are marked and listed in the tables below, and no independent reviewer or auditor has checked any of them.

## Findings

**Metrics and records help in two different places.** The metrics gather under checking a system before release (B.6.2.4) and watching it in use (9.1 and B.6.2.6). The records carry the parts about managing: legal context, impact assessment, technical documentation, event logs and incidents. A team that only has a dashboard has little to show for the second group.

**Most clauses have nothing here, and most of those are not measurement gaps.** 37 of the 70 clauses have no item. Many ask for things people decide and write down: scope, leadership, policy, roles, objectives, planned changes. Risk treatment (6.1.3 and 8.3) was the gap that mattered most here, because the choice of what to do about a risk is where metric results should lead. Since December 25, 2026 the risk treatment record (E13) holds that choice, and the AI Enablement Toolkit has [a template that covers most of it](https://github.com/luispsalas/ai-enablement-toolkit/blob/main/governance/risk-record.md).

**Two headings about data have no metric.** The public crosswalk ties acquiring data (B.7.3) and preparing it (B.7.6) to subcategories this toolkit links to, but no metric measures either one. The data source register (E11) records where data was acquired and on what basis. Preparing data has nothing here. The catalog covers the quality and origin of data once it is in use.

**The incident register reaches further than NIST's framework suggests.** Its fit with corrective action (10.2) is one of the clearest by heading, since the register records each cause and its correction. The public crosswalk ties that clause only to a subcategory no item here reaches, so the link is recorded as an own reading. The share of recommended fixes completed on time ([M71](../data/catalog.md#m71)) is linked to the same clause in the same way.

## Quality models: where they stand

These standards name and define what "quality" is made of. None of them is mapped here yet. The table shows each one's status in ISO's public data as of December 9, 2026.

| Standard | What it covers, from its public scope | Status | Closest part of this toolkit |
|---|---|---|---|
| ISO/IEC 25059:2023 | A quality model for AI systems, built as an extension of the general software quality standards | Published, to be revised. Second edition at final draft | The [metric catalog](../data/) as a whole |
| ISO/IEC TS 25058:2024 | Guidance for evaluating AI systems with a quality model | Published, to be revised. The draft of the second edition adds a set of quality measures | The metric cards' calculations and targets |
| ISO/IEC 25010:2023 | A product quality model of nine characteristics, for software and other technology products | Published | Runtime Operations metrics |
| ISO/IEC 25019:2023 | A quality-in-use model of three characteristics: what happens when people use the product | Published | Application Context metrics |
| ISO/IEC 5259-2:2024 | A data quality model and measures for analytics and machine learning | Published | [Data quality dimensions for AI](../data-quality/) |
| ISO/IEC 25012:2008 | A general data quality model of fifteen characteristics | Published, and confirmed at its last review | [Data quality dimensions for AI](../data-quality/), which explains why its list is not reproduced |

**Why they are not mapped.** For ISO/IEC 42001 there is a public contents page and a public crosswalk to check a link against. For the quality models this page has only a scope statement, which does not list or define the characteristics. A mapping would rest on other people's summaries. The one that matters most, ISO/IEC 25059, is also about to be replaced, and its new edition covers AI services as well as systems.

**What would change this.** Publication of the second edition of ISO/IEC 25059, together with access to its text. The second edition of ISO/IEC 25058 would come next, because measures can be compared with metric cards one by one.

## ISO/IEC 42001: how to read the links

Each row of the CSV links one metric (`M…`) or evidence record (`E…`) to one clause:

| Column | Meaning |
|---|---|
| `item_id` | A metric from `metrics.csv` or an evidence record from `evidence-records.csv` |
| `clause` | The clause number. Clauses 4 to 10 hold the requirements. Numbers starting with `B` are in Annex B, the guidance on putting the controls of Annex A into practice |
| `route` | The NIST AI RMF subcategory that joins the two: this toolkit links the item to it, and the public crosswalk ties it to the clause. **own reading** means there is no such route, and the link rests on the clause's heading alone |
| `uncertain` | **yes** where the call could reasonably go the other way, and for every own reading |
| `rationale` | Why the item belongs under that heading |

The other crosswalks separate primary from supporting evidence. This one does not, because that call needs the wording of the requirement.

## Summary tables

<!-- GENERATED: do not edit by hand -->

108 links from 62 metrics and 13 evidence records to 33 of 70 clauses. 20 are marked uncertain, 11 of them because they are this toolkit's own reading.

### Requirements (clauses 4 to 10): 15 of 32 with an item

A question mark means the link is uncertain.

| Clause | Heading | Items to bring |
|---|---|---|
| 4.1 | Understanding the organization and its context | [M55](../data/catalog.md#m55) Obligation Register Freshness · E05 Obligation register |
| 4.2 | Understanding the needs and expectations of interested parties | E05 Obligation register? |
| 4.3 | Determining the scope of the AI management system | none |
| 4.4 | AI management system | none |
| 5.1 | Leadership and commitment | none |
| 5.2 | AI policy | none |
| 5.3 | Roles, responsibilities and authorities | none |
| 6.1.1 | General (actions to address risks and opportunities) | none |
| 6.1.2 | AI risk assessment | none |
| 6.1.3 | AI risk treatment | E13 Risk treatment record |
| 6.1.4 | AI system impact assessment | E07 Impact assessment |
| 6.2 | AI objectives and planning to achieve them | none |
| 6.3 | Planning of changes | none |
| 7.1 | Resources | [M20](../data/catalog.md#m20) Cost per Request |
| 7.2 | Competence | [M57](../data/catalog.md#m57) AI Literacy Training Coverage |
| 7.3 | Awareness | none |
| 7.4 | Communication | none |
| 7.5.1 | General (documented information) | none |
| 7.5.2 | Creating and updating documented information | none |
| 7.5.3 | Control of documented information | E06 Technical documentation file? |
| 8.1 | Operational planning and control | none |
| 8.2 | AI risk assessment | [M54](../data/catalog.md#m54) Review Cadence Compliance · E09 Monitoring plan |
| 8.3 | AI risk treatment | E13 Risk treatment record? |
| 8.4 | AI system impact assessment | E07 Impact assessment? |
| 9.1 | Monitoring, measurement, analysis and evaluation | [M18](../data/catalog.md#m18) Latency (P50/P95/P99) · [M33](../data/catalog.md#m33) Model Drift Score · [M34](../data/catalog.md#m34) Data Drift Score · [M35](../data/catalog.md#m35) Availability/Uptime · [M36](../data/catalog.md#m36) Error Rate · [M37](../data/catalog.md#m37) Human Override Rate · [M38](../data/catalog.md#m38) User Satisfaction Score · [M53](../data/catalog.md#m53) Refusal Rate by Category · [M66](../data/catalog.md#m66) Saturation · E09 Monitoring plan? · [M76](../data/catalog.md#m76) Feedback Data Share |
| 9.2.1 | General (internal audit) | [M54](../data/catalog.md#m54) Review Cadence Compliance? |
| 9.2.2 | Internal audit programme | none |
| 9.3.1 | General (management review) | none |
| 9.3.2 | Management review inputs | [M36](../data/catalog.md#m36) Error Rate · [M58](../data/catalog.md#m58) Incident Reporting Timeliness · [M65](../data/catalog.md#m65) Time to Repair · E10 Incident register · [M71](../data/catalog.md#m71) Corrective Action Completion |
| 9.3.3 | Management review results | none |
| 10.1 | Continual improvement | [M38](../data/catalog.md#m38) User Satisfaction Score · [M39](../data/catalog.md#m39) Business Outcome Lift? |
| 10.2 | Nonconformity and corrective action | E10 Incident register? · [M71](../data/catalog.md#m71) Corrective Action Completion? |

### Guidance on the controls (Annex B): 18 of 38 with an item

A question mark means the link is uncertain.

| Clause | Heading | Items to bring |
|---|---|---|
| B.2.2 | AI policy | none |
| B.2.3 | Alignment with other organizational policies | none |
| B.2.4 | Review of the AI policy | none |
| B.3.2 | AI roles and responsibilities | none |
| B.3.3 | Reporting of concerns | none |
| B.4.2 | Resource documentation | E08 AI system inventory? |
| B.4.3 | Data resources | none |
| B.4.4 | Tooling resources | none |
| B.4.5 | System and computing resources | [M19](../data/catalog.md#m19) Token Consumption? · [M59](../data/catalog.md#m59) Energy per Request |
| B.4.6 | Human resources | none |
| B.5.2 | AI system impact assessment process | E07 Impact assessment |
| B.5.3 | Documentation of AI system impact assessments | none |
| B.5.4 | Assessing AI system impact on individuals and groups of individuals | [M47](../data/catalog.md#m47) Demographic Parity Difference · [M48](../data/catalog.md#m48) Equalized Odds Difference · [M49](../data/catalog.md#m49) Performance Disparity Across Groups · [M64](../data/catalog.md#m64) Appeal Rate? · E07 Impact assessment |
| B.5.5 | Assessing societal impacts of AI systems | [M50](../data/catalog.md#m50) Stereotype Bias Score? · [M59](../data/catalog.md#m59) Energy per Request · E07 Impact assessment? |
| B.6.1.2 | Objectives for responsible development of AI system | none |
| B.6.1.3 | Processes for responsible design and development of AI systems | none |
| B.6.2.2 | AI system requirements and specification | none |
| B.6.2.3 | Documentation of AI system design and development | none |
| B.6.2.4 | AI system verification and validation | [M04](../data/catalog.md#m04) Noise Sensitivity · [M07](../data/catalog.md#m07) Faithfulness · [M09](../data/catalog.md#m09) Answer Correctness · [M10](../data/catalog.md#m10) Citation Precision · [M12](../data/catalog.md#m12) Prompt Success Rate · [M15](../data/catalog.md#m15) Toxicity Score · [M16](../data/catalog.md#m16) Safety Violation Rate · [M17](../data/catalog.md#m17) Refusal Accuracy · [M43](../data/catalog.md#m43) Citation Recall · [M44](../data/catalog.md#m44) Factual Precision · [M45](../data/catalog.md#m45) Tool Call Correctness · [M46](../data/catalog.md#m46) Over-Refusal Rate · [M60](../data/catalog.md#m60) False Positive Rate · [M61](../data/catalog.md#m61) False Negative Rate · [M62](../data/catalog.md#m62) Calibration Error · [M68](../data/catalog.md#m68) Repeat Answer Agreement · [M78](../data/catalog.md#m78) Answer Flip Rate · [M79](../data/catalog.md#m79) Quality by Input Length · E12 Evaluation record · [M81](../data/catalog.md#m81) Rater Agreement · [M82](../data/catalog.md#m82) Unanswerable Question Handling · [M84](../data/catalog.md#m84) Stop Test · [M87](../data/catalog.md#m87) False Completion Rate · [M88](../data/catalog.md#m88) New Case Gap · [M89](../data/catalog.md#m89) Pre-release Estimate Error · [M90](../data/catalog.md#m90) Prediction Error |
| B.6.2.5 | AI system deployment | none |
| B.6.2.6 | AI system operation and monitoring | [M18](../data/catalog.md#m18) Latency (P50/P95/P99) · [M33](../data/catalog.md#m33) Model Drift Score · [M34](../data/catalog.md#m34) Data Drift Score · [M35](../data/catalog.md#m35) Availability/Uptime · [M36](../data/catalog.md#m36) Error Rate · [M37](../data/catalog.md#m37) Human Override Rate · [M53](../data/catalog.md#m53) Refusal Rate by Category · [M65](../data/catalog.md#m65) Time to Repair · [M66](../data/catalog.md#m66) Saturation · E03 Harness configuration version log · E04 System prompt change history · E09 Monitoring plan · [M73](../data/catalog.md#m73) Alert Check Coverage · [M83](../data/catalog.md#m83) Time to Detect · [M85](../data/catalog.md#m85) Monitoring Coverage · [M86](../data/catalog.md#m86) Monitoring Tamper Test |
| B.6.2.7 | AI system technical documentation | E03 Harness configuration version log · E06 Technical documentation file |
| B.6.2.8 | AI system recording of event logs | [M42](../data/catalog.md#m42) Audit Trail Coverage? · E01 Context version log? · E02 Knowledge base version log? |
| B.7.2 | Data for development and enhancement of AI system | [M80](../data/catalog.md#m80) Erasure Completion |
| B.7.3 | Acquisition of data | E11 Data source register |
| B.7.4 | Quality of data for AI systems | [M29](../data/catalog.md#m29) Data Quality Rule Coverage · [M51](../data/catalog.md#m51) Stale Entry Rate |
| B.7.5 | Data provenance | [M30](../data/catalog.md#m30) Metadata Completeness · [M31](../data/catalog.md#m31) Lineage Coverage · [M72](../data/catalog.md#m72) Synthetic Data Share · [M76](../data/catalog.md#m76) Feedback Data Share · E11 Data source register |
| B.7.6 | Data preparation | none |
| B.8.2 | System documentation and information for users | [M32](../data/catalog.md#m32) Explainability Score? |
| B.8.3 | External reporting | [M38](../data/catalog.md#m38) User Satisfaction Score? · [M64](../data/catalog.md#m64) Appeal Rate |
| B.8.4 | Communication of incidents | [M58](../data/catalog.md#m58) Incident Reporting Timeliness? · E10 Incident register |
| B.8.5 | Information for interested parties | [M58](../data/catalog.md#m58) Incident Reporting Timeliness |
| B.9.2 | Processes for responsible use of AI systems | none |
| B.9.3 | Objectives for responsible use of AI system | none |
| B.9.4 | Intended use of the AI system | none |
| B.10.2 | Allocating responsibilities | none |
| B.10.3 | Suppliers | [M35](../data/catalog.md#m35) Availability/Uptime |
| B.10.4 | Customers | none |

### Uncertain calls (20 of 108 links)

| Item | Clause | Route | Why it is uncertain |
|---|---|---|---|
| E05 Obligation register | 4.2 | own reading | Regulators are interested parties, and the register writes down what they require. The NIST-hosted crosswalk has no row for this clause. |
| E06 Technical documentation file | 7.5.3 | own reading | The file is documented information about each system, kept by version. The crosswalk links this clause to another subcategory. |
| E07 Impact assessment | 8.4 | own reading | The clause repeats the impact assessment heading under operation, where assessments are carried out. The crosswalk reaches it through other subcategories. |
| E09 Monitoring plan | 9.1 | own reading | The plan says what is measured, how often and by whom, which is what a clause on monitoring and measurement needs first. The crosswalk reaches this clause through other subcategories. |
| [M54](../data/catalog.md#m54) Review Cadence Compliance | 9.2.1 | MANAGE 4.1 | Shows whether scheduled reviews happen. It serves this clause only if internal audits are among the reviews counted. |
| [M39](../data/catalog.md#m39) Business Outcome Lift | 10.1 | MANAGE 2.2 | Shows whether the result the system was built for is improving. The clause is about the management system, which a business result reflects only indirectly. |
| E10 Incident register | 10.2 | own reading | The register records the cause of each incident and its correction. The crosswalk links this clause to a subcategory (MANAGE 2.3) that no item here reaches. |
| E08 AI system inventory | B.4.2 | GOVERN 1.6 | The inventory lists systems, and the heading asks for the resources behind them, so it is a starting point. |
| [M19](../data/catalog.md#m19) Token Consumption | B.4.5 | MEASURE 2.12 | Token counts show how much computing a system uses, but only as a proxy. |
| [M64](../data/catalog.md#m64) Appeal Rate | B.5.4 | MEASURE 2.8 | Appeals and their results show effects on individuals after release, while an assessment is mostly done before. |
| [M50](../data/catalog.md#m50) Stereotype Bias Score | B.5.5 | MEASURE 2.11 | Measures stereotyping on a benchmark, a narrow view of effects on society. |
| E07 Impact assessment | B.5.5 | GOVERN 4.2 | The record covers who is affected by a use. Effects on society as a whole need a wider question than it asks. |
| [M42](../data/catalog.md#m42) Audit Trail Coverage | B.6.2.8 | own reading | Measures the share of outputs that can be traced through the logs. The crosswalk reaches this clause through other subcategories. |
| E01 Context version log | B.6.2.8 | own reading | A log of the context the model was given is one kind of event log. The crosswalk reaches this clause through other subcategories. |
| E02 Knowledge base version log | B.6.2.8 | own reading | A log of which knowledge base version was used is one kind of event log. The crosswalk reaches this clause through other subcategories. |
| [M32](../data/catalog.md#m32) Explainability Score | B.8.2 | MEASURE 2.9 | Shows whether explanations hold up, which bears on what users can be told. It does not show that they were told. |
| [M38](../data/catalog.md#m38) User Satisfaction Score | B.8.3 | MEASURE 3.3 | Its feedback channel is a way for users to report problems. Ratings alone are weak evidence of that. |
| [M58](../data/catalog.md#m58) Incident Reporting Timeliness | B.8.4 | own reading | Measures whether incident reports were made on time. The crosswalk reaches this clause through other subcategories. |
| [M71](../data/catalog.md#m71) Corrective Action Completion | 10.2 | own reading | Counts corrective actions carried out on time. The crosswalk links this clause to a subcategory (MANAGE 2.3) that no metric here reaches. |
| E13 Risk treatment record | 8.3 | own reading | The clause repeats the risk treatment heading under operation, where treatment is carried out. The crosswalk reaches it through other subcategories. |

<!-- END GENERATED -->

## Method

1. **Clauses.** The numbers and headings of clauses 4 to 10 come from the [published contents page](https://www.din.de/de/mitwirken/normenausschuesse/nia/veroeffentlichungen/wdc-beuth:din21:376160445/toc-3516210/download) of ISO/IEC 42001:2023. Those of Annex B come from the crosswalk.
2. **The public crosswalk.** Its 281 rows were read into a table by a script. Two were left out because the clause number and the heading beside it belong to different clauses (MAP 1.4 to B.2.2, and GOVERN 3.2 to B.3.2).
3. **Linking.** Following the NIST route alone gives far too many pairs, since a clause such as B.5.4 is tied to 16 subcategories. A pair was kept only where the item clearly belongs under the clause's heading. Links with no route were added only where the heading fits, and each is marked as an own reading.
4. **Checking.** `tools/check_data.py` fails if a route does not hold on both sides, or if an own reading is not marked uncertain. The [summary tables](#summary-tables) are generated from the CSV files by `tools/build_crosswalk_summary.py`.

## Sources

Ids are from the [source registry](../sources/sources.csv).

- **S112** ISO/IEC 42001:2023, scope and contents page only
- **S113** Crosswalk from the NIST AI RMF to the final draft of ISO/IEC 42001, by Microsoft, [listed by NIST](https://airc.nist.gov/airmf-resources/crosswalks/)
- **S114** ISO Open Data, the file dated December 9, 2026: editions, status and scope of every standard on this page
- **S115** ISO/IEC 42006:2025, **S116** ISO/IEC 25059:2023, **S117** ISO/IEC 5259-2:2024 and **S76** ISO/IEC 25012:2008, scope only

## Related

- [NIST AI RMF crosswalk](README.md), whose links supply the routes used here
- [EU AI Act crosswalk](eu-ai-act-crosswalk.md): law, where this page covers voluntary standards
- [AI Management System (ISO/IEC 42001)](https://luispsalas.github.io/applied-ai-concepts/concepts/ai-management-system-iso-42001.html) in the Applied AI Concepts wiki: what the standard is and what certification does and does not show
