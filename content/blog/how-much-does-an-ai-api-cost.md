title: How Much Does an AI API Cost? Real Prices for OpenAI, Claude and Gemini
keyword: how much does api cost
secondary: how much does an ai api cost, openai api cost, claude api cost, gemini api cost, llm api pricing comparison, api cost per million tokens
intent: informational
cluster: AI APIs
pillar: /blog/ai-api-pricing-guide.html
description: AI APIs charge per million tokens, from $0.05 input on small models to $30 or more on top models. Official OpenAI, Claude and Gemini prices with worked examples.
category: ai-apis
cover: us-I3HPUolh5hA
cover_alt: A black calculator and pen on white paper
cover_credit: Photo by Mediamodifier on Unsplash
cover_source: https://unsplash.com/photos/black-calculator-beside-black-pen-on-white-printer-paper-I3HPUolh5hA?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: How Much Does an AI API Cost? OpenAI, Claude, Gemini Prices
seo_description: AI APIs are billed per million tokens. Official OpenAI, Anthropic Claude and Google Gemini prices as of 27 Oct 2026, with worked cost examples and free tiers.
date: 2026-10-27
published_at: 2026-10-27T06:10:00+05:30
author: Suraj Kumar
---
**Short answer: most AI APIs cost somewhere between a few cents and a few dollars per million tokens of input, and several times that for output.** On 27 October 2026 the official price lists show small models such as OpenAI's gpt-5-nano at $0.05 per million input tokens and Anthropic's Claude Haiku 5.5 at $0.10, mid-range models around $1 to $3, and top models such as gpt-5.5-pro at $30 input and $180 output. A million tokens is roughly 750,000 English words, so a hobby project often costs less than a dollar a month, while a busy production app can cost thousands.

There is no monthly fee on these APIs. You pay for what you use, usually by adding prepaid credit or a card.

## AI API price comparison (per million tokens, 27 Oct 2026)

| Provider and model | Input | Output | Free tier? |
|---|---|---|---|
| OpenAI gpt-5-nano | $0.05 | $0.40 | No |
| OpenAI gpt-6-luna | $0.10 | $0.50 | No |
| Anthropic Claude Haiku 5.5 (prompts up to 100k) | $0.10 | $0.50 | Small starter credit only |
| Google Gemini 3.5 Flash-Lite | $0.30 | $2.50 | Yes, free tier with limits |
| Google Gemini 3.8 Flash | $0.75 | $3.75 | Yes, free tier with limits |
| OpenAI gpt-6.1-terra | $1.00 | $5.00 | No |
| OpenAI gpt-6.1-sol | $2.00 | $10.00 | No |
| Anthropic Claude Sonnet 5.5 | $2 | $10 | Small starter credit only |
| Google Gemini 4 Argon | $2.00 | $10.00 | No (paid only) |
| Anthropic Claude Opus 5 | $5 | $25 | Small starter credit only |
| OpenAI gpt-6-astra | $10.00 | $50.00 | No |
| OpenAI gpt-5.5-pro | $30.00 | $180.00 | No |

Sources: [OpenAI API pricing](https://developers.openai.com/api/docs/pricing), [Anthropic Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing). OpenAI prices are its standard short-context rates (up to 272K input tokens). This is a selection, not every model.

### Prices that are about to change

- **Gemini:** Google lists Gemini 4 Argon at $2/$10 through 30 November 2026, rising to $4/$20 from 1 December 2026. Gemini 3.8 Flash is $0.75/$3.75 through 31 December 2026, then $1.50/$7.50 from 1 January 2027.
- **OpenAI:** the pricing page says GPT-5.6 Sol's promotional pricing is available "at least through November 21, 2026".

If you budget for next year, use the later prices.

## How AI API pricing works

1. **Tokens in, tokens out.** You pay for the text you send (input) and the text the model writes (output). Output is usually 4 to 8 times dearer. Reasoning models also bill their hidden "thinking" tokens as output.
2. **Model size.** Bigger models cost more per token. Most apps can route easy tasks to a small model.
3. **Context length.** Some models charge more for very long prompts, for example OpenAI above 272K input tokens and Claude Haiku 5.5 above 100k.
4. **Discounts.** All three providers offer a Batch API at 50% off for jobs that can wait, and cached input that is far cheaper than fresh input.
5. **Tools cost extra.** Web search is $10 per 1,000 calls on both OpenAI and Anthropic. Gemini 3 and newer include 5,000 free grounded searches a month, then $14 per 1,000.

For the concepts in more depth, read our [AI API pricing guide](/blog/ai-api-pricing-guide.html).

## Worked examples

These use the list prices above and assume each request has a 1,500-token prompt and a 500-token answer.

**A support chatbot with 10,000 chats a month:** 15 million input tokens and 5 million output tokens.

- gpt-5-nano: 15 × $0.05 + 5 × $0.40 = **$2.75**
- Claude Haiku 5.5: 15 × $0.10 + 5 × $0.50 = **$4.00**
- Gemini 3.8 Flash (2026 price): 15 × $0.75 + 5 × $3.75 = **$30.00**
- Claude Sonnet 5.5: 15 × $2 + 5 × $10 = **$80.00**
- Claude Opus 5: 15 × $5 + 5 × $25 = **$200.00**

**A personal side project with 300 requests a month:** 0.45 million input and 0.15 million output tokens. On Sonnet 5.5 that is 0.45 × $2 + 0.15 × $10 = **$2.40**; on a nano or Haiku-class model it is a few cents.

Real bills differ because token counts depend on language, the tokenizer and how much context you resend each turn. Measure with a small test before you commit.

## Other kinds of AI API

Not every API is priced per text token:

- **Images:** Gemini's Nano Banana 2.1 works out to about $0.034 per 1K image; OpenAI prices GPT Image models per token (for example gpt-image-2 at $30 per million image output tokens).
- **Speech:** OpenAI's gpt-transcribe is listed at an estimated $0.0045 per minute; Whisper at $0.006 per minute.
- **Music:** Google's Lyria 3.5 is $0.08 per song on the paid Gemini API tier.
- **Video:** usually per second of output. See [how AI video generation API pricing is structured](/blog/ai-video-generation-api-pricing.html).

## How to keep API costs low

- Start on the smallest model that passes your tests, and move up only where quality fails.
- Turn on prompt caching for long system prompts you resend every time.
- Use the Batch API for overnight jobs such as tagging or summaries.
- Cap the maximum output length.
- Set spend limits or budget alerts in each provider's console.
- Consider a router such as [OpenRouter](/blog/openrouter-guide.html) if you want to switch models without rewriting code.

## Honest limitations

- We list a selection of models. Each provider has more (audio, realtime, embeddings, fine-tuning) with different prices.
- Prices were copied from the official pages on 27 October 2026 and change often, especially for new models. Taxes such as GST are extra where they apply.
- Cloud marketplaces (Amazon Bedrock, Microsoft Azure, Google's enterprise platform) bill the same models at their own rates, which can differ.

## FAQ

### How much does an AI API cost?
Usually per million tokens. On 27 October 2026 the official OpenAI, Anthropic and Google price lists start at $0.05 per million input tokens for small models, sit around $1 to $3 for mid-range models, and reach $30 input and $180 output for gpt-5.5-pro (some older models cost even more).

### How much does the OpenAI API cost?
It depends on the model. gpt-5-nano is $0.05 input and $0.40 output per million tokens; gpt-6.1-sol is $2 and $10; gpt-5.5-pro is $30 and $180.

### How much does the Claude API cost?
From $0.10/$0.50 per million tokens for Claude Haiku 5.5 (short prompts) to $5/$25 for Opus 5. Sonnet 5.5 is $2/$10.

### Is there a free AI API?
Google's Gemini API has a free tier on selected models with rate limits. Anthropic gives new users a small amount of free credits; OpenAI's price page lists only paid rates (its moderation model is free).

### Why is output more expensive than input?
Generating each output token takes more compute than reading input, so every major provider prices output several times higher.

## Sources

- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) (checked 27 Oct 2026)
- [Anthropic Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing) (checked 27 Oct 2026)
- [Google Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing) (checked 27 Oct 2026)
- Related on AIUseFlow: [does Anthropic have a free API](/blog/does-anthropic-have-a-free-api.html), [OpenAI API](/tools/openai-api.html), [Gemini API](/tools/google-gemini-api.html), [AI APIs category](/category/ai-apis.html)
