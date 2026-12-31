# Anthropic: experts are in effect asked to build what could replace them

![Two cut-outs of Anthropic's report with marked words, and between them five bars for 58 companies. The full text is in ALT.txt.](CARD.png)

**A second card, one point only:**

![Anthropic asked at 58 companies. AI took somebody's job at two](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

In November 2026 Anthropic published a report on how companies use AI at work. It tells of a paralegal whose bosses asked him how he gets such good letters out of AI. He refused at first, then agreed to share his method with the firm. He kept his job, and the report tells his story as the better way. About other companies, those that try to automate the work of experts, the same report says that the experts are in effect being asked to build the systems that could replace them.

## The paralegal

The report calls him Mark. "The interviews were done anonymously, both for the interviewees and their companies. Any names in the report are pseudonyms." (page 4)

He is called in (page 9):

> As a paralegal at his law firm, he was rarely called into a partner’s office and even more rarely ended up in an office with two of the firm’s equity partners. They wanted to “talk about his AI use,” a topic that filled him with dread.

> He had already realized that models’ continued improvement would mean “the beginning of the end for my work.” He worried, “Why would anyone want to employ someone like me?”

The meeting (page 13):

> Recall Mark, the paralegal who worried for his job after being called in to meet his bosses. The meeting was not the one he expected.

> Mark explained to us that at the meeting, the partners noted that his demand letters were better than others’ and asked him how he’d prompted AI so effectively.

His answer, as he remembered it (page 13):

> “That’s my secret sauce. I have my own workflow, my own process, and respectfully—please, do not take this the wrong way—I do not want to share with anyone.”

How it ended. The report asks for a better way than automation that breaks and small projects that go nowhere, and answers with him (page 18):

> What is the alternative? Can AI deployment avoid both brittle automation of low-value tasks and the bottleneck of hobbyist projects the organization can’t absorb?

> Mark, the paralegal, ultimately agreed to share his approach with the partners and the rest of his firm. He had effectively automated the most relaxed part of his job—firing off AI-written demand letters. But he gained a new responsibility: supporting his firm’s AI transition and enablement.

All of this is in [Anthropic, *Working with AI*, November 23, 2026](https://assets.claude.com/0cb09418f04d09baf72922e53a3f17383ef838c9.pdf).

## The experts

On page 12 the report writes about companies that try to automate the work of experts:

> Similar problems emerge in even the most ambitious automation attempts, those targeting knowledge work that requires deep expertise. Standing up effective workflows in these areas typically requires experts to design the agents’ prompts and evaluate their outputs. But this means experts are effectively being asked to build and maintain the very systems that could replace them.

These sentences are not about the paralegal. Two sentences later a worker speaks:

> Another employee put it even more bluntly: “If I’m open to this, I’m essentially building my own coffin.”

One company had an AI agent do part of a document review (page 10):

> The agent reads submissions against the company’s approval policies and passes a structured analysis to human reviewers. Deploying the agent led the company to cut the number of reviewers it expected to hire for the coming year by more than 90%.

The reviewers didn't like it (page 12):

> It intended to double the output of expert reviewers and reduce hiring by more than 90%. The human reviewers balked.

And then:

> The company considered offering gift cards to get reviewers to comply.

## The 58 companies

For the report "we conducted 66 interviews with 58 of Anthropic’s enterprise customers" (page 2). What people there said:

| Companies of 58 | What people there said | Page |
| ---: | --- | ---: |
| two-thirds | reported less hiring due to AI | 9 |
| 10 | reported hiring more due to AI | 9 |
| 9 | cut outside contractors | 10 |
| 5 | pushed out staff who would not use AI | 9 |
| 2 | saw AI wipe out a position and cost someone the job | 9 |

One company can be in more than one row, so the rows can't be added up. The report gives the two-thirds in words only. These five are not all of its numbers. Three more:

- "A third of these hiring declines were due to companies actively shrinking functions through attrition without backfilling the roles." (page 9)
- "A finance company downsized well over 100 offshore data and developer contractors." (page 10)
- "Overall, the six startups that gave us an estimate said they would need, on average, four times as many employees without AI." (page 11)

## The business with demand letters

A demand letter is what the paralegal wrote with AI. EvenUp, a customer of Anthropic, sells software that drafts such documents for injury lawyers. "Claude models do the reading, extraction, and reasoning." Anthropic writes on [its page about EvenUp](https://claude.com/customers/evenup):

> Drafting that once took 8 to 15 hours of skilled work now returns as finished drafts in about 30 minutes, a 99% decrease.

> Paralegals at an Ohio-based firm built medical chronologies and totaled bills by hand, taking 8 to 15 hours for each case.

> The California firm that ran all of its demand writing through one person adopted EvenUp and cleared its 45-day backlog. Demands that took a month now take about ten minutes, and attorney review moves 75% faster.

> Every draft still ends with a person: an attorney reads, checks, and signs it.

The headline of that page has another number: "EvenUp cuts document drafting from 15 hours to 15 minutes with Claude". Nothing says that the paralegal's firm uses EvenUp, and the page doesn't say what the one person in California does now.

## What investors read

Anthropic's [prospectus of November 18, 2026, the document for people who buy its shares](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), five days before the report, says of Claude and other such systems (printed page 10):

> They quickly complete substantive tasks that might otherwise occupy a skilled professional for several hours, a full day, or longer.

Among the risks it names lost jobs, and it says that Anthropic may do something about them (printed page 74):

> to the extent the rate of job displacement rapidly increases due to the adoption of AI or for related reasons, whether actual or perceived, governments or other regulatory authorities may intervene to slow the rate of adoption of AI, restrict its use, or take other actions that increase the cost of developing, deploying, or commercializing AI systems. Even in the absence of any legal or regulatory requirements, we may from time to time voluntarily elect to take actions intended to ameliorate the impact of such displacement. Any such actions would represent additional costs and expenditures for which we may not receive a corresponding commercial benefit, and there can be no assurance that any such actions would be effective in reducing displacement-related harms or in mitigating the associated reputational, regulatory, or political risks.

## What speaks against a big reading

1. **He was not fired.** He got a new task. That he kept his job is my conclusion from the new task, the report doesn't write those words. It says nothing on his pay.
2. **The sentence on experts is not about him, and the report tells his story as the better way.** The sentence is in the chapter on automation from the top. He is in the next chapter, which begins: "For many companies, the problems of layoffs or the AI panopticon haven’t really arrived."
3. **Few positions were cut.** Only two of the 58 companies saw AI wipe out a position and cost somebody the job, and ten hired more because of AI. "Across our interviews, we saw very few examples of domestic layoffs that were driven by AI automation." (page 2) "Domestic" means in the US. Contractors abroad were cut, too.
4. **The 58 are no sample.** "They were selected for this study because of their range across industry, size, and AI usage, though they are not a random or systematically representative sample." (page 4)
5. **Nobody counted jobs.** The report has what people said in interviews.
6. **It may not have been Claude.** "They’re all Anthropic customers, but many also use other AI tools." (page 4)
7. **Most uses don't cut costs.** "Interviewees report that most uses of AI add value by increasing their output, rather than by cutting costs." (page 2)
8. **An attorney signs every draft at EvenUp's customers,** and a paralegal at an Ohio firm is glad of it: "At first, I was hesitant to give up control, but with the way our firm is growing, I just don’t have the time I used to. EvenUp has been a huge stress relief."
9. **The report sees a good way out, too.** Mark's story opens the chapter on it (page 18). "Another benefit of role broadening is that even as some parts of a job are automated, experts have less reason to fear job loss." (page 19) "Redeployments like these can keep automation from leading to layoffs." (page 22) An engineer who first feared for her job came round: "She eventually accepted that “the entire job has switched right from writing code to making decisions.”" (page 20) "Our interviews suggest a path that could benefit both employees and employers." It adds: "None of this is a guarantee against AI-induced job loss, and it will not replace a strong policy response in the event of substantial technological disruption." (page 25)
10. **Anthropic published all of this itself,** and its prospectus names lost jobs as a risk.
11. **Nothing says that the worker with the coffin lost the job,** or that the reviewers were asked to build the AI that checks documents first.

## The tables

- [The 58 companies](tables/the_58_companies.tsv)
- [The sentences](tables/the_sentences.tsv)

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation and count in its document. [Addresses and file hashes](sources.tsv). The two cut-outs are from pages 12 and 13 of the report. The yellow on them is mine.
