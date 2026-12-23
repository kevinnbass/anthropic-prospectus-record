# Anthropic told its investors that knowledge work is worth more than $40 trillion a year in "economic value". Its prospectus says on page 127 that this is wages

![Two sentences cut from Anthropic's prospectus. Page 8: the work of knowledge workers "represented more than $40 trillion in economic value globally in 2025". Page 127: "global knowledge workers' wages, which we refer to as the annual economic value". Under them a bar for all pay in America: the ten professional groups together 54.1%, with every office worker 62.5%, and a line at 64%, the share that $40 trillion is of all that people on earth earn by working.](CARD.png)

On page 8 of its [prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) Anthropic writes that AI is transforming cognitive work, and puts a number on it: "We believe the work that knowledge workers perform represented more than $40 trillion in economic value globally in 2025". A footnote there leads to page 127, where the method stands: "Certain estimates in this prospectus regarding global knowledge workers' wages, which we refer to as the annual economic value represented by global knowledge workers, are our own, derived from third-party data." So the $40 trillion are what the world's knowledge workers are paid.

**It is no secret and no promise to take it.** The prospectus explains the number itself and says that it wants to make these people more productive. This page works out how large it is.

- **The tables:** [the world](tables/world.tsv), [pay in the United States by occupation](tables/us_pay.tsv), [the eleven versions of the filing](tables/versions.tsv), [the passages quoted](tables/quotations.tsv).
- **The data as fetched:** [ILO](data/ilo_labour_share.json), [World Bank](data/wb_gdp_world.json), [Bureau of Labor Statistics, 1](data/bls_api_1.json) and [2](data/bls_api_2.json).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## How large $40 trillion is

The prospectus names its sources for the world: the International Labour Organization for the part of GDP that goes to labor, and world GDP. For 2025 the [World Bank](https://api.worldbank.org/v2/country/WLD/indicator/NY.GDP.MKTP.CD?format=json&date=2019:2025) has a world GDP of $118.6 trillion, and the [ILO](https://rplumber.ilo.org/data/indicator/?id=SDG_1041_NOC_RT_A&ref_area=X01&timefrom=2018&type=both&format=.json) puts the share of labor at 52.7 percent. That is $62.5 trillion for all the work on earth.

**$40 trillion is 64 percent of it, almost two of every three dollars.** This division is ours and not in the prospectus. For comparison, the prospectus on page 193: "information technology spend grew from approximately $1.2 trillion in 2006 to $4.3 trillion in 2025".

## The same share in the United States

Page 127 begins with American pay: "we calculate the total salary for the subset of workers that we believe to represent knowledge workers." Then it scales up: "We calculate the ratio of total U.S. wages in 2025 to the 2025 global wages figure, and apply that ratio to the total U.S. knowledge workers' wages figure to arrive at an estimate of global knowledge workers' wages." So the share of knowledge workers in the pay of the world is the share they have in the pay of the United States, by construction. 64 percent of all American pay is in the number, too.

The prospectus does not say which occupations it counted. The government's [table of pay by occupation](https://www.bls.gov/news.release/ocwage.t01.htm) for May 2025 shows what it takes to get there:

| Added up, one group after the other | Jobs | Share of all pay | Together |
| --- | ---: | ---: | ---: |
| Management | 11,132,700 | 14.9% | 14.9% |
| Business and financial operations | 10,537,240 | 9.2% | 24.2% |
| Computer and mathematical | 5,260,110 | 5.8% | 30.0% |
| Architecture and engineering | 2,617,130 | 2.6% | 32.5% |
| Life, physical, and social science | 1,473,260 | 1.3% | 33.8% |
| Community and social service | 2,668,680 | 1.6% | 35.4% |
| Legal | 1,305,620 | 1.7% | 37.1% |
| Educational instruction and library | 9,100,570 | 5.7% | 42.7% |
| Arts, design, entertainment, sports, and media | 2,046,290 | 1.5% | 44.2% |
| Healthcare practitioners and technical | 9,823,860 | 9.8% | 54.1% |
| Office and administrative support | 17,753,430 | 8.4% | 62.5% |

All ten professional groups together have 54 percent of the pay. With every job in an office or in administration it is 62.5 percent, 74 million jobs, and that is still less than 64.

## What was told to whom

- **The prospectus, page 8:** "Frontier intelligence is transforming cognitive work", and "with the potential for frontier intelligence to make them meaningfully more productive, our near-term opportunity is to expand this value and accelerate economic growth." "This value" is the $40 trillion of the same sentence, and page 127 says that this is wages. A few paragraphs further down on page 8: "We believe our opportunity is to capture a share not only of today's economic activity but also of that newly created output as the global economy expands."
- **The prospectus, page 73, among the risks:** "to the extent the rate of job displacement rapidly increases due to the adoption of AI or for related reasons, whether actual or perceived, governments or other regulatory authorities may intervene to slow the rate of adoption of AI".
- **Dario Amodei, Anthropic's chief executive, in [an essay of January 2026](https://www.darioamodei.com/essay/the-adolescence-of-technology), on how new machines changed work before:** "machines, such as upgraded plows, enabled human farmers to be more efficient at some aspects of the job. This improved the productivity of farmers, which increased their wages." And at the end of that story: "People's wages rise in line with the GDP exponential and the economy maintains full employment once disruptions in the short term have passed." The next sentence: "It's possible things will go roughly the same way with AI, but I would bet pretty strongly against it." Further down: "It's possible all of these factors can be addressed", with several proposals of what to do.
- **October 26, 2026:** Dario Amodei signs the [Form S-1](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm).

## Eleven versions

| Filed | Form | $40 trillion | The paragraph on wages |
| --- | --- | --- | --- |
| [June 1, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000213035726000005/filename1.htm) | DRS, the first draft | no | no |
| [July 13, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162827926000861/filename1.htm) | DRS/A | no | no |
| [Aug. 10, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162827926000993/filename1.htm) | DRS/A | yes | yes |
| [Sept. 4, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162827926001111/filename1.htm) | DRS/A | yes | yes |
| [Oct. 1, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000213035726000009/filename1.htm) | DRS/A | yes | yes |
| [Oct. 9, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000213035726000014/filename1.htm) | DRS/A | yes | yes |
| [Oct. 26, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm) | S-1 | yes | yes |
| [Nov. 2, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm) | S-1/A | yes | yes |
| [Nov. 10, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm) | S-1/A | yes | yes |
| [Nov. 17, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074338/anthropicpbc-sx1ax3.htm) | S-1/A | yes | yes |
| [Nov. 19, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) | 424B4, the prospectus | yes | yes |

The first two drafts have neither. The number and its explanation came in together, with the draft of August 10.

## Check it

```sh
python3 -IB build/count.py --check
```

The last line is `count: PASS`. It needs Python 3 and nothing else. It reads the world and the American pay out of the data as fetched, does every division again, and holds this page and the tables against it.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_p8.png` and `page/CUT_p127.png` are two sentences of the prospectus, set by a browser from the saved filing, address and hash are in the `.json` beside each. The filing names Georgia as its type. They are shown here with Gelasio, a free type of the same widths. On the card each part of a line has its own frame, so that the letters can be larger, and both sentences stand at one scale. The color under the words is ours. The bar is all pay in the United States from `tables/us_pay.tsv`, each part as long as its share. The line stands at the share in `tables/world.tsv`.
