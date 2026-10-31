title: Canva Launches Craft, Its First In-House AI Image Model, With an API for Developers
keyword: canva craft
secondary: canva craft api, canva ai image model, craft_v1_2k, canva dream lab, canva research
intent: news
cluster: News
pillar: /blog/best-ai-image-generators-2026.html
description: Canva released Canva Craft on 22 October 2026, an image model built by Canva Research that plans a layout before rendering at up to 2K, available in Dream Lab and the Connect API.
category: ai-apis
cover: p-11086520
cover_alt: Streak of light crossing a dark night sky
cover_credit: Photo via Pexels
cover_source: https://www.pexels.com/photo/11086520/
cover_license: Pexels License (free to use, no attribution required) https://www.pexels.com/license/
seo_title: Canva Craft: Canva's First AI Image Model and API
seo_description: Canva launched Craft on 22 Oct 2026, a plan-then-render image model up to 2K resolution, free in Dream Lab and in the Connect API as craft_v1_2k.
schema_type: NewsArticle
date: 2026-10-23
author: Suraj Kumar
published_at: 2026-10-23T12:15:00+05:30
updated: 2026-10-31
updated_at: 2026-10-31T14:30:00+05:30
---
On **22 October 2026**, Canva released **Canva Craft**, the first image generation model built and trained from scratch by its in-house lab, Canva Research. It is available to all Canva users and to developers through Canva's public API.

## What happened

According to [Canva's announcement](https://www.canva.com/newsroom/news/canva-craft/), Craft works in two stages: a planning model first writes out the composition (which elements appear, where, at what scale, and any text), then a separate rendering model turns that plan into an image at up to 2K resolution in more than 30 aspect ratios. [TechCrunch](https://techcrunch.com/2026/10/22/canva-releases-its-first-image-generation-model/) reports that Canva trained it on human-made designs from its template library, such as posters, social posts and menus, rather than on photographs. [The Verge](https://www.theverge.com/ai-artificial-intelligence/1017151/canva-craft-in-house-ai-model) adds that faster Craft-fast and Craft-ultrafast versions are planned.

## Key details

| Item | Details (per Canva) |
|---|---|
| Output | Up to 2K resolution, 30+ aspect ratios |
| Approach | Plans the composition first, then renders |
| Where to use it | Dream Lab in Canva, the Connect API, and Canva MCP (coming soon) |
| API model id | `craft_v1_2k` on `POST /v1/image-generations` |
| Speed | Roughly 50 to 60 seconds per job, slower than Canva's other models |
| Ranking | Canva says it debuted 4th overall on DesignArena and 1st in People & Portraits and in Landscapes & Nature (crowdsourced votes, Canva's own claim) |

## What it means for builders

- **An image API with text that reads.** If your app makes posters, ads or social graphics, Craft is worth testing next to the options in our [AI image generators guide](/blog/best-ai-image-generators-2026.html) and on the [Canva tool page](/t/canva.html).
- **It spends the user's credits.** Per [Canva's developer post](https://community.canva.dev/t/connect-api-canva-craft-is-now-available-for-image-generation/8999), each job uses the signed-in user's AI credits and needs a user access token with the `asset:write` scope, so plan for slow, async jobs and poll with backoff.
- **Agents are next.** Canva says Craft will connect through its MCP server; see our [MCP explainer](/blog/mcp-explained.html) for how that works.

## Sources

- [Canva Newsroom: Introducing Canva Craft](https://www.canva.com/newsroom/news/canva-craft/)
- [Canva Developers Community: Craft in the Connect API](https://community.canva.dev/t/connect-api-canva-craft-is-now-available-for-image-generation/8999)
- [TechCrunch: Canva releases its first image generation model](https://techcrunch.com/2026/10/22/canva-releases-its-first-image-generation-model/)
- [The Verge: Canva's first AI image model plans designs before generating them](https://www.theverge.com/ai-artificial-intelligence/1017151/canva-craft-in-house-ai-model)

**Related reading:** [Canva Brush AI: Canva's Design Editing Model](/blog/canva-brush.html) and [Free AI Image Generators for Indie Games](/blog/free-ai-image-generators-for-indie-games.html).

## FAQ

### Is Canva Craft free?

Canva says Craft is available to all Canva users globally through Dream Lab. Generations use AI credits, and through the API each job uses the signed-in user's credits.

### How do I use Canva Craft in the API?

Call the Connect API image generation endpoint `POST /v1/image-generations` with `"model": "craft_v1_2k"`, then poll the job until its status is success. Canva says a job takes about 50 to 60 seconds.

### What makes Craft different from other image models?

Canva says it plans the layout, spacing and text before rendering, which helps with legible text and precise placement, and lets you change one element without regenerating everything.

### Is Craft the best image model?

Canva says it debuted 4th on the crowdsourced DesignArena leaderboard and ranked first in two categories. That is Canva's own reading of the leaderboard, so test it on your own prompts.
