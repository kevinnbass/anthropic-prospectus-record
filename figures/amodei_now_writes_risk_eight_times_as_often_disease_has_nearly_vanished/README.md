# Amodei now writes "risk" eight times as often. "Disease" has nearly vanished.

![A chart with two lines over seven dots, under the title: Amodei now writes "risk" eight times as often. "Disease" has nearly vanished. Uses per 10,000 words, in all seven texts on the website of Anthropic's CEO. The red line, "risk", goes from 8 in October 2024, an essay on AI's upside, to 69 in November 2026, a plan for AI laws. The green line, "disease", goes from 30 to 2. In between, "risk" stands at 0, 21, 48, 55 and 50, and "disease" at 0, 2, 0, 2 and 5. Source: darioamodei.com, read December 28, 2026.](CARD.png)

Dario Amodei is the chief executive of Anthropic. [The website](https://darioamodei.com/) under Amodei's name lists seven texts, from October 2024 to November 30, 2026. This page counts two words in all seven.

In the first, [Machines of Loving Grace](https://darioamodei.com/essay/machines-of-loving-grace), "disease" stands 44 times and "risk" 12 times. In the newest, [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), "disease" stands once and "risk" 30 times, though the text is less than a third as long. Per 10,000 words "risk" goes from 8.1 to 69.0, which is 8.5 times as often. "Disease" goes from 29.8 to 2.3.

The one "disease" in the newest text is about the past: "I started my career as a biologist, hoping to find better treatments for major diseases".

## All seven texts

| Day | Text | Words | "disease" | "risk" | "disease" per 10,000 words | "risk" per 10,000 words |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| October 2024 | [Machines of Loving Grace](https://darioamodei.com/essay/machines-of-loving-grace) | 14,773 | 44 | 12 | 29.8 | 8.1 |
| January 2025 | [On DeepSeek and Export Controls](https://darioamodei.com/post/on-deepseek-and-export-controls) | 3,430 | 0 | 0 | 0.0 | 0.0 |
| April 2025 | [The Urgency of Interpretability](https://darioamodei.com/post/the-urgency-of-interpretability) | 4,683 | 1 | 10 | 2.1 | 21.4 |
| January 2026 | [The Adolescence of Technology](https://darioamodei.com/essay/the-adolescence-of-technology) | 21,751 | 0 | 104 | 0.0 | 47.8 |
| June 2026 | [Policy on the AI Exponential](https://darioamodei.com/post/policy-on-the-ai-exponential) | 5,853 | 1 | 32 | 1.7 | 54.7 |
| September 2026 | [We Must Pace the Frontier](https://darioamodei.com/post/we-must-pace-the-frontier) | 3,836 | 2 | 19 | 5.2 | 49.5 |
| November 2026 | [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 4,348 | 1 | 30 | 2.3 | 69.0 |

The six later texts together have 43,901 words, about three times as many as the first. "Disease" stands in them 5 times and "risk" 195 times, which is 44.4 per 10,000 words. So the change doesn't hang on the newest text alone.

## Why these two words

Of seven medical words, "disease" is the most frequent in the seven texts. Of seven danger words, "risk" is. That's the rule; no other pair was put on the card. Singular and plural count.

"Cure" (12 to 0) and "safety" (0 to 24) sound stronger, but the pair misleads. "Cure" came back twice in September 2026. And the first text does speak about danger, just with the word "risk". Here are the wider groups, and the words that point the other way:

| Words | First text | Newest text | First, per 10,000 | Newest, per 10,000 |
| --- | ---: | ---: | ---: | ---: |
| All medical words | 127 | 4 | 86.0 | 9.2 |
| All danger words | 21 | 74 | 14.2 | 170.2 |
| "cure" | 12 | 0 | 8.1 | 0.0 |
| "safety" | 0 | 24 | 0.0 | 55.2 |
| "biology" | 65 | 4 | 44.0 | 9.2 |
| "hope" | 8 | 4 | 5.4 | 9.2 |
| "benefit" | 12 | 5 | 8.1 | 11.5 |
| "medical", "medicine" | 4 | 2 | 2.7 | 4.6 |

"Hope", "benefit" and "medical" are a little more frequent in the newest text than in the first. So nobody should say that hope or the benefits of AI are gone from it.

## What speaks against a big reading

- **The texts have different jobs.** The first set out to describe the upside of AI. The newest proposes laws. A plan for laws names more risks.
- **The first text announced it.** It says that "we'll probably continue, overall, to talk a lot about risks". It begins: "I think and talk a lot about the risks of powerful AI."
- **"Risk assessment" is a set phrase.** 10 of the 30 uses in the newest text stand in it. Without them, and without any in the other texts, "risk" still goes from 8.1 to 46.0 per 10,000 words, 5.7 times as often.
- **"Disease" fell at once, not step by step.** It was at 0 in the second text already. One essay is about medicine, and six are about other things.
- **The benefits are still promised.** In September 2026 Amodei wrote that "AI could cure most major diseases in the next 5–10 years". The newest text ends on "medical and scientific wonders".
- **Amodei isn't for a stop.** The newest text says: "I continue to think that stopping or pausing AI development is both infeasible and undesirable". And in September 2026, right behind the sentence on slowing the pace: "Progress will still seem fast, and we must make wise use of the time we gain."
- **The government's power to block has a condition.** The newest text wants decisions on it to follow "a well-defined administrative process to avoid arbitrary, secretive judgement calls".

## The tables and the sources

- **The tables:** [the two words](tables/the_two_words.tsv), [every use in its passage](tables/every_use.tsv), [the word groups](tables/word_groups.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
```

It draws the card again, compares every pixel, and holds the page against its tables. The last line is `count: PASS`. With copies of the pages in a folder, `python3 -IB build/count.py --check --papers FOLDER` counts them again with [this program](data/count_words.py) and looks up every quotation. Each footnote is counted once, though the website prints it twice.
