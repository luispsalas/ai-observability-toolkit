# What does this score prove?

Someone shows you a score: 92% on a benchmark, or a promise that a problem will appear in 2 of every 1,000 conversations. This page helps you decide how much weight to give it. It is for people who choose, approve or buy AI systems, and for teams that report their own results.

**The short answer:** a score shows how a system did on one set of cases, on one day. To rely on it for anything else, you need to know whether the system could have seen the cases before, how much they resemble yours, and how many there were.

**Contents:** [Limits](#what-this-does-not-do-read-first) · [Why it matters](#why-it-matters) · [Five questions to ask](#five-questions-to-ask) · [Can you test for leaked cases?](#can-you-test-for-leaked-cases) · [When the score is a forecast](#when-the-score-is-a-forecast) · [What to do](#what-to-do) · [What to measure](#what-to-measure) · [Design choices](#design-choices) · [How it was built](#how-it-was-built)

## What this does not do (read first)

- **It does not say whether a score is true.** It shows which questions are still open.
- **Nobody has tested the five questions together.** Each one rests on the sources cited beside it or on ordinary statistics.
- **Most of the studies are recent, and several are preprints** that had not been through peer review when they were read, in December 2026.
- **The evidence on forecasts comes from one company,** reporting on its own models.

## Why it matters

Test scores decide which model gets bought, which version goes live and what customers are told. They are easy to quote and hard to check, and the details that would let you judge them are usually left out.

A score can be honest and still mislead. In this toolkit's own [prompt test](../use-cases/prompt-evaluation/), a new prompt got 45 of 45 answers right on the cases it was written from. On new cases it got 43 of 48, about the same as the prompt it was meant to replace.

## Five questions to ask

### 1. Could the system have seen these cases before?

Public benchmarks are on the internet, and language models learn from the internet. A model that met a question in training may be remembering the answer. The same thing happens on a small scale when a team fixes a prompt using the cases it is then tested on.

How much does it matter? In a [controlled experiment](https://arxiv.org/abs/2609.27176), training on the test cases raised accuracy by 3 to 11 percentage points (S209). Another study, of [47 public models on four benchmarks](https://arxiv.org/abs/2609.02899), found that leaked cases raise scores and rarely change which model ranks higher (S210). So a public benchmark can help you compare models, and it is weaker evidence of how well any of them will do.

A [later preprint](https://arxiv.org/abs/2611.21315) shows that models can differ a lot. When every leaked example was marked wrong, the average score of four public models fell by between 1.3 and 16.6 points (S211). That is a reason to check the models you are comparing, and not to assume they are all affected alike.

### 2. Are the cases like yours?

A model that does well on exam questions may do badly on your customers' emails. Ask what the cases look like, which languages and customers they cover, and what was left out.

### 3. How many cases were there?

Few cases mean a wide margin. If the cases were picked at random from the kind you care about, this is what a score of 90% allows:

| Result | The real rate could plausibly be |
|---|---|
| 9 of 10 | 60% to 98% |
| 45 of 50 | 79% to 96% |
| 90 of 100 | 83% to 94% |
| 900 of 1,000 | 88% to 92% |

(95% Wilson intervals.) The same holds for problems that never appeared. Finding none in 100 cases still allows a real rate of about 3%.

### 4. Who wrote the test, and who scored it?

A company that tests its own product is not necessarily wrong. It did choose what to test and what to report. Ask whether anyone else has repeated it. If people or an AI model gave the scores, ask how often they agreed with each other ([M81](../data/catalog.md#m81)).

### 5. Is it a result or a forecast?

"The system got 92% on this test" is a result. "Users will see an error in 2 of every 1,000 conversations" is a forecast, and it can be checked later. Ask how the last forecast turned out.

## Can you test for leaked cases?

Sometimes, and with less certainty than you might hope.

One [well-known test](https://arxiv.org/abs/2310.17623) uses the order of the questions (S206). A model that has never seen a benchmark should find any order equally likely. If it finds the published order much more likely than shuffled ones, it has probably read the file. When its conditions hold, the test limits how often it accuses a model wrongly.

It has two limits that matter in practice:

- **It needs the probability the model gives to each word.** Many hosted models do not provide this, so in practice the test suits models you can run yourself.
- **It looks for a test set that was copied whole.** The authors say it cannot rule out other forms, such as a model that learned from the source the questions came from. A model trained on [reworded questions](https://arxiv.org/abs/2311.04850) can also score very high without a text comparison noticing (S212).

Other methods have been tried on real benchmarks, with mixed results. A [2026 audit](https://arxiv.org/abs/2606.03305) ran three of them in 335 evaluations and got the right answer in 201 (S208). Its authors conclude that such tests cannot yet replace knowing what a model was trained on.

**What to take from it:** a positive result is a reason to distrust the score. A clean result does not clear it. Writing new cases is usually simpler and tells you more.

## When the score is a forecast

Some teams estimate, before release, how often a problem will appear afterwards. One way is to take past conversations with personal data removed, have the new version answer them, and count the problems. OpenAI [tested this](https://arxiv.org/abs/2607.07184) on four releases of its own models (S207):

- The estimates usually fell within 2 to 5 times the real rate. The worst one, for the release they had forecast in advance, was 21 times too low.
- For that release, the method was not better overall than assuming that nothing would change. It did better on most of the problems whose rate did change.
- A problem rarer than the number of conversations replayed will probably not show up at all.
- Starting from a public set of conversations also worked, with larger errors. Someone outside the company could do that.

An estimate that is off by 2 to 5 times can still be useful. If the limit is 10 in 1,000 and the estimate is 1, there is room for that error. If the estimate is 6, there is not.

## What to do

**If you are shown a score:**

1. Ask the five questions, and write down what nobody could answer.
2. Collect 50 to 100 cases of your own and agree on the right answers before running anything.
3. Compare your result with the one you were shown. Keep your cases private, so that they stay new.

**If you report a score:**

1. Report known and new cases separately, with the number of cases beside each.
2. Keep an evaluation record ([E12](../data/evidence-records.csv)) that says where the cases came from and how they differ from real use.
3. Write forecasts down before release, with a date, and publish how they turned out.

## What to measure

- **New Case Gap ([M88](../data/catalog.md#m88)):** how much lower the score is on cases nobody had seen.
- **Pre-release Estimate Error ([M89](../data/catalog.md#m89)):** how far off the last forecast was.
- **Rater Agreement ([M81](../data/catalog.md#m81)),** when people or an AI judge give the scores.
- **Repeat Answer Agreement ([M68](../data/catalog.md#m68)),** to see how much the score changes when nothing else does.

## Design choices

| Choice | Reason | Rejected |
|---|---|---|
| Questions, and no total | One total would hide which question has no answer | A points system for scores |
| No metric for the leak test | Most teams cannot run it, and a clean result proves little | A "contamination rate" |
| Ask for new cases, not reworded ones | In the controlled experiment the advantage survived rewording | Paraphrased benchmarks as the default check |
| Say where the forecast method failed | Someone deciding on a release needs the worst case as well as the usual one | Quoting the usual range only |

## How it was built

The sources were read in part on December 25, 2026, and are listed in [`sources/`](../sources/). One more paper, on a test that gives the model half a question to complete, was left out because its author asks readers not to cite that version. The margins in the table were calculated for this page.

AI-assisted: an AI coding agent researched and drafted this page.
