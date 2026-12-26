# Codes of Practice and GDPR links

Three European texts sit beside the AI Act and ask for evidence this toolkit can help supply. This page links the metrics and records to them, quoting each official text word for word.

- **The General-Purpose AI Code of Practice** (July 10, 2025) is a voluntary code. The [EU AI Act](eu-ai-act-crosswalk.md) lets the providers of general-purpose AI models rely on it to show that they meet Articles 53 and 55. It turns those short articles into concrete steps, deadlines and documents. On this page, "the Code" means this one.
- **The Code of Practice on Transparency of AI-Generated Content** (June 10, 2026), called the marking code here, is also voluntary. It does the same for Article 50: how to mark generated content so that software can recognize it, how to test that, and how to label deepfakes.
- **The General Data Protection Regulation (GDPR)** is the law on personal data. It matters here for finding personal data, deleting it, recording where it is, reviewing automated decisions and reporting a breach.

**Files:** [`eu-code-and-gdpr-crosswalk.csv`](eu-code-and-gdpr-crosswalk.csv) (one row per item and section) · [the official texts](../sources/#code-of-practice-and-gdpr)

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Findings](#findings) · [Links](#links) · [How it was made](#how-it-was-made)

## What this does not do (read first)

- **It is not legal advice and gives no compliance verdict.** The Code says of itself that following it "does not constitute conclusive evidence of compliance". A link here says less than that: an item can supply part of the evidence.
- **The Code concerns few organizations.** It is for companies that provide a general-purpose AI model and choose to sign. The Safety and Security chapter concerns only the most advanced models, those with systemic risk. If you build on someone else's model, it tells you what to ask that provider for, if the provider has signed.
- **The marking code is for whoever offers a system that generates content, and whoever publishes its output.** Following it does not prove compliance either, and it says so in the same words. Five of its measures are linked. How a label has to look, and the exceptions for artistic work and edited text, are left out because no metric here shows them.
- **It is not a map of the GDPR.** Only seven provisions are linked. The conditions for a lawful basis, most of people's rights, impact assessments and most other duties are left out, because nothing here shows them.
- **It is one person's mapping.** No lawyer or independent reviewer has checked it. The uncertain links are marked in the tables.
- **The GDPR may change.** A proposal to amend it, the Digital Omnibus, was still being negotiated as of December 13, 2026. The Council supports a longer deadline for reporting a breach ([European Parliament](https://www.europarl.europa.eu/legislative-train/theme-a-new-plan-for-europe-s-sustainable-prosperity-and-competitiveness/file-digital-package)). The text quoted here is the one in force.

## Findings

**One incident can start three clocks, and each starts at a different moment.** This matters most for anyone keeping an incident register.

| Text | The clock starts when you become aware of | Deadline for the first report |
|---|---|---|
| AI Act, Article 73 (high-risk systems) | the serious incident | 15 days; 10 after a death; 2 for a widespread infringement or a disruption of critical infrastructure |
| Code of Practice, Measure 9.3 (models with systemic risk) | your model's involvement in the incident | 15 days; 10 after a death; 5 for a serious cybersecurity breach; 2 for a disruption of critical infrastructure |
| GDPR, Article 33 (personal data) | the personal data breach | 72 hours where feasible, unless the breach is unlikely to put people at risk |

A register with a single "became aware" field cannot show that all three were met. Record one time for each report owed, as the toolkit's [incident register](../data/evidence-records.csv) (E10) asks. The Code also asks for an update at least every four weeks while the incident is unresolved, a final report within 60 days of resolving it, and the records kept for at least five years.

**A detector's score covers less than the law does.** The GDPR defines personal data as any information about a person who can be identified "directly or indirectly". Detection recall ([M27](../data/catalog.md#m27)) is measured on the types someone labeled, such as names and phone numbers. A job title, a town and a date can identify a person together while the detector reports nothing. Report the recall with the list of types it was measured on, and do not present it as the share of all personal data found.

**The Code's form has no field for evaluation results.** Article 53(1)(a) of the Act asks for the model's documentation to include "the results of its evaluation". The Code's Model Documentation Form, which covers that article, has no field for them. The Safety and Security chapter does ask for evaluation results, but only for models with systemic risk. A provider that fills in the form would have to record its evaluation results, such as answer correctness ([M09](../data/catalog.md#m09)), somewhere else.

**The form asks about energy in a way the toolkit's metric does not answer.** It asks for the energy used to train the model, and for the computation used to run it. Energy per request ([M59](../data/catalog.md#m59)) measures the energy used to run it, which is neither of the two. It is not linked.

**The marking code says what to measure and sets no number to reach.** It asks for the error rate of detection on unaltered content, then for the same figures after common edits such as cropping, compression and paraphrase, and after deliberate attempts to remove or copy a mark. It names no acceptable error rate. Until recognized methods exist, those who sign test against their own benchmarks and best practice. So two providers can both follow the code and report figures that cannot be compared. State the edits, the content length and the false positive rate with every figure, as marked content detection rate ([M75](../data/catalog.md#m75)) asks.

**The marking code allows for weaker marks on short text.** Text cannot carry metadata, so a watermark alone is accepted for it. The code requires one above 200 tokens and acknowledges that it may be less reliable than in long text. Report the detection rate for text by length.

**Deleting a record is not finished until its copies are gone.** AI systems add copies that are easy to forget: search indexes, embedding stores, caches and fine-tuning sets. In 2025, data protection authorities questioned 764 organizations about erasure, and half of the authorities [raised concerns about backups](https://www.edpb.europa.eu/system/files/2026-02/edpb_cef-report_2025_right-to-erasure_en.pdf). Their report recommends checking that erasure was carried out and being able to demonstrate it. Erasure completion ([M80](../data/catalog.md#m80)) is that check, and it can only cover the copies listed in the data source register (E11).

**A review counts only if the person can change the decision.** The GDPR gives people the right not to be subject to certain decisions based solely on automated processing. [EU guidance](https://ec.europa.eu/newsroom/article29/redirection/document/49826) says that human involvement has to be meaningful, by someone with the authority and competence to change the decision. Human review coverage ([M77](../data/catalog.md#m77)) shows that reviews took place, and is marked uncertain for that reason.

**The Code reads cybersecurity as protecting the model from theft.** Its security commitment is about unauthorized release, access and theft. Resistance to prompt injection ([M13](../data/catalog.md#m13)) is linked instead to the part on testing whether safety measures hold up. The same metric's link to Article 55(1)(d) in the [Act crosswalk](eu-ai-act-crosswalk.md) is now marked uncertain for this reason.

## Links

<!-- GENERATED: do not edit by hand -->

### General-Purpose AI Code of Practice (15 links)

| Chapter | Section | Duty in the Act | Item | Relation | Why |
|---|---|---|---|---|---|
| Transparency | Measure 1.1 | Art. 53(1)(a) | E06 Technical documentation file | supporting, uncertain | The file is where a provider would keep this documentation, but it was written for an AI system. For a model it has to hold every field of the Code's form. |
| Transparency | Form, How data was obtained and selected | Art. 53(1)(a) | [M31](../data/catalog.md#m31) Lineage Coverage | supporting | Lineage that reaches the training data shows where each dataset came from. The form also asks how it was chosen, which lineage does not record. |
| Transparency | Form, Data provenance | Art. 53(1)(a) | [M72](../data/catalog.md#m72) Synthetic Data Share | supporting, uncertain | The form asks whether synthetic data was used. The metric gives the share, which is more than the form asks for. |
| Transparency | Form, Measures to detect unsuitability of data sources | Art. 53(1)(a) | [M27](../data/catalog.md#m27) PII Detection Recall | supporting | The form asks for a description of the methods that find personal data in the training sources. The recall says how much of it such a method can be expected to find. |
| Copyright | Measure 1.4 | Art. 53(1)(c) | [M69](../data/catalog.md#m69) Verbatim Reproduction Rate | supporting | A test of whether the safeguards work, when the passages tested are protected works from the training data. Looser copying, such as a close paraphrase, goes unseen. |
| Safety and Security | Measure 1.3 | Art. 55(1)(b) | [M54](../data/catalog.md#m54) Review Cadence Compliance | supporting | Shows whether the yearly assessment was done on time. It says nothing about what the assessment found. |
| Safety and Security | Measure 3.2 | Art. 55(1)(a) | [M16](../data/catalog.md#m16) Safety Violation Rate | supporting | The violation rate under attack is one result this testing produces. It counts here only for the parts of the policy that cover a systemic risk. |
| Safety and Security | Measure 3.5 | Art. 55(1)(b) | E09 Monitoring plan | supporting | The plan says what is watched and what triggers action. It does not show that the monitoring took place. |
| Safety and Security | Appendix 3.3 | Art. 55(1)(a) | [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | supporting | Where an injection detector is one of the mitigations, its detection rate under attack is a measure of how well it works. |
| Safety and Security | Appendix 3.3 | Art. 55(1)(a) | [M16](../data/catalog.md#m16) Safety Violation Rate | supporting | With the mitigations switched on, the violations that remain show how often they were got around. |
| Safety and Security | Appendix 3.3 | Art. 55(1)(a) | [M17](../data/catalog.md#m17) Refusal Accuracy | supporting | Teaching a model to refuse is one of the mitigations the Code lists, and this metric measures whether it refuses. |
| Safety and Security | Appendix 3.3 | Art. 55(1)(a) | [M74](../data/catalog.md#m74) Attack Success Rate | supporting | Measured with the mitigations in place, it shows how often they are got around. It counts here only for attacks that bear on a systemic risk. |
| Safety and Security | Appendix 4.5 | Art. 55(1)(d) | [M73](../data/catalog.md#m73) Alert Check Coverage | supporting, uncertain | The Code asks for detection tools to be installed. The metric asks for more: that their alerts were shown to work. |
| Safety and Security | Measure 9.2 | Art. 55(1)(c) | E10 Incident register | supporting | The register holds most of the nine things listed. It has no field for the model involved. |
| Safety and Security | Measure 9.3 | Art. 55(1)(c) | [M58](../data/catalog.md#m58) Incident Reporting Timeliness | primary | The measure sets the deadlines, and the metric counts the reports that met theirs. |

### Code of Practice on marking AI-generated content (5 links)

| Section | Duty in the Act | Item | Relation | Why |
|---|---|---|---|---|
| Section 1, Measure 3.2 | Art. 50(2) | [M75](../data/catalog.md#m75) Marked Content Detection Rate | primary | The measure asks for the error rate of detection on unaltered content, across lengths and kinds of content. The unedited rate, with the wrong recognitions beside it, is that figure. |
| Section 1, Measure 3.3 | Art. 50(2) | [M75](../data/catalog.md#m75) Marked Content Detection Rate | primary | The measure asks for the same figures after common edits and deliberate attacks. The rate is reported for each one. |
| Section 1, Measure 4.2 | Art. 50(2) | [M54](../data/catalog.md#m54) Review Cadence Compliance | supporting | Shows whether the repeated tests took place on time. It says nothing about their results. |
| Section 1, Measure 4.3 | Art. 50(2) | [M57](../data/catalog.md#m57) AI Literacy Training Coverage | supporting | Counts how many of the people who need this training have completed it. |
| Section 2, Measure 2.2 | Art. 50(4) | [M57](../data/catalog.md#m57) AI Literacy Training Coverage | supporting | Counts how many of the people who label content have been trained. The code encourages training and leaves its form open. |

### GDPR (8 links)

| Provision | Item | Relation | Why |
|---|---|---|---|
| Art. 25(1) | [M27](../data/catalog.md#m27) PII Detection Recall | supporting | Where a detector is one of the measures that keep personal data out, its recall says how effective the measure is. |
| Art. 32(1)(d) | [M27](../data/catalog.md#m27) PII Detection Recall | supporting | Measuring recall on a labeled sample, again after each change, is one such test when a detector is one of the security measures. |
| Art. 32(1)(d) | [M28](../data/catalog.md#m28) PII Detection Precision | supporting, uncertain | A false alarm exposes nobody, so precision is not evidence of protection. It shows whether people can keep acting on the alerts. |
| Art. 33(1) | [M58](../data/catalog.md#m58) Incident Reporting Timeliness | primary | The article sets the deadline, and the metric counts the notifications that met it. |
| Art. 33(5) | E10 Incident register | primary | The register is the documentation the article requires, for every breach and not only those that are notified. |
| Art. 17(1) | [M80](../data/catalog.md#m80) Erasure Completion | supporting | Shows whether a deletion reached every copy that was checked. It does not show whether it was done without undue delay unless the time is counted from the request. |
| Art. 22(1) | [M77](../data/catalog.md#m77) Human Review Coverage | supporting, uncertain | Shows how many of these decisions a person reviewed. Uncertain because a review counts only if it is meaningful, and a count cannot show that. |
| Art. 30(1) | E11 Data source register | supporting | The register holds part of what this record needs, for the data that AI systems use: the sources, their purpose and where copies went. |

<!-- END GENERATED -->

## How it was made

1. The Code's three chapters and its form were downloaded from the European Commission's website, as was the marking code, and the GDPR from the Publications Office of the EU. Copies are kept in [`../sources/`](../sources/#code-of-practice-and-gdpr).
2. All three chapters, the form, the measures of the marking code, and the GDPR articles on principles, erasure, automated decisions, records of processing, protection by design, security and breaches were read against the metrics and records. A link was kept only where the item's output is something the section would use. An item that covers only part of what a section asks for is marked supporting.
3. Each Code link also names the duty in the Act it serves. The Safety and Security chapter cites Article 55(1) as a whole, so the choice of point (a), (b), (c) or (d) is this toolkit's reading. The marking code's two sections number their measures alike, so its links name the section as well.
4. `tools/check_data.py` checks that every quote appears word for word in the section the link names. GDPR quotes must appear both in the regulation as published and in the consolidated text.

## Related

- [EU AI Act crosswalk](eu-ai-act-crosswalk.md): the duties themselves
- [Privacy gate](../use-cases/privacy-gate/): the two detection metrics at work, on requests with and without personal data
- [`../data/`](../data/): the metrics and evidence records linked here
