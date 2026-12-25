# One share of Anthropic has more votes than 7.7 billion others put together. You can't buy it, it belongs to a company of the seven founders

![The title says, One share of Anthropic has more votes than 7.7 billion others put together. Below it stand two blocks of nearly the same size, and their size is the votes. The left one is a single orange block. It's the one share, held by a company of the seven founders, with a little more than half of the votes. The right one is made of thousands of tiny dark squares, one for each million of the other shares, with a little less than half. Below them is a print of one sentence of the prospectus, with the founders' part of the votes marked in yellow. The small print says what this share doesn't vote on, and who owns shares without a vote](CARD.png)

Anthropic makes the AI Claude. It went public in November 2026. The numbers stand in its [prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm).

## The votes

| | Shares | Part of the votes | Who has them |
|---|---|---|---|
| Class F | 1 | **50.1 percent** | the company of the seven founders |
| Class A | 7,730,103,996 | **49.9 percent** | everybody who has a share with one vote |

- **The one share,** page 14: "we will issue a single share of Class F common stock, a special class of our common stock, to a limited liability company of which our seven co-founders will initially be the sole members (the “Founder LLC”)." And: "Our Class F common stock will be entitled to an aggregate number of votes that equals 50.1% of the total voting power of our outstanding shares of capital stock with respect to matters submitted to stockholders generally, including the election of our directors other than the Class T directors."
- **It's fixed,** page 298: "Our Class F common stock is entitled to a fixed 50.1% of the voting power of our outstanding capital stock as of the applicable record date on matters submitted to stockholders generally." And: "As a result, the voting power of the holders of Class A common stock is limited to an aggregate of 49.9% of the total outstanding voting power as of the applicable record date."
- **The other shares with a vote.** The prospectus has two numbers for them, page 19: "7,583,103,996 shares (or 7,730,103,996 shares if the underwriters exercise their option to purchase additional shares of our Class A common stock in full)" The banks did take them all. Anthropic wrote on November 20, 2026 that the sale is closed, "including the full exercise by the underwriters of their option to purchase an additional 147,000,000 shares of Class A common stock from Anthropic" ([announcement](https://www.anthropic.com/news/ipo-close)). So it's 7,730,103,996. And page 298: "Holders of our Class A common stock are entitled to one vote per share on all matters submitted to stockholders generally."

So whoever had all of these 7.7 billion shares would still have fewer votes than the one.

- **It can't be bought,** page 303: "Our Class F common stock is not transferable except in the case of a reorganization or redomiciliation of the Founder LLC that is approved by our board of directors and does not result in a change to the members of the Founder LLC."
- **The founders can give almost all of their other stock away,** and the one share keeps its 50.1 percent. To stay in the founders' company each of them has to keep a number of shares, page 259, "equal to at least 2% of the shares of Class A common stock held by such original co-founder and their related holders as of the completion of this offering".
- **With their other stock they had more.** When Anthropic went public the founders held, page 113, "61.1% of the total voting power of our outstanding capital stock with respect to matters submitted to stockholders generally, including through their interests in the Founder LLC." That was for the case that the banks take nothing on top. With the banks' shares it's a little less, about 61 percent.
- **Amazon and Google** own billions of shares without a vote. Page 121: they "will hold 1,936,452,353 and 1,774,959,745 shares of our Class N common stock, respectively, immediately following the offering and the concurrent private placement." That's the stock, page 298, "our Class N common stock, which is not entitled to vote on any matter that is submitted to a vote of stockholders, except as otherwise required by law".

## What the share can do, and what it can't

- **It decides when the stockholders vote,** page 112: "the Founder LLC will have the ability to determine the outcome of all matters submitted to a vote of our stockholders generally for the foreseeable future." Page 259 says what's in that: "(including the approval of any merger, sale of our company, or other significant corporate transaction requiring stockholder approval)".
- **It doesn't pick most of the board.** A trust, page 264, "will generally have the authority to elect and remove the four Class T directors". That's four of seven seats. For one of the four a committee of the board has to agree, or else the employees vote (page 252). We have [a page on the trust's seats](https://github.com/kevinnbass/anthropic-prospectus-record/tree/main/figures/who_was_the_fourth_trust_appointed_director).
- **The founders have to agree.** Page 112: the others can't change the outcome "unless a majority of the Continuing Founders (as defined below) cannot agree on how our Class F common stock will be voted (in which case our Class F common stock will generally be voted proportionately with the votes of our Class A common stock cast on the matter)."
- **It doesn't last forever.** The founders' company loses the share after a time, page 304, "when there have been fewer than three Continuing Founders".

## 60 Minutes, November 16, 2025

Dario Amodei, the CEO, is one of the seven. On [60 Minutes](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-warning-of-ai-potential-dangers-60-minutes-transcript/) the talk was about who decides on AI, and not about votes in the company:

> **Anderson Cooper:** Nobody has voted on this. I mean, nobody has gotten together and said, "Yeah, we want this massive societal change."
>
> **Dario Amodei:** I couldn't agree with this more. And I think I'm, I'm deeply uncomfortable with these decisions being made by a few companies, by a few people.
>
> **Anderson Cooper:** Like, who elected you and Sam Altman?
>
> **Dario Amodei:** No one, no one. Honestly, no one. And, and this is one reason why I've always advocated for responsible and thoughtful regulation of the technology.

## What speaks for Anthropic

- **Many founders do it like that.** Shares with more votes are common in technology.
- **The founders can't pick most of the board,** the trust does that.
- **It's all in the filing.**
- **The founders have promised to give away 80 percent** of what they own in Anthropic (page 257).

We have [an older page](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/who_holds_the_votes_at_anthropic_beside_the_shares) with all five kinds of shares.

- **The tables:** [the votes](tables/the_votes.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the filing and wrote this page. Please read page 298 yourself, the address is here.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the prospectus by its page.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The areas of the two blocks are the votes. On the right the program draws one small square for each million shares of [the_votes.tsv](tables/the_votes.tsv), 7,730 of them. It refuses if the two shares of the votes don't add up to 100. The print is one sentence of page 14 of the filing, in the three lines in which a browser shows the saved page. The filing asks for the type Georgia, and the print has Gelasio in its place, which has the same widths. The yellow is ours. The `.json` beside the print has its source, its hash and its places.
