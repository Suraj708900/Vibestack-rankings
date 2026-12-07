title: Tencent Hy4: Release, Pricing, Vision, Benchmarks and What Is Still Closed
keyword: tencent hy4
secondary: hy4 tencent, tencent hy4 api price, tencent hy4 openrouter, hy4 open source weights, hy4 vs kimi k3.1 pro, tencent hunyuan hy4, hy4 benchmark, hy4 kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Tencent Hy4 is live with vision and computer use, a 1M-token window and $0.417/$1.251 per 1M tokens at 50% off. Benchmarks, caveats and when weights arrive.
category: ai-apis
cover: us-Hg72SqOX5h0
cover_alt: City skyline with modern skyscrapers lit by warm sunlight
cover_credit: Photo by Spencer Liao on Unsplash
cover_source: https://unsplash.com/photos/city-skyline-with-modern-skyscrapers-illuminated-by-warm-sunlight-Hg72SqOX5h0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Tencent Hy4: Release, API Price, Vision and Benchmarks
seo_description: Tencent Hy4 is live with vision and computer use, a 1M-token window and $0.417/$1.251 per 1M tokens at 50% off. Benchmarks, caveats and when weights arrive.
schema_type: NewsArticle
date: 2026-11-04
published_at: 2026-11-04T12:10:00+05:30
author: Suraj Kumar
---
**Tencent Hy4 is the final release of Tencent's flagship large language model, launched on 4 November 2026 with vision and computer use for the first time.** It is available on Tencent Cloud and OpenRouter at $0.417 per million input tokens and $1.251 per million output tokens, a 50% launch discount on a list price of $0.834 and $2.501. Tencent says Hy4 now ranks among the strongest open models, but its weights are not released yet, and every benchmark below is Tencent's own.

## What Tencent launched
Hy4 follows the Hy4 preview of 28 August 2026, which Tencent described as a 770-billion-parameter mixture-of-experts model with 49 billion active parameters and a 1M-token context. According to [IT Home's report](https://www.ithome.com/1/022/035.htm), the final version expands pre-training and post-training, adds vision, and improves instruction following, long-document understanding, long tasks and deep research. Tencent says the API price stays the same as the preview while performance is clearly higher.

New in this release:
- **Vision:** the model can combine perception, reasoning and tool calls for detailed image handling, chart analysis and visual maths.
- **Computer use:** it can work through the command line and graphical interfaces, with extra training for software such as Blender and CAD and for long tasks across apps.
- **Where it runs:** Tencent Cloud, OpenRouter, and Tencent's own products CodeBuddy, WorkBuddy, Yuanbao and ima.

## Price and API details
From the [OpenRouter listing](https://openrouter.ai/tencent/hy4) on launch day:
- **Input:** $0.417 per million tokens (list $0.834).
- **Output:** $1.251 per million tokens (list $2.501).
- **Cache read:** $0.021 per million tokens (list $0.042).
- **Context window:** 1,048,576 tokens, with up to 65,536 tokens of output.
- **Inputs and outputs:** text and images in, text out. Tool calling and JSON-schema structured output are supported.
- **Provider:** Tencent Cloud is the only provider listed, so there is no fallback inside OpenRouter yet.

OpenRouter marks the rates as "50% off", which is a promotion Tencent can end. Plan your costs on the list price. Our [AI API pricing guide](/blog/ai-api-pricing-guide.html) shows how to turn per-million rates into a monthly estimate.

## Benchmarks: what Tencent claims
These figures come from Tencent's launch material as reported by [Phoenix (ifeng)](https://original.ifeng.com/c/8xmDr7Kj29U) and others, and were not independently reproduced:
- **Finance test:** on a 579-task financial test graded with help from 213 experts (153 of them external), Hy4 scored 3.04. Tencent lists Kimi K3.1 Pro and GLM-5.3 at 2.68 and DeepSeek-V4.1-Flash at 2.97 on the same test.
- **Hallucination:** Tencent says its hallucination rate fell from 15.76% to 5.45%, and its rate of confident wrong guesses from 23.1% to 5.6%, in its own tests.
- **Games:** Tencent reports gains of 19.1% on a game-development test and 9.8% on game logic.
- **Internal work tasks:** Tencent reports first place among open models across several fields in an internal 123-task, seven-discipline test.

Tencent itself notes that Hy4 still trails the top closed models, especially on its hardest internal tests for frontier maths, long-horizon development, model iteration and visual question answering.

## What is still missing
- **Weights:** Tencent says it will release the Hy4 weights "soon", with support from the vLLM and SGLang communities and Inferact. No date was given. Until then, only the earlier preview weights are public, so "open source" does not yet describe the final model.
- **System card:** a safety document with fuller evaluations, focused on cyber and biological risk, is promised with the weights.
- **Hy4 Flash:** a smaller, faster and cheaper variant is also planned "soon".

## What this means for builders
At the launch price, Hy4 is cheap for long-context agent work, but check three things before switching: run your own evaluation instead of trusting vendor scores, confirm your data-handling rules allow a Chinese cloud provider (the US ordered agencies off a similar vendor, see our [DHS DeepSeek ban explainer](/blog/dhs-deepseek-federal-ban.html)), and wait for the weights if you need self-hosting. For rival open-weight options, compare [Kimi K3.1 Pro](/blog/kimi-k3-1-pro-open-weights.html), [MiniMax M3.1 Flash](/blog/minimax-m3-1-flash-open-weights.html) and [Meta's Muse Spark open model](/blog/meta-muse-spark-open-weights.html). For the policy angle, read about [China's draft AI export controls](/blog/china-ai-export-controls-draft.html).

## Related reading
- [Kimi K3.1 Pro: Moonshot's open-weight model](/blog/kimi-k3-1-pro-open-weights.html)
- [MiniMax M3.1 Flash open weights and licence](/blog/minimax-m3-1-flash-open-weights.html)
- [AI API pricing explained](/blog/ai-api-pricing-guide.html)
- [China's draft AI export controls](/blog/china-ai-export-controls-draft.html)
- [The best AI coding agents for builders in 2026](/blog/best-ai-coding-agents.html)

## Sources
- [IT Home: Tencent Hunyuan Hy4 official release (Chinese)](https://www.ithome.com/1/022/035.htm)
- [OpenRouter: Tencent Hy4 pricing and providers](https://openrouter.ai/tencent/hy4)
- [Phoenix (ifeng): Hy4 final version, finance test score 3.04 (Chinese)](https://original.ifeng.com/c/8xmDr7Kj29U)
- [Tencent: Tencent releases and open-sources Hy4 preview](https://www.tencent.com/tencent-releases-and-open-sources-tencent-hy4-preview/)

## FAQ
### What is Tencent Hy4?
Hy4 is Tencent's latest flagship language model, released in its final version on 4 November 2026. It adds image understanding and computer use to the August preview, and has a 1M-token context window.

### How much does the Hy4 API cost?
On OpenRouter the launch price is $0.417 per million input tokens and $1.251 per million output tokens, with cache reads at $0.021. That is 50% off a list price of $0.834 and $2.501.

### Is Hy4 open source?
Not yet for the final version. Tencent says it will release the weights soon and has not given a date. The earlier Hy4 preview weights are public.

### Is Hy4 better than Kimi K3.1 Pro?
On Tencent's own 579-task finance test it scored 3.04 against 2.68 for Kimi K3.1 Pro, but that is a vendor benchmark. Test both on your own tasks before choosing.

### Hy4 kya hai?
Hy4 Tencent ka naya AI model hai (4 November 2026). Isme pehli baar image samajhne aur computer chalane ki ability hai, aur 1M token context hai. Weights abhi release nahi hue, Tencent ne "jaldi" release karne ko kaha hai.
