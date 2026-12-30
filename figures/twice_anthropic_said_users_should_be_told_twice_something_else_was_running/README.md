# Three times in 2026, Anthropic did something to users without telling them.

![A time line from July 2024 to December 2026 with eight dots, one for each statement. Two wide red bands lie under it. The first, Claude Code tagging some people’s requests, runs from March to July 1, 2026, and a dashed line shows the statement of June 11 inside it: You should have visibility into the safeguards we have in place, and why. The second, the desktop app checking people’s computers, runs from December 15 to 27, with the statement of December 18 inside it: triggering the safeguard invisibly was the wrong choice. Below, the eight statements as a list, with who brought each one up. At the foot, Anthropic's rule for its customers and what speaks against a big reading.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

**Three times in 2026 Anthropic, the company behind the AI Claude, did something to some of its users without telling them. From March to July 1 its coding tool put a tag into some people's requests. In June its new AI gave weaker answers to some requests. In December its desktop app collected details of some people's computers. On June 11 and on December 18 the company said that users should have been told about the weaker answers. Both times another of the three was going on.**

## June

Claude Fable 5 came out on June 9. It gave weaker answers to some requests about building AI models, and users weren't told when that happened. After an uproar the company wrote on X: "You should have visibility into the safeguards we have in place, and why. We're sorry for not getting the balance right." ([as Simon Willison prints it](https://simonwillison.net/2026/Jun/11/anthropic-walks-back-policy/))

In that week another program, Claude Code, was putting a marker into some requests. "The alterations are invisible to human users" ([The Next Web](https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users)) An Anthropic engineer called it "an experiment we launched in March" that was "meant to prevent account abuse from unauthorised resellers and protect against distillation". It was there "with no mention in the release notes". Outside developers took the program apart and wrote about it on [June 30](https://thereallo.dev/blog/claude-code-prompt-steganography). Its removal was merged on July 1.

## December

On December 18 a co-founder wrote about the June affair: "we launched a safeguard that weakened Claude’s responses without telling users when it affected their requests", and "triggering the safeguard invisibly was the wrong choice" ([Anthropic](https://www.anthropic.com/news/expanding-safeguards-ai-research)).

The company's help page on the check of people's computers says: "The test ran in Claude Desktop from December 15 to 27" ([Claude Help Center](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). So December 18 was its fourth day. The check "was initially discovered by users" ([CyberScoop](https://cyberscoop.com/anthropic-removes-system-fingerprinting-check-claude-apps-apology/)). The apology of December 29 speaks of "the lack of communication from us" ([on X](https://x.com/addyosmani/status/2137782466043654191)).

## All eight statements

| Day | Its words | Who said it | About | Who brought it up |
| --- | --- | --- | --- | --- |
| July 4, 2024 | [“we regret that some previous agreements were unclear on this point”](https://www.lesswrong.com/posts/EQJfdqSaMcJyR5k73/habryka-s-shortform-feed?commentId=ppZsFLzf8quBDwwRw) | a co-founder, in a comment | agreements that people who left weren’t allowed to talk about | outsiders: the head of an online forum |
| March 5, 2026 | [“I apologize for the tone of the post”](https://www.anthropic.com/news/where-stand-department-war) | the CEO, in a statement | an internal memo by the CEO | a leak: the memo was leaked to the press |
| April 22 | [“was a mistake that the logged-out landing page and docs were updated for this test”](https://simonwillison.net/2026/Apr/22/claude-code-confusion/) | the head of growth, on X, as a blog prints it | Claude Code gone from the page of the $20 plan | users: people who saw the page |
| April 23 | [“This was the wrong tradeoff.”](https://www.anthropic.com/engineering/april-23-postmortem) | the company, in a report | less thinking by default in Claude Code | users: users who complained |
| June 11 | [“We’re sorry for not getting the balance right.”](https://simonwillison.net/2026/Jun/11/anthropic-walks-back-policy/) | the company, on X, as a blog prints it | weaker answers for some AI research | users: readers of its own 319-page paper |
| about July 1 | [“an experiment we launched in March”](https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users) | an engineer, on X, as The Next Web prints it | a tag users couldn’t see, in some Claude Code requests | outsiders: developers who took the program apart |
| December 18 | [“triggering the safeguard invisibly was the wrong choice”](https://www.anthropic.com/news/expanding-safeguards-ai-research) | a co-founder, in a post | the weaker answers of June, again | Anthropic itself: in a post on new limits |
| December 29 | [“I want to say that we’re sorry.”](https://x.com/addyosmani/status/2137782466043654191) | a member of its technical staff, on X | the desktop app checking people’s computers | outsiders: developers who took the app apart |

3 by outsiders, 3 by users and readers, 1 by a leak and 1 by Anthropic itself. The statements are very different: some are apologies, some only explain. For the one of about July 1 I saw no word of regret in the parts that others print.

## Its rule for its customers

On October 8, 2026 Anthropic explained its new usage policy and named what stays allowed: "including tracking that people have agreed to (such as fraud monitoring)" ([Anthropic](https://www.anthropic.com/news/2026-usage-policy-update)). The [policy](https://www.anthropic.com/legal/aup) binds people who use Claude, not the company.

## What speaks against a big reading

1. **No paper shows that the people who made the two statements knew of the other thing.** They may have worked in other teams. The author of the December 29 apology wrote in a follow-up post, as [Gizmodo](https://gizmodo.com/anthropic-pulls-hidden-spyware-module-from-claude-desktop-after-backlash-2000857174) reports it, that they "had not been involved in the changes and had pushed to turn them off".
2. **The June limit was public.** Anthropic printed it on launch day in its own [319-page system card](https://fortune.com/2026/06/10/anthropic-accu-claude-fable-5-limits-capabilities-ai-researchers-developers/): "these safeguards will not be visible to the user" ([the first card, as Gizmodo prints it](https://gizmodo.com/anthropic-apologizes-for-one-of-the-guardrails-on-its-fable-5-model-and-will-change-it-2000770365)). Readers found it there. The card was changed on June 11.
3. **The marker touched few people.** It worked only for those who sent Claude Code through an address of their own, and it changed only for Chinese time zones and for listed addresses. The developer who took it apart wrote: "For most users, this path probably stays inactive." ([thereallo.dev](https://thereallo.dev/blog/claude-code-prompt-steganography)) And: "This is not a malicious feature, but it is a weird choice for a developer tool that asks for trust."
4. **It was meant to go.** The engineer wrote: "we've actually been meaning to take this down for a while" ([Agent Wars](https://agent-wars.com/insights/2026-07-02-claude-code-steganography-distillation-war)).
5. **Both had a reason.** The marker was aimed at resellers and at the copying of Claude, the check at "concerted efforts to create fake accounts in bulk and resell them".
6. **The device check was limited.** It reached "fewer than 10% of Free, Pro, Max and Ultra accounts using the app". "The test did not read your chats, documents, or anything you typed." It is off, and the data is being deleted.
7. **The privacy policy names such data in general words.** It lists "your device type, operating system information", and as a purpose: "To prevent and investigate fraud, abuse, and violations of our Usage Policy" ([privacy policy](https://www.anthropic.com/legal/privacy))
8. **On December 18 the company was open about something new.** The same post announced limits on AI research and promised: "Any blocks will be visible to the user".
9. **It gave its reason for June.** "Visible safeguards can be probed, so they have to be robust, which takes time to get right." ([as Simon Willison prints it](https://simonwillison.net/2026/Jun/11/anthropic-walks-back-policy/))
10. **Tracking a person and checking a device aren't the same,** and the rule for customers doesn't bind Anthropic.

## The tables

- [The eight statements](tables/the_eight_statements.tsv), with day, words, paper and address
- [The two overlaps](tables/the_two_overlaps.tsv), with the words for each first and last day
- [What else the papers say](tables/what_else_the_papers_say.tsv)

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved papers, `--papers FOLDER` finds every quotation in its paper. [Addresses and file hashes](sources.tsv).
