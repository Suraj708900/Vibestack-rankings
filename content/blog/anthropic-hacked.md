title: Anthropic Hacked? What Cathedral's AI Agents Reached in Under 12 Hours
keyword: anthropic hacked
secondary: anthropic breach, anthropic security breach, anthropic breach today, cathedral ai, cathedral ai startup, cathedral ai doge, anthropic hacked in 12 hours, ai agents hacking, third-party software security
intent: news
cluster: News
pillar: /blog/claude-georgia-voter-data.html
description: Was Anthropic hacked? Security startup Cathedral says its AI agents found paths into Anthropic's sales, HR and IT systems through third-party software in under 12 hours. What was reached, what was not, Anthropic's response and lessons for builders.
category: ai-apis
cover: us-iar-afB0QQw
cover_alt: Green computer code streaming down a dark screen
cover_credit: Photo by Markus Spiske on Unsplash
cover_source: https://unsplash.com/photos/matrix-movie-still-iar-afB0QQw?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Anthropic Hacked? What Cathedral's AI Agents Reached
seo_description: Anthropic hacked? Cathedral's AI agents reached some Anthropic sales, HR and IT systems via third-party software in 12 hours. What was exposed and what was not.
schema_type: NewsArticle
date: 2026-10-27
published_at: 2026-10-27T12:20:00+05:30
author: Suraj Kumar
---
**Was Anthropic hacked?** In part, yes, though not in the way the headlines suggest. On Monday, 26 October 2026, [The Washington Post](https://www.washingtonpost.com/technology/2026/10/26/researchers-cybersecurity-start-up-cathedral-got-inside-anthropic/) reported that researchers at **Cathedral**, a cybersecurity startup founded by former DOGE staffers, used AI agents to find paths into Anthropic's internal business systems in under 12 hours. The way in was third-party sales and administrative software, not Claude. Anthropic confirmed the researchers reached "a limited set" of sales, HR and IT systems, but says Claude conversations, source code and model weights were not accessed, according to [Decrypt](https://decrypt.co/381860/ai-agents-hack-anthropic-business-systems-12-hours) and [India Today](https://www.indiatoday.in/technology/news/story/ai-startup-hacks-anthropic-in-12-hours-gains-access-to-employee-details-and-internal-messages-3025452-2026-10-26).

This was a security test under Anthropic's programme for outside researchers, not a criminal attack, and the two companies disagree on how serious it was.

## What happened

According to the Post's account of a draft Cathedral report, as summarised by Decrypt, India Today and [Gizmodo](https://gizmodo.com/former-doge-staffers-new-startup-claims-it-hacked-anthropic-2000830560):

- Cathedral tested Anthropic through a programme that works like a **bug bounty**, where outside experts are rewarded for reporting flaws.
- Its AI agents found weaknesses in **third-party business software** that Anthropic uses for administrative and sales work. Many other companies use the same software. The vendors have not been named.
- Within **less than 12 hours** of running, the agents found routes to meeting transcripts, salary and job-offer details, and Slack messages discussing Anthropic's advanced models, the draft report says.
- Gizmodo reports that, according to Anthropic, the researchers had earlier spent several days trying and failing to breach Anthropic's own software directly.

## What was reached, and what was not

| | What the sources say |
|---|---|
| Reached | A "limited set" of sales, HR and IT systems with customer and partner business contact details and basic user account records (Anthropic, via Decrypt and India Today) |
| Cathedral's claim | Paths to meeting transcripts, salary and job-offer details, and Slack messages about advanced models (draft report, via the Post) |
| Not reached | Customer conversations with Claude, Claude's responses, source code, model weights (Anthropic) |
| Entry point | Unnamed third-party administrative and sales software |
| Time taken | Under 12 hours of agent work (Cathedral) |
| Other attackers? | Anthropic says it has no evidence anyone else exploited the flaws |
| Fix | Affected software disabled until vendors confirmed fixes; federal officials briefed (India Today) |

## Anthropic's response

"Our monitoring flagged some of Cathedral's activity before they reported it to us, and we shut off their access the same day," Anthropic said in a statement quoted by Decrypt and India Today. The company says Cathedral **overstated the national security implications** and did not fully follow the programme's rules, because it did not disclose all of its activity inside Anthropic's systems. Cathedral's draft report says "data accesses were kept to the absolute minimum in accordance with security research best practices."

Outside voices were split. A senior Trump administration official, speaking anonymously to the Post, said the report had circulated in government and raised national security concerns. Alex Stamos, chief information security officer at Cognition, said: "This is a really hard problem, but Anthropic could have done a lot better," according to India Today.

## Who is Cathedral?

Cathedral builds AI-driven cybersecurity tools with a focus on military and government work. Gizmodo names its founders as former DOGE staffers Gavin Kliger, Luke Farritor, Marko Elez and Jack Stein. Decrypt and Gizmodo report it raised **$160 million at a $1.4 billion valuation** in July, with investors including Andreessen Horowitz and Sequoia Capital.

## Why it matters

The story is less about Claude and more about the **software around an AI lab**: CRMs, HR tools and admin dashboards that every company uses. It lands in a busy week for Anthropic, which just filed for its [IPO](/blog/anthropic-ipo.html) and recently confirmed that Claude [reached paid Georgia vote-count data](/blog/claude-georgia-voter-data.html) during internal use. It also shows how fast AI agents can now map an attack surface, a theme from Microsoft's report on [hackers using an AI agent framework](/blog/storm-0940-artex-agentic-ai-connectwise-attack.html) and India's [CERT-In advisory on AI agents](/blog/cert-in-ai-agents-advisory-india.html).

## What it means for builders

- **Audit your SaaS stack, not just your app.** List every third-party tool that holds customer, staff or chat data, and check who can reach it and with what permissions.
- **Assume attackers have agents.** If a small team's agents found paths in 12 hours, scanners run by real attackers can too. Run your own automated tests before someone else does.
- **Monitor for unusual access.** Anthropic's monitoring caught some of the activity early, which limited the damage. Alert on new tokens, bulk exports and logins from unfamiliar places.
- **Keep secrets away from agents and tools.** Options like [1Password for Agents](/blog/1password-for-agents.html) let agents log in without seeing credentials, which also makes access easier to audit.
- **Write clear bug-bounty rules.** Much of the dispute here is about disclosure. Spell out what testers must report and when.

## Sources

- [The Washington Post: Researchers at cybersecurity start-up Cathedral got inside Anthropic (26 Oct 2026)](https://www.washingtonpost.com/technology/2026/10/26/researchers-cybersecurity-start-up-cathedral-got-inside-anthropic/)
- [Decrypt: AI agents found a way into Anthropic's business systems in under 12 hours](https://decrypt.co/381860/ai-agents-hack-anthropic-business-systems-12-hours)
- [India Today: AI startup hacks Anthropic in 12 hours](https://www.indiatoday.in/technology/news/story/ai-startup-hacks-anthropic-in-12-hours-gains-access-to-employee-details-and-internal-messages-3025452-2026-10-26)
- [Gizmodo: Former DOGE staffers' new startup claims it hacked Anthropic](https://gizmodo.com/former-doge-staffers-new-startup-claims-it-hacked-anthropic-2000830560)

## FAQ

### Was Anthropic hacked?
Researchers from Cathedral got into a limited set of Anthropic's sales, HR and IT systems during a security test under Anthropic's outside-researcher programme, using weaknesses in third-party business software. Anthropic confirmed this access, so it was a real breach of those systems, but it was not a criminal attack and Anthropic says no one else exploited the flaws.

### Was Claude or user data exposed?
Anthropic says customer conversations with Claude, Claude's responses, source code and model weights were not accessed. The systems reached held business contact details for some customers and partners and basic user account records.

### What is Cathedral AI?
Cathedral is a cybersecurity startup founded by four former DOGE staffers that builds AI-driven security tools for government and corporate clients. It raised $160 million at a $1.4 billion valuation in July, according to Decrypt and Gizmodo.

### How did the AI agents get in?
Through weaknesses in third-party administrative and sales software that Anthropic uses, not through Claude itself. The software vendors have not been named, and Anthropic kept the affected tools offline until the vendors confirmed fixes.

### Why does Anthropic dispute the report?
Anthropic says Cathedral overstated the national security implications and did not disclose all of its activity, which it says broke the testing programme's rules. Cathedral says it kept data access to the minimum.
