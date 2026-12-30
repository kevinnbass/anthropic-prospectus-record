# A man who led a safety team at Anthropic swears that its CEO wrote that its security "is being held together with bobby pins and duct tape"

![The title says, A man who led a safety team at Anthropic swears that its CEO wrote that its security "is being held together with bobby pins and duct tape." Four states in court, December 16, 2026. They quote what Anthropic's CEO Dario Amodei wrote, as Mrinank Sharma swears: "even ASL-3 security is being (marked in yellow: held together with bobby pins and duct tape) . . . we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard (marked in yellow: in the direction of easier to meet)." Anthropic's security rule of March 31, 2025. Footnote 11, on people inside the company: We will implement robust insider risk controls to mitigate (marked in yellow: most insider risk), but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3. The rule of May 14, 2025. The same footnote, eight days before Anthropic said that this security was on for its new AI: We will implement robust controls to mitigate (marked in yellow: basic insider risk), but consider mitigating risks from sophisticated or state-compromised insiders to be out of scope for ASL-3. Footnote 16, on places in the rule that are unclear: In cases where this policy is unintentionally ambiguous, we will act in accordance with (marked in yellow: the Responsible Scaling Officer or CEO's judgment), and aim to clarify the ambiguity in the next policy update. The small print says that one man swears to it, that the document isn't public and the quotation has a cut in it, that ASL-3 was the name of that security rule, that Anthropic called the change of May 14 minor and gave a reason, that it disagrees with the lawsuit, and that in February 2026 it rewrote the rule and these footnotes are gone](CARD.png)

| Day | Who | Where | Words |
|---|---|---|---|
| filed December 16, 2026 | Dario Amodei, as Mrinank Sharma swears | [the states' motion, page 46, footnote 242](https://riag.ri.gov/media/9591/download) | even ASL-3 security is being held together with bobby pins and duct tape . . . we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet. |
| March 31, 2025 | Anthropic | [its rule, version 2.1, footnote 11, before the change](https://assets.claude.com/17310f6d70ae5627f55313ed067afc1a762a4068.pdf) | We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3. |
| May 14, 2025 | Anthropic | [its rule, version 2.2, footnote 11, after the change](https://assets.claude.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf) | We will implement robust controls to mitigate basic insider risk, but consider mitigating risks from sophisticated or state-compromised insiders to be out of scope for ASL-3. |
| May 14, 2025 | Anthropic | [the same version, footnote 16, on unclear places](https://assets.claude.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf) | In cases where this policy is unintentionally ambiguous, we will act in accordance with the Responsible Scaling Officer or CEO's judgment, and aim to clarify the ambiguity in the next policy update. |

## The sworn statement

Mrinank Sharma worked at Anthropic. [He writes](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy):

> From May 2024 until May 2025, I led a group of researchers who focused on technical safeguards to stop Anthropic's AI models from being catastrophically misused. This team formally became the Safeguards Research Team in February 2025.

In [his letter to his colleagues](https://mrinank.substack.com/p/why-i-left-anthropic), which he put online in February 2026:

> I've decided to leave Anthropic. My last day will be February 9th.

In December 2026 he published parts of a sworn statement:

> In November, I was compelled to give a sworn statement as part of a lawsuit filed against Anthropic.

This is the part with the bobby pins, with the sentences around it:

> There was an internal discussion via Google Docs that suggested the ASL-3 Security Bar may have been weakened because of our failure to meet the higher bar. Further discussion occurred where other employees suggested that ASL-3 had been substantially weakened from when it was first written.

> In an internal document, CEO Dario Amodei stated, as a side note, that: "even ASL-3 security is being held together with bobby pins and duct tape … we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet".

> As I recall, the document did not explain why the ambiguities were resolved in the direction of easier to meet.

> Moreover, I do not believe it was communicated adequately, either inside the company or outside the company, that the bar was weakened.

The three dots in the middle are his. He gives no date for the document. The four states that sued have the same sentence in [their motion](https://riag.ri.gov/media/9591/download), in footnote 242 on its page 46. There it's an "internal email", with him it's an "internal document":

> Anthropic's CEO seemed to indicate this was the case in an internal email: "even ASL-3 security is being held together with bobby pins and duct tape . . . we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet."

In the motion the statement is Exhibit 14. In the filed statement of 24 pages (document 4-14, case 1:26-cv-00944, sworn on November 12, 2026) it is paragraph 36, with the words "stated, as a side note" before it.

## The rule for the security, before and after

Anthropic calls its rule the Responsible Scaling Policy. ASL-3 is a level of protection in it. [Version 2.1](https://assets.claude.com/17310f6d70ae5627f55313ed067afc1a762a4068.pdf) of March 31, 2025, footnote 11:

> We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3.

[Version 2.2](https://assets.claude.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf) of May 14, 2025, the same footnote:

> We will implement robust controls to mitigate basic insider risk, but consider mitigating risks from sophisticated or state-compromised insiders to be out of scope for ASL-3.

> We define "basic insider risk" as risk from an insider who does not have persistent or time-limited access to systems that process model weights.

> We define "sophisticated insider risk" as risk from an insider who has persistent access or can request time-limited access to systems that process model weights.

[On its website](https://www.anthropic.com/rsp-updates) Anthropic wrote:

> Version 2.2 implements a minor revision, amending a footnote to exclude both sophisticated insiders and state-compromised insiders from the scope of the ASL-3 Security Standard.

And in the list of changes it gave the reason:

> The model capabilities and threat models corresponding with the ASL-3 Security Standard do not warrant protection against either group: the CBRN-3 threat models entail large numbers of users having access to unguarded models (which is more likely to occur through a universal jailbreak than via model theft), and the relatively small number of employees who might be capable of model theft does not significantly affect the risk level.

Eight days later, on May 22, 2025, [Anthropic told the world](https://www.anthropic.com/news/activating-asl3-protections) that the protection was on:

> We have activated the AI Safety Level 3 (ASL-3) Deployment and Security Standards described in Anthropic's Responsible Scaling Policy (RSP) in conjunction with launching Claude Opus 4.

> The ASL-3 Security Standard involves increased internal security measures that make it harder to steal model weights

## Who decided what an unclear rule means

Both versions of 2025 have this footnote, number 16:

> In cases where this policy is unintentionally ambiguous, we will act in accordance with the Responsible Scaling Officer or CEO's judgment, and aim to clarify the ambiguity in the next policy update.

And on whether the protection is good enough, in version 2.2:

> The Safeguards Report(s) will be escalated to the CEO and the Responsible Scaling Officer, who will (1) make the ultimate determination as to whether we have satisfied the Required Safeguards

## The rule of today

In February 2026 Anthropic wrote the rule new. [Version 3.4](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) of July 8, 2026 is the one of today. In its list of changes:

> This update is a comprehensive rewrite of our RSP.

The two footnotes of 2025 aren't in it, and the words "ambiguous" and "basic insider risk" aren't, either. It has this among the duties of the Responsible Scaling Officer:

> making judgment calls on policy interpretation and application

## What speaks for Anthropic

- **By its own reading it passed.** The sentence says "barely managed to achieve".
- **It made the change public,** with a reason.
- **It said in the announcement who isn't covered,** in footnote 6: "Nation-state threats (other than those using non-novel attack chains) and sophisticated insider risk are out of the scope of the ASL-3 Standard."
- **It wasn't sure yet that the new AI needed this protection.** "We are deploying Claude Opus 4 with our ASL-3 measures as a precautionary and provisional action."
- **It named what it does:** "Our approach involves more than 100 different security controls that combine preventive controls with detection mechanisms"
- **It disagrees with the lawsuit.** [CBS News](https://www.cbsnews.com/news/states-sue-ai-companies-high-risk-ai-openai-anthropic-google/) wrote on December 18, 2026: "An Anthropic spokesperson said the company agrees with the states that strong government oversight and independent evaluation of advanced models are needed, but disagrees with the claims of the lawsuit. "Safety is central to how we build AI: we test our models for dangerous capabilities before release, publish what we find, and have brought in independent evaluators to check our own work," the spokesperson said in an email." On the bobby pins Reuters wrote on December 28, 2026, [as WTAQ prints it](https://wtaq.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/): "Anthropic declined to comment on Amodei's remark."
- **In November 2026 it waited for better security.** Dario Amodei [wrote](https://darioamodei.com/post/we-must-pace-the-frontier-part-2): "We therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment." And: "This delay was not due to any safety or security incidents or a credible concern that such an incident had occurred"
- **For AI that can do the work of whole research teams it recommends more to the whole industry today:** "Even malicious employees and other insiders with maximal levels of access will not be significantly enabled to cause catastrophic harm." The people to be held back go "up to and including the company's CEO as well as its most privileged technical employees". For itself it says about these recommendations: "we cannot unilaterally and unconditionally commit to staying in line with the industry-wide recommendations in the right column." Its own plan is to log all critical work on its AI and to have AI read the logs, for example for "concerning behavior by insiders (humans as well as AI systems themselves)".

## What Sharma says about himself

- "I was involved in these discussions and am complicit, though I was not the ultimate decision maker."
- "The equity that many employees hold is worth many millions - mine included."

## What the CEO wants from a law

On November 30, 2026 [he wrote](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) about one of two ways, the one he likes better:

> To implement (b), legislation could direct a qualified agency (such as CAISSI) to implement a set of capability thresholds and safety/security requirements, and block the training or deployment of models which don't meet these requirements.

## The lawsuit

[CBS News](https://www.cbsnews.com/news/states-sue-ai-companies-high-risk-ai-openai-anthropic-google/) on who sued whom:

> The lawsuit, filed in U.S. District Court in Rhode Island, was brought by the AGs of Kentucky, New Hampshire, New Mexico and Rhode Island against Anthropic, Google and parent company Alphabet, Meta, OpenAI and SpaceX, as well as Chinese companies Alibaba, DeepSeek, Moonshot AI and Z.ai.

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

The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the four passages with the words right before and behind them, counts the days between the change and the announcement, and looks for three words in the rule of today. Its last line is `recount: PASS`. Both need `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. All four prints are pieces of lines of the saved PDFs as they stand there, nothing is set anew, and the yellow is ours. The dots in the first one are the states' own, they cut something out there. The `.json` beside each print has its source, its hash and its places.
