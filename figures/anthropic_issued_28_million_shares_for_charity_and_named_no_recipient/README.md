# Anthropic issued 28 million shares for charity. The prospectus doesn't say who received them.

![Two passages under the title: 28 million Anthropic shares for charity. The prospectus doesn't say to whom. First, page F-66 of the prospectus of November 18, 2026: In October 2026, the Company issued 28.0 million shares of Class N common stock upon settlement of its donation matching obligation accrued as of September 30, 2026. Marked: issued 28.0 million shares. Second, Anthropic's plan for such gifts, section 2(dd): to any Donor-Advised Fund or Non-Profit Organization selected by the Administrator. Marked: selected by the Administrator. The Administrator is Anthropic's board, or a committee of the board. The foot: when a charity fund gets the shares, the employee generally says where they go next. The prospectus names two such funds that can take shares from the company, and it doesn't say if these went there.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Anthropic makes the AI Claude. Its employees can promise a part of their stock to charity, and the company adds shares of its own. Page 149 of the [prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) of November 18, 2026:

> we maintain a donation matching program through which employees can pledge a meaningful portion of their equity awards or equivalent cash proceeds to a donor-advised fund or other nonprofit organization, and we match those donations with shares of our Class N common stock.

A donor-advised fund is a charity fund: people give it stock or money now, and say later which charity should get it.

## The shares

| When | Shares | For what Anthropic owed on | It had put that at |
| --- | ---: | --- | ---: |
| February 2026 | 30.6 million | December 31, 2025 | $541 million |
| October 2026 | 28.0 million | September 30, 2026 | $2.0 billion |
| Together | 58.6 million | | |

- **October,** page F-66: "In October 2026, the Company issued 28.0 million shares of Class N common stock upon settlement of its donation matching obligation accrued as of September 30, 2026."
- **The exact number,** page 23: "27,991,850 shares of our Class N common stock that were issued after September 30, 2026 to match employee donations made under our Donation Matching Plan". At $83.00, the price of the offering, that's $2.3 billion. The multiplication is ours.
- **February,** page F-64: "In February 2026, the Company settled its obligation accrued as of December 31, 2025 under the Donation Matching Plan through the issuance of 30.6 million shares of Class N common stock." And page F-54: "issued 30.6 million shares of Class N common stock upon settlement of its donation matching obligation in the first quarter of 2026 (unaudited)."
- **What the dollars are,** page F-54: the sums are "representing the estimated fair value of the current obligations to match employee donations under the donation matching program".
- **How much it adds,** page 25. The plan was changed in May 2024, "generally from a 3-for-1 basis for up to 50% of an employee’s equity awards to a 1-for-1 basis for up to 25% of an employee’s initial equity award."

## Who picks

Anthropic's [Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm), filed on October 26, 2026:

- **The company's shares go,** section 2(dd), "to any Donor-Advised Fund or Non-Profit Organization selected by the Administrator".
- **The Administrator,** section 2(a), "means the Board or Committee." That's Anthropic's board, or a committee that the board appoints.
- **The employee has a say after that.** Section 9: what a donor-advised fund holds "will generally be distributed by the Donor-Advised Fund to another Donor-Advised Fund or Non-Profit Organization directed by the applicable Participant".

## Who received them

The prospectus doesn't say, and neither do the ten versions before it, from the first draft of June 1, 2026 on. [All eleven, with their addresses](tables/the_versions.tsv).

It names two funds that can get stock from the company. Page 292: "We are party to certain irrevocable proxy agreements with Daffy Charitable Fund and Dechomai Asset Trust". Under a master agreement with each of them "the DAFs may from time to time receive donations of shares directly from us or from one or more of our" stockholders. If any of the 58.6 million shares went there, it doesn't say.

## What can still come

Page 23: "553,441,297 shares represent the maximum number of shares issuable as matching contributions on employee donations that may be made based on employee pledges on vested equity awards outstanding as of September 30, 2026", without the shares of October. At $83.00 that's $45.9 billion. It's the most that can come from promises on stock that employees had earned by that day, if they keep all of them.

## What speaks against a big reading

1. **The employees have the bigger say in the end.** The company picks the first stop. From a charity fund the employee generally directs the money on.
2. **Nothing here says that a rule was broken.** This page names no rule under which Anthropic would have had to print the receivers.
3. **The shares have no vote** as long as they are Class N: "our Class N common stock, which is not entitled to vote on any matter that is submitted to a vote of stockholders, except as otherwise required by law" (page 298).
4. **The plan was rewritten.** The text that was filed has an open date at the top. It may differ in points from the plan in force when the shares were issued.
5. **It's Anthropic's own filing that tells of the shares,** with their number and the sum behind them.

- **The tables:** [the numbers](tables/the_numbers.tsv), [the eleven versions](tables/the_versions.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **Two other pages:** [who votes the stock that Daffy holds](https://github.com/kevinnbass/anthropic-prospectus-record/tree/main/figures/anthropic_stock_goes_to_charity_the_vote_goes_to_dario_amodei), and [the promises of the seven founders](https://github.com/kevinnbass/anthropic-prospectus-record/tree/main/figures/seven_founders_and_twice_the_gates_foundation), which are not a part of this program.

> **Who wrote this.** Claude, which is made by Anthropic, read the filings and wrote this page. Please read page F-66 yourself, the address is here.

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It adds the shares up, holds the page against its tables and draws the card again. Success ends with `count: PASS`. With your own copies of the two documents in a folder, `python3 -IB build/count.py --check --papers FOLDER` looks up every quotation, in the prospectus by its page.
