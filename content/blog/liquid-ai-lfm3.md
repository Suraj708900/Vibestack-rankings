title: LFM3: Liquid AI's Open-Weight 2B Models for Text, Vision and Audio
keyword: lfm3
secondary: liquid ai lfm3, lfm3 1.7b, lfm3 model, lfm3 gguf, lfm3 ollama, lfm3 vl 2b, lfm3 audio, liquid ai d1, small language model on device
intent: news
cluster: News
pillar: /blog/best-tools-to-run-llms-locally.html
description: LFM3 is Liquid AI's new family of six open-weight 2B models for text, vision, audio and omni. Sizes, 256K context, how to run it in Ollama and the license.
category: ai-apis
cover: us-tTurhPw9bwQ
cover_alt: A close-up of a computer chip on a printed circuit board
cover_credit: Photo by Bermix Studio on Unsplash
cover_source: https://unsplash.com/photos/a-close-up-of-a-computer-chip-on-a-printed-circuit-board-tTurhPw9bwQ?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: LFM3 by Liquid AI: Models, 256K Context, Ollama, License
seo_description: LFM3 is Liquid AI's new family of six open-weight 2B models for text, vision, audio and omni. Sizes, 256K context, how to run it in Ollama and the license.
schema_type: NewsArticle
date: 2026-10-29
published_at: 2026-10-29T12:25:00+05:30
author: Suraj Kumar
---
**LFM3 is the new generation of Liquid AI's small foundation models, released on 27 October 2026 as six open-weight models of about 2 billion parameters each.** They cover text, vision, audio, "omni" (all three together) and two "decision" models, and all of them branch from one shared backbone, LFM3-1.7B-Base ([Liquid AI blog](https://www.liquid.ai/blog/lfm3)). The text model fits in about 1 GB at 4-bit precision and has a 256K-token context window, so it is aimed squarely at phones, laptops and private servers rather than the cloud.

The weights are on [Hugging Face](https://huggingface.co/collections/LiquidAI/lfm3), and since Ollama's [v0.40.13 release](https://github.com/ollama/ollama/releases/tag/v0.40.13) on 28 October, LFM3 runs in Ollama on Linux and Windows as well as Apple silicon. [AIdapted](https://aidapted.ro/en/articles/ai-news-october-29-2026/) and The Neuron newsletter also covered the release. We have not benchmarked LFM3 ourselves; performance claims below are Liquid AI's.

## The six LFM3 models

| Model | What it does (per Liquid AI) |
| --- | --- |
| LFM3-1.7B | Text model, 256K context, about 1 GB at 4-bit |
| LFM3-VL-2B | Vision-language model, now with video input |
| LFM3-Audio-2B | Voice chat, tool calls and reasoning in 18 languages |
| LFM3-Omni-2B | Combines vision, audio and language in one model |
| d1-2B | Decision model: typed outputs and calibrated probabilities in one pass |
| d1-Omni-2B | Decision model that also takes audio input |
| LFM3-1.7B-Base | The base model, for your own post-training |

The Hugging Face collection also lists GGUF, ONNX, MLX, FP8 and NVFP4 variants.

## What is new compared with LFM2

- **A "tri-hybrid" architecture.** Liquid AI says LFM3 mixes gated short convolutions, sliding-window attention and global attention, trained on 22 trillion tokens.
- **More capability per parameter.** The company says LFM3-1.7B beats its earlier LFM2.5-2.6B while using 35% fewer parameters, and that LFM3-VL-2B is competitive with much larger models such as Gemma 4 12B. These are Liquid AI's own benchmarks.
- **Fine-tuning on one GPU.** Liquid AI says every model can be fine-tuned on a single GPU.
- **Runs on common runtimes from day one:** llama.cpp, MLX, vLLM and SGLang, plus the Liquid Playground and API.

## How to run LFM3 locally

The quickest path is Ollama: update to v0.40.13 or later and pull the model from the [Ollama LFM3 library page](https://ollama.com/library/lfm3); there are also separate `lfm3-audio` and `lfm3-omni` entries for speech. If you prefer a desktop app, the GGUF files work with llama.cpp-based tools. Our guide to the [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html) compares Ollama, LM Studio and others.

## Is LFM3 free for commercial use?

The weights are free to download, but LFM3 is **not under a standard open-source licence like Apache 2.0**. The Hugging Face model card lists Liquid AI's own "LFM 1.0" licence. Read that licence before you ship LFM3 inside a paid product, especially if your company is large.

## What it means for builders

- **Private, offline AI gets cheaper.** A 1 GB text model with 256K context can run a local agent on a laptop with no API bill. See our [local LLM hub](/open-source/local-llm/) and the [Ollama tool page](/t/ollama.html).
- **Pick the small model per job.** Instead of one big model, you can fine-tune a 2B model for one task, such as classifying support tickets with d1-2B.
- **Compare before you switch.** If you already use a small open model, test it against LFM3 on your own prompts; our posts on [Recursive Flint](/blog/recursive-flint-local-coding-model.html) and [whether Qwen is safe](/blog/is-qwen-safe.html) cover other local options.

## Sources

- [Liquid AI: Introducing LFM3](https://www.liquid.ai/blog/lfm3)
- [Hugging Face blog: LFM3 by Liquid AI](https://huggingface.co/blog/LiquidAI/lfm3)
- [Hugging Face: LFM3 collection](https://huggingface.co/collections/LiquidAI/lfm3)
- [Ollama v0.40.13 release notes on GitHub](https://github.com/ollama/ollama/releases/tag/v0.40.13)
- [AIdapted: AI News October 29, 2026](https://aidapted.ro/en/articles/ai-news-october-29-2026/)

## FAQ

### What is LFM3?
LFM3 is Liquid AI's third generation of Liquid Foundation Models: six open-weight models of about 2 billion parameters for text, vision, audio, omni and decision tasks, released on 27 October 2026.

### Can I run LFM3 in Ollama?
Yes. Ollama v0.40.13, released on 28 October 2026, runs LFM3 models on Linux, Windows and Apple silicon, including the lfm3-audio and lfm3-omni speech models.

### What is the context window of LFM3-1.7B?
Liquid AI says the LFM3-1.7B text model supports a 256K-token context window and fits in about 1 GB at 4-bit precision.

### Is LFM3 open source?
It is open-weight: you can download, fine-tune and run it. The licence is Liquid AI's own LFM 1.0 licence rather than a standard open-source licence, so check its terms for commercial use.
