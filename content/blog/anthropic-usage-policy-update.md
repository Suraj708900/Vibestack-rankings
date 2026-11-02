title: Anthropic Usage Policy Update: Claude Resale and Proxy Ban Starts 12 November
keyword: anthropic usage policy update
secondary: claude usage policy update, claude usage policy ban, claude usage policy violation, claude code proxy ban, claude max api proxy ban, claude reseller india, anthropic acceptable use policy 2026
intent: news
cluster: News
pillar: /category/ai-apis.html
description: The Anthropic usage policy update takes effect on 12 November 2026. It bans reselling or proxying Claude, including via consumer plans. What changes and who is affected.
category: ai-apis
cover: us-doplSDELX7E
cover_alt: A person in an orange long-sleeve shirt writing on white paper
cover_credit: Photo by Romain Dancre on Unsplash
cover_source: https://unsplash.com/photos/person-in-orange-long-sleeve-shirt-writing-on-white-paper-doplSDELX7E?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Anthropic Usage Policy Update: Claude Resale Ban From 12 Nov
seo_description: The Anthropic usage policy update takes effect on 12 November 2026. It bans reselling or proxying Claude, including via consumer plans. Who is affected.
schema_type: NewsArticle
published_at: 2026-11-02T20:07:00+05:30
author: Suraj Kumar
date: 2026-11-02
---
**The Anthropic usage policy update takes effect on 12 November 2026, and its most talked-about line bans reselling or proxying Claude, including services that route requests through consumer subscriptions.** Anthropic [announced the update on 8 October](https://www.anthropic.com/news/2026-usage-policy-update), and the current [Usage Policy page](https://www.anthropic.com/legal/aup) is marked "Effective Nov 12, 2026". With ten days to go, developer sites such as [Cocoloop](https://news.cocoloop.cn/en/2026/11/anthropic-usage-policy-resale-ban/) and [ChainCatcher](https://www.chaincatcher.com/en/article/2300998) have focused on what the resale clause means for the "account pool" services that sell Claude Pro and Max access as a cheap API. Here is what the policy actually says, what else changed, and who should care.

## The key changes at a glance

| Change | What the policy now says |
|---|---|
| Resale and proxies | No reselling, proxying or providing access to Claude through unauthorized means, including routing through consumer subscriptions |
| Payment | No stolen, fraudulent or unauthorized payment methods, or evading payment |
| Distillation | Unauthorized distillation of Claude stays banned |
| Deceptive campaigns | New section against deceptive campaigns and artificial activity |
| Elections | Renamed "Do Not Undermine Democratic Processes"; the blanket ban on personalized vote targeting is removed |
| Weapons | Now also covers guidance and control software and arming drones |
| Hardware | New rules for Claude controlling physical equipment |
| Effective date | 12 November 2026 |

## The resale and proxy ban, in Anthropic's words

Under "Do Not Abuse Our Platform", the policy says you may not "resell, proxy, or otherwise provide access to Claude through unauthorized means, including services that route requests through consumer subscriptions or misrepresent the product or client being used". A second new line bans using "stolen, fraudulent, or unauthorized payment methods, or otherwise evade payment for our services".

The policy says Anthropic may respond to violations by warning, throttling, limiting, suspending or terminating access.

In plain terms: a Claude Pro, Max or Ultra subscription is for the person who pays for it. Turning that subscription into an API that other people call, or pretending a request comes from an official client when it doesn't, is now explicitly against the rules. If you want programmatic access, the sanctioned route is the Claude API, priced per token. Our guide to [whether Anthropic has a free API](/blog/does-anthropic-have-a-free-api.html) explains what that costs.

## Why this clause is getting attention now

Cocoloop compared archived copies of the policy and reports that the resale line was absent on 1 June and present by 14 October. In its reading, the target is "account pools" that bundle many consumer subscriptions and resell them as an API at a discount. Cocoloop also notes that Anthropic has not said whether buyers of such services, rather than sellers, will be penalized. That is Cocoloop's analysis, not a statement from Anthropic.

It comes as Anthropic reworks its paid plans, which we covered in [the Claude Ultra plan](/blog/claude-ultra-plan.html), and shortly before OpenAI's own rule that [model routers and AI gateways need approval from 20 November](/blog/openai-usage-policy-update-model-routers.html). Both labs are tightening who can sit between them and end users.

## Other changes in the update

- **Deceptive campaigns:** a new section, "Do Not Engage in Deceptive Campaigns or Artificial Activity", has been added.
- **Elections:** the section is renamed "Do Not Undermine Democratic Processes", and the blanket ban on personalized vote targeting has been removed.
- **Weapons:** prohibitions now explicitly include guidance and control software and arming drones.
- **Surveillance and law enforcement:** this section has been rewritten.
- **High-risk uses:** the requirements for a human in the loop and disclosure that AI is involved are clarified.
- **Hardware and physical actions:** if Claude controls equipment, an operator must be able to stop it, and it must hold a safe state if Claude disconnects.
- **Abuse of the models:** sustained, needless abusive behaviour toward the models is now prohibited.

## What it means for developers and for India

- **Check how you reach Claude.** If you pay a third-party "Claude relay" or reseller for cheap access, ask whether it runs on Anthropic's API or on pooled consumer accounts. The policy targets the provider, and Anthropic has not said whether buyers lose access too, but a provider's accounts can be suspended at any time, which breaks your app.
- **Tools that use your own subscription are a different case.** Running Claude Code on your own Max plan is normal use. Sharing one login or selling access to it is not. If you are comparing coding tools, see our [Claude Code alternatives](/blog/claude-code-alternatives.html).
- **Budget for the API.** For production use, compare real per-token prices in our [AI API pricing guide](/blog/ai-api-pricing-guide.html), or look at [free LLM APIs](/free-apis/llm/) and [local open-source models](/open-source/local-llm/) if cost is the issue.
- **Hardware builders get new duties.** Robotics and IoT teams using Claude need a stop control and a safe fallback state.

## Sources

- [Anthropic: 2026 usage policy update announcement (8 Oct 2026)](https://www.anthropic.com/news/2026-usage-policy-update)
- [Anthropic: Usage Policy, effective 12 Nov 2026](https://www.anthropic.com/legal/aup)
- [Cocoloop: analysis of the Anthropic usage policy resale ban (Nov 2026)](https://news.cocoloop.cn/en/2026/11/anthropic-usage-policy-resale-ban/)
- [ChainCatcher: report on the Anthropic usage policy changes](https://www.chaincatcher.com/en/article/2300998)

## FAQ

### When does the Anthropic usage policy update take effect?
On 12 November 2026. Anthropic announced it on 8 October 2026, and the policy page is marked "Effective Nov 12, 2026".

### Is it against Anthropic's policy to resell Claude?
Yes, through unauthorized means. The updated policy bans reselling, proxying or otherwise providing access to Claude through unauthorized means, including services that route requests through consumer subscriptions.

### Can I use my Claude Max subscription as an API?
Not as a service for others. Routing other people's requests through a consumer subscription is explicitly banned. For programmatic access, use the Claude API.

### What happens if you violate the Claude usage policy?
The policy says Anthropic may warn, throttle, limit, suspend or terminate access.

### What else changed in the Claude usage policy?
New rules on deceptive campaigns, a renamed democratic processes section without the blanket ban on personalized vote targeting, wider weapons rules covering drones, a rewritten surveillance section, clearer high-risk requirements, and safety rules for Claude controlling hardware.

### India mein Claude reseller ya relay use karna safe hai?
12 November se Anthropic ki policy consumer subscription ke through Claude resell ya proxy karne par rok lagati hai. Anthropic ne nahi bataya ki khareedne walon par action hoga ya nahi, lekin aise service ke accounts kabhi bhi band ho sakte hain. Kaam ke liye official Claude API use karna zyada safe hai.
