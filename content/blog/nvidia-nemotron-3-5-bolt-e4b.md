title: Nemotron 3.5 Bolt E4B: NVIDIA's 4GB Local Model for Voice Agents and NPCs
keyword: nemotron 3.5 bolt e4b
secondary: nemotron 3.5 bolt, nvidia small language model, local llm 4gb vram, nemotron bolt ollama, gemma 4 e4b fine-tune, on-device ai agent
intent: news
cluster: News
pillar: /open-source/local-llm/
description: NVIDIA released Nemotron 3.5 Bolt E4B on 23 October 2026, an open small model that fits in about 4GB for voice assistants, game NPCs and robots. Specs, benchmarks, licence and how to run it.
category: ai-apis
cover: us-jXd2FSvcRr8
cover_alt: Close-up of a blue printed circuit board with chips and components
cover_credit: Photo by Umberto on Unsplash
cover_source: https://unsplash.com/photos/blue-circuit-board-jXd2FSvcRr8?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Nemotron 3.5 Bolt E4B: NVIDIA's 4GB Local Agent Model
seo_description: NVIDIA's Nemotron 3.5 Bolt E4B runs in about 4GB of VRAM for voice agents, NPCs and robots. Specs, benchmarks vs Qwen 3.5 4B, the licence and how to run it.
schema_type: NewsArticle
date: 2026-10-24
published_at: 2026-10-24T08:55:00+05:30
author: Suraj Kumar
---
NVIDIA has released **Nemotron 3.5 Bolt E4B**, a small open model built to run conversational AI agents locally in about **4GB of memory**. Announced on **23 October 2026** on the [NVIDIA Nemotron research site](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Bolt-E4B-4GB/), it is aimed at voice and device assistants, in-game characters (NPCs) and robot or IoT interfaces running on GeForce RTX cards, Jetson boards and DGX Spark.

If you build anything that needs a fast, private AI that talks and calls tools without a cloud API bill, this one is worth a look.

## What NVIDIA released

Bolt E4B is not trained from scratch. It takes Google's **Gemma 4 E4B** and adds NVIDIA's own post-training with reinforcement learning (using its open NeMo-RL and NeMo-Gym tools). NVIDIA says it focused on four things: natural multi-turn conversation, correct tool calls, following instructions and personas, and staying grounded in the context it is given.

| Detail | Nemotron 3.5 Bolt E4B 4GB |
|---|---|
| Base model | Gemma 4 E4B (instruction-tuned) |
| Memory | About 3.1-5.0GB VRAM in NVIDIA's tests (Q4_K_M quantisation) |
| Context window | 64k tokens |
| Languages | 35 supported, including Hindi |
| Modes | Reasoning on or off; a "conversational mode" for short, speech-ready replies |
| Extras | DFlash draft model for up to 21% faster generation |
| Licence | OpenMDW 1.1, per the [Hugging Face model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB) |
| Where to get it | Hugging Face (BF16 and 4GB Q4_K_M), plus an [Ollama library entry](https://ollama.com/library/nemotron-3.5-bolt) |

## How fast is it?

NVIDIA published speed numbers using llama.cpp at batch size 1 with a 3,000-token prompt and 50-token reply:

| Hardware | VRAM used | Time to first token | Speed |
|---|---|---|---|
| RTX 5070 (12GB) | 3.5GB | 548 ms | 133.4 tokens/s |
| RTX Spark (32GB) | 3.1GB | 930 ms | 67.0 tokens/s |
| Jetson AGX Orin (32GB) | 4.2GB | 3,687 ms | 24.0 tokens/s |
| Jetson Orin Nano (8GB) | 4.2GB | 5,785 ms | 15.5 tokens/s |

On a mid-range gaming GPU, that is fast enough for real-time voice. On the cheap Jetson Orin Nano, the nearly six-second wait before the first word means you would need to keep prompts short or cache context.

## Benchmarks: where it wins and where it doesn't

NVIDIA says Bolt E4B scores about **40% higher on average** than its previous Nemotron 3 Nano 4B and about 10% higher than other peers it tested, while producing up to **80% fewer output tokens** when reasoning is on. The detailed tables are more nuanced:

| Benchmark | Bolt E4B | Qwen 3.5 4B | Gemma 4 E4B |
|---|---|---|---|
| IHEval (instruction priority) | **84.8** | 60.6 | 67.0 |
| RoleMRC (staying in character) | **80.6** | 65.8 | 74.6 |
| When2Call-MT (when to call a tool) | **63.4** | 37.8 | 62.9 |
| Tau2-Bench (multi-turn customer tasks) | 55.1 | **75.1** | 38.5 |
| RULER 64K (long-context retrieval) | 87.0 | **95.1** | 86.5 |

All numbers are NVIDIA's own (BF16). The pattern: Bolt E4B is strongest at following rules, keeping a persona and knowing when to use a tool. Qwen 3.5 4B still does better on complex multi-step customer tasks and long-document retrieval. Pick based on your workload, not the headline average.

## How to try it

The quickest route is Ollama, which lists an `e4b` tag (plus BF16, Q8 and NVFP4 variants):

```bash
ollama run nemotron-3.5-bolt:e4b
```

Check the download size of the tag you pick, because the 4GB figure applies to NVIDIA's Q4_K_M build. LM Studio and llama.cpp users can use the GGUF files on Hugging Face. Our guide to the [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html) explains the options, and the [Ollama page](/t/ollama.html) has setup links.

## What it means for builders

**Our take:** Bolt E4B is one of the more practical releases this month for indie developers. A model that keeps a persona, calls tools sensibly and fits beside a game or app on an 8GB-12GB GPU opens up offline NPCs, private desktop assistants and robot interfaces with zero per-token cost. Hindi support also makes it interesting for Indian voice products.

Two cautions. First, the OpenMDW licence is not the same as Apache 2.0 or Gemma's terms, so read it before shipping a commercial product. Second, the benchmarks are NVIDIA's own; run your own conversations through it before committing. For coding work, a dedicated model such as [Recursive Flint](/blog/recursive-flint-local-coding-model.html) is a better fit, and NVIDIA's [OpenShell reference architecture](/blog/nvidia-openshell-reference-architecture-agents.html) shows how it thinks about running agents safely.

## Sources

- [NVIDIA Nemotron: Introducing Nemotron 3.5 Bolt E4B 4GB](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Bolt-E4B-4GB/)
- [Hugging Face: NVIDIA-Nemotron-3.5-Bolt-E4B-4GB model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB)
- [Hugging Face: NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- [Ollama library: nemotron-3.5-bolt](https://ollama.com/library/nemotron-3.5-bolt)
- [OpenMDW License 1.1](https://openmdw.ai/license/1-1/)

## FAQ

### What is Nemotron 3.5 Bolt E4B?

It is a small open language model from NVIDIA, released on 23 October 2026. It is built on Google's Gemma 4 E4B and tuned for conversational agents that talk naturally and call tools, such as voice assistants, game characters and robot interfaces.

### How much VRAM does Nemotron 3.5 Bolt E4B need?

NVIDIA's 4GB Q4_K_M version used 3.1GB to 5.0GB of memory in its tests, depending on hardware and context length. An 8GB GPU or Jetson Orin Nano 8GB can run it.

### Is Nemotron 3.5 Bolt E4B free for commercial use?

The weights are free to download under the OpenMDW 1.1 licence listed on Hugging Face. Read the licence terms yourself before commercial use, as they differ from common licences like Apache 2.0.

### Can I run Nemotron 3.5 Bolt with Ollama?

Yes. The Ollama library has a nemotron-3.5-bolt model with an e4b tag and several precision variants. Run `ollama run nemotron-3.5-bolt:e4b` to try it.

### Is Nemotron 3.5 Bolt better than Qwen 3.5 4B?

It depends on the task. In NVIDIA's own tests, Bolt E4B beats Qwen 3.5 4B on instruction priority, persona and deciding when to call tools, but Qwen 3.5 4B scores higher on multi-turn customer tasks and long-context retrieval.
