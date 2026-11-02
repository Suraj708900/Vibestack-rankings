title: DeepSeek Super Agent: Open-Source dsh-superagent Coding Agent Explained
keyword: deepseek super agent
secondary: deepseek super agent github, dsh-superagent-prototype, deepseek superagent, deepseek coding agent, deepseek coding agent github, deepseek harness, deepseek claude code rival
intent: news
cluster: News
pillar: /blog/best-ai-coding-agents.html
description: DeepSeek super agent (dsh-superagent) is an open-source, MIT-licensed coding agent prototype for GitHub. How it works, what it needs and the safety risks.
category: coding-agents
cover: us-eqd0f78u9nI
cover_alt: A close-up of a rack of computer equipment
cover_credit: Photo by Tyler on Unsplash
cover_source: https://unsplash.com/photos/a-close-up-of-a-rack-of-computer-equipment-eqd0f78u9nI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: DeepSeek Super Agent: dsh-superagent Coding Agent Explained
seo_description: DeepSeek super agent (dsh-superagent) is an open-source, MIT-licensed coding agent prototype for GitHub. How it works, what it needs and the safety risks.
schema_type: NewsArticle
published_at: 2026-11-02T16:12:00+05:30
author: Suraj Kumar
date: 2026-11-02
---
**The DeepSeek super agent is real, open source and on GitHub: DeepSeek's Harness team published [dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) on 31 October 2026, an MIT-licensed research prototype of a "proactive" coding agent that watches one GitHub repository, takes requests from allowed people and returns results such as pull requests.** [Investing.com](https://www.investing.com/news/company-news/deepseek-launches-autonomous-coding-agent-to-challenge-anthropics-claude-code-4989391) reported that the team announced it on WeChat and framed it as a challenge to Anthropic's Claude Code, and [MarkTechPost](https://www.marktechpost.com/2026/11/01/deepseek-dsh-superagent-router-worker-coding-agent/) walked through the design. The repository had passed 10,000 GitHub stars by 2 November. Here is what it is, how it works, what you need to run it, and why you should isolate it before you try it.

## What DeepSeek released

| | dsh-superagent |
|---|---|
| Publisher | DeepSeek Harness team (`deepseek-ai` GitHub organisation) |
| Published | 31 October 2026 |
| Status | "Research prototype for reference only, not an official DeepSeek product" (README) |
| Licence | MIT |
| Language | TypeScript, packaged as a bundle for DeepSeek Harness |
| Inputs | GitHub (github.com only, not GitHub Enterprise Server), optional Feishu chats |
| Outputs | Replies in the original thread, often a pull request; a local web panel |
| Model | Whatever model the Harness profile uses by default |

The README is unusually frank. It says much of the engineering was done by coding agents, that the code "may still contain bugs", and that it is not identical to DeepSeek's internal version or to everything described in the team's design article, *Exploring Super-agent Design: Towards a More Autonomous Agent System*.

## How the DeepSeek super agent works

Most coding agents, including Claude Code and Codex, treat one chat session as the unit of work: you prompt, it works, you watch. DeepSeek's argument, as summarised by MarkTechPost, is that a person can only follow a handful of sessions at once, so human attention, not model skill, becomes the bottleneck. The project's stated rule is: **take as little human attention as possible, and give as much value as possible.**

The design has two layers:

- **Router.** One long-running main session receives events from GitHub or Feishu, decides whether they ask for new work, and dispatches it.
- **Workers.** Each accepted request becomes a **Ticket** with its own isolated session and working directory. A Ticket carries a fixed **Mandate** saying why it is allowed to proceed, so a later comment cannot quietly widen its scope.
- **Subscriptions.** Later comments on the same issue or pull request go to the right Worker without a fresh mention.
- **Panel.** A local web page lists only what needs a human.

The authorization document says the host, not the model, enforces who is allowed to start work. Messages and quoted documents are inputs to a decision; "they cannot change those permissions". Bots can at most produce an "inferred" candidate, never an explicit request. Proactive (unasked) work is gated by an accept mode, and MarkTechPost reports the default is `observe`, where the agent only records what it would have accepted.

## Claimed results (DeepSeek's own simulation)

According to MarkTechPost, citing a Chinese-language report on DeepSeek's write-up, the team tested with simulated group-chat and CI message streams of about 300 messages, around 20 of them real work requests. The super-agent's p95 task completion was 15.7 minutes against 29.5 minutes for a single-session agent with subagents. These are self-reported numbers from synthetic tests with simulated tools; real coding quality was not measured.

## What you need to run it

The [deployment guide](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/main/docs/006-deployment.md) lists:

- A dedicated DeepSeek Harness profile (the guide calls it `superagent`), kept separate from the one you work in
- A separate GitHub account for the agent, with GitHub CLI signed in only as that account
- Node.js 22.19+ or 24+, pnpm, git 2.32+, Python 3.8+ and tmux
- A repository on github.com and a local clone for per-Ticket worktrees
- A model provider configured in DeepSeek Harness

Setup itself is agent-driven: the README tells you to ask your coding agent to read `SETUP.md` and walk you through it.

## The security warning you should not skip

The deployment guide states that both the Router and Worker presets run with `danger-full-access` as the operator's OS user. A Worker "can execute programs by path and read the operator's home directory", and the account wrappers choose credentials but "do not isolate the process". DeepSeek's own advice is to use a dedicated OS account that holds only the agent's credentials.

In practice: run it on a spare machine, VM or container, give the agent GitHub account access to one test repository only, and never point it at a machine that holds your SSH keys, cloud credentials or client data. Our [AI agent hosting options](/blog/ai-agent-hosting-options.html) guide covers where to run agents safely, and the recent [malicious Claude Code extension](/blog/cursor-claude-code-extension-malicious.html) case shows why access matters.

## How it compares

| | DeepSeek dsh-superagent | Claude Code | OpenAI Codex |
|---|---|---|---|
| Style | Proactive, team-facing, rule-gated | Prompt-driven, plus GitHub Action | Prompt-driven, cloud tasks |
| Parallel work | One isolated session per Ticket | Subagents | Cloud tasks |
| Runs on | Your machine (Harness profile) | Your terminal / CI runner | Codex cloud or local CLI |
| Status | Research prototype | Commercial product | Commercial product |
| Licence | MIT | Proprietary (Action is MIT) | CLI open source |

For a broader comparison, see our list of the [best AI coding agents](/blog/best-ai-coding-agents.html) and [Claude Code alternatives](/blog/claude-code-alternatives.html). Anthropic is exploring a similar "ask before acting" idea with [Claude Duet](/blog/claude-duet-proactive-agent-preview.html).

## Our take

This is not a Claude Code killer you can install today. It is a well-documented research codebase showing how DeepSeek thinks agents should work in teams: many isolated workers, one router, strict permission rules, and as few pings to humans as possible. For builders, the documents (philosophy, authorization, execution) are worth reading even if you never run the code. It also comes as DeepSeek is reported to be raising a large new round, which we covered in [DeepSeek's $15 billion funding round](/blog/deepseek-15-billion-funding-round.html).

## Sources

- [GitHub: deepseek-ai/dsh-superagent-prototype (README, docs)](https://github.com/deepseek-ai/dsh-superagent-prototype)
- [GitHub: dsh-superagent deployment guide](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/main/docs/006-deployment.md)
- [Investing.com: DeepSeek launches autonomous coding agent to challenge Anthropic's Claude Code (1 Nov 2026)](https://www.investing.com/news/company-news/deepseek-launches-autonomous-coding-agent-to-challenge-anthropics-claude-code-4989391)
- [MarkTechPost: DeepSeek open-sources dsh-superagent, a Router-Worker coding agent (1 Nov 2026)](https://www.marktechpost.com/2026/11/01/deepseek-dsh-superagent-router-worker-coding-agent/)

## FAQ

### What is the DeepSeek super agent?
It is dsh-superagent, an open-source research prototype from DeepSeek's Harness team. It watches one GitHub repository (and optionally Feishu chats), turns allowed requests into isolated work items, and replies with results such as pull requests.

### Is DeepSeek super agent on GitHub?
Yes. The code is at github.com/deepseek-ai/dsh-superagent-prototype under the MIT licence, published on 31 October 2026.

### Is dsh-superagent an official DeepSeek product?
No. The README says it is a research prototype for reference only, not an official DeepSeek product, and not production-ready.

### Is the DeepSeek coding agent free?
The code is free under the MIT licence. You still pay for whatever model provider your DeepSeek Harness profile uses, and you need your own machine to run it.

### Is it safe to run DeepSeek super agent?
Only with isolation. DeepSeek's guide says it runs with full access as your OS user and can read your home directory, so use a dedicated OS account, VM or spare machine with only the agent's credentials.

### DeepSeek super agent kya hai?
DeepSeek super agent ek free, open-source coding agent prototype hai jo GitHub repo ko dekhta hai aur allowed logon ke request par khud kaam karke pull request bana deta hai. Ye abhi research code hai, official product nahi, isliye ise alag computer ya VM mein hi chalayein.
