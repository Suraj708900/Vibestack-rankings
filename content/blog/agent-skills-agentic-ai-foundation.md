title: Anthropic Donates Agent Skills to the Agentic AI Foundation
keyword: agent skills
secondary: agentic ai foundation, aaif, skill.md, agent skills anthropic, open responses, openenv, opensandbox, agent skills kya hai
intent: news
cluster: News
pillar: /blog/mcp-explained.html
description: Anthropic has donated Agent Skills, the SKILL.md standard, to the Linux Foundation's Agentic AI Foundation. What changes, what Open Responses, OpenEnv and OpenSandbox add, and what it means for builders.
category: agent-frameworks
cover: us-OqtafYT5kTw
cover_alt: A computer monitor showing lines of programming code in a dark code editor
cover_credit: Photo by Ilya Pavlov on Unsplash
cover_source: https://unsplash.com/photos/monitor-showing-java-programming-OqtafYT5kTw?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Anthropic Donates Agent Skills to the Agentic AI Foundation
seo_description: Anthropic gave Agent Skills, the SKILL.md standard, to the Agentic AI Foundation. What changes for builders, plus Open Responses, OpenEnv and OpenSandbox.
schema_type: NewsArticle
date: 2026-10-25
published_at: 2026-10-25T20:15:00+05:30
author: Suraj Kumar
---
**Agent Skills now has a neutral home.** On 22 October 2026, [Anthropic announced](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) that it is donating Agent Skills, the open standard behind `SKILL.md` files, to the Agentic AI Foundation (AAIF), which is run under the Linux Foundation. The same day, the [Linux Foundation said](https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox) AAIF had taken on four new projects at once: Agent Skills from Anthropic, Open Responses from OpenAI, OpenEnv from Hugging Face and OpenSandbox from Alibaba. [Search Engine Watch](https://searchenginewatch.com/anthropic-agent-skills-agentic-ai-foundation/) and [Subagentic](https://subagentic.ai/posts/aaif-open-responses-agent-skills/) also covered the move.

## What are Agent Skills?

A skill is simply a folder. Inside it is a `SKILL.md` file that teaches an AI agent how to do one specific task, plus any scripts or reference files that task needs. Anthropic says it built skills while working on Claude Code, because the agent was good at general work but often lacked the step-by-step procedures real business tasks need.

The format loads in stages. An agent first reads only each skill's name and description. It opens the full instructions only when a task matches, and pulls in extra files only if it needs them. That keeps the agent's context small even when hundreds of skills are installed.

Agent Skills kya hai, in short? It is a shared, open way to package "how we do this task here" so any compatible agent can learn it on demand.

## What exactly is being donated

According to Anthropic, the donation covers:

- The **Agent Skills name and logo**.
- The **GitHub organisation** that hosts the specification.
- The **agentskills.io** domain.

You can keep using the standard, or contribute to it, without joining AAIF. Engineers from Anthropic, Google, OpenAI and other companies will maintain it as individuals, with Anthropic's David Soria Parra and Mahesh Murag as lead maintainers.

Anthropic also shared adoption figures, which are its own numbers: more than 70 agent platforms have added Agent Skills support since the standard was published in December 2025, including ChatGPT, Cursor, GitHub Copilot and VS Code, and it says about 1 million skills have been published and nearly 280 million installed.

## Why it matters

This follows the same path as the Model Context Protocol (MCP), which Anthropic gave to AAIF less than a year ago. If you are new to that, our [MCP explainer](/blog/mcp-explained.html) covers it. MCP connects an agent to tools and data. Skills tell the agent what to do with them. Putting both under one vendor-neutral foundation makes it less risky for rival companies to build on them.

For builders the practical upside is portability. A skill you write once for one agent should work in another agent that supports the standard, the same way an `AGENTS.md` file or an MCP server does.

## What comes next for Agent Skills

Anthropic has proposed a first roadmap with three parts:

1. **Versioned releases** of the specification.
2. A **formal proposal process** for changes.
3. **Security guidance** for people who write and install skills.

The security part is overdue. A skill can bundle code, so installing one from a stranger is close to running their script. Anthropic's own guidance already says to audit unfamiliar scripts, dependencies and network calls before you install a skill. Search Engine Watch also points out that the experimental `allowed-tools` field is supported differently across products, so a skill that runs in one agent may need different permissions in another.

## The other three new AAIF projects

The Linux Foundation says AAIF has grown from three projects to 10 in its first year. The four new ones cover different layers of the agent stack:

| Project | Contributed by | What it does |
|---|---|---|
| Agent Skills | Anthropic | Packages instructions, scripts and resources that agents load on demand |
| Open Responses | OpenAI | An open spec, based on the OpenAI Responses API, for calling many model providers through one schema |
| OpenEnv | Hugging Face | A framework and hub for shareable reinforcement learning environments |
| OpenSandbox | Alibaba | A sandbox platform with SDKs and Docker and Kubernetes runtimes for running agent code safely |

They join A2A, Agent Router, agentgateway, `AGENTS.md`, goose and MCP. The announcement was timed with AGNTCon and MCPCon North America in San Jose on 22 and 23 October.

Open Responses is worth watching if you juggle several model APIs. Our [AI API pricing guide](/blog/ai-api-pricing-guide.html) shows how different providers already are, and a shared request format would make switching cheaper.

## What this means for you

- **If you already use skills** in Claude Code, Cursor or another agent, nothing breaks. The format and the domain stay the same.
- **If you build agents**, writing your team's procedures as skills is now a safer bet, because no single company controls the format. Our guide on [how to build an AI agent](/blog/how-to-build-an-ai-agent.html) is a good place to start.
- **If you are picking tools**, check which ones support skills and MCP. Our list of the [best AI coding agents](/blog/best-ai-coding-agents.html) is a useful shortlist.

## FAQ

### What is Agent Skills?

Agent Skills is an open standard for teaching AI agents specific tasks. Each skill is a folder with a SKILL.md file of instructions, plus optional scripts and reference files that the agent loads only when a task needs them.

### Who owns Agent Skills now?

Anthropic donated the name, logo, GitHub organisation and agentskills.io domain to the Agentic AI Foundation, a Linux Foundation project, on 22 October 2026. It is maintained by engineers from several companies.

### What is the Agentic AI Foundation (AAIF)?

AAIF is a Linux Foundation project that hosts open standards for AI agents under vendor-neutral governance. It was co-founded by Anthropic, Block and OpenAI and now hosts 10 projects, including MCP, AGENTS.md, goose and Agent Skills.

### Do I need to join AAIF to use Agent Skills?

No. Anthropic says anyone can keep using the standard or contribute to it without joining the foundation.

### What is the difference between Agent Skills and MCP?

MCP connects an agent to outside tools and data sources. Agent Skills gives the agent instructions and procedures for a task. Many agents use both together.

### Are Agent Skills safe to install?

Skills can include code, so treat an unknown skill like an unknown script. Read it, check its dependencies and network access, and only install skills from sources you trust.
