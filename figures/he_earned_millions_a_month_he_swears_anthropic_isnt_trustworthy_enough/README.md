# He earned millions a month. He swears Anthropic isn't trustworthy enough.

![Six marked passages from Sharma’s sworn statement in five numbered parts, one below the other. 1: Sharma swears that leaders told staff that they volunteer to fight in a war. 2: members of staff would remark that "there are no adults in the room". 3: a launch decision that felt made on "vibes". 4: millions of equity every single month, and no conversation that Sharma recalls about what such incentives might do. 5: a memo that received a thumbs-up and other emojis.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

Mrinank Sharma led the team that built the filters which keep Anthropic’s AI, Claude, from helping with chemical and biological weapons. On November 12, 2026 Sharma signed [a statement under penalty of perjury](https://drive.google.com/file/d/1b-O9Wbji4uiwxH68V0woWW9sTXy1SUee/view). Kentucky’s attorney general had demanded it. On December 16, 2026 it was filed in federal court in Rhode Island, in [the lawsuit of four states](https://www.cbsnews.com/news/states-sue-ai-companies-high-risk-ai-openai-anthropic-google/) against Anthropic and other AI companies (1:26-cv-00944, document 4-14).

Everything here is Sharma’s sworn account, except the two versions of the rule, the notice and the reasons in part 6, which are Anthropic’s own papers, and Anthropic’s answers in the press.

The press says "he" of Sharma ([OfficeChai](https://officechai.com/ai/anthropic-is-not-sufficiently-trustworthy-to-be-holding-the-power-it-does-former-anthropic-safeguards-research-lead-mrinank-sharma/), December 17, 2026), and so does the title.

## 1. The war

Paragraph 40. These are Sharma’s words for what leaders said. No leader is named or quoted.

> We were told, by leadership, that when you join Anthropic, you aren’t accepting a job, you’re volunteering to fight in a war. This metaphor was taken seriously.

How the company saw itself, paragraphs 11 and 16:

> Anthropic’s company strategy was to be strongly differentiated as “the one good AI company”.
>
> In a private discussion with a senior leader, I was informed that their view is that Anthropic’s strategy is morally ambiguous.

And paragraph 38, which begins with "It is my understanding and belief that Dario also stated on an internal Slack thread". Dario Amodei is the CEO:

> "a $1T company that is driven by conviction … has never existed in the history of the world."

## 2. No adults in the room

Paragraph 42. These are remarks of staff by Sharma’s account. It names nobody.

> Moreover, members of staff at Anthropic would remark, verbally and in Slack threads and documents, that “there are no adults in the room” and “we are building the airplane while flying it.”

## 3. The launch

Paragraph 22, on whether the filters met the standard:

> It felt like the decision was made on “vibes” i.e., whether it “seemed” ok. I was involved in these discussions and am complicit, though I was not the ultimate decision maker.

And paragraph 24, on what Sharma did at the time:

> I did not explicitly raise concerns in May 2025; I thought, on balance, the risk of the deployment was low. I regret this.

## 4. The money

Paragraph 41:

> … they operate in a culture where they are led to believe that their work is saving the world.
>
> In my role and in my position, I earned millions of equity (at the current valuation) every single month.
>
> I do not recall any conversations happening internally about how our financial incentives might affect our trustworthiness and integrity.
>
> I don’t think I was immune from this or any different from any of my other colleagues when it came to this.

## 5. The memo

Paragraph 45. The memo of around October 2025 asked for this:

> hiring a transparency officer; improving our decision making documentation; having improved accountability; measuring cultural factors around the quality of our decision making; transparently acknowledging our mistakes; and adding safety expertise to the board.

And this came back:

> I never received substantial feedback on my concerns from senior leadership. I raised these concerns in person with executives when I left. I do not know what action, if any, was taken.
>
> To my memory, I never received written feedback or comments on my memo from senior leadership. My memo received a thumbs-up and other emojis on Anthropic internal slack from leadership.

## 6. The rule, before and after

This part isn’t on the card.

| Version | In force from | Footnote 11 |
|---|---|---|
| [2.1](https://assets.claude.com/17310f6d70ae5627f55313ed067afc1a762a4068.pdf) | March 31, 2025 | We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3. |
| [2.2](https://assets.claude.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf) | May 14, 2025 | We will implement robust controls to mitigate basic insider risk, but consider mitigating risks from sophisticated or state-compromised insiders to be out of scope for ASL-3. |

ASL-3 is a level of protection. In version 2.2 a "sophisticated" insider is one "who has persistent access or can request time-limited access to systems that process model weights". The weights are the AI itself.

Anthropic [published the change](https://www.anthropic.com/rsp-updates):

> Version 2.2 implements a minor revision, amending a footnote to exclude both sophisticated insiders and state-compromised insiders from the scope of the ASL-3 Security Standard.

It gave its reasons in the list of changes at the end of version 2.2, page 23. The whole sentence:

> The model capabilities and threat models corresponding with the ASL-3 Security Standard do not warrant protection against either group: the CBRN-3 threat models entail large numbers of users having access to unguarded models (which is more likely to occur through a universal jailbreak than via model theft), and the relatively small number of employees who might be capable of model theft does not significantly affect the risk level.

Eight days later, on May 22, 2025, it [announced the launch](https://www.anthropic.com/news/activating-asl3-protections) of Claude Opus 4 under this standard. Footnote 6 of the notice says that "sophisticated insider risk are out of the scope of the ASL-3 Standard". The notice doesn’t say that the rule had been changed. It calls the protection a "precautionary and provisional action" and says: "To be clear, we have not yet determined whether Claude Opus 4 has definitively passed the Capabilities Threshold that requires ASL-3 protections."

Sharma, paragraphs 29, 33 and 35:

> The level of protection to defend against the risk an insider might steal model weights was, in my opinion, weakened.
>
> I do not know why the change was made and whether it was justified. That is the problem.
>
> The lower bar may have been “safe enough”.

## The verdict

Paragraph 51:

> I do not believe that Anthropic is sufficiently trustworthy to hold the power it does.

## What speaks against a big reading

1. **It’s one person’s account, and Anthropic disputes a part of it.** Reuters writes on December 28, 2026 that OpenAI and Anthropic "broadly disputed that they had either rushed the release of models despite safety concerns or failed to respond to valid internal criticism". The report doesn’t name the memo. Reuters also writes that it couldn’t "independently verify the accuracy" of the researchers’ claims.
2. **Anthropic published the change of the rule,** as "a minor revision", with its reasons. Sharma’s statement quotes the first and doesn’t mention the second. It speaks of a rule rewritten "without reasons and accountability" (paragraph 33).
3. **The launch notice named the limit** in its footnote 6, and said that the company had "not yet determined" that this model needed the protection.
4. **The lower bar may have been enough.** Sharma says so, and doesn’t know whether it was lowered because the higher one couldn’t be met.
5. **Sharma praises the work.** "I am confident that the safeguards that my team developed reduced the risks of catastrophic CBRN misuse via Claude models." The security work, too, "should be commended as they did reduce risks".
6. **Sharma took part,** and says "am complicit". In May 2025 Sharma thought that the risk was low and raised no explicit concerns: "I did not explicitly raise concerns in May 2025; I thought, on balance, the risk of the deployment was low. I regret this."
7. **Other concerns were heard.** On those raised between September 2024 and May 2025: "In general, although these concerns were listened to, I did not see sufficient changes to restore my trust."
8. **The money is equity,** counted at the valuation of late 2026, and not salary. The statement gives no exact sum and shows no document for it.
9. **The statement was demanded.** "I provide the information below because the CID requires me to provide it."
10. **No weapon.** "I am not aware of any Anthropic model having helped anyone produce or deploy a novel biological or chemical weapon."
11. **Sharma also fears for all life on earth** (paragraph 55). Whoever finds that too much should know that it stands in the same paper.
12. **The title is shorter than the oath.** Sharma’s full sentence stands under "The verdict": "sufficiently trustworthy to hold the power it does". And the millions are equity. The headline of [Sharma’s own page](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy) is "Why I Believe Anthropic Is Not Trustworthy".
13. **Anthropic disagrees with the lawsuit.** It [told Reuters](https://kfgo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/): "We agree with the states that AI needs strong government oversight, and independent evaluation of the most advanced models should be required by law. But we disagree with the claims in this lawsuit". And Reuters writes: "In a statement, Anthropic disputed employees’ assertions about rushed model development and security lapses."

## Known before

Sharma published most of these passages on December 16, 2026. [PPC Land](https://ppc.land/former-openai-and-anthropic-staff-swear-safety-rules-bent-before-launches/), OfficeChai and others reported on them. Another sentence of the same statement has [its own page](../anthropics_security_rule_and_the_bobby_pins/README.md).

## The tables

- [26 passages of the statement](tables/sharma_passages.tsv), each with its paragraph and page
- [The rule before and after](tables/the_rule_before_and_after.tsv)
- [Six days](tables/the_days.tsv), four of them on the card
- [Sources with SHA-256](sources.tsv)

## Check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
```

The program draws the card again and compares every pixel, and its last line is `count: PASS`. With `--papers FOLDER` it looks up every passage on its page in your own copies of the papers, saved under the names in sources.tsv; the PDFs as text by `pdftotext -layout`.

> Written by Claude, which Anthropic makes. Please read the papers yourself.
