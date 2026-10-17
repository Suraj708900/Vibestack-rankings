title: Best MCP Servers for Claude Code (With Setup Commands)
keyword: best mcp servers for claude code
secondary: claude code mcp, claude code mcp add, claude code mcp config file, mcp servers list claude code, claude code mcp setup, .mcp.json
intent: commercial investigation
cluster: C4 MCP and agent tools
pillar: /agent-tools.html
serp_gap: copy-paste claude mcp add commands taken from each vendor's own docs, a scope table, read-only and approval settings per server, and starter stacks by project type; competitors mostly list servers without verified commands
description: The most useful MCP servers for Claude Code (GitHub, Context7, Playwright, Supabase, Neon, Vercel, Sentry, Notion, Stripe), each with an official setup command and safety notes.
category: coding-agents
cover: p-2881224
cover_credit: Photo by Brett Sayles on Pexels
cover_alt: Blue ethernet cables plugged into the ports of a network switch
cover_source: https://www.pexels.com/photo/ethernet-cables-plugged-in-network-switch-2881224/
cover_license: Pexels License (free to use, no attribution required) https://www.pexels.com/license/
seo_title: Best MCP Servers for Claude Code (2026 Setup Guide)
seo_description: The best MCP servers for Claude Code, with the official claude mcp add command for each: GitHub, Context7, Playwright, Supabase, Vercel, Sentry and more.
youtube: YA1zexKqiDg
youtube_title: Adding MCP Servers to Claude Code: Real Examples That Work
youtube_channel: Nathan Sebhastian
date: 2026-10-11
published_at: 2026-10-11T09:30:00+05:30
updated: 2026-10-17
updated_at: 2026-10-17T12:30:00+05:30
---
The **best MCP servers for Claude Code** are the ones that remove copy-paste from your day: **GitHub** (issues and PRs), **Context7** (current library docs), **Playwright** (a real browser to test your UI), your **database** server (Supabase or Neon), and your **deploy and error** tools (Vercel, Sentry). Start with two or three, not ten. Every server adds tools to the agent's context. Below, each pick has the setup command from the vendor's own docs or [Anthropic's MCP guide](https://code.claude.com/docs/en/mcp), checked on 17 October 2026. For the wider catalogue of open-source servers and CLIs, see our [agent tools directory](/agent-tools.html).

New to the protocol? Read [MCP explained](/blog/mcp-explained.html) first. Using Cursor instead? We have a separate list of the [best MCP servers for Cursor](/blog/best-mcp-servers-for-cursor.html).

## How MCP works in Claude Code (60-second version)

[Claude Code](/tools/claude-code.html) connects to MCP servers in three ways, per its [docs](https://code.claude.com/docs/en/mcp):

- **Remote HTTP server** (recommended for cloud services): `claude mcp add --transport http <name> <url>`
- **Local stdio server** (runs on your machine): `claude mcp add <name> -- <command> [args...]`. Everything after `--` goes to the server untouched.
- **JSON** copied from another client: `claude mcp add-json <name> '<json>'`

Manage them with `claude mcp list`, `claude mcp get <name>`, `claude mcp remove <name>`, and `/mcp` inside a session (which is also where you sign in to OAuth servers).

### Where the config lives (scopes)

| Scope | Flag | Loads in | Shared with team | Stored in |
|---|---|---|---|---|
| Local (default) | `--scope local` | Current project only | No | `~/.claude.json` |
| Project | `--scope project` | Current project only | Yes, commit it | `.mcp.json` in project root |
| User | `--scope user` | All your projects | No | `~/.claude.json` |

Claude Code asks for approval before it uses project-scoped servers from a `.mcp.json` file in an interactive session, and a cloned repo cannot approve its own servers until you trust the folder.

## The best MCP servers for Claude Code

### 1. GitHub MCP Server: issues, pull requests and repo context

GitHub's official server lets Claude read issues, review PRs and open new ones, so "implement issue 42" works without pasting. Anthropic's docs show the remote setup with a fine-grained personal access token:

```bash
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ \
  --header "Authorization: Bearer YOUR_GITHUB_PAT"
```

**Safety:** scope the token to the repos you need and start read-only. GitHub's [install guide for Claude](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-claude.md) also covers a local Docker option.

### 2. Context7: up-to-date library documentation

Models learn from a snapshot, so they can suggest outdated APIs. Context7 pulls current, version-specific docs into the prompt. Its [README](https://github.com/upstash/context7) recommends a one-command setup that can target Claude Code:

```bash
npx ctx7 setup --claude
```

Manual alternative: the server URL is `https://mcp.context7.com/mcp` with your key in an `Authorization: Bearer` header (a free key raises rate limits). Add "use context7" to prompts, or a line in `CLAUDE.md`.

### 3. Playwright MCP: a real browser for testing your UI

Microsoft's Playwright server lets Claude open your local app, click through it and read the page via accessibility snapshots, which closes the loop on front-end bugs. From the [README](https://github.com/microsoft/playwright-mcp):

```bash
claude mcp add playwright npx @playwright/mcp@latest
```

**Safety:** point it at localhost or staging. Web pages can carry text written to manipulate the model.

### 4. Supabase MCP: your Postgres database, auth and edge functions

If your backend is [Supabase](/tools/supabase.html), its hosted server lets Claude list tables, run SQL, apply migrations and read logs. From [Supabase's docs](https://supabase.com/docs/guides/getting-started/mcp):

```bash
claude mcp add --scope project --transport http supabase "https://mcp.supabase.com/mcp"
```

Then run `/mcp`, select **supabase** and authenticate. **Safety:** Supabase recommends scoping to one project and read-only mode; append `?project_ref=YOUR_REF&read_only=true` to the URL. Never connect it to production data you can't afford to leak.

### 5. Neon MCP Server: serverless Postgres with branches

On [Neon](/tools/neon.html)? Its [README](https://github.com/neondatabase/mcp-server-neon) offers a one-command setup that works with Claude Code (OAuth, creates an API key and configures the client):

```bash
npx neon@latest init
```

The managed server lives at `https://mcp.neon.tech/mcp`. Neon branches are a safe sandbox for agent-written migrations (see [Neon vs Supabase](/blog/neon-vs-supabase.html)).

### 6. Vercel MCP: deployments, build logs and docs

[Vercel](/tools/vercel.html)'s official remote server lets Claude search Vercel docs, manage projects, inspect deployments and read logs. From the [Vercel MCP docs](https://vercel.com/docs/agent-resources/vercel-mcp):

```bash
claude mcp add --transport http vercel https://mcp.vercel.com
```

Then `/mcp` to sign in. Vercel says the connection gets the same access as your Vercel account, so keep human confirmation on. Pair it with our guide on [how to deploy a vibe-coded app](/blog/how-to-deploy-a-vibe-coded-app.html).

### 7. Sentry MCP: real production errors and stack traces

With Sentry connected, Claude can read the actual error, find the code and propose a fix. Anthropic uses it as its OAuth example:

```bash
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp
```

Run `/mcp` (or `claude mcp login sentry`) to authenticate in the browser.

### 8. Notion MCP: specs and docs from the source

If your product specs live in Notion, connect them instead of summarising them for the agent. From Anthropic's docs:

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

### 9. Stripe MCP: payments work in test mode

Building checkout? Stripe's server (shown in Anthropic's scope examples) lets Claude look up products, prices and payment links:

```bash
claude mcp add --transport http stripe https://mcp.stripe.com
```

**Safety:** authorise a test-mode account first, and keep approvals on for anything that creates or refunds.

## Starter stacks by project

| You are building | Install these first |
|---|---|
| A solo web app (Next.js + Supabase) | GitHub, Context7, Playwright, Supabase (read-only) |
| A SaaS on Vercel + Neon | GitHub, Context7, Neon, Vercel, Sentry |
| A team product with specs in Notion | GitHub, Notion, Sentry, your database (read-only) |
| Generic Postgres, no vendor server | DBHub (below) with a read-only user |

For a generic Postgres, MySQL or similar database, Anthropic's docs show DBHub with a read-only connection string:

```bash
claude mcp add --transport stdio db -- npx -y @bytebase/dbhub \
  --dsn "postgresql://readonly:pass@localhost:5432/mydb"
```

## Keep MCP fast and safe in Claude Code

- **Fewer servers, better answers.** Each server adds tools and context. Enable per project with `--scope project` instead of loading everything globally.
- **Watch output size.** Claude Code warns when one MCP tool result exceeds 10,000 tokens and caps it at 25,000 by default (`MAX_MCP_OUTPUT_TOKENS` changes the cap).
- **Least privilege.** Read-only database users, scoped tokens, test-mode payment keys.
- **Keep secrets out of git.** In a committed `.mcp.json`, reference `${ENV_VAR}` instead of pasting tokens; Claude Code expands variables at load time.
- **Treat fetched content as untrusted.** Anthropic warns that servers fetching external content expose you to prompt injection. Only install servers you trust.
- **Tell the agent when to use them.** One line in `CLAUDE.md` ("Use the Supabase MCP server to check the schema before writing SQL") helps a lot. See [prompt tips for coding agents](/blog/prompt-tips-for-coding-agents.html).

## How we picked

We chose servers that are maintained by the vendor (or, for Playwright, by Microsoft) and that fix a common vibe-coder pain point: missing context (GitHub, Notion, Context7), no way to verify (Playwright), or blind backend work (database, deploy logs, errors). Every command was copied from the vendor's README/docs or Anthropic's Claude Code MCP page on 17 October 2026. We did not include community servers that need broad account access. Commands change, so if one fails, check the linked source first.

## Sources

- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) (Anthropic)
- [GitHub MCP Server: install guide for Claude](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-claude.md)
- [Context7 README](https://github.com/upstash/context7) (Upstash)
- [Playwright MCP README](https://github.com/microsoft/playwright-mcp) (Microsoft)
- [Supabase MCP Server docs](https://supabase.com/docs/guides/getting-started/mcp)
- [Neon MCP Server README](https://github.com/neondatabase/mcp-server-neon)
- [Vercel MCP docs](https://vercel.com/docs/agent-resources/vercel-mcp)

## FAQ

### How do I add an MCP server to Claude Code?
Run `claude mcp add --transport http <name> <url>` for a remote server or `claude mcp add <name> -- <command>` for a local one, then type `/mcp` in Claude Code to check the status and sign in if needed.

### Where is the Claude Code MCP config file?
Project-shared servers live in `.mcp.json` at the project root; local and user-scoped servers are stored in `~/.claude.json` in your home directory.

### How do I list my MCP servers in Claude Code?
Run `claude mcp list` in your terminal to see every configured server with a health status, or `/mcp` inside a session for details and authentication.

### Which MCP server should I install first?
For most people building web apps, GitHub plus Context7 gives the biggest immediate gain; add Playwright for front-end work and your database server (read-only) next.

### Are MCP servers safe to use with Claude Code?
They are as safe as their code and the permissions you give them. Use official servers, scoped or read-only credentials, keep tool approvals on, and treat web pages and issue text as untrusted input.
