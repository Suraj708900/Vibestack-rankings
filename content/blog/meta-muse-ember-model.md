title: Meta Muse Ember: Price, Benchmarks and Muse Ember vs Claude Haiku 5.5
keyword: muse ember
secondary: meta muse ember, muse ember price, muse ember vs claude haiku 5.5, muse-ember-1.0 api, meta model api pricing, muse ember benchmarks, meta ka naya ai model
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Meta Muse Ember costs $0.10/$0.50 per million tokens with a 1M context. What it is for, benchmarks, Muse Ember vs Claude Haiku 5.5 and GPT-6 Luna.
category: ai-apis
cover: us-ueWydDz00_4
cover_alt: A bonfire burning at night with glowing embers
cover_credit: Photo by Liam Briese on Unsplash
cover_source: https://unsplash.com/photos/bonfire-ueWydDz00_4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Meta Muse Ember: Price, Benchmarks and vs Claude Haiku
seo_description: Meta Muse Ember costs $0.10/$0.50 per million tokens with a 1M context. What it is for, benchmarks, Muse Ember vs Claude Haiku 5.5 and GPT-6 Luna.
schema_type: NewsArticle
date: 2026-11-10
published_at: 2026-11-10T08:23:00+05:30
author: Suraj Kumar
---
**Muse Ember is Meta's smallest and cheapest Muse model, released on 9 November 2026 for the repetitive steps AI agents run all day: tool calls, small coding tasks, routing, data extraction and long-document parsing.** It is available on the Meta Model API and in Muse Code as `muse-ember-1.0`, costs $0.10 per million input tokens and $0.50 per million output tokens for prompts up to 200,000 tokens, and has a 1 million token context window. Meta says it gives more intelligence per dollar than Claude Haiku 5.5 or GPT-6 Luna.

## What Meta announced
Meta Superintelligence Labs says Ember is the first model it trained using Muse Wonder Full, its larger top-tier model. Meta now positions three models: Muse Wonder for the hardest problems, Muse Spark for coding and agent workflows, and Muse Ember for high-volume, repeatable tasks. Meta's suggested pattern is simple: "Wonder can plan, Ember can handle the volume", in the words of chief AI officer Alexandr Wang as quoted by VentureBeat.

Ember accepts text, images, audio, video and PDFs and returns text. It can output up to 512,000 tokens and supports the Responses API. Meta also lists Ember on Google Cloud and Oracle Cloud. Unlike Muse Spark Open, Ember's weights are not released.

## Price and limits
| Item | Muse Ember (prompts up to 200K tokens) | Muse Ember (over 200K tokens) |
| --- | --- | --- |
| Input, per 1M tokens | $0.10 | $0.30 |
| Cached input, per 1M tokens | $0.004 | $0.012 |
| Output, per 1M tokens | $0.50 | $1.50 |
| Context window | 1M tokens | 1M tokens |
| Max output | 512K tokens | 512K tokens |

VentureBeat points out that the higher rate applies to the whole request once you cross 200,000 input tokens, including the output, so a single extra token can roughly triple the cost of a large call. Keep long prompts under the threshold where you can.

## Benchmarks: Muse Ember vs Claude Haiku 5.5 vs GPT-6 Luna
These figures come from Meta's launch post, which mixes Artificial Analysis results with Meta's internal tests. All models were run at max reasoning effort.

| Benchmark | Muse Ember | Claude Haiku 5.5 | GPT-6 Luna |
| --- | --- | --- | --- |
| Artificial Analysis Intelligence Index | 36 | 36 | 28 |
| AutomationBench-AA (business workflows) | 37.8% | 13.9% | 20.2% |
| Terminal-Bench 4.0 (best published harness) | 40.9% | 39.2% | 16.4% |
| Coding Agent Index-AA | 46 | 37 | 31 |
| FrontierCode 2.0-AA (mergeable code) | 27.2% | 34.9% | 25.2% |
| OSWorld 2.1 (partial credit) | 69.5% | 68.9% | 50.5% |

Per-token list prices for the three models start at the same $0.10 input and $0.50 output, according to VentureBeat's comparison. Ember's advantage is on cost per task: VentureBeat reports Ember used about 14 cents per Artificial Analysis task against 41 cents for Haiku at max effort, partly because Ember produced roughly a third as many output tokens and has cheaper cache reads. Note the weak spots too: Haiku leads on FrontierCode 2.0, and Ember's OSWorld score falls to 33.8% when tasks are graded all-or-nothing.

## Who should try it
- **Agent builders paying for many small calls:** classification, record lookups, extracting fields from scanned pages and running one failing test are the jobs Meta designed Ember for.
- **Teams already on a big model:** use Ember as a sub-agent and send only planning or hard edits to a stronger model, then compare cost per accepted result.
- **Not a good fit yet:** whole engineering tickets or unattended desktop workflows, where the all-or-nothing scores are much lower.

## What it means for builders
- Run the same small task through Ember, Haiku and an open model, and measure cost per correct answer, not cost per token. Our [free LLM APIs list](/free-apis/llm/) has other cheap options to include in the test.
- If you need to run a Muse model on your own hardware, Ember is not an option; see our explainer on [Muse Spark Open's weights and licence](/blog/meta-muse-spark-open-weights.html).
- For a quick side-by-side of prompts across models, use the [AI playground](/ai-playground).
- On the same day Anthropic moved the top end of the market with [Claude Fable 5.2](/blog/claude-fable-5-2-mythos-5-2.html).

## Sources
- [Meta: Introducing our smallest, most efficient model, Muse Ember](https://research.meta.ai/blog/muse-ember)
- [Meta Model API pricing and rate limits](https://dev.meta.ai/docs/pricing-rate-limits)
- [VentureBeat: Muse Ember nearly matches Claude Haiku 5.5 at a third of the per-task cost](https://venturebeat.com/technology/metas-proprietary-muse-ember-nearly-matches-claude-haiku-5-5-at-1-3-the-estimated-per-task-cost)
- [The Verge: Meta launches Muse Ember](https://www.theverge.com/tech/1029979/meta-is-launching-its-smallest-and-most-efficient-ai-model-muse-ember)

## FAQ
### What is Meta Muse Ember?
It is Meta's smallest and most efficient Muse model, released on 9 November 2026 for high-volume agent work such as tool calls, routing, coding subtasks and document extraction.

### How much does Muse Ember cost?
$0.10 per million input tokens, $0.004 per million cached input tokens and $0.50 per million output tokens for prompts up to 200,000 tokens. Above that, the rates are $0.30, $0.012 and $1.50.

### Is Muse Ember better than Claude Haiku 5.5?
They tie at 36 on Artificial Analysis's index. Ember leads on business-workflow and agent coding benchmarks and is cheaper per task in that test, while Haiku leads on FrontierCode 2.0 for mergeable code.

### Is Muse Ember open source?
No. Meta has not released Ember's weights or parameter count. It is available through the Meta Model API, Muse Code, Google Cloud and Oracle Cloud.
