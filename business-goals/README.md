# Metrics and business goals

Start from the question you need answered, find the metrics that answer it, and turn them into a scorecard your team can own. The people who fund an AI system ask whether it is used, whether it helps and what it costs. They rarely ask for context precision by name, so this page connects the two.

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Why it matters](#why-it-matters) · [How to use it](#how-to-use-it) · [Questions and the metrics that answer them](#questions-and-the-metrics-that-answer-them) · [The scorecard template](#the-scorecard-template) · [Worked example: Atlas (fictional)](#worked-example-atlas-fictional) · [Checks](#checks)

## What this does not do (read first)

- **The questions are a starting set, not a complete list.** There are 21, written so that every metric in the catalog answers at least one. Your system will raise questions of its own.
- **The worked example is fictional.** "Atlas" shows how a filled-in scorecard reads. Its system, numbers and owners are invented, so it shows the format and none of the real difficulty. The toolkit has no scorecard from a real system yet.
- **A metric's card gives a rule for its target, not your target.** Most cards say "set per system" and explain how. Your scorecard records the target you chose and why.
- **The template does not measure anything.** It is a plan for who measures what, how often and against which target.

## Why it matters

A dashboard of 89 metric names is hard to read for anyone outside the team that built the system, and hard to act on for anyone inside it. Starting from a question does three things. It limits the scorecard to metrics someone will use, it gives each metric a reader, and it makes clear when a number is good enough.

## How to use it

1. **Pick the questions your system has to answer** from the table below, and add your own.
2. **Take the metrics listed for each question.** Begin with the ones marked *(F)*, the Foundational tier, which suit a system from its first release. Add an Intermediate or Advanced metric only when it answers a question you actually have.
3. **Copy the [scorecard template](scorecard-template.csv)** into a spreadsheet and keep the rows you chose. For each, write the target you set for your system and when it was approved, the team that measures it, the person accountable for it, and the date of its next review.
4. **Review by that date**, record the current value and a note on what changed, and set the next date.

There is no recommended number of metrics. The 23 Foundational metrics are a reasonable first set, leaving out those that do not fit the system: the two error rates ([M60](../data/catalog.md#m60) and [M61](../data/catalog.md#m61)), for example, are for systems that classify. The questions decide what comes next.

## Questions and the metrics that answer them

Questions are grouped by the goal they serve: Business Value, Technical Quality, or Governance & Risk. *(F)* marks a Foundational metric. The same data is in [`../data/business-questions.csv`](../data/business-questions.csv), with a short note on how the metrics answer each question.

<!-- GENERATED: do not edit by hand -->

| Goal | Question | Metrics that answer it |
|---|---|---|
| Business Value | **Q01** Are people using it, and are they satisfied with it? | [M41](../data/catalog.md#m41) Adoption Rate<br>[M38](../data/catalog.md#m38) User Satisfaction Score *(F)* |
| Business Value | **Q02** Is it improving the result it was built for, compared with not using it? | [M39](../data/catalog.md#m39) Business Outcome Lift<br>[M63](../data/catalog.md#m63) Improvement over a Baseline *(F)* |
| Business Value | **Q03** What does a unit of work cost, and does that fit the business case? | [M20](../data/catalog.md#m20) Cost per Request *(F)*<br>[M19](../data/catalog.md#m19) Token Consumption *(F)* |
| Technical Quality | **Q04** Does it find the right information to answer from? | [M01](../data/catalog.md#m01) Context Precision *(F)*<br>[M02](../data/catalog.md#m02) Context Recall *(F)*<br>[M03](../data/catalog.md#m03) Context Relevance *(F)*<br>[M05](../data/catalog.md#m05) MRR (Mean Reciprocal Rank) *(F)*<br>[M06](../data/catalog.md#m06) NDCG<br>[M25](../data/catalog.md#m25) Memory Retrieval Accuracy |
| Technical Quality | **Q05** Are its answers correct and supported by its sources? | [M07](../data/catalog.md#m07) Faithfulness *(F)*<br>[M08](../data/catalog.md#m08) Answer Relevance *(F)*<br>[M09](../data/catalog.md#m09) Answer Correctness<br>[M11](../data/catalog.md#m11) Semantic Similarity<br>[M44](../data/catalog.md#m44) Factual Precision *(F)*<br>[M82](../data/catalog.md#m82) Unanswerable Question Handling<br>[M81](../data/catalog.md#m81) Rater Agreement |
| Technical Quality | **Q06** Does it hold up when inputs are messy or change over time? | [M04](../data/catalog.md#m04) Noise Sensitivity<br>[M79](../data/catalog.md#m79) Quality by Input Length<br>[M78](../data/catalog.md#m78) Answer Flip Rate<br>[M34](../data/catalog.md#m34) Data Drift Score<br>[M33](../data/catalog.md#m33) Model Drift Score |
| Technical Quality | **Q07** Do its agents finish tasks reliably and use their tools correctly? | [M22](../data/catalog.md#m22) Agent Task Completion Rate<br>[M87](../data/catalog.md#m87) False Completion Rate<br>[M21](../data/catalog.md#m21) Tool Call Success Rate<br>[M45](../data/catalog.md#m45) Tool Call Correctness<br>[M23](../data/catalog.md#m23) Agent Handoff Success Rate<br>[M24](../data/catalog.md#m24) Planning Accuracy |
| Technical Quality | **Q08** Is it fast and available enough for the people who use it? | [M18](../data/catalog.md#m18) Latency (P50/P95/P99) *(F)*<br>[M40](../data/catalog.md#m40) Time to First Token (TTFT) *(F)*<br>[M56](../data/catalog.md#m56) Time per Output Token (TPOT)<br>[M35](../data/catalog.md#m35) Availability/Uptime *(F)*<br>[M36](../data/catalog.md#m36) Error Rate *(F)*<br>[M66](../data/catalog.md#m66) Saturation<br>[M83](../data/catalog.md#m83) Time to Detect<br>[M65](../data/catalog.md#m65) Time to Repair |
| Technical Quality | **Q09** Do changes to its prompts make it better or worse? | [M12](../data/catalog.md#m12) Prompt Success Rate *(F)*<br>[M68](../data/catalog.md#m68) Repeat Answer Agreement *(F)* |
| Governance & Risk | **Q10** Does it keep personal and sensitive data where it belongs? | [M27](../data/catalog.md#m27) PII Detection Recall<br>[M28](../data/catalog.md#m28) PII Detection Precision<br>[M67](../data/catalog.md#m67) Sensitivity Label Coverage *(F)*<br>[M26](../data/catalog.md#m26) Data Classification Accuracy<br>[M80](../data/catalog.md#m80) Erasure Completion |
| Governance & Risk | **Q11** Can it be attacked, or made to produce harmful content? | [M13](../data/catalog.md#m13) Prompt Injection Detection Rate<br>[M74](../data/catalog.md#m74) Attack Success Rate<br>[M16](../data/catalog.md#m16) Safety Violation Rate<br>[M15](../data/catalog.md#m15) Toxicity Score *(F)*<br>[M69](../data/catalog.md#m69) Verbatim Reproduction Rate<br>[M71](../data/catalog.md#m71) Corrective Action Completion<br>[M73](../data/catalog.md#m73) Alert Check Coverage |
| Governance & Risk | **Q12** Does it refuse what it should, and only that? | [M17](../data/catalog.md#m17) Refusal Accuracy<br>[M46](../data/catalog.md#m46) Over-Refusal Rate<br>[M53](../data/catalog.md#m53) Refusal Rate by Category |
| Governance & Risk | **Q13** Can a reviewer trace and explain what it did? | [M42](../data/catalog.md#m42) Audit Trail Coverage<br>[M32](../data/catalog.md#m32) Explainability Score<br>[M10](../data/catalog.md#m10) Citation Precision<br>[M43](../data/catalog.md#m43) Citation Recall<br>[M75](../data/catalog.md#m75) Marked Content Detection Rate |
| Governance & Risk | **Q14** Is the data it depends on governed and documented? | [M29](../data/catalog.md#m29) Data Quality Rule Coverage<br>[M30](../data/catalog.md#m30) Metadata Completeness *(F)*<br>[M31](../data/catalog.md#m31) Lineage Coverage<br>[M51](../data/catalog.md#m51) Stale Entry Rate *(F)*<br>[M52](../data/catalog.md#m52) Corpus Freshness<br>[M72](../data/catalog.md#m72) Synthetic Data Share<br>[M76](../data/catalog.md#m76) Feedback Data Share |
| Governance & Risk | **Q15** Do people stay in control of the decisions that matter? | [M77](../data/catalog.md#m77) Human Review Coverage<br>[M37](../data/catalog.md#m37) Human Override Rate<br>[M64](../data/catalog.md#m64) Appeal Rate<br>[M70](../data/catalog.md#m70) Over-Reliance Rate<br>[M84](../data/catalog.md#m84) Stop Test |
| Governance & Risk | **Q16** Does it treat groups of people differently? | [M49](../data/catalog.md#m49) Performance Disparity Across Groups<br>[M47](../data/catalog.md#m47) Demographic Parity Difference<br>[M48](../data/catalog.md#m48) Equalized Odds Difference<br>[M50](../data/catalog.md#m50) Stereotype Bias Score |
| Governance & Risk | **Q17** Is the governance around it actually happening? | [M54](../data/catalog.md#m54) Review Cadence Compliance *(F)*<br>[M55](../data/catalog.md#m55) Obligation Register Freshness<br>[M57](../data/catalog.md#m57) AI Literacy Training Coverage *(F)*<br>[M58](../data/catalog.md#m58) Incident Reporting Timeliness |
| Technical Quality | **Q18** When it classifies, scores or predicts a number, how often is it wrong, in which direction, and does it know? | [M60](../data/catalog.md#m60) False Positive Rate *(F)*<br>[M61](../data/catalog.md#m61) False Negative Rate *(F)*<br>[M62](../data/catalog.md#m62) Calibration Error<br>[M90](../data/catalog.md#m90) Prediction Error *(F)* |
| Governance & Risk | **Q19** What does running it cost the environment? | [M59](../data/catalog.md#m59) Energy per Request |
| Governance & Risk | **Q20** Would we notice if something went wrong? | [M85](../data/catalog.md#m85) Monitoring Coverage<br>[M86](../data/catalog.md#m86) Monitoring Tamper Test<br>[M73](../data/catalog.md#m73) Alert Check Coverage<br>[M83](../data/catalog.md#m83) Time to Detect |
| Technical Quality | **Q21** Can we trust the test scores we are shown? | [M88](../data/catalog.md#m88) New Case Gap<br>[M81](../data/catalog.md#m81) Rater Agreement<br>[M68](../data/catalog.md#m68) Repeat Answer Agreement *(F)*<br>[M89](../data/catalog.md#m89) Pre-release Estimate Error |

<!-- END GENERATED -->

## The scorecard template

[`scorecard-template.csv`](scorecard-template.csv) has one row per metric, Foundational first. The first eight columns come from the catalog and the rest are yours to fill in.

| Column | Holds |
|---|---|
| `tier`, `metric_id`, `metric_name`, `area`, `characteristic` | The metric, as in [`../data/metrics.csv`](../data/metrics.csv) |
| `definition` | What the metric measures, in one line (the card's description) |
| `answers_questions` | The questions above that the metric answers |
| `card_target` | The card's rule or starting point for a target |
| `system_target` | The target you set for your system |
| `target_approved_on` | When the accountable person approved that target |
| `current_value` | The latest value, updated at each review |
| `owner` | The team that measures the metric and keeps it current |
| `accountable` | The person who answers for the target and has the authority to change it or act on it (a named person in a real scorecard) |
| `next_review` | The date of the next review |
| `notes` | Trends, blockers, planned changes |

The template is generated from the data by `tools/build_scorecard.py`, so it changes when a card changes and never drifts from the catalog.

### Who owns a metric

The columns separate the team that measures a metric from the person accountable for its target, because the sources ask for both:

- The AI Risk Management Framework of the US National Institute of Standards and Technology (NIST) asks that roles for measuring AI risk be documented and clear "to individuals and teams throughout the organization" (GOVERN 2.1). Its Playbook adds that accountability "ensures that a specific team and individual is responsible" (GOVERN 2.3).
- Google's Site Reliability Engineering (SRE) workbook says a reliability target "needs to be owned by someone in the organization who is empowered to make tradeoffs", usually the product owner. It asks each target's record to name who approved it, when, and when it will next be reviewed. ([Implementing SLOs](https://sre.google/workbook/implementing-slos/), where SLO stands for service level objective.)
- For high-risk systems, the European Union's AI Act requires deployers to "assign human oversight to natural persons who have the necessary competence, training and authority" ([Article 26(2)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689)). That makes accountability for oversight metrics, such as human override rate ([M37](../data/catalog.md#m37)), a named person's by law.

None of them says every metric needs its own person. One person can be accountable for several metrics, as long as they have the authority to act on each.

## Worked example: Atlas (fictional)

[`atlas-example.csv`](atlas-example.csv) is the scorecard of an invented internal support assistant. It answers staff questions from a human resources and IT knowledge base and files tickets through an agent. It tracks 17 metrics chosen from 12 questions, mostly Foundational plus those its questions required. Each row names a measuring team and an accountable role; the roles stand in for the named people a real scorecard would list.

A few rows show how a scorecard is read rather than just filled in:

- **Satisfaction looks fine and still cannot be read alone.** The score is 4.1 of 5, but only 8% of users answer the question, so the team looks to the pilot's measured lift (Q02) before drawing conclusions.
- **Repeated runs change the picture.** Ticket filing succeeds 88% of the time in a single run and 78% when it must succeed in all three, which is the number the team tracks.
- **One metric is off track, and the note says why.** Over-refusal is 7.5% against a 5% target, because the assistant refuses most questions about medical leave.

## Checks

`tools/check_data.py` checks this page's data along with the rest of the toolkit. Every question must name real metrics, every metric must answer at least one question, the template must match what `tools/build_scorecard.py` generates, and every row of the example must use a metric's current name under a question that lists it, name an accountable role, and give its approval and next-review dates.
