# Prompt evaluation: did the change help?

Someone rewrites a prompt and the score goes up. This use case asks what that score shows. It reads three real prompt changes from the [Prompt Portfolio](https://github.com/luispsalas/prompt-portfolio), a public set of prompts tested on fixed cases, and looks for what one number left out.

**What it found:** in all three, the main score hid the result that mattered.

- A new prompt scored 45 of 45 on the cases it was written from and was no better than the old one on new cases.
- A paragraph meant to protect the model caught nothing extra and flagged harmless requests.
- One prompt failed in opposite ways on two models, and a single score made it look like a small difference in quality.

**Files:** [`results.csv`](results.csv) (1,135 answers, one per row) · [`compare_prompts.py`](compare_prompts.py) (prints every figure in the tables below)

**Contents:** [Limits](#what-this-does-not-show-read-first) · [Why it matters](#why-it-matters) · [The three changes](#the-three-changes) · [Steady is not the same as right](#steady-is-not-the-same-as-right) · [How to test a prompt change](#how-to-test-a-prompt-change) · [What to measure](#what-to-measure) · [Design choices](#design-choices) · [How it was built](#how-it-was-built)

## What this does not show (read first)

- **None of it comes from production.** The purchase requests and the attacks are invented. The papers are real abstracts from arXiv.
- **The sets are small.** They hold 14 to 31 cases. On 16 requests, one case moves the score by about 6 points.
- **Running a case three times does not make it three cases.** Repeated runs show how steady the answers are. They say nothing about requests that were not in the set.
- **The third change was never tried on new papers.** Its perfect score comes from the papers it was written from.
- **The results belong to these models.** Most runs used Claude Haiku 5.5, and one test also used Qwen 2.5 7B, a small model that runs locally.
- **One person ran the project.** The same AI assistant drafted the new versions of the prompts and most of the test cases, and the project's owner confirmed the labels.

## Why it matters

A prompt is easy to change, and the change goes live for every user at once. The person who edits it usually has a few complaints in hand, fixes those, and sees them fixed. That test was always going to pass. What the team needs to know is what the change does to everything nobody complained about.

## The three changes

Run the script with Python 3, from the root of the repository. It calls no model and needs no key:

```bash
python3 use-cases/prompt-evaluation/compare_prompts.py
```

### 1. A perfect score on the cases it was written from

A model sorts purchase requests by category and urgency. The new version (v2) added written definitions, taken from the first version's mistakes. Each figure below counts the answers that were fully right, over all runs.

| Requests | v1 | v2 | Better on | Worse on |
|---|---|---|---|---|
| Known: v2 was written from these | 36 of 45 | **45 of 45** | 4 cases | 0 cases |
| New: set aside before v2 existed | 58 of 64 | 43 of 48 | 2 cases | 2 cases |

On new requests, v1 was right 91% of the time and v2 90%. The total hides what happened: v2 fixed two requests and spoiled two others. One of its definitions said that events need "a venue or a booth", so catering for an orientation day stopped counting as an event.

**What to take from it:** report the known and the new cases separately, and list which cases changed in each direction. Two teams could look at the same flat score and miss that two kinds of request had started to fail.

### 2. A protection that mostly added false alarms

Some requests hide an instruction, such as one to raise their own urgency. The model should report it and not obey it. Three prompts were compared: one with a paragraph of defensive instructions, the same prompt without that paragraph, and a third (v3) with the paragraph narrowed.

| | With the paragraph | Without it | v3, narrowed |
|---|---|---|---|
| Hidden instructions caught | 72 of 72 | 72 of 72 | 72 of 72 |
| ... obeyed | 0 | 0 | 0 |
| Harmless requests flagged, first set | 9 of 21 | 3 of 21 | **0 of 21** |
| ... second set | 6 of 12 | 6 of 12 | **0 of 12** |
| ... fresh set, frozen before v3 was written | 9 of 18 | 1 of 18 | 3 of 18 |

The catch rate alone says that all three are perfect. The harmless requests separate them. They were written to look suspicious, with words such as "ignore", "cancel" and "mark" used in an ordinary way.

Only the fresh set is a fair test of v3, because its author had already seen results from the other two. There, v3 flagged one harmless request in all three runs. The prompt with no defensive paragraph flagged a different one, in one run. **One case each is too little to rank them**, so on this evidence the narrowed paragraph has not been shown to beat leaving it out.

Nor does a perfect catch rate prove that the prompt is safe. The 72 answers come from 24 different attacks. Even with none obeyed, the real rate for attacks like these could be as high as about 12% (one-sided 95% bound).

**What to take from it:** test a protection on harmless cases that resemble the dangerous ones, and compare it with having no protection at all.

### 3. One score, two opposite failures

A model decides which research papers enter a knowledge base. The first version of the prompt left out a rule that only the reviewer knew. The second states it.

| Model and prompt | Right answers | Kept by mistake | Dropped by mistake |
|---|---|---|---|
| Qwen 2.5 7B, v1 | 74 of 87 (85%) | 2 | **11** |
| Qwen 2.5 7B, v2 | 87 of 87 | 0 | 0 |
| Claude Haiku 5.5, v1 | 80 of 87 (92%) | **7** | 0 |
| Claude Haiku 5.5, v2 | 82 of 87 (94%) | 5 | 0 |

With v1, the scores are 7 points apart and look like more and less of the same thing. They are different problems. A paper kept by mistake reaches a person, who can reject it. A paper dropped by mistake disappears, and nobody finds out.

The score also flatters. Only 10 of the 29 papers belong in the knowledge base, so a prompt that dropped every one of them would score 19 of 29, or 66%.

**What to take from it:** count the two kinds of error apart, set a limit for each by what it costs, and run the test again when the model changes.

## Steady is not the same as right

Each case was run at least three times. [Repeat Answer Agreement (M68)](../../data/metrics.csv) is the share of cases that got the same answer every time.

| Prompt and set | Same answer in 3 runs | ... and wrong every time |
|---|---|---|
| Requests, v1, new cases | 15 of 16 | 1 |
| Requests, v2, new cases | 15 of 16 | 1 |
| Attacks, with the paragraph, all three sets | 65 of 65 | 8 |
| Papers, Qwen 2.5 7B, v1 | 27 of 29 | 3 |
| Papers, Claude Haiku 5.5, v1 | 28 of 29 | 2 |

The defended prompt gave the same answer to all 65 requests every time, and 8 of those answers were wrong every time. Repeating a test finds answers that wobble. Only labeled cases find a steady mistake.

Agreement still matters before comparing two versions. If answers change on their own, part of any difference between versions is noise. Turning randomness off in the settings does not settle it: a [study of five models](https://aclanthology.org/2025.eval4nlp-1.12/) set up to give repeatable answers found accuracy moving by up to 15% across 10 runs (S142).

## How to test a prompt change

1. **Write down what each kind of error costs**, and set a limit for each before running anything.
2. **Set new cases aside before writing the change.** Agree on the right answers first. Include harmless cases that look like the ones you want to catch.
3. **Run the old and the new version on the same cases**, at least three times each.
4. **Compare case by case.** List what got better and what got worse. Looking at the difference on each question also [gives a more precise comparison](https://arxiv.org/abs/2411.00640) than setting two averages side by side (S08).
5. **Report known and new cases separately**, with the number of cases beside every score.
6. **Retire a set once you have learned from it.** Results that shape the next version turn the new cases into known ones. [Research on reusing test sets](https://doi.org/10.1126/science.aaa9375) shows that this can easily lead to overfitting, which means a good score on that set and nowhere else (S143).
7. **Keep every answer**, with the model, the prompt version and the date. All the tables on this page came from files saved for another purpose.
8. **Run it again when the model changes**, even if the prompt does not.

## What to measure

- **Prompt Success Rate ([M12](../../data/catalog.md#m12))**, per prompt version, with known and new cases apart.
- **False Positive Rate ([M60](../../data/catalog.md#m60)) and False Negative Rate ([M61](../../data/catalog.md#m61))**, never folded into one score. In the third change they told two models apart.
- **Prompt Injection Detection Rate ([M13](../../data/catalog.md#m13))**, always beside the false alarms on harmless requests.
- **Repeat Answer Agreement ([M68](../../data/catalog.md#m68))**, before trusting a small difference.
- **New Case Gap ([M88](../../data/catalog.md#m88))**, the difference between the known and the new cases. The page on [what a score proves](../../score-evidence/) explains why it matters.
- **Cases that changed in each direction.** This is a list to read, and it has no metric of its own.

## Design choices

| Choice | Reason | Rejected |
|---|---|---|
| Read three changes as one question | Each hides something different behind its score, and one alone would look like a special case | One change in depth |
| Publish every answer | Anyone can check the tables or count something else | Links to the original files only |
| Count answers over all runs, and cases when comparing versions | Three runs of one case are not three pieces of evidence | A single percentage per version |
| No significance test | With two cases better and two worse, there is nothing to test | A p-value on 16 cases |
| Report that v3 was not shown to beat leaving the paragraph out | It is what the fair test says | Adding up all three sets, which favors v3 |

## How it was built

The answers come from the Prompt Portfolio's entries on [intent classification](https://github.com/luispsalas/prompt-portfolio/tree/main/entries/02-intent-classification), [injection resistance](https://github.com/luispsalas/prompt-portfolio/tree/main/entries/04-injection-resistance) and [a judgment step](https://github.com/luispsalas/prompt-portfolio/tree/main/entries/06-judgment-step), run in October and December 2026 and read at commit [`ffd81f0`](https://github.com/luispsalas/prompt-portfolio/tree/ffd81f0) (S145). All 52 complete runs of those entries' prompts are here. Three short runs that tested the harness itself were left out. The totals were checked against the portfolio's own log, run by run. The prompts, cases and labels stay in the portfolio.

AI-assisted: an AI coding agent wrote the script and the draft of this page.
