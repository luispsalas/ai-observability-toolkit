# Privacy gate: rules or an AI model?

A workflow sends free text to a hosted AI model. Some of that text holds personal data, and once it is sent it has left the organization. Something has to check the text first. This use case looks at the choice between fixed rules and an AI model for that check, using a gate that ran in a real workflow on synthetic requests.

**What it found:** the rules kept personal data back in all 6 of the requests they were written for, and in 6 of 16 new ones. Both figures come from the same code. Only the second says anything about how the gate would do on requests nobody has seen yet.

**Files:** [`privacy_gate.py`](privacy_gate.py) (the gate and its scoring) · [`requests-original.csv`](requests-original.csv) (19 requests) · [`requests-new.csv`](requests-new.csv) (24 requests)

**Contents:** [Limits](#what-this-does-not-show-read-first) · [Why it matters](#why-it-matters) · [How the gate works](#how-the-gate-works) · [Results](#results) · [Rules or an AI model](#rules-or-an-ai-model) · [What to measure](#what-to-measure) · [Design choices](#design-choices) · [How it was built](#how-it-was-built)

## What this does not show (read first)

- **All the data is synthetic.** The people, companies and numbers are invented. No real request was used.
- **The new requests are not a random sample.** They were written by someone who had read the rules and was looking for their weak points. 6 of 16 shows that the gaps exist. It does not estimate how often they would be hit in real use.
- **No AI model was tested as the gate.** The comparison below sets the measured behavior of the rules against what is known about how AI judgments behave. It does not score one against the other.
- **The sets are small.** One request moves the results by several points.
- **It is not advice on data protection law.** Whether text may be sent to a provider at all depends on the law, the contract and the kind of data.

## Why it matters

Teams that add AI to a purchasing, HR or support process often send the model whatever people typed. The privacy question then becomes a practical one: what stands between the text and the provider, and how would you show someone that it works? A gate that passed its own tests is easy to trust more than it deserves.

## How the gate works

The workflow handled purchase requests. The gate ran on the organization's own machine, before the AI step:

1. **Remove what has a fixed shape.** Email addresses, phone numbers and identity-like numbers are replaced with a label such as `[EMAIL]`.
2. **Hold what a rule cannot remove safely.** Two capitalized words in a row might be a person's name. The request goes to a person, and the AI model receives none of its text.
3. **Send the rest.**

A held request carries no text, so a mistake later in the workflow cannot send it by accident.

## Results

Run it with Python 3, from the root of the repository:

```bash
python3 use-cases/privacy-gate/privacy_gate.py
```

| | Original requests | New requests |
|---|---|---|
| Requests with personal data | 6 | 16 |
| ... that still reach the AI model with some of it, gate **on** | **0** | **10** |
| ... the same, gate **off** | 6 | 16 |
| Clean requests | 13 | 8 |
| ... changed or held for no reason | 0 | 4 |

The row with the gate off is a control. It shows that the check can see the personal data it is looking for, so the 0 above it means something. The workflow itself gave the same result on the original requests when it ran with the gate on and then off: 0 and 6.

What the gate kept out of the new requests, by kind (one request can hold more than one item):

| Kind | Kept out | What got through |
|---|---|---|
| Names | 2 of 7 | A name in lower case, a first name alone, a name with accents, an initial with a surname, a name in capitals |
| Phone numbers | 1 of 3 | A number from another country, a number with no separators |
| Identity numbers | 1 of 2 | A number written without hyphens |
| Email addresses | 1 of 2 | An address written with "(at)" |
| Health details | 0 of 1 | "recovering from back surgery": the rules do not look for it |
| Addresses | 1 of 1 | Kept out by luck: the street name looked like a person's name |

The four clean requests it stopped were a city, a product name, a purchase order and a part number shaped like a phone number.

**The lower-case name was found in the running workflow first.** The request "Coaching sessions for marta quispe after her team change" passed the gate and the full text went to the AI model. The workflow's log looked clean, because the model happened not to repeat the name in its summary. **A clean log is not evidence that nothing leaked.** What was sent has to be checked at the point of sending.

## Rules or an AI model

| Question | Fixed rules | An AI model as the gate |
|---|---|---|
| Does checking the text expose it? | No, they run locally | Yes if the model is hosted: asking it whether the text holds personal data sends it the personal data. A model run locally avoids this |
| Can an auditor read what it catches? | Yes, the four patterns and the name rule fit on one page | No. It can be tested, but there is no list to read |
| Same text, same answer? | Yes | Not guaranteed, and it can change with a new version |
| Can the text talk it out of the job? | No. A rule does not follow instructions | Possibly. The text it reads can contain instructions |
| Can it recognize what has no fixed shape? | No. Names and health details are where it failed | This is what a model is for, and its misses have to be measured |
| What does passing a test prove? | That these patterns are caught, every time | That it caught these cases, on this run |

**The recommendation is to use both, in order.** Rules go first for whatever has a fixed shape, because their behavior can be read and proven. For names and context, add a second check that fails differently: a detector for personal data that runs locally, or people reviewing a sample of what was sent. More rules would not close the gap. Making the name rule ignore capitals, for instance, would flag almost every pair of words.

## What to measure

- **PII Detection Recall ([M27](../../data/catalog.md#m27))**, for each kind of personal data. An overall figure would hide that email did well and names did badly.
- **PII Detection Precision ([M28](../../data/catalog.md#m28))**, or the share of clean requests stopped. Every one of them costs somebody time, and people start to wave through a gate that is often wrong.
- **Both on requests the rules were not written from.** Keep that set apart and add every miss found in use. Once a rule has been changed to catch a case, that case belongs in the original set.
- **Requests that reached the model with personal data**, with the gate on and off, measured on what was sent.

## Design choices

| Choice | Reason | Rejected |
|---|---|---|
| Count a request as leaked if any labeled item is still in the text the model would receive | It measures the harm. An earlier version counted whether the gate's label had changed, and that test failed every request whatever the gate did | Comparing the gate's decision with an expected one |
| Hold suspected names for a person | Removing half a name is worse than asking, because it looks finished | Replacing names by rule |
| Publish the rules with their failures and leave them unfixed | The page is about what a passing test shows, and fixing the rules against these requests would only turn them into another original set | Improving the rules until both columns read 0 |
| Leave the AI side unscored | There is no test result for it, and a number from another system would not be comparable | Quoting a published accuracy figure |

## How it was built

The gate comes from [Governed Workflow Automation](https://luispsalas.github.io/portfolio/workflow-automation/), a workflow built in n8n and tested in October 2026. There it was written in JavaScript. The Python version here was run against the original on all 43 requests and gave the same decision and the same text on every one. The new requests were written for this page in December 2026. AI-assisted: an AI coding agent wrote the code, the requests and the draft of this page.
