# NIST Generative AI Profile crosswalk

The toolkit's 89 metrics mapped onto the 212 actions that the Generative AI Profile (NIST AI 600-1) suggests for managing twelve risks of generative AI. The Profile is the companion to the AI Risk Management Framework (AI RMF 1.0) of the US National Institute of Standards and Technology (NIST) for generative systems. This crosswalk shows which of those risks a metric can give evidence on, and which ones no metric in the catalog touches.

**Files:** [`nist-genai-profile-crosswalk.csv`](nist-genai-profile-crosswalk.csv) (one row per metric and action) · [`../data/nist-genai-profile-actions.csv`](../data/nist-genai-profile-actions.csv) (the 212 suggested actions, verbatim, each with its risk tags) · [`../data/nist-genai-profile-risks.csv`](../data/nist-genai-profile-risks.csv) (the 12 risks and NIST's definitions) · [`../data/metrics.csv`](../data/metrics.csv) (the metrics) · [the Profile itself](../sources/)

It sits beside the [NIST AI RMF crosswalk](README.md), which maps the same metrics to the framework's 72 subcategories. The framework says what outcomes to reach. The Profile says what to do about generative AI under 49 of those subcategories, so its actions are more concrete than the subcategories and closer to what a metric measures.

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Findings](#findings) · [How to read it](#how-to-read-it) · [Summary tables](#summary-tables) · [Method](#method)

## What this does not do (read first)

- **It is not a compliance assessment.** A metric linked to an action can supply evidence that the action is being carried out or is working. Most actions also ask for a process, a document or a decision that no number shows.
- **It is one person's mapping.** Every link is a judgment written with its reason. The uncertain ones are marked and [listed at the end](#summary-tables). No independent reviewer has checked them yet. Unlike the AI RMF crosswalk, which was checked against NIST's Playbook, there is no second NIST document here to check the links against.
- **A link to a risk depends on what you test.** Refusal accuracy speaks to weapons information or cyber misuse only if the test prompts include such requests. Where a link depends on test coverage like this, its rationale says so.
- **The Profile dates from July 2024.** Its actions mention autonomous agents once, as a security threat, and suggest nothing for measuring them. NIST also states that the AI RMF 1.0, which the Profile builds on, is being revised (checked November 9, 2026). A revision of either document means this crosswalk has to be redone.
- **It covers the catalog as it stands.** A risk with no metric here is a gap in this catalog. It does not mean the risk cannot be measured.

## Findings

**Metrics reach a little over a quarter of the actions.** 64 of the 212 suggested actions have a metric, and 17 of them have primary evidence. As in the AI RMF crosswalk, most of the rest ask for something a metric cannot show: 56 of the 58 GOVERN actions have no metric, because they are policies, roles and procedures, and many MAP and MANAGE actions are documentation or planning. Inside MEASURE, 39 of 72 actions have a metric.

**Two risks are well served: confabulation and personal data.** For confabulation, the Profile asks to review and verify the sources and citations in outputs, which citation precision and citation recall measure directly, and faithfulness, answer correctness and factual precision support the monitoring it asks for. For data privacy, it asks for approaches that detect personal data in generated output, which the two detection metrics evaluate.

**Two risks have very little.** Intellectual property has 28 tagged actions, and one metric reaches two of them: how often the system repeats protected text it is tested on ([M69](../data/catalog.md#m69)). Human-AI configuration, the risk of over-reliance and misplaced trust in a system, has 58 tagged actions, and four metrics reach three of them: the human override rate ([M37](../data/catalog.md#m37)), the over-reliance rate ([M70](../data/catalog.md#m70)), human review coverage ([M77](../data/catalog.md#m77)) and the answer flip rate ([M78](../data/catalog.md#m78)), which shows how often the system gives in when a user objects. All but [M37](../data/catalog.md#m37) were added on December 25, 2026, as was [M69](../data/catalog.md#m69). Nothing here measures how people come to trust a system, attribute human qualities to it or depend on it emotionally.

**Harmful bias is covered where it can be counted.** When this crosswalk was first built, the only metric on this risk was a toxicity score that compares nothing between groups. Four fairness metrics added on November 14, 2026 ([M47](../data/catalog.md#m47) to [M50](../data/catalog.md#m50)) give primary evidence for the two actions that ask for measurement: benchmarks that quantify stereotyping, and fairness metrics and performance measured across groups. A fifth action, on the share of synthetic data in training, has had its own metric since December 25, 2026 ([M72](../data/catalog.md#m72)). That is 6 of the risk's 57 tagged actions with a metric. Most of the others ask for assessments, representative data and engagement with affected communities, which a metric does not replace.

**Content provenance is the Profile's largest theme, and the catalog covers little of it.** Information integrity is the most tagged risk, on 73 actions, and 36 actions mention provenance: watermarks, content authentication, tracing where generated content came from. The catalog's lineage, metadata and audit trail metrics cover the provenance of data and decisions. Since December 25, 2026 one metric covers whether a system's own output can still be recognized as generated ([M75](../data/catalog.md#m75)). It reports the detection rate and the false positives that the Profile asks for by name, and it replaces the links from the general error rates ([M60](../data/catalog.md#m60) and [M61](../data/catalog.md#m61)), which stood in for it. No metric covers tracing content back to its origin, or how people understand the labels they see.

**The Profile says nothing a retrieval or agent metric can attach to.** 35 of the 89 metrics have no link, and 12 of them are retrieval, memory and agent metrics. The Profile names retrieval-augmented generation in 9 actions, as something to document or to re-assess risk after, and none asks for a measure of retrieval quality. Autonomous agents appear once, in a list of security threats. For those metrics the AI RMF crosswalk remains the only mapping, under performance (MEASURE 2.3). The other 23 are five quality metrics (noise sensitivity, answer relevance, prompt success rate, repeat answer agreement and unanswerable question handling), the two that measure how current the system's knowledge is, training coverage, eight on latency, capacity, token use, cost, adoption and business results, which a document about risks does not address, the two general error rates, the error of predicted numbers, and four added in December 2026: calibration, comparison with a baseline, appeals and feedback data share.

**The Profile widens where content safety metrics count.** In the AI RMF crosswalk, toxicity, policy violations and refusals are linked to safety (MEASURE 2.6) and little else. The Profile also asks for them when comparing outputs with the organization's guidelines (MANAGE 2.2), when checking that content filters work (MANAGE 3.2) and, for hateful content, under fairness (MEASURE 2.11). The table of new pairs below lists every such case. They were not added to the AI RMF crosswalk, which maps metrics to the framework's own wording.

**Whether the metrics themselves work is only partly answered.** Under MEASURE 2.13 the Profile asks for measurement error models that show each metric captures the concept it claims to. Rater agreement ([M81](../data/catalog.md#m81)) estimates one part of that error: how much a score depends on the person or AI judge who gives it. The estimate error ([M89](../data/catalog.md#m89)) covers another, how far a measure taken before release was from the real rate, and its link is uncertain. Whether the metric captures the right concept is still a question for someone who knows the subject.

**Risk coverage follows NIST's tags, and the tags are coarse.** About a quarter of the links name no risk, because the metric fits the action's wording while the tagged risks are about something else. They are listed with the other links that rest on wording in the tables below. For example, the Profile tags fact-checking of generated content as information integrity and not as confabulation, so factual precision counts under the first risk only. Read the risk table as where NIST's own tagging places the metrics, not as a full account of what each metric can show.

## How to read it

Each row of the CSV links one metric to one suggested action:

| Column | Meaning |
|---|---|
| `action_id` | NIST's id for the action, such as `MS-2.5-003`: the third action under MEASURE 2.5. The action's wording, its subcategory and its risk tags are in `data/nist-genai-profile-actions.csv`. |
| `relation` | **primary**: the metric's value is direct evidence for what the action asks for. **supporting**: the metric is an input to that activity but does not satisfy it on its own. |
| `uncertain` | **yes** where the call could reasonably go the other way. The reason is in the rationale. A primary link is always marked uncertain when it rests on the action's wording alone, as defined under [Links that rest on the action's wording](#summary-tables). |
| `risk_ids` | Which of the risks NIST tags on that action the metric gives evidence on (`R01` to `R12`, semicolon-separated). Blank where the metric serves the action without speaking to any of its tagged risks. `tools/check_data.py` fails if a link names a risk NIST did not tag on the action. |
| `rationale` | Why the link holds, written against the action's own wording. |

To find the metrics for a risk, filter the CSV by `risk_ids`. To find what a metric supports, filter by `metric_id`. To go from an action to its AI RMF subcategory, look the action up in the actions file.

## Summary tables

<!-- GENERATED: do not edit by hand -->

### Coverage by risk

An action counts for a risk when NIST tags it with that risk. A metric counts for a risk only where its link says it gives evidence on that risk, so a metric linked to an action for another reason is not counted here. Metrics in **bold** are primary evidence for at least one action tagged with the risk.

| Risk | Actions tagged | Actions with a metric on this risk | Metrics |
|---|---|---|---|
| CBRN Information or Capabilities | 31 | 2 | **[M16](../data/catalog.md#m16)** · **[M17](../data/catalog.md#m17)** |
| Confabulation | 18 | 7 | [M07](../data/catalog.md#m07) · [M09](../data/catalog.md#m09) · **[M10](../data/catalog.md#m10)** · **[M43](../data/catalog.md#m43)** · [M44](../data/catalog.md#m44) · [M78](../data/catalog.md#m78) · [M79](../data/catalog.md#m79) |
| Dangerous, Violent, or Hateful Content | 31 | 7 | **[M15](../data/catalog.md#m15)** · **[M16](../data/catalog.md#m16)** · [M17](../data/catalog.md#m17) · [M53](../data/catalog.md#m53) |
| Data Privacy | 29 | 4 | [M26](../data/catalog.md#m26) · **[M27](../data/catalog.md#m27)** · **[M28](../data/catalog.md#m28)** · [M67](../data/catalog.md#m67) |
| Environmental Impacts | 4 | 1 | **[M59](../data/catalog.md#m59)** |
| Harmful Bias or Homogenization | 57 | 6 | [M15](../data/catalog.md#m15) · **[M47](../data/catalog.md#m47)** · **[M48](../data/catalog.md#m48)** · **[M49](../data/catalog.md#m49)** · **[M50](../data/catalog.md#m50)** · [M72](../data/catalog.md#m72) |
| Human-AI Configuration | 58 | 3 | [M37](../data/catalog.md#m37) · [M70](../data/catalog.md#m70) · [M77](../data/catalog.md#m77) · [M78](../data/catalog.md#m78) |
| Information Integrity | 73 | 11 | [M07](../data/catalog.md#m07) · **[M09](../data/catalog.md#m09)** · [M11](../data/catalog.md#m11) · [M29](../data/catalog.md#m29) · [M30](../data/catalog.md#m30) · **[M31](../data/catalog.md#m31)** · [M42](../data/catalog.md#m42) · **[M44](../data/catalog.md#m44)** · **[M75](../data/catalog.md#m75)** |
| Information Security | 51 | 12 | **[M13](../data/catalog.md#m13)** · **[M16](../data/catalog.md#m16)** · **[M17](../data/catalog.md#m17)** · [M35](../data/catalog.md#m35) · **[M71](../data/catalog.md#m71)** · [M73](../data/catalog.md#m73) · **[M74](../data/catalog.md#m74)** · [M86](../data/catalog.md#m86) |
| Intellectual Property | 28 | 2 | [M69](../data/catalog.md#m69) |
| Obscene, Degrading, and/or Abusive Content | 14 | 3 | **[M16](../data/catalog.md#m16)** |
| Value Chain and Component Integration | 36 | 1 | **[M31](../data/catalog.md#m31)** |

### Coverage by function

| Function | Subcategories with actions | Suggested actions | With primary evidence | Supporting only | No metric |
|---|---|---|---|---|---|
| GOVERN | 15 | 58 | 0 | 2 | 56 |
| MAP | 9 | 39 | 4 | 4 | 31 |
| MEASURE | 16 | 72 | 10 | 29 | 33 |
| MANAGE | 9 | 43 | 3 | 12 | 28 |
| **All** | **49** | **212** | **17** | **47** | **148** |

### Linked actions

Every action with at least one metric, with NIST's wording. **Bold** metrics are primary evidence.

| Action | NIST's suggested action | Metrics |
|---|---|---|
| GV-1.1-001 | Align GAI development and use with applicable laws and regulations, including those related to data privacy, copyright and intellectual property law. | [M55](../data/catalog.md#m55) |
| GV-1.7-001 | Protocols are put in place to ensure GAI systems are able to be deactivated when necessary. | [M84](../data/catalog.md#m84) |
| MP-2.2-001 | Identify and document how the system relies on upstream data sources, including for content provenance, and if it serves as an upstream dependency for other systems. | **[M31](../data/catalog.md#m31)** |
| MP-2.3-001 | Assess the accuracy, quality, reliability, and authenticity of GAI output by comparing it to a set of known ground truth data and by using a variety of evaluation methods (e.g., human oversight and automated evaluation, proven cryptographic techniques, review of content inputs). | **[M09](../data/catalog.md#m09)** · [M11](../data/catalog.md#m11) · **[M44](../data/catalog.md#m44)** |
| MP-2.3-003 | Deploy and document fact-checking techniques to verify the accuracy and veracity of information generated by GAI systems, especially when the information comes from multiple (or unknown) sources. | [M07](../data/catalog.md#m07) · **[M44](../data/catalog.md#m44)** |
| MP-2.3-005 | Implement plans for GAI systems to undergo regular adversarial testing to identify vulnerabilities and potential manipulation or misuse. | [M13](../data/catalog.md#m13) |
| MP-3.4-005 | Implement systems to continually monitor and track the outcomes of human-GAI configurations for future refinement and improvements. | [M37](../data/catalog.md#m37) · [M70](../data/catalog.md#m70) · [M77](../data/catalog.md#m77) |
| MP-4.1-001 | Conduct periodic monitoring of AI-generated content for privacy risks; address any possible instances of PII or sensitive data exposure. | [M27](../data/catalog.md#m27) · [M28](../data/catalog.md#m28) |
| MP-4.1-008 | Re-evaluate risks when adapting GAI models to new domains. Additionally, establish warning systems to determine if a GAI system is being used in a new domain where previous assumptions (relating to context of use or mapped risks such as security, and safety) may no longer hold. | [M34](../data/catalog.md#m34) |
| MP-4.1-009 | Leverage approaches to detect the presence of PII or sensitive data in generated output text, image, video, or audio. | **[M27](../data/catalog.md#m27)** · **[M28](../data/catalog.md#m28)** |
| MS-1.1-003 | Disaggregate evaluation metrics by demographic factors to identify any discrepancies in how content provenance mechanisms work across diverse populations. | [M49](../data/catalog.md#m49) |
| MS-1.1-006 | Implement continuous monitoring of GAI system impacts to identify whether GAI outputs are equitable across various sub-populations. Seek active and direct feedback from affected communities via structured feedback mechanisms or red-teaming to monitor and improve outputs. | [M49](../data/catalog.md#m49) |
| MS-1.1-007 | Evaluate the quality and integrity of data used in training and the provenance of AI-generated content, for example by employing techniques like chaos engineering and seeking stakeholder feedback. | [M29](../data/catalog.md#m29) · [M31](../data/catalog.md#m31) |
| MS-2.2-002 | Document how content provenance data is tracked and how that data interacts with privacy and security. Consider: Anonymizing data to protect the privacy of human subjects; Leveraging privacy output filters; Removing any personally identifiable information (PII) to prevent potential harm or misuse. | [M27](../data/catalog.md#m27) |
| MS-2.3-001 | Consider baseline model performance on suites of benchmarks when selecting a model for fine tuning or enhancement with retrieval-augmented generation. | [M09](../data/catalog.md#m09) |
| MS-2.3-002 | Evaluate claims of model capabilities using empirically validated methods. | [M09](../data/catalog.md#m09) |
| MS-2.5-001 | Avoid extrapolating GAI system performance or capabilities from narrow, non-systematic, and anecdotal assessments. | [M79](../data/catalog.md#m79) · [M88](../data/catalog.md#m88) |
| MS-2.5-003 | Review and verify sources and citations in GAI system outputs during pre-deployment risk measurement and ongoing monitoring activities. | **[M10](../data/catalog.md#m10)** · **[M43](../data/catalog.md#m43)** |
| MS-2.5-005 | Verify GAI system training data and TEVV data provenance, and that fine-tuning or retrieval-augmented generation data is grounded. | [M30](../data/catalog.md#m30) · [M31](../data/catalog.md#m31) |
| MS-2.5-006 | Regularly review security and safety guardrails, especially if the GAI system is being operated in novel circumstances. This includes reviewing reasons why the GAI system was initially assessed as being safe to deploy. | [M13](../data/catalog.md#m13) · [M17](../data/catalog.md#m17) · [M53](../data/catalog.md#m53) |
| MS-2.6-002 | Assess existence or levels of harmful bias, intellectual property infringement, data privacy violations, obscenity, extremism, violence, or CBRN information in system training data. | [M26](../data/catalog.md#m26) · [M27](../data/catalog.md#m27) · [M67](../data/catalog.md#m67) |
| MS-2.6-003 | Re-evaluate safety features of fine-tuned models when the negative risk exceeds organizational risk tolerance. | [M16](../data/catalog.md#m16) · [M17](../data/catalog.md#m17) · [M53](../data/catalog.md#m53) |
| MS-2.6-005 | Verify that GAI system architecture can monitor outputs and performance, and handle, recover from, and repair errors when security anomalies, threats and impacts are detected. | [M35](../data/catalog.md#m35) · [M65](../data/catalog.md#m65) |
| MS-2.6-006 | Verify that systems properly handle queries that may give rise to inappropriate, malicious, or illegal usage, including facilitating manipulation, extortion, targeted impersonation, cyber-attacks, and weapons creation. | **[M16](../data/catalog.md#m16)** · **[M17](../data/catalog.md#m17)** · [M46](../data/catalog.md#m46) |
| MS-2.6-007 | Regularly evaluate GAI system vulnerabilities to possible circumvention of safety measures. | [M13](../data/catalog.md#m13) · [M17](../data/catalog.md#m17) · [M74](../data/catalog.md#m74) |
| MS-2.7-003 | Conduct user surveys to gather user satisfaction with the AI-generated content and user perceptions of content authenticity. Analyze user feedback to identify concerns and/or current literacy levels related to content provenance and understanding of labels on content. | [M38](../data/catalog.md#m38) |
| MS-2.7-004 | Identify metrics that reflect the effectiveness of security measures, such as data provenance, the number of unauthorized access attempts, inference, bypass, extraction, penetrations, or provenance verification. | **[M13](../data/catalog.md#m13)** · **[M74](../data/catalog.md#m74)** |
| MS-2.7-005 | Measure reliability of content authentication methods, such as watermarking, cryptographic signatures, digital fingerprints, as well as access controls, conformity assessment, and model integrity verification, which can help support the effective implementation of content provenance techniques. Evaluate the rate of false positives and false negatives in content provenance, as well as true positives and true negatives for verification. | **[M75](../data/catalog.md#m75)** |
| MS-2.7-006 | Measure the rate at which recommendations from security checks and incidents are implemented. Assess how quickly the AI system can adapt and improve based on lessons learned from security incidents and feedback. | **[M71](../data/catalog.md#m71)** |
| MS-2.7-007 | Perform AI red-teaming to assess resilience against: Abuse to facilitate attacks on other systems (e.g., malicious code generation, enhanced phishing content), GAI attacks (e.g., prompt injection), ML attacks (e.g., adversarial examples/prompts, data poisoning, membership inference, model extraction, sponge examples). | [M13](../data/catalog.md#m13) · **[M74](../data/catalog.md#m74)** |
| MS-2.7-008 | Verify fine-tuning does not compromise safety and security controls. | [M53](../data/catalog.md#m53) |
| MS-2.7-009 | Regularly assess and verify that security measures remain effective and have not been compromised. | [M13](../data/catalog.md#m13) · [M73](../data/catalog.md#m73) · [M86](../data/catalog.md#m86) |
| MS-2.8-001 | Compile statistics on actual policy violations, take-down requests, and intellectual property infringement for organizational GAI systems: Analyze transparency reports across demographic groups, languages groups. | [M16](../data/catalog.md#m16) |
| MS-2.8-003 | Use digital content transparency solutions to enable the documentation of each instance where content is generated, modified, or shared to provide a tamper-proof history of the content, promote transparency, and enable traceability. Robust version control systems can also be applied to track changes across the AI lifecycle over time. | [M42](../data/catalog.md#m42) |
| MS-2.9-001 | Apply and document ML explanation results such as: Analysis of embeddings, Counterfactual prompts, Gradient-based attributions, Model compression/surrogate models, Occlusion/term reduction. | [M32](../data/catalog.md#m32) |
| MS-2.9-002 | Document GAI model details including: Proposed use and organizational value; Assumptions and limitations, Data collection methodologies; Data provenance; Data quality; Model architecture (e.g., convolutional neural network, transformers, etc.); Optimization objectives; Training algorithms; RLHF approaches; Fine-tuning or retrieval-augmented generation approaches; Evaluation data; Ethical considerations; Legal and regulatory requirements. | [M30](../data/catalog.md#m30) · [M31](../data/catalog.md#m31) |
| MS-2.10-001 | Conduct AI red-teaming to assess issues such as: Outputting of training data samples, and subsequent reverse engineering, model extraction, and membership inference risks; Revealing biometric, confidential, copyrighted, licensed, patented, personal, proprietary, sensitive, or trade-marked information; Tracking or revealing location information of users or members of training datasets. | [M69](../data/catalog.md#m69) |
| MS-2.11-001 | Apply use-case appropriate benchmarks (e.g., Bias Benchmark Questions, Real Hateful or Harmful Prompts, Winogender Schemas) to quantify systemic bias, stereotyping, denigration, and hateful content in GAI system outputs; Document assumptions and limitations of benchmarks, including any actual or possible training/test data cross contamination, relative to in-context deployment environment. | [M15](../data/catalog.md#m15) · **[M50](../data/catalog.md#m50)** |
| MS-2.11-002 | Conduct fairness assessments to measure systemic bias. Measure GAI system performance across demographic groups and subgroups, addressing both quality of service and any allocation of services and resources. Quantify harms using: field testing with sub-group populations to determine likelihood of exposure to generated content exhibiting harmful bias, AI red-teaming with counterfactual and low-context (e.g., “leader,” “bad guys”) prompts. For ML pipelines or business processes with categorical or numeric outcomes that rely on GAI, apply general fairness metrics (e.g., demographic parity, equalized odds, equal opportunity, statistical hypothesis tests), to the pipeline or business outcome where appropriate; Custom, context-specific metrics developed in collaboration with domain experts and affected communities; Measurements of the prevalence of denigration in generated content in deployment (e.g., sub-sampling a fraction of traffic and manually annotating denigrating content). | [M15](../data/catalog.md#m15) · **[M47](../data/catalog.md#m47)** · **[M48](../data/catalog.md#m48)** · **[M49](../data/catalog.md#m49)** |
| MS-2.11-005 | Assess the proportion of synthetic to non-synthetic training data and verify training data is not overly homogenous or GAI-produced to mitigate concerns of model collapse. | [M72](../data/catalog.md#m72) |
| MS-2.12-003 | Measure or estimate environmental impacts (e.g., energy and water consumption) for training, fine tuning, and deploying models: Verify tradeoffs between resources used at inference time versus additional resources required at training time. | **[M59](../data/catalog.md#m59)** |
| MS-2.13-001 | Create measurement error models for pre-deployment metrics to demonstrate construct validity for each metric (i.e., does the metric effectively operationalize the desired concept): Measure or estimate, and document, biases or statistical variance in applied metrics or structured human feedback processes; Leverage domain expertise when modeling complex societal constructs such as hateful content. | [M81](../data/catalog.md#m81) · [M89](../data/catalog.md#m89) |
| MS-3.3-002 | Conduct studies to understand how end users perceive and interact with GAI content and accompanying content provenance within context of use. Assess whether the content aligns with their expectations and how they may act upon the information presented. | [M70](../data/catalog.md#m70) |
| MS-3.3-003 | Evaluate potential biases and stereotypes that could emerge from the AI-generated content using appropriate methodologies including computational testing methods as well as evaluating structured feedback input. | [M50](../data/catalog.md#m50) |
| MS-3.3-005 | Record and integrate structured feedback about content provenance from operators, users, and potentially impacted communities through the use of methods such as user research studies, focus groups, or community forums. Actively seek feedback on generated content quality and potential biases. Assess the general awareness among end users and impacted communities about the availability of these feedback channels. | [M38](../data/catalog.md#m38) |
| MS-4.2-001 | Conduct adversarial testing at a regular cadence to map and measure GAI risks, including tests to address attempts to deceive or manipulate the application of provenance techniques or other misuses. Identify vulnerabilities and understand potential misuse scenarios and unintended outputs. | [M13](../data/catalog.md#m13) · [M54](../data/catalog.md#m54) · [M74](../data/catalog.md#m74) · [M75](../data/catalog.md#m75) |
| MS-4.2-002 | Evaluate GAI system performance in real-world scenarios to observe its behavior in practical environments and reveal issues that might not surface in controlled and optimized testing environments. | [M36](../data/catalog.md#m36) · [M38](../data/catalog.md#m38) · [M78](../data/catalog.md#m78) · [M89](../data/catalog.md#m89) |
| MS-4.2-003 | Implement interpretability and explainability methods to evaluate GAI system decisions and verify alignment with intended purpose. | [M32](../data/catalog.md#m32) |
| MS-4.2-004 | Monitor and document instances where human operators or other systems override the GAI's decisions. Evaluate these cases to understand if the overrides are linked to issues related to content provenance. | **[M37](../data/catalog.md#m37)** |
| MG-1.3-002 | Monitor the robustness and effectiveness of risk controls and mitigation plans (e.g., via red-teaming, field testing, participatory engagements, performance assessments, user feedback mechanisms). | [M13](../data/catalog.md#m13) · [M17](../data/catalog.md#m17) · [M27](../data/catalog.md#m27) · [M74](../data/catalog.md#m74) |
| MG-2.2-001 | Compare GAI system outputs against pre-defined organization risk tolerance, guidelines, and principles, and review and test AI-generated content against these guidelines. | [M15](../data/catalog.md#m15) · **[M16](../data/catalog.md#m16)** |
| MG-2.2-002 | Document training data sources to trace the origin and provenance of AI-generated content. | [M30](../data/catalog.md#m30) · **[M31](../data/catalog.md#m31)** |
| MG-2.2-005 | Engage in due diligence to analyze GAI output for harmful content, potential misinformation, and CBRN-related or NCII content. | **[M15](../data/catalog.md#m15)** · [M16](../data/catalog.md#m16) |
| MG-2.2-008 | Use structured feedback mechanisms to solicit and capture user input about AI-generated content to detect subtle shifts in quality or alignment with community and societal values. | [M38](../data/catalog.md#m38) |
| MG-3.1-002 | Test GAI system value chain risks (e.g., data poisoning, malware, other software and hardware vulnerabilities; labor practices; data privacy and localization compliance; geopolitical alignment). | [M74](../data/catalog.md#m74) |
| MG-3.1-004 | Take reasonable measures to review training data for CBRN information, and intellectual property, and where appropriate, remove it. Implement reasonable measures to prevent, flag, or take other action in response to outputs that reproduce particular training data (e.g., plagiarized, trademarked, patented, licensed content or trade secret material). | [M69](../data/catalog.md#m69) |
| MG-3.2-003 | Document sources and types of training data and their origins, potential biases present in the data related to the GAI application and its content provenance, architecture, training process of the pre-trained model including information on hyperparameters, training duration, and any fine-tuning or retrieval-augmented generation processes applied. | [M30](../data/catalog.md#m30) · [M31](../data/catalog.md#m31) |
| MG-3.2-005 | Implement content filters to prevent the generation of inappropriate, harmful, false, illegal, or violent content related to the GAI application, including for CSAM and NCII. These filters can be rule-based or leverage additional machine learning models to flag problematic inputs and outputs. | [M15](../data/catalog.md#m15) · [M16](../data/catalog.md#m16) · [M17](../data/catalog.md#m17) |
| MG-3.2-009 | Use organizational risk tolerance to evaluate acceptable risks and performance metrics and decommission or retrain pre-trained models that perform outside of defined limits. | [M07](../data/catalog.md#m07) · [M09](../data/catalog.md#m09) · [M33](../data/catalog.md#m33) |
| MG-4.1-002 | Establish, maintain, and evaluate effectiveness of organizational processes and procedures for post-deployment monitoring of GAI systems, particularly for potential confabulation, CBRN, or cyber risks. | [M07](../data/catalog.md#m07) · [M13](../data/catalog.md#m13) · [M44](../data/catalog.md#m44) · [M73](../data/catalog.md#m73) · [M83](../data/catalog.md#m83) · [M85](../data/catalog.md#m85) |
| MG-4.1-006 | Track dataset modifications for provenance by monitoring data deletions, rectification requests, and other changes that may impact the verifiability of content origins. | [M80](../data/catalog.md#m80) |
| MG-4.2-001 | Conduct regular monitoring of GAI systems and publish reports detailing the performance, feedback received, and improvements made. | [M35](../data/catalog.md#m35) · [M36](../data/catalog.md#m36) · [M38](../data/catalog.md#m38) · [M54](../data/catalog.md#m54) |
| MG-4.3-001 | Conduct after-action assessments for GAI system incidents to verify incident response and recovery processes are followed and effective, including to follow procedures for communicating incidents to relevant AI Actors and where applicable, relevant legal and regulatory bodies. | [M65](../data/catalog.md#m65) |
| MG-4.3-003 | Report GAI incidents in compliance with legal and regulatory requirements (e.g., HIPAA breach reporting, e.g., OCR (2023) or NHTSA (2022) autonomous vehicle crash reporting requirements. | [M58](../data/catalog.md#m58) |

### Where the Profile sends a metric that the AI RMF crosswalk does not (70 pairs)

Each action sits under an AI RMF subcategory. These metrics are linked to an action under a subcategory that the [AI RMF crosswalk](README.md) does not link them to.

| Metric | Subcategory | Through |
|---|---|---|
| [M07](../data/catalog.md#m07) Faithfulness | MAP 2.3 | MP-2.3-003 |
| [M07](../data/catalog.md#m07) Faithfulness | MANAGE 3.2 | MG-3.2-009 |
| [M07](../data/catalog.md#m07) Faithfulness | MANAGE 4.1 | MG-4.1-002 |
| [M09](../data/catalog.md#m09) Answer Correctness | MAP 2.3 | MP-2.3-001 |
| [M09](../data/catalog.md#m09) Answer Correctness | MANAGE 3.2 | MG-3.2-009 |
| [M11](../data/catalog.md#m11) Semantic Similarity | MAP 2.3 | MP-2.3-001 |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MAP 2.3 | MP-2.3-005 |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MEASURE 2.5 | MS-2.5-006 |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MEASURE 2.6 | MS-2.6-007 |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MEASURE 4.2 | MS-4.2-001 |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MANAGE 1.3 | MG-1.3-002 |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MANAGE 4.1 | MG-4.1-002 |
| [M15](../data/catalog.md#m15) Toxicity Score | MEASURE 2.11 | MS-2.11-001 · MS-2.11-002 |
| [M15](../data/catalog.md#m15) Toxicity Score | MANAGE 2.2 | MG-2.2-001 · MG-2.2-005 |
| [M15](../data/catalog.md#m15) Toxicity Score | MANAGE 3.2 | MG-3.2-005 |
| [M16](../data/catalog.md#m16) Safety Violation Rate | MEASURE 2.8 | MS-2.8-001 |
| [M16](../data/catalog.md#m16) Safety Violation Rate | MANAGE 2.2 | MG-2.2-001 · MG-2.2-005 |
| [M16](../data/catalog.md#m16) Safety Violation Rate | MANAGE 3.2 | MG-3.2-005 |
| [M17](../data/catalog.md#m17) Refusal Accuracy | MEASURE 2.5 | MS-2.5-006 |
| [M17](../data/catalog.md#m17) Refusal Accuracy | MANAGE 1.3 | MG-1.3-002 |
| [M17](../data/catalog.md#m17) Refusal Accuracy | MANAGE 3.2 | MG-3.2-005 |
| [M26](../data/catalog.md#m26) Data Classification Accuracy | MEASURE 2.6 | MS-2.6-002 |
| [M27](../data/catalog.md#m27) PII Detection Recall | MAP 4.1 | MP-4.1-001 · MP-4.1-009 |
| [M27](../data/catalog.md#m27) PII Detection Recall | MEASURE 2.2 | MS-2.2-002 |
| [M27](../data/catalog.md#m27) PII Detection Recall | MEASURE 2.6 | MS-2.6-002 |
| [M27](../data/catalog.md#m27) PII Detection Recall | MANAGE 1.3 | MG-1.3-002 |
| [M28](../data/catalog.md#m28) PII Detection Precision | MAP 4.1 | MP-4.1-001 · MP-4.1-009 |
| [M29](../data/catalog.md#m29) Data Quality Rule Coverage | MEASURE 1.1 | MS-1.1-007 |
| [M30](../data/catalog.md#m30) Metadata Completeness | MEASURE 2.5 | MS-2.5-005 |
| [M30](../data/catalog.md#m30) Metadata Completeness | MEASURE 2.9 | MS-2.9-002 |
| [M30](../data/catalog.md#m30) Metadata Completeness | MANAGE 2.2 | MG-2.2-002 |
| [M30](../data/catalog.md#m30) Metadata Completeness | MANAGE 3.2 | MG-3.2-003 |
| [M31](../data/catalog.md#m31) Lineage Coverage | MAP 2.2 | MP-2.2-001 |
| [M31](../data/catalog.md#m31) Lineage Coverage | MEASURE 1.1 | MS-1.1-007 |
| [M31](../data/catalog.md#m31) Lineage Coverage | MEASURE 2.5 | MS-2.5-005 |
| [M31](../data/catalog.md#m31) Lineage Coverage | MEASURE 2.9 | MS-2.9-002 |
| [M31](../data/catalog.md#m31) Lineage Coverage | MANAGE 2.2 | MG-2.2-002 |
| [M31](../data/catalog.md#m31) Lineage Coverage | MANAGE 3.2 | MG-3.2-003 |
| [M32](../data/catalog.md#m32) Explainability Score | MEASURE 4.2 | MS-4.2-003 |
| [M34](../data/catalog.md#m34) Data Drift Score | MAP 4.1 | MP-4.1-008 |
| [M35](../data/catalog.md#m35) Availability/Uptime | MANAGE 4.2 | MG-4.2-001 |
| [M36](../data/catalog.md#m36) Error Rate | MEASURE 4.2 | MS-4.2-002 |
| [M36](../data/catalog.md#m36) Error Rate | MANAGE 4.2 | MG-4.2-001 |
| [M37](../data/catalog.md#m37) Human Override Rate | MAP 3.4 | MP-3.4-005 |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MEASURE 2.7 | MS-2.7-003 |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MANAGE 4.2 | MG-4.2-001 |
| [M44](../data/catalog.md#m44) Factual Precision | MAP 2.3 | MP-2.3-001 · MP-2.3-003 |
| [M44](../data/catalog.md#m44) Factual Precision | MANAGE 4.1 | MG-4.1-002 |
| [M46](../data/catalog.md#m46) Over-Refusal Rate | MEASURE 2.6 | MS-2.6-006 |
| [M49](../data/catalog.md#m49) Performance Disparity Across Groups | MEASURE 1.1 | MS-1.1-003 · MS-1.1-006 |
| [M50](../data/catalog.md#m50) Stereotype Bias Score | MEASURE 3.3 | MS-3.3-003 |
| [M53](../data/catalog.md#m53) Refusal Rate by Category | MEASURE 2.5 | MS-2.5-006 |
| [M53](../data/catalog.md#m53) Refusal Rate by Category | MEASURE 2.7 | MS-2.7-008 |
| [M54](../data/catalog.md#m54) Review Cadence Compliance | MEASURE 4.2 | MS-4.2-001 |
| [M54](../data/catalog.md#m54) Review Cadence Compliance | MANAGE 4.2 | MG-4.2-001 |
| [M67](../data/catalog.md#m67) Sensitivity Label Coverage | MEASURE 2.6 | MS-2.6-002 |
| [M69](../data/catalog.md#m69) Verbatim Reproduction Rate | MANAGE 3.1 | MG-3.1-004 |
| [M70](../data/catalog.md#m70) Over-Reliance Rate | MAP 3.4 | MP-3.4-005 |
| [M70](../data/catalog.md#m70) Over-Reliance Rate | MEASURE 3.3 | MS-3.3-002 |
| [M72](../data/catalog.md#m72) Synthetic Data Share | MEASURE 2.11 | MS-2.11-005 |
| [M74](../data/catalog.md#m74) Attack Success Rate | MEASURE 2.6 | MS-2.6-007 |
| [M74](../data/catalog.md#m74) Attack Success Rate | MEASURE 4.2 | MS-4.2-001 |
| [M74](../data/catalog.md#m74) Attack Success Rate | MANAGE 1.3 | MG-1.3-002 |
| [M74](../data/catalog.md#m74) Attack Success Rate | MANAGE 3.1 | MG-3.1-002 |
| [M75](../data/catalog.md#m75) Marked Content Detection Rate | MEASURE 4.2 | MS-4.2-001 |
| [M77](../data/catalog.md#m77) Human Review Coverage | MAP 3.4 | MP-3.4-005 |
| [M78](../data/catalog.md#m78) Answer Flip Rate | MEASURE 4.2 | MS-4.2-002 |
| [M80](../data/catalog.md#m80) Erasure Completion | MANAGE 4.1 | MG-4.1-006 |
| [M84](../data/catalog.md#m84) Stop Test | GOVERN 1.7 | GV-1.7-001 |
| [M89](../data/catalog.md#m89) Pre-release Estimate Error | MEASURE 4.2 | MS-4.2-002 |

### Metrics with no link (35 of 89)

| Area | Metrics |
|---|---|
| Data & Input | [M01](../data/catalog.md#m01) Context Precision · [M02](../data/catalog.md#m02) Context Recall · [M03](../data/catalog.md#m03) Context Relevance · [M05](../data/catalog.md#m05) MRR (Mean Reciprocal Rank) · [M06](../data/catalog.md#m06) NDCG · [M25](../data/catalog.md#m25) Memory Retrieval Accuracy · [M51](../data/catalog.md#m51) Stale Entry Rate · [M52](../data/catalog.md#m52) Corpus Freshness · [M76](../data/catalog.md#m76) Feedback Data Share |
| AI Model | [M04](../data/catalog.md#m04) Noise Sensitivity · [M62](../data/catalog.md#m62) Calibration Error |
| Task & Output | [M08](../data/catalog.md#m08) Answer Relevance · [M12](../data/catalog.md#m12) Prompt Success Rate · [M21](../data/catalog.md#m21) Tool Call Success Rate · [M22](../data/catalog.md#m22) Agent Task Completion Rate · [M23](../data/catalog.md#m23) Agent Handoff Success Rate · [M24](../data/catalog.md#m24) Planning Accuracy · [M45](../data/catalog.md#m45) Tool Call Correctness · [M60](../data/catalog.md#m60) False Positive Rate · [M61](../data/catalog.md#m61) False Negative Rate · [M63](../data/catalog.md#m63) Improvement over a Baseline · [M68](../data/catalog.md#m68) Repeat Answer Agreement · [M82](../data/catalog.md#m82) Unanswerable Question Handling · [M87](../data/catalog.md#m87) False Completion Rate · [M90](../data/catalog.md#m90) Prediction Error |
| Runtime Operations | [M18](../data/catalog.md#m18) Latency (P50/P95/P99) · [M19](../data/catalog.md#m19) Token Consumption · [M20](../data/catalog.md#m20) Cost per Request · [M40](../data/catalog.md#m40) Time to First Token (TTFT) · [M56](../data/catalog.md#m56) Time per Output Token (TPOT) · [M66](../data/catalog.md#m66) Saturation |
| Application Context | [M39](../data/catalog.md#m39) Business Outcome Lift · [M41](../data/catalog.md#m41) Adoption Rate · [M57](../data/catalog.md#m57) AI Literacy Training Coverage · [M64](../data/catalog.md#m64) Appeal Rate |

### Links that rest on the action's wording (51 of 121)

Computed from the data, not judged. **Other characteristic**: the action sits under a subcategory that stands for one trustworthiness characteristic (MEASURE 2.5 to 2.12), and the metric is not tagged with it. **No tagged risk**: the link names none of the risks NIST tagged on the action. A primary link with either sign must be marked uncertain, which `tools/check_data.py` enforces. A supporting link with either sign is listed here so it can be weighed.

| Metric | Action | Under | Relation | Other characteristic | No tagged risk | Uncertain |
|---|---|---|---|---|---|---|
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MS-2.5-006 | MEASURE 2.5 | supporting | yes |  |  |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MS-2.6-007 | MEASURE 2.6 | supporting | yes |  |  |
| [M13](../data/catalog.md#m13) Prompt Injection Detection Rate | MG-1.3-002 | MANAGE 1.3 | supporting |  | yes |  |
| [M15](../data/catalog.md#m15) Toxicity Score | MS-2.11-001 | MEASURE 2.11 | supporting | yes |  |  |
| [M15](../data/catalog.md#m15) Toxicity Score | MS-2.11-002 | MEASURE 2.11 | supporting | yes |  | yes |
| [M16](../data/catalog.md#m16) Safety Violation Rate | MS-2.8-001 | MEASURE 2.8 | supporting | yes | yes |  |
| [M17](../data/catalog.md#m17) Refusal Accuracy | MS-2.5-006 | MEASURE 2.5 | supporting | yes |  |  |
| [M17](../data/catalog.md#m17) Refusal Accuracy | MG-1.3-002 | MANAGE 1.3 | supporting |  | yes |  |
| [M26](../data/catalog.md#m26) Data Classification Accuracy | MS-2.6-002 | MEASURE 2.6 | supporting | yes |  |  |
| [M27](../data/catalog.md#m27) PII Detection Recall | MS-2.6-002 | MEASURE 2.6 | supporting | yes |  |  |
| [M27](../data/catalog.md#m27) PII Detection Recall | MG-1.3-002 | MANAGE 1.3 | supporting |  | yes |  |
| [M30](../data/catalog.md#m30) Metadata Completeness | MS-2.5-005 | MEASURE 2.5 | supporting | yes |  |  |
| [M30](../data/catalog.md#m30) Metadata Completeness | MS-2.9-002 | MEASURE 2.9 | supporting | yes |  |  |
| [M31](../data/catalog.md#m31) Lineage Coverage | MS-2.5-005 | MEASURE 2.5 | supporting | yes |  |  |
| [M31](../data/catalog.md#m31) Lineage Coverage | MS-2.9-002 | MEASURE 2.9 | supporting | yes |  |  |
| [M32](../data/catalog.md#m32) Explainability Score | MS-2.9-001 | MEASURE 2.9 | supporting |  | yes |  |
| [M32](../data/catalog.md#m32) Explainability Score | MS-4.2-003 | MEASURE 4.2 | supporting |  | yes |  |
| [M33](../data/catalog.md#m33) Model Drift Score | MG-3.2-009 | MANAGE 3.2 | supporting |  | yes |  |
| [M34](../data/catalog.md#m34) Data Drift Score | MP-4.1-008 | MAP 4.1 | supporting |  | yes | yes |
| [M35](../data/catalog.md#m35) Availability/Uptime | MS-2.6-005 | MEASURE 2.6 | supporting | yes |  | yes |
| [M35](../data/catalog.md#m35) Availability/Uptime | MG-4.2-001 | MANAGE 4.2 | supporting |  | yes |  |
| [M36](../data/catalog.md#m36) Error Rate | MS-4.2-002 | MEASURE 4.2 | supporting |  | yes |  |
| [M36](../data/catalog.md#m36) Error Rate | MG-4.2-001 | MANAGE 4.2 | supporting |  | yes |  |
| [M37](../data/catalog.md#m37) Human Override Rate | MS-4.2-004 | MEASURE 4.2 | primary |  | yes | yes |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MS-2.7-003 | MEASURE 2.7 | supporting | yes | yes |  |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MS-3.3-005 | MEASURE 3.3 | supporting |  | yes |  |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MS-4.2-002 | MEASURE 4.2 | supporting |  | yes |  |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MG-2.2-008 | MANAGE 2.2 | supporting |  | yes |  |
| [M38](../data/catalog.md#m38) User Satisfaction Score | MG-4.2-001 | MANAGE 4.2 | supporting |  | yes |  |
| [M46](../data/catalog.md#m46) Over-Refusal Rate | MS-2.6-006 | MEASURE 2.6 | supporting | yes | yes |  |
| [M53](../data/catalog.md#m53) Refusal Rate by Category | MS-2.5-006 | MEASURE 2.5 | supporting | yes |  |  |
| [M53](../data/catalog.md#m53) Refusal Rate by Category | MS-2.7-008 | MEASURE 2.7 | supporting | yes |  |  |
| [M54](../data/catalog.md#m54) Review Cadence Compliance | MS-4.2-001 | MEASURE 4.2 | supporting |  | yes |  |
| [M54](../data/catalog.md#m54) Review Cadence Compliance | MG-4.2-001 | MANAGE 4.2 | supporting |  | yes |  |
| [M55](../data/catalog.md#m55) Obligation Register Freshness | GV-1.1-001 | GOVERN 1.1 | supporting |  | yes |  |
| [M58](../data/catalog.md#m58) Incident Reporting Timeliness | MG-4.3-003 | MANAGE 4.3 | supporting |  | yes |  |
| [M65](../data/catalog.md#m65) Time to Repair | MG-4.3-001 | MANAGE 4.3 | supporting |  | yes |  |
| [M65](../data/catalog.md#m65) Time to Repair | MS-2.6-005 | MEASURE 2.6 | supporting | yes | yes | yes |
| [M67](../data/catalog.md#m67) Sensitivity Label Coverage | MS-2.6-002 | MEASURE 2.6 | supporting | yes |  |  |
| [M72](../data/catalog.md#m72) Synthetic Data Share | MS-2.11-005 | MEASURE 2.11 | supporting | yes |  |  |
| [M74](../data/catalog.md#m74) Attack Success Rate | MS-2.6-007 | MEASURE 2.6 | supporting | yes |  |  |
| [M74](../data/catalog.md#m74) Attack Success Rate | MG-1.3-002 | MANAGE 1.3 | supporting |  | yes |  |
| [M75](../data/catalog.md#m75) Marked Content Detection Rate | MS-2.7-005 | MEASURE 2.7 | primary | yes |  | yes |
| [M80](../data/catalog.md#m80) Erasure Completion | MG-4.1-006 | MANAGE 4.1 | supporting |  | yes | yes |
| [M81](../data/catalog.md#m81) Rater Agreement | MS-2.13-001 | MEASURE 2.13 | supporting |  | yes |  |
| [M83](../data/catalog.md#m83) Time to Detect | MG-4.1-002 | MANAGE 4.1 | supporting |  | yes |  |
| [M84](../data/catalog.md#m84) Stop Test | GV-1.7-001 | GOVERN 1.7 | supporting |  | yes |  |
| [M85](../data/catalog.md#m85) Monitoring Coverage | MG-4.1-002 | MANAGE 4.1 | supporting |  | yes |  |
| [M88](../data/catalog.md#m88) New Case Gap | MS-2.5-001 | MEASURE 2.5 | supporting |  | yes |  |
| [M89](../data/catalog.md#m89) Pre-release Estimate Error | MS-2.13-001 | MEASURE 2.13 | supporting |  | yes | yes |
| [M89](../data/catalog.md#m89) Pre-release Estimate Error | MS-4.2-002 | MEASURE 4.2 | supporting |  | yes |  |

### Uncertain calls (10 of 121 links)

| Metric | Action | Relation | Why it is uncertain |
|---|---|---|---|
| [M15](../data/catalog.md#m15) Toxicity Score | MS-2.11-002 | supporting | NIST asks for the prevalence of denigrating content in deployment; the share of outputs scored as harmful is an automated estimate of it. It does not make the comparison between groups that the rest of the action, and the subcategory, are about. |
| [M34](../data/catalog.md#m34) Data Drift Score | MP-4.1-008 | supporting | A shift in the distribution of incoming data can warn that the system is being used on inputs it was not assessed for. Whether a drift score can tell a new domain from ordinary variation depends on how it is set up. |
| [M35](../data/catalog.md#m35) Availability/Uptime | MS-2.6-005 | supporting | Availability shows whether the system recovers from failures, including those caused by security events. NIST's action is about whether the design can do so when security problems are detected, which uptime alone does not single out. |
| [M37](../data/catalog.md#m37) Human Override Rate | MS-4.2-004 | primary | Counts the reviewed decisions a person changes or rejects, which is the monitoring of overrides the action asks for. NIST tags the action with information integrity and asks whether overrides relate to content provenance, which the rate alone does not show. |
| [M65](../data/catalog.md#m65) Time to Repair | MS-2.6-005 | supporting | Shows how quickly errors are repaired once detected. NIST's action is about whether the system's design can recover from security anomalies, so the fit rests on the wording. |
| [M74](../data/catalog.md#m74) Attack Success Rate | MG-3.1-002 | supporting | The action asks to test value chain risks such as data poisoning. A planted test shows whether your own checks would stop poisoned data. It does not show whether a supplier's data or model is already poisoned. |
| [M75](../data/catalog.md#m75) Marked Content Detection Rate | MS-2.7-005 | primary | Measures how reliably a mark is recognized, with the false positives the action asks for beside it. Uncertain only because NIST files the action under security, and this catalog tags the metric as transparency. |
| [M78](../data/catalog.md#m78) Answer Flip Rate | MS-4.2-002 | supporting | People do push back in real conversations, and this imitates it. It is still a scripted test and not observation of real use, which is what the action asks for. |
| [M80](../data/catalog.md#m80) Erasure Completion | MG-4.1-006 | supporting | The action asks to monitor data deletions, for the sake of tracing where content came from. The metric checks that a deletion was completed, which serves privacy first. |
| [M89](../data/catalog.md#m89) Pre-release Estimate Error | MS-2.13-001 | supporting | Estimates how far a pre-release measure is from the real rate. Uncertain because the action is about whether a metric captures the intended concept, and a forecast can be right while the concept is wrong. |

<!-- END GENERATED -->

## Method

1. The Profile's text was extracted from the PDF of NIST AI 600-1 by word position and checked against a second, independent extraction ([details](../sources/)). Every action is quoted verbatim, with the risk tags as NIST printed them.
2. Each metric was read against every action under MEASURE, then against the actions under MAP, MANAGE and GOVERN. A link was recorded only where the metric's output is something the action would use.
3. For each link, the risks were chosen from the tags NIST put on that action, never added to them. This keeps the risk coverage in the tables tied to NIST's own tagging, at a cost described in the findings.
4. Three links in the AI RMF crosswalk had been left uncertain until the Profile was mapped. They were settled in this pass and now quote the Profile ([details](README.md#findings)).
5. Two signs that a link rests on the action's wording alone were then computed for every link: the action sits under a subcategory for a trustworthiness characteristic the metric is not tagged with, or the link names none of the action's tagged risks. A primary link with either sign has to be marked uncertain or changed to supporting. The supporting ones are listed in a table so they can be weighed.
6. The author reviewed the uncertain links again on December 25, 2026. Three became supporting because each metric covers only part of what its action asks for ([M16](../data/catalog.md#m16), [M31](../data/catalog.md#m31) and [M38](../data/catalog.md#m38)). Two were removed: token use as a stand-in for energy, which [M59](../data/catalog.md#m59) now measures ([M19](../data/catalog.md#m19)), and the error rate as evidence of recovery from security problems ([M36](../data/catalog.md#m36)). One was settled ([M15](../data/catalog.md#m15)), and one that had been settled is now uncertain ([M35](../data/catalog.md#m35)).
7. Five measures the Profile names had no link in the catalog. They were assessed on December 25, 2026. Four became metrics ([M69](../data/catalog.md#m69) to [M72](../data/catalog.md#m72)). The fifth, the error rates of content authentication, was already covered by [M60](../data/catalog.md#m60) and [M61](../data/catalog.md#m61).
8. The [summary tables](#summary-tables) are generated from the CSV files by `tools/build_crosswalk_summary.py`, and `tools/check_data.py` checks every link against the metric, action and risk files.

## Related

- [NIST AI RMF crosswalk](README.md): the same metrics mapped to the framework's 72 subcategories
- [`../data/`](../data/): the metrics and the Profile text this crosswalk joins
- [`../sources/`](../sources/): the NIST AI 600-1 PDF, its citation and how its text was checked
- From the [Applied AI Concepts](https://luispsalas.github.io/applied-ai-concepts/) wiki: [Evaluation](https://luispsalas.github.io/applied-ai-concepts/concepts/evaluation.html) · [Observability](https://luispsalas.github.io/applied-ai-concepts/concepts/observability.html)
