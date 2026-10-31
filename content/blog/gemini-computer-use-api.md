title: Gemini Computer Use API Is Now Generally Available: What Developers Get
keyword: gemini computer use api
secondary: gemini computer use, gemini computer use model, gemini computer use agent, gemini computer use tool, computer use api gemini, gemini 3.8 flash computer use, computer use api google
intent: news
cluster: News
pillar: /category/agent-frameworks.html
description: The Gemini Computer Use API is now generally available. What GA covers, supported models, pricing, safety controls and how the agent loop works before you ship.
category: agent-frameworks
cover: us-qu8w7x-0gw4
cover_alt: A MacBook Pro laptop on a white table
cover_credit: Photo by Devin Pickell on Unsplash
cover_source: https://unsplash.com/photos/macbook-pro-on-white-table-qu8w7x-0gw4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Gemini Computer Use API Now Generally Available
seo_description: The Gemini Computer Use API is now generally available. What GA covers, supported models, pricing, safety controls and how the agent loop works before you ship.
schema_type: NewsArticle
date: 2026-10-31
published_at: 2026-10-31T12:30:00+05:30
author: Suraj Kumar
---
The **Gemini Computer Use API** is out of preview. On 30 October 2026, Google's [Gemini API release notes](https://ai.google.dev/gemini-api/docs/changelog) said the Computer Use tool is now generally available (GA) across both the Interactions API and the GenerateContent API. Computer Use lets a Gemini model look at screenshots and return clicks, typing and scrolling for your code to carry out, so you can build agents that operate a browser, a phone or a desktop. Here is what GA covers, which models support it, the safety controls you should switch on, and how it fits into an agent you build yourself.

## What happened

Computer Use had been in preview for about a year. Google first released a Gemini 2.5 Computer Use preview model in October 2025, then brought the tool to newer preview models during 2026. The 30 October changelog entry moves the tool to general availability on both of Google's main API surfaces, which matters for teams that avoid preview features in production.

Google has not published a separate launch blog post for the GA; the primary sources are the changelog line and the updated [Computer Use documentation](https://ai.google.dev/gemini-api/docs/computer-use). Coverage so far comes mostly from smaller tech news sites, so treat Google's docs as the reference for details.

## Key details from Google's docs

| Item | What the docs say |
|---|---|
| Status | Generally available on the Interactions and GenerateContent APIs (30 Oct 2026) |
| Environments | Browser, mobile and desktop |
| Models listed | `gemini-4-argon`, `gemini-3.8-flash` (used in Google's examples), `gemini-3.5-flash-lite`, `gemini-3-flash-preview` |
| Python SDK | `google-genai` 2.7.0 or higher |
| Coordinates | Normalized to a 1000 x 1000 grid; your code scales them to the real screen |
| Action explanations | Each action carries an `intent` field explaining why the model chose it |
| Safety decisions | Actions can come back as allowed, `require_confirmation` or blocked |
| Prompt injection check | Opt-in `enable_prompt_injection_detection` scans screenshots for hidden instructions |
| Pricing | Not available on the free tier; on the paid tier it is charged as regular tokens at the model's price ([pricing page](https://ai.google.dev/gemini-api/docs/pricing)) |

The docs list built-in safety policy categories, such as financial transactions, sensitive data changes, communication tools, account creation, consent settings and legal agreements. You can override some of them, but Google warns the model may still ask for confirmation, so your app should always handle that case.

## How a Computer Use agent works

Computer Use is a client-side tool. The model never touches your machine directly. The loop looks like this:

1. You send a task and a screenshot of the current screen.
2. The model replies with a function call, for example a click at certain coordinates with an `intent`.
3. Your code checks the safety decision, asks the user if confirmation is required, then performs the action, for example with Playwright in a browser.
4. You send back a new screenshot and the current URL, and repeat until the model stops calling functions.

Google says to run the agent in a sandboxed VM or container, and its reference implementation includes a Docker-based sandbox to start from. You can also exclude built-in actions and add your own functions, such as a custom step that hands control back to the user.

## What it means for builders

- **Production is now an option.** If you held off because the tool was preview-only, GA removes that blocker. You need the paid tier, and each loop step sends a screenshot, so estimate token costs with our [AI API pricing guide](/blog/ai-api-pricing-guide.html) before you scale.
- **Turn on the safety features.** Enable prompt injection detection, keep confirmation prompts for payments and account changes, and never run the agent on your main machine. Our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) covers the basics.
- **Plan where the agent runs.** A browser agent needs a place to keep a headless browser alive. See our guide to [AI agent hosting options](/blog/ai-agent-hosting-options.html).
- **Fit it into a bigger agent.** Computer Use is one tool among many. Start with [how to build an AI agent](/blog/how-to-build-an-ai-agent.html), and see Google's other recent developer release, the [Gemini API CLI and Agent Compute Engine](/blog/google-agent-compute-engine-gemini-api-cli.html).

## Timeline

- **7 October 2025:** Gemini 2.5 Computer Use preview model released.
- **2026:** Computer Use added to newer preview models, including Gemini 3 Flash preview and Gemini 3.5 Flash.
- **27 October 2026:** Gemini API CLI beta released (separate update).
- **30 October 2026:** Computer Use becomes generally available on the Interactions and GenerateContent APIs.

## FAQ

### What is the Gemini Computer Use API?

It is a tool in the Gemini API that lets a model control a computer interface. The model reads screenshots and returns actions such as click, type and scroll, and your own code carries them out in a browser, mobile or desktop environment.

### Which models support Gemini Computer Use?

Google's docs list gemini-4-argon, gemini-3.8-flash, gemini-3.5-flash-lite and gemini-3-flash-preview. Google's code examples use gemini-3.8-flash.

### Is the Gemini Computer Use API free?

No. Google's [pricing page](https://ai.google.dev/gemini-api/docs/pricing) lists Computer Use as not available on the free tier. On the paid tier there is no separate tool fee: it is charged as regular tokens at the price of the model you use, and every screenshot you send adds input tokens.

### Gemini Computer Use agent safe hai kya?

Model khud aapke computer par kuch nahi karta, aapka code action chalata hai. Google kehta hai ki agent ko sandbox VM ya container mein chalayein, prompt injection detection on rakhein, aur payment ya account wale steps par user se confirm karwayein.

Sources: [Gemini API release notes](https://ai.google.dev/gemini-api/docs/changelog) · [Gemini API Computer Use docs](https://ai.google.dev/gemini-api/docs/computer-use) · [GenerateContent Computer Use docs](https://ai.google.dev/gemini-api/docs/generate-content/computer-use) · [Google Cloud Computer Use docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use) · [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) · [Google's reference implementation on GitHub](https://github.com/google-gemini/computer-use-preview)
