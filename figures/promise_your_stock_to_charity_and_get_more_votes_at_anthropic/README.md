# At Anthropic, one share promised to charity earns one voting share

![A card. Two bars: ten years of work with nothing promised is 20 voting shares, a first day of work with 10,000 shares promised to charity is 10,000. Below them the rule from page 258 of Anthropic's prospectus, with the words on the two ways to get a share marked yellow.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Anthropic makes the AI Claude. Its [prospectus of November 18, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) describes a stock of its own for employees, called Class E. It pays no dividend and can't be sold. It only votes.

## Who gets it

Page 258: "Class E common stock, which will be issued to our employees as follows: (i) one share of Class E common stock for each six months of employment completed with us and (ii) one share of Class E common stock for each share of Class A common stock that such employee has pledged to donate through our donation matching program, or any similar program we may establish in the future."

| Employee (our example) | Half-years worked | Shares promised | Voting shares |
| --- | ---: | ---: | ---: |
| Ten years of work, nothing promised | 20 | 0 | **20** |
| First day of work, 10,000 shares promised | 0 | 10,000 | **10,000** |

That is 500 to 1. [The table](tables/the_example.tsv).

## What it votes on

Page 257: "Our Class E common stock will not have any right to vote except on certain specified matters (or as otherwise required by law): the nomination or proposed removal of the Specified Class T Director or a change in the director designated as the Specified Class T Director (in circumstances where our NGC does not concur with the LTBT's proposed action) and certain proposals to amend the terms of the LTBT and the rights of our Class T common stock or to redeem our Class T common stock."

In plain words:

- **The trust.** The LTBT, Anthropic's Long-Term Benefit Trust, "generally has the authority to elect and remove the Class T directors, who together will constitute a majority of the authorized members of our board of directors" (page 252).
- **One seat.** For one of those seats a committee of three directors, the NGC, has to agree. "If our NGC does not concur with such nomination, removal, or change in designation within 15 days of receiving notice, the matter will be submitted to a vote of the holders of our Class E common stock unless the LTBT elects to withdraw the notice" (page 252).
- **The trust's own terms.** Some changes to the trust need the votes of Class E, too, beside those of other classes of stock (pages 253 and 258).

The stock that the public can buy, Class A, doesn't vote on the trust's seats. It does vote on some changes to the trust.

[Every quotation with its page](tables/the_words.tsv).

## What speaks against a big reading

1. **The vote is narrow.** One seat in one case, and the trust. On ordinary matters the founders' one share "is entitled to a fixed 50.1% of the voting power" (page 298), and Class E "is not entitled to vote for the election of directors" (page 298).
2. **No such share was out.** The prospectus counts "no shares of our Class E common stock or preferred stock outstanding" as of September 30, 2026 (page 301), and "The timing for issuing Class E common stock will be determined after the completion of this offering" (page 258).
3. **Work earns a share, too,** one for each six months.
4. **The co-founders get none** (page 258).
5. **It's a promise to charity.** The shares go "to a donor-advised fund or other nonprofit organization" (page 149), and Anthropic matches the gift with stock that has no vote. The prospectus gives no reason for tying the vote to the promise.
6. **The shares can go away again.** After an employee leaves, half of what is left is taken back each year, without payment (page 258).
7. **The trust can avoid the vote on the seat** by withdrawing its choice.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). It counts the example again, looks for each quotation of the page in the table and draws the card again. With `--papers FOLDER`, a folder with the prospectus saved as `prospectus.html`, it finds each quotation on its page. Success ends with `count: PASS`. [Address, date and file hash](sources.tsv).
