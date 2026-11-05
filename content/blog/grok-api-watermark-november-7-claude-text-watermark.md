title: Grok API Watermark: Text Output Is Marked by Default From 7 November
keyword: grok api watermark
secondary: grok text watermark, x-watermark header, claude text watermark, ai text watermark eu ai act, grok watermark opt out, ai text watermark detector, synthid text
intent: news
cluster: News
pillar: /category/ai-apis.html
description: From 7 Nov 2026 Grok API text carries an invisible watermark by default. What changes for developers, how to check it, how to opt out, and how Claude compares.
category: ai-apis
cover: us-eQ2Z9ay9Wws
cover_alt: A person holding a magnifying glass
cover_credit: Photo by Mick Haupt on Unsplash
cover_source: https://unsplash.com/photos/person-holding-magnifying-glass-eQ2Z9ay9Wws?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Grok API Watermark: On by Default From 7 Nov 2026
seo_description: From 7 Nov 2026 Grok API text carries an invisible watermark by default. What changes for developers, how to check it, how to opt out, and how Claude compares.
schema_type: NewsArticle
date: 2026-11-05
published_at: 2026-11-05T12:05:00+05:30
author: Suraj Kumar
---
**From 7 November 2026, text from seven Grok models on the API carries an invisible watermark by default, according to xAI's developer documentation.** You do not need to change code, but you can check a response header, and team admins can opt out per model. The same week, Anthropic widened its own text watermark to more Claude models. Both moves are tied to the EU AI Act.

## What the Grok API change is
The documentation, published under the SpaceXSI brand that xAI now uses, says Grok text output will include a watermark so the company can later recognise it as model-generated. It says the watermark exists to comply with the EU AI Act and is enabled on every API endpoint, including the global `https://api.x.ai` and regional ones.

**Models covered from 7 November:** grok-4.7, grok-4.6, grok-4.5, grok-4.3, grok-4.20-reasoning, grok-4.20-non-reasoning and grok-4.20-multi-agent.

**What is marked:** ordinary text, structured outputs and tool call arguments, through both the Responses API and the Chat Completions API.

**How it works:** the watermark is applied while the model generates text, by slightly shaping which tokens it picks. It adds no characters, markup or hidden text. Detection is statistical: text is scored as watermarked, not watermarked or uncertain, and longer text gives a stronger signal. Access to xAI's detection API is granted by application. xAI says watermarking does not change quality or speed.

## How to check a response
Read the `x-watermark` header on a Responses or Chat Completions reply. `x-watermark: true` means the output was generated with the watermark. Any other value, or no header, means it was not. The docs include examples in JavaScript, Python and curl, and say the response format is otherwise unchanged.

## How to opt out
Team admins can turn watermarking off per model in the Console, under Team settings and "Model output watermarking." The setting applies to every API key on the team and takes effect within five minutes. Opting out asks you to confirm that a legal exception applies and that you are solely responsible for any marking or disclosure the law requires. Some models may be locked on for a team, and every change is recorded in the audit log.

## Claude is doing the same
Anthropic's help center says it signed the EU AI Act Article 50(2) Code of Practice on transparency of AI-generated content. Claude models launched on or after 2 August 2026 mark text at launch, and older models are being retrofitted. The watermark is part of the generated text, so it travels with copy and paste and may survive light editing, and Anthropic says detection is in private preview for eligible organisations. Generated files get C2PA Content Credentials where supported.

The Decoder reports that Anthropic emailed API customers about the rollout: Claude Mythos 5, Opus 4.7 and Sonnet 4.6 were due on 3 November, Opus 4.6 slipped to 16 November, and Opus 4.6, Opus 4.5, Sonnet 4.5 and Haiku 4.5 get text watermarking from 16 November. Anthropic's help page warns that Opus 4.6 and Sonnet 4.6 may not reliably carry the watermark when `temperature`, `top_p` or `top_k` is set to a non-default value. The Decoder also says Anthropic uses a variant of Google DeepMind's SynthID text method and that OpenAI's own watermark, called textGrain, ships off by default for API customers; we have not verified the OpenAI detail ourselves.

## What watermarks can and cannot tell you
Anthropic's own limits are worth reading. A detected mark means content may have been processed by Claude, not that Claude wrote it all, because people use Claude to proofread, translate and summarise. A missing mark does not prove text is human: heavy editing, paraphrasing, translation, very short passages or older models can all leave no signal. The same logic applies to any statistical text watermark, including Grok's.

## What it means for builders
- **You probably need to do nothing.** The format does not change, and xAI says speed and quality are unaffected.
- **Log the header if you care.** If your product has to disclose AI-generated text in the EU, store whether `x-watermark` was true.
- **Opting out moves the duty to you.** Both xAI's console and Anthropic's guidance say you are responsible for your own transparency obligations. Ask a lawyer before turning it off.
- **Do not rely on sampling tweaks.** For Claude Opus 4.6 and Sonnet 4.6, Anthropic tells developers who depend on the mark for compliance to keep sampling settings at defaults.
- **Related reading:** see how provenance is being handled in [Anthropic FlashProve](/blog/anthropic-flashprove-provable-inference.html), how usage rules are tightening in [Anthropic's usage policy update](/blog/anthropic-usage-policy-update.html) and [OpenAI's model router policy](/blog/openai-usage-policy-update-model-routers.html), and our [AI chatbot political bias study coverage](/blog/ai-chatbot-political-bias-grok-gpt.html).

## Sources
- [Output Watermarking, SpaceXSI (xAI) Docs](https://docs.x.ai/developers/advanced-api-usage/watermarking)
- [How Claude marks AI-generated content, Claude Help Center](https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content)
- [Anthropic's text watermark is easy to bypass on several older Claude models, The Decoder](https://the-decoder.com/anthropics-text-watermark-is-easy-to-bypass-on-several-older-claude-models/)

## FAQ
### When does the Grok API watermark start?
7 November 2026, according to xAI's documentation. It is on by default for grok-4.7, grok-4.6, grok-4.5, grok-4.3 and the three grok-4.20 variants.

### Do I need to change my code?
No. There is no request parameter, and the response body is unchanged. The only visible difference is the `x-watermark` response header.

### How can I tell if a Grok response was watermarked?
Check the `x-watermark` header. A value of `true` means the output was generated with the watermark; any other value or no header means it was not.

### Can I turn the Grok watermark off?
Team admins can opt out per model in the Console, and the change applies to all API keys within five minutes. You must confirm that a legal exception applies and take responsibility for any required marking.

### Does the Claude text watermark work the same way?
Similar idea, different system. Anthropic embeds a statistical pattern in word choice, and detection is in private preview. Anthropic says it cannot be relied on as proof of authorship.

### Kya Grok ya Claude ka watermark text mein dikhta hai?
Nahin. Dono ke mutabik watermark text ke andar word choice ke pattern ke roop mein hota hai, koi extra character ya hidden text nahin jodta. Isse sirf detection tool hi pehchan sakta hai.
