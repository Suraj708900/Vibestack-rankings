title: Google Antigravity Knowledge Work Layout: What Changes and How to Set It Up for Non-Developers
keyword: google antigravity knowledge work
secondary: antigravity interface layout, antigravity for non developers
intent: informational
cluster: AI coding agents
pillar: /blog/what-is-a-coding-agent.html
description: Google Antigravity's Knowledge Work layout hides Git, terminal and code diffs but runs the same agent. How to switch, what changes and a safe setup checklist.
category: coding-agents
cover: us-ZT5v0puBjZI
cover_alt: Four colleagues working on laptops in a meeting, illustrating a team using the Google Antigravity Knowledge Work layout for research and documents
cover_credit: Photo by Mapbox on Unsplash
cover_source: https://unsplash.com/photos/four-people-all-on-laptops-two-men-and-two-women-listen-to-person-talking-in-a-board-meeting-ZT5v0puBjZI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Antigravity Knowledge Work Layout: Setup Guide for Teams
seo_description: Google Antigravity's Knowledge Work layout hides Git, terminal and code diffs but runs the same agent. How to switch, what changes and a safe setup checklist.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-google-antigravity-knowledge-work-layout-guide.html)*

**On 9 November 2026 Google added a Knowledge Work interface layout to the Google Antigravity app. It is the same Antigravity agent, with the same models, files, plugins, skills and MCP servers, but the screen drops Git worktrees, terminal panes and line-by-line code diffs.** Google says tens of thousands of Googlers outside engineering, in sales, finance, legal, design and other teams, use Antigravity every week. If you want a colleague who does not code to use it for research, documents or data work, here is what changes and what to check first.

## How to switch

Open Settings > General > Interface Layout (`Cmd+,` on macOS, `Ctrl+,` on Windows and Linux) and choose Knowledge Work or Software Engineering. Software Engineering stays the default for existing users. Google says the switch applies at once to open and new conversations, with no restart. New users now also see a role-based onboarding screen with Software Engineering, Knowledge Work, Data & Analytics, Science and Design, which sets the starting layout, starter prompts and recommended plugins.

![Comparison of the Software Engineering and Knowledge Work layouts in Google Antigravity](/img/blog/antigravity-layouts-compared.svg)
*Summary of the differences Google and 9to5Google list. Illustration, not a screenshot.*

## What the Knowledge Work layout changes

- **Projects:** folder-backed projects and "No Project" chats, with no worktree prompts. Git branch pickers and the Open in IDE button are hidden, and forks stay in the current folder.
- **Conversation:** a live progress line replaces tool-call groups, inline diffs and subagent cards, and permission prompts get plain-language summaries.
- **Side panel:** stays hidden until there is output, drops Review and Terminal, renames Files to Folders and focuses on Documents, Artifacts, Links, Uploads and Background Tasks.
- **Settings:** the Installed tab lists only Plugins, while developer controls and detailed permission rules move under Advanced Settings.

## The part to check before handing it over

The Installed tab showing only Plugins does not mean the rest is off. Google says configured skills, rules, custom agents and MCP servers keep running in the background. That is useful, but it also means a non-developer may not see that an MCP server can reach a shared drive or ticket system. Before switching a teammate's layout:

![Checklist before giving Antigravity's Knowledge Work layout to a non-developer](/img/blog/antigravity-handover-checklist.svg)
*Our suggested checklist, based on what Google says stays active. Illustration, not a screenshot.*

1. Review the MCP servers, skills and rules in the Software Engineering layout, and remove ones the person does not need.
2. Look at the permission rules under Advanced Settings, since plain-language prompts still approve real actions.
3. Start them in a folder-backed project that holds only the files they should work on.
4. Show them the Background Tasks list so they can see long-running work.

If you are choosing between agents, read our [Claude Code vs Antigravity comparison](/blog/claude-code-vs-antigravity.html), the explainer on [what a coding agent is](/blog/what-is-a-coding-agent.html) and our report on [Google's Agent Compute Engine](/blog/google-agent-compute-engine-gemini-api-cli.html).

## Sources

- [Google Antigravity for Knowledge Work, Google Antigravity blog (9 Nov 2026)](https://antigravity.google/blog/antigravity-for-knowledge-work)
- [Google Antigravity adds Knowledge Work interface, 9to5Google (9 Nov 2026)](https://9to5google.com/2026/11/09/google-antigravity-knowledge-work/)

## FAQ

### Is the Knowledge Work layout a different agent?
No. Google says both layouts run the same Antigravity agent with full access to models, local files, plugins, skills, rules, custom agents and MCP servers.

### Do I need to restart Antigravity to switch layouts?
No. Google says the change takes effect immediately across open and new conversations.

### Are MCP servers turned off in Knowledge Work?
No. They are hidden from the Installed tab but keep running in the background, along with skills, rules and custom agents.

### Which layout do existing users get?
Software Engineering remains the default for existing users.
