---
title: "Ripple-65B Preview: How to Try Ricursive’s Open-Weight Agentic Coding Model"
description: "Ricursive’s Ripple-65B Preview is a 65B open-weight model for agentic coding. Where to try it, what it costs on OpenRouter and how to test it safely."
seo_title: "Ripple-65B Preview Guide: Try the Open Coding Model Cheaply"
seo_description: "Ricursive’s Ripple-65B Preview is a 65B open-weight model for agentic coding. Where to try it, what it costs on OpenRouter and how to test it safely."
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-fdGTi4IcaJc"
---

# Ripple-65B Preview: How to Try Ricursive’s Open-Weight Agentic Coding Model

Ripple-65B Preview is an open-weight coding model that Ricursive released on 4 November 2026. It is a 65-billion-parameter dense model, trained from scratch on 12 trillion tokens, with up to a 1 million-token context and an Apache 2.0 licence. Ricursive says it scores 80.5 on Terminal-Bench 2.1, ahead of much larger open models. This guide shows the cheapest way to try it, how to run a fair test on your own code, and what to watch out for. (Ricursive is a different company from Recursive, which makes the Flint model we covered earlier.)

Ricursive builds AI for chip design. Ripple is a general-purpose version of the model behind that platform, with light post-training focused on agentic coding, meaning tasks where a model runs commands, reads output and edits files in a loop. Three checkpoints are on Hugging Face: an instruct model in BF16, an experimental NVFP4 instruct model (MLP layers in NVFP4, attention in BF16) and a BF16 base model. Ricursive puts the full research cost at $32 million.

These are vendor-reported, self-run scores from Ricursive’s announcement.

It also reports 76.5 on SWE-bench Verified and 79.1 on SWE-bench Pro v2.0 Hard. It is not best at everything: it trails Muse Spark Open on DeepSWE 1.1 (44.3 vs 60.0) and MCP Atlas (71.67 vs 89.2), and MarkTechPost notes its 39.4 on SciCode is the lowest in Ricursive’s own table.

You do not need a datacenter. Ripple is served by OpenRouter, Together AI and GMI Cloud. On OpenRouter the model ID is ricursiveai/ripple-65b-preview, and its models API listed $0.20 per million input tokens and $0.60 per million output tokens when we checked on 5 November. OpenRouter uses an OpenAI-style API:

Running it yourself is harder. Ricursive quotes 250 tokens per second on two NVIDIA B200 GPUs at batch size 8, and says the experimental NVFP4 build can fit on an NVIDIA DGX Spark.

Our take: a 65B dense model that claims frontier-level terminal coding under Apache 2.0 is worth a cheap test through OpenRouter. Trust your own five-bug test more than the launch chart.

The weights are released under the Apache 2.0 licence on Hugging Face, in BF16 instruct, NVFP4 instruct and BF16 base versions.

OpenRouter’s models API listed $0.20 per million input tokens and $0.60 per million output tokens on 5 November 2026. Prices can change.

Not realistically. Ricursive targets datacenter GPUs for BF16 and says the experimental NVFP4 build can fit on an NVIDIA DGX Spark.

No. Ripple comes from Ricursive, a chip-design AI company. Flint is from a different company called Recursive.

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### Is Ripple-65B Preview open source?
The weights are released under the Apache 2.0 licence on Hugging Face, in BF16 instruct, NVFP4 instruct and BF16 base versions.

### How much does Ripple-65B Preview cost on OpenRouter?
OpenRouter’s models API listed $0.20 per million input tokens and $0.60 per million output tokens on 5 November 2026. Prices can change.

### Can I run Ripple-65B Preview on a laptop?
Not realistically. Ricursive targets datacenter GPUs for BF16 and says the experimental NVFP4 build can fit on an NVIDIA DGX Spark.

### Is Ripple the same as Recursive’s Flint model?
No. Ripple comes from Ricursive, a chip-design AI company. Flint is from a different company called Recursive.

## Sources

- https://www.ricursive.com/ripple
- https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- https://huggingface.co/ricursiveAI/Ripple-65B-Preview-NVFP4
- https://www.marktechpost.com/2026/11/04/ricursive-ripple-65b-preview-open-weight-model/
- https://openrouter.ai/api/v1/models
