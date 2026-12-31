# Anthropic on hiring beginners: do as we say

![Anthropic on hiring beginners: do as we say. First, what it tells other companies, cut out of page 3 of its plan for AI and jobs of June 2026, marked: "redesign early-career roles around AI." Second, what it did itself down to that same month, three bars with the share of juniors in its technical departments: new hires in May 2025 27 percent, new hires in June 2026 9 percent, open jobs in June 2026 6 percent. Third, its careers page: "Do you offer internships? We don't currently offer internships." The foot: these are shares, not numbers of people; Anthropic is growing, so it may not have hired fewer juniors; its report can't prove that AI is the reason.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

## What it tells other companies

In June 2026 Anthropic published [a plan for AI and jobs](https://assets.claude.com/9ea607a5dd67c168093829b701f3a0a6d21156d5.pdf). On page 3 it has advice for every company that uses AI:

> There are concrete steps firms can take. Companies adopting AI can build workforce training into deployment; decide in advance how freed-up capacity will be used, rather than defaulting to headcount reductions; retrain and redeploy people as roles change; and redesign early-career roles around AI.

## What it did itself, down to that same month

| Juniors in Anthropic's technical departments | Day | Share |
| --- | --- | ---: |
| Among the new hires | May 2025 | 27% |
| Among the new hires | June 2026 | 9% |
| Among the open jobs | June 2026 | 6% |

The numbers are Anthropic's own, from ["How Employment is Changing at Anthropic"](https://assets.claude.com/72628f1863c53432195db83279252dfd2cb53158.pdf), October 16, 2026, page 3 and the chart on page 4. 27, 9 and 6 are printed there; the months are read off the chart by eye. [The table](tables/the_three_shares.tsv).

On page 18 the same report says of the steps that Anthropic takes for its people:

> And indeed none directly address the slowdown in junior hires documented in this report.

## Internships

[Anthropic's careers page](https://www.anthropic.com/careers), opened on December 25 and 29, 2026: "Do you offer internships?" "We don’t currently offer internships."

## 1,000 beginners, somewhere else

In June 2026 Anthropic also announced [a program for 1,000 beginners](https://www.anthropic.com/news/claude-corps): it pays each of them $85,000 for a year. They work at nonprofits and help them use Claude. "CodePath is your employer for the year," says [the page for applicants](https://www.anthropic.com/claude-corps/fellow).

## What speaks for Anthropic

1. **These are shares, not numbers of people.** The company "has tripled in size in the last year", so it may not have hired fewer juniors at all. In most of its jobs there were more of them in July 2026 than in January.
2. **It published the numbers itself,** with the sentence that hurts most.
3. **The report can't prove that AI is the reason.**
4. **In the departments that aren't technical, juniors are 26 percent of the new hires.**
5. **It pays for the 1,000 beginners,** even if they work somewhere else.

All quotations, the chart itself and the sources with their hashes stand on [the page about the report](../juniors_at_anthropic_from_27_percent_of_the_new_technical_hires_to_9/README.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the papers and wrote this page. Please read page 3 of the plan and pages 3, 4 and 18 of the report yourself.

## Check it

`python3 -B build/count.py --check` compares the table, the page and every pixel of the card. `sha256sum -c MANIFEST.sha256` compares the files.
