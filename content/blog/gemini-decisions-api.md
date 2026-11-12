title: Gemini Decisions API: Google's Gemini Decision 1 Scores 1,000 Questions in One Call
keyword: gemini decisions api
secondary: gemini decision 1, gemini-decision-1, gemini decisions api pricing, gemini decisions api free tier, ai decision api, llm routing classifier, gemini decisions api kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Gemini Decisions API is a new Google endpoint for yes/no, choice and score questions. Gemini Decision 1 answers 1,000 per call at $0.10 per 1M input tokens.
category: ai-apis
cover: wm-rotherwick-crossroads-signs
cover_alt: Direction signposts at a country crossroads in Rotherwick, England
cover_credit: Photo by Des Blenkinsopp, CC BY-SA 2.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Signs_at_the_Crossroads,_Rotherwick_-_geograph.org.uk_-_7168406.jpg
cover_license: CC BY-SA 2.0 https://creativecommons.org/licenses/by-sa/2.0
seo_title: Gemini Decisions API: Price, Free Tier, How It Works
seo_description: Gemini Decisions API lets Gemini Decision 1 answer up to 1,000 yes/no, choice and score questions per call at $0.10 per 1M input tokens. Price, limits, uses.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T11:56:00+05:30
author: Suraj Kumar
---
**The Gemini Decisions API is a new Google endpoint that answers closed questions (yes/no, multiple choice and rubric scores) instead of writing text.** Google [announced it on 11 November 2026](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) with a new model, Gemini Decision 1 (`gemini-decision-1`). One request can carry a shared input of text, images, audio, video or PDFs plus up to 1,000 questions, and every answer comes back with a probability and a confidence score. Google charges $0.10 per million input tokens and nothing for output. Here is how it works, what it costs, and where it fits next to OpenAI's own Decisions API.

## What Google launched
- **A new endpoint, not a chat model.** Google says Gemini Decision 1 scores the candidate answers in a single forward pass rather than generating tokens, and reports 150 to 250 ms end-to-end latency ([Google blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)). VentureBeat notes that latency figure is for inputs up to 16K tokens ([VentureBeat](https://venturebeat.com/technology/googles-gemini-decision-1-model-scores-up-to-1-000-questions-in-one-api-call)).
- **Three question types** ([AI Studio docs](https://aistudio.google.com/docs/decisions-api)): `noul` for yes/no (a probability from 0.01 to 0.99), `choice` for picking one of 2 to 255 options, and `score` for grading against an ordered rubric.
- **Multimodal input.** One shared input of up to 256K tokens can mix text, images, audio, video and PDFs, so a scanned claim form and damage photos can be checked together.
- **Where it runs.** The `v1beta` Gemini API in Google AI Studio, with a no-cost tier for prototyping. VentureBeat reports OpenRouter and Vercel AI Gateway also list the model, and Google says Google Cloud support is coming.

## Key facts at a glance
| Item | Detail | Source |
|---|---|---|
| Model ID | `gemini-decision-1` | Google AI Studio docs |
| Questions per request | 1 to 1,000 | Google AI Studio docs |
| Input | Text, image, audio, video, PDF; up to 256K tokens | Google blog |
| Output | Probabilities plus a 0 to 1 confidence score; zero text tokens | Google blog |
| Price | $0.10 per 1M input tokens, $0 output | Google blog |
| Free tier limits | 200 requests and 50,000 input tokens per minute | VentureBeat (Google's listed limits) |
| Latency | 150 to 250 ms end to end (inputs up to 16K tokens) | Google, via VentureBeat |
| SDK | `google-genai` 3.2 or later, `client.decisions.create` | Google AI Studio docs |

## How billing works
Google bills the shared input once per request, and each question only adds its own instruction and criteria tokens. VentureBeat's worked example: a 4,000-token record with 20 checks of 50 tokens each costs about $0.50 per 1,000 records in one call, versus about $8.10 per 1,000 records if you sent 20 separate calls that each resend the record. That batching is the main reason to use it over a normal chat model for classification.

## Benchmarks: vendor numbers and an independent check
Google says Gemini Decision 1 leads most of its launch tests, including 92.2% on JevBench, and has the lowest calibration error in its comparison (these are Google's own numbers). The independent Artificial Analysis Decision Index v2.1 is less flattering: VentureBeat reports it placed Gemini ninth of 18 at launch, with a score of 65.98 behind Nace AI's Drex Max v1.1 (72.62) and TypeSafe's Jev 1.14 (66.23). So test it on your own data before you switch.

| Option | Price per 1M input tokens | Inputs | Max questions |
|---|---|---|---|
| Gemini Decision 1 | $0.10 | Text, image, audio, video, PDF | 1,000 |
| OpenAI Decisions API (GPT-6 Luna) | $0.10 uncached | Text, images, JSON, tool records | 400 |
| Jev 1.14 (TypeSafe) | $0.042 | Text, JSON, opt-in images | Several per call |

Figures as reported by [VentureBeat](https://venturebeat.com/technology/googles-gemini-decision-1-model-scores-up-to-1-000-questions-in-one-api-call). We covered OpenAI's version in [OpenAI Decisions API explained](/blog/openai-decisions-api.html).

## What it means for builders
- **Routing and guardrails get cheap.** Model routing, tool selection, policy checks and "is this safe to run?" gates are exactly the bounded choices this API is built for. Google says Gemini Notebook uses it to route queries and cut latency by up to 40% on routine ones.
- **Use the confidence score.** Send low-confidence cases to a person or a bigger model instead of trusting every answer.
- **Keep hard limits in code.** VentureBeat reports a prompt-injection test where one planted field cut a decision model's block probability from 0.76 to 0.48. Approval rules and spending limits belong in your application, not in a model's answer.
- **Small open alternatives exist.** If you want the decision step on your own server, see our guides to [Iota Decide 4B](/blog/iota-decide-4b-structured-decisions-guide.html) and [Sarvam's decision model](/blog/sarvam-prism-decision-model.html), or browse free model APIs on [/free-apis/llm/](/free-apis/llm/).
- Google's frontier model from the same week is covered in [Gemini 4 Carbon](/blog/gemini-4-carbon.html).

## Quick start
Install the SDK (`pip install -U google-genai`), create an API key in Google AI Studio, then call `client.decisions.create` with `model="gemini-decision-1"`, an `input`, and a `questions` map. Each question needs a `type` (`noul`, `choice` or `score`) and `instructions`; choice and score questions also need `criteria`. The full reference is in the [Decisions API docs](https://aistudio.google.com/docs/decisions-api).

## Sources
- [Google: Gemini Decisions API, fast calibrated multimodal decisions](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)
- [Google AI Studio: Decisions API documentation](https://aistudio.google.com/docs/decisions-api)
- [VentureBeat: Google's Gemini Decision 1 model scores up to 1,000 questions in one API call](https://venturebeat.com/technology/googles-gemini-decision-1-model-scores-up-to-1-000-questions-in-one-api-call)
- [MarkTechPost: Google launches Gemini Decisions API with Gemini Decision 1](https://www.marktechpost.com/2026/11/11/google-gemini-decisions-api-gemini-decision-1/)

## FAQ
### What is the Gemini Decisions API?
It is a Gemini API endpoint, launched on 11 November 2026, that answers typed yes/no, multiple-choice and rubric questions about one shared input and returns probabilities with confidence scores. It runs on Google's Gemini Decision 1 model and generates no text.

### How much does Gemini Decision 1 cost?
$0.10 per million input tokens and $0 for output tokens. The shared input is billed once per request no matter how many questions you ask. There is also a no-cost tier in Google AI Studio for prototyping.

### Is the Gemini Decisions API free to use?
You can prototype on the free tier in Google AI Studio; VentureBeat lists its limits as 200 requests and 50,000 input tokens per minute. Google's terms allow unpaid-tier data to be used for product improvement, so use the paid tier for customer data.

### Gemini Decisions API kya hai?
Yeh Google ka naya API hai jo text likhne ki jagah sirf faisle deta hai: haan/na, kai options mein se ek, ya rubric score. Ek hi request mein 1,000 sawaal tak pooch sakte hain, aur keemat $0.10 prati 10 lakh input tokens hai, output free hai.
