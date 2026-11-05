title: Comfy Cloud in ChatGPT: Run ComfyUI Workflows from a Chat (Setup, Costs, Limits)
keyword: comfy cloud chatgpt
description: How to connect Comfy Cloud to ChatGPT or another MCP agent, what is free, what needs a subscription, and the cloud versus local connection, based on Comfy's docs.
category: image
cover: us-M2xI-GIy-gI
cover_alt: Creative workspace with a computer, desktop speakers, a microphone and framed art, illustrating generating images, video and audio from a chat with Comfy Cloud
cover_credit: Photo by Orlando García on Unsplash
cover_source: https://unsplash.com/photos/creative-workspace-with-computer-speakers-microphone-and-framed-art-M2xI-GIy-gI?utm_source=aiuseflow&utm_medium=referral
seo_title: Comfy Cloud in ChatGPT: Setup, Costs and Limits
seo_description: Connect Comfy Cloud to ChatGPT or an MCP agent, see what is free and what needs a subscription, and when to use the cloud or local connection.
schema_type: Article
updated_at: 2026-11-05T14:30:00+05:30
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-comfy-cloud-chatgpt-plugin-guide.html)*

**ComfyUI, the node-based tool behind many image, video and audio workflows, can now be driven from a chat. In early November 2026 a Comfy Cloud plugin appeared for ChatGPT, built on Comfy's Cloud MCP connection. This guide explains how to set it up, what you can ask for, what costs money, and where the rough edges are.** We checked Comfy's documentation and support pages plus two outside write-ups on 5 November 2026. We have not run a generation through it ourselves.

## What it is

Comfy MCP connects AI agents to ComfyUI over the Model Context Protocol, so an agent can generate images, video, audio and 3D, search models, nodes and templates, and run real ComfyUI workflows. If MCP is new to you, read [MCP explained](/blog/mcp-explained.html) first. Comfy offers two connections: a hosted **Cloud** connection and a **local** connection to a ComfyUI install on your machine. The ChatGPT plugin uses the cloud one, so nothing needs installing on your computer.

## Set it up in ChatGPT

![Setup steps: create a Comfy Cloud account, add the plugin in ChatGPT, mention Comfy Cloud in a prompt, review the output](/img/blog/comfy-chatgpt-setup-flow.svg)

1. Create a Comfy Cloud account. Comfy says new users get 5 free runs.
2. In [ChatGPT](/t/chatgpt.html), open **Settings → Plugins**, find **Comfy Cloud** and install it.
3. Start a chat with `@Comfy Cloud` and describe the job, for example "find a Wan 2.2 video template" or "upscale this photo".
4. Sign in with your Comfy account when asked.

The plugin steps come from The Reel Stack and the PluginsRadar directory listing; Comfy's own docs list ChatGPT as a client for which the cloud connection is the more compatible choice and give the connector address, `https://cloud.comfy.org/mcp`, for custom setups. Reports differ slightly on the exact launch day (3 or 4 November), so treat "early November" as safe.

## What the agent does for you

You do not call tools yourself. According to the docs, a typical run has the agent search templates, models or nodes, run a pre-built template (preferred when one matches) or a custom workflow, then wait for the job and fetch the result. Partner models such as Flux, Grok, Gemini, OpenAI, Ideogram and Seedance can also be called. For image-model comparisons see [best AI image generators in 2026](/blog/best-ai-image-generators-2026.html); for what video models cost per clip, see [AI video generation API pricing](/blog/ai-video-generation-api-pricing.html).

## What is free and what is not

![Chart: searching templates, models and nodes is free with a Comfy account; running generations needs an active Comfy Cloud subscription](/img/blog/comfy-free-vs-subscription.svg)

Per Comfy's docs, discovery is free: searching templates, models and nodes only needs a Comfy account. Running generations on Comfy Cloud needs an active subscription, and a credit or top-up balance alone does not unlock runs. On the local connection runs are free because they use your own hardware, except partner models, which run on partner infrastructure and spend credits. We do not quote prices because the pages we read do not list them; check Comfy's current pricing.

## Cloud or local?

| | Cloud connection | Local connection |
|---|---|---|
| Best for | New users, ChatGPT, claude.ai, Claude Desktop, Mac users | People who already run ComfyUI, coding agents like Claude Code, Cursor, Codex |
| Where runs happen | Comfy Cloud GPUs | Your own machine |
| Setup | Add the connector or plugin, sign in | Python 3.10+, comfy-cli, `pip install comfy-mcp` |

You can run both, but their sign-ins are separate. Comfy also notes that large open-weight models do not run at a workable speed on Apple GPUs, so Mac users are pointed to the cloud connection.

## Limits to know about

- **Downloads need a shell step.** The server does not write files to your machine; it returns a temporary signed link and a command your agent runs. A chat app without shell access may need you to run it yourself. Comfy recommends coding agents for heavier file work.
- **It is an early release.** The docs list known issues: outputs from custom workflows may not embed workflow metadata, and complex multi-node workflows may need a retry. The same page also calls the cloud connection generally available.
- **Cursor** needs a Comfy Cloud API key, and keep that key out of Git.

Side note: Comfy's changelog lists ComfyUI v0.44.0 on 4 November 2026 with ProRes saving and MiniMax H3 edit nodes, per the Reel Stack summary.

## Sources

- [Comfy MCP: Connect AI Agents to ComfyUI, Comfy docs](https://docs.comfy.org/agent-tools/mcp)
- [Comfy changelog, Comfy docs](https://docs.comfy.org/changelog)
- [Agent tools & MCP (Comfy Cloud MCP), Comfy Org Knowledge Base](https://support.comfy.org/articles/4321955727-agent-tools-mcp-comfy-cloud-mcp)
- [ComfyUI lands in ChatGPT, and v0.44 adds ProRes saving and MiniMax H3 edit nodes, The Reel Stack](https://thereelstack.com/lab/comfy-cloud-chatgpt-plugin-comfyui-v0-44-prores-minimax-h3-nodes)
- [Comfy Cloud ChatGPT Plugin, PluginsRadar](https://pluginsradar.com/chatgpt/plugins/comfy-cloud-417a1c2b)

**Related reading:** [Best AI Video Generators: Runway, Veo, Kling, HeyGen](/blog/best-ai-video-generators.html) and [Best MCP Servers for Claude Code (2026 Setup Guide)](/blog/best-mcp-servers-for-claude-code.html).

## FAQ

### How do I use Comfy Cloud in ChatGPT?
Per the outside listings we checked, install Comfy Cloud under Settings → Plugins in ChatGPT, then start a message with @Comfy Cloud. You need a Comfy Cloud account.

### Is it free?
Discovery (searching templates, models and nodes) is free with a Comfy account. Running generations on Comfy Cloud needs an active subscription; new users get 5 free runs, according to Comfy's docs.

### Does it run on my own GPU?
Not through the cloud connection, which uses Comfy Cloud GPUs. The separate local connection drives ComfyUI on your machine.

### Can I use it with Claude or Cursor?
Yes. Comfy documents setup for Claude Desktop, Claude Code, Cursor, Codex and OpenClaw. Cursor needs an API key instead of OAuth.
