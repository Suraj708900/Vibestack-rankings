---
title: "LongCat-2.5 API: How to Use Meituan’s New Multimodal Model for Images, Video and Agents"
description: "Meituan’s LongCat-2.5 reads images and video through OpenAI- and Anthropic-compatible APIs. Setup code, media limits, pricing and when to use it."
seo_title: "LongCat-2.5 API Guide: Send Images and Videos to Meituan’s Model"
seo_description: "Meituan’s LongCat-2.5 reads images and video through OpenAI- and Anthropic-compatible APIs. Setup code, media limits, pricing and when to use it."
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-yk9VXp4W5-Q"
---

# LongCat-2.5 API: How to Use Meituan’s New Multimodal Model for Images, Video and Agents

LongCat-2.5 is a native multimodal model that Meituan launched on Monday, 2 November 2026. Caixin reports it has 1.6 trillion parameters, was trained entirely on Chinese-made chips and is designed for long-range agent tasks. Developers can already call it through LongCat’s API, which accepts images and videos and works with existing OpenAI and Anthropic client libraries. This guide shows how to send media to it, the limits to plan around, and what it costs.

The LongCat API docs list two endpoints. The OpenAI-compatible one is https://api.longcat.chat/openai (requests go to /v1/chat/completions), and the Anthropic-compatible one is https://api.longcat.chat/anthropic. The model name is LongCat-2.5. That means you can usually switch an existing app by changing only the base URL, API key and model name.

Images go in an image_url block, as a public link or a base64 data: URL. Videos go in a video_url block and must be a public URL; LongCat downloads and parses the file itself. Here is a Python example using the OpenAI SDK, adapted from the docs:

Practical uses: pulling product names and timestamps from demo videos, checking screenshots in a support queue, reading receipts or menus, or giving an agent a screen recording of a bug.

Two common mistakes: sending a local video file (it must be a URL the server can reach) and sending SVG logos or iPhone HEIC photos, which are rejected. Convert them to PNG or JPG first.

LongCat’s pricing page lists a limited-time rate per million tokens: $0.30 for uncached input, $0.006 for cached input and $1.20 for output (¥2, ¥0.04 and ¥8). The page warns prices may change, so check it before a large batch.

The cheap cached-input rate rewards keeping a long, fixed system prompt or reference document at the start of every request, a common pattern in agents.

Our take: LongCat-2.5 is an easy model to trial because it drops into OpenAI and Anthropic code, and its video-by-URL input is handy. Treat the promo price as temporary and the benchmarks as claims.

Yes. LongCat documents an OpenAI-compatible endpoint at https://api.longcat.chat/openai and an Anthropic-compatible one at https://api.longcat.chat/anthropic, with the model name LongCat-2.5.

No. Videos must be passed as a public URL in a video_url block. Each video can be up to 100 MB and under 3,600 seconds.

LongCat lists a limited-time price of $0.30 per million uncached input tokens, $0.006 cached and $1.20 for output. Prices may change.

Meituan, the Chinese on-demand services company. Caixin reports it launched the model on 2 November 2026.

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### Is the LongCat-2.5 API OpenAI-compatible?
Yes. LongCat documents an OpenAI-compatible endpoint at https://api.longcat.chat/openai and an Anthropic-compatible one at https://api.longcat.chat/anthropic, with the model name LongCat-2.5.

### Can I upload a video file directly?
No. Videos must be passed as a public URL in a video_url block. Each video can be up to 100 MB and under 3,600 seconds.

### How much does LongCat-2.5 cost?
LongCat lists a limited-time price of $0.30 per million uncached input tokens, $0.006 cached and $1.20 for output. Prices may change.

### Who made LongCat-2.5?
Meituan, the Chinese on-demand services company. Caixin reports it launched the model on 2 November 2026.

## Sources

- https://longcat.ai/platform/docs/image-video-understanding
- https://longcat.chat/platform/docs/pricing/longcat-2.5
- https://www.caixinglobal.com/2026-11-03/meituan-unveils-new-ai-model-trained-on-homegrown-chips-102500305.html
