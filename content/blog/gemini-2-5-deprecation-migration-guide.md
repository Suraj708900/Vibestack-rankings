---
title: "Gemini 2.5 Pro and Flash Are Being Retired: A Migration Checklist Before 1 December"
description: "Google is retiring gemini-2.5-pro and gemini-2.5-flash. From 1 Dec 2026 calls auto-route to newer models. What changes, what it costs and how to migrate."
seo_title: "Gemini 2.5 Pro and Flash Deprecation: Migration Checklist"
seo_description: "Google is retiring gemini-2.5-pro and gemini-2.5-flash. From 1 Dec 2026 calls auto-route to newer models. What changes, what it costs and how to migrate."
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-XDVa7AHLSGA"
updated: 2026-11-10
updated_at: 2026-11-10T14:30:00+05:30
---

# Gemini 2.5 Pro and Flash Are Being Retired: A Migration Checklist Before 1 December

Google has deprecated gemini-2.5-pro and gemini-2.5-flash in the Gemini API. From 1 December 2026, requests to gemini-2.5-pro will automatically route to gemini-3.8-flash, and requests to gemini-2.5-flash will route to gemini-3.5-flash-lite, billed at the new model’s rates. Your app will not break with a “model not found” error, but its answers, speed and bill can change without any code change. Here is what to check before then.

Google’s Gemini API changelog entry of 2 November 2026 and its deprecations page say:

Using Google’s published paid-tier prices (standard, per million tokens):

For most 2.5 Pro users the rerouted calls will cost less per token, at least through 2026. Flash users see the same list price. The bigger risk is quality and behaviour: a Flash or Flash-Lite model is not a drop-in copy of the model you tested.

If you used 2.5 Pro for hard reasoning or coding, start with gemini-3.8-flash, which Google describes as its most intelligent Flash model for long-horizon engineering and agents. If you used 2.5 Flash for high-volume chat, tagging or translation, test gemini-3.5-flash-lite first. If quality drops, try the next model up before you ship.

Our take: auto-routing saves you from an outage, not from surprises. Pin your models, test this month, and you control the switch instead of Google’s calendar.

No. Google says requests will automatically route to gemini-3.8-flash and be billed at its rates, so calls keep working but answers may change.

No. Google’s announcement covers gemini-2.5-pro and gemini-2.5-flash only.

At current list prices, gemini-3.8-flash is cheaper than gemini-2.5-pro per token, but its price doubles on 1 January 2027. gemini-3.5-flash-lite has the same list price as gemini-2.5-flash.

No. Google says it is no longer available to select in AI Studio.

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

**Related reading:** [OpenRouter Guide: One API Key for Hundreds of AI Models](/blog/openrouter-guide.html), [Gemini CLI Tutorial 2026: Install, Auth and Antigravity](/blog/gemini-cli-terminal-coding-tutorial.html) and [Google Agent Compute Engine and Gemini API CLI](/blog/google-agent-compute-engine-gemini-api-cli.html).

## FAQ

### Will my gemini-2.5-pro code stop working on 1 December 2026?
No. Google says requests will automatically route to gemini-3.8-flash and be billed at its rates, so calls keep working but answers may change.

### Is gemini-2.5-flash-lite deprecated too?
No. Google’s announcement covers gemini-2.5-pro and gemini-2.5-flash only.

### Will the new models cost more?
At current list prices, gemini-3.8-flash is cheaper than gemini-2.5-pro per token, but its price doubles on 1 January 2027. gemini-3.5-flash-lite has the same list price as gemini-2.5-flash.

### Can I still use gemini-2.5-pro in Google AI Studio?
No. Google says it is no longer available to select in AI Studio.

## Sources

- https://ai.google.dev/gemini-api/docs/changelog
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/pricing
- https://neuralbrew.ai/en/articles/2026/11/google-gemini-2-5-pro-flash-deprecation-reroute/
- https://omniakey.com/blog/gemini-2-5-pro-deprecated-migration-guide
