title: GPT-6.1 Terra: Pricing, Benchmarks and Sol vs Terra Explained
keyword: gpt 6.1 terra
secondary: gpt-6.1 terra, gpt 6.1 terra pricing, gpt 6.1 terra benchmarks, gpt 6.1 sol vs terra, gpt 6.1 sol vs 5.6 terra, gpt-6.1-terra api, gpt 6.1 terra kya hai
intent: news
cluster: News
pillar: /blog/ai-api-pricing-guide.html
description: GPT-6.1 Terra is OpenAI's new mid-price model for agents and computer use. API pricing, context window, OpenAI's benchmark claims, Sol vs Terra, and where you can use it.
category: ai-apis
cover: us-u2Ru4QBXA5Q
cover_alt: Turned on monitor displaying programming language
cover_credit: Photo by Pankaj Patel on Unsplash
cover_source: https://unsplash.com/photos/turned-on-monitor-displaying-programming-language-u2Ru4QBXA5Q?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: GPT-6.1 Terra: Pricing, Benchmarks, Sol vs Terra
seo_description: GPT 6.1 Terra explained: $1 input and $5 output per million tokens, a 1.05M-token context, OpenAI's benchmark claims, Sol vs Terra and how to use it today.
schema_type: NewsArticle
date: 2026-10-27
published_at: 2026-10-27T08:25:00+05:30
author: Suraj Kumar
---
**GPT 6.1 Terra is OpenAI's new mid-priced model, built for agents that use a computer and for everyday coding.** OpenAI released it on 26 October 2026 in ChatGPT Work and Codex for Plus, Pro, Enterprise and Edu users, and in the API as `gpt-6.1-terra`, according to [OpenAI's announcement](https://openai.com/index/introducing-gpt-6-1-terra/). The headline is price: OpenAI says standard API rates are 50% below both GPT-5.6 Terra and GPT-6.1 Sol. Here is what it costs, what OpenAI claims it can do, and when you should pick Sol instead.

*The benchmark numbers below are OpenAI's own claims unless we name another source. Independent tests are still coming in.*

## What happened

OpenAI now sells several GPT-6.x models at different price points. Terra sits below the flagship Sol and Astra models. OpenAI pitches it for long agent runs, tool use and computer use (seeing a screen and clicking through apps), where cost per task matters more than top-end reasoning. [The Verge](https://www.theverge.com/ai-artificial-intelligence/1018854/gpt-6-1-terra-is-very-good-at-computer-use-openai-says) summed up the launch as OpenAI saying the model is "very good at computer use".

On the same day, Microsoft made it generally available in [Microsoft Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/gpt-6-1-terra-now-generally-available-in-microsoft-foundry-build-agents-that-see/4567769) and AWS added it to [Amazon Bedrock](https://aws.amazon.com/about-aws/whats-new/2026/10/openai-gpt-6-1-terra-on-amazon-bedrock/).

## GPT 6.1 Terra pricing

| Item | Price (OpenAI API, per million tokens) |
|---|---|
| Input | $1.00 |
| Cached input | $0.05 |
| Cache write (30-minute retention) | $1.25 |
| Output | $5.00 |
| Prompts over 272K tokens | 2x input price and 1.5x output price |
| Batch and Flex | 50% off |
| Fast mode | 2x the standard price |

Microsoft Foundry lists Data Zone prices of $1.10 input and $5.50 output in the US, and $1.20 and $6.00 in the EU and Asia-Pacific zones. To see how this compares with Claude, Gemini and open models, check our [AI API pricing guide](/blog/ai-api-pricing-guide.html) and our explainer on [how much an AI API costs](/blog/how-much-does-an-ai-api-cost.html).

## Specs

According to [OpenAI's model docs](https://developers.openai.com/api/docs/models/gpt-6.1-terra):

- **Context window:** 1,050,000 tokens (up to 922K input and 128K output).
- **Knowledge cutoff:** 1 June 2026.
- **Input:** text and images. **Output:** text.

## GPT 6.1 Terra benchmarks (OpenAI's claims)

- **Agents' Last Exam (computer use):** at medium reasoning effort, 15 percentage points higher than GPT-5.6 Terra at about one third of the cost, and on par with GPT-6 Astra at one tenth of the price per token. At max effort, OpenAI says it is about 9x cheaper per task than Claude Opus 5.5.
- **Speed:** finishes tasks more than 3x faster than GPT-6 Astra and GPT-6.1 Sol.
- **Terminal-Bench 4.0 (coding):** solves 50.3% of tasks at max effort, more than double GPT-5.6 Terra's published 21.5%.
- **Terminal-Bench-Science 0.1:** at max effort it beats GPT-6.1 Sol at lower cost.
- **Fewer wrong answers:** on OpenAI's internal test of error-inducing prompts, the error rate at low effort fell from 53.6% (GPT-5.6 Terra) to 16.7%. At max effort it fell 18 points to 4.3%.
- **Safety:** OpenAI says it meets the "Critical" cybersecurity threshold in its Preparedness Framework and keeps the safeguards built for GPT-6 Astra.

## GPT 6.1 Sol vs Terra: which one should you use?

OpenAI itself says Sol and Astra remain the better choice for the hardest coding work. The independent site [Artificial Analysis](https://artificialanalysis.ai/models/comparisons/gpt-6-1-terra-vs-gpt-6-1-sol) currently scores Sol 52 and Terra 48 on its Intelligence Index (both at max effort). In its own runs the two tie at 56% on Terminal-Bench 4.0, while Terra is faster (about 91 vs 69 output tokens per second) and costs about $0.40 per task against Sol's $0.72. Sol's API list price is $2 input and $10 output per million tokens, double Terra's.

| Pick | When |
|---|---|
| **GPT-6.1 Terra** | Long agent loops, computer use, support bots, bulk coding fixes, anything where cost per task decides |
| **GPT-6.1 Sol** | Hard multi-file refactors, tricky debugging, work where one wrong answer is expensive |
| **GPT-5.6 Terra** | Only if you have not tested 6.1 yet; OpenAI says 6.1 Terra is both cheaper and stronger |

For a wider coding comparison, see [Claude vs GPT for coding](/blog/claude-vs-gpt-for-coding.html).

## What it means for builders in India

- **Agents just got cheaper to run.** If you build a [coding agent](/blog/what-is-a-coding-agent.html) or a support bot that runs many steps, a lower price per task matters more than a top benchmark score.
- **Use caching.** At $0.05 per million cached input tokens, putting your long system prompt and docs in the cache cuts costs sharply.
- **Watch the 272K line.** Prompts above 272K tokens cost more, so a 1M context is useful but not free.
- **Keep a fallback.** A router such as [OpenRouter](/blog/openrouter-guide.html) lets you send easy tasks to Terra and hard ones to Sol or Claude without changing your code much.

## Sources

- [OpenAI: Introducing GPT-6.1 Terra (26 Oct 2026)](https://openai.com/index/introducing-gpt-6-1-terra/)
- [OpenAI API docs: gpt-6.1-terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- [The Verge: GPT-6.1 Terra is very good at computer use, OpenAI says](https://www.theverge.com/ai-artificial-intelligence/1018854/gpt-6-1-terra-is-very-good-at-computer-use-openai-says)
- [Microsoft Tech Community: GPT-6.1 Terra now generally available in Microsoft Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/gpt-6-1-terra-now-generally-available-in-microsoft-foundry-build-agents-that-see/4567769)
- [AWS: OpenAI GPT-6.1 Terra on Amazon Bedrock](https://aws.amazon.com/about-aws/whats-new/2026/10/openai-gpt-6-1-terra-on-amazon-bedrock/)
- [Artificial Analysis: GPT-6.1 Terra vs GPT-6.1 Sol](https://artificialanalysis.ai/models/comparisons/gpt-6-1-terra-vs-gpt-6-1-sol)

## FAQ

### What is GPT 6.1 Terra?
GPT-6.1 Terra is an OpenAI model released on 26 October 2026. It is priced below GPT-6.1 Sol and is aimed at AI agents, computer use and coding where speed and cost matter. In the API it is called gpt-6.1-terra.

### How much does GPT 6.1 Terra cost?
In OpenAI's API it costs $1 per million input tokens, $0.05 per million cached input tokens and $5 per million output tokens. Prompts above 272K tokens cost more, and Batch and Flex processing are 50% cheaper.

### What is the difference between GPT 6.1 Sol and Terra?
Sol is the stronger model for the hardest coding and reasoning tasks. Terra is cheaper and faster, and OpenAI says its standard API price is 50% below Sol's. Artificial Analysis scores Sol 52 and Terra 48 on its intelligence index.

### Is GPT 6.1 Terra better than GPT 5.6 Terra?
OpenAI says yes: it scores 15 percentage points higher on Agents' Last Exam at medium effort for about one third of the cost, and its standard API price is 50% lower than GPT-5.6 Terra's.

### Can I use GPT 6.1 Terra in India?
Yes. It is available in ChatGPT Work and Codex on paid plans, and through the OpenAI API, Microsoft Foundry and Amazon Bedrock, all of which can be used from India.
