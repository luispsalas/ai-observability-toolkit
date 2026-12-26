# Sources

Primary documents this toolkit quotes or maps against, kept here so every claim can be checked against the exact version it was built from.

**Contents:** [Registry](#registry) · [NIST AI 100-1: AI Risk Management Framework (AI RMF 1.0)](#nist-ai-100-1-ai-risk-management-framework-ai-rmf-10) · [NIST AI 600-1: Generative AI Profile](#nist-ai-600-1-generative-ai-profile) · [NIST AI RMF Playbook](#nist-ai-rmf-playbook) · [EU AI Act](#eu-ai-act) · [Code of Practice and GDPR](#code-of-practice-and-gdpr) · [Code of Practice on marking AI-generated content](#code-of-practice-on-marking-ai-generated-content) · [The data quality pages](#sources-for-the-data-quality-pages) · [The ISO/IEC standards page](#sources-for-the-isoiec-standards-page) · [The AI-driven search use case](#sources-for-the-ai-driven-search-use-case) · [Improving what can't be graded](#sources-for-improving-what-cant-be-graded) · [The prompt evaluation use case](#sources-for-the-prompt-evaluation-use-case) · [The metrics taken from the Generative AI Profile](#sources-for-the-metrics-taken-from-the-generative-ai-profile) · [The runtime monitoring use case](#sources-for-the-runtime-monitoring-use-case) · [The metrics taken from the EU AI Act](#sources-for-the-metrics-taken-from-the-eu-ai-act) · [The metrics taken from the wiki's signals](#sources-for-the-metrics-taken-from-the-wikis-signals) · [Rater agreement, unanswerable questions, detection and stopping](#sources-for-rater-agreement-unanswerable-questions-detection-and-stopping) · [Agents and their monitoring](#sources-for-agents-and-their-monitoring) · [What a test score proves](#sources-for-what-a-test-score-proves) · [Errors in predicted numbers](#sources-for-errors-in-predicted-numbers)

## Registry

[`sources.csv`](sources.csv) lists every source the toolkit cites, each with a permanent id (`S01`, `S02`, …), title, authors, year, identifier and link. The metric audit ([`../data/metric-audit.csv`](../data/metric-audit.csv)) cites sources by these ids. Each entry was checked against the arXiv record or the publisher's page when it was added, not written from memory. Research papers are cited, not copied: only the NIST documents and the EU legal texts below, whose publishers allow them to be reproduced, are kept here in full. Most entries are arXiv preprints, which are not peer-reviewed; `kind` says which.

## NIST AI 100-1: AI Risk Management Framework (AI RMF 1.0)

| | |
|---|---|
| **Files** | [`NIST.AI.100-1.pdf`](NIST.AI.100-1.pdf), 48 pages, and [`NIST.AI.100-1.txt`](NIST.AI.100-1.txt), its text in reading order (`pdftotext`, SHA-256 `7cf380a1e7c019fa2124ed10b66e20b61bd75d90a57ae07035f4ab35d75a0516`), which `tools/check_data.py` searches to confirm quotations |
| **Citation** | Tabassi E (2023), *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, National Institute of Standards and Technology, Gaithersburg, MD, https://doi.org/10.6028/NIST.AI.100-1 (Accessed October 12, 2026) |
| **Downloaded from** | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf, the primary resource registered for the DOI in Crossref |
| **SHA-256** | `7576edb531d9848825814ee88e28b1795d3a84b435b4b797d3670eafdc4a89f1` |
| **Used by** | [`data/nist-ai-rmf.csv`](../data/nist-ai-rmf.csv) (Tables 1 to 4, extracted by [`tools/extract_nist_rmf.py`](../tools/extract_nist_rmf.py)) and the [NIST AI RMF crosswalk](../crosswalk/), whose quotations marked `AI RMF 1.0 §…` come from this file |

**Status of this version.** As of October 12, 2026, NIST's [AI RMF page](https://www.nist.gov/itl/ai-risk-management-framework) still offers version 1.0 for download and states that it "is being revised as part of the White House AI Action Plan." Everything here is pinned to 1.0. When a revision is published, the extraction and the crosswalk have to be redone against it, and this file will say so.

**Author.** The PDF's title page names no author. The name comes from the DOI's Crossref record, which lists Elham Tabassi. The citation follows NIST's recommended format for technical series publications.

**Reuse.** NIST's [copyright and licensing statement](https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications) says that works by NIST employees are not subject to copyright protection in the United States. Outside the United States, NIST grants a worldwide, royalty-free right to reprint them. This is why the PDF and the verbatim text of its tables can be included here.

**How the extracted text was checked.** All 19 categories and 72 subcategories were compared with a second, independent extraction of the same PDF (`pdftotext -raw`, which follows the document's own content order). 85 of the 91 texts match word for word. The other 6 match letter for letter: there, the second extraction drops spaces in justified lines or keeps the hyphens of words broken across lines.

## NIST AI 600-1: Generative AI Profile

| | |
|---|---|
| **File** | [`NIST.AI.600-1.pdf`](NIST.AI.600-1.pdf), 64 pages |
| **Citation** | National Institute of Standards and Technology (2024), *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, Gaithersburg, MD, https://doi.org/10.6028/NIST.AI.600-1 (Accessed November 9, 2026) |
| **Downloaded from** | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, the primary resource registered for the DOI in Crossref, and the address the DOI redirects to |
| **SHA-256** | `6e73620ab6b64e90ef2c04bf0e0d6246185a2f4b1b13cab0df494496cff89b6a` |
| **Used by** | [`data/nist-genai-profile-risks.csv`](../data/nist-genai-profile-risks.csv) and [`data/nist-genai-profile-actions.csv`](../data/nist-genai-profile-actions.csv), extracted by [`tools/extract_nist_genai_profile.py`](../tools/extract_nist_genai_profile.py), and the [Generative AI Profile crosswalk](../crosswalk/nist-genai-profile-crosswalk.md). Three links in the AI RMF crosswalk, marked `GAI Profile …`, also quote it |

**Status of this version.** The title page is dated July 2024, and the Crossref record gives July 26, 2024. The file's own metadata shows it was created on August 5, 2024 and last modified on March 24, 2025, so the copy NIST serves has been touched since release. No version number is printed. As of November 9, 2026, NIST's [AI RMF page](https://www.nist.gov/itl/ai-risk-management-framework) lists the Profile as released on July 26, 2024 and announces no revision of it. The same page says the AI RMF 1.0, which the Profile builds on, is being revised. When either changes, the extraction and the crosswalk have to be redone.

**Author.** The title page names no author, and the Crossref record lists the institute itself. The acknowledgments name the NIST Generative AI Public Working Group and eight NIST staff and guest researchers.

**Reuse.** The same NIST [statement](https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications) that covers the framework covers this publication, which is why the PDF and the verbatim text of its tables are included here.

**What was extracted.** The 12 risks with their definitions, from the numbered list in section 2, and the 212 suggested actions in section 3, which are listed under 49 of the framework's 72 subcategories. Each action keeps NIST's id, its wording, its risk tags and the AI actor tasks listed for its subcategory. The risk ids `R01` to `R12` are this repository's, following the order of NIST's list: the document does not number the risks beyond that list.

**How the extracted text was checked.** The tables have three columns, and the extractor assigns each word to a column by its position on the page. All 224 texts (12 risk definitions and 212 actions with their tags) were then looked up, letter for letter, in a second, independent extraction of the same PDF (`pdftotext -raw`, which follows the document's own content order). 221 were found whole. The other 3 were found in two pieces, because a footnote mark or a page break falls inside them. The check was seen to fail when the column boundary was moved: it then rejected more than 150 actions. The extractor also stops unless every line of the table pages is accounted for, the action ids are numbered without gaps, and every risk tag resolves.

**Where the document is irregular.** These are recorded so that the data can be compared with the PDF:

- One action id is misprinted as `GV4.3--001`. It is the first action under GOVERN 4.3 and is stored as `GV-4.3-001`.
- The list in section 2 names one risk *Harmful Bias or Homogenization*, while the section title and all 57 tags say *Harmful Bias and Homogenization*. `nist-genai-profile-risks.csv` keeps the list's wording, and `risk_tags` keeps each tag as printed.
- Eight tags are printed in a shorter or different form: *Environmental* (4 tags), *CBRN Information and Capability* (2), *Human AI Configuration* (1), and one tag on MG-3.2-004 that joins two risks with a comma where the others use a semicolon. `risk_ids` resolves them, and `risk_tags` keeps them as printed.
- GV-1.4-002 carries the tag *Civil Rights violations*, which is not one of the 12 risks. It is kept in `risk_tags` and has no risk id.
- Two footnote marks inside action text were left out, as were the footnotes themselves.
- The Profile repeats the framework's wording for each subcategory it covers. For 40 of the 49 it matches the framework PDF letter for letter. Eight differ only in capitals (*AI Actors* for *AI actors*) and one, GOVERN 1.5, in wording. The framework PDF stays the authority for subcategory wording here.

## NIST AI RMF Playbook

| | |
|---|---|
| **Files** | [`NIST-AI-RMF-Playbook.json`](NIST-AI-RMF-Playbook.json) (all 72 subcategories as structured data) and [`NIST-AI-RMF-Playbook.pdf`](NIST-AI-RMF-Playbook.pdf) (147 pages) |
| **Citation** | National Institute of Standards and Technology, *NIST AI RMF Playbook*, NIST Trustworthy and Responsible AI Resource Center, https://airc.nist.gov/airmf-resources/playbook/ (Accessed October 12, 2026) |
| **Downloaded from** | https://airc.nist.gov/docs/playbook.json and https://airc.nist.gov/docs/AI_RMF_Playbook.pdf, both linked from the Playbook page that NIST's AI RMF page points to |
| **SHA-256** | JSON `aecbee3d3c8820816d295b11d10fb61324b17c25c2ff39ee95e2aa5654555bba` · PDF `65d6101d806502875aadb0fd19a75c3a9cc9a5e9461129e9398a39192d8202d2` |
| **Version** | The Playbook has no version number. The latest entry in its [audit log](https://airc.nist.gov/airmf-resources/playbook/audit-log/) is August 2023, and the PDF's own metadata gives a creation date of August 2, 2024. |
| **Used by** | The [crosswalk](../crosswalk/): links whose `basis` starts with `Playbook` quote this file's JSON, and `tools/check_data.py` confirms each quotation word for word |

**What it is.** NIST's companion to the framework: for each subcategory, an explanation, suggested actions, questions to document and references. The Playbook states that it is "neither a checklist nor set of steps to be followed in its entirety" and that its suggestions are voluntary, and the framework says "NIST plans to update the AI RMF Playbook frequently."

**Its wording differs from the framework in places.** The subcategory text in the Playbook matches the framework PDF letter for letter for 51 of the 72 subcategories. The other 21 differ in small edits (for example "processes, and procedures" where the framework says "processes, procedures, and practices", or "TEVV" written out in full). The framework PDF is the authority for the subcategory wording in this repository, and the Playbook is quoted only for its guidance.

**Reuse.** The Playbook is a NIST publication, covered by the same [statement](https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications) as the framework. Its reference lists cite other authors' work, which is not reproduced here beyond the citations themselves.

## EU AI Act

| | |
|---|---|
| **Files** | [`eu-ai-act-2024-1689.xhtml`](eu-ai-act-2024-1689.xhtml) (the Act as published in 2024, S73) · [`eu-digital-omnibus-2026-1744.xhtml`](eu-digital-omnibus-2026-1744.xhtml) (the Digital Omnibus on AI that amended it, S89) · [`eu-ai-act-consolidated-2026-07-27.xhtml`](eu-ai-act-consolidated-2026-07-27.xhtml) (the consolidated text as of July 27, 2026, S90) |
| **Citations** | Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), OJ L, 2024/1689, 12.7.2024, CELEX 32024R1689 · Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 (Digital Omnibus on AI), OJ L, 2026/1744, 24.7.2026, CELEX 32026R1744 · consolidated text CELEX 02024R1689-20260727 (all accessed December 5, 2026) |
| **Downloaded from** | The Publications Office of the European Union, which publishes the Official Journal and runs EUR-Lex: `https://publications.europa.eu/resource/celex/<CELEX number>`, asking for the English XHTML. EUR-Lex itself returned an empty response to a script |
| **SHA-256** | 2024 Act `8f0b656302f9864cc87e040c371f209a9d65ae1a6cecc25ca5eb737e872d721a` · Omnibus `9d754652b867722807e4219c85912ce354233e58a1b4eb8c7752b4d1922993db` · consolidated `5e7719f77e8a606b257dc25958ee3222c4383300a5a34270a5b850a2ce8b8715` |
| **Used by** | The [EU AI Act crosswalk](../crosswalk/eu-ai-act-crosswalk.md) and the [application dates](../data/eu-ai-act-application-dates.csv). `tools/check_data.py` searches all three files to confirm quotations |

**Status of these versions.** The Omnibus was signed on July 8, 2026, published on July 24, 2026 and entered into force on July 27, 2026, the third day after publication. It changed, among other things, the AI literacy duty (Article 4), the data governance duty (Article 10) and the dates from which the duties for high-risk systems apply (Article 113). The consolidated text combines the two acts as of that day. Later amendments will need a new consolidated text, and the crosswalk will have to be checked against it.

**Which text is authoritative.** The consolidated text states that it is "meant purely as a documentation tool and has no legal effect". Only the acts published in the Official Journal are authentic. So the crosswalk quotes the consolidated text, which is easier to read as a whole, and the checker requires every quote to appear word for word in the authentic act the link names as well.

**How the copies were checked.** The 2024 Act was compared with the text EUR-Lex shows in a browser, article by article, and all 113 articles matched. The check was seen to fail on a copy with one article altered. The other two files come from the same Publications Office service. Every quote the crosswalk uses is found in both the consolidated text and an authentic act, so a fault in either copy would show up as a failed check.

**Reuse.** The EUR-Lex legal notice allows legal documents published in EUR-Lex to be reused under Commission Decision 2011/833/EU. It licenses consolidated texts under Creative Commons Attribution 4.0 (CC BY 4.0), with an acknowledgment of the source and an indication of any changes. The source is EUR-Lex and the Publications Office of the European Union, and the files here are kept unchanged.

## Code of Practice and GDPR

| | |
|---|---|
| **Files** | The Code's [Transparency](eu-gpai-code-transparency.pdf) (S163), [Copyright](eu-gpai-code-copyright.pdf) (S164) and [Safety and Security](eu-gpai-code-safety.pdf) (S165) chapters and its [Model Documentation Form](eu-gpai-code-model-documentation-form.docx) (S166), each with a `.txt` copy of its text for searching · [`eu-gdpr-2016-679.xhtml`](eu-gdpr-2016-679.xhtml) (the GDPR as published, S167) · [`eu-gdpr-consolidated-2016-05-04.xhtml`](eu-gdpr-consolidated-2016-05-04.xhtml) (its consolidated text) |
| **Downloaded from** | The Code: the European Commission's [Code of Practice page](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai). The GDPR: the Publications Office of the EU, CELEX 32016R0679 and 02016R0679-20160504. All on December 25, 2026 |
| **SHA-256** | Transparency `407e3a0a66327847a4bddb811fe619c8a588892ec451d23435d06485c20a4cf8` · Copyright `cdb3c117e8e51282ab61fad8af9d5cd1acaf1773a5eadce178c3d10498ca864a` · Safety and Security `d879f9b54c6068aae57ebaead9d90ddaa46f2503312b9185367a724fa8da2f4a` · form `c9319ab941744155040e4ceeddbf189efb69d6c4f063453d208eac8e2f691a6f` · GDPR `962539af03738bf552319ff4ce42d69e5f95a576307c4dfed7bf87e81b646b9d` · consolidated `a681ff22f32f125749af6e96947224369efc132edb8a95b12637e357df1056de` |
| **Used by** | The [Code of Practice and GDPR links](../crosswalk/eu-code-and-gdpr-crosswalk.md). `tools/check_data.py` searches the text files to confirm quotations |

**Status of these versions.** The Code was published on July 10, 2025, and the Commission's page, last updated on December 7, 2026, still offers that text. The Commission and the AI Board have confirmed it as an adequate voluntary tool for showing compliance. On December 25, 2026 the Publications Office listed one consolidated version of the GDPR, dated May 4, 2016. A proposal to amend the GDPR (S168) was still being negotiated.

**Reuse.** The Commission's [legal notice](https://digital-strategy.ec.europa.eu/en/pages/legal-notice) licenses content the EU owns on that website under Creative Commons Attribution 4.0 (CC BY 4.0) unless otherwise indicated, and the Code's files carry no other notice. Credit: *Code of Practice for General-Purpose AI Models*, European Union. The PDF, Word and GDPR files are unchanged. The `.txt` files hold only the extracted text. The GDPR is reused on the same terms as [the AI Act](#eu-ai-act).

## Code of Practice on marking AI-generated content

| | |
|---|---|
| **Files** | [`eu-marking-code.pdf`](eu-marking-code.pdf) (S169, 38 pages) and [`eu-marking-code.txt`](eu-marking-code.txt), its text for searching (`pdftotext`) |
| **Downloaded from** | The European Commission's [page on the code](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content), on December 25, 2026 |
| **SHA-256** | PDF `7bd22c5a3c56eaefda27a5bf7a6118198ef2a9c9255241bd97abf7cdedf9bc28` |
| **Used by** | The [Codes of Practice and GDPR links](../crosswalk/eu-code-and-gdpr-crosswalk.md). `tools/check_data.py` searches the text to confirm quotations |

**Status of this version.** Published as final on June 10, 2026. The Commission's page says that the Commission and the AI Board have confirmed it as an adequate voluntary tool for showing compliance with Article 50.

**Reuse.** On the same terms as the [other code](#code-of-practice-and-gdpr). Credit: *Code of Practice on Transparency of AI-Generated Content*, European Union.

## Sources for the data quality pages

The [data quality dimensions](../data-quality/) and [Trust Tiers](../data-quality/trust-tiers.md) pages cite S73 to S80, S130 and S131. Their texts are not kept here, because most of them are not published under terms that allow a copy. Every quotation on those pages was checked word for word against a copy read on November 11, 2026, except where a later date is given:

- **S75**, the UK's Government Data Quality Framework, from its GOV.UK page. GOV.UK records no change to it since it was first published on December 3, 2020.
- **S77** (BCBS 239) and **S78**, from the Bank for International Settlements' PDFs. The live site refused automated downloads, so both were read from Internet Archive copies of the same addresses, captured on January 4, 2026 and December 14, 2025. The Bank's page for BCBS 239 lists it as current.
- **S73**, Article 10 of the EU AI Act, from EUR-Lex. The whole Act is now kept here, [above](#eu-ai-act).
- **S79** and **S80**, from the Databricks and Google pages linked in the registry.
- **S130** (Databricks) and **S131** (the Open Knowledge Format, at the commit linked in the registry), read on December 25, 2026.
- **S76**, ISO/IEC 25012, only from ISO's public page for the standard. The standard itself was not read.

## Sources for the ISO/IEC standards page

The [ISO/IEC standards page](../crosswalk/iso-iec-standards.md) cites S76 and S112 to S117. ISO's standards are sold, so nothing from them is kept here beyond clause numbers and headings, and none of them was read in full.

- **S112**, ISO/IEC 42001:2023, from its public scope and the contents page that the German standards body DIN publishes, read on December 24, 2026.
- **S113**, the crosswalk by Microsoft that NIST lists, read in full from NIST's site on the same day. It is cited, not copied, because it states no license.
- **S114**, ISO's open data file of December 9, 2026, for the scope, edition and status of every ISO/IEC standard the page names, including S76 and S115 to S117.

## Sources for the AI-driven search use case

The [AI-driven search page](../use-cases/ai-search/) cites S03, S20, S22 and S118 to S127. They were read on December 24, 2026.

- **S118**, **S119**, **S123** and **S127**: the abstract only.
- **S120**, **S121**, **S122** and **S124**: the abstract, and the passages behind each figure in the full text. None was read from start to end.
- **S125**, Google's guidelines for its search raters: the sections on the purpose of rating and on the Needs Met scale, in the edition dated December 10, 2026. Google replaces the file at the same address, so a later edition may differ.
- **S126**, Google's guide for website owners, which describes how its AI search features relate to its ranking systems.

## Sources for improving what can't be graded

The [page on improving ungraded output](../improving/) cites S06 and S132 to S141. They were read on December 25, 2026.

- **S132** to **S140**, the research papers, and **S06**: the abstract, and the passages behind each figure in the full text. None was read from start to end. S139 was read from its copy at PubMed Central and S140 from University College London's repository, because the publishers' pages refused automated access.
- **S141**, the Editorial Freelancers Association's page of service definitions: the four kinds of editing.

## Sources for the prompt evaluation use case

The [prompt evaluation page](../use-cases/prompt-evaluation/) cites S08, S142, S143 and S145, and its metric, Repeat Answer Agreement ([M68](../data/catalog.md#m68)), cites S02, S142 and S144. They were read on December 25, 2026.

- **S142**, on answers that change between identical runs: the abstract and the section that defines the measure, in the version published by the Association for Computational Linguistics.
- **S143**, on reusing a test set: the published record and, for the passages behind the claim, the abstract and introduction of the authors' longer paper on arXiv, *Generalization in Adaptive Data Analysis and Holdout Reuse*.
- **S08**: the sections on repeated answers and on comparing two models.
- **S144**, promptfoo's command line reference: the options for repeating a test and turning the cache off.
- **S145**, the Prompt Portfolio, at the commit linked in the registry: the results of three of its entries, read in full.

## Sources for the metrics taken from the Generative AI Profile

The audit rows of [M69](../data/catalog.md#m69) to [M72](../data/catalog.md#m72) cite S62 and S146 to S154. They were read on December 25, 2026.

- **S62**, **S146**, **S147**, **S149**, **S150** and **S154**, the research papers: the abstract, and the passages in the full text that define each measure. None was read from start to end. S154 is a preprint, and so is S150.
- **S153**, on model collapse: the abstract in the published record, which lists a correction of March 2025. The correction itself was not read.
- **S151**, NIST's guide to security measures: the sections on implementation and efficiency measures.
- **S152**, Google's chapter on incident reviews: the passages on follow-up actions.
- **S148**, Microsoft's page on detecting protected material: what the text and code filters flag.

## Sources for the runtime monitoring use case

The [runtime monitoring page](../use-cases/runtime-monitoring/) cites S155 to S161, and its metric, Alert Check Coverage ([M73](../data/catalog.md#m73)), cites S156 and S160 to S162. They were read on December 25, 2026.

- **S155**, Falco's published rules: the list of rules in each of the three sets, and the description and condition of those that bear on the agent's actions.
- **S156**, Prometheus's advice on alerting: the section on monitoring the monitoring.
- **S157**, MITRE's entry on disabling security tools: the description.
- **S158**, the report of the fault that stopped Falco from starting, with the Linux change it names.
- **S159**, the Loghub-3.0 preprint, and **S161**, on exceptions in alert rules: the abstracts only.
- **S160**, NIST's catalog of security controls: the statement and guidance of SI-4(9), SI-6 and CA-7, in release 5.2.0.
- **S162**, the Prometheus Operator's page on its Watchdog alert, read in full.

## Sources for the metrics taken from the EU AI Act

The audit rows of [M74](../data/catalog.md#m74) to [M76](../data/catalog.md#m76) cite S47, S51, S73 and S169 to S178, and the [EU AI Act crosswalk](../crosswalk/eu-ai-act-crosswalk.md) cites S179. S169 to S179 were read on December 25, 2026.

- **S169**, the code on marking content: the measures of both sections.
- **S170**, NIST's taxonomy of attacks: the passages on poisoning, on testing defenses and on watermarking.
- **S171** to **S174**, **S176** and **S177**, the research papers: the abstract, and the passages behind each figure in the full text. None was read from start to end. S171, S172 and S174 were read as preprints.
- **S175** and **S178**, both preprints of 2026: the abstract and introduction.
- **S179**, an opinion article on incident rates: most of the article.

## Sources for the metrics taken from the wiki's signals

The audit rows of [M77](../data/catalog.md#m77) to [M80](../data/catalog.md#m80) cite S167 and S180 to S188, and those of [M10](../data/catalog.md#m10) and [M43](../data/catalog.md#m43) cite S189. S180 to S189 were read on December 25, 2026.

- **S180**, EU guidance on automated decisions: the passage on human involvement. The European Data Protection Board later endorsed these guidelines.
- **S181**, on policies that require human oversight: the abstract only.
- **S182** to **S186**, the research papers: the abstract, and the passages behind each figure in the full text. None was read from start to end. S182 was read as a preprint.
- **S187**, the European Data Protection Board's report on the right to erasure: the summary and the section on backups.
- **S188**, on recovering text from embeddings: the abstract only.
- **S189**, a preprint on tracing extracted data: the definition of its five levels and the results on figures missing from quotations.

## Sources for rater agreement, unanswerable questions, detection and stopping

The audit rows of [M81](../data/catalog.md#m81) to [M84](../data/catalog.md#m84) cite S06, S07, S110 and S190 to S198. S190 to S198 were read on December 25, 2026, each in part.

- **S190**, a survey of agreement coefficients: the sections on chance agreement and on what value is good enough.
- **S191**, a preprint on correcting an AI judge's scores: the abstract only.
- **S192** and **S194**, two benchmarks: the abstract and the definitions of the measures. Both were read as preprints.
- **S193**, a preprint on why models invent answers: the abstract only.
- **S195**, Mandiant's yearly report on intrusions: the summary on Google Cloud's website. Its figures cover security intrusions in general and not AI systems.
- **S196**, the UK AI Security Institute's incident report: the timeline and the section on detection.
- **S197**, Anthropic's review of its own incidents: the passages on the incident of January 2026. The company is reporting on its own model.
- **S198**, an experiment on shutdown: the abstract and the setup.

## Sources for agents and their monitoring

The audit rows of [M85](../data/catalog.md#m85) to [M87](../data/catalog.md#m87), and the revised row of [M42](../data/catalog.md#m42), cite S199 to S205. They were read on December 25, 2026, each in part.

- **S199**, a preprint on agents changing their own records: the abstract, the introduction and the section on mitigations.
- **S200**, OpenAI's report on two cases of weakened monitoring: the account of both cases and the response.
- **S201** and **S202**, two OpenAI pages on how it monitors its models: the passages on what the monitoring covers. In all three, the company reports on its own systems.
- **S203**, a workshop paper on false reports of success: the abstract, the introduction and the limitations.
- **S204**, a preprint on agents that recover from errors: the definitions of its measures. Its results come from planted faults, so they are not used here.
- **S205**, a preprint on what logs show of an attack: the abstract, the main finding and the implications.

## Sources for what a test score proves

The page on [what a score proves](../score-evidence/) and the audit rows of [M88](../data/catalog.md#m88) and [M89](../data/catalog.md#m89) cite S206 to S212. They were read on December 25, 2026, each in part.

- **S206**, the test based on the order of the questions: the abstract, the method and the limitations. Read as a preprint.
- **S207**, a preprint by OpenAI on forecasting problems before release: the results on accuracy, the public data set and the limitations. The company is reporting on its own models.
- **S208**, an audit of three tests for leaked cases: the abstract. Read as a preprint.
- **S209**, a preprint that trained models with and without the test cases: the abstract and the setup. The tasks were built for the experiment.
- **S210**, a preprint on leaked cases and rankings: the abstract and the conclusion.
- **S211** and **S212**, two preprints on leaked and reworded cases: the abstracts.

## Sources for errors in predicted numbers

The audit row of [M90](../data/catalog.md#m90) cites S213 to S215. They were read on December 25, 2026, each in part.

- **S213**, on measures of forecast accuracy: the introduction, the comparison of measures and the conclusion, in the author's copy dated November 2005.
- **S214**, on choosing between two common measures: the abstract and the introduction.
- **S215**, on matching the measure to the task: the abstract and the introduction, read as a preprint.
