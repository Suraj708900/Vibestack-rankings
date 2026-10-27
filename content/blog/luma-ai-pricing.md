title: Luma AI Pricing vs Competitors: Plans, API Cost and Runway Compared
keyword: luma ai cost vs competitors
secondary: luma ai pricing, luma dream machine pricing, luma ai vs runway price, luma api cost, luma ray3.2 price, is luma ai cheaper than runway
intent: commercial
cluster: Video
pillar: /blog/best-ai-video-generators.html
description: Luma AI plans start at $30 a month for 10,000 credits, and its Ray3.2 API costs $0.30 for a 5-second 720p clip. How that compares with Runway and the Gemini API.
category: video
cover: us-yk9VXp4W5-Q
cover_alt: A video editing timeline with blue and purple clips on a dark screen
cover_credit: Photo by Peter Stumpf on Unsplash
cover_source: https://unsplash.com/photos/video-editing-timeline-on-dark-screen-yk9VXp4W5-Q?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Luma AI Pricing vs Competitors: Plans, API and Runway
seo_description: Luma AI costs $30/month for 10,000 credits, or $0.30 per 5-second 720p clip on its API. Compared with Runway and Gemini API prices as of 27 Oct 2026.
date: 2026-10-27
published_at: 2026-10-27T06:30:00+05:30
author: Suraj Kumar
---
**Short answer: Luma AI's cheapest paid plan is Plus at $30 a month (10,000 credits, commercial use included), and its developer API charges $0.30 for a 5-second 720p Ray3.2 clip.** Measured per second of 720p video on Luma's own Ray3.2 model, that works out to about $0.06 per second on both the plan and the API, which is lower than the rates we found for Runway's Gen-4.5 and Google's Gemini Omni Flash on 27 October 2026. Luma has a higher entry price than Runway's $15 Standard plan, though, and third-party models inside Luma cost more credits.

## Luma AI plans (27 Oct 2026)

| Plan | Monthly | Billed yearly | Credits per month | Notes |
|---|---|---|---|---|
| Plus | $30 | $300 a year | 10,000 | Luma and third-party models, commercial use |
| Pro | $90 | $900 a year | 40,000 | Everything in Plus, 4x Luma Agents usage |
| Ultra | $300 | $3,000 a year | 150,000 | Everything in Pro, 15x Luma Agents usage |
| Team / Enterprise | Contact sales | | Shared credits | SSO, analytics, team management |

Source: [Luma pricing](https://lumalabs.ai/pricing). Luma's pricing page did not show a free plan when we checked.

### What 10,000 credits buy on Luma

Luma charges credits per clip. For its own Ray3.2 model (text-to-video or image-to-video, SDR):

| Resolution | Credits per 5 s | 5-second clips on Plus (10,000 credits) |
|---|---|---|
| Draft | 20 | 500 |
| 540p | 50 | 200 |
| 720p | 100 | 100 |
| 1080p | 400 | 25 |

HDR doubles the cost and HDR+EXR triples it. Third-party models cost more: for example Kling 4.0 is 53 credits per second at 720p and Seedance 2.5 is 78 credits per second at 720p, against 20 credits per second for Ray3.2 at 720p.

## Luma API pricing

Developers can skip the plans and pay per clip through the [Luma API](https://lumalabs.ai/api/pricing), with no minimum commitment:

| Ray3.2 text/image-to-video | 5 seconds | 10 seconds |
|---|---|---|
| 540p | $0.15 | $0.45 |
| 720p | $0.30 | $0.90 |
| 1080p | $1.20 | $3.60 |

Video-to-video is $0.72, $1.44 and $2.16 for 5 seconds at 540p, 720p and 1080p. Luma says the prices are approximate, HDR output costs 2x and HDR+EXR 3x, and that rate limits apply with no latency SLA on the pay-as-you-go tier.

## Luma vs competitors: cost per second of 720p video

| Option | Entry price | Approx. cost per second | Source |
|---|---|---|---|
| Luma Plus, Ray3.2 720p | $30/month | $0.06 (500 s for $30) | [Luma pricing](https://lumalabs.ai/pricing) |
| Luma API, Ray3.2 720p | Pay as you go | $0.06 | [Luma API](https://lumalabs.ai/api/pricing) |
| Runway Standard, Gen-4.5 | $15/month ($12 billed yearly) | about $0.29 (52 s for $15) | [Runway pricing](https://runwayml.com/pricing) |
| Runway Standard, Gen-4 Turbo | $15/month | about $0.14 (104 s for $15) | [Runway pricing](https://runwayml.com/pricing) |
| Runway API, Gen-4.5 | Pay as you go | $0.12 (12 credits/s at $0.01) | [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/) |
| Runway API, Kling 3.0 Standard (no audio) | Pay as you go | $0.09 | [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/) |
| Gemini API, Gemini Omni Flash 720p | Pay as you go | about $0.10 | [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) |

Runway's plan figures use the seconds Runway itself quotes for each plan's credits (for example "625 credits monthly = 52s of Gen-4.5"). Runway also offers a free tier with 125 one-time credits, and higher plans: Pro at $35 a month (2,250 credits) and Max at $95 a month (9,500 credits), with lower prices when billed yearly.

### What the numbers mean

- **For volume on one model, Luma Ray3.2 is the cheapest per second in this table.** 100 five-second 720p clips cost $30 on the Luma API.
- **For a low monthly bill, Runway is cheaper to start.** $15 (or a free trial of 125 credits) is less than Luma's $30 minimum.
- **Price per second is not the same as cost per usable clip.** Different models need different numbers of retries, and we have not benchmarked quality. Try your own prompts on each before committing.
- **Third-party models erase Luma's price edge.** If you mostly want Kling, Seedance or Veo, compare those models' rates on each platform rather than the headline plan price.

## Honest limitations

- Prices are list prices copied on 27 October 2026. Promotions change often (Runway was running a Kling 4.0 discount until 30 November).
- Resolutions are not always comparable; Runway's plan page quotes seconds of Gen-4.5 without a resolution.
- We did not compare output quality, speed or licence terms beyond Luma's "commercial use" note on Plus. Check each provider's terms for client work and ads.
- Taxes (such as GST for Indian buyers) may apply on top.

For the general model of how these APIs bill, read [how AI video generation API pricing is structured](/blog/ai-video-generation-api-pricing.html). For a broader tool comparison, see [best AI video generators](/blog/best-ai-video-generators.html).

## FAQ

### How much does Luma AI cost?
Luma's individual plans are Plus at $30 a month, Pro at $90 and Ultra at $300, with 10,000, 40,000 and 150,000 credits. The API is pay-per-clip, for example $0.30 for 5 seconds of Ray3.2 at 720p.

### Is Luma AI cheaper than Runway?
Per second of 720p video on Luma's own Ray3.2 model, yes: about $0.06 versus $0.12 on Runway's API for Gen-4.5 and about $0.29 on Runway's Standard plan for Gen-4.5. Runway's plans start lower, at $15 a month.

### Does Luma AI have a free plan?
Luma's pricing page did not list a free plan on 27 October 2026; plans started at Plus for $30 a month.

### Can I use Luma AI videos commercially?
Luma lists commercial use as a feature of the Plus plan and above. Read Luma's terms for any limits that apply to your use.

### How much does the Luma API cost per video?
For Ray3.2 text-to-video: $0.15, $0.30 or $1.20 for 5 seconds at 540p, 720p or 1080p, and three times that for 10 seconds.

## Sources

- [Luma plans and pricing](https://lumalabs.ai/pricing) (checked 27 Oct 2026)
- [Luma API pricing](https://lumalabs.ai/api/pricing) and [Luma API pricing guide](https://docs.agents.lumalabs.ai/guides/pricing) (checked 27 Oct 2026)
- [Runway pricing](https://runwayml.com/pricing) and [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/) (checked 27 Oct 2026)
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) (checked 27 Oct 2026)
- Related on AIUseFlow: [Runway](/tools/runway.html), [Runway alternatives](/alternatives/runway.html), [Kling AI](/tools/kling-ai.html)
