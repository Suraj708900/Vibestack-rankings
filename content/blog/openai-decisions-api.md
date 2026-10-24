title: OpenAI Decisions API Is Now Generally Available: Pricing, Question Types and Use Cases
keyword: openai decisions api
secondary: decisions api pricing, openai decisions api cost, gpt-6 luna, openai decisions api documentation, openai decisions api azure, decisions api openai vs responses api
intent: news
cluster: News
pillar: /blog/ai-api-pricing-guide.html
description: OpenAI made its Decisions API generally available on 22 October 2026. It returns typed answers (probability, choice or score) from gpt-6-luna with no output-token charges. What changed since beta, pricing, a code example and when to use it.
category: ai-apis
cover: us-fmyZcoCaSac
cover_alt: A wooden signpost on a cliff with two arrows pointing in different directions over the sea
cover_credit: Photo by Jametlene Reskp on Unsplash
cover_source: https://unsplash.com/photos/a-wooden-sign-pointing-to-two-different-directions-fmyZcoCaSac?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: OpenAI Decisions API: Pricing, Features and How It Works
seo_description: OpenAI's Decisions API is now generally available. It returns typed answers from gpt-6-luna with no output-token fees. Pricing, new features and a code example.
schema_type: NewsArticle
date: 2026-10-24
published_at: 2026-10-24T16:12:00+05:30
author: Suraj Kumar
---
The **OpenAI Decisions API** is now generally available. OpenAI announced general availability on **22 October 2026** in a [developer community post](https://community.openai.com/t/decisions-api-is-now-generally-available-with-new-updates/1408934) and its [Decisions guide](https://developers.openai.com/api/docs/guides/decisions), about two weeks after the public beta opened on 6 October. Microsoft has also documented the same API for [Azure OpenAI in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/decisions).

The idea is simple: instead of generating text, the model returns a **typed answer** to a question you define. That makes it a fit for classification, routing, moderation and triage, the boring but high-volume parts of many AI apps.

## What the Decisions API does

You send a request to `POST /v1/decisions` with three parts: the `model` (currently only **gpt-6-luna**), the shared `input` (text, images, JSON or a conversation), and one or more `questions`. Each question has one of three types:

| Question type | Returns | Example use |
|---|---|---|
| `predicate` | A probability (0 to 1) that a condition is true | "Does this photo show a damaged product?" |
| `choice` | One value from your list, plus probabilities and confidence | Route a ticket to billing, technical or shipping |
| `score` | A probability-weighted score across 2-10 ordered levels | Rate bug severity from cosmetic to fully blocked |

OpenAI says the API returns answers **about 10x faster** than asking the same model through the Responses API. That is OpenAI's claim; we have not benchmarked it.

## What is new since the public beta

According to OpenAI's guide, the GA release adds:

- **Prompt caching** for shared input, with cache discounts
- **Images inside question instructions**, so each question can compare its own image against shared evidence
- **Native JSON input** through an `input_json` content part
- **Up to 400 questions per request**, up from 200 in the beta
- Hosted image URLs, conversation history with tool calls, organisation usage reporting and Private Link
- **Native GPT-Live integration**, so a voice agent can call Decisions directly
- Regional processing in the **US and Europe**, plus Zero Data Retention and HIPAA use for eligible customers

## Decisions API pricing

| Item | Price (gpt-6-luna on /v1/decisions) |
|---|---|
| Uncached input | $0.10 per 1M tokens |
| Cached input | $0.01 per 1M tokens, as listed by OpenAI |
| Output tokens | Not charged |

Regional processing premiums and long-context multipliers can apply. **A rough example (our estimate):** classifying 1 million support tickets of about 1,000 tokens each is 1 billion input tokens, which is about **$100** at the uncached rate before any premiums. Check OpenAI's [pricing page](https://developers.openai.com/api/docs/pricing) before you plan a budget.

## A minimal example

This is the routing example from OpenAI's guide, using the Python SDK:

```python
from openai import OpenAI

client = OpenAI()
decision = client.decisions.create(
    model="gpt-6-luna",
    input="I was charged twice for my order.",
    questions=[{
        "type": "choice",
        "name": "department",
        "instructions": "Which department should handle this complaint?",
        "choices": [
            {"value": "billing", "description": "Payments, invoices, and refunds."},
            {"value": "technical", "description": "Problems using the product."},
            {"value": "other", "description": "Requests outside these categories."},
        ],
    }],
)
print(decision.answers[0])
```

Always handle the `refusal` answer type, and set your own thresholds for the probabilities using labelled examples from your app, as OpenAI's guide recommends.

## Customer claims

OpenAI's [announcement](https://openai.com/index/decisions-api) quotes early customers. These are vendor-supplied figures we could not verify: Box says it saw about 5x faster route selection in a 30-case evaluation, Datadog 40x faster p95 latency than available frontier models, Ramp 4x faster and 30% cheaper than GPT-6 Luna, Sierra under 280 ms at p95, and Speak a drop in time to next action from 1.4 seconds to 0.13 seconds inside GPT-Live.

## What it means for builders

**Our take:** If your app uses a chat model just to output "yes/no" or pick a label, the Decisions API is worth testing. You get structured answers without writing a JSON schema, probabilities you can threshold, and no output-token bill. It is not a replacement for Structured Outputs when you need extracted fields or written explanations, and it only works with one model today, which means vendor lock-in for that part of your stack. Indian startups doing support automation or content moderation at high volume should compare it against a small open model on cost and accuracy before switching.

Related reading: our [AI API pricing guide](/blog/ai-api-pricing-guide.html), [OpenAI models on Google Cloud](/blog/openai-models-google-cloud.html), the [OpenRouter guide](/blog/openrouter-guide.html) and [how to build an AI agent](/blog/how-to-build-an-ai-agent.html).

## Timeline

- **6 October 2026:** Decisions API public beta
- **22 October 2026:** General availability with prompt caching, JSON input, GPT-Live integration and 400 questions per request

## Sources

- [OpenAI: Build more responsive apps with the Decisions API](https://openai.com/index/decisions-api)
- [OpenAI Developer Community: Decisions API is now generally available](https://community.openai.com/t/decisions-api-is-now-generally-available-with-new-updates/1408934), 22 October 2026
- [OpenAI Decisions guide](https://developers.openai.com/api/docs/guides/decisions)
- [Microsoft Learn: Use the Azure OpenAI Decisions API](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/decisions)

## FAQ

### What is the OpenAI Decisions API?
It is an OpenAI API endpoint, `/v1/decisions`, that evaluates text, images or JSON and returns a typed answer: a probability, a choice from your list or a score on your rubric, instead of generated text.

### How much does the OpenAI Decisions API cost?
With gpt-6-luna, uncached input is $0.10 per 1M tokens and output tokens are not charged. Cached input is cheaper, and regional or long-context premiums can apply.

### Which model does the Decisions API use?
Currently only gpt-6-luna is supported, both on OpenAI and on Azure OpenAI.

### Is the Decisions API available on Azure?
Yes. Microsoft documents it for Azure OpenAI in Microsoft Foundry at `/openai/v1/decisions`, rolling out to regions where gpt-6-luna is available, with East US 2 excluded from the rollout.

### Decisions API vs Responses API: which should I use?
Use Decisions when you need a probability, a label or a score. Use the Responses API with Structured Outputs when you need extracted fields, free text or tool calls.
