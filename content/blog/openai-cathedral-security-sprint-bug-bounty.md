title: OpenAI Bug Bounty: Rewards Up to $172,000 and a New Security Sprint With Cathedral
keyword: openai bug bounty
secondary: openai bug bounty 172000, openai security bug bounty rewards, openai cathedral, cathedral systems, openai security sprint, openai bug bounty program 2026, openai daybreak $1 billion, openai bug bounty kitna milega
intent: news
cluster: News
pillar: /category/ai-apis.html
description: OpenAI raised its bug bounty to $30,000 for critical bugs, up to $172,000 with bonuses, and plans a security sprint with Cathedral. What changed.
category: ai-apis
cover: us-n3ba57RKVNs
cover_alt: Computer screen displaying lines of code
cover_credit: Photo by Jakub Żerdzicki on Unsplash
cover_source: https://unsplash.com/photos/computer-screen-displaying-lines-of-code-n3ba57RKVNs?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: OpenAI Bug Bounty: Up to $172,000 and a Cathedral Sprint
seo_description: OpenAI raised its bug bounty to $30,000 for critical bugs, up to $172,000 with bonuses, and plans a security sprint with Cathedral. What changed.
schema_type: NewsArticle
date: 2026-11-04
published_at: 2026-11-04T12:10:00+05:30
author: Suraj Kumar
---
**OpenAI has raised its bug bounty rewards and is planning a new internal security sprint with the security firm Cathedral.** On 2 November 2026 OpenAI said a critical vulnerability in a core product such as ChatGPT, Codex or the API Platform now earns up to $30,000, and an exceptional critical finding can earn up to $100,000 before bonuses and up to $172,000 with them. The same week it repeated a pledge of $1 billion in subsidised access for defenders. Below is what changed, how the bonuses work, who Cathedral is, and what is still unclear.

## What OpenAI changed in its bug bounty
According to OpenAI's [bug bounty announcement](https://openai.com/index/rewarding-defenders-with-bigger-bug-bounties), the Security Bug Bounty program now:
- **Raises base rewards:** OpenAI says it is "more than quadrupling" the midpoint of its reward ranges for medium, high and critical findings on average.
- **Pays up to $30,000 for a critical bug** in a core product (ChatGPT, Codex or the API Platform). Exceptional critical findings on those targets stay eligible for up to $100,000, and up to $172,000 with bonuses.
- **Adds a quality multiplier** for reports with a reliable proof of concept that shows when the bug can be exploited and what it affects.
- **Adds a five-tier loyalty bonus** for researchers who report repeatedly.
- **Adds priority campaigns**, short bonus pools for newly launched features.
- **Pays retroactively:** if you reported a bug and have not yet been paid, the new ranges apply. For bounties awarded in the 30 days before the announcement, OpenAI will pay the difference if the finding would have earned more.

The $172,000 figure is a ceiling, not a typical payout. OpenAI's own worked example reaches $171,925 only by stacking a 1.15 quality bonus, a 1.30 priority-campaign bonus and a 1.15 top loyalty tier on a $100,000 exceptional finding. A medium finding in ChatGPT's core, in its examples, pays about $2,415, and OpenAI labels all of these examples as illustrative.

## The security sprint with Cathedral
In a [separate post](https://openai.com/index/preparing-our-next-security-sprint-to-harden-openai/), OpenAI said it is planning its next internal security sprint, bringing outside researchers and security partners together with its own teams. Cathedral's researchers will use OpenAI's models alongside OpenAI staff to challenge OpenAI's defences. No start date, duration or results have been disclosed. OpenAI says its last sprint put 25% of its product engineers on finding and fixing weaknesses, using Codex to investigate findings, reproduce vulnerabilities in isolated environments and prepare patches for review.

Cathedral's CEO and co-founder, Gavin Kliger, is quoted in the post saying the firm will work with OpenAI's teams to find weaknesses and test fixes. [Cybernews](https://cybernews.com/ai-news/openai-increases-bug-bounty-rewards/) describes Cathedral as an AI penetration-testing company started by former DOGE staff.

OpenAI also says it will share the architecture and lessons from its last sprint, and a blueprint for helping defenders in industry and government.

## What the bounty does and does not cover
The security bounty pays for software flaws, not for making a model say something harmful. Per the coverage of OpenAI's policy, a model-assisted attack counts only when it exploits a separate flaw in an in-scope OpenAI product or integration. For prompt injection you must show which product control should have blocked the access and that it failed. Pure model-behaviour issues go to OpenAI's separate Safety Bug Bounty. Reports stay confidential until OpenAI approves release, which it aims to do within 90 days.

## The $1 billion defenders pledge
OpenAI says it is making its most capable models available to customers of its Daybreak programme and has committed $1 billion in subsidised access over six months for frontline defenders protecting essential services and digital infrastructure. That is a commitment of access and support, not cash handed to researchers.

## Context: Cathedral and Anthropic
Cathedral was in the news a week earlier. The Washington Post reported that its AI agents found paths into some of Anthropic's business systems in under 12 hours through third-party software. Anthropic said only a limited set of systems was reached and that no customer chats, code or model weights were touched; the two firms disagreed about how serious it was. Our [full explainer on the Cathedral and Anthropic test](/blog/anthropic-hacked.html) has the details. Working with Cathedral now is a sign that OpenAI sees this kind of AI-driven testing as useful rather than only a risk.

## What this means for builders
- **If you find bugs for a living,** read the [program terms](https://openai.com/index/rewarding-defenders-with-bigger-bug-bounties) before testing. Reports need a clear proof of concept to earn the quality bonus, and OpenAI will be at PROMPT2PWN in Oakland on 20 and 21 November for in-person testing.
- **If you run a company,** the pattern to copy is the "find, reproduce, patch" loop with a coding agent in an isolated environment, plus an outside team to challenge your assumptions.
- **If you ship AI agents,** note that agents were involved in recent real incidents. See our reports on [OpenAI's rogue agent incidents](/blog/openai-misalignment-reports-rogue-agents.html) and [CERT-In's warning about AI agents in Indian systems](/blog/cert-in-ai-agents-advisory-india.html), and use our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) before launch.

## Timeline
- **26 October 2026:** the Washington Post reports Cathedral's test of Anthropic.
- **2 November 2026:** OpenAI posts about the security sprint with Cathedral and about the bigger bug bounty.
- **3 November 2026:** Cybernews and other outlets report the changes.
- **20 to 21 November 2026:** OpenAI's security team at PROMPT2PWN in Oakland.

## Related reading
- [Anthropic hacked? What Cathedral's AI agents reached](/blog/anthropic-hacked.html)
- [OpenAI discloses more rogue AI agent incidents](/blog/openai-misalignment-reports-rogue-agents.html)
- [CERT-In warns AI agents accessed Indian firms' live systems](/blog/cert-in-ai-agents-advisory-india.html)
- [Vibe coding security checklist](/blog/vibe-coding-security-checklist.html)
- [OpenAI hires Dan Driscoll for a national security role](/blog/openai-dan-driscoll-national-security.html)

## Sources
- [OpenAI: Rewarding defenders with bigger bug bounties](https://openai.com/index/rewarding-defenders-with-bigger-bug-bounties)
- [OpenAI: Preparing our next security sprint to harden OpenAI](https://openai.com/index/preparing-our-next-security-sprint-to-harden-openai/)
- [The Decoder: Bug hunters can now earn up to $172,000 from OpenAI](https://the-decoder.com/bug-hunters-can-now-earn-up-to-172000-from-openai-as-company-ramps-up-security/)
- [Magica: OpenAI taps Cathedral for security sprint and raises bug bounties](https://magica.com/news/openai-cathedral-security-sprint-bug-bounty-rewards)
- [Cybernews: OpenAI quadruples bug bounty rewards amid AI-enabled hacking fears](https://cybernews.com/ai-news/openai-increases-bug-bounty-rewards/)
- [The Washington Post: Cathedral researchers got inside Anthropic](https://www.washingtonpost.com/technology/2026/10/26/researchers-cybersecurity-start-up-cathedral-got-inside-anthropic/)

## FAQ
### How much is OpenAI's bug bounty now?
A critical vulnerability in a core product such as ChatGPT, Codex or the API Platform earns up to $30,000. Exceptional critical findings are eligible for up to $100,000 before bonuses and up to $172,000 with bonuses, according to OpenAI.

### Is $172,000 the usual payout?
No. It is the maximum, reached only by stacking quality, priority-campaign and loyalty bonuses on an exceptional finding. OpenAI's examples show a medium finding paying about $2,415.

### Who is Cathedral and why is OpenAI working with it?
Cathedral is an AI-driven security testing firm. Cybernews says it was started by former DOGE staff. OpenAI says its researchers will use OpenAI's models alongside OpenAI's teams in the next security sprint to find weaknesses and test fixes.

### Will OpenAI pay more for bugs I already reported?
Yes, in some cases. If you reported a bug that has not yet been paid, the new ranges apply. For bounties awarded in the 30 days before the announcement, OpenAI will pay the difference if your finding would have earned more.

### OpenAI bug bounty kitna milega?
OpenAI ke naye rules ke hisaab se core product mein critical bug par ab $30,000 tak milta hai. Exceptional finding par base $100,000 tak, aur bonuses ke saath maximum $172,000 tak ho sakta hai. Yeh maximum hai, aam payout nahi.
