# Investors got the warning. Claude's users got a $100 limit.

![Two passages side by side. Left, page 31 of Anthropic's prospectus: the long-term effects of AI on mental health, cognitive development, and social behavior are not yet fully understood, and Anthropic could face significant liability. Right, section 11 of its Consumer Terms: $100, or what you paid in six months, if that is more. Below, page 54 of the prospectus: some outside testers are covered without a cap on Anthropic's liability, against certain third-party claims.](CARD.png)

Anthropic told its investors that the long-term effects of AI on mental health are "not yet fully understood". The terms that you accept when you use Claude leave that out. They say that the most Anthropic would owe you is $100, or what you paid in six months, if that is more.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## What investors were told

[The prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) for Anthropic's stock is dated November 18, 2026. Page 31:

> More broadly, the long-term effects of regular super intelligence interaction on mental health, cognitive development, and social behavior are not yet fully understood, and if such long-term harms do materialize in the future, we could face significant liability, reputational harm, and adverse effects on our business, financial condition, and results of operations.

A note on the same page says that "super intelligence" and "AI" are used "interchangeably". The note's number, 6, is left out of the quotation above. The card shows it.

Page 53, on people at risk and on minors:

> Individuals at risk of suicide or self-harm or who have committed acts of violence toward others have used, and may also in the future use, our models, notwithstanding our safeguards.

> While our current Consumer Terms of Service requires our users to be at least 18 years of age, minors have accessed in the past, and may in the future access, the platform

Page 54, on what Anthropic has done about claims:

> We have taken steps to limit our liability for such matters—for example, through warranty disclaimers and limitations of liability in our terms of service—but those contractual protections may not be upheld, or may not apply to certain claims, or may otherwise be insufficient to limit our liability exposure under applicable law.

## What a user accepts

[The Consumer Terms](https://www.anthropic.com/legal/consumer-terms) have been in effect since October 8, 2025. We read them on December 30, 2026. Section 11 says that Anthropic's "TOTAL AGGREGATE LIABILITY TO YOU"

> WILL NOT EXCEED THE GREATER OF THE AMOUNT YOU PAID TO US FOR ACCESS TO OR USE OF THE SERVICES (IF ANY) IN THE SIX MONTHS PRECEDING THE DATE SUCH DAMAGES, LOSSES, AND CAUSES OF ACTION FIRST AROSE, AND $100.

The terms do warn that the answers can be wrong ("Outputs may not always be accurate and may contain material inaccuracies") and that you use Claude "SOLELY AT YOUR OWN RISK".

## The most that each is promised

| Who | The most | Rule |
| --- | --- | --- |
| A user of the free plan | $100 | the greater of $100 and what was paid in six months; nothing was paid |
| A user who paid $20 a month for six months | $120 | 6 x $20 = $120, more than $100 |
| A user who paid $200 for a year up front | $200 | if the payment falls into the six months before; else $100 |
| A user of Google's services | $200 | or the fees of 12 months, if that is more |
| Some outside testers of Claude | without a cap | for certain claims of outsiders against them, not for losses of their own |

[This table](tables/the_most_each_is_promised.tsv) · [Every quotation, with document, page, address, exact words and day](tables/quotations.tsv)

## The outside testers

Page 54 of the prospectus:

> Although our agreements with external evaluators and testing vendors generally limit the amount of our indemnification obligations, certain of these agreements require us to defend and indemnify the evaluator, without a cap on our liability, against certain third-party claims.

## The words, counted

The rule: the whole text of the saved document, without its programs and styles. Capital letters don't count. Letters inside longer words count, too.

| Document | Letters searched | Times | Note |
| --- | --- | ---: | --- |
| Consumer Terms, whole page | mental health | 0 |  |
| Consumer Terms, whole page | mental | 7 | only inside supplemental and governmental |
| Consumer Terms, whole page | suicide | 0 |  |
| Consumer Terms, whole page | wellbeing | 0 |  |
| Consumer Terms, whole page | $100 | 1 |  |
| Consumer Terms, whole page | accura | 7 | control: the search finds words |
| Consumer Terms, whole page | services | 117 | control: the search finds words |
| Usage policy, which the terms include | mental health | 2 |  |
| Prospectus, whole filing | mental health | 1 |  |
| Prospectus, whole filing | without a cap on our liability | 3 |  |
| Prospectus, whole filing | suicide | 2 |  |

[This table](tables/words_counted.tsv). The [Usage Policy](https://www.anthropic.com/legal/aup) is part of the terms. It has "mental health" twice: once in a list of health advice under its rules for certain uses, and once in a link to a page on Claude's mental health safeguards. Neither says that the long-term effects aren't understood.

## What speaks against a big reading

1. **Google limits what it owes, too.** [Its terms](https://policies.google.com/terms) say $200, or the fees of 12 months, if that is more.
2. **Anthropic publishes studies on this question.** The newest is [a survey of around 2,000 Claude users](https://www.anthropic.com/research/wellbeing-ai-use), published on December 2, 2026. So the public can read about it, outside of the terms.
3. **That study found almost no link between how much people used Claude and how they were doing.** In its words, use "showed almost no link to any wellbeing score". It also says that it can't tell what causes what, and that six months "may also be too short".
4. **The testers' cover is for claims by outsiders, and only some of them have it.** The user's $100 is for what a user claims from Anthropic, so the two aren't the same thing. The agreements with testers "generally limit the amount". Page 97 says that some other partners have a cover without a cap, too, for claims over copyrights and similar rights.
5. **The limit holds only as far as the law allows.** The terms say "TO THE FULLEST EXTENT PERMISSIBLE UNDER APPLICABLE LAW", and that some places don't allow such limits. The prospectus says that these protections "may not be upheld". A court can decide that a user is owed more.
6. **A prospectus has to list risks.** The sentence says that something isn't understood yet. It doesn't say that Claude harms anybody.
7. **$100 is the floor of the limit.** Whoever paid more than $100 in the six months before has a higher one.

## Check it

Open [page 31 of the prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) and [section 11 of the terms](https://www.anthropic.com/legal/consumer-terms). If the terms have changed, the words above are what they said on December 30, 2026.

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation and counts the words again. [Addresses, days and file hashes](sources.tsv).

The passages on the card were drawn from the saved pages in a browser. The sentence of page 31 and the one of section 11 are set in shorter lines, and the three lines of page 54 are as they stand there. The marks are ours. The typefaces stand in for the ones on the pages.
