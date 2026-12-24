# Anthropic's seven founders have promised to give away stock worth about $210 billion, more than twice what the Gates Foundation has

![Three fields of squares on one scale, one square is a billion dollars. 210: what Anthropic's seven founders promised to give away, 80% of their shares at $157.05, the close of December 24, 2026. 92: the endowment of the Gates Foundation on June 30, 2026. 133: a fund that Anthropic owns, 5% of its stock. Anthropic's board decides until three of the seven founders and the chair of the trust that picks most of the board run it. Below, cut from page 123 of Anthropic's prospectus, on what happens as the founders give: "their personal economic interests in us will decrease while their voting control through the Founder LLC will remain unchanged", as long as each of them holds at least 2% of the shares they had at the offering.](CARD.png)

Anthropic has seven co-founders. Each of them has pledged to give 80% of their shares "to philanthropic causes". At $157.05 a share, the closing price of December 24, 2026, that is $210.3 billion. The Gates Foundation's endowment was $92 billion on June 30, 2026, by its own [fact sheet](https://www.gatesfoundation.org/about/foundation-fact-sheet). The [prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) says that the pledges are not binding, and it does not say who gets the money.

| | What is counted | At $157.05, the close of December 24, 2026 | At $83.00, the price of the offering |
| --- | --- | --- | --- |
| Anthropic's seven founders | 80% of 1,673,460,594 shares | $210.3 billion | $111.1 billion |
| Anthropic's own fund | 846,840,960 shares, 5% of the company | $133.0 billion | $70.3 billion |
| The Gates Foundation | its endowment on June 30, 2026 | $92 billion | $92 billion |

The first two change with the share price every day. `python3 -IB build/count.py --price 120` counts them at any other price.

- **The tables:** [the seven founders' shares](tables/founders_shares.tsv), [the price and its day](tables/the_price.tsv), [what the sums are made of](tables/the_sums.tsv), [every passage quoted, word for word](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## The seven

| Founder | Shares after the offering | 80% of them at $157.05 |
| --- | --- | --- |
| Dario Amodei | 237,259,602 | $29.8 billion |
| Daniela Amodei | 238,030,562 | $29.9 billion |
| Tom Brown | 240,794,662 | $30.3 billion |
| Jack Clark | 238,893,462 | $30.0 billion |
| Jared Kaplan | 238,972,792 | $30.0 billion |
| Sam McCandlish | 240,005,472 | $30.2 billion |
| Christopher Olah | 239,504,042 | $30.1 billion |
| Together | 1,673,460,594 | $210.3 billion |

The shares are in the table of owners on page 298 of the prospectus, in the column "Class A" after the offering. Each of the seven sold 3,378,378 shares in the offering, and those are already taken off.

## The promise, in the words of the prospectus

Page 123, among the risks for people who buy the stock:

> In addition, our co-founders have each pledged to dedicate 80% of their personal equity in Anthropic to philanthropic causes. These commitments are voluntary, revocable expressions of each co-founder's philanthropic intent and do not constitute legally binding obligations. The timing, amount, recipients, structure, and manner of any donations in furtherance of this pledge are uncertain and will depend on a variety of factors, including each co-founder's individual circumstances, tax and estate planning considerations, applicable transfer restrictions, market conditions, and philanthropic priorities at the relevant time. The co-founders may satisfy this pledge over time through a variety of means, including donations to donor-advised funds, charitable organizations, private foundations, or other philanthropic vehicles, certain of which have entered into irrevocable proxy agreements with us [...]

## They can give away the money and keep most of the votes

Page 123, a few lines further down:

> As such, as our co-founders make donations in furtherance of this pledge, their personal economic interests in us will decrease while their voting control through the Founder LLC will remain unchanged for so long as each co-founder continues to satisfy the minimum retained ownership condition for continued membership in the Founder LLC [...]

The Founder LLC is a company that belongs to the seven. It gets one share of its own class, Class F, and page 14 says what this share can do:

> Our Class F common stock will be entitled to an aggregate number of votes that equals 50.1% of the total voting power of our outstanding shares of capital stock with respect to matters submitted to stockholders generally, including the election of our directors other than the Class T directors.

The condition stands on page 256. Each of the seven has to hold on to a number of shares "equal to at least 2% of the shares of Class A common stock held by such original co-founder and their related holders as of the completion of this offering". So a founder can give away 80% and stay far above it. Page 113 says how much the seven have together after the offering:

> our co-founders will collectively hold approximately (i) 11.0% of the total voting power of our outstanding capital stock with respect to matters submitted to stockholders generally, excluding through their interests in the Founder LLC, and (ii) 61.1% of the total voting power of our outstanding capital stock with respect to matters submitted to stockholders generally, including through their interests in the Founder LLC.

The 11.0% are the votes of their own shares, and those go down with every gift. The 50.1% don't. This doesn't make them masters of the board: the trust, not the founders, picks most of the directors (page 14), and inside the Founder LLC no founder decides alone. The filing prints all of this openly, among the risks. Founders with special votes are common at technology companies. [Who holds the shares and who holds the votes](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/anthropic_holders_votes_beside_shares) has its own page.

## How old the promise is

It is an old promise. In January 2026 Dario Amodei, the chief executive, wrote in [an essay](https://darioamodei.com/essay/the-adolescence-of-technology): "Both private philanthropy like the Gates Foundation and public programs like PEPFAR have saved tens of millions of lives in the developing world, and helped to create economic opportunity in the developed world. All of Anthropic's co-founders have pledged to donate 80% of our wealth".

On December 13, 2026 CBS put a [long version of its 60 Minutes interview](https://www.cbsnews.com/video/extended-interview-anthropic-ceo-dario-amodei/) online. By the [transcript of The Singju Post](https://singjupost.com/transcript-dario-amodei-interview-with-ross-douthat-on-60-minutes/) Amodei says there: "All of the co-founders, all 7 of us, pledged on day 1 to give away 80% of our equity to charity. And we're now starting to honor that pledge."

## A gift to nearly 20 million children

On December 11, 2026 Tom Brown wrote [on X](https://x.com/NotTomBrown/status/2131402783832056235):

> My wife Michelle (@_vltn) and I are honored to announce a gift of our personal Anthropic shares to nearly 20 million American children around the country. Every child born in 2022-2026 will be receiving a gift share through their Trump Accounts.

And at the end: "This is just the start of our giving, and we hope more leaders will join in." One share each for 20 million children is at most $3.14 billion at $157.05. The post does not say whether it counts toward the 80%.

## Who decides over Anthropic's own fund

The fund is a second pot of money and belongs to the company. Page 13: "we contributed 846,840,960 shares of our Class N common stock, representing 5% of our fully diluted shares as of June 30, 2026 (assuming full conversion of the Amazon Notes, as defined below), to Anthropic Public Benefit Fund, LLC (the "Anthropic Public Benefit Fund"), our wholly owned subsidiary dedicated to the Company Purpose".

Page 149 says who decides:

> Our board of directors will determine the allocations and distributions from the Anthropic Public Benefit Fund until it approves a specific governance structure for the entity, at which point decision-making authority is expected to transition to designated managers of the Anthropic Public Benefit Fund operating under that structure. The initial managers are Dario Amodei, Daniela Amodei, Jack Clark, and Dr. Neil "Buddy" Shah.

Three of these four are founders. The fourth heads the Long-Term Benefit Trust (LTBT), and page 14 says that "the LTBT generally has the authority to elect and remove the Class T directors, who together will constitute a majority of the authorized members of our board of directors". Page 253:

> Dr. Neil "Buddy" Shah has served as a Trustee and Chair of the LTBT since June 2023. Dr. Shah will also serve as an initial manager of the Anthropic Public Benefit Fund. Dr. Shah has served as Chief Executive Officer of the Clinton Health Access Initiative ("CHAI"), a global health organization focused on improving access to health services in low- and middle-income countries, since June 2022.

The Gates Foundation gives to the Clinton Health Access Initiative, too. Its [own list](https://www.gatesfoundation.org/about/committed-grants) has 213 grants to it, $859 million committed since 2009, $288 million of that since June 2022.

When Anthropic [announced the fund](https://www.anthropic.com/news/public-benefit-fund) on October 18, 2026, it wrote:

> When combined with today's announcement, roughly 20% of Anthropic shares will be dedicated to the public good, plus any additional percentage that could be added if the company reaches specific valuation milestones.

And: "None of the Anthropic equity held by the LLC will be used for lobbying or political giving, in the US or abroad."

## "Who elected you?"

That is what [60 Minutes](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-warning-of-ai-potential-dangers-60-minutes-transcript/) asked Dario Amodei on November 16, 2025. It was about the decisions on AI, not about the pledges. The whole exchange, from CBS's own transcript:

> **Anderson Cooper:** Nobody has voted on this. I mean, nobody has gotten together and said, "Yeah, we want this massive societal change."
>
> **Dario Amodei:** I couldn't agree with this more. And I think I'm, I'm deeply uncomfortable with these decisions being made by a few companies, by a few people.
>
> **Anderson Cooper:** Like, who elected you and Sam Altman?
>
> **Dario Amodei:** No one, no one. Honestly, no one. And, and this is one reason why I've always advocated for responsible and thoughtful regulation of the technology.

## Who checks Anthropic from the outside

**Holden Karnofsky,** who works at Anthropic, on [LessWrong](https://www.lesswrong.com/posts/HzKuzrKfaDJvQqmjh/responsible-scaling-policy-v3), February 24, 2026, about who could check Anthropic from the outside. He isn't just anybody there. Page 293 of the prospectus: "Holden Karnofsky, the spouse of Daniela Amodei, our executive officer and Chairperson of our board of directors, has been employed by us since January 2025." She is one of the seven founders and one of the first managers of the fund. Karnofsky wrote:

> We want our external reviewer to meet a high bar of impartiality (not just "no equity in Anthropic" but a broad lack of any connections that could present a conflict of interest in reality or perception). This could be challenging given that a lot of our employees are socially integrated into the AI safety community, and given that these employees could be a major source of donations for the kinds of nonprofits that could be potential external reviewers.
>
> Government agencies are unlikely to want to publicly opine on specific companies' risk practices, and we're still evaluating these sorts of potential conflicts of interest for potential private partners. As such, we're still figuring out what organizations could ultimately serve this function, though there are credible candidates.

METR, the nonprofit that has tested Anthropic's models, writes [about itself](https://metr.org/about): "METR cannot accept donations made by or at the direction of frontier AI company employees." And: "METR has not accepted funding from AI companies, though we make use of significant free tokens, which we use for evaluations, research, and engineering, as noted above."

## The Gates Foundation beside it

- **Media:** its own list shows $574,119,441 committed to 184 media organizations up to December 1, 2026. [The grants, one by one](https://github.com/kevinnbass/gates-foundation-media-grants).
- **The two work together.** [Anthropic, May 14, 2026](https://www.anthropic.com/news/gates-foundation-partnership): "We're partnering with the Gates Foundation to commit $200 million in grant funding, Claude usage credits, and technical support for programs in global health, life sciences, education, and economic mobility over the next four years."

## Who has written about it

The [San Francisco Standard](https://sfstandard.com/2026/11/23/anthropic-founders-pledge-sf-philanthropy/) put the founders' promise at around $113 billion on November 23, 2026. The [Chronicle of Philanthropy](https://www.philanthropy.com/news/anthropics-300-billion-promise-leaves-nonprofit-leaders-asking-who-decides-and-when/) held Anthropic and OpenAI together against what the Gates Foundation expects to spend.

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/count.py --price 120
```

The first command counts every sum again from the tables and holds this page against them. Its last line is `count: PASS`. It needs Python 3 and nothing else. The second one shows the sums at another share price.

## Who read it

The pages were read by Claude, an AI model made by Anthropic. Every passage on this page was found again in the saved pages by a program.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_votes.png` is a part of P7 in `tables/quotations.tsv`, out of page 123 of the prospectus, printed lines in pieces under each other, nothing set anew. The filing names the type Georgia, it is shown here with Gelasio, a free type of the same widths. Address and hash are in the `.json` beside it. The sentence begins before the print and goes on after it, it stands on this page to the end of its condition. The color under the words is ours. The three sums are counted when the card is drawn, from the shares in `tables/founders_shares.tsv` and `tables/the_sums.tsv` and the one price in `tables/the_price.tsv`, and rounded to a whole billion.
