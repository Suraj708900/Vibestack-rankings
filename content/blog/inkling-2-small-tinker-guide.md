title: Inkling 2 Small on Tinker: Real Cost per Task, Token Use and What to Expect Before the Open Weights
keyword: inkling 2 small
secondary: inkling 2 small tinker, thinking machines inkling pricing
intent: informational
cluster: Open models
pillar: /blog/best-ai-coding-agents.html
description: Inkling 2 Small from Thinking Machines is on Tinker now, with Apache 2.0 weights planned. Token prices, the real cost per task, heavy token use and limits.
category: open-models
cover: us-fPkvU7RDmCo
cover_alt: MacBook screen showing lines of code, illustrating running and fine-tuning Inkling 2 Small on Thinking Machines' Tinker
cover_credit: Photo by Caspar Camille Rubin on Unsplash
cover_source: https://unsplash.com/photos/macbook-pro-with-images-of-computer-language-codes-fPkvU7RDmCo?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Inkling 2 Small on Tinker: Cost per Task and Token Use
seo_description: Inkling 2 Small from Thinking Machines is on Tinker now, with Apache 2.0 weights planned. Token prices, the real cost per task, heavy token use and limits.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-inkling-2-small-tinker-guide.html)*

**Thinking Machines Lab introduced Inkling 2 Small on 5 November 2026: a mixture-of-experts model with 594B total and 17B active parameters, image input and adjustable effort. It launched with closed weights on Tinker and Tinker Playground, and the lab says it intends to publish full weights under Apache 2.0 after external safety testing and red-teaming.** The cheap-looking token price hides an important detail, so here is what it actually costs to run and what the lab itself lists as weaknesses.

## Where you can use it today

You can chat with it in Tinker Playground, or sample and fine-tune it on Tinker; fine-tuned checkpoints become downloadable when the weights are released. The lab's post said "next week", while Artificial Analysis lists the weights date as unconfirmed, so do not plan a self-hosted deployment around a specific day. Other platforms are expected "in the coming weeks".

![Timeline for Inkling 2 Small: launch on Tinker, weights after safety testing, more platforms later](/img/blog/inkling-2-small-timeline.svg)
*Release stages as stated by Thinking Machines; dates after launch are not confirmed. Illustration, not a screenshot.*

## The price, and why per-task cost matters more

Artificial Analysis lists $0.30 per million input tokens, $1.00 per million output tokens and $0.03 per million cached input tokens. That sounds very cheap, but the model thinks at length: about 150K output tokens per Intelligence Index task, roughly four times Inkling Small's ~37K and far more than Claude Sonnet 5.5 (medium) at ~31K.

![Artificial Analysis cost per Intelligence Index task: Inkling Small $0.20, Inkling 2 Small $1.18, Gemini 3.8 Flash high $7.77, Claude Sonnet 5.5 medium $10.02](/img/blog/inkling-2-small-cost-per-task.svg)
*Figures from Artificial Analysis, 5 November 2026. Illustration, not a screenshot.*

The result is $1.18 per Index task: almost six times Inkling Small's $0.20, but well below $7.77 for Gemini 3.8 Flash (high) and $10.02 for Claude Sonnet 5.5 (medium), with a similar Index score of 31. If you budget by token price alone, you will underestimate. Measure output tokens on your own tasks and try lower effort settings for easy work.

## What it is good at

Artificial Analysis reports big agentic gains over Inkling Small, such as FrontierCode 2.0 rising from 5% to 25%, and a hallucination rate down from 61% to 27%, mainly because it declines more questions (attempt rate 53%). The lab showcases long-horizon autoresearch: in one demo the model fine-tuned Qwen3.5-4B for time-series forecasting on Tinker on its own, finishing in about 4 hours 17 minutes and spending $426 of a $500 budget. The lab also tested early checkpoints on OpenCode under the name Fledge-Alpha.

## Known limits

Thinking Machines says the model is not the most succinct communicator, does not always pick the best tool in codebases with many skills, is less polished for chat, and does not accept audio. Use it for agent and fine-tuning work, not as a drop-in chatbot.

For alternatives, see [Kimi K3.1 Pro open weights](/blog/kimi-k3-1-pro-open-weights.html), the [Recursive Flint local coding model](/blog/recursive-flint-local-coding-model.html) and our [best AI coding agents](/blog/best-ai-coding-agents.html) list.

## Sources

- [Introducing Inkling 2 Small, Thinking Machines Lab (5 Nov 2026)](https://thinkingmachines.ai/news/inkling-2-small/)
- [Thinking Machines Inkling 2 Small, Artificial Analysis (5 Nov 2026)](https://artificialanalysis.ai/articles/thinking-machines-releases-inkling-2-small-highest-scoring-open-weights-model-outside-of-chinia-upon-weights-release-it)

## FAQ

### Are Inkling 2 Small's weights open?
Not yet. It launched with closed weights on Tinker; Thinking Machines plans an Apache 2.0 release after external safety testing.

### How much does Inkling 2 Small cost?
Artificial Analysis lists $0.30 input and $1.00 output per million tokens, and $1.18 per Intelligence Index task.

### Can I fine-tune it?
Yes, on Tinker. Checkpoints become downloadable when the weights are released.

### Does it support audio?
No. It accepts text and images.
