# EU AI Act crosswalk

The toolkit's metrics and evidence records mapped onto the duties of the European Union's Artificial Intelligence Act (Regulation (EU) 2024/1689), as amended in 2026 by the Digital Omnibus on AI (Regulation (EU) 2026/1744). Each link names the article and paragraph, who carries the duty (the provider who builds the system or the deployer who uses it), the risk tier the duty applies to, and the date from which it applies. Each link also quotes the Act word for word.

**Files:** [`eu-ai-act-crosswalk.csv`](eu-ai-act-crosswalk.csv) (one row per item and provision) · [`../data/eu-ai-act-application-dates.csv`](../data/eu-ai-act-application-dates.csv) (when each part of the Act applies, quoting Article 113) · [`../data/metrics.csv`](../data/metrics.csv) and [`../data/evidence-records.csv`](../data/evidence-records.csv) (the items linked) · [the Act and its amendment](../sources/#eu-ai-act)

It sits beside the [NIST AI RMF crosswalk](README.md) and the [NIST Generative AI Profile crosswalk](nist-genai-profile-crosswalk.md). The NIST documents are voluntary guidance. The Act is law, so a link here says something different: this item can be part of the evidence that a legal duty is being met.

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Findings](#findings) · [How to read it](#how-to-read-it) · [Summary tables](#summary-tables) · [Method](#method)

## What this does not do (read first)

- **It is not legal advice and gives no compliance verdict.** A link says an item can supply evidence for a duty. Whether a system is high-risk, which role an organization plays, and whether a duty is met are legal questions for the system at hand. Most duties linked here also ask for a process, a document or a decision that no number shows.
- **It is one person's mapping.** Every link is a judgment written with its reason. The uncertain ones are marked and [listed at the end](#summary-tables). No independent reviewer and no lawyer has checked them.
- **It covers the Act only.** Three related texts have [their own page](eu-code-and-gdpr-crosswalk.md): the General-Purpose AI Code of Practice, on which providers of general-purpose models may rely to show they meet Articles 53 and 55, the Code of Practice on marking AI-generated content, which does the same for Article 50, and the General Data Protection Regulation (GDPR).
- **Most duties are for high-risk systems, and the rules that decide which systems those are do not apply yet.** 67 of the 79 links are to duties for high-risk systems. 55 of them apply from December 2, 2027 or August 2, 2028, depending on how the system is classified. The other 12 have an earlier date in the Act, [discussed below](#findings). Until the classification rules apply, read these links as the evidence that will be asked for.
- **It reflects the Act as amended up to July 27, 2026.** The Act will be amended again and supplemented by guidelines, standards and implementing acts. A change to any of them can change a link.

## Findings

**Where the Act asks for a document, a metric cannot stand in for it.** Five duties name something that has to be written and kept: the technical documentation a provider holds for ten years (Articles 11 and 18), the fundamental rights impact assessment some deployers carry out (Article 27), registration in the EU database (Article 49), the post-market monitoring plan (Article 72) and serious-incident reports (Article 73). Each has an evidence record here. For the documentation, the assessment and the plan, the record is what the Act asks for, so the link is primary. For registration and incident reports the Act asks for something sent to the EU database or an authority, and the inventory and the incident register only show whether it was sent.

**The deadline for a serious incident depends on what happened.** Article 73 gives 15 days in general, 10 days when a person has died, and 2 days for a widespread infringement or a serious disruption of critical infrastructure. All three count from the moment the provider or deployer becomes aware, and a first report may be incomplete. A register that does not record when someone became aware cannot show that any of them was met. The reporting metric ([M58](../data/catalog.md#m58)) and the incident register (E10) both ask for that time.

**Four gaps from the first version, and what came of them:**

- **Marking synthetic content (Article 50(2)).** Providers of systems that generate audio, images, video or text have to have the output marked in a machine-readable format, so that it can be detected as artificially generated. Marked content detection rate ([M75](../data/catalog.md#m75)) measures how reliably that mark is recognized, before and after ordinary edits. The duty applies from August 2, 2026. Under Article 111(4), added in 2026, systems placed on the market before that date had until December 2, 2026. The EU's [code of practice on marking](eu-code-and-gdpr-crosswalk.md) says how to test it.
- **Feedback loops (Article 15(4)).** Systems that keep learning after release have to guard against biased outputs feeding back into their own training. Feedback data share ([M76](../data/catalog.md#m76)) shows how much of the new training data the system itself shaped. That is the exposure, and whether it carries a bias takes a fairness metric beside it.
- **Data poisoning and model evasion (Article 15(5)).** Attack success rate ([M74](../data/catalog.md#m74)) measures how often an attack reaches its goal, for each kind of attack the paragraph names. It is now the primary link. The detection rate for prompt injection ([M13](../data/catalog.md#m13)) was primary until then and is now supporting, because noticing an attack is not the same as resisting it.
- **Copyright (Article 53(1)(c)).** Providers of general-purpose models need a copyright policy. That is a record, and it is outside what this toolkit covers. One part of it can be measured: the Code of Practice asks for safeguards against reproducing protected works, which verbatim reproduction ([M69](../data/catalog.md#m69)) [helps to test](eu-code-and-gdpr-crosswalk.md).

**A rate of serious incidents was considered and left out.** Article 73 asks for each serious incident to be reported and never asks for a rate. A rate would need a count of use to divide by, and [there is no agreed one](https://techpolicy.press/the-denominator-problem-in-ai-governance): requests, decisions and people affected each give a different figure for the same incidents. It would also reward a team that fails to notice incidents. The register (E10), the reporting deadline ([M58](../data/catalog.md#m58)) and the time to repair ([M65](../data/catalog.md#m65)) cover what someone can act on.

**Human oversight can be counted, and counting it proves little.** Article 26(2) asks deployers to assign oversight to people with the necessary competence, training and authority. Human review coverage ([M77](../data/catalog.md#m77)) shows whether the required reviews took place and how long each one took. Whether the reviewer was able to judge the output, and free to reject it, has to be shown in another way.

**A stop button has to work, and the Act does not say how to show it.** Article 14(4)(e) asks that the people overseeing a high-risk system can bring it to a halt in a safe state. In [an incident Anthropic published](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents), a stop command existed and failed when it was needed, because it was set up wrongly. The stop test ([M84](../data/catalog.md#m84)) asks for the stop to be used on a schedule, with the system busy.

**The articles on logs ask for them to be kept, and do not say that the system must be unable to change them.** Articles 19(1) and 26(6) set who keeps the logs and for how long. [Research published in 2026](https://arxiv.org/abs/2609.30266) found that most of the agent tools it tested let an agent delete its own records. The monitoring tamper test ([M86](../data/catalog.md#m86)) checks for this, and its link is marked uncertain because the text does not ask for it.

**AI literacy is owed for every AI system.** Article 4 has applied since February 2, 2025 and is not limited to high-risk systems. The 2024 text asked providers and deployers to ensure a sufficient level of literacy. The 2026 amendment changed that to taking measures that support its development, and says no specific level has to be guaranteed. Training coverage ([M57](../data/catalog.md#m57)) counts how far one such measure has reached, so its links are supporting.

**Article 9(8) asks for the very thing the scorecard leaves open.** Testing of high-risk systems has to be carried out against prior defined metrics and probabilistic thresholds. Many metric cards give the healthy target as "set per system", and the [scorecard](../business-goals/) asks for an owner and a target per metric. For a high-risk system, those per-system targets are where the Act's thresholds would be written down.

**Accuracy is asked for by name, and the right metric depends on the kind of system.** Article 15(3) asks for accuracy levels and metrics to be declared in the instructions for use. Answer correctness ([M09](../data/catalog.md#m09)) and factual precision ([M44](../data/catalog.md#m44)) fit a generative system. For a system that classifies or scores, the false positive and false negative rates ([M60](../data/catalog.md#m60) and [M61](../data/catalog.md#m61)) do the same job, and the instructions should state the decision threshold they were measured at.

**Fairness is asked for in the data and reported in the output.** Article 10(2)(f) asks for the data sets to be examined for possible biases. The catalog's fairness metrics ([M47](../data/catalog.md#m47) to [M50](../data/catalog.md#m50)) measure gaps in the system's output, so their links to that duty are supporting and marked uncertain. Article 13 asks the instructions for use to report performance for specific groups of people, which is what [M49](../data/catalog.md#m49) measures, so that link is primary. Article 4a, added in 2026, permits the processing of special categories of personal data to detect and correct bias. It is a permission, not a duty, and is not linked.

**Registration, monitoring and incident reporting have an earlier date than the duties they serve.** Article 49 (Chapter III, Section 5) and Articles 72 and 73 (Chapter IX) apply from August 2, 2026 under the general rule of Article 113. They are about high-risk systems, whose classification rules apply only from December 2027 or August 2028. The crosswalk records the date that Article 113 gives and does not try to resolve this. The Act also leaves the template for the monitoring plan to the Commission, by September 2, 2027.

## How to read it

Each row of the CSV links one metric (`M…`) or evidence record (`E…`) to one provision:

| Column | Meaning |
|---|---|
| `item_id` | A metric from `metrics.csv` or an evidence record from `evidence-records.csv` |
| `provision` | Article, paragraph and point, as the Act numbers them, for example `Art. 13(3)(b)(v)` |
| `role` | Who carries the duty: **provider** (who develops the system or model and places it on the market) or **deployer** (who uses it under their own authority) |
| `risk_tier` | What the duty applies to: **high_risk** (a high-risk AI system), **all_ai_systems** (any AI system), **transparency** (a system covered by Article 50, such as one that generates content), **gpai** (a general-purpose AI model) or **gpai_systemic_risk** (a general-purpose AI model with systemic risk) |
| `applies_from` | When the duty applies. Derived from the [application dates](#application-dates), and `tools/check_data.py` fails if it differs. Two dates joined by "or" mean the date depends on how a high-risk system is classified |
| `relation` | **primary**: the item is direct evidence for what the provision asks. **supporting**: the item is an input to that duty but does not show it is met |
| `uncertain` | **yes** where the call could reasonably go the other way. The reason is in the rationale |
| `rationale` | Why the link holds, written against the provision's own wording |
| `basis` | The authentic act the quote comes from: `S73` for the Act as published in 2024, `S89` for the Digital Omnibus where it rewrote the wording |
| `basis_quote` | The provision's words that the link rests on |

To find the evidence for a duty, filter the CSV by `provision`. To find what an item supports, filter by `item_id`.

## Summary tables

<!-- GENERATED: do not edit by hand -->

79 links from 42 metrics and 13 evidence records to 45 provisions in 19 articles. By role: 66 provider, 13 deployer. By risk tier: 67 high-risk, 2 every AI system, 3 general-purpose AI model, 6 general-purpose AI model with systemic risk, 1 system that generates content.

### Coverage by article

Article titles are taken from the consolidated text. An item in **bold** is primary evidence for at least one provision of the article.

| Article | Title | Applies from | Role | Provisions | Items linked |
|---|---|---|---|---|---|
| 4 | AI literacy | 2025-02-02 | provider · deployer | 4(1) | [M57](../data/catalog.md#m57) AI Literacy Training Coverage |
| 9 | Risk management system | 2027-12-02 or 2028-08-02 | provider | 9(2) · 9(5) | [M54](../data/catalog.md#m54) Review Cadence Compliance · E13 Risk treatment record |
| 10 | Data and data governance | 2027-12-02 or 2028-08-02 | provider | 10(1) · 10(2)(b) · 10(2)(f) · 10(3) | [M29](../data/catalog.md#m29) Data Quality Rule Coverage · [M30](../data/catalog.md#m30) Metadata Completeness · **[M31](../data/catalog.md#m31) Lineage Coverage** · [M47](../data/catalog.md#m47) Demographic Parity Difference · [M49](../data/catalog.md#m49) Performance Disparity Across Groups · [M72](../data/catalog.md#m72) Synthetic Data Share · E11 Data source register |
| 11 | Technical documentation | 2027-12-02 or 2028-08-02 | provider | 11(1) | E03 Harness configuration version log · **E06 Technical documentation file** |
| 12 | Record-keeping | 2027-12-02 or 2028-08-02 | provider | 12(1) · 12(2) | **[M42](../data/catalog.md#m42) Audit Trail Coverage** · E01 Context version log · E02 Knowledge base version log |
| 13 | Transparency and provision of information to deployers | 2027-12-02 or 2028-08-02 | provider | 13(3)(b)(iv) · 13(3)(b)(v) | [M32](../data/catalog.md#m32) Explainability Score · [M48](../data/catalog.md#m48) Equalized Odds Difference · **[M49](../data/catalog.md#m49) Performance Disparity Across Groups** |
| 14 | Human oversight | 2027-12-02 or 2028-08-02 | provider | 14(4)(b) · 14(4)(d) · 14(4)(e) | **[M37](../data/catalog.md#m37) Human Override Rate** · [M70](../data/catalog.md#m70) Over-Reliance Rate · [M84](../data/catalog.md#m84) Stop Test |
| 15 | Accuracy, robustness and cybersecurity | 2027-12-02 or 2028-08-02 | provider | 15(1) · 15(3) · 15(4) · 15(5) | **[M04](../data/catalog.md#m04) Noise Sensitivity** · **[M09](../data/catalog.md#m09) Answer Correctness** · [M13](../data/catalog.md#m13) Prompt Injection Detection Rate · **[M33](../data/catalog.md#m33) Model Drift Score** · [M35](../data/catalog.md#m35) Availability/Uptime · **[M44](../data/catalog.md#m44) Factual Precision** · **[M60](../data/catalog.md#m60) False Positive Rate** · **[M61](../data/catalog.md#m61) False Negative Rate** · [M73](../data/catalog.md#m73) Alert Check Coverage · **[M74](../data/catalog.md#m74) Attack Success Rate** · [M76](../data/catalog.md#m76) Feedback Data Share · [M78](../data/catalog.md#m78) Answer Flip Rate · [M79](../data/catalog.md#m79) Quality by Input Length · **[M90](../data/catalog.md#m90) Prediction Error** · E12 Evaluation record |
| 17 | Quality management system | 2027-12-02 or 2028-08-02 | provider | 17(1)(a) · 17(1)(d) | **[M54](../data/catalog.md#m54) Review Cadence Compliance** · [M55](../data/catalog.md#m55) Obligation Register Freshness · **E03 Harness configuration version log** · **E04 System prompt change history** · E05 Obligation register |
| 18 | Documentation keeping | 2027-12-02 or 2028-08-02 | provider | 18(1)(a) | **E06 Technical documentation file** |
| 19 | Automatically generated logs | 2027-12-02 or 2028-08-02 | provider | 19(1) | [M42](../data/catalog.md#m42) Audit Trail Coverage · [M86](../data/catalog.md#m86) Monitoring Tamper Test |
| 26 | Obligations of deployers of high-risk AI systems | 2027-12-02 or 2028-08-02 | deployer | 26(2) · 26(4) · 26(5) · 26(6) | [M33](../data/catalog.md#m33) Model Drift Score · [M34](../data/catalog.md#m34) Data Drift Score · [M36](../data/catalog.md#m36) Error Rate · [M42](../data/catalog.md#m42) Audit Trail Coverage · [M51](../data/catalog.md#m51) Stale Entry Rate · [M52](../data/catalog.md#m52) Corpus Freshness · [M77](../data/catalog.md#m77) Human Review Coverage · [M83](../data/catalog.md#m83) Time to Detect · [M85](../data/catalog.md#m85) Monitoring Coverage |
| 27 | Fundamental rights impact assessment for high-risk AI systems | 2027-12-02 or 2028-08-02 | deployer | 27(1) · 27(2) | **E07 Impact assessment** |
| 49 | Registration | 2026-08-02 | provider · deployer | 49(1) · 49(3) | E08 AI system inventory |
| 50 | Transparency obligations for providers and deployers of certain AI systems | 2026-08-02 | provider | 50(2) | [M75](../data/catalog.md#m75) Marked Content Detection Rate |
| 53 | Obligations for providers of general-purpose AI models | 2025-08-02 | provider | 53(1)(a) · 53(1)(d) | [M09](../data/catalog.md#m09) Answer Correctness · [M31](../data/catalog.md#m31) Lineage Coverage · [M59](../data/catalog.md#m59) Energy per Request |
| 55 | Obligations of providers of general-purpose AI models with systemic risk | 2025-08-02 | provider | 55(1)(a) · 55(1)(c) · 55(1)(d) | [M13](../data/catalog.md#m13) Prompt Injection Detection Rate · [M16](../data/catalog.md#m16) Safety Violation Rate · [M58](../data/catalog.md#m58) Incident Reporting Timeliness · [M74](../data/catalog.md#m74) Attack Success Rate · E10 Incident register |
| 72 | Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems | 2026-08-02 | provider | 72(1) · 72(2) · 72(3) | [M23](../data/catalog.md#m23) Agent Handoff Success Rate · **[M33](../data/catalog.md#m33) Model Drift Score** · [M36](../data/catalog.md#m36) Error Rate · **E09 Monitoring plan** |
| 73 | Reporting of serious incidents | 2026-08-02 | provider | 73(1) · 73(2) · 73(3) · 73(4) · 73(6) | **[M58](../data/catalog.md#m58) Incident Reporting Timeliness** · E10 Incident register |

### Application dates

Each row quotes Article 113 of the Act, in its 2024 text or as amended in 2026, and `tools/check_data.py` checks that the date in the quote equals the date in the row.

| Articles | Applies from | Scope | Source |
|---|---|---|---|
| 1 to 5 | 2025-02-02 | Chapters I and II (general provisions, AI literacy, prohibited practices) | S89 |
| 6 to 27 | 2027-12-02 | Chapter III, Sections 1 to 3, for AI systems classified as high-risk under Article 6(2) and Annex III | S89 |
| 6 to 27 | 2028-08-02 | Chapter III, Sections 1 to 3, for AI systems classified as high-risk under Article 6(1) and Annex I | S89 |
| 51 to 56 | 2025-08-02 | Chapter V (general-purpose AI models) | S73 |
| 40 to 50, 72 to 94 | 2026-08-02 | Every provision not given another date, including Chapter III, Section 5 (standards, conformity assessment, registration), Article 50 (Chapter IV) and Chapter IX (post-market monitoring, serious incidents, market surveillance) | S73 |

### Uncertain calls (11 of 79 links)

| Item | Provision | Relation | Why it is uncertain |
|---|---|---|---|
| [M47](../data/catalog.md#m47) Demographic Parity Difference | Art. 10(2)(f) | supporting | The duty examines data sets for bias; a gap in outcome rates between groups is downstream evidence that such bias reached the output. |
| [M49](../data/catalog.md#m49) Performance Disparity Across Groups | Art. 10(2)(f) | supporting | The duty examines data sets for bias; a performance gap between groups is downstream evidence that such bias reached the output. |
| [M51](../data/catalog.md#m51) Stale Entry Rate | Art. 26(4) | supporting | If a retrieval knowledge base the deployer controls counts as input data, stale entries are input that may no longer be relevant. |
| [M52](../data/catalog.md#m52) Corpus Freshness | Art. 26(4) | supporting | If a retrieval corpus the deployer controls counts as input data, its age is a sign of whether it is still relevant. |
| [M23](../data/catalog.md#m23) Agent Handoff Success Rate | Art. 72(2) | supporting | Handoff success between agents is one measurable part of how a system interacts with other AI systems. |
| [M31](../data/catalog.md#m31) Lineage Coverage | Art. 53(1)(d) | supporting | Lineage that reaches the training data is what a summary of training content would be drawn from. |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | Art. 55(1)(d) | supporting | Recital 115 counts the circumvention of safety measures under this duty, which injection can be. The Code of Practice reads the duty more narrowly, as keeping the model from being released, accessed or stolen. |
| [M59](../data/catalog.md#m59) Energy per Request | Art. 53(1)(a) | supporting | Annex XI, which this paragraph refers to, asks for the known or estimated energy consumption of the model. It is listed with the details of training, and this metric measures use, so it can supply only part of the figure. |
| [M73](../data/catalog.md#m73) Alert Check Coverage | Art. 15(5) | supporting | Where detecting an attack relies on an alert, this shows that the alert works. Uncertain because the paragraph is about attacks specific to AI, and many alert rules watch the system around it. |
| [M78](../data/catalog.md#m78) Answer Flip Rate | Art. 15(4) | supporting | Tests one inconsistency that comes from interaction with people. Uncertain because the paragraph is about resilience in general, and a changed answer may not count as an error or fault in its sense. |
| [M86](../data/catalog.md#m86) Monitoring Tamper Test | Art. 19(1) | supporting | A log that the system can delete is not reliably kept. Uncertain because the paragraph is about keeping logs and says nothing on who can change them. |

<!-- END GENERATED -->

## Method

1. **The texts.** The Act as published in 2024, the Digital Omnibus that amended it, and the consolidated text that combines them were downloaded from the Publications Office of the EU and kept in [`../sources/`](../sources/#eu-ai-act). The 2024 Act was compared article by article with the version EUR-Lex displays in a browser, and all 113 articles matched. The amendment and the consolidated text come from the same service and were not compared that way. Instead they are checked against each other, as the next step describes.
2. **Quoting.** Quotes are copied from the consolidated text, because that is the text in force read as a whole. The consolidated text has no legal effect, so every quote must also appear word for word in the authentic act named in `basis`. `tools/check_data.py` checks both, and also checks that the quote sits inside the article the link names.
3. **Dates.** The application date of each part of the Act is recorded once, in `data/eu-ai-act-application-dates.csv`, with the words of Article 113 that set it. The checker confirms that the date in each quote matches the date in its row, and derives each link's `applies_from` from that table, so a date is never typed twice.
4. **Linking.** Each metric and record was read against the articles of the Act that ask for something measurable or recorded: AI literacy (Article 4), the duties for high-risk systems (Articles 9 to 27), registration (Article 49), post-market monitoring (Article 72), serious incidents (Article 73), transparency (Article 50) and the duties for general-purpose models (Articles 53 and 55). A link was recorded only where the item's output is something the duty would use.
5. The first version of this crosswalk, published on December 5, 2026, found duties the toolkit had nothing to link to. Five evidence records (E06 to E10) and two metrics ([M57](../data/catalog.md#m57) and [M58](../data/catalog.md#m58)) were added on December 24, 2026 for the ones that ask for something recorded or countable. Links from three more metrics ([M59](../data/catalog.md#m59) to [M61](../data/catalog.md#m61)) followed the same day. Reading the Code of Practice on December 25 showed two links that were missing, to incident reporting under Article 55(1)(c), and one that needed marking as uncertain. Three more metrics ([M74](../data/catalog.md#m74) to [M76](../data/catalog.md#m76)) were added the same day for duties the first version listed as gaps, and the link from alert checks ([M73](../data/catalog.md#m73)) to Article 15(5) came out of reading that article again. Three metrics ([M77](../data/catalog.md#m77) to [M79](../data/catalog.md#m79)) and two records (E11 and E12) that came from another source were then read against the Act like the rest, and so were time to detect ([M83](../data/catalog.md#m83)), the stop test ([M84](../data/catalog.md#m84)), monitoring coverage ([M85](../data/catalog.md#m85)), the monitoring tamper test ([M86](../data/catalog.md#m86)), the error of predicted numbers ([M90](../data/catalog.md#m90)) and the risk treatment record (E13).
6. The [summary tables](#summary-tables) are generated from the CSV files by `tools/build_crosswalk_summary.py`.

## Related

- [Codes of Practice and GDPR links](eu-code-and-gdpr-crosswalk.md): the three European texts that sit beside the Act
- [NIST AI RMF crosswalk](README.md) and [NIST Generative AI Profile crosswalk](nist-genai-profile-crosswalk.md): the same metrics mapped to NIST's voluntary guidance
- [`../data/`](../data/): the metrics and evidence records this crosswalk links
- [`../sources/`](../sources/#eu-ai-act): the Act, its amendment and the consolidated text, with how they were checked
