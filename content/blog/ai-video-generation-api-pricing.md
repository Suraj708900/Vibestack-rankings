title: How Is AI Video Generation API Pricing Structured? Per-Second, Credits and Tokens
keyword: how is ai video generation api pricing structured
secondary: ai video generation api pricing, video generation api cost per second, luma api pricing, runway api pricing, gemini video api pricing, text to video api cost
intent: informational
cluster: Video
pillar: /blog/best-ai-video-generators.html
description: Most AI video APIs bill per second of output video, scaled by resolution, audio and model. Luma, Runway and Gemini API price models explained with official rates.
category: video
cover: us-br2HgQuvq6I
cover_alt: A film crew working on a soundstage with lights and cameras
cover_credit: Photo by Brands&People on Unsplash
cover_source: https://unsplash.com/photos/film-crew-on-soundstage-workspace-br2HgQuvq6I?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: AI Video Generation API Pricing: How It Is Structured
seo_description: AI video APIs bill per second of output, scaled by resolution, audio and model. Luma, Runway and Gemini API rates as of 27 Oct 2026, with cost examples.
date: 2026-10-27
published_at: 2026-10-27T06:20:00+05:30
author: Suraj Kumar
---
**Short answer: AI video generation APIs are almost always priced per second of generated video, and the rate goes up with resolution, audio, input video and model quality.** Providers express that in three ways: a flat dollar price per clip or per second (Luma), prepaid credits per second (Runway, at $0.01 per credit), or output tokens that map to seconds (Google's Gemini API). Once you convert everything to "dollars per second at a given resolution", you can compare them directly.

All rates below were copied from official pricing pages on 27 October 2026.

## The three pricing structures at a glance

| Structure | Example provider | How you are billed | 5-second 720p clip |
|---|---|---|---|
| Dollars per clip or per second | Luma API (Ray3.2) | Fixed price by duration and resolution | $0.30 |
| Prepaid credits per second | Runway API | Credits per second by model; 1 credit = $0.01 | $0.60 on Gen-4.5 (12 credits/s) |
| Output tokens | Gemini API (Gemini Omni Flash) | $17.50 per million video output tokens; 5,792 tokens per second of 720p | about $0.50 (Google's figure: about $0.10/s) |

Sources: [Luma API pricing](https://lumalabs.ai/api/pricing), [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/), [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing). Runway's page does not state a resolution for Gen-4.5, so that comparison is approximate.

## What changes the price

### 1. Duration
Every provider here bills by output length. Luma's text-to-video price for 10 seconds is three times its 5-second price (for example $0.30 vs $0.90 at 720p), so check whether longer clips are priced linearly.

### 2. Resolution
Higher resolution costs more, often much more. Luma Ray3.2, 5 seconds:

| Resolution | Price |
|---|---|
| 360p draft | $0.06 |
| 540p | $0.15 |
| 720p | $0.30 |
| 1080p | $1.20 |

On Runway, Wan 3 is 5, 10 and 20 credits per second at 480p, 720p and 1080p, so 1080p costs four times 480p.

### 3. Audio
Some models charge more when they generate sound. On Runway, Veo 3.1 is 20 credits per second without audio and 40 with audio; Kling 3.0 Standard is 9 without and 13 with.

### 4. Input video (video-to-video)
Editing or restyling an existing clip usually costs more than generating from text. Luma's video-to-video is $1.44 for 5 seconds at 720p versus $0.30 for text-to-video. Some Runway models also add a per-second charge for the input or reference video.

### 5. Premium output formats
Luma charges 2x for HDR and 3x for HDR with EXR export. Runway adds 5 credits per second for ProRes or PNG sequences and 20 credits per second for HDR/10-bit profiles on supported models.

### 6. Minimum charges and draft modes
Runway lists minimum charges per generation on some models (for example an 80-credit minimum on Seedance 2.5). Cheap draft modes exist too: Luma's 360p draft and Runway's Seedance 2.5 draft bill at low rates so you can iterate before a full render.

### 7. Discounts that expire
Runway shows Kling 4 at 20% off through 30 November 2026 (UTC), with list prices from 1 December. Luma says its API rates may change before general availability. Always note the date of any price you rely on.

## Per-second comparison at 720p (no audio where optional)

| Model and route | Price per second | Notes |
|---|---|---|
| Luma Ray3.2 (Luma API) | $0.06 | $0.30 per 5 s |
| Gemini Omni Flash (Gemini API) | about $0.10 | Google's own effective-rate figure |
| Runway Gen-4 Turbo | $0.05 | 5 credits/s, resolution not stated |
| Runway Kling 3.0 Standard (no audio) | $0.09 | 9 credits/s |
| Runway Veo 3.1 Fast (no audio) | $0.10 | 10 credits/s |
| Runway Wan 3 (720p) | $0.10 | 10 credits/s |
| Runway Gen-4.5 | $0.12 | 12 credits/s, resolution not stated |
| Runway Veo 3.1 (audio) | $0.40 | 40 credits/s |

## Worked example: 100 product clips

You want 100 clips of 5 seconds each at 720p for ads, generated from text, no audio:

- Luma Ray3.2: 100 × $0.30 = **$30**
- Runway Kling 3.0 Standard: 100 × 5 s × 9 credits = 4,500 credits = **$45**
- Gemini Omni Flash: 100 × 5 s × ~$0.10 = **about $50**

Add the clips you throw away. Video generation rarely gets a usable result first time, so many teams budget for two to four attempts per final clip. That multiplier usually matters more than the difference between providers.

## Subscription apps vs APIs

The consumer apps (Luma Dream Machine, Runway, Kling) sell monthly plans with credits, which are a different product from the developer API. For Luma's monthly plans and how they compare, see our [Luma AI pricing guide](/blog/luma-ai-pricing.html). For picking a tool rather than an API, see [best AI video generators](/blog/best-ai-video-generators.html).

## Honest limitations

- We compared list prices only. We did not test output quality, speed or failure rates, which affect real cost.
- Resolutions are not always stated in the same way (Runway lists some models without a resolution), so per-second comparisons are approximate.
- Prices change often and several are promotional or pre-GA. Check the official pages linked here before you commit.
- Commercial-use and content rules differ by provider; read each provider's terms for ads and client work.

## FAQ

### How is AI video generation API pricing structured?
Mostly per second of output video. The rate rises with resolution, audio, input video and premium formats. Providers show it as dollars per clip (Luma), credits per second (Runway, $0.01 per credit) or output tokens per second (Gemini API).

### What is the cheapest AI video generation API?
Among the rates we checked on 27 October 2026, Luma Ray3.2's 360p draft ($0.06 per 5 s) and Runway's Grok Imagine 1.5 Lite at 480p (2 credits per second) are the lowest, but they are low resolution. At 720p, Luma Ray3.2 at $0.06 per second was among the cheapest.

### How much does a 10-second AI video cost via API?
On Luma Ray3.2 it is $0.45 at 540p, $0.90 at 720p and $3.60 at 1080p. On Runway Veo 3.1 with audio it is 400 credits, or $4.

### Do I need a subscription to use a video generation API?
Not for the ones covered here. Luma's API has no minimum commitment, Runway's developer portal sells credits at $0.01 each, and the Gemini API bills on its paid tier.

## Sources

- [Luma API pricing](https://lumalabs.ai/api/pricing) and [Luma API pricing guide](https://docs.agents.lumalabs.ai/guides/pricing) (checked 27 Oct 2026)
- [Runway API pricing and costs](https://docs.dev.runwayml.com/guides/pricing/) (checked 27 Oct 2026)
- [Google Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) (checked 27 Oct 2026)
- Related on AIUseFlow: [Runway](/tools/runway.html), [Kling AI](/tools/kling-ai.html), [video tools directory](/directory/video.html), [how much does an AI API cost](/blog/how-much-does-an-ai-api-cost.html)
