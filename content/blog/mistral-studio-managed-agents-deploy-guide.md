title: Mistral Studio Managed Agents: Build Locally, Then Ship With agents serve or agents deploy
keyword: mistral studio managed agents
secondary: mistral agents sdk, mistral agents deploy, mistral mcp server
intent: informational
cluster: Agent frameworks
pillar: /blog/how-to-build-an-ai-agent.html
description: Mistral Studio now runs managed agents that survive crashes and wait for approvals. The three run modes, session limits, the MCP server and preview caveats.
category: agent-frameworks
cover: us-8qEB0fTe9Vw
cover_alt: Laptop screen showing colourful code, like a developer building a Mistral Studio managed agent
cover_credit: Photo by Mohammad Rahmani on Unsplash
cover_source: https://unsplash.com/photos/laptop-screen-displaying-colorful-code-8qEB0fTe9Vw?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Mistral Studio Managed Agents: Run Modes and Limits
seo_description: Mistral Studio now runs managed agents that survive crashes and wait for approvals. The three run modes, session limits, the MCP server and preview caveats.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-mistral-studio-managed-agents-deploy-guide.html)*

**On 5 November 2026 Mistral expanded Studio with managed agents and apps, alongside workflow, observability and evaluation updates. Managed agents run multi-step jobs for hours or days, resume after a crash and pause for a person's approval.** Here is how the pieces fit and how to go from a laptop test to production.

## The building blocks

Mistral's docs describe an agent as a model plus a harness. The Agents SDK (`mistralai-agents`) runs the model-and-tool loop and records every step in a session. An optional environment is a sandbox where the agent runs shell commands and edits files; by default an agent has none. Agents can also use your tools, MCP servers, connectors and skills, delegate to subagents, and run hooks at key points.

## Pick a run mode

![Table of Mistral Managed Agents run modes: in your code, agents serve and agents deploy](/img/blog/mistral-managed-agents-run-modes.svg)
*From Mistral's Managed Agents docs. Illustration, not a screenshot.*

- **Develop:** `agents.Agent(...)` in your code, or `agents chat`. The session lives in your process and ends with it.
- **Self-hosted production:** `agents serve` runs the harness and your tools on your servers. Mistral stores the session, so it survives a crash.
- **Mistral-managed:** `agents deploy` runs everything on Mistral, and you host nothing.

The docs' hello world is short: set `MISTRAL_API_KEY`, create `agents.Agent(model="mistral-large-4")`, call `agent.run("Say hello")` and run the file with `uv run python main.py`. Add a tool next, then deploy.

## Limits and approvals

By default a deployed session ends after 24 hours, or after 4 hours idle, and you can raise both. If the machine running it crashes, the turn continues from its last finished model or tool call. Approvals wait one hour by default, even while your app is closed. Each turn shows up as a trace in Studio with no setup.

![A managed agent turn that pauses for human approval before a sensitive action](/img/blog/mistral-managed-agents-approval-flow.svg)
*Pattern from Mistral's payment review example. Illustration, not a screenshot.*

## MCP server and apps

The new Mistral MCP server lets developers build with Mistral Vibe or the coding agent they already use, test locally and deploy to Studio with one command, as both Mistral and Technobezz report. Studio apps add hosting, sign-in and access controls, and can be published at their own link or inside Mistral Vibe. Studio can run in Mistral's cloud, your VPC or on premises.

## Preview caveat

Managed Agents and the Agents SDK are in public preview. Mistral warns that the API, behaviour and limits can change, and an update may need code changes. Pin versions and keep a small test suite.

Background reading: our [Mistral Large 4 guide](/blog/mistral-large-4.html), [how to build an AI agent](/blog/how-to-build-an-ai-agent.html), [MCP explained](/blog/mcp-explained.html) and the [Mistral AI tool page](/t/mistral-ai.html).

## Sources

- [Build Enterprise Agents, Workflows and Apps in Mistral Studio, Mistral (5 Nov 2026)](https://mistral.ai/news/build-with-studio/)
- [Managed Agents overview, Mistral docs](https://docs.mistral.ai/studio/agents/overview)
- [Mistral Studio Adds Managed Agents and Apps for Business Tasks, Technobezz](https://www.technobezz.com/news/mistral-studio-adds-managed-agents-apps)

## FAQ

### Do I have to use Mistral's cloud?
No. You can self-host the harness with `agents serve`, and Studio can run in your VPC or on premises.

### Can a task run for days?
Yes. Sessions default to 24 hours total and 4 hours idle, and both limits can be raised.

### Is Managed Agents generally available?
No. It is in public preview, and Mistral says its API and limits may change.

### Which model should I start with?
Mistral's hello-world example uses mistral-large-4.
