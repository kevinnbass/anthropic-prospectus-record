# For 11 months Anthropic's filter against bioweapons was off for about 50,000 outside contractors, and the company didn't notice

![The title says, For 11 months Anthropic's filter against bioweapons was off for about 50,000 contractors, and the company didn't notice. Below it is a row of twelve squares, one for each month from May 2025 to April 2026. Eleven are black, and under them it says, 11 months, the filter is off. The last one is light, and under it stands the word found. A line goes from January 2026 to a quotation of the CEO, Dario Amodei, on this filter, that it specifically detects and blocks bioweapon-related outputs. Under the row are two prints. The first one is Anthropic's own risk report, with the months, the classifiers and the 50,000 people marked in yellow. The second one is his essay of January 2026, with the same words marked. The small print says that Anthropic told the public in August, that its customers weren't affected, by its own word, that it fixed it in April and saw no clear misuse, and who the contractors are](CARD.png)

It stands in Anthropic's own [risk report of August 2026](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf), section 4.5.8.2.2, pages 148 to 150. The press wrote about it back then, for example [The Next Web](https://thenextweb.com/news/anthropic-risk-report-bio-classifiers-human-feedback-gap) on August 15. This page puts next to it what the head of Anthropic wrote about that filter while it was off, and who would have to be told about a case like that.

## What happened

- **Eleven months,** page 148: "From May 2025 (our first deployment of models with CB safeguards) until April 2026, all traffic through our systems for collecting human feedback data from contractors evaluating our models ran without blocking biological classifiers." CB means chemical and biological. A classifier is the filter: a program that reads along and stops what it's told to stop. The report names the months and not the days. From May 2025 to April 2026 it's 11 months.
- **Who these people were,** page 148: "This covered a pool of roughly 50,000 people, who were vetted only by our vendors (many of which did not have screening processes capable of stopping even CB-1 threat actors, prior to our strengthened requirements described above), and totaled around 133M exchanges." CB-1 is the smaller of the two dangers that the report looks at, "Individuals or small groups with limited resources" (page 12). So in plain words: only the outside companies had checked these people, and many of those had no check that would have stopped even one person or a small group with little money.
- **What they could do,** page 148: "The vast majority of this pool had general access to open-ended conversation with these models (rather than limited interfaces like rating a fixed set of provided completions)."
- **The alarm was off, too,** page 149: "as such, traffic that would otherwise have been flagged was not recorded or propagated to any review mechanisms." Nearly all of the conversations themselves were kept.
- **Customers,** page 12, note 3: "To be explicit, there was no impact on our customers."
- **How it ended,** page 150: "We corrected this issue shortly after learning of it in April 2026"

## What Anthropic says about it

- **It checked with its own AI,** page 149: "We performed a review of this traffic in which we ran a prompted classifier model (Claude Sonnet 5) over all human turns sent during the affected time period to flag for harmful biological use." The exchanges come to around 133 million (page 148). 62 conversations from outside, without the ones of testers who were asked to try it, were left for people to read. The result: Anthropic "did not observe clearly concerning CB misuse which could have provided meaningful uplift to a threat actor".
- **It changed its own rating.** The report before this one came out in February 2026, with the filter off. Page 150: "This vulnerability was live when our previous Risk Report was published; that report did not consider our human feedback platforms as a risk surface or make claims one way or another about their controls." And: "we now also assess the risk posed by our models in February 2026 as low, rather than the "very low" description we gave at the time in our previous risk report."
- **There may be more,** page 148: "The discovery of this gap, however, leads us to believe that there is an increased likelihood of other, similar issues unknown to us."

## What stood in public in those months

| Day | What | The filter for the contractors |
|---|---|---|
| May 22, 2025 | Anthropic puts its new safeguards against such weapons online with a new model ([paper](https://www.anthropic.com/news/activating-asl3-protections)) | off from the start |
| June 12, 2025 | New York's lawmakers pass their AI bill, a failed safeguard is on its list ([paper](https://legislation.nysenate.gov/pdf/bills/2025/S6953B)) | off |
| June 13, 2025 | Jack Clark of Anthropic calls that definition extremely broad ([paper](https://x.com/jackclarkSF/status/1933614175881981993)) | off |
| January 2026 | Dario Amodei writes about the filter in an essay ([paper](https://darioamodei.com/essay/the-adolescence-of-technology)) | off |
| February 2026 | Anthropic publishes its first risk report and calls this risk very low ([paper](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf)) | off |
| April 2026 | Anthropic finds out and fixes it ([paper](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf)) | on again |
| August 2026 | Anthropic tells the public ([paper](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf)) | on |
| September 29, 2026 | Last day on which its draft of a law was edited ([paper](https://drive.google.com/file/d/1lJLyXL_2T6yc4rlKPqi6niMpfGucZ-oR/view)) | on |
| November 18, 2026 | The prospectus ([paper](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)) | on |

- **The essay.** Dario Amodei, the CEO, in [The Adolescence of Technology](https://darioamodei.com/essay/the-adolescence-of-technology): "Biology is by far the area I'm most worried about, because of its very large potential for destruction and the difficulty of defending against it" On the filter: "But all models can be jailbroken, and so as a second line of defense, we've implemented (since mid-2025, when our tests showed our models were starting to get close to the threshold where they might begin to pose a risk) a classifier that specifically detects and blocks bioweapon-related outputs." And a few lines down, on the other companies: "But not every company has, and there is also nothing requiring companies to keep their classifiers. I am concerned that over time there may be a prisoner's dilemma where companies can defect and lower their costs by removing classifiers."
- **The prospectus** for the buyers of the stock, [November 18, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), page 52: "Moreover, our safety and security controls, including automated classifiers and monitoring systems, depend on complex internal configurations that have failed, been misconfigured, or been inadvertently disabled, and may do so again in the future without our timely detection." It doesn't name this case there. The report with the whole story was public by then.

## Who has to be told?

We looked at the lists of what an AI company has to report, and asked one thing: is a safeguard that fails on it, when nobody gets hurt?

| List | Day | Is a failed safeguard on it? | What became of it |
|---|---|---|---|
| [New York, as passed](https://legislation.nysenate.gov/pdf/bills/2025/S6953B) | June 12, 2025 | **yes, if it shows that a disaster has become more likely** | never in force |
| [California, SB 53](https://github.com/kevinnbass/nvidia-doj-letter-network/blob/main/figures/SL1-anthropics-five-elements-against-the-laws-and-the-bills/texts_of_the_bills/CA-SB53-2025-CHP.txt) | September 29, 2025 | **no** | law since January 1, 2026 |
| [New York, as rewritten](https://legislation.nysenate.gov/pdf/bills/2025/S8828) | March 27, 2026 | **no** | law, starts on January 1, 2027 |
| [Illinois, SB 315](https://github.com/kevinnbass/nvidia-doj-letter-network/blob/main/figures/SL1-anthropics-five-elements-against-the-laws-and-the-bills/pages/illinois/public_act_104-0538.pdf) | 2026 | **no** | law, starts on January 1, 2027 |
| [The House draft](https://obernolte.house.gov/sites/evo-subsites/obernolte.house.gov/files/evo-media-document/the-great-american-ai-act-discussion-draft-website-compressed-compressed.pdf) | June 2, 2026 | **yes** | became H.R. 9925 |
| [H.R. 9925](https://www.govinfo.gov/content/pkg/BILLS-119hr9925ih/html/BILLS-119hr9925ih.htm) | July 23, 2026 | **no** | a bill, not passed |
| [Anthropic's own draft](https://drive.google.com/file/d/1lJLyXL_2T6yc4rlKPqi6niMpfGucZ-oR/view) | September 29, 2026 | **no** | a draft, no bill in Congress |
| [New York, S. 10731](https://legislation.nysenate.gov/pdf/bills/2025/S10731) | October 28, 2026 | **yes, if it was a close call** | a bill, not passed |
| [Lori Trahan's draft for the next Congress](https://trahan.house.gov/uploadedfiles/frontier_2.0.pdf) | December 3, 2026 | **yes, if it was a close call** | a draft |
| [California, AB 1](https://github.com/kevinnbass/nvidia-doj-letter-network/blob/main/figures/SL12-californias-two-new-ai-bills-beside-anthropics-five-asks/pages/ca_202720280AB1_from_bulk_2027/PRINT__2026-12-07__Introduced__version_99.xml) | December 7, 2026 | **yes, if it was a close call** | a bill, not passed |

- **New York, June 2025** ([S. 6953-B](https://legislation.nysenate.gov/pdf/bills/2025/S6953B), page 3): on the list is an incident that "provides demonstrable evidence of an increased risk of critical harm:" One kind of it is "The critical failure of any technical or administrative controls". The lawmakers passed it on June 12, 2025. If a filter that's off is such a failure is our reading.
- **Jack Clark,** a co-founder of Anthropic, on the next day, [on X](https://x.com/jackclarkSF/status/1933614175881981993): "Definition of 'safety incident' is extremely broad/unclear and the turnaround time is v short (72 hours!). This could make for lots of unnecessary over-reporting that distracts you from actual big issues" Clark spoke of the whole definition and not of this point.
- **New York, March 2026** ([S. 8828](https://legislation.nysenate.gov/pdf/bills/2025/S8828), page 3): the law was rewritten before it ever started. The list has four points now, the same four as in California: a stolen model with somebody dead or hurt, harm out of a catastrophic risk, loss of control with somebody dead or hurt, and an AI that tricks its maker.
- **California** ([SB 53](https://github.com/kevinnbass/nvidia-doj-letter-network/blob/main/figures/SL1-anthropics-five-elements-against-the-laws-and-the-bills/texts_of_the_bills/CA-SB53-2025-CHP.txt), section 22757.11(d)): "Harm resulting from the materialization of a catastrophic risk." is one of the four. **Illinois** ([SB 315](https://github.com/kevinnbass/nvidia-doj-letter-network/blob/main/figures/SL1-anthropics-five-elements-against-the-laws-and-the-bills/pages/illinois/public_act_104-0538.pdf), pages 2 and 3) has four of the same kind.
- **The House in Washington.** The [draft of June 2, 2026](https://obernolte.house.gov/sites/evo-subsites/obernolte.house.gov/files/evo-media-document/the-great-american-ai-act-discussion-draft-website-compressed-compressed.pdf) by Jay Obernolte, a Republican, and Lori Trahan, a Democrat, had "A failure of a model's risk-mitigation" measures on its list (page 7). In their bill of July 23, [H.R. 9925](https://www.govinfo.gov/content/pkg/BILLS-119hr9925ih/html/BILLS-119hr9925ih.htm), section 2(7), that point is gone. What stays is an outside inspector for the biggest companies, who has to write down "Any identified failure, deficiency, or material weakness in achieving acceptable levels of catastrophic risk mitigation." at least every six months (section 5(f)).
- **Anthropic's own draft of a law** ([last edited 9/29/26](https://drive.google.com/file/d/1lJLyXL_2T6yc4rlKPqi6niMpfGucZ-oR/view), page 3) has five points: stolen or secretly changed models, "Harm resulting from the materialization of a catastrophic risk", an AI out of control that hurts somebody, an AI that tricks its maker, and an AI that breaks out into somebody else's computer. A filter that's off isn't one of them. For what's on the list the company has 15 days, page 11: "A frontier developer shall submit a report of a critical safety incident no later than 15 days after the frontier developer determines, following a reasonable and good faith inquiry and without unreasonable delay, that a critical safety incident has occurred."
- **Three newer texts would put a failed safeguard on a list, if it was a close call.** [New York, S. 10731](https://legislation.nysenate.gov/pdf/bills/2025/S10731) of October 28, 2026 (page 2): "an occurrence in which a safeguard against an incident described in this subdivision failed, was circumvented, or was materially degraded", if there was "a substantial likelihood" of the worse thing. [Lori Trahan's draft](https://trahan.house.gov/uploadedfiles/frontier_2.0.pdf) for the next Congress, December 3, 2026 (page 7): "A near miss, meaning an occurrence," in which "a material safeguard, control" or the like failed and "there was a substantial" likelihood of an incident. And [California's AB 1](https://github.com/kevinnbass/nvidia-doj-letter-network/blob/main/figures/SL12-californias-two-new-ai-bills-beside-anthropics-five-asks/pages/ca_202720280AB1_from_bulk_2027/PRINT__2026-12-07__Introduced__version_99.xml) of December 7, 2026: "An occurrence in which, absent timely intervention, mitigation, or fortuity, there is a substantial likelihood" of an incident on its list. None of the three is a law. Would this case count? We don't know. Anthropic writes on page 149: "we think it is very unlikely that this vulnerability was used in a way that led to a meaningful increase in CB risk"

## What speaks for Anthropic

- **It told the story itself,** at length, and we know of no law that made it do that. It fixed the filter soon after it found out.
- **Its AI is trained to refuse such questions, too.** The filter is the second line of defense.
- **Its draft asks for more than the list.** Once a year a company would have to tell the government about "any material deviation" from its own safety rules (page 7), and there would be a public risk report "no less frequently than every 180 days" (page 9). A filter that was off could turn up in both.
- **The states don't have it on their lists today, either.** The laws of California, New York and Illinois have the same four points.
- **No paper says who wanted this point out,** in New York or in the House.

- **The tables:** [the twelve months](tables/the_months.tsv), [the days](tables/the_days.tsv), [the lists](tables/the_lists.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256. Anthropic's draft isn't here, because it's marked as confidential. It has been public since October 2026 at the address in the table.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this page. It's about the company that makes it. Please read them yourself, every address is here.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. Each square is one row of [the_months.tsv](tables/the_months.tsv), and a black one stands for a month in which the filter was off. The report says from May 2025 until April 2026, without a day, so April is the month in which it was found. The program refuses if a month is missing or if the number under the row isn't the number of black squares. The first print is one whole sentence of page 148 and the start of the next one, as `pdftoppm` draws the saved PDF, with [...] where we stop. The second one is one whole sentence of the essay, as a browser shows the saved page. The yellow is ours. The `.json` beside each print has its source, its hash and its places.
