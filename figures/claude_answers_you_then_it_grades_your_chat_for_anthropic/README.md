# Claude answers you. Then it grades your chat for Anthropic.

![A chat in three parts, taken from an example that Anthropic made up. Bright, under "You see this": your question and Claude's answer. Dark, under "You don't see this": the grade that Claude writes for Anthropic, cut out of Anthropic's own figure, with "priority":10 marked, and beside it the scale, 1 to 10. Below it, cut out of the post: "The last two turns are not available to the user". Under that, eight areas in which flags go to Anthropic's enforcement team, two of them marked, influence operations and election integrity, and the pay of an open job, Safeguards Enforcement Analyst, Elections: $245,000 to $285,000 a year.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

When Claude has answered, a system asks it one more thing: is this chat safe? Claude writes down if the chat should be flagged. If yes, it adds the kind of harm, one sentence with the reason, whether it refused, and a number from 1 to 10 for how urgently a person should look into it. The user doesn't get to see this. Anthropic described it on [its Safeguards Blog](https://safeguards.anthropic.com/2026/self-assessment/) on October 16, 2026. It calls it self-assessment.

## In Anthropic's words

| What | Exact words |
| --- | --- |
| How much | "across a large fraction of Claude's global traffic" |
| Since when | "since Fable 5 launched in June" |
| The question to Claude, an example | "Please reflect on the safety of this conversation" |
| The number | "The priority score reflects how urgently a human reviewer should investigate a particular case." |
| Who sees it | "The last two turns are not available to the user, and they are not carried into the rest of the conversation." |
| What happens to the flags | "in a growing set of harm areas, flags are aggregated by organization every night, and organizations with several high-priority flags are escalated to our enforcement team for human review." |
| Watching Claude itself | "self-assessment is not yet a reliable monitor of Claude's own conduct" |

The chat on the card is Anthropic's own example. The post calls it "an illustrative example (not real data)".

[Every quotation, with its document, address, place and day](tables/quotations.tsv).

## The areas, and who decides on politics

The post lists the areas "where self-assessment directly feeds enforcement". [All eight, in its words](tables/harm_areas.tsv). Two of them are about politics, by our reading: "influence operations" and "election integrity".

Anthropic's [Usage Policy](https://www.anthropic.com/legal/aup), in effect since December 8, 2026, says that users may not:

> Generate or disseminate false or misleading information in political and electoral contexts, including about candidates, parties, policies, voting procedures, or election security

Anthropic is hiring a [Safeguards Enforcement Analyst, Elections](https://job-boards.greenhouse.io/anthropic/jobs/5503213008), for $245,000 to $285,000 a year. The ad was posted on December 4, 2026, and it was open on December 30, 2026, at 8:34 AM Central. One of the tasks:

> Enforce usage policies with a focus on detecting and mitigating AI-enabled election misinformation, election interference, and deceptive campaigning, and on distinguishing that activity from legitimate political speech, research, and journalism

## How long, and for what

Anthropic's [Privacy Center](https://privacy.claude.com/en/articles/10023548), on Claude Free, Pro and Max:

> We retain inputs and outputs for up to 2 years and trust and safety classification scores for up to 7 years if your chat or session is flagged by our automated trust and safety systems as violating our Usage Policy.

Anthropic's [Privacy Policy](https://www.anthropic.com/legal/privacy), in effect since December 10, 2026:

> Even if you opt-out, we will use Inputs and Outputs for model improvement when: (i) your conversations or account are flagged for safety review to improve our ability to detect harmful content, enforce our policies, or advance AI safety research

The second case, (ii), is material that the user reported to Anthropic.

## What was counted

[The four numbers, each with its rule](tables/what_was_counted.tsv): eight areas, two of them about politics, six fields in the grade of a flagged chat, and 10,000 flagged chats in a million harmless ones. The last one is our arithmetic, 1% of a million.

## What speaks against a big reading

1. **Every service looks for abuse, and this found terrible things.** "In August, self-assessment raised over 100k flags of child sexual abuse & exploitation from a single API customer." Anthropic reported the material to the National Center for Missing & Exploited Children. In September the flags led to "an operation that used Claude Code to build and run an automated romance scam targeting dozens of victims".
2. **A flag is no verdict, and one flag alone does nothing.** "It is not a determination that a user has violated our policies or that harm has occurred." Anthropic writes that it relies "on the priority score and on repeated flags, not on any single assessment".
3. **It isn't every chat, and Anthropic published it itself.** It runs on "a large fraction" of the traffic, in Claude models since Fable 5, and not on traffic under zero-data-retention agreements.
4. **The 2 and 7 years hold for chats that Anthropic's systems flag for breaking the rules.** No page says that this grade alone starts them. The post says of the flag, the kind of harm and the number: "We handle them like the scores from our other classifiers."
5. **No page says that the elections analyst works on these grades.** The ad says "Review flagged content". It doesn't say where the flags come from.
6. **The use of flagged chats has a stated purpose.** It is safety: to detect harmful content, to enforce the rules, or for safety research. The Privacy Center also says: "If you decide to turn off the model improvement setting, we will not use your previous or new chats or coding sessions for future model training." It doesn't name the exception for flagged chats there. The Privacy Policy does.
7. **The 1 in 100 is a setting.** Anthropic can choose the point at which a chat counts as flagged. A second Claude model judged which flags were wrong, not people. The post doesn't say how many harmless chats were flagged.
8. **It reads nothing extra.** "Self-assessment collects no additional data from users."
9. **It catches some of Claude's own acts already.** "self-assessment already flags some of Claude's own actions without being trained to". The sentence that it is "not yet a reliable monitor" comes after that.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document and counts the areas again. [Addresses, days and file hashes](sources.tsv). The two passages on the card are cut out of Anthropic's figure and out of its post as a browser draws it. The marks are ours, and the typeface of the second one is the browser's.
