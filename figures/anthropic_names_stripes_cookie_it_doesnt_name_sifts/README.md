# Anthropic names Stripe's cookie. It doesn't name Sift's.

![Three rows cut out of Anthropic's own cookie tables. In the column "First or Third Party" Stripe's cookie is marked "Stripe" and TikTok's "TikTok". Sift's cookie, __ssid, is marked "First". Below: the Claude app sends device details to s-cdn.anthropic.com, and the security certificate of that address is made out to "Sift Science, Inc."](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

**Anthropic, the company behind the AI Claude, lists 47 cookies that its websites use. For 35 of them the table names an outside company, such as Stripe, TikTok or Google. The other 12 are marked "First". One of those 12 is `__ssid`, the cookie of Sift, an outside company that looks for fraud.**

As of December 31, 2026, 10:03 UTC.

## The three rows

| Cookie | Purpose | Domain | First or Third Party | Lifespan |
| --- | --- | --- | --- | --- |
| `__stripe_mid` | Security | .anthropic.com, .claude.ai | **Stripe** | 1 year |
| `_ttclid` | Targeted Marketing | .anthropic.com, claude.ai | **TikTok** | 90 days |
| `__ssid` | Security | .anthropic.com, .claude.ai | **First** | 13 months |

From [Anthropic, "What Cookies Does Anthropic Use?"](https://privacy.claude.com/en/articles/10023541-what-cookies-does-anthropic-use). [All 47 rows](tables/the_47_cookies.tsv).

**Whose cookie `__ssid` is.** The script that the Claude app loads from s-cdn.anthropic.com carries the name `__ssid` in its code, and that address belongs to a server of Sift (next section). The privacy firm Kaamel, which tested the app, calls it "Sift’s __ssid ID cookie" ([October 30, 2026](https://www.kaamel.com/blog/en-claude-desktop-privacy-audit)).

## The address

The Claude app loads Sift's script from s-cdn.anthropic.com "at most launches", Kaamel writes. The script sends back details such as the language, the screen size, and whether the browser window is a private one.

Anybody can look up who stands behind the address. On December 31, 2026, at 10:05 UTC:

| What | Answer |
| --- | --- |
| The address is another name for | b-0.hexagon-cdn.com |
| Its security certificate is made out to | Sift Science, Inc., San Francisco, California |
| Issued by | DigiCert Inc |
| Valid | November 10, 2026 to March 6, 2027 |

A news site found the same company in the certificate of a request that a user had saved ([Sulat, December 31, 2026](https://news.sulat.com/2026/12/31/claude-chat-titles-sift/)).

## Where Anthropic names Sift, and where it doesn't

| Page of Anthropic | Sift named? | Its words |
| --- | :---: | --- |
| [Trust Center, list of subprocessors](https://trust.anthropic.com/subprocessors) | **yes** | "Fraud and abuse detection", for all products except Claude for Government |
| [Cookie table](https://privacy.claude.com/en/articles/10023541-what-cookies-does-anthropic-use) | no | `__ssid`, "Security", "First" |
| [Privacy Policy](https://www.anthropic.com/legal/privacy), effective December 10, 2026 | no | "service providers and business partners", for "preventing and investigating fraud" |
| [Cookie Policy](https://www.anthropic.com/legal/cookies), effective March 19, 2024 | no | "cookies to help us detect and prevent malicious activity or fraudulent usage" |

The list has 22 suppliers. [All 22 with their purpose](tables/the_22_suppliers.tsv). Five of them are there for fraud and abuse detection: Sift, Arkose Labs, Persona, Yoti and hCaptcha. At the top of the same page Anthropic writes: "We believe deeply in transparency and the need for secure practices in this rapidly evolving industry."

## The chat titles

On December 30, 2026 (U.S. time) the AI researcher David Bellamy [wrote on X](https://x.com/DavidRBellamy/status/2138458339247833340) that Sift had also been sent the titles of private conversations, some of them about health. A reporter for Sulat ran Sift's script on a test page with a made-up chat. It tried to send the title of the chat, its address and the account ID, and not the text of the message.

## What speaks against a big reading

1. **Anthropic published Sift's name.** It stands on a public list, and the privacy policy links to that list.
2. **"First" is also a technical word.** A first-party cookie is one that is set under the site's own name, and `__ssid` is set under .anthropic.com and .claude.ai. But Stripe's and TikTok's cookies are set there, too, and carry their makers' names.
3. **Sift's isn't the only outside cookie marked "First".** `ajs_anonymous_id` is a name out of [the program of Segment](https://www.twilio.com/docs/segment/connections/sources/catalog/libraries/website/javascript/identity), which belongs to Twilio, and the table marks it "First" as well. That looks more like a habit of the table than like a rule for Sift.
4. **Fraud checks are common.** The same certificate covers addresses of other companies, among them OpenTable, DigitalOcean and Hopper.
5. **Kaamel saw it differently.** It believed that the details went to a service of Anthropic first. The certificate speaks for Sift's own server.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), counts both tables again, holds the three rows of the card against the table and draws the card again. Success ends with `count: PASS`. [Addresses, times and file hashes](sources.tsv).
