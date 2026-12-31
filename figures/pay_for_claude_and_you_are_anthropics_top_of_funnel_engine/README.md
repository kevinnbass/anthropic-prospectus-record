# Pay for Claude and you're Anthropic's "powerful top-of-funnel engine"

![The sentence from page 215 of Anthropic's prospectus, marked: prosumers serve as a powerful top-of-funnel engine, they become advocates within their organizations, up to organization-wide deployment. Beside it the price of Claude Pro, $20 a month, "For everyday work". Below, a funnel in four steps: you, your team, your company, your work.](CARD.png)

**A second card, one point only:**

![Anthropic told investors how Claude gets into your company: through you](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

Anthropic told its investors that people who pay for Claude and use it for work are "a powerful top-of-funnel engine". A funnel is how salespeople draw a sale: lots of people go in at the top, and the big contract comes out at the bottom. The user brings Claude to the team, and from there it spreads to the whole company.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The sentence

[The prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) for Anthropic's stock is dated November 18, 2026. Page 215:

> Prosumers serve as a powerful top-of-funnel engine—we have consistently seen that individuals who experience Claude's value firsthand become advocates within their organizations, seeding adoption that accelerates from individual use to team-wide and ultimately organization-wide deployment.

Page 3 says who the prosumers are: they "refer to individual users who subscribe to SI tools to perform knowledge work". "SI" stands for super intelligence, the prospectus's word for AI.

## The four steps

| Step | Who or what | Words of the prospectus | Where |
| --- | --- | --- | --- |
| 1 | You | "internal advocates who pull Claude into their organizations" | page 205 |
| 2 | Your team | "seeding adoption that accelerates from individual use to team-wide" | page 215 |
| 3 | Your company | "something the organization runs on" | page 215 |
| 4 | Your work | "suggest the next workflow worth automating" | page 215 |

The drawing and the order of the four steps are ours. [This table](tables/the_funnel.tsv) · [Every quotation, with who says it, page, address, exact words and day](tables/quotations.tsv)

Step 1 in full, page 205:

> We also plan to continue investing in our prosumer channel, where individual users often become internal advocates who pull Claude into their organizations.

Steps 3 and 4 in full, page 215:

> As adoption deepens, Claude stops being something employees consult and starts being something the organization runs on.

> As organizations encode more of their workflows into Claude—their data, systems, conventions, and prior work—the platform becomes more valuable for them.

The next sentence says that "Claude can draw on that accumulated context to suggest the next workflow worth automating".

## Why that's good for Anthropic

Page 81:

> much of the diffusion of Claude to date has been organic—driven by individual users, including software developers and prosumers, who adopt Claude and often serve as internal champions for its broader adoption within their organizations—rather than by a large direct sales organization.

"This approach has allowed us to scale with a smaller team relative to other large enterprise technology companies", the page goes on.

## Where it's supposed to end up

Page 9 says of Claude and other such systems:

> They quickly complete substantive tasks that might otherwise occupy a skilled professional for several hours, a full day, or longer.

Page 10 says that "millions of Virtual Collaborators can run in parallel".

In January 2026 Anthropic's CEO, Dario Amodei, wrote in [an essay](https://www.darioamodei.com/essay/the-adolescence-of-technology) that "AI isn't a substitute for specific human jobs but rather a general labor substitute for humans".

## The price

[Claude's price page](https://claude.com/pricing), read on December 30, 2026, says "For everyday work" of the Pro plan. It costs $20 a month if billed monthly, or $17 a month if you pay $200 for the year up front.

## The words, counted

The rule: the whole text of the filing. Capital letters don't count. Letters inside longer words count, too.

| Letters searched | Times | Where |
| --- | ---: | --- |
| top-of-funnel | 3 | pages 144, 210 and 215 |
| internal advocates | 1 | page 205 |
| internal champions | 6 | pages 9, 81, 145, 198, 201 and 214 |
| prosumer | 18 | with "prosumers" |
| next workflow worth automating | 1 | page 215 |
| far more capable | 2 | pages 8 and 193 |
| job displacement | 3 | among the risks, pages 57, 58 and 73 |
| direct sales organization | 3 | pages 59 and 81 |
| enterprise | 260 | control: the search finds words |

[This table](tables/words_counted.tsv)

## What speaks against a big reading

1. **Every software company sells like this.** Plenty of software gets into offices one employee at a time. The words for it are ordinary words of the trade.
2. **The prospectus says that AI makes people more capable.** Page 8: "We believe it will make humans far more capable". Page 9 says that these systems "work alongside humans to perform complex, multi-step work at professional levels".
3. **The CEO's line is a warning about jobs.** It stands in a part of the essay on what AI could do to work, and Amodei writes there that he is worried. It isn't a sales plan, and it isn't in the prospectus.
4. **Page 215 speaks of automating workflows, not people.** The step from there to somebody's work is our reading.
5. **Anthropic does have salespeople, and hires more.** Page 80: "We have grown, and will continue to grow, our direct sales force." The smaller team is in comparison with other large technology companies.
6. **No document here shows that a user is paid or asked to do it.** "Salesman" and "job" are our words. The prospectus says that users become advocates because they see what Claude is worth to them.
7. **The people meant also pay for bigger plans.** The $20 plan is one of several, and the prospectus names no price in that sentence.

## Check it

Open [the prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) and search for "top-of-funnel". The page number is at the foot of each page. If [the price page](https://claude.com/pricing) has changed, the words above are what it said on December 30, 2026.

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation and its page number, and counts the words again. [Addresses, days and file hashes](sources.tsv).

The sentence on the card was drawn from the saved page in a browser and set in shorter lines. The marks are ours. The typeface stands in for the one on the page.
