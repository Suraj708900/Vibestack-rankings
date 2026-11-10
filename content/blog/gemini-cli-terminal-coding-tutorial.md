title: Gemini CLI in 2026: Install for Code Assist Teams (and When to Use Antigravity)
keyword: gemini cli tutorial 2026
secondary: gemini cli vs antigravity cli
intent: informational
cluster: AI coding agents
pillar: /category/coding-agents.html
description: Gemini CLI is Google's open-source terminal agent for Code Assist workflows. Install it correctly in 2026, know the auth limits, and see when Antigravity CLI is the better pick.
category: coding-agents
cover: us-MPKQiDpMyqU
cover_alt: Green computer code text scrolling on a dark terminal screen, illustrating Gemini CLI terminal coding
cover_credit: Photo by Jake Walker on Unsplash
cover_source: https://unsplash.com/photos/green-computer-code-on-screen-MPKQiDpMyqU?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Gemini CLI Tutorial 2026: Install, Auth and Antigravity
seo_description: Gemini CLI tutorial for 2026: install @google/gemini-cli, Code Assist vs free-tier changes, a first useful session, and when Antigravity CLI fits better.
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:34:00+05:30
author: Suraj Kumar
updated: 2026-11-10
updated_at: 2026-11-10T14:30:00+05:30
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-gemini-cli-terminal-coding-tutorial.html)*

[Gemini CLI](/t/gemini-cli.html) is Google's open-source terminal agent for working with Gemini models against your local project: explain code, edit files, run tools and connect MCP servers. In mid-2026 Google changed who should install which CLI. This tutorial follows the **current official README and Cloud docs**, not older “free for everyone” blog posts.

## Read this before you install

The [google-gemini/gemini-cli README](https://github.com/google-gemini/gemini-cli) status note says:

- Gemini CLI is aimed at **Gemini Code Assist Standard / Enterprise** and **Code Assist for GitHub** on Google Cloud.
- **Free individual access** and **Google AI Pro / Ultra** moved to **Antigravity CLI** (`agy`) on **18 June 2026**.
- Gemini CLI is **not optimized for Gemini 4+** models and should not be used to benchmark them.

Google Cloud's [Gemini CLI page](https://docs.cloud.google.com/gemini/docs/codeassist/gemini-cli) repeats the warning: for the best coding experience with the latest Gemini models, use Antigravity CLI. Code Assist quotas for Gemini CLI are shared with Gemini Code Assist agent mode; pay-as-you-go Gemini API keys are also mentioned.

![Which Google CLI to choose per official README](/img/blog/gemini-cli-which-tool.svg)

## Install Gemini CLI

From the project README and [geminicli.com docs](https://geminicli.com/docs/):

```bash
npm install -g @google/gemini-cli
# or one-shot
npx @google/gemini-cli
# macOS/Linux alternative listed in the README
brew install gemini-cli
```

Cloud Shell users get Gemini CLI without extra setup per Google Cloud docs. Follow the official authentication guide for Code Assist, Vertex or API key paths your organisation supports — do not assume a free personal Google AI login still works for this binary.

## First useful session

![Gemini CLI install, auth, explore and GEMINI.md steps](/img/blog/gemini-cli-first-session.svg)

1. `cd` into a git repo and create a clean branch.
2. Run `gemini` for an interactive REPL, or `gemini -p "Summarize this repository's layout"` for a one-shot prompt (cheatsheet patterns from the docs).
3. Ask read-only questions first: how tests run, where auth lives, what a failing stack trace means.
4. Add project memory with **GEMINI.md** (documented under project context) so recurring rules stay out of every prompt.
5. For edits, keep scope tight, review diffs, and prefer plan/read-only modes when available before write-heavy steps.
6. Resume work with session flags such as `gemini -r "latest"` when the cheatsheet matches your installed version (`gemini --help` to confirm).

## When to choose Antigravity instead

Pick **Antigravity CLI** if you are an individual on free / Google AI Pro & Ultra, or you need Gemini 4-series interactive multi-agent coding. Pick **Gemini API CLI** when you only need a stateless API helper for scripts or other agents. Stay on **Gemini CLI** when your company already standardises on Code Assist Standard/Enterprise or Code Assist for GitHub and your admin confirms quota and data-protection settings.

For broader agent comparisons, see [Claude Code vs Codex](/blog/claude-code-vs-codex.html) and [how to build an AI agent](/blog/how-to-build-an-ai-agent.html).

## Sources

- [google-gemini/gemini-cli README (status + install)](https://github.com/google-gemini/gemini-cli)
- [Gemini CLI documentation](https://geminicli.com/docs/)
- [Gemini CLI cheatsheet](https://geminicli.com/docs/cli/cli-reference/)
- [Google Cloud: Gemini CLI](https://docs.cloud.google.com/gemini/docs/codeassist/gemini-cli)
- [Google for Developers: Gemini CLI](https://developers.google.com/gemini-code-assist/docs/gemini-cli)

**Related reading:** [Claude Code Tutorial for Beginners (2026 Guide)](/blog/claude-code-tutorial-for-beginners.html), [Claude Code vs Antigravity: Which Should You Use?](/blog/claude-code-vs-antigravity.html), [Antigravity Knowledge Work Layout: Setup Guide for Teams](/blog/google-antigravity-knowledge-work-layout-guide.html) and [Gemini 2.5 Pro and Flash Deprecation: Migration Checklist](/blog/gemini-2-5-deprecation-migration-guide.html).

## FAQ

### Is Gemini CLI still free for personal Google AI plans?

According to the official README, free individual access and Google AI Pro/Ultra moved to Antigravity CLI on 18 June 2026. Gemini CLI targets Code Assist Standard/Enterprise (and related GitHub Code Assist) workflows.

### How do I install it quickly?

`npm install -g @google/gemini-cli`, `npx @google/gemini-cli`, or `brew install gemini-cli` as listed in the README. Confirm auth against current docs for your account type.

### Can I use it in Cloud Shell?

Yes. Google Cloud documentation says Gemini CLI is available in Cloud Shell without additional setup.

### Should I benchmark Gemini 4 with Gemini CLI?

No. The README explicitly says the harness is not tuned for Gemini 4+ and scores would be unrepresentative.
