title: MiniMax Releases Open Weights for M3.1 Flash, but the Licence Has Commercial Conditions
keyword: minimax m3.1 flash open weights
secondary: minimax m3.1 flash hugging face, minimax community licence, m3.1 flash download, minimax open model, 428b moe
intent: news
cluster: News
pillar: /open-source/local-llm/
description: MiniMax published the M3.1 Flash weights on Hugging Face around 23 October 2026: a 428B mixture-of-experts model with 23B active parameters, under a licence with commercial conditions.
category: ai-apis
cover: p-11086520
cover_alt: Streak of light crossing a dark night sky
cover_credit: Photo via Pexels
cover_source: https://www.pexels.com/photo/11086520/
cover_license: Pexels License (free to use, no attribution required) https://www.pexels.com/license/
seo_title: MiniMax M3.1 Flash Open Weights: Specs and Licence
seo_description: MiniMax put M3.1 Flash weights on Hugging Face around 23 Oct 2026: a 428B MoE with 23B active and 1M context. What the licence allows and how to run it.
schema_type: NewsArticle
date: 2026-10-23
author: Suraj Kumar
published_at: 2026-10-23T12:15:00+05:30
updated: 2026-10-31
updated_at: 2026-10-31T14:30:00+05:30
---
MiniMax has published the weights of **MiniMax M3.1 Flash** on Hugging Face. The model launched on 19 October as an API-only release, and MiniMax said then that weights would follow. The Hugging Face repository was last updated on **23 October 2026**.

## What happened

The [model card on Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) describes M3.1 Flash as a native multimodal mixture-of-experts model for coding, agents, computer use and cybersecurity, with about 428 billion total parameters, 23 billion active per token, and a context window of up to 1 million tokens. In its [19 October launch post](https://www.minimax.io/blog/minimax-m31f), MiniMax said the model makes inference nearly three times faster than its predecessor and cuts usage cost for agent tasks by 70%, and priced the hosted API at $0.15 per million input tokens and $0.60 per million output tokens.

## Key details

| Item | Details (per MiniMax) |
|---|---|
| Size | About 428B total parameters, 23B active per token (MoE) |
| Inputs | Text, image and video in; text out |
| Context | Up to 1M tokens |
| Efficiency changes | Sparse attention throughout, quantization-aware training, DSpark speculative-decoding draft head |
| Recommended serving | SGLang, vLLM, TokenSpeed |
| Hosted API price | $0.15 input / $0.60 output / $0.015 cached input per 1M tokens |
| Licence | MiniMax's own licence (listed as "other" on Hugging Face) |

## The licence: read it before you ship

The [licence file](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/raw/main/LICENSE) grants free use for non-commercial purposes. For commercial use it asks you to display "Built with MiniMax M3.1-Flash" on a related website, interface or docs page. Products earning more than 20 million US dollars a year need prior written authorization from MiniMax; smaller ones need to send MiniMax a one-time notice by email. That is more restrictive than MIT or Apache 2.0, which models like [Recursive Flint](/blog/recursive-flint-local-coding-model.html) use.

## What it means for builders

- **Most people should still use the API.** A 428B model needs serious multi-GPU hardware. If you just want to call it, compare costs in our [AI API pricing guide](/blog/ai-api-pricing-guide.html) and the [MiniMax tool page](/t/minimax.html).
- **Self-hosting is now possible for teams with GPUs**, using vLLM or SGLang. For laptop-sized options, see our [local LLM guide](/open-source/local-llm/).
- **Benchmarks are MiniMax's own.** The model card lists 73.7% on DeepSWE v1.1 and 61.7 on OSWorld V2; test it on your own tasks.

## Sources

- [Hugging Face: MiniMaxAI/MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
- [Hugging Face: M3.1 Flash licence file](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/raw/main/LICENSE)
- [MiniMax: M3.1 Flash launch post](https://www.minimax.io/blog/minimax-m31f)
- [VentureBeat: MiniMax's M3.1 Flash on business benchmarks](https://venturebeat.com/technology/minimaxs-new-m3-1-flash-beats-deepseek-and-opus-5-on-a-key-business-benchmark-at-lower-cost-but-with-a-high-hallucination-rate)

**Related reading:** [Meta Muse Spark Open Weights](/blog/meta-muse-spark-open-weights.html), [Kimi K3.1 Pro: Pricing, Benchmarks and Open Weights](/blog/kimi-k3-1-pro-open-weights.html) and [Best Tools to Run LLMs Locally](/blog/best-tools-to-run-llms-locally.html).

## FAQ

### Is MiniMax M3.1 Flash open source?

The weights are downloadable, but the licence is MiniMax's own rather than an open-source licence like MIT. Non-commercial use is free; commercial use needs attribution and either a notice or, above 20 million US dollars in yearly revenue, written authorization.

### How do I download MiniMax M3.1 Flash?

The model card gives `hf download MiniMaxAI/MiniMax-M3.1-Flash --local-dir MiniMax-M3.1-Flash` and recommends SGLang, vLLM or TokenSpeed to serve it.

### Can I run M3.1 Flash on a laptop?

Not realistically. It has about 428 billion total parameters, so it needs data-centre GPUs. The hosted API is the practical route for most builders.

### How much does the M3.1 Flash API cost?

MiniMax lists $0.15 per million input tokens, $0.60 per million output tokens and $0.015 per million cached input tokens.
