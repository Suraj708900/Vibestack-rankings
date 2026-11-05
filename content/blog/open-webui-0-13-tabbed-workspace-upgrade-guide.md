title: Open WebUI 0.13: Tabbed Workspace, Desktop and Browser Tabs, and a Safe Upgrade Checklist
keyword: open webui 0.13
secondary: open webui upgrade guide
intent: informational
cluster: Open-source AI tools
pillar: /category/agent-frameworks.html
description: Open WebUI v0.13.0 adds a tabbed workspace with Git, Desktop and Browser tabs, sub-agents and security fixes. What changed and how to upgrade.
category: agent-frameworks
cover: us-0Z6gQ0p9hVI
cover_alt: A desk with two monitors and a laptop, representing a self-hosted AI workspace beside a chat
cover_credit: Photo by Liam Charmer on Unsplash
cover_source: https://unsplash.com/photos/a-desk-with-two-monitors-and-a-laptop-0Z6gQ0p9hVI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Open WebUI 0.13: Tabbed Workspace and Upgrade Checklist
seo_description: Open WebUI v0.13.0 adds a tabbed workspace with Git, Desktop and Browser tabs, sub-agents and security fixes. What changed and how to upgrade safely.
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T15:30:00+05:30
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-open-webui-0-13-tabbed-workspace-upgrade-guide.html)*

**Open WebUI v0.13.0 was released on 3 November 2026 (GitHub shows 12:23 UTC), and its team published a longer walkthrough on 4 November titled "your model gets a computer."** The Tabs button at the top of a chat now opens a workspace with files, terminals, a Git panel and, on a connected Open Terminal, Desktop and Browser tabs where a model and you share the screen. The release also changes the database and includes security fixes. If you run [Open WebUI](/t/open-webui.html), read this checklist first. It draws on the GitHub notes, the official blog and OnPrem World, read on 5 November 2026.

## What is new

- **Tabbed workspace.** Files, terminal sessions, artifacts, previews, voice calls and comments sit beside the chat, or fill the window.
- **Desktop and Browser tabs.** They need a connected Open Terminal with desktop or browser support. The blog says to use the default Docker image (about 4 GB) because the `slim` and `alpine` images lack the desktop, and to run Open Terminal v0.16.0 or later for the Browser tab.
- **Git panel.** When the terminal folder is a Git repository, you can review diffs, stage, commit, manage branches and work with GitHub pull requests.
- **Sub-agents on other models.** A model can now hand work to models you choose in the model editor, not only copies of itself.
- **Team and tool features.** Comment threads, a notification inbox, MCP apps inside the chat, knowledge-base file limits, private Python tools written by models, and an on/off switch for every tool.

![Map of the Open WebUI 0.13 tabbed workspace: Chat, Files, Terminal, Desktop, Browser, Comments and Git tabs, with notes on Open Terminal, approvals, and admin settings](/img/blog/open-webui-0-13-tabbed-workspace-map.svg)
*Summary of the release notes and blog. Illustration, not a screenshot.*

## How the "computer" part works

An administrator connects Open Terminal once, under Settings > Admin > Integrations, and chooses who gets access. Until then only administrators can use it. Each person then picks the terminal in the message box and opens the Desktop tab from the + menu. The model needs tool calling and image input. The blog says screenshots go to the model you pick, so a cloud model sends them to its provider.

## Safety settings that matter

The blog is direct about risk. A web page can carry instructions aimed at the model, so for sites you do not control it recommends running Open Terminal in Docker, keeping Ask for approval on and staying signed out of accounts you care about. Approval mode makes every tool call, including desktop and browser tools, wait for you. An administrator has to turn on Tool Permissions first, and the default is Full access, where calls run immediately. Installed with `pip` on a desktop OS, Open Terminal works on your own logged-in screen, so use Docker for a team.

## Before you upgrade

The GitHub notes and the blog agree on these points.

![Open WebUI 0.13 upgrade checklist: database schema changed, sub-agent limits default to none, tool-call rounds raised to 1,024, private Python tools, inbox on by default, controls moved](/img/blog/open-webui-0-13-upgrade-checklist.svg)
*From the v0.13.0 release notes and blog. Illustration, not a screenshot.*

1. **Back up first.** The release changes the database schema. The notes describe no downgrade path.
2. **Update every instance at once.** With several workers, servers or a load balancer, rolling updates are not supported and cause failures.
3. **Expect security fixes.** The release says it contains fixes not listed in the changelog, and advisories will follow after CVE assignment. The project strongly recommends updating all deployments.
4. **Set sub-agent limits.** They now default to no limit, where they were 20 at once, 20 in the background, 30 tool loops each and 30,000 characters of output. Sub-agents start off.
5. **Decide on tool-call rounds.** One response can now run up to 1,024 rounds, up from 256. Setting `CHAT_RESPONSE_MAX_TOOL_CALL_ITERATIONS` to 256 keeps the old cap.
6. **Review private tool creation.** Turn off Tool Creation in a model's builtin tools if you do not want models writing tools.
7. **Warn users.** Chat controls moved beside the message box, and the Inbox is on by default (`ENABLE_NOTIFICATIONS` turns it off).

The separate Open WebUI Desktop 0.1.x app no longer switches between remote servers or bundles Open Terminal.

## Our take

This is a large release, and its plainest feature, a Git panel and files beside the chat, may be the most useful. The Desktop and Browser tabs widen what a model can touch, so start with a test terminal in Docker and a small group. I have not tested 0.13, and the blog's demos are vendor-made. For background, see our [guide to tools for running LLMs locally](/blog/best-tools-to-run-llms-locally.html) and [AI agent hosting options](/blog/ai-agent-hosting-options.html).

## Sources

- [GitHub: Open WebUI v0.13.0 release notes (3 Nov 2026)](https://github.com/open-webui/open-webui/releases/tag/v0.13.0)
- [Open WebUI blog: v0.13.0, your model gets a computer (4 Nov 2026)](https://openwebui.com/blog/v0-13-0-your-model-gets-a-computer)
- [OnPrem World: Open WebUI 0.13 adds a tabbed workspace (3 Nov 2026)](https://onpremworld.com/en/news/2026-11-open-webui-0-13-tabbed-workspace)

## FAQ

### What do I need for the Desktop and Browser tabs?

A separately configured Open Terminal connection with desktop or browser support. The blog recommends the default Docker image and Open Terminal v0.16.0 or later for the Browser tab.

### Can I roll back after upgrading?

The notes describe no downgrade path, so restoring your database backup is the safe route. The release changes the schema.

### Do I need to update all my servers together?

Yes, if you run multiple workers, servers or a load balancer. The release notes say rolling updates are not supported.

### Are sub-agents limited by default now?

No. The old defaults of 20 concurrent, 20 background, 30 loops and 30,000 characters are gone, and the new default is no limit. Set the `SUBAGENTS_MAX_*` variables if you want caps.
