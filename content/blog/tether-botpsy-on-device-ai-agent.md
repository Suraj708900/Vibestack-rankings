title: Tether BotPsy: Open-Weight 0.8B On-Device AI Agent Model Beats Models 2.5x Its Size
keyword: tether botpsy
secondary: botpsy, qvac botpsy, tether ai, tether ai research, on device ai model, on device ai agent, botpsy gguf, botpsy kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Tether BotPsy is a free 0.8B open-weight model for on-device AI agents. It runs tool calls locally on phones and laptops and beats a 2B model on five of six tests.
category: ai-apis
cover: wm-hand-holding-smartphone
cover_alt: A hand holding a smartphone showing a social media post on the screen
cover_credit: Photo by Mictlancihuatl, CC BY-SA 4.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Hand_holding_Smartphone.jpg
cover_license: CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0
seo_title: Tether BotPsy: 0.8B On-Device AI Agent Model Explained
seo_description: Tether BotPsy is an open-weight 0.8B on-device AI model for tool calls on phones and laptops. Benchmarks, GGUF sizes, how to run it locally and its limits.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T15:53:00+05:30
author: Suraj Kumar
---
**Tether BotPsy is a small, free, open-weight language model built to act as a personal AI agent directly on your phone or laptop, without sending your emails or calendar to a cloud server.** Tether AI Research, the AI arm of the stablecoin company Tether, [released BotPsy on 11 November 2026](https://tether.io/news/tethers-800m-ai-agent-beats-models-2-5x-its-size-on-everyday-phone-tasks/) under its QVAC brand. It has just 0.8 billion parameters, is built on Alibaba's Qwen3.5-0.8B, and in Tether's own tests it beat Qwen3.5-2B-Think, a model 2.5 times its size, on five of six tool-use benchmarks. The weights are on [Hugging Face](https://huggingface.co/qvac/BotPsy-0.8B) under the Apache 2.0 licence.

## What BotPsy does
BotPsy is tuned for **function calling**: turning a request like "move my 4 pm meeting and tell the team" into the right sequence of tool calls. Tether lists domains such as web search, travel, shopping and finance, customer operations, device and vehicle control, files, calendar, email and messaging ([Hugging Face blog](https://huggingface.co/blog/qvac/botpsy)). In one ACEBench task Tether describes, a message failed because Wi-Fi was off and the inbox was full; BotPsy turned Wi-Fi on and freed space before sending, while its base model kept retrying the same failed action.

## Benchmark numbers (Tether's own tests)
These are vendor-reported scores from the [BotPsy technical blog](https://huggingface.co/blog/qvac/botpsy), run in thinking mode. Higher is better.

| Benchmark | BotPsy-0.8B | Qwen3.5-0.8B-Think (base) | Qwen3.5-2B-Think |
|---|---|---|---|
| BFCL v4 | 44.0 | 23.4 | 37.7 |
| ACEBench | 58.7 | 30.1 | 55.4 |
| τ-bench (avg) | 51.5 | 23.2 | 46.5 |
| ToolSandbox | 64.6 | 30.5 | 41.2 |
| BrowseComp-Plus | 4.5 | 1.9 | 2.8 |
| Claw-Eval | 46.5 | 39.3 | 48.9 |
| IFEval | 90.8 | 59.7 | 80.0 |

Tether also reports that BotPsy scored 86.1 on BFCL v4's hallucination tests, which check that it declines when no suitable tool exists, cut unsafe responses in automated red-teaming to 21% from its base model's 36%, and reached answers with about three times fewer reasoning tokens on GPQA Diamond. General knowledge still trails bigger models (GPQA Diamond 38.1 vs 59.9 for the 2B model), so it is meant to call tools for facts rather than answer from memory.

## Files and how to run it locally
| File | Size | Use |
|---|---|---|
| `botpsy-0.8b-bf16.gguf` | about 1.5 GB | Full precision |
| `botpsy-0.8b-q8_0.gguf` | about 0.81 GB | Near full quality, recommended by Tether |
| `botpsy-0.8b-q4_k_m-imat.gguf` | about 0.53 GB | Lowest memory |

File sizes are from the [GGUF repository](https://huggingface.co/qvac/BotPsy-0.8B-GGUFs). The GGUFs work with llama.cpp and Tether's QVAC SDK, and the safetensors version works with Hugging Face tooling. If you are new to local models, our guide to the [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html) walks through the main options.

## Limits to know
- **Small model, small tasks.** Tether says BotPsy is best for low to medium difficulty tasks, still makes mistakes and is not meant for high-stakes use.
- **Long instructions.** Its instruction following drops as instructions pile up over many turns, and it is weaker in lower-resource languages, according to the blog. Test Hindi or Hinglish prompts before relying on it.
- **What is not released.** Training data and training code are not included, and Tether has not announced a consumer assistant app, [Silicon Report](https://www.siliconreport.com/tether-unveils-botpsy-an-800m-parameter-on-device-ai-agent) notes.
- **Base model questions.** BotPsy inherits Qwen's architecture; if that matters to your compliance team, read our [Is Qwen safe?](/blog/is-qwen-safe.html) report.

## What it means for builders
- A sub-1 GB model that handles tool calls well makes private, offline assistants on mid-range Android phones more realistic, which suits Indian apps where data costs and privacy both matter.
- Compare it with other small local models we have covered, such as NVIDIA's [Nemotron 3.5 Bolt E4B](/blog/nvidia-nemotron-3-5-bolt-e4b.html) and webAI's [TwIL-8B](/blog/twil-8b-local-math-coding-guide.html), before picking one for an on-device agent.
- Keep a human confirmation step for anything that spends money or sends messages; a 0.8B model will misfire sometimes.

## Sources
- [Tether: Tether's 800M AI agent beats models 2.5x its size](https://tether.io/news/tethers-800m-ai-agent-beats-models-2-5x-its-size-on-everyday-phone-tasks/)
- [Hugging Face blog: BotPsy technical report](https://huggingface.co/blog/qvac/botpsy)
- [Hugging Face: qvac/BotPsy-0.8B model card](https://huggingface.co/qvac/BotPsy-0.8B)
- [Hugging Face: BotPsy GGUF files](https://huggingface.co/qvac/BotPsy-0.8B-GGUFs)
- [Silicon Report: Tether unveils BotPsy](https://www.siliconreport.com/tether-unveils-botpsy-an-800m-parameter-on-device-ai-agent)

## FAQ
### What is Tether BotPsy?
BotPsy is a 0.8-billion-parameter open-weight language model from Tether AI Research, released on 11 November 2026. It is built on Qwen3.5-0.8B and trained to call tools and complete multi-step tasks on personal devices.

### Is BotPsy free to use?
The weights are free to download from Hugging Face under the Apache 2.0 licence, in safetensors and GGUF formats. Tether's blog describes the release as for research and educational use, so check the licence file for your use case.

### Can BotPsy run on a phone?
Tether designed it for on-device use, and the quantised GGUF files are about 0.53 GB (Q4) and 0.81 GB (Q8), small enough for many phones and laptops. Speed will depend on your hardware.

### Is BotPsy better than bigger models?
In Tether's own benchmarks it beat Qwen3.5-2B-Think on five of six tool-use tests, but it scores lower on general knowledge. These are vendor results, not independent tests.
