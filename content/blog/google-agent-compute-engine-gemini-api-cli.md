title: Google Announces Agent Compute Engine and a Gemini API CLI for Coding Agents
keyword: google agent compute engine
secondary: gemini api cli, gemini-api cli install, agent compute engine microvm, agntcon mcpcon google, google cloud ai agents sandbox
intent: news
cluster: News
pillar: /blog/ai-agent-hosting-options.html
description: Google announced Agent Compute Engine on 22 October 2026, a microVM service for running AI agents (preview in coming months), days after releasing the experimental Gemini API CLI.
category: agent-frameworks
cover: p-11086520
cover_alt: Streak of light crossing a dark night sky
cover_credit: Photo via Pexels
cover_source: https://www.pexels.com/photo/11086520/
cover_license: Pexels License (free to use, no attribution required) https://www.pexels.com/license/
seo_title: Google Agent Compute Engine and Gemini API CLI
seo_description: Google announced Agent Compute Engine, a microVM per AI agent with preview due in coming months, after shipping the experimental Gemini API CLI on 19 Oct 2026.
schema_type: NewsArticle
date: 2026-10-23
author: Suraj Kumar
published_at: 2026-10-23T12:15:00+05:30
updated: 2026-10-31
updated_at: 2026-10-31T14:30:00+05:30
---
Google made two moves this week for people building AI agents. On **22 October 2026** it announced **Agent Compute Engine**, a Google Cloud service that gives each agent its own isolated virtual machine. Three days earlier, on 19 October, it released an experimental **Gemini API CLI** (`gemini-api`) built for terminals and coding agents.

## What happened

In its [Google Cloud blog post](https://cloud.google.com/blog/topics/ai-infrastructure/introducing-agent-compute-engine-and-expanded-agent-governance), Google said Agent Compute Engine already powers Gemini's own agents and will reach Google Cloud customers in preview "in the coming months". [The New Stack](https://thenewstack.io/google-agent-compute-engine/) reports it was announced at the Linux Foundation's AGNTCon + MCPCon in San Jose. Separately, the [Gemini API CLI announcement](https://aistudio.google.com/learn/introducing-the-gemini-api-cli) describes a single zero-dependency binary for macOS, Linux and Windows that gives developers and shell-capable agents such as Claude Code, Codex and Cursor direct access to Gemini models, media generation and Managed Agents.

## Key details

| | Agent Compute Engine | Gemini API CLI |
|---|---|---|
| What it is | A hardware-isolated microVM for each agent | A command-line tool for the Gemini API |
| Status | Announced 22 Oct; preview "in the coming months" | Experimental preview, released 19 Oct |
| Notable features | Fast boot, pause and resume from snapshots, forking an environment into many copies, credentials injected outside the VM (per Google) | `--help` and `--schema` work offline, `--dry-run` validation, JSON output with `--jq` filtering |
| How to get it | Register interest with Google Cloud | Install script or `go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest` |

## What it means for builders

- **Sandboxing is becoming standard.** Running agent-written code in an isolated VM is now something the big clouds sell. Until Google's preview opens, compare today's options in our [agent hosting guide](/blog/ai-agent-hosting-options.html) and the [E2B tool page](/t/e2b.html).
- **A cleaner way for agents to call Gemini.** The CLI lets a coding agent check a request schema and dry-run a call before spending tokens. Get a key from [Google AI Studio](/t/google-ai-studio.html) and keep it in an environment variable, never in your repo.
- **Free tiers to try first.** See our list of [free LLM APIs](/free-apis/llm/) before paying for anything.

## Sources

- [Google Cloud Blog: Introducing Agent Compute Engine](https://cloud.google.com/blog/topics/ai-infrastructure/introducing-agent-compute-engine-and-expanded-agent-governance)
- [Google Cloud Blog: Agent Compute Engine deep dive](https://cloud.google.com/blog/topics/ai-infrastructure/agent-compute-engine-deep-dive)
- [Google AI Studio: Introducing the Gemini API CLI](https://aistudio.google.com/learn/introducing-the-gemini-api-cli)
- [The New Stack: Google turns the infrastructure behind Gemini's agents into a cloud service](https://thenewstack.io/google-agent-compute-engine/)

**Related reading:** [NVIDIA OpenShell Reference Architecture for AI Agents](/blog/nvidia-openshell-reference-architecture-agents.html), [AWS Infinity: Open-Source AI Agent Runtime](/blog/aws-infinity-ai-agent-runtime.html) and [How to Build an AI Agent](/blog/how-to-build-an-ai-agent.html).

## FAQ

### What is Google Agent Compute Engine?

It is a Google Cloud compute service that gives each AI agent its own hardware-isolated microVM. Google says it already runs Gemini's agents and will be available to customers in preview in the coming months.

### Can I use Agent Compute Engine now?

Not yet. Google says it is targeted for preview in the coming months, and you can register interest through Google Cloud.

### How do I install the Gemini API CLI?

Google gives a one-line install script for macOS and Linux, a PowerShell script for Windows, or `go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest`. You then set `GEMINI_API_KEY` or run `gemini-api configure`.

### Does the Gemini API CLI work with Claude Code or Cursor?

Google says it works with any coding agent that has shell access, naming Claude Code, Codex and Cursor among others.
