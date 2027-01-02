# Anthropic promised privacy while Claude sent out people's chat titles

**From June 2024 to December 2026 Claude on the web and Claude Desktop sent chat, project and artifact titles to Sift, a vendor that Anthropic uses to detect fake accounts and fraud. Anthropic says so on its help page, calls it unintentional and writes: "Sift doesn't need all this data, and we shouldn't have sent it." In the same months it published four statements on privacy and on how personal people's chats are. On September 8, 2025, 15 months after June 2024, it asked California to pass a bill on AI safety, for "a level playing field where disclosure is mandatory, not optional".**

![A bar from June 2024 to December 2026, the months in which Claude sent chat titles to Sift, with four dated quotations from Anthropic above it and a passage of its help page below it](CARD.png)

## What Anthropic wrote, and when

| Day | Words | Paper |
|---|---|---|
| 2024-06-21 | "One of the core constitutional principles that guides our AI model development is privacy" | Introducing Claude 3.5 Sonnet, section "Commitment to safety and privacy" |
| 2024-12-12 | "At Anthropic, we take the protection of our users' data very seriously" | Clio: Privacy-preserving insights into AI use |
| 2025-09-08 | "a level playing field where disclosure is mandatory, not optional" | Anthropic is endorsing SB 53 |
| 2026-02-04 | "the kinds of conversations you might have with a trusted advisor" | Claude is a space to think, the post on no ads in Claude |
| 2026-07-08 | "added clarity around when data may be shared with third parties" | Privacy Center, summary of the changes effective July 8, 2026 |

## What the help page says was sent

| What | From | To |
|---|---|---|
| Titles, Claude on the web and Claude Desktop, all plans | June 2024 | December 2026 |
| Titles, Claude Code on the web | January 2026 | May 2026 |
| Titles, Claude Code on Claude Desktop | January 2026 | December 2026 |
| Titles, Claude Duet on the web and in Claude Desktop | September 2026 | December 2026 |
| Location, in limited cases, where a user had given the mobile app location access | apps released from September 2025 | to July 2026 |

- On titles: in most cases they are short summaries that Claude makes, "but they can also quote prompts word-for-word".
- On addresses of pages: if somebody opened Claude from a link with a prompt already filled in, the address may have included that prompt. On Claude Console the addresses "may have included search text, usage filters, or the start of a prompt from a shared Playground link".
- On what comes next: "We're auditing the data we share with all other vendors".

![Two passages: Anthropic on a California AI bill, September 8, 2025, and Anthropic's help page as of January 1, 2027](CARD_2.png)

## What it means in plain words

Anthropic told people how seriously it takes their data while its app was sending a fraud company more than that company needed. By its own account it found out recently.

## What Anthropic says

- It was unintentional.
- "Full conversations were not shared."
- Sift has assured it that it doesn't use the title data to train its models, and is working with it to delete the data promptly.
- No titles were shared from the Claude API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry, Claude Code in the terminal, Claude Desktop in third-party mode, or Claude for Government.

## What speaks against a big reading

- **None of the four statements says that titles stay inside Anthropic.** The first is about how its models are developed, the second about its handling of data in general, the third about how personal some chats are, the fourth about a new privacy policy. The same summary says what Anthropic's commitments are: "We don't sell your data, Claude remains ad-free, and you can control whether your conversations are used to improve Anthropic's AI models." Nothing here says that it broke one of these.
- **Anthropic's privacy policy, in the version effective December 10, 2026, did say that service providers may receive personal data to prevent fraud.** Tom's Hardware reports that Sift is on Anthropic's list of suppliers.
- **Anthropic says that it doesn't sell people's data.** Nothing here says otherwise.
- **In the desktop app, the titles had stopped before the public knew.** Tom's Hardware reports that an update of Claude Desktop ended it in December 2026 or earlier, before the criticism of another test. Anthropic's help page of January 1, 2027, still said: "We're fixing the issue for all users".
- **The California bill, SB 53, is about catastrophic risks**, not about chat data.

More in `LIMITS.md`.

## Files and how to check

- `tables/statements.tsv`: day, words, paper, address. `tables/what_was_sent_and_when.tsv`: the dates of the help page.
- `sources/quotations.tsv`: each quotation inside its sentence. `sources.tsv`: the pages with their fingerprints.
- `python3 build/count.py --check` makes the tables again and stops on a change. `python3 build/draw.py` draws both cards (needs Pillow).
- Open an address and search the page for the quoted words.

## Sources

1. Claude Help Center, "Chat titles and location data erroneously shared with our fraud prevention provider", as of January 1, 2027: https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider
2. Anthropic, "Introducing Claude 3.5 Sonnet", June 21, 2024: https://www.anthropic.com/news/claude-3-5-sonnet
3. Anthropic, "Clio: Privacy-preserving insights into AI use", December 12, 2024: https://www.anthropic.com/research/clio
4. Anthropic, "Anthropic is endorsing SB 53", September 8, 2025: https://www.anthropic.com/news/anthropic-is-endorsing-sb-53
5. Anthropic, "Claude is a space to think", February 4, 2026: https://www.anthropic.com/news/claude-is-a-space-to-think
6. Anthropic Privacy Center, "Updates to our Privacy Policy": https://privacy.claude.com/en/articles/10301952-updates-to-our-privacy-policy
7. Anthropic, Privacy Policy, effective December 10, 2026, section 3: https://www.anthropic.com/legal/privacy
8. Tom's Hardware, December 31, 2026: https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers
