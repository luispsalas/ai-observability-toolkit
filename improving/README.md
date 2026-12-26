# Improving what can't be graded

Some AI output has a right answer, and a script can grade it. A summary, a letter or an explanation usually does not. Two good versions can differ, and no formula says which is better. So how do you improve it?

Book editors do this for a living. They never give a manuscript 7 out of 10 and send it back. They say what is wrong, start with the biggest problem, and check the next draft against the last one. This page turns that routine into a method for AI output, and a [comparison tool](https://luispsalas.github.io/ai-observability-toolkit/improving/) does the last step in your browser.

**The method in one paragraph:** check the facts first, because those can be graded. Have someone who knows the readers mark what is wrong in a sample of outputs, from the big picture down to typos. Count the notes, and turn the most serious repeated one into an instruction. Then compare old and new versions side by side without knowing which is which, and keep the change only if it wins.

**Contents:** [Limits](#what-this-does-not-show-read-first) · [Why it matters](#why-it-matters) · [Before editing: check what can be graded](#before-editing-check-what-can-be-graded) · [The four passes](#the-four-passes) · [How to run it](#how-to-run-it) · [A worked example (invented)](#a-worked-example-invented) · [What the evidence says](#what-the-evidence-says) · [Where the editor comparison breaks down](#where-the-editor-comparison-breaks-down) · [Design choices](#design-choices) · [How it was built](#how-it-was-built)

## What this does not show (read first)

- **It is a method, not a result.** The steps are assembled from the studies below. Nobody has tested them together, including the author. The worked example is invented.
- **Most of the evidence is about text.** It covers fiction, essays, translation and short generated answers. Images, audio and code reviews may behave differently.
- **Some studies used models from 2023 and 2024.** Newer models may judge and revise themselves better. The dates are in the table so you can weigh them.
- **It finds what your judges prefer.** That is only as good as the judges, and it is not proof that the output is true, safe or fair.

## Why it matters

Without a grade, teams tend to do one of two things. They adjust the prompt until an example looks better to whoever is watching, or they ask an AI model for a score and optimize that. The first cannot tell a better version from a lucky one. The second improves the score, which may or may not improve the text.

## Before editing: check what can be graded

Most ungraded output has parts that can be graded. A notice about roadworks has no correct wording, and it does have a correct date. Separate those parts and check them first, with a script where possible: names, dates, amounts, required sentences, length. [Factual Precision](../data/metrics.csv) ([M44](../data/catalog.md#m44)) covers claims that need a source.

A text that fails here goes back before anyone edits it. Good writing makes a wrong fact easier to believe.

## The four passes

The Editorial Freelancers Association describes four kinds of editing (S141). Read as passes from large to small, they also point to where the fix belongs in an AI system. The last column is this toolkit's own reading.

| Pass | What an editor looks at | Question for AI output | Where the fix usually goes |
|---|---|---|---|
| **1. Developmental** | Content, organization and the needs of the genre: the "big-picture issues" | Does it do the job the reader needs, in the right order, with nothing important missing? | The task description, or the information the model is given |
| **2. Line** | Language and style, sentence by sentence | Does it read well for this reader? | Style instructions, and two or three examples of good output |
| **3. Copy** | Grammar, usage and consistency, recorded in a style sheet | Are terms, dates and names written the same way every time? | A short style sheet in the instructions, plus automatic checks |
| **4. Proofreading** | Typos and formatting | Is it clean? | Automatic checks |

**Start at the top.** Polishing a sentence is wasted if the paragraph should not be there. Repeated problems in the first pass usually mean that the instructions are missing something.

## How to run it

1. **Write down what a good version does,** in one or two sentences, from the reader's side. Expect to change it. In a study with nine practitioners, grading outputs changed the criteria people graded by, and the authors concluded that "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs" (S134). Date each version, and grade again anything graded under an older one.
2. **Collect real inputs,** 10 to 20 to begin with. Include ordinary cases and difficult ones. Set some aside and do not look at them until step 6.
3. **Mark the outputs in four passes.** For each problem, note the place, the pass, what is wrong and whether it is major or minor. A problem is major if the reader would be misled or would not get what they need. Use someone who knows the subject and the readers.
4. **Count the notes and choose one problem.** Take the most frequent major one. Write it as an instruction that says what to do, and change nothing else, so that you know what caused the difference.
5. **Compare old and new without labels.** Run both versions on the same inputs. Show each pair in random order and ask which one better does what step 1 describes. The [comparison tool](https://luispsalas.github.io/ai-observability-toolkit/improving/) hides the names, swaps the sides and repeats some pairs to see whether the judge is steady.
6. **Keep the change only if it wins,** then confirm on the inputs you set aside. Add the instruction to a list with its date and reason. That list is your style sheet, and it is what a new model or a new colleague needs.
7. **Repeat from step 3.** Stop when the remaining notes are minor and the judge often answers "no difference".

**How many comparisons?** With 12 preferences, the new version has to win 10 before luck is an unlikely explanation. With 20 it has to win 15, and with 50 it has to win 33. These are the usual 5-in-100 line for a two-sided test. Small differences need more cases than most teams will judge, so look for large ones first.

## A worked example (invented)

An imaginary city, Marlow, uses an AI assistant to turn work orders into notices for residents. The first instruction was: *Write a friendly notice for residents from this work order.*

> We are pleased to share that the City of Marlow is investing in its water infrastructure! As part of this effort, crews will replace an aging valve on Elm Street between 3rd and 5th Avenue. The work is set for Tuesday, March 9, from 9 to 2. Water service will be interrupted during this time. Residents may wish to store some water in advance.

**Facts first.** A script compares dates, times and streets with 12 work orders. One notice has the wrong end time. It is fixed before editing starts.

**What a good version does:** *a resident who reads only the first two sentences knows what happens to their water, when, and what to do.*

**The notes on the 12 notices:**

| Pass | Note | Severity | Notices |
|---|---|---|---|
| Developmental | What the resident has to do comes after the background | Major | 9 |
| Developmental | Does not say what to expect when the water returns | Major | 5 |
| Line | Opens with filler ("We are pleased to share") | Minor | 8 |
| Copy | Times written in different ways ("9 to 2", "8 PM") | Minor | 4 |
| Proofreading | Missing period | Minor | 1 |

**One change.** The filler is easier to notice, and the order matters more. The new instruction adds: *Start with what happens to the reader's water, where and when. Say next what they need to do. Give the reason for the work after that, in one sentence.*

> Your water will be off on Tuesday, March 9, from 9:00 a.m. to 2:00 p.m. if you live on Elm Street between 3rd and 5th Avenue. Fill a few containers the night before. We are replacing an old valve.

**The comparison.** Someone from the city's call center judges the 12 pairs without knowing which is which. The new version wins 10, the old one wins 1, and one pair shows no difference. If the two were equally good, a gap this large among 11 preferences would appear about once in 100 times, so the change stays.

**The check on new cases.** On six work orders set aside at the start, the new version wins 5. That points the same way and is too few to prove anything by itself: all six would have been needed.

**The next round** takes the other major note, what to expect when the water returns. The filler has mostly gone without its own instruction, because the first sentence now has a job.

The comparison tool comes with four of these notices, after a few more rounds. Four pairs are enough to try it and too few to reach a conclusion.

## What the evidence says

| Practice | Evidence | Limits |
|---|---|---|
| **Name the problems instead of giving a score** | In a large study of machine translation, professional translators marked each error with its type and severity. The resulting order of systems was substantially different from the one crowd workers' scores had given, and the crowd's ratings had a low correlation with it (S133) | The professionals replaced the crowd as well as the method, so part of the difference may come from who judged. Translation also has a source text to compare against, and most writing does not |
| **AI writing has recurring faults that can be listed** | Professional writers who edited AI-written paragraphs agreed on seven kinds, among them clichés, unnecessary exposition and lack of specific detail (S132) | Literary fiction and creative non-fiction, with models from 2024 |
| **Fixing listed faults helps** | In the same study, expert writers ranked three kinds of version. Those edited by a person came first (average rank 1.5), those a model had edited using the list came second (1.99), and the unedited ones came last (2.51) (S132) | Single paragraphs. The judges agreed only moderately (0.505 on a scale where 1 is full agreement) |
| **Compare instead of scoring** | An analysis of 101 sets of comparisons found that about ten comparisons per item are generally enough for a reliable ranking (S139) | A critical review says the reliability figures are hard to compare with those for scoring, and questions whether comparing is valid just because it feels natural (S140) |
| **Put the feedback in the first instruction** | A study had reported gains from asking a model to revise its own work (S135). On one of its tasks, others wrote the missing requirement into the first prompt. One attempt then scored 81.8, and asking for revisions lowered it to 75.1 (S136) | One task with a countable goal, on models from 2023 |

### Can an AI model be the editor?

It can help, and it should not have the last word.

- **Judging its own work.** Models from 2023 did not reliably correct their own reasoning without outside feedback (S136). On open tasks such as dialogue, revision did produce output that people preferred (S135). The two results fit together: a model can polish a text more easily than it can notice that it is wrong.
- **Judging creative work.** Three models from 2023 took the same tests as ten expert writers on 48 stories. None of them agreed with the experts beyond chance level (S138).
- **Judging pairs.** In 2023, GPT-4 with a standard prompt gave the same verdict after two similar answers swapped places only 65% of the time (S06). If a model compares versions, run every pair both ways.
- **Asking a second model.** It is a weaker check than it seems. On one benchmark, when two models were both wrong they chose the same wrong answer about 60% of the time, against 33% by chance. Larger and more accurate models were more alike in their errors, even across companies (S137).

A model is useful for finding candidates: ask it to mark possible problems of a kind you have already defined, and have a person confirm a sample. Before you trust its verdicts, measure how often it agrees with your judges. The [AI search page](../use-cases/ai-search/) covers that check and the evidence for and against AI raters.

### Experts disagree too

The ten writers above agreed only moderately on single tests (a kappa of 0.41, where 1 is full agreement) and much more on the overall result (a correlation of 0.69) (S138). Disagreement is expected. When two judges differ on the same pair, ask each one why. Often the description of a good version is hiding two different goals.

## Where the editor comparison breaks down

- **An editor fixes one book. You are fixing an instruction.** Correcting the output helps one reader once. The gain comes from the repeated note that changes every later output.
- **A manuscript stays as it was left.** The same instruction can give a different text tomorrow, and a new model can change all of them. Keep the inputs and compare again after every model change.
- **An author can explain and disagree.** A model will usually accept a bad note as readily as a good one, so test every note before keeping it.
- **An editor reads everything.** You will read a sample. Take it at random from real use, with extra cases where a mistake would cost most.

## Design choices

| Choice | Reason | Rejected |
|---|---|---|
| Notes before scores | A note says what to change. A score only says that something should | A 1-to-10 rating per output |
| One change at a time | Otherwise nobody knows which change helped | Rewriting the whole prompt each round, which is faster and teaches less |
| "No difference" is allowed | Forcing a choice adds noise and hides that the versions are equal | A forced choice |
| Facts are checked separately | A preference can reward a confident mistake | One overall judgment |
| No new metric in the catalog | The method uses counts and preferences that only have meaning within one project | A "quality score" that invites comparison between systems |
| An invented example | It shows each step without implying a result | Leaving the method without an example |

## How it was built

The question came from practice: if an AI result cannot be measured with an exact grade, how can it be improved? The sources were read on December 25, 2026, and are listed in the [source register](../sources/). For the research papers, that means the abstract and the passages behind each figure. The comparison tool's logic is tested by `node tools/test_compare_tool.mjs`, which also plants seven faults and checks that each is caught. AI-assisted: an AI coding agent researched and drafted this page and wrote the tool.
