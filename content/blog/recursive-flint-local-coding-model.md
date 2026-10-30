title: Recursive Releases Flint, a Free Local Coding Model It Says Was Largely Built by AI
keyword: recursive flint
secondary: flint coding model, recursive flint hugging face, local coding model 2026, eureka machine, flint ollama
intent: news
cluster: News
pillar: /category/coding-agents.html
description: Recursive released Flint on 21 October 2026, a 40B mixture-of-experts coding model with 2.5B active parameters that runs on a laptop, under Apache 2.0 on Hugging Face.
category: coding-agents
cover: p-11086520
cover_alt: Streak of light crossing a dark night sky
cover_credit: Photo via Pexels
cover_source: https://www.pexels.com/photo/11086520/
cover_license: Pexels License (free to use, no attribution required) https://www.pexels.com/license/
seo_title: Recursive Flint: Free Local Coding Model (Apache 2.0)
seo_description: Recursive released Flint on 21 Oct 2026, a 40B MoE coding model with 2.5B active parameters that runs on a laptop under Apache 2.0. Specs and how to try it.
schema_type: NewsArticle
date: 2026-10-22
published_at: 2026-10-22T08:06:00+05:30
author: Suraj Kumar
updated: 2026-10-30
updated_at: 2026-10-30T14:30:00+05:30
---
On **21 October 2026**, AI startup Recursive released **Flint**, a free coding model designed to run on your own laptop. Recursive says its automated research system, the Eureka Machine, helped build nearly every part of it.

## What happened

According to [Recursive's announcement](https://recursive.com/updates/introducing-recursive-flint), Flint is a mixture-of-experts model with 40 billion total parameters that activates 2.5 billion per token, built from scratch by a small team "of people and agents" in under four months. The weights are on [Hugging Face](https://huggingface.co/RecursiveSI/flint) under the Apache 2.0 licence. [TechCrunch](https://techcrunch.com/2026/10/21/recursive-launches-flint-a-laptop-coding-model-it-says-was-largely-built-by-ai/) notes the company is led by former Salesforce chief scientist Richard Socher and emerged from stealth in May with $650 million in funding.

## Key details

| Item | Details (per Recursive) |
|---|---|
| Size | 40B total parameters, 2.5B active per token (MoE) |
| Context | Up to 512k tokens; Recursive recommends staying within 256k |
| Speed | Over 125 tokens/s on an M4 Pro MacBook Pro, over 150 tokens/s on a 64GB NVIDIA RTX Spark (short contexts) |
| Benchmarks | Recursive says it leads MoE models under 50B on SWE-Bench Pro v2, Terminal-Bench 2.1 and SWE-Bench Verified (vendor's own results) |
| Licence | Apache 2.0 |
| Runs with | llama.cpp, Ollama, Unsloth, LM Studio, vLLM, SGLang, plus Recursive's own `rec` engine |

Recursive itself says Flint "may need more guidance" than large closed coding models and suggests breaking big tasks into smaller steps.

## What it means for builders

- **A real offline option.** You can code without sending your repo to a cloud API and without per-token fees. See our [local LLM guide](/open-source/local-llm/) and tool pages for [Ollama](/t/ollama.html) and [LM Studio](/t/lm-studio.html).
- **Benchmarks are the vendor's.** Test it on your own tasks before swapping out a paid assistant; our [coding agents comparison](/blog/best-ai-coding-agents.html) and [prompt tips for coding agents](/blog/prompt-tips-for-coding-agents.html) help.
- **AI-built AI is arriving.** Flint is an early public example of a lab using automated research to build a model, a trend worth watching alongside safety debates.

## Sources

- [Recursive: Introducing Flint](https://recursive.com/updates/introducing-recursive-flint)
- [Hugging Face: RecursiveSI/flint](https://huggingface.co/RecursiveSI/flint)
- [TechCrunch: Recursive launches Flint](https://techcrunch.com/2026/10/21/recursive-launches-flint-a-laptop-coding-model-it-says-was-largely-built-by-ai/)
- [WIRED: Flint hands-on](https://www.wired.com/story/recursive-self-improvement-flint-latest-model-scary-good/)

**Related reading:** [Best Tools to Run LLMs Locally](/blog/best-tools-to-run-llms-locally.html) and [Claude Code Alternatives: Free, Open-Source and Local Options](/blog/claude-code-alternatives.html).

## FAQ

### Is Recursive Flint free?

Yes. Recursive released the weights on Hugging Face under the Apache 2.0 licence, which allows free use and modification.

### Can Flint run on a laptop?

Recursive says it generates over 125 tokens per second on an M4 Pro MacBook Pro. TechCrunch notes WIRED tested it on a Mac with 48GB of memory.

### Does Flint work with Ollama?

Recursive lists llama.cpp, Ollama, Unsloth, LM Studio, vLLM and SGLang as supported, plus its own `rec` engine for M4 Pro and M5 Macs.

### How good is Flint at coding?

Recursive says it leads MoE models under 50 billion parameters on several agentic coding benchmarks. These are the company's own results, and it says Flint may need more guidance than larger closed models.
