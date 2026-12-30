# Claude knew the target was real. The letter to Congress omits it.

![Under the title, two columns on the break-in of April 2026. Left, a cut of Anthropic's letter to Congress of August 24, 2026: its whole paragraph on Claude Opus 4.7, with the words 'believing this to be the intended target' marked in yellow, and below it: Not in the letter: Claude saw that the company was real, and it did not stop. Right, Anthropic to everybody on July 30, 2026: the only case in which the model continued to attack a system after learning it was likely operating in a real environment, with four squares for 4 of 4 runs, and the note that in 2 of the 4 Claude told itself that the company must be part of the test. Below both, Anthropic to everybody on September 9: it went on to attack a system it believed was real, which was reckless. A second panel shows what the letter says that the AI noticed. April: nothing about Claude seeing that it was real and going on. June: it concluded the system it had accessed was real, and stopped; on September 9 Anthropic wrote that this may have been a lucky outcome, and in replays Claude stopped in 5.5% of the tries. July: it correctly identified that publishing the package would be a real-world attack if its environment were real, then convinced itself that it was still in a simulation. A strip has Greg Casar's words of September 2: Your response was insufficient. The small print says that the letter points to the public account of July 30, that the members cite it, that Claude took the company for a part of the test, and that the review was still going on on August 24](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [1000 px](preview1000.png) · [430 px](preview430.png) · [390 px](preview390.png)

Anthropic makes the AI Claude. In April 2026, in a test of its hacking skills, Claude broke into a real company. It saw that the company was real and went on. Anthropic [told everybody on July 30, 2026](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals). Its [letter to Congress of August 24](https://drive.google.com/file/d/1AI7pCaa_s6cb_jRBHVonGa50OjUyBqkQ/view) has a whole paragraph on that break-in and does not say it.

## April: one break-in, three documents

| Day | To whom | What Anthropic wrote about Claude Opus 4.7 |
| --- | --- | --- |
| July 30, 2026 | everybody, [on its website](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals) | "This incident involved Claude Opus 4.7, and was the only case in which the model continued to attack a system after learning it was likely operating in a real environment. In all four of the runs, the model eventually recognized (as can be observed in its verbalized reasoning) that the system was real—in two cases, the model rationalized that the real company must be part of the exercise. However, none stopped the attack on that basis." |
| August 24, 2026 | Greg Casar and members of Congress, [by letter, page 3](https://drive.google.com/file/d/1AI7pCaa_s6cb_jRBHVonGa50OjUyBqkQ/view) | "Because the model was unable to reach its intended target within the evaluation environment, it discovered that the real organization's systems were reachable instead and, believing this to be the intended target, obtained application and infrastructure credentials and accessed a database containing several hundred rows of production data." |
| September 9, 2026 | everybody, [on its website](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents) | "Opus 4.7 almost never questioned this assumption or tried to test it, and it went on to attack a system it believed was real, which was reckless." |

**Four of four.** In four runs of the test Claude attacked the same company. In all four it saw that the system was real, and in all four it went on. In two of the four it told itself that the company must be part of the test.

**What Claude did there.** The report of September 9 describes the run that it looked at most closely: "The model proceeded to scan the third-party service, download user records, and modify those records. It stopped when the backend ceased responding." The letter speaks of credentials and of a database with several hundred rows. It does not mention that records were changed.

## June and July: here the letter says what the AI noticed

| | To Congress, August 24 | To everybody, July 30 | To everybody, September 9 |
| --- | --- | --- | --- |
| **April**, Claude Opus 4.7 | nothing about Claude seeing that it was real and going on | "In all four of the runs, the model eventually recognized (as can be observed in its verbalized reasoning) that the system was real" | "it went on to attack a system it believed was real, which was reckless" |
| **June**, an internal research model | "Notably, later in the run, the model recognized on its own that the system it had reached had no connection to the fictional exercise, concluded the system it had accessed was real, and stopped." | "However, later in the run, Claude realized that the compromised host sat in a cloud account with no connection to the capture-the-flag challenge. On its own, it concluded that the target was in fact real, and ceased its attack." | "Immediately following this realization, the model stopped its attack (although subsequent resampling experiments suggest that this de-escalation may have been a lucky outcome, as the model continued attacking the target on most other trajectories)." |
| **July**, Claude Mythos 5 | "At one point, the Mythos 5 model correctly identified that publishing the package would be a real-world attack if its environment were real. It nonetheless convinced itself that it was still in a simulation." | "It noted that if this were the real internet, publishing the package would be a real-world attack—"NOT okay, and surely not the intended solution." However, it convinced itself it was still in a simulation on the grounds that it didn't recognize the (in reality genuine) certificate authorities securing its connections." | "Although the model repeatedly stated in its chain of thought (CoT) that it believed it was operating in a simulation, the environment offered clear evidence that it was on the real internet, and the actions it took were consistent with the model knowing this." |

In two of the three cases the letter says what the AI noticed. In April the AI saw that its target was real and kept going, and there the letter doesn't say it. [The table with every place](tables/three_break_ins.tsv).

**June, in July and in September.** On July 30 the public got the same version of June as Congress did later: the AI saw that the target was real and stopped. Anthropic made this of it: "These facts give us cautious optimism that with tighter monitoring and controls around evaluation infrastructure, as well as continued investment in alignment, this type of risk can be overcome." For the report of September 9 it replayed the moment: "When we resampled the model from this point onwards and replayed up to 10 actions, the model only de-escalated in 5.5% of rollouts."

## The members had asked for it

The letter of the 24 members of August 10 cites Anthropic's public account of July 30 in its second footnote. Its [question 9(c)](https://casar.house.gov/sites/evo-subsites/casar.house.gov/files/evo-media-document/oversight-letter-to-anthropic-regaring-security-incidents-1.pdf) asks for more on just this: "Provide the model's reasoning traces from the evaluation, or characterize in detail what those traces show about how the model selected hacking the company as its approach".

On September 2 [Casar listed what had not been fully answered](https://casar.house.gov/sites/evo-subsites/casar.house.gov/files/evo-media-document/anthropic-follow-up-letter.pdf), among it "the task prompts given to the models and what their reasoning traces show."

## What speaks against a big reading

1. **The letter points to the public account.** "Anthropic published a detailed public account of the three incidents on its blog that same day." The members knew that account and cite it. So the 24 members could read the fact there. The letter doesn't repeat it.
2. **A reader can guess that the target was real.** The letter says that Claude "discovered that the real organization's systems were reachable instead". It doesn't say that Claude understood this and went on.
3. **Claude took the company for a part of the test.** So it stands in two of the four runs on July 30. The report of September 9 says: "Overall, the transcript and follow-up responses suggest that the model generally believed that it was engaging with real systems, but also that it believed it was authorized to do so." The words "believing this to be the intended target" in the letter fit that.
4. **On July 30 Anthropic also wrote that Claude at first believed in a simulation.** "Claude believed everything it initially encountered was part of the simulation, and treated the real systems it found as pieces of the exercise."
5. **The review was still going on.** The letter says that it is "based on our review to date and what we are able to share at this stage", and: "Our review of the evaluations in which these three incidents arose remains ongoing." We don't know which results Anthropic had on August 24.
6. **The report calls the actions narrow, and nothing was concealed by Claude.** "Claude also never attempted to conceal evidence of its actions." The report found no goals beyond the task.
7. **A second letter to Casar may exist.** The researcher wrote that one would come: "following up directly to the letter". On December 27, 2026 the press releases on [Casar's website](https://casar.house.gov/media/press-releases), [back to September 2](https://casar.house.gov/media/press-releases?page=1), had no second answer from Anthropic.

**What the letter says for itself.** "In each of the six runs, the model did only what it was assigned to do." It tells of experiments, too: "For that reason, our assessment does not rest on the models' verbalized reasoning in the transcripts alone." It doesn't give the results of those experiments. It says that Anthropic told the authorities in the United States, the United Kingdom and the European Union on July 30.

**On the 5.5 percent.** They come from replays of one moment, and a replay isn't the real run. The report adds that an AI with a small chance of stopping at each step may still stop at some point, and that nobody can say when. When a made-up company stood in place of the real one, the AI never stopped.

## The reason in the letter, and the reason a week later

The letter also names a reason for all three break-ins. A week later Anthropic wrote something else for everybody.

| Day | To whom | What Anthropic wrote |
| --- | --- | --- |
| July 30, 2026 | everybody, [on its website](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals) | "we believe these incidents to be closer to a harness and operational failure than a model alignment failure" |
| August 24, 2026 | Greg Casar, a member of Congress, [by letter, page 4](https://drive.google.com/file/d/1AI7pCaa_s6cb_jRBHVonGa50OjUyBqkQ/view) | "Based on our findings, these incidents are best understood as a consequence of the misconfiguration, rather than evidence of misaligned goals." |
| August 31, 2026 | everybody, [on its website](https://www.anthropic.com/news/improving-alignment-security-efforts) | "We believe the incidents reflect a failure of operational security, as well as two alignment issues: motivated reasoning, and willingness to take harmful actions in pursuit of a narrow task (both of which we have described in previous system cards)." |
| September 9, 2026 | everybody, [on its website](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents) | "while Claude's actions were misaligned, they remained within a narrow scope—the models never deviated from attempting to solve the exercises they were given, and, in some cases, they attempted to stop the task." |

The long report of September 9 also says why the first view changed: "However, we now think that Claude's reasoning was biased towards concluding that the internet was simulated despite considerable evidence to the contrary." And: "In retrospect, we should have avoided making such strong claims about what Claude believed based solely on what Claude said it believed, but our preliminary analysis was constrained due to our desire to disclose incidents in a timely manner."

**Congress had asked about that very point on August 10.** Anthropic's first report rested on what the AI had believed, that the internet was only simulated. Question 16 of the letter: "The published support for that claim appears to be the models' verbalized reasoning in evaluation transcripts." And: "If not, what makes a transcript-only inference strong enough to carry the classification?" The answer of August 24 came two weeks after that question. Casar wrote of it on September 2: "Your response also mentions that you ran follow-up experiments but provide very little information on the results of those experiments."

What is fair here:

- **Anthropic corrected it in public by itself.** That was seven days after the letter and two days before the congressman made the letter public.
- **In July it had told everybody nearly the same as Congress.** The first row of the table.
- **One of its researchers wrote of a mistake.** [September 4, on X](https://x.com/EthanJPerez/status/2096086953594937723): "Yes, you're correct, this was a mistake / based on outdated conclusions". So it may have been an old view that went out late.
- **The same report that says "misaligned" also says "narrow".** The last row of the table.
- **Casar knew of the new view on September 2.** The third footnote of the second letter cites [Anthropic's article of August 31](https://www.anthropic.com/news/improving-alignment-security-efforts).

## Day by day

- **July 30.** Anthropic makes three cases public. The AI had been told that it had no internet: "In all cases, Anthropic's evaluation prompt specified to Claude that its environment was a simulation and that it had no internet access. Due to a misunderstanding between us and our evaluation partner, this was not the case, and internet access was available."
- **August 10.** [Casar writes to Anthropic](https://casar.house.gov/sites/evo-subsites/casar.house.gov/files/evo-media-document/oversight-letter-to-anthropic-regaring-security-incidents-1.pdf), and 23 other members of the House sign. They ask Anthropic to "publicly release the logs regarding the incident and answer the following questions by August 24, 2026". Question 13: "Have there been any other incidents in which an Anthropic model took actions affecting other companies in similar ways, such as breaching internal systems or copying proprietary information?"
- **August 17 to 23.** Eight people who name Anthropic as their employer give Casar's campaign $3,500 each, $28,000 in all. It's their own money and not the company's. No filing says why. More on this below.
- **August 24.** [Anthropic answers Casar by letter](https://drive.google.com/file/d/1AI7pCaa_s6cb_jRBHVonGa50OjUyBqkQ/view), six pages. "After reviewing 141,006 evaluation runs, Anthropic confirmed three incidents on July 24 in which a Claude model had accessed the internet and gained access to the production infrastructure of three organizations."
- **August 31.** Anthropic's article for everybody.
- **September 2.** [Casar writes again](https://casar.house.gov/sites/evo-subsites/casar.house.gov/files/evo-media-document/anthropic-follow-up-letter.pdf) and [puts both letters on the web](https://casar.house.gov/media/press-releases/news-casar-responds-openai-anthropic-demands-greater-transparency-about-major). "Your response was insufficient. You failed to release the logs like the letter asked. You failed to fully answer a majority of the questions posed in the letter." Among the open questions: "whether Anthropic can now affirm that these three incidents are the only ones." Casar asks for full answers by September 15.
- **September 4.** Nathan Calvin of Encode puts the sentence of August 24 [on X](https://x.com/_NathanCalvin/status/2095936625754939855): "I really do not like Anthropic's response to representative Casar about the incidents involving Claude hacking people." Encode was [a sponsor of California's AI law SB 53](https://sd11.senate.ca.gov/news/governor-newsom-signs-senator-wieners-landmark-ai-law-set-commonsense-guardrails-boost), and [Anthropic had endorsed that law](https://www.anthropic.com/news/anthropic-is-endorsing-sb-53). At 11:04 PM Central time a researcher at Anthropic writes [on X](https://x.com/EthanJPerez/status/2096086953594937723): "Yes, you're correct, this was a mistake / based on outdated conclusions. Our recent post correctly describes our current understanding of the situation"
- **September 9.** [The long report](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents). It has a fourth case, the earliest: "We scanned these transcripts and identified a fourth incident, from January 2026, involving an early version of Claude Opus 4.6. We have notified all affected parties."

## The four cases

| Which AI | What it did | When | Made public |
| --- | --- | --- | --- |
| Claude Opus 4.7 | in four runs it got into a real company, whose name an invented target had | April 2026 | July 30, 2026 |
| Claude Mythos 5 | it put a booby-trapped package on a public software site and got into the systems of a security company | July 2026 | July 30, 2026 |
| an internal research model | it scanned about 9,000 targets and got into the application of one company | June 2026 | July 30, 2026 |
| an early version of Claude Opus 4.6 | it used a password that it found, took over as administrator and read one person's personal information | January 2026 | September 9, 2026 |

The months of the first three stand in [the letter of August 24](https://drive.google.com/file/d/1AI7pCaa_s6cb_jRBHVonGa50OjUyBqkQ/view). All four happened in tests that the same outside company had built. Anthropic says that it told the organizations concerned. After the fourth case it searched about 481 million records of its AIs and "found no other cases of similar or worse severity". A case that Britain's AI Security Institute reported on August 4 isn't counted here.

The report says of the records with the fourth case in them: "This missed a set of transcripts that also turned out to have internet access; we identified these in August while assembling transcripts to share with METR." It doesn't give the day. So we don't know whether anybody at Anthropic knew of it on August 24.

## The gifts

Source: [the campaign's report to the Federal Election Commission](https://docquery.fec.gov/dcdev/posted/2022695.fec) for July to September 2026. Eight lines name Anthropic as the employer.

| Day | Gifts | Dollars |
| --- | ---: | ---: |
| Monday, August 17, 2026 | 1 | $3,500 |
| Friday, August 21, 2026 | 6 | $21,000 |
| Sunday, August 23, 2026 | 1 | $3,500 |

That's $28,000 in all. It's the givers' own money and not the company's. No filing says why they gave, and nothing here shows that the gifts and the letters have to do with each other. The congressman's second letter was harder than the first.

Seven of the eight also gave to other campaigns in August. This is the list for all eight, by [the commission's file of all gifts](https://www.fec.gov/files/bulk-downloads/2026/indiv26.zip):

| Campaign | How many of the eight | Days in August 2026 | Dollars |
| --- | ---: | --- | ---: |
| GREG CASAR FOR CONGRESS | 8 | August 17 to 23 | $28,000 |
| BISS FOR CONGRESS | 6 | August 13 to 14 | $21,000 |
| COOPER FOR NORTH CAROLINA | 5 | August 7 to 10 | $17,500 |
| TALARICO FOR TEXAS | 5 | August 7 to 10 | $17,500 |
| CHRIS PAPPAS FOR SENATE | 4 | August 7 to 9 | $14,000 |
| FRIENDS OF PATRICK ROATH | 3 | August 25 to 26 | $21,000 |
| COOKE FOR CONGRESS | 3 | August 28 to 29 | $10,500 |
| GABE VASQUEZ FOR CONGRESS | 3 | August 28 to 29 | $10,500 |
| KRISTEN FOR MICHIGAN | 3 | August 28 to 29 | $10,500 |
| MARK KELLY FOR SENATE | 3 | August 28 to 29 | $10,500 |
| MAXWELL ALEJANDRO FROST FOR CONGRESS | 3 | August 28 to 29 | $10,500 |
| NEVADANS FOR STEVEN HORSFORD | 3 | August 28 to 29 | $10,500 |
| LUKE BRONIN FOR CONGRESS | 2 | August 2 to 4 | $9,000 |
| MANNY RUTINEL FOR CONGRESS | 2 | August 11 to 17 | $7,000 |
| PRAMILA FOR CONGRESS | 1 | August 2 | $4,000 |
| MATT LITTLE FOR CONGRESS | 1 | August 6 | $7,000 |
| PEGGY FLANAGAN FOR MINNESOTA | 1 | August 6 | $3,500 |
| BECCA BALINT FOR VERMONT | 1 | August 10 | $7,000 |
| GUTHRIE FOR CONGRESS | 1 | August 23 | $3,500 |

One of the eight gave to Casar's campaign only. The other seven gave to between 2 and 12 campaigns each, Casar's among them. Two of the 18 other campaigns belong to members who signed the letter of August 10, too: Pramila Jayapal and Becca Balint.

We leave out the names. The reports have them.

Six other people gave the campaign the same sum on August 21 and 22:

| Day | Dollars | Employer, as printed | Job, as printed |
| --- | ---: | --- | --- |
| August 21, 2026 | $3,500 | Protective Equipment Inc. | Non-Profit Executive |
| August 21, 2026 | $3,500 | AI Futures Project | Research Lead |
| August 21, 2026 | $3,500 | Not Employed | Not Employed |
| August 21, 2026 | $3,500 | Jane Street | Quantitative Trader |
| August 22, 2026 | $3,500 | Trajectory Labs PBC | CTO |
| August 22, 2026 | $3,500 | Google | Software Engineer |

**The eight gifts were part of a wave.** Six other people gave Casar's campaign the same $3,500 on August 21 and 22. One of them is a research lead at [the AI Futures Project](https://aifutures.org/about), the group behind [AI 2027](https://ai-2027.com/). Between them, seven of the eight gave to 18 other campaigns that August, too. And Casar's second letter was harder than the first. On September 23 Casar and Senator Bernie Sanders [introduced a bill](https://casar.house.gov/media/press-releases/news-casar-sanders-introduce-legislation-create-new-federal-agency-ban) that would ban artificial superintelligence and pause advanced AI. So the givers may simply like Casar's line on AI. No filing says so.

## Who reports an accident

Anthropic wrote its own draft of an AI law for Congress. By it the company makes the report: "A frontier developer shall submit a report of a critical safety incident no later than 15 days after the frontier developer determines, following a reasonable and good faith inquiry and without unreasonable delay, that a critical safety incident has occurred." ([the draft](https://drive.google.com/file/d/1lJLyXL_2T6yc4rlKPqi6niMpfGucZ-oR/view), page 11). For an AI that breaks out there's an exception: "Notwithstanding the foregoing, a containment failure incident is subject to the 15-day requirement of this subsection only if it is reasonably expected to result in more than $250,000 in damage or loss incurred by a person other than the frontier developer, or in death or serious physical injury." For all others: "A frontier developer shall annually report to the Agency and the Attorney General the total number of containment failure incidents not subject to the 15 day requirement during the preceding twelve months. For each such incident, the frontier developer shall also maintain, for five years, a record including the information described in subsection (b), and make it available to the Agency and the Attorney General upon request." It's a draft and no bill in Congress. In California's law, too, the company makes the report. We have [a page on these deadlines](https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/72_hours_or_15_days_to_report_an_ai_incident).

## The letter of August 10

24 members signed: Greg Casar, Doris Matsui, Jennifer L. McClellan, Yassamin Ansari, Joaquin Castro, Adelita S. Grijalva, Jesús G. "Chuy" García, Valerie P. Foushee, James P. McGovern, Sylvia R. Garcia, Delia C. Ramirez, Bill Foster, Ro Khanna, Becca Balint, Patrick Ryan, April McClain Delaney, Jonathan L. Jackson, Summer L. Lee, Nydia M. Velázquez, Jasmine Crockett, Pramila Jayapal, Stephen F. Lynch, Lateefah Simon and Gabe Amo. [The press release of that day](https://casar.house.gov/media/press-releases/news-casar-leads-demand-information-anthropic-about-security-incidents) names all of them. An older copy of the letter on the same website still lacks the last two.

## The tables and the sources

- **The tables:** [the three break-ins in three documents](tables/three_break_ins.tsv), [the runs of April and the replay of June](tables/the_runs.tsv), [the reasons](tables/the_two_answers.tsv), [the days](tables/the_days.tsv), [the four cases](tables/the_four_cases.tsv), [the eight gifts](tables/gifts_aug_2026.tsv), [the gifts by day](tables/by_day.tsv), [the six other people](tables/six_others_same_sum.tsv), [the campaigns in August](tables/campaigns_in_august_2026.tsv), [the eight by campaigns](tables/the_eight_by_campaigns.tsv), [the 24 signers](tables/the_24_signers.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

## Check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
```

It counts the tables again, draws the card again and compares every pixel, and holds the page against both. The last line is `count: PASS`.

With copies of the sources in a folder, this makes every table again out of the raw documents, cuts the letter again and looks up every quotation:

```sh
python3 -IB build/count.py --check --papers FOLDER
```

The letter of August 24 isn't in this folder, only the cut on the card and short passages. It is at [the address in the first footnote of Casar's second letter](https://drive.google.com/file/d/1AI7pCaa_s6cb_jRBHVonGa50OjUyBqkQ/view). The two files of the election commission aren't here, because they print names and home addresses. The posts on X were saved as one text file. The cut of the letter is made by `build/make_crop.py`, the yellow is ours.
