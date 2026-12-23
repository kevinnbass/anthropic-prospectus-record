# Anthropic's prospectus, read against the record

Anthropic, the company behind the AI model Claude, went public in November 2026. Before that it had to tell investors in writing how it sees its business, its risks and its numbers. This repository takes single statements out of that document and holds them against the sources they rest on. Each page has the passage word for word, the data, the arithmetic and what the page does not show.

## The document

- **The prospectus:** Anthropic, PBC, Form 424(b)(4), filed with the Securities and Exchange Commission on November 19, 2026: [the filing](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm). Page numbers here are the ones printed in it.
- **Its earlier versions:** six drafts from June 1 to October 9, 2026, the Form S-1 of October 26 and three amendments. [All eleven versions with their addresses](figures/anthropics_40_trillion_is_wages/tables/versions.tsv).

## The pages

![Two sentences of Anthropic's prospectus, on page 8 and on page 127, and a bar of all pay in America with a line at 64 percent](figures/anthropics_40_trillion_is_wages/CARD.png)

- [Anthropic told its investors that knowledge work is worth more than $40 trillion a year. Its prospectus says on page 127 that this is wages](figures/anthropics_40_trillion_is_wages/) · The two passages, how large the number is (64 percent of all that people on earth earn by working, by our own division), which occupations it takes to get to that share in the United States, and the eleven versions of the filing.

## The same document in other repositories

- [One share has 50.1% of the votes at Anthropic](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/who_holds_the_votes_at_anthropic_beside_the_shares) and [the table of stockholders beside it](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/anthropic_holders_votes_beside_shares)
- [Where a share goes that an employee pledges to charity](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/one_pledged_share_in_anthropics_filings)
- [What a former employee said about the votes, and what the prospectus says](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/what_coxon_said_of_the_vote_and_the_prospectus_on_class_e)
- [Anthropic's donation to a think tank whose head is its own trustee](https://github.com/kevinnbass/ai-safety-nonprofits-funding-record/tree/main/figures/anthropic_and_the_think_tank_its_trustee_runs)

## How to check it

```sh
sha256sum --check --quiet MANIFEST.sha256 && echo "every file listed matches"
```

Each page has a check of its own that needs only that folder.

Made by scripts and AI models, among them Claude, which is made by Anthropic. The licence is in [LICENSE.md](LICENSE.md).
