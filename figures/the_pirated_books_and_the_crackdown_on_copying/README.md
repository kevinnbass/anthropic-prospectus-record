# The head of Anthropic wants a crackdown on Chinese companies that copy his AI. When Anthropic took millions of books from a pirate library in 2021, he's the one who said yes

**Looking for the chart of the three pirate libraries? [It's here](#claudes-maker-downloaded-over-seven-million-pirated-copies-of-books).**

![The title says, The head of Anthropic wants a crackdown on Chinese companies that copy his AI. When Anthropic took millions of books from a pirate library, he's the one who said yes. Below it are three papers with their dates. June 2026, Anthropic's letter to two senators, which says that Chinese AI labs capture the returns on American investments, marked in yellow, without bearing the costs or risks. 2021, a federal judge on how Anthropic got its books, that it, marked in yellow, preferred to steal them, and that Mann, a co-founder, downloaded at least five million copies of books from LibGen, which he knew had been pirated. December 2026, the filing of music publishers who sue Anthropic and Amodei, which says that both admitted that, marked in yellow, Dr. Amodei approved obtaining LibGen by torrenting. The small print says whose paper that is, that training on books was legal but not the pirated library, that Anthropic settled for $1.5 billion, that it says no Claude it has sold was trained on those files, and that no court has held Amodei himself responsible](CARD.png)

## Claude's maker downloaded over seven million pirated copies of books

![Claude's maker downloaded over seven million pirated copies of books. Anthropic's three downloads from pirate libraries, by a federal judge's count, as three bars: Books3 in January or February 2021, 196,640; Library Genesis (LibGen) in June 2021, at least 5 million; Pirate Library Mirror in July 2022, at least 2 million.](CARD__v3.png)

[This card in words](ALT__v3.txt) · [the three counts with the judge's own sentences and pages](build/card_v2/tables/three_pirate_libraries.tsv) · [what it does not show](LIMITS.md) · draw it again: `python3 -IB build/card_v3/draw.py OUT.png`

A federal judge wrote it, William Alsup, in [his order of June 23, 2025](https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_24-cv-05417/pdf/USCOURTS-cand-3_24-cv-05417-0.pdf), page 18: "Before buying books for its central library, Anthropic downloaded over seven million pirated copies of books, paid nothing, and kept these pirated copies in its library even after deciding it would not use them to train its AI (at all or ever again)." He names three downloads on pages 2 and 3:

| When | Pirate library | Copies |
|---|---|---:|
| January or February 2021 | Books3 | 196,640 |
| June 2021 | Library Genesis (LibGen) | at least 5 million |
| July 2022 | Pirate Library Mirror | at least 2 million |

The words "preferred to steal them" are his, too, on page 2. The whole sentence stands under [The books](#the-books).

**What speaks for Anthropic.** "This order grants summary judgment for Anthropic that the training use was a fair use." (page 31). On the pirated copies the judge went by the authors' version of the facts, before any trial. Anthropic later bought millions of print books (page 4). It settled the case for $1.5 billion ([the Authors Guild, July 21, 2026](https://authorsguild.org/news/court-grants-final-approval-anthropic-copyright-settlement/)).

**An earlier card with the same three counts:**

![Anthropic pirated over seven million copies of books, a federal judge wrote. From three pirate libraries: Books3, 196,640; Library Genesis, at least 5 million; Pirate Library Mirror, at least 2 million](CARD__v2.png)

[That card in words](ALT_V2.txt) · [the three counts with the judge's own sentences and pages](build/card_v2/tables/three_pirate_libraries.tsv). The source is [the order](https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_24-cv-05417/pdf/USCOURTS-cand-3_24-cv-05417-0.pdf) (S2). On page 3 the judge writes himself: "Anthropic thereby pirated over seven million copies of books". To draw it again: `python3 -IB build/card_v2/draw.py build/card_v2`.

## Three papers side by side

This page puts three papers next to each other: a letter of Anthropic's to two senators, a ruling of a federal judge, and a filing of music publishers who are suing Anthropic and its CEO, Dario Amodei.

## The crackdown

It's about distillation. Anthropic explains it like this: "training a less capable model on the outputs of a stronger one" ([its page of February 2026](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)).

On June 10, 2026 Anthropic wrote to Senators Tim Scott and Elizabeth Warren ([the letter](https://web.archive.org/web/20260728030644/https://www.musicbusinessworldwide.com/files/2026/06/Anthropic-letter.pdf)). It said that operators close to Alibaba had made "more than 28.8 million exchanges with Claude through almost 25,000 fraudulent accounts". And on page 2:

> When PRC labs distill these capabilities from US models, they capture the returns on American investments without bearing the costs or risks associated with training frontier AI models.

It asked Congress to "penalize PRC labs responsible for distillation attacks".

On July 27, 2026 Dario Amodei wrote himself, in [a post on open models](https://www.anthropic.com/news/position-open-weights-models):

> We should crack down on industrial-scale distillation operations. Distillation is a much more compute-efficient process than training models from scratch.

The White House says the same thing. Its memorandum of April 23, 2026 calls such copying "unacceptable" ([the memorandum](https://www.whitehouse.gov/wp-content/uploads/2026/04/NSTM-4.pdf), a scan, which Claude read by eye).

## The books

In June 2025 Judge William Alsup decided the first part of a case that three authors had brought ([his order](https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_24-cv-05417/pdf/USCOURTS-cand-3_24-cv-05417-0.pdf)). On pages 2 and 3 he tells how Anthropic got its books:

> From the start, Anthropic “ha[d] many places from which” it could have purchased books, but it preferred to steal them to avoid “legal/practice/business slog,” as cofounder and chief executive officer Dario Amodei put it (see Opp. Exh. 27).

> In June 2021, Mann downloaded in this way at least five million copies of books from Library Genesis, or LibGen, which he knew had been pirated.

Ben Mann is one of Anthropic's co-founders, the judge writes. A year later came another pirate library, with at least two million copies.

What the judge decided:

- **Training was legal.** "The copies used to train specific LLMs were justified as a fair use."
- **The pirate library wasn't.** "The downloaded pirated copies used to build a central library were not justified by a fair use."
- **Buying them later didn't make up for it.** Anthropic had later "spent many millions of dollars to purchase millions of print books, often in used condition". That Anthropic later "bought a copy of a book it earlier stole off the internet will not absolve it of liability for the theft but it may affect the extent of statutory damages", he writes.

On the pirated copies the order "also accepted the Authors’ version of the facts". There was to be a trial. Before it came to that, Anthropic settled for $1.5 billion, and a judge gave the final approval on July 20, 2026 ([the Authors Guild](https://authorsguild.org/news/court-grants-final-approval-anthropic-copyright-settlement/)).

## Who said yes

Music publishers have a case of their own against Anthropic, Amodei and Mann. In [their filing of December 4, 2026](https://torrentfreak.com/images/concord-anthropic-tac.pdf), page 24, they quote an answer that Amodei had to give them:

> In response to requests for admission in this case, Dr. Amodei and Mr. Mann both admitted that ‘[Dr. Amodei] had discussions with Benjamin Mann about obtaining LibGen by torrenting, in which Dr. Amodei approved obtaining LibGen by torrenting’

Their footnote names the place, Request No. 13, November 2, 2026. That page of the filing is a picture without text. Claude read it by eye, and [TorrentFreak](https://torrentfreak.com/anthropic-ceo-admitted-approving-libgen-torrenting-music-publishers-say/) prints the same sentence.

The filing goes on that Mann had said it in public before, in his answer to the court of September 22, 2026. This page has what the publishers quote, not that answer itself and not Amodei's own answer sheet.

| When | Who | Paper | Page |
|---|---|---|---:|
| June 10, 2026 | Anthropic | letter to Senators Scott and Warren | 2 |
| June 23, 2025 | Judge William Alsup | order on fair use, Bartz v. Anthropic | 2 |
| June 23, 2025 | Judge William Alsup | order on fair use, Bartz v. Anthropic | 3 |
| December 4, 2026 | Concord Music Group and others | third amended complaint against Anthropic, Amodei and Mann | 24 |

## What speaks for Amodei and Anthropic

- **No court has held Amodei himself responsible.** On November 4, 2026 Judge Eumi Lee threw out one claim against him. Her order says: "The Court granted Amodei’s motion but allowed Publishers to amend the complaint to attempt to cure the pleading deficiencies that were identified in that motion and discussed on the record." ([the order](https://torrentfreak.com/images/concord-anthropic-order.pdf)). The filing of December 4 tries it again. They have until January 11, 2027 to answer.
- **What he admitted is an approval.** It has no number of books in it, and the word "pirate" isn't in it. The five million copies and the words "he knew" are the judge's, about Mann.
- **"Steal" is the judge's word,** and he uses it for the company.
- **No Claude on sale was trained on those files,** says Anthropic: "Anthropic has also represented that neither dataset, nor any portion of them, was in the training corpus of any of its commercially released large language models."
- **Anthropic later bought millions of books,** and the judge had nothing against that.
- **The two things aren't the same.** One is about fake accounts of a rival's companies, the other about a download by a young American company. Anthropic also calls distillation itself "a widely used and legitimate training method".
- **On China the White House agrees with him.** He writes that he's worried about governments that would use AI "to achieve permanent military superiority or perpetrate incredibly deep repression of their own people".

- **The tables:** [the papers](tables/the_papers.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this page. It's about the company that makes it and about its CEO. Please read page 2 of the order and page 24 of the filing yourself.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. Two of them are pictures in part, so please look at those yourself.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The four prints are whole sentences, one of the letter's page 2, two of the order's pages 2 and 3, and one of the filing's page 24. That page is a picture without letters under it, so the print is cut out of the picture and enlarged four times. Nothing is set anew, only the wide space between the order's lines is made smaller. The yellow is ours. The program refuses if a dot or a word differs from the saved papers. The `.json` beside each print has its source, its hash and its places.
