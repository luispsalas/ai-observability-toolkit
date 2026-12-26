# AI-driven search: what replaces the click?

A search page used to return a ranked list, and a click on the first result was a fair hint that the ranking had worked. When the system writes the answer itself, many people read it and leave. The click stops arriving whether the answer was good or bad. This use case looks at what to measure instead: **information need satisfaction**, meaning whether the person got what they came for.

**What it concludes:** rate a sample of answers against the need behind each query, using people and a written scale. Keep clicks as a signal about behavior. Report the accuracy of the answers beside the rating, because an answer can satisfy someone and still be wrong.

**Contents:** [Limits](#what-this-does-not-show-read-first) · [Why it matters](#why-it-matters) · [What the click can and cannot tell you](#what-the-click-can-and-cannot-tell-you) · [Information need satisfaction, defined](#information-need-satisfaction-defined) · [A worked example (invented)](#a-worked-example-invented) · [Why not something cheaper?](#why-not-something-cheaper) · [What to measure](#what-to-measure) · [How to run it](#how-to-run-it) · [Design choices](#design-choices) · [How it was built](#how-it-was-built)

## What this does not show (read first)

- **It is a method, not a result.** No search system was tested. The worked example is invented, and its numbers only show the arithmetic.
- **The evidence comes mostly from web search.** Most of the studies cited are about Google or Bing. A search box inside a company or a store has different users and different needs, so expect the pattern and measure your own size.
- **Four of the sources are preprints from 2026** (S120 to S123). Two of them name a conference and none names a journal, so treat their figures as early evidence.
- **The three-step scale has not been validated.** It is a starting point. The agreement check below is how you would find out whether it works for you.

## Why it matters

Teams that add an AI answer to a search page usually keep the old dashboard. Clicks fall, and the dashboard cannot say whether that is success or failure. Someone then decides from a number that has changed its meaning.

## What the click can and cannot tell you

| Finding | Source |
|---|---|
| Clicks were already biased before AI answers. An eye-tracking study concluded they are "informative but biased" | Joachims et al., 2005 ([S118](../../sources/sources.csv)) |
| Leaving without a click can be a success. Google researchers described this "good abandonment" in 2009 | Li et al., 2009 (S119) |
| Among 6,904 rated Bing queries, 53.2% of those with no click had succeeded, and 6.5% of those with a click had failed. The sample holds more difficult sessions than normal traffic, so these are not rates for all searches | Hwang et al., 2026 (S120) |
| People clicked a source cited in Google's AI summary in about 1% of visits to one | Chapekis et al., 2026 (S123) |
| In an experiment with 1,100 people, removing Google's AI features raised clicks to publishers. Removing the AI summaries produced no detectable change in the search experience people reported | Wang et al., 2026 (S121) |

The last row matters most here. Clicks moved and the reported experience did not, so a change in one is not evidence of a change in the other.

## Information need satisfaction, defined

For each query in a sample, a person writes down the need behind it and then rates the answer against that need.

| Rating | Meaning |
|---|---|
| **1** | The need is met. The person could stop here |
| **0.5** | Part of it is met. Something they needed is missing or unclear |
| **0** | It is not met, or the main point of the answer is wrong |

**Score:** the sum of the ratings ÷ the number of queries rated. Report the share of each rating next to it, since a score of 0.5 can mean that every answer was halfway or that half of them failed.

Three rules make the rating usable:

1. **Write the need before looking at the answer.** Otherwise the answer suggests what the question must have been.
2. **Check the main point against a source.** A wrong answer gets 0 however helpful it reads.
3. **Leave out queries nobody can interpret, and report how many there were.**

The arithmetic always gives the same result. The ratings do not, because they are judgments, and a fixed scale does not change that. This is why the agreement check below is part of the measure.

### How Google asks its raters

Google publishes the guidelines its search raters follow (S125, edition of December 10, 2026). They use a slider called Needs Met with five named levels, from Fails to Meet to Fully Meets. Three points carry over:

- The rating starts from the query and what the person wanted. The quality of the page gets a rating of its own, but a page with inaccurate information cannot be rated Highly Meets. The rule above that a wrong answer scores 0 is stricter.
- Most queries cannot have a result that Fully Meets, because people are often not looking for one specific thing. **A score of 1.0 is therefore the wrong target for open questions.**
- A rating cannot move a result up or down by itself. Ratings are used to measure how well search is working.

Google also says that its AI search features are "rooted in our core Search ranking and quality systems" (S126). Neither document gives a single relevance score for AI answers.

## A worked example (invented)

Eight searches on the website of an imaginary public library:

| Query | The need | What the AI answer did | Clicked the first result? | Rating |
|---|---|---|---|---|
| sunday opening hours | Know when to go | Gave the hours | No | 1 |
| renew a book online | Do it now | Gave the steps | Yes | 1 |
| can i print in color | Know if and at what price | Said yes, left out the price | No | 0.5 |
| late fee for dvds | Know the amount | Gave last year's fee | No | 0 |
| meeting room for 12 | Find one that fits | Listed rooms without their size | Yes | 0.5 |
| library card for a child | Know what to bring | Gave the full list | No | 1 |
| interlibrary loan how long | Know the wait | Explained how to request one | Yes | 0 |
| wifi password | Get online | Said correctly to ask at the desk | No | 1 |

- **Clicks on the first result:** 3 of 8, or 38%.
- **Information need satisfaction:** 5 ÷ 8 = 0.63. Four answers met the need, two met part of it and two failed.
- **By click:** the three queries with a click average 0.50. The five without one average 0.70.

Judged by clicks alone, this page looks poor and its best answers look like failures. The late fee is the case to remember: that person leaves content, does not click and does not search again. Only a check against the source finds it.

## Why not something cheaper?

| Shortcut | What goes wrong |
|---|---|
| **An automatic relevance score.** RAGAS, for example, has a model write questions from the answer and compares them with the original question | It "does not take into account factuality" (S03). The late fee answer would score well |
| **Asking users whether they were satisfied** | People judge what they can see. In an experiment with 1,971 people, AI summaries were rated more relevant and more credible than ordinary results, and readers may find it harder to notice when the information behind them is thin (S122). Across four AI search engines in 2023, the ones that seemed most useful had the least accurate citations (S124). Four systems is a very small comparison |
| **An AI model as the rater** | The evidence is contested. Work at Bing found models as accurate as human labelers, while noting that simply rewording the prompt changed the accuracy (S20). Others argue that models should not replace people for this (S127), and showed a system built to score well with an AI rater without retrieving better results (S22) |
| **A model trained on behavior** | Useful for volume once human ratings exist. The Bing one reached a balanced accuracy of 0.68 on queries without a click, where 0.5 is a coin toss (S120) |

An AI rater can extend human ratings to more queries. It needs its own agreement figure against people, on your data, before its scores are used.

## What to measure

- **Answer Relevance ([M08](../../data/catalog.md#m08))**, scored by people on the scale above. Information need satisfaction is this metric with the need written down first and a wrong answer scored 0, so it has no ID of its own. Do not compare it with an [M08](../../data/catalog.md#m08) score from another method.
- **Factual Precision ([M44](../../data/catalog.md#m44))**, and **Citation Precision ([M10](../../data/catalog.md#m10))** and **Citation Recall ([M43](../../data/catalog.md#m43))** if the answers cite sources. They show whether a low rating comes from a wrong answer or an incomplete one.
- **User Satisfaction Score ([M38](../../data/catalog.md#m38))**, as a separate line. A gap between it and the rating is worth investigating.
- **Clicks and repeated searches**, as signals of behavior. A second search for the same thing soon after is a good place to look for failures.

## How to run it

1. **Draw a sample from real queries**, with frequent and rare ones kept as separate groups. With 200 rated queries, a share near 50% carries a margin of about ±7 points.
2. **Remove personal data first.** People type names, health questions and account numbers into search boxes. The [privacy gate](../privacy-gate/) shows how this step fails.
3. **Have two people rate the same queries separately**, and report how often they agree beyond chance (Cohen's kappa is a common measure). If they disagree often, fix the written needs and the scale before trusting the score.
4. **Set the baseline before the change.** Rate the old results page on the same queries. Without it, a score of 0.63 says nothing about whether AI answers helped.
5. **Read the zeros.** The list of failures, sorted by cause, is more useful to the team than the average.
6. **Repeat on a schedule and after every change** to the model, the prompt or the content. Keep some queries fixed for comparison and add new ones, since what people ask changes.

## Design choices

| Choice | Reason | Rejected |
|---|---|---|
| Three levels | Easier to agree on, and enough to separate answers that need fixing | Google's five levels, which its raters apply with a long manual |
| A wrong answer scores 0 | A person who acts on it is worse off than one who found nothing | Rating relevance alone and leaving accuracy to another metric, which would give the late fee a 1 |
| Keep clicks on the dashboard | They still show what people do and what publishers receive | Dropping them |
| No new metric ID | It would repeat [M08](../../data/catalog.md#m08) under another name | A separate entry in the catalog |
| An invented example, labeled | It shows the arithmetic without implying a result | Presenting the case without numbers |

## How it was built

The question came from practice: what to report once an AI answer sits above the search results. The page treats it as a general problem and describes no particular system. The sources were read on December 24, 2026, and are listed in the [source register](../../sources/). AI-assisted: an AI coding agent researched and drafted this page.
