title: Gemini 4 Neon: Google's Fast Frontier Model, Pricing, Benchmarks and How It Compares
keyword: gemini 4 neon
secondary: gemini 4 neon pricing, gemini 4 neon benchmarks, gemini 4 neon vs hydrogen, gemini 4 neon vs carbon, gemini 4 neon vs argon, gemini 4 neon api, gemini 4 neon kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Google launched Gemini 4 Neon, a fast frontier model for coding, knowledge work and science at $3 in and $15 out per million tokens with a 1 million-token context.
category: ai-apis
cover: wm-geissler-tubes-spark-museum
cover_alt: A collection of glass Geissler gas discharge tubes of different shapes and colours laid out on a dark cloth at a museum
cover_credit: Photo by Chetvorno, CC0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Geissler_tubes_at_Spark_Museum.jpg
cover_license: CC0 1.0 https://creativecommons.org/publicdomain/zero/1.0/
seo_title: Gemini 4 Neon: Pricing, Benchmarks and Access
seo_description: Gemini 4 Neon explained: $3/$15 per million tokens, 1M context, Google's benchmark claims and how it compares with Hydrogen, Carbon and GPT-6.2.
schema_type: NewsArticle
date: 2026-11-19
published_at: 2026-11-19T08:30:00+05:30
author: Suraj Kumar
---
**Gemini 4 Neon is Google's new mid-tier frontier model, built to finish complex coding, knowledge-work and science tasks quickly, priced at $3 per million input tokens and $15 per million output tokens with a 1 million-token context window.** Google [announced Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) on 18 November 2026 and is rolling it out in the Gemini API, Google AI Studio, Gemini for business, Google Antigravity and the Gemini app for paid subscribers. It sits between the fast [Gemini 4 Hydrogen](/blog/gemini-4-hydrogen-migrate-from-3-8-flash-guide.html) and the top-end [Gemini 4 Carbon](/blog/gemini-4-carbon.html). Here is what it costs, what Google claims and where it fits.

## What happened

Google describes Neon as "frontier-level intelligence with fast end-to-end task completion". The idea is a model that is nearly as smart as the biggest ones but cheaper and quicker, so it can handle frequent, complex jobs such as multi-file debugging, spreadsheet modelling or research briefs. In Google Antigravity, Neon can also act as an orchestrator that directs several Hydrogen sub-agents in parallel.

## Pricing and access

| Item | Detail |
| --- | --- |
| Input price | $3 per 1M tokens |
| Cached input | $0.15 per 1M tokens (95% discount) |
| Output price | $15 per 1M tokens |
| Context window | 1 million tokens |
| Thinking levels | Four, up to "xhigh" |
| Developers | Gemini API paid tier in AI Studio and Android Studio |
| Consumers | Google AI Pro and Ultra subscribers in the Gemini app and Antigravity |
| Business | Gemini for business via API and model menu |
| Security teams | "Neon for cyber" for trusted defenders in Google's Fairwind Program, in the coming days |

Google also says Tasks in Gemini, its agent for multi-step jobs, can now run on Neon. [Techmeme](https://www.techmeme.com/261118/h1800) notes Google renamed its Gemini Spark agent to Tasks the same day and made it free in six countries.

## What Google claims (its own and third-party benchmarks it cites)

These figures come from Google's announcement; we have not tested them.

- **Overall:** score of 61 on the Artificial Analysis Intelligence Index at xhigh, #3 overall, and #2 on the Vals Index (70.9%).
- **Coding:** #1 on the Artificial Analysis Coding Agent Index (58.6), 65.2% on Terminal-Bench 4.1 and 46.2% on FrontierCode 2.0 at its default high setting.
- **Science and maths:** 70.5% on Terminal-Bench Science, 84.0% on RiemannBench and 71.3% on HLE-Diamond.
- **Agents and business:** #2 with 1336 on Arena's Agent Arena Index, #1 on Zapier's AutomationBench (56.3%) and 75.8% on Agents' Last Exam v1.1.
- **Cost:** at the default high level, Google says Neon costs 32% less per task than Carbon and 50% to 80% less than top rival frontier models.

## Safety notes

Google says Neon keeps Carbon-level protections against cyber and biosecurity misuse while refusing far less legitimate work, for example 1.98% of tasks on Terminal-Bench 4.0. It reports a 0.09% misaligned-action rate on its agentic safety suite and says Neon resisted every attack in Gray Swan's indirect prompt-injection benchmark at its highest thinking level with safeguards on. Details are in the Gemini 4 Neon model card.

## Gemini 4 Neon vs other new models

| Model | Input / output per 1M tokens | Best for |
| --- | --- | --- |
| Gemini 4 Hydrogen | $1.50 / $7.50 | Fast everyday coding and agents |
| Gemini 4 Neon | $3 / $15 | Complex work at speed |
| GPT-6.2 Sol | $2 / $10 | Everyday work and agents |
| GPT-6.2 Astra | $8 / $40 | Hardest professional work |

Hydrogen prices are from our earlier coverage; GPT-6.2 prices are from our [GPT-6.2 Astra and Sol explainer](/blog/gpt-6-2-astra-sol.html).

## What it means for builders

- **A sensible middle tier.** If Hydrogen is not accurate enough but Carbon is too slow or costly, Neon is the obvious step up. Use thinking levels to control spend.
- **Use caching.** The 95% cached-input discount matters for agents that resend long system prompts or codebases.
- **Benchmark on your own tasks.** Try Neon against GPT-6.2 Sol in the [AI playground](/ai-playground) and check the [free LLM API list](/free-apis/llm/) for free tiers before paying.
- **Paid tier only for now.** Google lists Neon on the paid API tier; plan for billing before you test at scale.

## Sources

- [Google: Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [Techmeme, 18 November 2026](https://www.techmeme.com/261118/h1800)
- [The Neuron: Everything that happened in AI on 18 November](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-wednesday-november-18-2026/)

## FAQ

### What is Gemini 4 Neon?
Gemini 4 Neon is a Google model released on 18 November 2026 for complex coding, knowledge work and science tasks, designed to be faster and cheaper than Gemini 4 Carbon while staying near the frontier.

### How much does Gemini 4 Neon cost?
Google prices it at $3 per million input tokens, $0.15 per million cached input tokens and $15 per million output tokens, with a 1 million-token context window.

### Gemini 4 Neon vs Hydrogen: which should I use?
Hydrogen ($1.50/$7.50) is the faster, cheaper choice for everyday tasks. Neon ($3/$15) is for harder multi-step work where accuracy matters more than cost.

### Gemini 4 Neon kya hai aur kahan use kar sakte hain?
Gemini 4 Neon Google ka naya fast frontier model hai. Developers ise Gemini API ke paid tier (Google AI Studio) mein use kar sakte hain, aur Google AI Pro ya Ultra subscribers ise Gemini app ke model menu mein chun sakte hain.
