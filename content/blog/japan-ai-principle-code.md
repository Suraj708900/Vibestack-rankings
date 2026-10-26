title: Japan AI Principle Code: What Generative AI Firms Must Disclose From 26 October
keyword: japan ai principle code
secondary: japan ai copyright law, japan copyright ai training, japan ai principles, japan generative ai copyright, comply or explain ai, ai training data disclosure
intent: news
cluster: News
pillar: /blog/new-ai-law-in-india-consultation-paper.html
description: Japan's AI Principle Code on intellectual property and transparency starts today. What generative AI companies are asked to disclose about models, training data and crawlers, how comply or explain works, and what it means for builders.
category: ai-apis
cover: us-IocJwyqRv3M
cover_alt: Tokyo Tower illuminated at dusk with the city skyline
cover_credit: Photo by Louie Martinez on Unsplash
cover_source: https://unsplash.com/photos/tokyo-tower-illuminated-at-dusk-with-city-skyline-IocJwyqRv3M?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Japan AI Principle Code: What AI Firms Must Disclose
seo_description: Japan's AI Principle Code starts 26 October: AI firms are asked to disclose training data and crawlers, respect robots.txt and answer rights holders.
schema_type: NewsArticle
date: 2026-10-26
published_at: 2026-10-26T08:07:00+05:30
author: Suraj Kumar
---
**Japan's AI Principle Code took effect on 26 October 2026.** From today, the Cabinet Office's Intellectual Property Strategy Promotion Secretariat is [accepting declarations](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_principle_code/index.html) from generative AI companies that agree to its "Principle Code for intellectual property protection and transparency for the appropriate use of generative AI". The code asks AI developers and providers to publish an outline of how their models were built and trained, to respect rights holders' opt-outs, and to answer disclosure requests, [Nikkei reported](https://www.nikkei.com/article/DGXZQOUA232PL0T21C26A0000000/).

It is not a law. Nobody is fined for ignoring it. But it is the clearest statement yet of what Japan expects from AI companies on copyright, and it will publish a public list of the firms that sign up.

## What happened

- **26 October 2026:** the Cabinet Office starts accepting filings from companies that accept the code. Each company fills in a form, publishes its acceptance and details on its own website, and emails the form to the secretariat.
- The government will post a [list of companies that have filed](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_principle_code/jigyousha_ichiran.html), with links to their disclosures. When we checked on the morning of 26 October, the list was still empty.
- Nikkei reports that the government wants companies to respond and will encourage take-up through industry groups and ministries.

## How "comply or explain" works

The code borrows its approach from corporate governance codes. A company that accepts it has two options for each principle:

1. **Comply**: do what the principle asks and publish how.
2. **Explain**: if a principle does not fit its business, say so and give a clear reason.

The code says it does not require companies to reveal trade secrets or security-sensitive information. Companies are also expected to review and update their statements about once a year. The secretariat says it will not review the content of submissions.

## The three principles

| Principle | What it asks AI companies to do |
|---|---|
| 1. Public disclosure | Publish an outline of model details, training data, crawlers and accountability measures, plus the steps taken to protect IP |
| 2. Requests from rights holders | Answer disclosure requests from people preparing or pursuing legal action over their rights, for example whether a site was in the crawl |
| 3. Requests from users | Answer disclosure requests from people who generated content with the company's AI and need to know about its origins |

### What Principle 1 asks companies to publish

According to the [English provisional translation](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_kentoukai/kaisai/pdf/ai_principle_code_en.pdf), the outline covers:

- **Model information:** name and version, release history, architecture, terms of use and how the model was trained.
- **Training data:** the types of data used for training and validation (including RAG data), whether it came from web crawling, third parties or public datasets, and whether synthetic data was used.
- **Crawlers:** their purpose, collection period, names or user agents, and any third-party crawlers used.
- **IP protection steps:** respecting paywalls and machine-readable signals like robots.txt, avoiding pirate sites, keeping training logs for a period, reducing infringing outputs, using provenance tools such as watermarks or C2PA where possible, and running a contact point for rights holders.

### Who it applies to

It covers companies that develop or offer generative AI models or services to the public. Firms that build industry-specific tools on top of another company's model are covered too, but only for the changes they add. Pure research that is not offered to the public is out of scope, as are custom systems built only on a client's own data for that client, and services whose outputs carry an extremely low risk of infringement, such as statistics. The code also applies to companies based outside Japan if their AI services are available to people in Japan.

## What it means for builders

- **If you serve Japanese users, expect questions about your data.** Even a voluntary code becomes a checklist that customers, partners and journalists use. Keep a simple record of which datasets, crawlers and models you use.
- **Name your crawler and honour robots.txt.** Both are explicit expectations here and already common elsewhere. Rights-holder disputes are rising too, as the [Elvis Presley estate's case against Anthropic](/blog/elvis-presley-anthropic-lawsuit.html) shows.
- **If you build on someone else's model, you inherit part of the answer.** The code expects the base model provider to cover its own model, and you to cover your additions such as fine-tuning data or RAG sources.
- **This is part of a wider trend.** The EU AI Act, India's [planned AI law](/blog/new-ai-law-in-india-consultation-paper.html) and Japan's code all push towards more transparency on training data. See today's [AI news roundup](/blog/ai-news-2026-10-26.html) for other rules on the move, and our [AI API pricing guide](/blog/ai-api-pricing-guide.html) if you are comparing model providers.

## Timeline

| Date | Event |
|---|---|
| 23 October 2026 | Government signals the code will apply from 26 October (Nikkei) |
| 26 October 2026 | Cabinet Office starts accepting company filings |
| Ongoing | List of accepting companies published and updated |

## Sources

- [Cabinet Office of Japan: Principle Code page and filing instructions](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_principle_code/index.html)
- [Principle Code, English provisional translation (PDF)](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_kentoukai/kaisai/pdf/ai_principle_code_en.pdf)
- [Nikkei: AI training disclosure, IP protection principles apply from the 26th](https://www.nikkei.com/article/DGXZQOUA232PL0T21C26A0000000/)
- [Bird & Bird: Japan's Generative AI Principles Code](https://www.twobirds.com/en/insights/2026/japan's-generative-ai-principles-code)

## FAQ

### What is Japan's AI Principle Code?

It is a voluntary code from Japan's Cabinet Office that asks generative AI companies to be open about their models, training data and crawlers, to protect intellectual property, and to answer disclosure requests from rights holders and users. It applies from 26 October 2026.

### Is the Japan AI Principle Code legally binding?

No. The code says it is not a legally binding rule. It uses a "comply or explain" approach: a company either follows each principle or publicly explains why it does not.

### Does Japan's copyright law allow AI training?

Japan's Copyright Act has long allowed many uses of works for AI training, which is why Japan is often called AI-friendly. The new code does not change the law. It adds transparency and complaint-handling expectations on top of it, so rights holders can find out more about how a model was trained.

### What do AI companies have to disclose in Japan?

Under Principle 1, an outline of model information, the types and sources of training data, crawler names and purposes, accountability measures, and the steps they take to protect IP, such as respecting robots.txt and avoiding pirate sites. Trade secrets and security information do not have to be disclosed.
