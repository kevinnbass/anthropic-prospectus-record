# Anthropic's CEO warned that AI could displace half of all entry-level office jobs. At his own company, juniors went from 27 percent of the new technical hires to 9

![The title says, Anthropic's CEO warned that AI could displace half of all entry-level office jobs. At his own company, juniors went from 27 percent of the new technical hires to 9. On the left is Anthropic's own chart of the technical departments, percent junior in category, March 2025 to June 2026. The blue line for new hires starts at about 27 percent in May 2025 and ends at 9 percent, headcount ends at 14 and open roles at 6. Beside it, very large, 27 percent of the new technical hires were juniors in May 2025 and 9 percent in June 2026. Below it is the report's sentence, marked in yellow, from 27 to 9 percent, and Anthropic's careers page of December 25, 2026, which says that it doesn't currently offer internships. The small print says that it's a share, that technical hiring as a whole is growing, that the report can't prove that AI is the reason, and that the other departments end at 26 percent](CARD.png)

The numbers are Anthropic's own. They stand in "How Employment is Changing at Anthropic", a report of October 16, 2026 ([the report](https://assets.claude.com/72628f1863c53432195db83279252dfd2cb53158.pdf)). Its chart on page 4 has the title "Decline of entry-level technical hiring at Anthropic".

## The two shares

| What | From | To | Where |
|---|---:|---:|---|
| juniors among the new technical hires | 27% | 9% | page 3 and the chart on page 4 |
| juniors among all technical employees | 21% | 14% | page 3 and the chart on page 4 |

The report says it like this, on page 3:

> The shift in employment shares is striking. Figure 1 shows that the share of junior-level employees in technical departments at Anthropic slipped from 21% to 14% since early 2025. The proportion of junior technical hires fell even faster, from 27% to 9%.

The report gives no months for the 27 and the 9. Claude read them off the chart by eye: the line for new hires starts at May 2025 and ends at June 2026. It jumps on the way. In March 2026 it was still at about 19 percent, which Claude read off the chart by eye.

In the departments that aren't technical, the same chart ends at 26 percent.

## It's a share, not a number of people

- "As the company expands, technical hiring has continued growing in absolute terms, but intensive hiring in sales, finance, and recruiting has outpaced it."
- The company "has tripled in size in the last year". So it may not have hired fewer juniors at all. The report doesn't give the number.
- On page 10 there's a chart of single jobs, January to July 2026. Claude counted its dots by eye: in most of the jobs there were more juniors than before. Its title says where it went down: "Junior employment fell in jobs with high complexity Claude usage".

## Is it the AI?

The report shows that both happened at the same time. It doesn't prove that one made the other. It does say what managers answered in April 2026: "Around a third of ML and a fifth of SWE managers reported hiring less due to AI." ML is machine learning, SWE is software engineering.

## What the CEO had said

Dario Amodei wrote in January 2026 that he had warned in 2025 "that AI could displace half of all entry-level white collar jobs in the next 1–5 years" ([his essay](https://darioamodei.com/essay/the-adolescence-of-technology)).

The same month he talked about it in Davos, with the head of Google DeepMind. He named his own company and said that he could see a time ahead when it would need fewer junior people, and fewer in the middle, too. We only have printed versions of that talk ([Digit](https://www.digit.in/news/general/deepmind-and-anthropic-ceos-warn-ai-is-already-impacting-junior-roles.html)), so we don't quote him.

## What Anthropic told other companies

In June 2026 it published [a plan for what AI does to work](https://assets.claude.com/9ea607a5dd67c168093829b701f3a0a6d21156d5.pdf). On page 3 it has advice for firms, "rather than defaulting to headcount reductions":

> There are concrete steps firms can take. Companies adopting AI can build workforce training into deployment; decide in advance how freed-up capacity will be used, rather than defaulting to headcount reductions; retrain and redeploy people as roles change; and redesign early-career roles around AI.

The chart's 9 percent is of the same month.

## What Anthropic does itself

- **A warning system.** "Anthropic has responded to these changes by setting up an early warning system to track jobs at risk of disruption, and as jobs evolve the company has prioritized internal redeployments."
- **What that doesn't solve.** The report on page 18: "None of these actions will prevent powerful AI from disrupting jobs. And indeed none directly address the slowdown in junior hires documented in this report. Employment protections for incumbents will not benefit those not hired to begin with."
- **What it could even do to people outside.** The same page: "Commitments to reallocate incumbent workers could make employers hesitant to take a risk on hiring new employees." The next paragraph says what speaks for such promises: they force companies "to consider ways that AI can create new tasks for new products and new markets, rather than funneling AI applications into replacing human workers to save on labor costs".
- **Internships.** [Anthropic's careers page](https://www.anthropic.com/careers) has the question "Do you offer internships?" and the answer "We don’t currently offer internships." We opened it on December 25, 2026.
- **1,000 beginners.** In June 2026 Anthropic said that it would pay for them, for a year each: "We’ll teach 1,000 fellows how to use Claude well, match them with nonprofits across America, and pay them to spend a year—full-time, in-person—helping host organizations to advance their missions." They get "a full-time salary of $85,000 and benefits" ([the announcement](https://www.anthropic.com/news/claude-corps)). They aren't employees of Anthropic. "CodePath is your employer for the year." ([the page for applicants](https://www.anthropic.com/claude-corps/fellow)). The first 100 or so were due to start on October 19, 2026, the last 700 in August 2027.

## What speaks for Anthropic

- **It published this itself,** with the sentence that hurts most.
- **Amodei had warned of this in 2025.** His warning and the numbers point the same way.
- **It says that it isn't enough.** The report asks for more than what companies do: "Private action on the part of employers must come alongside farsighted government policy around retraining and income support."
- **It pays for 1,000 beginners,** even if they work somewhere else.

- **The tables:** [the share of juniors](tables/the_share_of_juniors.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the report and wrote this page. It's about the company that makes it, and about work that Claude does there. Please read page 3, page 4 and page 18 of the report yourself.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The charts are pictures, so please look at those yourself.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The chart is the technical half of the one on page 4 of the report, drawn out of the saved PDF, without its title and its right half, and nothing in it is changed. The program draws that page again, refuses if a dot differs, and measures the first and the last point of the blue line. The two other prints are one whole sentence of page 3 and one question with its answer, as a browser shows the careers page once the question is opened. The numbers stand in [the_share_of_juniors.tsv](tables/the_share_of_juniors.tsv). The yellow is ours. The `.json` beside each print has its source, its hash and its places.
