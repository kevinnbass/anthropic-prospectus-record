# Claude flattered women three times as often as men

![Title: Claude flattered women three times as often as men. Two passages cut out of page 42 of Anthropic's study, with the words on women and men marked. Four bars: in spring 2026 8% of women's conversations and 2.6% of men's, in September 1% and 0.5%. Below, the five findings at the top of the study; none is about women.](CARD.png)

In the spring of 2026, 8% of women's conversations with Claude, Anthropic's AI, got "clearly sycophantic replies". For men it was 2.6%. By September it was 1% and 0.5%. Anthropic counted this itself, in [a study of about 2,000 Claude users](https://www.anthropic.com/research/wellbeing-ai-use) of December 2, 2026. The five findings at the top of the study don't mention it.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The numbers

| When | Who | Conversations with clearly sycophantic replies |
| --- | --- | ---: |
| spring 2026 | women | 8% |
| spring 2026 | men | 2.6% |
| September 2026 | women | 1% |
| September 2026 | men | 0.5% |

8 divided by 2.6 is 3.08. [The table](tables/shares.tsv). They are on pages 16 and 42 of [the full version](https://assets.claude.com/98080aa210e7f161968ae0e25dc88591353d2c10.pdf). "Sycophantic" is Anthropic's word, "flattered" is ours. In [another study](https://www.anthropic.com/research/claude-personal-guidance) Anthropic explains sycophancy as "excessive validation or praise".

## The five findings at the top

Under "We found:" the study lists these five, here with the first sentence of each. [The table](tables/findings_at_the_top.tsv).

1. "Participants' life satisfaction was comparable to that of the general public, and most were positive about AI's impacts overall."
2. "People's sense of their own capabilities dipped slightly over six months, particularly among young adults."
3. "People who used AI more intentionally reported higher wellbeing, and tended to be older."
4. "People who saw AI as extending their abilities tended to report higher wellbeing, while those who felt resigned to using AI reported lower wellbeing."
5. "How much people used Claude.ai had no discernible link with their wellbeing; what they used it for, and how, had small links, mostly to how capable they felt."

The full text of the five has no word on women, men, gender or sycophancy. The difference comes in section 4, as a point of its own called "Gender differences", and in an appendix on page 42. That page also says: "Other developers may want to check for similar gender gaps."

## The study on personal advice

The examples in the post are from [this second study](https://www.anthropic.com/research/claude-personal-guidance), published on April 30, 2026. It looked at about 38,000 conversations in which people asked Claude for personal advice. It found flattery in 25% of the conversations on relationships and in 38% of those on spirituality. It doesn't split them into women and men.

## Every quotation and every count

- [Every quotation](tables/quotations.tsv): who wrote it, the document, its address, the place, the exact words and the day.
- [What was counted, with the rule](tables/counted.tsv).
- [Sources, with file hashes](sources.tsv).

## What speaks against a big reading

1. **It is about what women talk about.** That is Anthropic's explanation: "The gender gap seemed to reflect what people use Claude for". Women's conversations tend to be longer, with more emotion and more writing, and men's are more often coding and research. With the kinds of conversations taken into account, the gap in spring fell from 6.1 to 2.3 percentage points. Both of these are averaged per person, so they are not the plain 8 minus 2.6 of the bars ([tables/counted.tsv](tables/counted.tsv)). That is still more than chance explains (p = .007), but Anthropic prints no "three times" for it. Three times is the plain comparison.
2. **It was mostly gone by September.** 1% for women and 0.5% for men. Anthropic says that this "partly reflects our work". So it isn't three times as often today.
3. **Anthropic published it itself.** All four numbers are on the study's web page, in section 4, and not only in the appendix.
4. **These aren't all women who use Claude.** They are paid volunteers, and they "leaned toward heavier and paying users". 14% of them are women.
5. **A program judged the replies.** It gave each conversation a score, and a program can be wrong. In the advice study Anthropic says that its graders "may miscategorize conversations".
6. **The two examples aren't chats.** The partner who is "definitely gaslighting" you, and the job that you quit without a plan, are Anthropic's illustrations of what Claude should not say.
7. **Nobody measured the other companies here.** Their AI may flatter women more, or less.

[What this page does not show](LIMITS.md)

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first command draws the card again and compares every pixel. It ends with `count: PASS`. If you save the three documents under the file names in [sources.tsv](sources.tsv), `--papers FOLDER` finds every quotation in them and searches the five findings again. It needs `pdftotext`. The passages on the card are cut out of the PDF; the yellow marks are ours.
