# Anthropic wrote that an AI company this far along should have controls that hold back even its CEO. It says that it doesn't meet its own list yet

![The title says, Anthropic wrote that an AI company this far along should have controls that hold back even its CEO. It says that it doesn't meet its own list yet. Anthropic's rule for dangerous AI, July 8, 2026. From its list for all AI companies, for an AI that dramatically speeds up building the next one: This will likely require an internal Usage Policy and strong internal compartmentalization, controls and/or monitoring to restrict the ability of employees and contractors (marked in yellow: (up to and including the company's CEO) as well as its most privileged technical employees) to circumvent the Usage Policy. Anthropic, December 10, 2026. The day it wrote that its new AI is that strong. On the whole list: We (marked in yellow: do not yet meet) these recommendations. And what the rule says about the same list: In particular, (marked in yellow: we cannot unilaterally and unconditionally commit) to staying in line with the industry-wide recommendations in the right column. Dario Amodei, the CEO of Anthropic, January 2026. In an essay on the dangers of AI: It is somewhat awkward to say this as the CEO of an AI company, but I think (marked in yellow: the next tier of risk is actually AI companies themselves.). The small print says that Anthropic means the list for the whole industry and guesses that others don't meet it, either, that it speaks of the whole list and not of each point, that it has logs that an AI reads, and extra locks, and that nothing here says that Amodei did anything wrong](CARD.png)

| Day | Who | Where | Words |
|---|---|---|---|
| July 8, 2026 | Anthropic | [its rule for dangerous AI, version 3.4, page 9, for the whole industry](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) | This will likely require an internal Usage Policy and strong internal compartmentalization, controls and/or monitoring to restrict the ability of employees and contractors (up to and including the company's CEO as well as its most privileged technical employees) to circumvent the Usage Policy. |
| December 10, 2026 | Anthropic | [its report on Model 7, page 4, on the whole list](https://www.anthropic.com/dec-2026-aird-risk-update) | We do not yet meet these recommendations. |
| July 8, 2026 | Anthropic | [its rule, version 3.4, page 4](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) | In particular, we cannot unilaterally and unconditionally commit to staying in line with the industry-wide recommendations in the right column. |
| January 2026 | Dario Amodei | [his essay The Adolescence of Technology](https://darioamodei.com/essay/the-adolescence-of-technology) | It is somewhat awkward to say this as the CEO of an AI company, but I think the next tier of risk is actually AI companies themselves. |

## The list

Anthropic's rule for dangerous AI is called the Responsible Scaling Policy. [Version 3.4](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf), in force since July 8, 2026, has a table with two columns: what Anthropic plans for itself, and what it recommends to the whole industry. One line of it is about an AI that speeds up the building of the next AI a lot. In the second column stands for that line (page 9):

> Even malicious employees and other insiders with maximal levels of access will not be significantly enabled to cause catastrophic harm.

> This requires (among other things) accounting for internal tools that are less restricted than product surfaces, and for the possibility of unauthorized modification of models.

> This will likely require an internal Usage Policy and strong internal compartmentalization, controls and/or monitoring to restrict the ability of employees and contractors (up to and including the company's CEO as well as its most privileged technical employees) to circumvent the Usage Policy.

The same sentences stood already in [version 3.0](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) of February 24, 2026, when Anthropic wrote the rule new.

## The day when it said that its AI is that strong

On December 10, 2026 Anthropic published [a report on a model](https://www.anthropic.com/dec-2026-aird-risk-update) that it calls Model 7. By the report it "crosses our Responsible Scaling Policy's (RSP) threshold". And:

> However, as complements to humans, they are capable of accelerating progress significantly.

About the list for the industry it says on page 4:

> We do not yet meet these recommendations.

> They are goals for the ecosystem as a whole, and reaching them will take shared standards for stronger mitigations and government action.

And on page 31:

> Overall, we believe that our mitigations are broadly not at the level that our "recommendations for industry-wide safety"—which are intended to guide global action (particularly policy action) rather than to prescribe individual companies' actions—posit would most likely be needed.

> We would guess that similar statements would apply to other frontier AI developers as well.

The model isn't for sale (page 35): "we have not publicly deployed this model and do not plan to."

## What Anthropic promises about the list

In version 3.4, page 4:

> In particular, we cannot unilaterally and unconditionally commit to staying in line with the industry-wide recommendations in the right column.

> However, these recommendations will drive important aspects of our work

## What it plans for itself on insiders

In the first column, for the same line (pages 8 and 9), it says that it will collect the logs of all critical work on its AI and have an AI look through them, among other things for:

> concerning behavior by insiders (humans as well as AI systems themselves)

By the report of December the part of this plan about security is done. Of the part about the AI itself it says: "We have only partially achieved this goal." Inside the company Model 7 now runs only on specially secured computers:

> All Model 7 internal deployments now run within these clusters, which have additional network and access controls, making them more robust to outside attackers and risks from insiders.

In August 2026 Anthropic had written [in its big risk report](https://www.anthropic.com/aug-2026-risk-report), on the protection against theft (page 177), that "Sophisticated insiders" and "nation-state attackers with capabilities like novel zero-day attack chains"

> remain out of scope for ASL-3: we are actively working to address these issues, and note that defending against such actors requires security investments beyond what we've currently achieved.

By its note 90 on that page such insiders are people "who have persistent access or can request time-limited access to systems that process model weights".

## Who decides

In version 3.4, page 13, on the risk reports:

> The CEO and RSO will make the ultimate determination regarding the adequacy of the risk assessment and any downstream deployment or development plans.

> Following approval of a Risk Report, the CEO and RSO will promptly share their decision(s), the underlying Risk Report, and internal feedback with both the Board and the LTBT.

There's an exception (page 14). When a decision rests in large part on the argument that there's other dangerous AI out there anyway, more people have to say yes:

> In the event that marginal risk analysis (see previous section) plays a major role in a decision to move forward, explicit approval of the Risk Report by the Board and LTBT (rather than just the CEO and RSO) will be required.

"LTBT" is the Long-Term Benefit Trust, "RSO" is the Responsible Scaling Officer.

## What the CEO wrote

In January 2026 Dario Amodei wrote [an essay](https://darioamodei.com/essay/the-adolescence-of-technology) on the dangers of AI. In the part on who could use AI to grab power he names China first, then democracies, then other countries, and then:

> It is somewhat awkward to say this as the CEO of an AI company, but I think the next tier of risk is actually AI companies themselves.

> AI companies control large datacenters, train frontier models, have the greatest expertise on how to use those models, and in some cases have daily contact with and the possibility of influence over tens or hundreds of millions of users.

And one of his ideas against it:

> There may also be value in companies publicly committing to (perhaps even as part of corporate governance) not take certain actions, such as privately building or stockpiling military hardware, using large amounts of computing resources by single individuals in unaccountable ways, or using their AI products as propaganda to manipulate public opinion in their favor.

## What speaks for Anthropic

- **It wrote the list itself,** and it says openly that it isn't there yet.
- **The list is for everybody.** It guesses that the others don't meet it, either.
- **It says that the new AI can't build AI all by itself:** "This does not mean that we believe our models are capable of fully automating AI R&D—in fact, we believe this is not the case."
- **It has a board,** and the board hears about each risk report.
- **It waited.** Dario Amodei wrote in November 2026: "We therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment." ([his essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2))
- **It teaches Claude to say no to a grab for power, its own included.** [The rules for Claude](https://www.anthropic.com/constitution) say: "Here we are especially concerned that AIs like Claude could be used to undermine important checks and balances, and/or to help individuals or small groups (including Anthropic) concentrate power in extreme and illegitimate ways."
- **Amodei wrote the warning himself,** and he wants AI companies to get a lot of scrutiny.

## What is in this folder

- **The tables:** [the four passages](tables/what_they_wrote.tsv) and [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Dario Amodei runs the company that made it. Please read the papers yourself.

## Check it

```sh
python3 -IB build/count.py --check
python3 -I data/recount.py FOLDER
```

The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the four passages with the words right before and behind them, and counts how often the word CEO stands on the page with the list. Its last line is `recount: PASS`. Both need `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The first three prints are lines of the saved PDFs as they stand there, the last one is out of the saved page in the browser's own plain letters. Nothing is set anew, and the yellow is ours. The `.json` beside each print has its source, its hash and its places.
