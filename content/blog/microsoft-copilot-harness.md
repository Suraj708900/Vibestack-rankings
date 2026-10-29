title: Microsoft Copilot Harness: What It Is, Foundry Pricing and Limits
keyword: microsoft copilot harness
secondary: copilot harness foundry, copilot harness pricing, copilot harness sdk, github copilot harness, foundry agent service harness, copilot harness regions
intent: news
cluster: News
pillar: /blog/how-to-build-an-ai-agent.html
description: Microsoft opened its Copilot harness to developers via Foundry on 28 Oct 2026. What it does, the 1 Dec pricing, regions, limits and who should try it.
category: ai-agents
cover: us-M5tzZtFCOfs
cover_alt: Blue network cables plugged into a rack of servers
cover_credit: Photo by Taylor Vick on Unsplash
cover_source: https://unsplash.com/photos/cable-network-M5tzZtFCOfs?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Microsoft Copilot Harness in Foundry: Pricing and Limits
seo_description: Microsoft opened its Copilot harness to developers via Foundry on 28 Oct 2026. What it does, the 1 Dec pricing, regions, limits and who should try it.
schema_type: NewsArticle
date: 2026-10-29
published_at: 2026-10-29T10:25:00+05:30
author: Suraj Kumar
---
**The Microsoft Copilot harness is the agent engine behind GitHub Copilot, Copilot Studio, the Copilot CLI and VS Code, and since 28 October 2026 developers can use it to build their own agents through Microsoft Foundry.** You can download an SDK or let Foundry Agent Service run the harness for you in public preview. Harness runtime is free until 1 December 2026; after that, sandbox compute costs **$0.0994 per vCPU-hour** and memory **$0.0118 per GiB-hour**, with model inference and tools billed separately ([Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/)).

The announcement came from Tina Schuchman, Microsoft's CVP for Foundry, and Vladimir Fedorov, GitHub's CTO, on the [Official Microsoft Blog](https://blogs.microsoft.com/blog/2026/10/28/introducing-the-microsoft-copilot-harness-unlocking-the-potential-of-truly-multi-model-agentic-work/). Reuters carried a short news item on the launch, and [Visual Studio Magazine](https://visualstudiomagazine.com/articles/2026/10/28/microsoft-opens-github-built-copilot-harness-to-developers-through-foundry.aspx) covered it the same day. We have not tested the harness ourselves; everything below comes from Microsoft's own pages and that coverage.

## Copilot harness at a glance (as of 29 Oct 2026)

| Item | Detail |
| --- | --- |
| What it is | The orchestration layer around a model: agent loop, context, tools, sandbox and controls |
| Announced | 28 October 2026 |
| Status | Public preview in Foundry Agent Service; SDK also downloadable |
| Models | Microsoft says 20+ frontier models plus bring your own key |
| Price | Runtime free until 1 Dec 2026, then $0.0994/vCPU-hour and $0.0118/GiB-hour |
| Regions (Foundry) | Australia East, Canada Central, Central US, Germany West Central, Japan East, Sweden Central, UK South, West Europe, West US |
| Also announced | Long-running resilience for hosted agents, now generally available |

## What is an agent "harness"?

A model can reason about a task, but it cannot finish real work on its own. It needs instructions, the right context, tools it is allowed to call, somewhere safe to run code and a loop that keeps going until the job is done. Microsoft's executives put it simply: "If the model supplies the intelligence, the harness is everything around the model."

Most teams that build agents end up writing this plumbing themselves. If you have followed our guide on [how to build an AI agent](/blog/how-to-build-an-ai-agent.html), you know the loop, tool routing and context management take more effort than the prompt. Microsoft's pitch is that you should rent the harness it already maintains for its own products instead of building and updating your own every time a new model ships.

## Where the harness came from

Microsoft says GitHub engineers built the harness, and the company has now adopted it company-wide. It powers Copilot Code, Copilot Studio, the GitHub Copilot app, the Copilot CLI and VS Code. Copilot Studio users have already been building on it under its old name: Microsoft's Copilot Studio team says the "GitHub Copilot harness" has been renamed the Microsoft Copilot harness, and existing agents keep working with no change to capabilities or billing ([Copilot Studio blog](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/the-github-copilot-harness-in-copilot-studio-is-now-the-microsoft-copilot-harness/)).

That history is the main selling point. The same engine that runs GitHub Copilot's coding agent, which developers already compare against tools like Cursor in our [GitHub Copilot vs Cursor](/blog/github-copilot-vs-cursor.html) guide, is now something you can put inside your own app.

## What you get in Foundry Agent Service

The Foundry Blog lists four building blocks in the preview:

- **Reusable skills:** package instructions, scripts and supporting files into procedures an agent can reuse across tasks.
- **Connected tools:** connect supported Foundry tools and [Model Context Protocol (MCP)](/blog/mcp-explained.html) tools, with authentication and approvals you configure explicitly.
- **Execution and delegation:** agents can work with files and code, and hand bounded tasks to built-in subagents while the main agent coordinates.
- **Source-controlled agent definitions:** build and test in the Foundry portal, or keep agent definitions next to your application code and deploy with `azd`.

Microsoft runs the agent loop and the sandbox. You bring the instructions, skills, tools and model choice.

## Pricing: free now, metered from 1 December

According to the Foundry Blog, billing for the harness starts on **1 December 2026** with consumption-based pricing:

| Meter | Price from 1 Dec 2026 |
| --- | --- |
| Sandbox compute | $0.0994 per vCPU-hour |
| Sandbox memory | $0.0118 per GiB-hour |
| Model inference, tools, connected services | Billed separately at their own rates |

Before 1 December, harness runtime is free, but you still pay for model tokens and any separately billed tools. Microsoft notes that prices may vary by region and agreement. If you are comparing costs across providers, our [AI agent hosting options](/blog/ai-agent-hosting-options.html) guide explains how sandbox time and token costs add up.

## Limits to know before you build

Microsoft's [quotas and limits page](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/limits-quotas-regions) is more detailed than the launch posts. Key preview limits for the harness in Foundry:

- **Regions:** only the nine regions listed above. No Indian Azure region (such as Central India) is on the list as of 29 October.
- **Models:** you need a deployed model that supports reasoning and tool calling. Bring your own model (BYOM) is not supported in Foundry Agent Service, even though Microsoft's main post mentions bring-your-own-key support for the harness overall.
- **Foundry Memory:** not supported. Conversation history and workspace files still work.
- **Sandbox:** managed by Foundry. CPU, memory and lifecycle settings are not configurable.
- **Skills:** up to 50 top-level skill references per agent.
- **Inputs:** text, image and file over HTTP. Audio input and WebSocket requests are not supported.
- **Function tools:** `strict: true` schemas are not supported.

Visual Studio Magazine also reports that the harness has to be chosen when you create an agent; you cannot yet switch an existing agent over.

## What it means for developers in India

Indian developers can use the preview, but any harness running in Foundry will sit in one of the nine listed regions, not in India. For startups and enterprises with data-residency rules, such as those in banking or government work, that matters. The [CERT-In advisory on AI agents](/blog/cert-in-ai-agents-advisory-india.html) is also worth reading before you let an agent run shell commands or call internal tools. Billing is in US dollars per hour, so check the Azure pricing calculator for your agreement before December.

## Who should try it

- **Teams already on Azure** who want a managed agent loop without building their own.
- **Copilot Studio makers**, who are already on this harness under its old name.
- **Developers who switch models often**, since Microsoft says the harness works across 20+ models.

If you need full control of the agent loop, open-source runtimes such as AWS Infinity or your own framework are still options. Microsoft itself says its platforms remain open to other harnesses and frameworks.

## FAQ

### What is the Microsoft Copilot harness?

It is the agent engine Microsoft uses in GitHub Copilot, Copilot Studio, the Copilot CLI and VS Code. It handles the agent loop, context, tools, sandbox and controls around an AI model. Since 28 October 2026 developers can use it through Microsoft Foundry.

### How much does the Copilot harness cost?

Harness runtime is free until 1 December 2026. From then, Foundry charges $0.0994 per vCPU-hour for sandbox compute and $0.0118 per GiB-hour for memory. Model inference and tools are billed separately.

### Is the Copilot harness the same as the GitHub Copilot harness?

Yes. Microsoft renamed the GitHub Copilot harness to the Microsoft Copilot harness to reflect that it now runs across Microsoft's Copilot products. Existing Copilot Studio agents keep working unchanged.

### Is the Copilot harness available in India?

You can use it from India, but in Foundry Agent Service it runs only in nine regions, none of them in India, as of 29 October 2026.

### Can I use my own model with the Copilot harness?

In Foundry Agent Service, bring your own model (BYOM) is not supported; you pick a supported model that can reason and call tools. Microsoft's announcement says the harness overall supports bring your own key.
