title: Continue.dev After Cursor: Run the Final Open-Source Release With Local Ollama
keyword: continue.dev local ollama setup
secondary: continue ai coding assistant offline
intent: informational
cluster: AI coding agents
pillar: /category/coding-agents.html
description: Continue was acquired by Cursor and shipped a final 2.0.0 release. How to keep using the open-source extension with local Ollama models for private chat, edit and autocomplete.
category: coding-agents
cover: us-v-jFS1AsHXo
cover_alt: Code displayed on computer screens, illustrating a local Continue.dev and Ollama coding setup
cover_credit: Photo by Jakub Żerdzicki on Unsplash
cover_source: https://unsplash.com/photos/code-displayed-on-computer-screens-v-jFS1AsHXo?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Continue.dev Local Ollama Setup After Cursor Acquisition
seo_description: Continue joined Cursor and released final open-source 2.0.0. Set up the VS Code extension with local Ollama models for private chat, edit and autocomplete.
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
updated_at: 2026-11-05T14:30:00+05:30
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-continue-dev-local-ai-coding-setup.html)*

[Continue](/t/continue.html) is an open-source coding agent for VS Code and JetBrains (chat, edit, autocomplete, agent mode). In 2026 it [joined Cursor](https://continue.dev/); the GitHub repo is now **read-only** with a polished **final 2.0.0** release. This guide keeps that stack useful — especially with **local Ollama** so code stays on your machine.

## What still works

Continue's docs still describe Agent, Chat, Edit and Autocomplete modes, plus a Continue CLI. The GitHub README says the final 2.0.0 release removed anonymous telemetry, pulled out authentication, and fixed bugs. Treat it as a **maintained-for-now final drop**, not a product with a long public roadmap. Always prefer the Marketplace / OpenVSX / GitHub release pages for the exact build you install.

## Why pair it with Ollama

Continue's [Ollama guide](https://docs.continue.dev/guides/ollama-guide) is the practical path for privacy-focused or offline work. Official prerequisites call for macOS, Linux or Windows, **at least 8GB RAM** (16GB+ recommended), about **10GB free disk**, and the Continue extension installed. Ollama serves models at `http://localhost:11434`. Continue can talk to that endpoint through `config.yaml` model blocks, Autodetect, or a manual `provider: ollama` entry.

![Stack diagram of editor, Continue config roles, and local Ollama](/img/blog/continue-ollama-stack.svg)

## Step-by-step local setup

1. **Install Continue 2.0.0** from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=Continue.continue), OpenVSX, or the GitHub release assets listed in the README. JetBrains users should note the README now recommends the Continue CLI over the JetBrains plugin.
2. **Install and start Ollama** for your OS (Homebrew, the official Linux install script, or the Windows installer from ollama.com). Verify with `curl http://localhost:11434` — you should see that Ollama is running.
3. **Pull exact model tags** with `ollama pull`, not `ollama run` (the docs warn that `run` opens an interactive session you do not need for Continue). Example tags from the Continue Ollama guide include `qwen2.5-coder:1.5b` for autocomplete and larger chat models such as `llama3.1:8b`. Matching the tag in `ollama list` to your config avoids the common `404 model not found` error.
4. **Configure roles** in `config.yaml`. A common pattern from the docs: one model with roles `chat`, `edit`, `apply`, and a smaller coder model with role `autocomplete`. Model blocks like `uses: ollama/...` only configure Continue — you must still pull the underlying tag locally.
5. **Restart the editor** after config changes. For air-gapped use, Continue's offline guide says to install from a downloaded `.vsix`, turn off anonymous telemetry, point the default model at a local provider, then restart.

![Checklist for installing Continue 2.0 with Ollama](/img/blog/continue-setup-checklist.svg)

## Habits that keep local coding useful

- **Right-size the model.** Continue's guide maps roughly 1.5B–3B ≈ 4GB RAM, 7B ≈ 8GB, 13B ≈ 16GB, 32B ≈ 32GB. On memory errors, lower `contextLength` or pick a smaller tag.
- **Separate autocomplete from chat.** Small fast coder models for tab complete; larger models for chat/edit.
- **Know Agent-mode limits.** Some Ollama models need `capabilities: [tool_use]`. If Agent mode stays unsupported, switch to a model the docs list with confirmed tool support.
- **Keep git clean.** Commit before large edits so you can revert.

## Who this is for

Use this path for Continue's UX with offline/private inference, or as an Apache-2.0 reference after the Cursor acquisition. For a commercial IDE agent with active cloud velocity, evaluate [Cursor](/t/cursor.html) or our [coding agents](/category/coding-agents.html) list — and read Continue's acquisition page so expectations match.

## Sources

- [Continue acquisition page (continue.dev)](https://continue.dev/)
- [continuedev/continue README — final 2.0.0 / read-only note](https://github.com/continuedev/continue)
- [Continue docs: What is Continue?](https://docs.continue.dev/)
- [Continue docs: Using Ollama with Continue](https://docs.continue.dev/guides/ollama-guide)
- [Continue docs: Running Continue without internet](https://docs.continue.dev/guides/running-continue-without-internet)
- [Continue docs: Autocomplete with Ollama](https://docs.continue.dev/customize/deep-dives/autocomplete)
- [VS Marketplace: Continue](https://marketplace.visualstudio.com/items?itemName=Continue.continue)

**Related reading:** [Best Tools to Run LLMs Locally: Ollama, LM Studio](/blog/best-tools-to-run-llms-locally.html), [Best AI Code Editor 2026: Cursor, Windsurf, Copilot](/blog/best-ai-code-editor-2026.html), [Cline IDE Agent Guide: Install, Approve, Fix Bugs Safely](/blog/cline-vs-code-autonomous-agent-guide.html) and [9 Best Claude Code Alternatives (Free & Open Source)](/blog/claude-code-alternatives.html).

## FAQ

### Is Continue still open source after joining Cursor?

Yes. Continue.dev states it joined Cursor and that the open-source codebase remains available. The GitHub README marks the repository read-only and points people at the final 2.0.0 release.

### Do I need a cloud API key for this guide?

No. The Ollama path in Continue's docs runs models locally once you have pulled them. You can still add cloud providers later if you want.

### Why does Continue say the model was not found?

Usually the config references a tag you have not pulled, or you pulled `:latest` while the block expects a specific size tag such as `:32b`. Run `ollama list` and align the strings.

### Can I use Continue fully offline?

Continue documents an offline path: install a `.vsix` from GitHub Releases, disable anonymous telemetry, set a local default model, and restart the editor. Follow the current offline guide for details.
