title: Kimi Hosted Agents: Run Long Agent Jobs Without Building Your Own Harness (kha CLI Guide)
keyword: kimi hosted agents
secondary: kimi kha cli, moonshot hosted agents, harness as a service
intent: informational
cluster: Agent frameworks
pillar: /blog/ai-agent-hosting-options.html
description: Moonshot's Kimi Hosted Agents runs long agent jobs in managed sandboxes. When to use it over the raw API, kha CLI setup, billing and enterprise-only parts.
category: agent-frameworks
cover: us-XkdQTjikmjI
cover_alt: Abstract render of white towers linked by copper wiring, suggesting managed cloud infrastructure for Kimi Hosted Agents
cover_credit: Photo by Brecht Corbeel on Unsplash
cover_source: https://unsplash.com/photos/white-towers-with-copper-wiring-XkdQTjikmjI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Kimi Hosted Agents: kha CLI Setup, Uses and Billing
seo_description: Moonshot's Kimi Hosted Agents runs long agent jobs in managed sandboxes. When to use it over the raw API, kha CLI setup, billing and enterprise-only parts.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-kimi-hosted-agents-kha-cli-guide.html)*

**Moonshot AI formally launched Kimi Hosted Agents on 5 November 2026. It sells the agent harness, meaning sessions, tool execution, sandboxes and recovery, as a cloud service, so a team can run long or multi-agent jobs without building that runtime first.** Here is when it fits, how to run a first task and what you pay for.

## Hosted Agents or the plain API?

Kimi's docs put the two side by side. The model inference API suits teams that want their own harness and fine control. Hosted Agents is a prebuilt, configurable service for long-running or asynchronous work where you do not want to build sandboxes and session storage. Kimi pitches it for internal jobs such as monitoring and operations response, and for agents inside products, such as an in-app research or support assistant.

![Comparison of the Kimi inference API and Kimi Hosted Agents](/img/blog/kimi-hosted-agents-vs-api.svg)
*Based on Kimi's Hosted Agents overview. Illustration, not a screenshot.*

## Run a first task with kha

Kimi recommends the kha CLI, which you can drive in plain language from coding assistants such as Kimi Code, Claude Code or Codex.

1. Create a Kimi open platform account and an API key under organisation management, then API management.
2. On macOS or Linux, run the install script from the quickstart, add `~/.local/bin` to your PATH and run `kha login`, pasting the key at the hidden prompt.
3. Pick an agent, prepare its environment, create a session, send a message, then download the output files.

The same flow works over REST, or in the web console without an API key. Sessions are stateful: history, sandbox state and output files stay on Kimi's servers until you archive and delete them.

## What is included

- More than 140 skills and 30 plugins for web retrieval, data queries, office documents and content generation, plus your own tools and MCP services.
- Isolated sandboxes, network access controls, stoppable sessions, execution records and audit export.
- Official templates; Unite.AI counts 12, including eight for finance and an SRE incident-response example.

## Billing and limits

![The three billing parts of Kimi Hosted Agents and which features are enterprise-only](/img/blog/kimi-hosted-agents-billing.svg)
*Billing parts from Kimi's docs; sandbox rate as reported by Unite.AI. Illustration, not a screenshot.*

Billing is usage-based with three parts: model tokens, sandbox runtime and plugin calls. Unite.AI reports the sandbox rate as ¥0.072 per hour; confirm on Kimi's pricing page before you budget. Kimi Inference Hook, which screens inputs and tool results against your own rules before each model call, and self-hosted sandboxes are limited to enterprise-verified users. Kimi says self-hosting is not private deployment, because tool data still passes through its inference interface.

For the model itself, see our [Kimi K3.1 Pro guide](/blog/kimi-k3-1-pro-open-weights.html). Compare [AI agent hosting options](/blog/ai-agent-hosting-options.html), review [how to build an AI agent](/blog/how-to-build-an-ai-agent.html), or open the [Kimi tool page](/t/kimi.html).

## Sources

- [Kimi Hosted Agents launch post, Kimi (5 Nov 2026, Chinese)](https://www.kimi.com/news/kimi-hosted-agents)
- [Hosted Agents overview, Kimi platform docs](https://platform.kimi.com/docs/hosted-agents/overview)
- [Hosted Agents quickstart, Kimi platform docs](https://platform.kimi.com/docs/hosted-agents/quickstart)
- [Kimi Formally Launches Hosted Agents, Unite.AI](https://www.unite.ai/kimi-formally-launches-hosted-agents-for-enterprise-ai-workloads/)

## FAQ

### Is Kimi Hosted Agents free?
No. You pay for model tokens, sandbox time and plugin calls.

### Do I need to write code?
No. The web console covers basic setup, runs and outputs; the CLI and API suit developers.

### Can my data stay entirely on my servers?
No. Self-hosted sandboxes are enterprise-only, and model calls still go through Kimi.

### Where do I sign up?
At platform.kimi.com with a Kimi open platform account.
