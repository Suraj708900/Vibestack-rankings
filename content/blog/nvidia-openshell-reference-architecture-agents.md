title: NVIDIA Launches the OpenShell Reference Architecture to Contain and Govern AI Agents
keyword: nvidia openshell reference architecture
secondary: nvidia openshell, nvidia sentry bluefield-4, ai agent sandbox runtime, gtc berlin 2026 agents, secure ai agent infrastructure
intent: news
cluster: News
pillar: /blog/ai-agent-hosting-options.html
description: NVIDIA announced the OpenShell Reference Architecture at GTC Berlin on 21 October 2026, a full-stack blueprint for sandboxing, monitoring and enforcing rules on enterprise AI agents.
category: agent-frameworks
cover: us-OnI_TNcIv9U
cover_alt: A rack of server equipment lit green in a dark room
cover_credit: Photo by Tyler on Unsplash
cover_source: https://unsplash.com/photos/a-rack-of-electronic-equipment-in-a-dark-room-OnI_TNcIv9U?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: NVIDIA OpenShell Reference Architecture for AI Agents
seo_description: At GTC Berlin, NVIDIA launched the OpenShell Reference Architecture to sandbox, monitor and police AI agents with BlueField-4 enforcement. What it means.
schema_type: NewsArticle
date: 2026-10-23
author: Suraj Kumar
published_at: 2026-10-23T16:18:00+05:30
updated: 2026-10-31
updated_at: 2026-10-31T14:30:00+05:30
---
NVIDIA wants to be the place where enterprise AI agents are not just run but also kept on a leash. At its **GTC Berlin** event on **21 October 2026**, the company [announced the OpenShell Reference Architecture](https://nvidianews.nvidia.com/news/openshell-reference-architecture), a blueprint that combines its open-source **OpenShell** agent runtime with NVIDIA hardware for running, watching and stopping agents.

## What happened

OpenShell itself is an open-source runtime ([GitHub](https://github.com/NVIDIA/OpenShell), Apache 2.0 licence) that puts each agent in a sandbox and controls what it can reach. The new reference architecture builds a full stack around it, according to NVIDIA:

- **Vera Rubin** systems run the models, including NVIDIA's Nemotron models.
- **Vera CPUs** run the agent harnesses and tool calls.
- **BlueField-4 DPUs** run new **NVIDIA Sentry** security software, which monitors agent behaviour outside the agent's own system and, NVIDIA says, can quarantine an agent within milliseconds if it tries to leave its boundary.

NVIDIA's [technical blog](https://developer.nvidia.com/blog/how-nvidia-openshell-reference-architecture-secures-and-governs-ai-agent-workloads-at-scale/) describes four software parts: a **Gateway**, a **Supervisor**, the **Sandbox** and a **Policy Prover** that formally checks what a policy allows. It presents BlueField and Sentry as extra protection for deployments that need it.

"Agents can think on Rubin, act on Vera and be governed on BlueField," CEO Jensen Huang said in the announcement. NVIDIA lists many companies working with the architecture, including Anthropic, OpenAI, Google, Meta, Microsoft, AWS, CrowdStrike, Palo Alto Networks, SAP and ServiceNow, and says it runs on Linux and Kubernetes from Canonical, SUSE and Red Hat, on Windows using Microsoft Execution Containers, and on AWS, Google Cloud and Azure.

## Key details

| | Detail |
|---|---|
| Announced | 21 October 2026, GTC Berlin |
| Core software | OpenShell runtime, open source on GitHub (Apache 2.0) |
| Hardware in the blueprint | Vera Rubin (inference), Vera CPUs (harnesses), BlueField-4 DPUs with Sentry (enforcement); edge on RTX Spark, DGX Spark and DGX Station |
| Vendor performance claims | Up to 20% more agent capacity with Sentry; 30x higher throughput per megawatt on Vera Rubin NVL72 for agentic work (NVIDIA figures, not independently tested) |
| Caveats | The Register notes the full blueprint needs NVIDIA hardware, OpenShell has open security issues on GitHub, and it collects telemetry by default with an opt-out |

[The Register's coverage](https://www.theregister.com/ai-and-ml/2026/10/21/nvidia-picks-openshell-to-tame-ai-gents/5304319) is a useful counterweight to the launch claims.

## What it means for builders

The headline hardware is for big companies, but the ideas are worth copying today, and the core runtime is free and open source.

- **Treat agents as untrusted code.** OpenShell's design starts from the assumption that the agent may misbehave, so authority sits outside it. That is the same lesson as this week's outside review of OpenAI's agent monitoring, covered in [METR and Redwood Red-Teamed OpenAI's Agent Monitoring](/blog/metr-redwood-openai-monitoring-red-team.html).
- **Broker credentials instead of pasting keys.** A gateway that hands out credentials only when needed is far safer than an `.env` file inside the agent's sandbox. Our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) covers the basics.
- **You can sandbox without NVIDIA silicon.** For side projects, hosted sandboxes such as [E2B](/t/e2b.html) or containers on a cheap VPS give you most of the isolation. Compare options in our [AI agent hosting guide](/blog/ai-agent-hosting-options.html).
- **Check telemetry settings.** If you try OpenShell, read its telemetry notes and opt out if you handle client data.

NVIDIA's partner list is long, but "working with" is not the same as shipping. Wait for named production deployments before treating this as an industry standard.

## Sources

- [NVIDIA Newsroom: NVIDIA Launches OpenShell Reference Architecture for Safe AI Agents](https://nvidianews.nvidia.com/news/openshell-reference-architecture)
- [NVIDIA Technical Blog: How NVIDIA OpenShell Reference Architecture Secures and Governs AI Agent Workloads at Scale](https://developer.nvidia.com/blog/how-nvidia-openshell-reference-architecture-secures-and-governs-ai-agent-workloads-at-scale/)
- [The Register: Nvidia picks OpenShell to tame AI gents](https://www.theregister.com/ai-and-ml/2026/10/21/nvidia-picks-openshell-to-tame-ai-gents/5304319)
- [NVIDIA Blog: GTC Berlin 2026 keynote live updates](https://blogs.nvidia.com/blog/gtc-berlin-2026-keynote/)
- [GitHub: NVIDIA/OpenShell](https://github.com/NVIDIA/OpenShell)

**Related reading:** [Google Agent Compute Engine and Gemini API CLI](/blog/google-agent-compute-engine-gemini-api-cli.html) and [AWS Infinity: Open-Source AI Agent Runtime](/blog/aws-infinity-ai-agent-runtime.html).

## FAQ

### What is NVIDIA OpenShell?

OpenShell is NVIDIA's open-source runtime for autonomous AI agents. It runs agents in sandboxes and controls their access to tools, credentials and networks. It is published on GitHub under the Apache 2.0 licence.

### What is the OpenShell Reference Architecture?

It is NVIDIA's full-stack blueprint, announced on 21 October 2026, that combines OpenShell with Vera Rubin systems, Vera CPUs and BlueField-4 DPUs running NVIDIA Sentry to build, monitor and enforce rules on enterprise agents.

### Do I need NVIDIA hardware to use OpenShell?

The full reference architecture is built on NVIDIA hardware. NVIDIA's technical blog presents BlueField and Sentry as extra protection for deployments that need it, and the OpenShell software itself is open source.

### What is NVIDIA Sentry?

Sentry is NVIDIA security software that runs on BlueField-4 DPUs. NVIDIA says it monitors agent behaviour out of band and can quarantine an agent in milliseconds if it breaks policy.
