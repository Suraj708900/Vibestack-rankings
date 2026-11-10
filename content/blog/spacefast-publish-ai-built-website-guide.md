title: Spacefast by Automattic: How to Publish a Site Your AI Built, Plans and Limits
keyword: spacefast automattic
secondary: publish ai built website, spacefast pricing
intent: informational
cluster: Hosting
pillar: /blog/how-to-deploy-a-vibe-coded-app.html
description: Spacefast from Automattic puts sites built in ChatGPT, Claude or Cursor online. Plugin vs sf CLI, rollback, custom domains, plan prices and current gaps.
category: hosting
cover: us-Px3iBXV-4TU
cover_alt: Laptop on a desk next to a grey mug, illustrating publishing a website built with an AI assistant using Spacefast
cover_credit: Photo by Igor Miske on Unsplash
cover_source: https://unsplash.com/photos/turned-on-macbook-pro-beside-gray-mug-Px3iBXV-4TU?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Spacefast: Publish an AI-Built Site (Plans and CLI Guide)
seo_description: Spacefast from Automattic puts sites built in ChatGPT, Claude or Cursor online. Plugin vs sf CLI, rollback, custom domains, plan prices and current gaps.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-spacefast-publish-ai-built-website-guide.html)*

**On 9 November 2026 Automattic, the company behind WordPress.com, launched Spacefast, a new company and service that puts the websites and small apps you build with an AI assistant online. Instead of switching to a separate app builder, you keep working in ChatGPT, Claude, Cursor or another agent and ask it to publish.** Below: the two ways to use it, the plans, and what is not ready yet, based on Automattic's announcement, Spacefast's docs and TechCrunch. We have not tested a paid account.

## What Spacefast does

Automattic describes Spacefast as giving "your AI a head start": the agent gets ready-made answers to common setup questions and a database, then publishes your work behind a private link that teammates can comment on. Your agent can turn those comments into fixes. It runs on WordPress.com infrastructure, with official plugins for Claude, ChatGPT and Grok Bot, plus an API, CLI and MCP server for other agents. TechCrunch reports you can also start from a Git repository.

![Flow from an AI chat to a private Spacefast link, team comments, fixes and rollback](/img/blog/spacefast-publish-flow.svg)
*How a project moves from chat to a shareable link, based on Spacefast's quickstart. Illustration, not a screenshot.*

## Route 1: the chat plugin

In ChatGPT the Spacefast plugin's listing includes skills to build a website, update it, find or connect a domain, share with the right people and fix or restore a deployment. Connect your account, then ask in plain words, for example "build a one-page site for my tuition classes and publish it on Spacefast".

## Route 2: the sf command line

Developers who already have built files can use the CLI. The quickstart says:

1. Install with `npm install -g spacefast` (Node.js 20.3 or newer).
2. Sign in with `sf login`, or skip it and publish anonymously.
3. Run `sf publish ./dist` to get a live `space.fast` URL plus a version URL.
4. Commit `.spacefast/space.json` so the next publish updates the same Space.
5. Use `sf versions ls` and `sf rollback v1` to go back, and `sf domains add example.com --role primary` for your own domain.

An unclaimed, anonymous Space serves for 33 hours and 20 minutes after the last change, capped at 30 days, so claim it if you want to keep it.

## Plans and what is still coming

![Spacefast plans compared: Personal, Go at $5 a month, Pro at $15 per member, Enterprise custom](/img/blog/spacefast-plans.svg)
*Prices from Automattic's 9 November announcement. Illustration, not a screenshot.*

Personal plans include $1 a month of free usage, custom domains and a built-in database. Go costs $5 a month for unlimited Spaces and more usage. Pro is $15 a month per member and adds team features; the docs say Personal and Go allow only the owner, so a second publisher needs Pro. Automattic says built-in app authentication, transactional email and shared team knowledge are "coming in the next few weeks", so do not plan a login-based app on Spacefast until those ship.

For other routes to a live URL, see our guide on [deploying a vibe-coded app](/blog/how-to-deploy-a-vibe-coded-app.html), the [free hosting comparison](/blog/free-hosting-for-side-projects.html) and [Lovable alternatives](/blog/lovable-alternatives.html). If you prefer an all-in-one builder, compare [Lovable](/t/lovable.html).

## Sources

- [Automattic launches Spacefast, PR Newswire (9 Nov 2026)](https://www.prnewswire.com/news-releases/automattic-launches-spacefast-a-new-company-that-gets-apps-and-websites-live-in-seconds-302933038.html)
- [Spacefast quickstart docs](https://spacefast.com/for-developers/)
- [Spacefast plugin for ChatGPT, OpenAI](https://openai.com/business/plugins/spacefast/)
- [Automattic debuts a platform to deploy vibe-coding apps, TechCrunch (9 Nov 2026)](https://techcrunch.com/2026/11/09/automattic-debuts-a-platform-to-deploy-vibe-coding-apps-amid-a-changing-internet/)

## FAQ

### Is Spacefast free?
It is free to start. Automattic says Personal plans include $1 a month of usage at no cost, with paid Go ($5 a month) and Pro ($15 per member a month) plans.

### Which AI tools work with Spacefast?
Automattic names ChatGPT, Claude, Grok Bot and coding agents such as Claude Code, Codex and Cursor, via plugins, an API, a CLI or MCP.

### Can I use my own domain?
Yes. The docs show `sf domains add` and list the TXT and A records to create at your DNS provider.

### Does Spacefast handle user logins?
Not yet. Automattic says built-in authentication and transactional email are coming in the next few weeks.
