title: Cursor Live Apps: How to Build, Check and Share an Internal Tool From a Cloud Agent
keyword: cursor live apps
secondary: cursor build live apps, cursor cloud agent apps, cursor app hosting
intent: informational
cluster: AI app builders
pillar: /blog/how-to-deploy-a-vibe-coded-app.html
description: Cursor cloud agents can now build, host and share web apps with Postgres and SSO. How to prompt one, the four publish checks, sharing options and plan cost.
category: app-builders
cover: us-_rAKDw1Fd54
cover_alt: Laptop and phone showing business charts, like an internal dashboard built with Cursor Live Apps
cover_credit: Photo by Neil Fernandez on Unsplash
cover_source: https://unsplash.com/photos/laptop-and-phone-displaying-financial-data-_rAKDw1Fd54?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Cursor Live Apps: Build and Share Internal Tools
seo_description: Cursor cloud agents can now build, host and share web apps with Postgres and SSO. How to prompt one, the four publish checks, sharing options and plan cost.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-cursor-live-apps-build-share-internal-tools-guide.html)*

**Cursor's 5 November 2026 changelog added Live Apps: a cloud agent can now build a web app, create a Postgres database if needed, put it behind Cursor sign-in and host it at a URL you choose.** Here is how to ship one internal tool, what Cursor checks before it goes live, and what is still unclear.

## Who can use it

Live Apps works on all paid Cursor plans that include cloud agents. It does not run with a local agent. TechRepublic notes that for individuals this means at least the $30-a-month Premium plan, not the $8 Plus plan.

## Build your first app

1. Start a cloud agent and say clearly that you want an app. Cursor's docs suggest prompts like "Build an internal app where my team can submit bug reports and track their status."
2. Start from scratch, which creates a repository on Cursor Origin, or say "Deploy this repo as an app" for an existing GitHub repository.
3. If the app needs your systems, such as a data warehouse, Cursor asks for secrets. The docs say the agent never sees the values.
4. Preview the app in the tray, then publish and pick its URL.

![Flow of Cursor Live Apps from a cloud agent prompt to a published, shared app](/img/blog/cursor-live-apps-flow.svg)
*From prompt to live link, based on Cursor's changelog and docs. Illustration, not a screenshot.*

## What runs before publish

Four checks always run, even with the AI review switched off: block secrets written in app files, block credential files such as private keys, never publish `.env` files, and never publish source maps. An AI security review then reads the files and blocks serious issues. If anything fails, the agent lists the fixes, and nothing goes live until you publish again.

Team admins can add review rules (not remove built-in ones), approve a blocked publish except for malicious code, hardcoded secrets or exposed credentials, and unpublish any app.

## Choose who can open it

![Table of Cursor Live Apps sharing options: invited people, team, public link and API key access](/img/blog/cursor-live-apps-sharing.svg)
*Sharing options from Cursor's Apps docs. Illustration, not a screenshot.*

Invited-people and team apps sit behind Cursor sign-in. Public links work for anyone, but are off by default on Teams and Enterprise until an admin enables them. Scripts and CI jobs can open a private app with a Cursor API key sent in the `x-cursor-app-token` header.

## Before you share it widely

TechRepublic points out that Cursor has not said whether its checks catch authorization flaws, such as one user seeing another user's records. Test with two accounts that have different roles, keep the first app internal, and run through our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html). For hosting outside Cursor, see [how to deploy a vibe-coded app](/blog/how-to-deploy-a-vibe-coded-app.html); to talk to the same agents, read our [Cursor voice chat guide](/blog/cursor-voice-chat-agents-guide.html) or open the [Cursor tool page](/t/cursor.html).

## Sources

- [Build Live Apps in Cursor, Cursor changelog (5 Nov 2026)](https://cursor.com/changelog/build-live-apps)
- [Apps, Cursor docs](https://cursor.com/docs/cloud-agent/apps)
- [Cursor Can Now Build and Deploy Web Apps From Prompts, TechRepublic (6 Nov 2026)](https://www.techrepublic.com/article/news-cursor-build-live-apps-features-pricing-security/)

## FAQ

### Does Cursor Live Apps work with a local agent?
No. Cursor requires a cloud agent.

### Which plans include Live Apps?
All paid plans with cloud agents. For individuals that starts at the $30 Premium plan, according to TechRepublic.

### Can I make an app public?
Yes on individual plans. On Teams and Enterprise, public sharing stays off until an admin turns it on.

### Does the agent see my secrets?
No. Cursor prompts you for the values, and its docs say the agent never sees them.
