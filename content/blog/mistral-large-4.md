title: Mistral Large 4 Open Weights: Le Chonk Specs, Price and License
keyword: mistral large 4
secondary: mistral large 4 le chonk, mistral large 4 weights, mistral large 4 benchmarks, mistral large 4 parameters, mistral large 4 openrouter, mistral large 4 architecture, mistral large 4 release date
intent: news
cluster: News
pillar: /blog/best-tools-to-run-llms-locally.html
description: Mistral Large 4 (Le Chonk) is now open weight: 1T parameters, 49B active, 1M context, three reasoning modes. Specs, benchmarks, price, license and hardware.
category: ai-apis
cover: us-STczlVcH100
cover_alt: Eiffel Tower during night time
cover_credit: Photo by Kiarash Mansouri on Unsplash
cover_source: https://unsplash.com/photos/eiffel-tower-during-night-time-STczlVcH100?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Mistral Large 4 Open Weights: Specs, Price and License
seo_description: Mistral Large 4 (Le Chonk) is now open weight: 1T parameters, 49B active, 1M context, three reasoning modes. Specs, benchmarks, price, license and hardware.
schema_type: NewsArticle
date: 2026-10-30
published_at: 2026-10-30T08:30:00+05:30
author: Suraj Kumar
---
**Mistral Large 4, the French lab's 1-trillion-parameter model nicknamed "Le Chonk", is now open weight.** On 29 October 2026 Mistral released the downloadable weights of an improved version of the model it first showed in public preview earlier in October, after three more weeks of reinforcement learning focused on coding and defensive cybersecurity ([Mistral](https://mistral.ai/news/mistral-large-4-oss/)). Anyone can now download it from [Hugging Face](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B), run it on their own servers, or use it through Mistral's API and OpenRouter.

The benchmark numbers below are Mistral's own or the third-party scores Mistral quotes; we have not tested the model ourselves.

## What happened

Mistral calls the new release the best open-weight model for coding. Compared with the October preview, it says Terminal-Bench 4.0 rose 13 points to 41% while output tokens fell 30%, and on the Artificial Analysis Coding Agent Index it scores 48%, roughly level with GLM-5.3 while using 47% fewer tokens per task. It also reports 19.7% on Cognition's private FrontierCode 2.0 test, 84.5% on BrowseComp for web browsing and 73.3% on the FinWorkBench (Finch) finance test ([Mistral](https://mistral.ai/news/mistral-large-4-oss/)).

On security, Mistral says the model scores 51% on the Artificial Analysis Cyber Index, refuses 96.6% of malicious cyber requests on average and resists 97.1% of attacks on the B3 agent security benchmark, up from 93.3% in the preview. Mistral also admits it saw "potential for uplift" for real attacks in live traffic and is tightening its guardrails. A separate, more permissive cybersecurity variant is in preview only for vetted partners such as Orange Cyberdefense.

## Key details

- **Size:** about 1 trillion total parameters with 49B active per token (52B counting embeddings). It is a mixture-of-experts model with 128 routed experts, 4 active per token, plus one shared expert ([Hugging Face blog](https://huggingface.co/blog/mistral-large4)).
- **Context and input:** a 1M-token context window, text and image input, text output, and more than 160 languages.
- **Reasoning modes:** low, medium and high (the default). Low replaces the old "none" mode, so you can trade quality for cost per request.
- **Formats:** FP8 and NVFP4 checkpoints from Mistral, with community GGUF files for llama.cpp. Day-0 support landed in [transformers v5.22.0](https://github.com/huggingface/transformers/releases/tag/v5.22.0), vLLM and SGLang.
- **Where to use it:** Mistral Studio, the Mistral API, OpenRouter, Microsoft Foundry (the first cloud to offer it) and NVIDIA-hosted endpoints and NIM containers.
- **API price:** $0.70 per million input tokens, $0.07 per million cached input tokens and $2.10 per million output tokens.
- **Training:** trained from scratch in Europe on about 3,800 NVIDIA Grace Blackwell GPUs ([Mistral preview post](https://mistral.ai/news/mistral-large-4)).

## The license, in plain words

Mistral Large 4 uses the **Mistral Ecosystem Open-Weight License**, a modified MIT license. You can use, modify, fine-tune and sell products built on it. The one condition: a business that runs a Model-as-a-Service offering, meaning it sells hosted access to the model itself, needs a separate commercial license from Mistral first. Using it inside your company, or as a feature inside your own app, does not need that extra license. Always read the full license text on the model card before you ship.

## Can you run it yourself?

Only with serious hardware. At 1 trillion parameters, even the FP8 weights need on the order of a terabyte of GPU memory, so this is a multi-GPU server model, not a laptop model. For most small teams in India the practical route is the API or OpenRouter, while companies with data-residency rules can self-host on rented GPU clusters. If you want something you can run on your own machine, see our guide to the [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html) and pick a smaller open model.

## What it means for builders

- **Cheaper coding agents.** If Mistral's token-efficiency claims hold up, the same agent task costs fewer output tokens, which matters more than the headline price. Test it on your own repo before switching; see our list of [best AI coding agents](/blog/best-ai-coding-agents.html).
- **A serious non-US, non-Chinese option.** For banks, governments and regulated companies that want a model they can inspect and host in their own region, an open trillion-parameter model trained in Europe is a real alternative.
- **Security teams get a defensive model they can self-host.** Vulnerability triage and patching without sending source code to an outside API is the main pitch.
- **Mistral is also busy elsewhere:** earlier this month it partnered with NVIDIA on [AI for industrial engineering](/blog/mistral-nvidia-ai-industrial-engineering.html). For the wider open-weight race, compare [Kimi K3.1 Pro open weights](/blog/kimi-k3-1-pro-open-weights.html).

## Sources

- [Mistral: Mistral Large 4 (Le Chonk) is now open weight](https://mistral.ai/news/mistral-large-4-oss/)
- [Mistral: Mistral Large 4 public preview](https://mistral.ai/news/mistral-large-4)
- [Hugging Face: Welcome Le Chonk, Mistral Large 4 on Hugging Face](https://huggingface.co/blog/mistral-large4)
- [Hugging Face model card: Mistral-Large-4-1T-A52B](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
- [GitHub: transformers v5.22.0 release notes](https://github.com/huggingface/transformers/releases/tag/v5.22.0)

## FAQ

### What is Mistral Large 4 Le Chonk?
Le Chonk is the nickname of Mistral Large 4, Mistral's flagship model with about 1 trillion parameters (49B active). It takes text and images, has a 1M-token context and three reasoning modes, and its weights were released on 29 October 2026.

### Mistral Large 4 ke weights free hain kya?
Haan. Weights Hugging Face par free download ke liye hain aur commercial use allowed hai. Sirf woh companies jo model ko hi hosted service (Model-as-a-Service) ki tarah bechti hain, unhe Mistral se alag commercial license lena hoga.

### How much does the Mistral Large 4 API cost?
$0.70 per million input tokens, $0.07 per million cached input tokens and $2.10 per million output tokens on Mistral's API. OpenRouter and cloud providers may price it differently.

### How many parameters does Mistral Large 4 have?
About 1 trillion in total, with 49B active per token (52B including embeddings), using 128 routed experts with 4 active plus one shared expert.
