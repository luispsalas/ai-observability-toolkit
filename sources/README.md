# Sources

Primary documents this toolkit quotes or maps against, kept here so every claim can be checked against the exact version it was built from.

## Registry

[`sources.csv`](sources.csv) lists every source the toolkit cites, each with a permanent id (`S01`, `S02`, …), title, authors, year, identifier and link. The metric audit ([`../data/metric-audit.csv`](../data/metric-audit.csv)) cites sources by these ids. Each entry was checked against the arXiv record or the publisher's page when it was added, not written from memory. Research papers are cited, not copied: only the three NIST documents below, which NIST allows to be reprinted, are kept here in full. Most entries are arXiv preprints, which are not peer-reviewed; `kind` says which.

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

## Sources for the data quality pages

The [data quality dimensions](../data-quality/) and [Trust Tiers](../data-quality/trust-tiers.md) pages cite S73 to S80. Their texts are not kept here, because most of them are not published under terms that allow a copy. Every quotation on those pages was checked word for word against a copy read on November 11, 2026:

- **S75**, the UK's Government Data Quality Framework, from its GOV.UK page. GOV.UK records no change to it since it was first published on December 3, 2020.
- **S77** (BCBS 239) and **S78**, from the Bank for International Settlements' PDFs. The live site refused automated downloads, so both were read from Internet Archive copies of the same addresses, captured on January 4, 2026 and December 14, 2025. The Bank's page for BCBS 239 lists it as current.
- **S73**, Article 10 of the EU AI Act, from EUR-Lex.
- **S79** and **S80**, from the Databricks and Google pages linked in the registry.
- **S76**, ISO/IEC 25012, only from ISO's public page for the standard. The standard itself was not read.
