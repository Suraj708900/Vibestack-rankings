title: Sarvam Prism: India's Open Decision Model, Pricing, Benchmarks and How to Use It
keyword: sarvam prism
secondary: sarvam prism api, sarvam prism pricing, sarvam prism hugging face, sarvam 105b, decision model ai, sarvam ai open source model, sarvam ai kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Sarvam Prism is an open-weight decision model on Sarvam 105B. See what it does, API price (₹4 per 1M input tokens), GPU needs, benchmarks and limits.
category: ai-apis
cover: us-SS7y9ZtOYvc
cover_alt: Mirrored abstract shapes reflecting colorful light against a dark background
cover_credit: Photo by Default Cameraman on Unsplash
cover_source: https://unsplash.com/photos/mirrored-abstract-shapes-reflecting-colorful-light-against-a-dark-background-SS7y9ZtOYvc?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Sarvam Prism: India's Open Decision Model Explained
seo_description: Sarvam Prism is an open-weight decision model on Sarvam 105B. See what it does, API price (₹4 per 1M input tokens), GPU needs, benchmarks and limits.
schema_type: NewsArticle
date: 2026-11-04
published_at: 2026-11-04T08:15:00+05:30
author: Suraj Kumar
---
**Sarvam Prism is a new open-weight "decision model" from Indian AI lab Sarvam, released on 3 November 2026.** It is built on Sarvam 105B, but it does not write text. You give it an input and a few typed questions (yes/no, pick one, or rate on a scale), and it returns a probability for every option in a single call. Sarvam published the weights under Apache 2.0 on Hugging Face and also runs the model on its own API. Below is what Sarvam Prism does, what it costs, what hardware the open weights need, and where the numbers come from.

## What Sarvam Prism does
Sarvam calls Prism a "System 1" model: it is meant for the fast, intuitive judgements that fill most of a company's day, such as "is this ticket urgent?" or "which team should handle it?". Instead of asking a chat model to reply "yes" or "no" and then parsing the reply, you send a `state` (the thing to decide on) and a set of `questions`. Prism sends back a probability for each option.

There are three question types, according to Sarvam's API documentation:
- **Yes/no** (`noul`): returns the probability of "yes".
- **Choice**: pick one of 2 to 255 options, with a probability for each.
- **Score**: rate on an ordered scale of 2 to 10 levels, with a probability for each level.

Because the model generates no text, there is nothing to parse and the output is always a typed value. Sarvam lists routing, triage, moderation, judging recorded agent runs, security checks such as prompt-injection detection, and scoring as the intended uses.

## How it is built
- **Base:** Sarvam 105B, a mixture-of-experts model that Sarvam released earlier. Prism is a LoRA fine-tune of it with a small scoring head, per the Hugging Face model card.
- **One forward pass:** all options of all questions are scored together, so latency stays low. The model card reports a median of 44 ms (p95 420 ms) on one B200 GPU. That is Sarvam's own measurement.
- **Same answer in any order:** options are sorted into a fixed internal order before scoring, so shuffling a list of options does not change the result. Sarvam says it reshuffled options on 2,000 answers and none changed.

## Sarvam Prism pricing and API
From the Sarvam docs (checked on 4 November 2026):
- **Price:** ₹4 per 1 million input tokens and ₹0 per 1 million output tokens, on every plan. Output is free because Prism returns probabilities, not text.
- **Model ID:** `sarvam-prism`, called through the Decisions API (`POST /v2/systemone`) with Python and JavaScript SDKs.
- **Languages:** English, 10 Indian languages and Hinglish.
- **Input:** text or any JSON object or array. Images are not supported, and there is no streaming.
- **Limits:** 32,768 tokens per question on the API, no cap on the number of questions per request, and a 60-second request timeout.

Example from the docs: three short questions about a 1,000-token support ticket use a little over 1,000 input tokens, which Sarvam says is about ₹0.004.

## Can you run the open weights yourself?
The weights are on Hugging Face as `sarvamai/prism` under Apache 2.0, but they are not a casual download.
- **Hardware:** the model card asks for an FP8-capable GPU with about 120 GB of free memory, such as a B200 or H200, and about 106 GB of disk.
- **Loader:** the weights use a custom FP8 layout and a custom `prism.py` loader, so you cannot load them with `AutoModelForCausalLM` or with general-purpose inference servers.
- **Context:** the model card lists a limit of 131,072 tokens per question for the open weights, higher than the 32,768-token API limit.

For most Indian startups, the hosted API will be the practical route. The open weights matter more for banks, government and companies that must keep data on their own machines.

## Benchmarks: what Sarvam claims
All figures below are Sarvam's own and have not been independently replicated.
- **Average score of 71.8** across three decision indices: the Jev Decision Index (67.0), Sarvam's recreation of the Artificial Analysis Decision Index (65.9) and an internal Indian-language benchmark (82.5). Sarvam says Prism is the highest scorer of 25 models that answer in under 100 ms.
- **Calibration:** on answers given with at least 90% confidence, Sarvam says the model expects to be wrong 3.3% of the time in English and is wrong 2.2%. In Indian languages it expects 5.4% and gets 4.4%.
- **Agent runs:** 78.5% accuracy judging recorded agent runs, against 70.7% for Claude Haiku 5.5 in Sarvam's comparison.
- **Security:** 89.0% on an internal cybersecurity benchmark that includes prompt-injection and jailbreak checks. Sarvam says it plans to release that benchmark publicly in the coming weeks.

## Limits to know before you use it
- **Indian languages need more human review.** At a 0.9 confidence threshold, about 68.5% of English answers clear the bar, but only about 38.4% of Indian-language answers do, so more of those decisions should go to a person.
- **No images, no streaming, no free text.** If you need an explanation, use a normal chat model.
- **Probabilities can vary slightly** between identical requests. Sarvam advises leaving a margin around your threshold.
- **Benchmarks are vendor-reported.** Test it on your own data before trusting a threshold in production.

## What this means for builders
If you have a pipeline where a chat model is forced to answer "yes", "no" or a label, a decision model can be cheaper and easier to automate, because you act on a probability and send low-confidence cases to a person. OpenAI has a similar-sounding product; see our explainer on the [OpenAI Decisions API](/blog/openai-decisions-api.html) to compare the idea, pricing and question types. For more on Sarvam, read about its [defence MoU](/blog/sarvam-ai-defence.html) and the [Tracxn report on Indic AI funding](/blog/sarvam-indic-ai-funding-tracxn.html). Other Indian models released recently are covered in [EKA-1 and Dhir](/blog/india-eka-1-dhir-sovereign-ai-models.html).

## Related reading
- [OpenAI Decisions API: pricing, question types and use cases](/blog/openai-decisions-api.html)
- [Sarvam AI defence deal](/blog/sarvam-ai-defence.html)
- [Sarvam AI funding and Indic AI money](/blog/sarvam-indic-ai-funding-tracxn.html)
- [EKA-1 and Dhir 2B, 5B: India's new indigenous AI models](/blog/india-eka-1-dhir-sovereign-ai-models.html)
- [DEPA for AI training: India's data plan](/blog/depa-for-ai-training.html)

## Sources
- [Sarvam: Sarvam Prism, a decision model built on Sarvam 105B](https://www.sarvam.ai/blogs/sarvam-prism)
- [Hugging Face: sarvamai/prism model card](https://huggingface.co/sarvamai/prism)
- [Sarvam docs: Sarvam Prism (System-1 decision model)](https://docs.sarvam.ai/api/token-factory/models/sarvam-prism)
- [Sarvam docs: Decide (Decisions API reference)](https://docs.sarvam.ai/api-reference/decisions/systemone)
- [Neural Brew: Sarvam Prism, an open-weight decision model](https://neuralbrew.ai/en/articles/2026/11/sarvam-prism-open-weight-decision-model-105b/)

## FAQ
### What is Sarvam Prism?
Sarvam Prism is an open-weight decision model built on Sarvam 105B. It answers yes/no, pick-one and rating questions about an input by returning a probability for each option, instead of generating text.

### Is Sarvam Prism open source?
The weights are released on Hugging Face under the Apache 2.0 licence. Running them needs a large FP8-capable GPU (about 120 GB free memory) and Sarvam's custom loader.

### How much does the Sarvam Prism API cost?
Sarvam lists ₹4 per 1 million input tokens and ₹0 per 1 million output tokens, on every plan.

### What can I use Sarvam Prism for?
Routing and triage, moderation, scoring, judging agent runs, and security checks such as prompt-injection detection. It is not a chatbot and cannot write text.

### Does Sarvam Prism support Hindi and other Indian languages?
Yes. Sarvam's docs list English, 10 Indian languages and Hinglish. Sarvam also says Indian-language answers clear a 90% confidence bar less often (about 38.4% against 68.5% in English), so more of them need human review.

### What GPU do I need to run Sarvam Prism?
The Hugging Face model card asks for an FP8-capable GPU with about 120 GB of free memory, such as a B200 or H200, plus about 106 GB of disk.

### Sarvam Prism kya hai?
Sarvam Prism Sarvam AI ka naya open-weight "decision model" hai (3 November 2026). Yeh text nahi likhta; aap input aur yes/no, choice ya score wale sawal dete hain, aur yeh har option ki probability batata hai. API ka rate ₹4 per 1M input tokens hai aur output free hai.
