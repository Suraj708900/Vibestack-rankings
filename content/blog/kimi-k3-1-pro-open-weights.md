title: Kimi K3.1 Pro: Moonshot's Open-Weight Model, Pricing and Benchmarks
keyword: kimi k3.1 pro
secondary: kimi k3.1 pro pricing, kimi k3.1 pro benchmarks, kimi k3.1 release date, kimi k3.1 open weights, kimi k3.1 pro highspeed, moonshot ai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Moonshot AI launched Kimi K3.1 Pro on 23 October 2026, a 1M-context model with weights due by 4 November. Pricing, benchmarks, API setup and what to check before switching.
category: ai-apis
cover: us-XncGiwY8F2M
cover_alt: White clouds drifting across a blue daytime sky
cover_credit: Photo by Mahdi Soheili on Unsplash
cover_source: https://unsplash.com/photos/white-clouds-and-blue-sky-during-daytime-XncGiwY8F2M?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Kimi K3.1 Pro: Pricing, Benchmarks and Open Weights Date
seo_description: Kimi K3.1 Pro costs $2/$10 per million tokens, has 1M context and gets open weights by 4 Nov. Benchmarks, API setup and what builders should check first.
schema_type: NewsArticle
date: 2026-10-24
published_at: 2026-10-24T08:45:00+05:30
author: Suraj Kumar
---
**Kimi K3.1 Pro** is the new flagship model from Beijing-based Moonshot AI, launched on **23 October 2026**. It has a **1-million-token context window**, it is cheaper than Kimi K3, and Moonshot says the full **open weights will be published by 4 November**. Independent testers at Artificial Analysis already rank it fourth in the world on their Intelligence Index, which would make it the strongest open-weight model once the weights are out.

## What Moonshot released

According to the [Kimi K3.1 Pro tech blog](https://www.kimi.ai/blog/kimi-k3-1-pro) and the [API quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart), K3.1 Pro is a post-trained version of Kimi K3 with much more reinforcement learning compute. Moonshot calls it its "most capable 3T-class open-weight model to date". Alongside it comes **K3.1 Pro Highspeed**, which Moonshot says runs 2-3x faster.

You can use it today in the Kimi app, Kimi Code and through the API with the model IDs `kimi-k3.1-pro` and `kimi-k3.1-pro-highspeed`.

## Key specs and pricing

| Detail | Kimi K3.1 Pro |
|---|---|
| Size | 2.8T total parameters, 104B active ([Artificial Analysis](https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks)) |
| Context window | 1M tokens, max output up to 1,048,576 tokens |
| Input | Text, images and video (via file upload) |
| Price | $2 input / $10 output per 1M tokens, $0.20 cache hit |
| Highspeed price | $4 / $20 per 1M tokens ([OpenRouter](https://openrouter.ai/moonshotai/kimi-k3.1-pro)) |
| Open weights | Promised by 4 November 2026; not published at launch |
| API access | Unlocked after a minimum $1 top-up; OpenAI-compatible endpoint |

Artificial Analysis says these prices are **33% lower than Kimi K3** on input, output and cache rates. It also notes that K3.1 Pro uses about 14% more output tokens per task, so the real cost per task ended up roughly equal to K3 at about $1.98 on its benchmark suite.

## Benchmarks: Moonshot's numbers vs independent tests

Benchmarks published by a model's own maker should be read with care, so here are both views side by side:

| Benchmark | Result | Who measured |
|---|---|---|
| Artificial Analysis Intelligence Index | 55 (4th overall; K3 scored 44) | Artificial Analysis |
| Terminal-Bench 4.0 | 67%, highest of any model they tested | Artificial Analysis |
| GDPval-AA (real work tasks) | 1,846 Elo, 3rd place | Artificial Analysis |
| AA hallucination rate | Fell from 53% to 44% | Artificial Analysis |
| Claim-level hallucination (user-flagged prompts) | 23.35% (K3) to 6.85% | Moonshot, internal stress test |
| xdev-bench-hard (cyber exploits) | 81.0% shipped, vs 90.5% before cyber data removal | Moonshot, internal |

Only three models scored higher on the Intelligence Index: Claude Opus 5.5, Claude Sonnet 5.5 and Muse Wonder Full.

## Moonshot removed cyber training data on purpose

The most unusual part of the launch is a section on cybersecurity. Moonshot says it noticed vulnerability-hacking skill rising as it scaled training, traced it to cyber content in its general data, and **removed that data** from the open-weight version. On its internal exploit benchmark, the unfiltered checkpoint solved 90.5% of tasks and the released model 81.0%. Moonshot says K3.1 Pro still trails frontier closed models that have been public for at least three months on cyber tasks. That is a deliberate choice not to push the open-weight frontier on offensive hacking.

## How to try it

The API works with the OpenAI SDK. Point the client at `https://api.moonshot.ai/v1`, set `model="kimi-k3.1-pro"`, and you can choose `reasoning_effort` of `low`, `high` or `max` (the default). A few limits to know from the docs:

- Thinking mode is always on. You can lower the effort but not switch it off.
- Temperature, top_p and penalties are fixed, so remove them from your requests.
- Images must be sent as base64 or uploaded files, not public URLs.
- Moonshot says its built-in web search tool is being updated and is not recommended for production for now.

If you already route models through [OpenRouter](/blog/openrouter-guide.html), K3.1 Pro is listed there too, which makes A/B testing against your current model easy.

## What it means for builders

**Our take:** K3.1 Pro is a big deal for anyone paying frontier prices for coding agents. A model that tops Terminal-Bench at $2/$10 per million tokens puts real pressure on closed models, and open weights in two weeks mean you could self-host or fine-tune it later. But a 2.8T-parameter model is not something you will run on a laptop; for most small teams, "open weights" will mean cheaper third-party hosting, not local use.

Before switching, test it on your own tasks, watch output token counts (it thinks a lot at `max`), and keep a fallback model ready. Our [AI API pricing guide](/blog/ai-api-pricing-guide.html) shows how to estimate cost per task rather than per token, and the [Kimi tool page](/t/kimi.html) tracks Moonshot's products. For the last big Chinese open-weight release, see our [MiniMax M3.1 Flash coverage](/blog/minimax-m3-1-flash-open-weights.html).

## Sources

- [Kimi: K3.1 Pro tech blog](https://www.kimi.ai/blog/kimi-k3-1-pro)
- [Kimi API Platform: K3.1 Pro quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart)
- [Artificial Analysis: Kimi K3.1 Pro launch benchmarks](https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks)
- [MarkTechPost: Moonshot AI releases Kimi K3.1 Pro](https://www.marktechpost.com/2026/10/23/moonshot-ai-kimi-k3-1-pro-open-weight-model/)
- [OpenRouter: Kimi K3.1 Pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro)

## FAQ

### What is the Kimi K3.1 Pro release date?

Moonshot AI launched Kimi K3.1 Pro on 23 October 2026 in the Kimi app and API. The full open weights are promised by 4 November 2026.

### How much does Kimi K3.1 Pro cost?

The API costs $2 per million input tokens, $10 per million output tokens and $0.20 per million cached input tokens. The faster Highspeed version costs $4 and $20. You need a minimum $1 top-up to unlock it.

### Is Kimi K3.1 Pro open source?

Moonshot calls it an open-weight model and says the weights will be released by 4 November 2026. At launch, the weights and licence were not yet published, so check the licence terms before planning commercial self-hosting.

### How good are the Kimi K3.1 Pro benchmarks?

Artificial Analysis scored it 55 on its Intelligence Index, fourth overall behind Claude Opus 5.5, Claude Sonnet 5.5 and Muse Wonder Full, and measured 67% on Terminal-Bench 4.0, the highest it has recorded.

### Can I run Kimi K3.1 Pro locally?

Not realistically on consumer hardware. With 2.8 trillion total parameters, it needs a multi-GPU server even after quantisation. Most developers will use the API or third-party hosts once the weights are released.
