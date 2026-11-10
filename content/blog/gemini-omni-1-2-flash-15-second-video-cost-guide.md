title: Gemini Omni 1.2 Flash: 15-Second Video Clips, What They Cost and a Draft-Then-Upscale Workflow
keyword: gemini omni 1.2 flash
secondary: gemini omni 1.2 flash pricing, 15 second ai video
intent: informational
cluster: AI video
pillar: /blog/ai-video-generation-api-pricing.html
description: Gemini Omni 1.2 Flash makes 3-15 second clips at $0.07 per second for 720p, 30% below 1.1. Cost per clip, a draft-edit-upscale workflow and where to try it.
category: video
cover: us-u4bvBOOpZB4
cover_alt: Video editing software open on a monitor, illustrating editing 15-second clips made with Gemini Omni 1.2 Flash
cover_credit: Photo by Sanjeev Nagaraj on Unsplash
cover_source: https://unsplash.com/photos/video-editing-software-on-monitor-u4bvBOOpZB4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Gemini Omni 1.2 Flash: 15-Second Video Cost and Workflow
seo_description: Gemini Omni 1.2 Flash makes 3-15 second clips at $0.07 per second for 720p, 30% below 1.1. Cost per clip, a draft-edit-upscale workflow and where to try it.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-gemini-omni-1-2-flash-15-second-video-cost-guide.html)*

**Google DeepMind released Gemini Omni 1.2 Flash on 5 November 2026 and made it generally available on the Gemini API and Google Cloud. It generates and edits clips from 3 to 15 seconds in one-second steps, up from 10 seconds with Omni 1.1, and Google cut the price by 30% to $0.07 per second of 720p video.** This guide works out what a clip costs, shows the workflow Google recommends for keeping spend down, and lists where you can try it.

## What changed from Omni 1.1

- **Longer clips:** native 15-second generation and editing, with duration set from 3 to 15 seconds.
- **Multi-turn editing:** change a product, background, lighting or aspect ratio in a follow-up turn instead of starting over.
- **Better references:** combine character, product or style images with motion clips of up to three seconds and audio cues.
- **Speech and camera:** more natural dialogue and lip-sync, and fewer unwanted jump cuts in long camera moves.

Google says outputs carry an imperceptible SynthID watermark, and Provisioned Throughput is available for business use. It also notes that fast sports action, rapid script changes and complex physics are still being improved.

## What a clip costs

![Cost of Gemini Omni 1.2 Flash 720p clips: $0.35 for 5 seconds, $0.70 for 10 seconds, $1.05 for 15 seconds](/img/blog/gemini-omni-1-2-cost-bars.svg)
*Our arithmetic at Google's $0.07 per second 720p price. Illustration, not a screenshot.*

At $0.07 per second for 720p, our arithmetic gives $0.35 for a 5-second clip, $0.70 for 10 seconds and $1.05 for a full 15 seconds. Ten 15-second ad variants would be about $10.50 before any upscaling. Check the Gemini API pricing page for 360p, 1080p and 4K rates before you budget a campaign.

## The draft-edit-upscale workflow

![Workflow: draft at 360p or 720p, fix with a follow-up edit, then upscale the best take to 1080p or 4K](/img/blog/gemini-omni-1-2-workflow.svg)
*The cost-saving workflow Google describes in its announcement. Illustration, not a screenshot.*

Google's own advice is to draft fast at 360p or 720p, fix one detail with a follow-up edit rather than regenerating the whole clip, and upscale only your best take to 1080p or 4K. In practice:

1. Write the shot list and pick 16:9 or 9:16.
2. Generate a short 720p draft to check framing and motion.
3. Use follow-up turns for small fixes.
4. Generate the full-length clip only once the look is right, then upscale.

For developers, the Google Cloud docs list the model ID `gemini-omni-1.2-flash` in the global region, up to 10 images and 3 videos per prompt, and first/last-frame and extension outputs of 3 to 10 seconds.

## Where to use it

You can prototype in [Google AI Studio](/t/google-ai-studio.html) or the Google Cloud console. For non-developers, Google lists [Flow](/t/google-flow.html) for scene direction, Google Vids (15-second clips at no additional cost with a Google account or Workspace), the Gemini app (rolling out to Google AI Ultra subscribers) and Google Ads. The Verge confirms the 15-second length and the price cut.

For context, compare our [AI video API pricing guide](/blog/ai-video-generation-api-pricing.html), the [best AI video generators](/blog/best-ai-video-generators.html) and [Kling 4.0 Flash](/blog/kling-4-0-flash-open-to-everyone-guide.html).

## Sources

- [Gemini Omni 1.2 Flash: fast and cost-effective with longer clips, Google (5 Nov 2026)](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- [Google's Gemini Omni 1.2 Flash can generate clips up to 15 seconds long, The Verge (5 Nov 2026)](https://www.theverge.com/tech/1027845/googles-gemini-omni-1-2-flash-can-generate-clips-up-to-15-seconds-long)
- [Gemini Omni 1.2 Flash, Google Cloud documentation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash)

## FAQ

### How long can Gemini Omni 1.2 Flash videos be?
From 3 to 15 seconds, set in one-second steps. Omni 1.1 topped out at 10 seconds.

### How much does Gemini Omni 1.2 Flash cost?
Google lists $0.07 per second for 720p, 30% less than Omni 1.1, so a 15-second clip is about $1.05.

### Are the videos watermarked?
Yes. Google says outputs carry an imperceptible SynthID watermark.

### Can I use it without coding?
Yes, through Flow, Google Vids, the Gemini app for AI Ultra subscribers and Google Ads.
