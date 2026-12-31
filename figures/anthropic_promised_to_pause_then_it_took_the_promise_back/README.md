# Anthropic promised to pause. Then it took the promise back.

![Two passages cut from Anthropic's safety policy. September 19, 2023, marked in yellow: We commit to pause training before a model's capability level outstrips the Containment Measures we have implemented. February 24, 2026, marked: But we cannot commit to following them unilaterally. Below, 36 squares, each with a promise beside it: 17 green, still standing; 8 pale, changed, and the company said so; 6 dark red, changed and not named in its posts; 5 gray, open. At the lower right, Dario Amodei's words on a paused release and on a delay of at least six weeks. At the bottom a calendar with the 14 changes, five of them on February 24, 2026.](CARD.png)

**A second card, one point only:**

![Anthropic promised to pause if safety fell behind. It took that back.](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Anthropic makes the AI Claude. In September 2023 it wrote a safety policy for itself, the Responsible Scaling Policy. On page 4 it said:

> "We commit to pause training before a model's capability level outstrips the Containment Measures we have implemented." ([version 1.0](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf))

Page 2 has the same promise in more careful words: "Anthropic’s commitment to follow the ASL scheme thus implies that we commit to pause the scaling". In October 2024 the company repeated the core of it: "As before, we maintain our core commitment: we will not train or deploy models unless we have implemented safety and security measures that keep risks below acceptable levels." ([Post on version 2.0, Oct. 15, 2024](https://www.anthropic.com/news/announcing-our-updated-responsible-scaling-policy))

On February 24, 2026 the policy was written new. It now has recommendations for the whole industry, and on page 3 it says of them:

> "But we cannot commit to following them unilaterally." ([version 3.0](https://anthropic.com/responsible-scaling-policy/rsp-v3-0); the sentence still stands in [version 3.4](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf))

**I checked 36 promises, from the company's own papers and from pledges it agreed to. 17 still stand in its papers, 14 were changed, 5 can't be settled from outside.** This is my own list, not every promise it made, and I didn't check the practice. The company named 7 of the 14 changes in a post or on its page of updates, and one more only in the change log inside the PDF. The other 6 aren't named in any of the three.

## 6 changes that its posts don't name

| Promise | Its words then | Changed | Its words since | Note |
| --- | --- | --- | --- | --- |
| Money planned for a pause | ["We will manage our plans and finances to support a pause in model training if one proves necessary"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | 2024-10-15 | [no such words](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | The change log of version 2.0 says only that it "made a number of changes to our previous procedural commitments" and doesn’t name this one. |
| Partners bound to safety rules | ["must have a mechanism to bind the partner's use of Anthropic models to the same or similar safety measures as Anthropic"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | 2024-10-15 | ["reviewing major contracts (i.e., deployment partnerships) for consistency with this policy"](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | Version 1.0 wanted a contract that binds. Since version 2.0 an officer reviews the big contracts, and nothing says any more that they must bind the partner. For its strictest safeguards at the time, version 2.0 also asked for papers on how models meet the criteria in a partner’s environment. |
| Drills for incidents | ["We will run exercises to ensure our readiness for incident scenarios."](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | 2026-02-24 | [no such words](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | In versions 2.0 to 2.2. Version 1.0 promised only to "Document and test internal safety procedures". Not in 3.0 to 3.4. The company’s Frontier Safety Roadmap, which isn’t binding, still speaks of "Regular adversarial exercises" and of incident response that is "regularly validated". |
| Notice to the U.S. government | ["We will notify a relevant U.S. Government entity if a model requires stronger protections than the ASL-2 Standard."](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | 2026-02-24 | [no such words](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | Gone from the policy. Laws or its framework for the law may ask for notices; I didn’t check that. |
| News of reported rule violations | ["We will also periodically release information on internal reports of potential instances of"](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | 2026-02-24 | ["we may provide public notice of the same"](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | "will" became "may". |
| Nuclear and radiological danger lines | ["Chemical, Biological, Radiological, and Nuclear (CBRN) weapons: The ability to significantly assist individuals or groups with basic STEM backgrounds"](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | 2026-02-24 | [no such words](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | Gone from the thresholds of the policy; the word CBRN stands only in the old change log. The company’s page on its commitments says that its Frontier Compliance Framework still covers them. |

Each number below says how often the words stand in the paper. The change log is part of the policy, so a 0 for version 3.4 covers it, too. The line "control" is a word that had to be found. The last line is a promise that isn't on the list (see [the limits](LIMITS.md)).

| promise | word searched | policy before (2.0) | policy before (1.0) | policy, version 3.0 | policy today, version 3.4 | post of Feb. 24, 2026 | page of updates | post of Oct. 15, 2024 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Partners bound to safety rules | mechanism to bind | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Money planned for a pause | our plans and finances | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Drills for incidents | incident scenarios | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Notice to the U.S. government | Government entity | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| News of reported rule violations | periodically release | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nuclear and radiological danger lines | radiological | 3 | 1 | 0 | 0 | 0 | 1 | 1 |
| Pause if safety falls behind | paus | 3 | 10 | 1 | 3 | 0 | 1 | 0 |
| control | safeguards | 103 | 7 | 22 | 22 | 20 | 21 | 17 |
| not on our list: weights deleted | delete model weights | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

"Radiological" on the page of updates, and in the post of October 2024, belongs to the plans of October 2024 and says nothing of a change. The words "partner" and "contract" on the page of updates belong to other matters, and the post of October 2024 has neither. "Changed" doesn't always mean gone: news of reports went from "will" to "may", contracts with partners are still reviewed, and nuclear and radiological threats moved to another paper.

## 8 changes that it named

| Promise | Its words then | Changed | Its words since | Note |
| --- | --- | --- | --- | --- |
| Safety tests every 3 months | ["every 3 months to monitor"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | 2024-10-15 | ["extends the interval to 6 months"](https://www.anthropic.com/responsible-scaling-policy) | Reason: avoid lower-quality, rushed tests. |
| Define the next danger level early | ["we commit to define ASL-4 evaluations before we first train ASL-3 models"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | 2025-03-31 | ["We have decided not to maintain a commitment to define ASL-N+1 evaluations by the time we develop ASL-N models"](https://assets.claude.com/17310f6d70ae5627f55313ed067afc1a762a4068.pdf) | A sentence in the change log inside the PDF. The page of updates doesn’t name it. |
| Guard against skilled insiders | ["We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3."](https://assets.claude.com/17310f6d70ae5627f55313ed067afc1a762a4068.pdf) | 2025-05-14 | ["amending a footnote to exclude both sophisticated insiders and state-compromised insiders"](https://www.anthropic.com/responsible-scaling-policy) | 8 days before ASL-3 was switched on. The company calls it a minor revision. |
| No political campaigns with Claude | ["Political campaigning or lobbying."](https://web.archive.org/web/20240221160247/https://www.anthropic.com/legal/aup) | 2025-08-15 | ["Our Usage Policy has historically contained broad prohibitions on all types of lobbying or campaign content."](https://www.anthropic.com/news/usage-policy-update) | Loosened again in 2026, see No personal targeting of voters. Announced on Aug. 15, 2025, in force from Sept. 15, 2025. |
| No training on private chats unasked | ["We will not use your Inputs or Outputs to train our models, unless"](https://web.archive.org/web/20250801171349/https://www.anthropic.com/legal/privacy) | 2025-08-28 | ["We may use your Inputs and Outputs to train and improve Anthropic AI models, unless you opt out"](https://www.anthropic.com/legal/privacy) | Opt-in became opt-out; kept 5 years instead of 30 days if the setting is on. |
| Pause if safety falls behind | ["We commit to pause training before a model's capability level outstrips the Containment Measures we have implemented."](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | 2026-02-24 | ["But we cannot commit to following them unilaterally."](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | The post on the rewrite gives reasons and speaks of "unilateral" action, but it doesn’t have the word pause. Two cases with a duty to delay remain, both tied to competitors. |
| Full risk reports for cleared staff | ["We will share final, unredacted Risk Reports with Anthropic’s regular-clearance staff."](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | 2026-07-08 | ["It now requires that fully unredacted Risk Reports be shared with at least 200 Anthropic employees"](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) | Everybody else still gets a minimally redacted one. |
| No personal targeting of voters | ["specifically prohibit use cases that are deceptive or disruptive to democratic processes, or involve voter and campaign targeting"](https://www.anthropic.com/news/usage-policy-update) | 2026-10-08 | ["removed our blanket prohibition on personalized vote and campaign targeting"](https://www.anthropic.com/news/2026-usage-policy-update) | The second loosening of the rule on political campaigns. Deceptive targeting stays banned. |

The rule on political campaigns was loosened twice, in 2025 and in 2026. Both stand here, so one rule counts for two changes. The pause stands in this group because the post explains the new approach, though the word "pause" isn't in it.

## 17 still stand

| Promise | Its words then | Its words since | Note |
| --- | --- | --- | --- |
| Board approves policy changes | ["approval by the board of directors"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | ["approved by the Board in consultation with the LTBT"](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) |  |
| Publish safety test results | ["Publicly share evaluation results after model deployment"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | ["we publish a detailed model documentation in a model or system card"](https://www.anthropic.com/transparency/voluntary-commitments) |  |
| Board and Trust get the results | ["Share results of ASL evaluations promptly"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | ["will promptly share their decision(s), the underlying Risk Report, and internal feedback with both the Board and the LTBT"](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) |  |
| An officer for the safety policy | ["Responsible Scaling Officer"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | ["position of RSO"](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) |  |
| A channel for staff reports | ["Implement a non-compliance reporting policy"](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf) | ["RSP Noncompliance Reporting and Anti-Retaliation Policy"](https://www.anthropic.com/responsible-scaling-policy) |  |
| No gag on safety concerns | ["We will not impose contractual non-disparagement obligations"](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | ["non-disparagement obligations on employees"](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) | Words kept; practice not checked. |
| Outside review every year | ["we will commission a third-party review"](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf) | ["we will commission a third-party review"](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) | Words kept; the reviews themselves not checked. |
| Public risk report twice a year | ["every 3-6 months"](https://anthropic.com/responsible-scaling-policy/rsp-v3-0) | ["We shared our August 2026 Risk Report"](https://www.anthropic.com/responsible-scaling-policy) | The policy says every 3 to 6 months. The second one came 171 days after the first. |
| White House pledges, still listed | ["The companies commit to internal and external security testing of their AI systems before their release."](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2023/07/21/fact-sheet-biden-harris-administration-secures-voluntary-commitments-from-leading-artificial-intelligence-companies-to-manage-the-risks-posed-by-ai/) | ["White House's Voluntary Commitments for Safe, Secure, and Trustworthy AI"](https://www.anthropic.com/transparency/voluntary-commitments) | "Still stand" means here only that the pledges are still on its list. They left its site and were back by March 6, 2025. |
| Let outsiders test the models | ["allow an independent, external organization to evaluate"](https://web.archive.org/web/20230310235952/https://www.anthropic.com/index/core-views-on-ai-safety) | ["Model Evaluation and Threat Research (METR)"](https://www.anthropic.com/transparency/voluntary-commitments) |  |
| Publish a safety framework | ["publishing a safety framework focused on severe risks"](https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/frontier-ai-safety-commitments-ai-seoul-summit-2024) | ["Read the current version of the RSP"](https://www.anthropic.com/responsible-scaling-policy) |  |
| Trust elects most of the board | ["the Trust will elect a majority of the board within 4 years"](https://web.archive.org/web/20230925170803/https://www.anthropic.com/index/the-long-term-benefit-trust) | ["Trust-appointed directors now make up a majority of the Board"](https://www.anthropic.com/news/narasimhan-board) | Reported in time. Which directors the Trust chose is told on another page of this repository. |
| Trustees without company stock | ["five financially disinterested members"](https://web.archive.org/web/20230925170803/https://www.anthropic.com/index/the-long-term-benefit-trust) | ["whose members have no financial stake in Anthropic"](https://www.anthropic.com/news/narasimhan-board) |  |
| No training on business data | ["Anthropic may not train models on Customer Content from paid Services."](https://web.archive.org/web/20240303045547/https://www.anthropic.com/legal/commercial-terms) | ["Anthropic may not train models on Customer Content from Services"](https://www.anthropic.com/legal/commercial-terms) | The terms in force from Jan. 3, 2024, and the terms saved on Nov. 26, 2026. |
| No weapons design with Claude | ["Design, market, help distribute or utilize weapons"](https://web.archive.org/web/20240221160247/https://www.anthropic.com/legal/aup) | ["Do Not Develop or Design Weapons"](https://www.anthropic.com/legal/aup) |  |
| No ads in Claude | ["Claude will remain ad-free."](https://web.archive.org/web/20260206010906/https://www.anthropic.com/news/claude-is-a-space-to-think) | ["Claude will remain ad-free."](https://www.anthropic.com/news/claude-is-a-space-to-think) | The final prospectus does not repeat it (0 hits for ad-free). |
| Interview models before they retire | ["we will interview the model about its own development"](https://www.anthropic.com/research/deprecation-commitments) | ["retirement interviews"](https://www.anthropic.com/research/deprecation-updates-opus-3) |  |

## 5 open

| Promise | Its words then | Its words since | Note |
| --- | --- | --- | --- |
| Seoul: no AI above the limits | ["organisations commit not to develop or deploy a model or system at all, if mitigations cannot be applied to keep risks below the thresholds"](https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/frontier-ai-safety-commitments-ai-seoul-summit-2024) | ["But we cannot commit to following them unilaterally."](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf) | My reading: hard to square with the new policy. I haven’t found anybody else who says so. The company sets its own thresholds. |
| Keep the weights of public models | ["preserving the weights of all publicly released models"](https://www.anthropic.com/research/deprecation-commitments) | ["preserving the weights of all publicly released models"](https://www.anthropic.com/research/deprecation-commitments) | Cannot be seen from outside. |
| Two limits for the military | ["Mass domestic surveillance"](https://www.anthropic.com/news/statement-department-of-war) | ["we cannot in good conscience accede to their request"](https://www.anthropic.com/news/statement-department-of-war) | No paper on a later change found; autumn 2026 not settled. |
| No donated money for elections | ["cannot be used to influence the election of any candidate"](https://www.anthropic.com/news/donation-public-first-action) | ["cannot be used to influence the election of any candidate"](https://www.anthropic.com/news/donation-public-first-action) | The company says that this money can’t be used to influence elections. |
| Pay for higher power prices | ["will cover electricity price increases that consumers face from our data centers"](https://www.anthropic.com/news/covering-electricity-price-increases) | ["will cover electricity price increases that consumers face from our data centers"](https://www.anthropic.com/news/covering-electricity-price-increases) | The company’s page says that it is "paying for 100% of the grid upgrades needed". No accounts seen. |

On the donated money: Anthropic announced $20 million for Public First Action on Feb. 12, 2026, and another $20 million on July 21. It says that its money can't be used to influence elections.

## Seoul

In May 2024 Anthropic was one of the companies that agreed to the Frontier AI Safety Commitments in Seoul. One sentence of them:

> "In the extreme, organisations commit not to develop or deploy a model or system at all, if mitigations cannot be applied to keep risks below the thresholds." ([Frontier AI Safety Commitments, point IV](https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/frontier-ai-safety-commitments-ai-seoul-summit-2024))

The company still has the pledge on [its page of commitments](https://www.anthropic.com/transparency/voluntary-commitments), as a related commitment under its safety policy and its compliance framework. Versions 2.0 to 2.2 of its safety policy said that the policy helps to satisfy it. That sentence isn't in version 3.0 or later. **I think that the pledge and "we cannot commit to following them unilaterally" are hard to square. That is my reading, and I haven't found anybody else who says so.** The company sets its own thresholds and can say that it keeps the pledge. So it counts as open here, not as changed.

## What speaks against a big reading

1. **The pause always had a way out, and since 2024 a wide one.** Version 2.0 put it in a footnote. It applied if "another actor in the frontier AI ecosystem will pass, or be on track to imminently pass, a Capability Threshold without implementing measures equivalent to the Required Safeguards". Then: "In such a scenario, because the incremental increase in risk attributable to us would be small, we might decide to lower the Required Safeguards." ([footnote 18](https://assets.claude.com/616dee633636e5bd309cb73aed8622e80fe47839.pdf); it stood until version 2.2.) Two researchers at GovAI wrote: "This meant that all of its commitments were conditional in principle." The first version had one for "a situation of extreme emergency".
2. **It did hold back in 2026.** Amodei wrote: "we recently paused the general release of new frontier models (pushing back some model launches) until we can improve our misuse classifiers". And: "We therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment." ([Dario Amodei, CEO, Nov. 30, 2026](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)) Smaller work went on: "We have not paused smaller-scale internal R&D".
3. **It is free to pause, and says that it would think hard about it.** "we remain free to take measures such as pausing the development of our AI systems in any circumstances in which we deem them appropriate" ([Page of updates, April 2, 2026](https://www.anthropic.com/responsible-scaling-policy)) "we would strongly consider pausing development and/or deployment to improve the safety profiles of our models even in cases not covered below" ([Safety policy, version 3.4, Appendix A](https://assets.claude.com/0bacdc8440ea96e62a8766d99ebe1d4eea6d5f3a.pdf)) Freedom to pause isn't a duty to pause.
4. **A duty to delay is left.** Appendix A of the new policy has two cases: when Anthropic is clearly ahead, and when all its competitors can show that they are safe. [There is a page on them](https://github.com/kevinnbass/anthropic-prospectus-record/tree/main/figures/anthropics_own_line_for_ai_that_builds_ai).
5. **It rewrote the policy openly.** It named 7 of the 14 changes itself, and it keeps the old versions of the policy [on its site](https://www.anthropic.com/responsible-scaling-policy).
6. **It never said that its policy can't change.** "This document will be periodically updated as we learn more" ([Safety policy, version 1.0, page 3](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf)) For its rules on money and procedure it said: "These commitments apply at all ASLs but might be modified or strengthened in the future" ([Safety policy, version 1.0, page 9](https://assets.claude.com/1adf000c8f675958c2ee23805d91aaade1cd4613.pdf))
7. **It gives a reason.** "If one AI developer paused development to implement safety measures while others moved forward training and deploying AI systems without strong mitigations, that could result in a world that is less safe" ([Safety policy, version 3.0, page 3](https://anthropic.com/responsible-scaling-policy/rsp-v3-0)) Its post speaks of "requirements at the higher RSP levels that are very hard to meet unilaterally".
8. **Two outside researchers came around.** They work at GovAI, whose blog posts speak for their authors and not for the institute. They wrote: "Our initial reaction to the update was rather negative. We were particularly concerned about the pause commitment being dropped." After a closer look their view "became more positive", and: "On balance, we think it’s better to be honest about constraints than to keep commitments that won’t be followed in practice." ([Two researchers at GovAI, on version 3.0](https://www.governance.ai/analysis/anthropics-rsp-v3-0-how-it-works-whats-changed-and-some-reflections))
9. **More still stand than were changed,** and some of them cost something: no ads in Claude, no training on the data of business customers.
10. **Some of the 6 live on elsewhere.** "Our Frontier Compliance Framework assesses cyber offense, chemical, biological, radiological, and nuclear threats" ([Page on its commitments](https://www.anthropic.com/transparency/voluntary-commitments)) "Regular adversarial exercises validate our detection capabilities and drive improvements." ([Frontier Safety Roadmap](https://www.anthropic.com/responsible-scaling-policy/roadmap)) I didn't open the framework for the law itself.
11. **Not all 36 weigh the same.** A rule on what customers may do with Claude, such as the ones on political campaigns, isn't a promise on the safety of AI. Both kinds are counted, because both say what the company will allow.

## Who told part of it

- [TIME](https://time.com/7380854/exclusive-anthropic-drops-flagship-safety-pledge/) reported on February 24, 2026 that Anthropic dropped the central pledge of its safety policy.
- The employee who led the rewrite wrote in [a signed post](https://www.lesswrong.com/posts/HzKuzrKfaDJvQqmjh/responsible-scaling-policy-v3) on the same day: "The move away from implied unilateral commitments to “pause AI development/deployment as needed to keep risks low” is the biggest change of RSP v3".
- Two researchers at GovAI noted the nuclear and radiological change on March 5, 2026: "Radiological and nuclear risks have been removed" ([Two researchers at GovAI, March 5, 2026](https://www.governance.ai/analysis/anthropics-rsp-v3-0-how-it-works-whats-changed-and-some-reflections)) They wrote that the new policy gives no explanation for it.
- A freelance journalist wrote in May 2025 about [the promise to define the next danger level early](https://www.lesswrong.com/posts/HE2WXbftEebdBLR9u/anthropic-is-quietly-backpedalling-on-its-safety-commitments), and that the page of past versions didn't plainly name its end, though a PDF linked there did.

New here is the count: 36 promises in one list, with what became of each. Others had already noted the nuclear and radiological change and the one on the next danger level.

## The tables

- [All 36 promises](tables/the_36_promises.tsv), with words, days and addresses, then and since
- [The 14 changes by day](tables/the_14_changes.tsv)
- [The two sentences on the card](tables/the_two_sentences.tsv)
- [What else the papers say](tables/what_else_the_papers_say.tsv)
- [The word search](tables/the_word_search.tsv)

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved papers, `--papers FOLDER` finds every quotation in its paper and counts the words of the search again. It can't judge whether a promise is in the right group: for that, read the two quotations side by side. [Addresses and file hashes](sources.tsv).
