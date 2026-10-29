title: GitHub Copilot Fusion: How It Picks Models, Effort Levels and Cost
keyword: github copilot fusion
secondary: copilot fusion, copilot hydra fusion, copilot fusion max, copilot fusion vs auto, octoverse 2026, github universe 2026, copilot fusion kya hai
intent: news
cluster: News
pillar: /blog/github-copilot-vs-cursor.html
description: GitHub Copilot Fusion is now generally available. How it routes models, the Standard, High and Max levels, GitHub's cost claims and what Octoverse 2026 shows.
category: ai-agents
cover: us-4hbJ-eymZ1o
cover_alt: Lines of colourful HTML code on a dark editor screen
cover_credit: Photo by Florian Olivo on Unsplash
cover_source: https://unsplash.com/photos/lines-of-html-codes-4hbJ-eymZ1o?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: GitHub Copilot Fusion: Model Routing, Effort Levels, Cost
seo_description: GitHub Copilot Fusion is now generally available. How it routes models, the Standard, High and Max levels, GitHub's cost claims and what Octoverse 2026 shows.
schema_type: NewsArticle
date: 2026-10-29
published_at: 2026-10-29T12:25:00+05:30
author: Suraj Kumar
---
**GitHub Copilot Fusion went generally available on 28 October 2026 at GitHub Universe.** Instead of picking one model from a list, you pick "Copilot Fusion" and an effort level, and Copilot decides which model, or which mix of models, handles each step of the task ([GitHub Changelog](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/)). It replaces the old Auto model option and is rolling out gradually to all Copilot users, with Fusion usage discounted 30% for the first 30 days, according to the [JetBrains release notes](https://github.blog/changelog/2026-10-28-github-copilot-in-jetbrains-universe-releases/).

GitHub published its yearly [Octoverse report](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) the same day, and it explains why the company built Fusion: by September 2026, more than 40% of pull requests on GitHub started with a draft from an AI agent, up from 17% in March. [The Next Web](https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents) and The Neuron newsletter also covered the launch. We have not tested Fusion ourselves; the figures below are GitHub's own.

## What is GitHub Copilot Fusion?

Copilot Fusion merges two earlier pieces: **Project HydraFusion**, a research preview that combined several models on one task, and Copilot's **auto model selection**, which picked a single model for you. For each prompt, Fusion looks at what the task needs (reasoning, code generation, debugging, tool use) and chooses how to run it.

It uses three patterns, according to GitHub:

- **Single:** one model solves the task directly.
- **Cascade:** a cheaper, faster model drafts an answer, a quality check runs, and the task escalates to a stronger model only if the draft fails.
- **Critique:** one model drafts, a second model reviews, and the first model revises.

You control how hard it tries with three effort levels:

| Effort level | What GitHub says it prioritises |
| --- | --- |
| Fusion Standard | Versatile models for everyday coding |
| Fusion High | More capable models for hard tasks and deeper reasoning |
| Fusion Max | The most capable models for the most demanding tasks |

## Where you can use it

Copilot Fusion is available **on all Copilot plans** in Visual Studio Code, the GitHub Copilot app, GitHub Copilot CLI and JetBrains IDEs, with more clients coming, according to the changelog. To try it, update your editor, open the model picker, choose Copilot Fusion and pick an effort level. Anyone who had Auto, HydraFusion or HydraFusion Max switched on in the preview is moved over automatically.

## GitHub's performance and cost claims

GitHub says **Fusion Max scored 60 on the Artificial Analysis Coding Agent Index**, within two points of Claude Code running Opus 5.5 Max, at about half the average API cost per task, with about half the tokens and roughly 40% less time per task. Microsoft CEO Satya Nadella went further on LinkedIn, saying Fusion delivers frontier-level quality 40% faster and at up to 77% lower cost, as reported by The Next Web.

These are vendor numbers. The practical test is your own repo: run the same few tasks on Fusion Standard and on the model you use today, and compare the diff quality and the premium-request count.

## What Octoverse 2026 says about agents

The Octoverse year runs from 1 October 2025 to 30 September 2026. The headline numbers, from GitHub's report:

| Metric | Octoverse 2026 figure |
| --- | --- |
| Pull requests started by an agent | More than 40% by September (17% in March) |
| Agent-started pull requests in September | About 110 million |
| Copilot monthly active users using agent features | 55% (35% a year earlier) |
| Copilot cloud agent growth | 230% year over year |
| Copilot users on more than one model (September) | 61% |
| Code pushes in the year | 17.9 billion (via The Next Web) |
| Developers on GitHub | More than 225 million; 38.3 million in the US, 32 million in India (via The Next Web) |

GitHub notes that its agent count is a floor, because it cannot detect every agent.

## What it means for builders

- **Less model babysitting.** If you switch between models by hand during a task, Fusion is designed to do that for you. Our [GitHub Copilot vs Cursor](/blog/github-copilot-vs-cursor.html) comparison covers how the two editors differ on model choice.
- **Watch the bill in the first 30 days.** The 30% discount ends after a month, so check your usage before and after.
- **The same engine is coming to Foundry.** Microsoft also opened the harness behind Copilot to developers; see our [Microsoft Copilot harness explainer](/blog/microsoft-copilot-harness.html).
- **Indian developers are the second-largest group on GitHub**, at 32 million. If you are comparing coding agents, start with our [Claude Code alternatives](/blog/claude-code-alternatives.html) and [vibe coding tools list](/blog/vibe-coding-tools-list.html), or the [GitHub Copilot tool page](/t/github-copilot.html).

## Sources

- [GitHub Changelog: Route and orchestrate models with GitHub Copilot Fusion](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/)
- [GitHub Changelog: GitHub Copilot in JetBrains Universe releases](https://github.blog/changelog/2026-10-28-github-copilot-in-jetbrains-universe-releases/)
- [GitHub Blog: Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [GitHub Blog: GitHub Universe 2026](https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/)
- [The Next Web: GitHub launches Copilot Fusion as agents start 40% of pull requests](https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents)

## FAQ

### What is GitHub Copilot Fusion?
It is a Copilot option that picks and combines AI models for you on each task, instead of you choosing a single model. You only choose an effort level: Standard, High or Max.

### Copilot Fusion kya hai?
Copilot Fusion GitHub Copilot ka naya mode hai jo har coding task ke liye khud decide karta hai ki kaunsa AI model (ya kai models milkar) kaam karega. Aap sirf effort level chunte ho: Standard, High ya Max.

### Is Copilot Fusion the same as HydraFusion?
It grew out of it. GitHub says Fusion combines Project HydraFusion's multi-model orchestration with Copilot's auto model selection, and preview users of HydraFusion are moved to Fusion automatically.

### Is GitHub Copilot Fusion free?
GitHub says it is available on all Copilot plans, and Fusion usage is discounted 30% for the first 30 days. Your plan's normal usage limits still apply.

### Is Copilot Fusion better than Claude Code?
GitHub says Fusion Max scored within two points of Claude Code with Opus 5.5 Max on the Artificial Analysis Coding Agent Index at about half the cost. That is GitHub's own claim, so test both on your own code.
