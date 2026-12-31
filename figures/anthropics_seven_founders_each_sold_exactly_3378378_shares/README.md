# Anthropic's seven founders each sold exactly 3,378,378 shares

![A bar chart under the title: Anthropic's seven founders each sold exactly 3,378,378 shares. Shares sold by each stockholder in Anthropic's public offering, November 2026. Seven bars of the same length, each with the number 3,378,378: Dario Amodei, Daniela Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish, Christopher Olah. Below them: Other stockholders, 0. At the foot: Together $1.95 billion, before expenses. None of it went to the company. Each sold about 1.4% of the shares that the prospectus counts for that founder. Source: the prospectus of November 18, 2026, cover and page 298.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Anthropic makes the AI Claude. It went public in November 2026. Its [prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) has a table of the people who sold stock in the offering, and how much each of them sold.

## The seven

| Founder | Class A shares before | Sold | Class A shares after |
| --- | ---: | ---: | ---: |
| Dario Amodei | 240,637,980 | **3,378,378** | 237,259,602 |
| Daniela Amodei | 241,408,940 | **3,378,378** | 238,030,562 |
| Tom Brown | 244,173,040 | **3,378,378** | 240,794,662 |
| Jack Clark | 242,271,840 | **3,378,378** | 238,893,462 |
| Jared Kaplan | 242,351,170 | **3,378,378** | 238,972,792 |
| Sam McCandlish | 243,383,850 | **3,378,378** | 240,005,472 |
| Christopher Olah | 242,882,420 | **3,378,378** | 239,504,042 |

The table is on page 298. Its columns count what the rules of the SEC call beneficial ownership: shares of the person, of trusts, and options that could be used within 60 days.

## No other stockholder sold in the offering

The table is made for "each selling stockholder." as well (page 297). The four other people in it with shares of their own, among them the chief financial officer, have a dash in the column of shares sold. [The other rows](tables/the_others_in_the_table.tsv).

The cover gives the sum:

> We are selling 956,351,354 shares of Class A common stock and the selling stockholders identified in this prospectus are selling an additional 23,648,646 shares of Class A common stock. We will not receive any proceeds from the sale of shares of our Class A common stock by any of the selling stockholders.

Seven times 3,378,378 is 23,648,646. So the seven founders are all the stockholders who sold there, and every other share came from the company.

## The money

| | |
| --- | ---: |
| Price per share | $83.00 |
| Per share for the sellers, before expenses | $82.43878 |
| For the seven founders together, before expenses | **$1,949,565,525** |

All three are on the cover.

## What speaks against a big reading

1. **It's a small part of what they have.** Each sold about 1.4% of the shares that the table counts for that founder.
2. **Equal parts can be a plain agreement among seven partners.** The prospectus doesn't say how the number came about.
3. **It's all printed in the filing,** by name.
4. **The company says what the offering is for.** Among its purposes is to "facilitate an orderly distribution of shares for the selling stockholders" (page 20).
5. **Others could sell on the stock market.** Employees and directors who aren't founders could sell up to a tenth of theirs from the first day of trading (page 21): "up to 10% of the aggregate number of lock-up securities held by our non-founder directors, officers, and current and former employees and consultants, which may be transferred or sold beginning on the first trading day of our Class A common stock." This page is about the offering itself.
6. **The founders have to keep the rest for longer than employees,** in general up to 365 days (page 21), with exceptions.

- **The tables:** [the seven](tables/the_seven.tsv), [the other rows](tables/the_others_in_the_table.tsv), [the sums on the cover](tables/the_sum.tsv), [every quotation](tables/quotations.tsv).
- **The source:** [sources.tsv](sources.tsv), with its address and SHA-256.

> **Who wrote this.** Claude, which is made by Anthropic, read the filing and wrote this page. Please read page 298 yourself, the address is here.

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It adds the seven up, holds them against the cover and this page, and draws the card again. Success ends with `count: PASS`. With your own copy of the filing in a folder, `python3 -IB build/count.py --check --papers FOLDER` looks up every number and quotation on its page.
