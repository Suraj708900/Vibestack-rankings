---
title: "TwIL-8B: How to Run webAI’s New 8B Reasoning Model Locally for Math and Code"
description: "webAI’s TwIL-8B is an 8B reasoning model that fits in about 5 GB as a GGUF. How to run it with llama.cpp, which variant to pick, and its limits."
seo_title: "TwIL-8B Guide: Run webAI’s 8B Reasoning Model Locally"
seo_description: "webAI’s TwIL-8B is an 8B reasoning model that fits in about 5 GB as a GGUF. How to run it with llama.cpp, which variant to pick, and its limits."
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-OPpCbAAKWv8"
---

# TwIL-8B: How to Run webAI’s New 8B Reasoning Model Locally for Math and Code

TwIL-8B is a small open-weight reasoning model that webAI released on 4 November 2026. It has about 8.8 billion parameters, a 131,072-token context window, and a 4-bit GGUF file of just under 5 GB, so it can run on an ordinary laptop or a single consumer GPU. webAI built it on IBM’s Granite 4.2 8B and tuned it for step-by-step maths, coding and instruction following. This guide shows how to run it locally, which of its two variants to pick, and where it falls short.

According to the model card, TwIL-8B is a dense 8.79B-parameter model that handles English text only. It ships in two variants. Balanced is the default and sits at the root of the repository. Verbose lives in a verbose folder, thinks for longer and scores a little higher on some tests. Both are released under the webAI Non-Commercial License v1.0, so you can test and research with it but not put it into a paid product without talking to webAI.

All numbers below are vendor-reported by webAI and were measured on the full bf16 weights. Independent results were not available at the time of writing.

The strong points are competition maths (98.2 on MATH-500, 88.3 on AIME 2026) and coding (81.6 on LiveCodeBench for the verbose variant). It is weaker at broad science knowledge (70.2 on GPQA Diamond) and very hard questions (12.6 on HLE). webAI also says it uses about 19.5k tokens per AIME 2026 problem, compared with 31.2k for Qwen3.5-9B, which matters when you pay for every token in time or electricity.

1. Pick a file. For most laptops, the Q4_K_M GGUF (4.98 GiB) is the practical choice. It exists for both variants. The verbose variant also has Q8_0 (8.70 GiB) and F16 (16.38 GiB) builds.

2. Start a chat with llama.cpp. The model card gives this command:

The large -n value matters. Reasoning traces are long, and webAI recommends allowing up to 32,768 new tokens. If you cut the output short, the model may stop before it gives an answer.

3. Or use the full weights. On a bigger GPU, download only the balanced bf16 files from Hugging Face:

Then load them with Transformers and the default generation settings (temperature 1.0, top_p 0.95). The chat template also accepts enable_thinking=False and reasoning_effort="low" for faster replies, but webAI notes that both lower the scores.

Our take: TwIL-8B is a good free tutor and puzzle-solver to keep on your own machine. Treat the scores as claims until independent tests appear, and check every final answer.

The weights are free to download, but the webAI Non-Commercial License v1.0 allows non-commercial use only.

The Q4_K_M GGUF file is 4.98 GiB, and the full bf16 weights are 16.38 GiB, according to the model card. You also need room for the context.

No. The model card lists it as English, text-only.

No. They are reported by webAI and were measured on bf16 weights.

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### Is TwIL-8B free to use?
The weights are free to download, but the webAI Non-Commercial License v1.0 allows non-commercial use only.

### How much memory does TwIL-8B need?
The Q4_K_M GGUF file is 4.98 GiB, and the full bf16 weights are 16.38 GiB, according to the model card. You also need room for the context.

### Can TwIL-8B understand Hindi or images?
No. The model card lists it as English, text-only.

### Are the benchmark scores independent?
No. They are reported by webAI and were measured on bf16 weights.

## Sources

- https://huggingface.co/webAI-Official/TwIL-8B
- https://www.marktechpost.com/2026/11/04/webai-twil-8b-reasoning-model/
