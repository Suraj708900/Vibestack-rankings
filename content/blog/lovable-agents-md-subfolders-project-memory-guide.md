title: Lovable AGENTS.md and Memory: How to Give Your App Builder Lasting Rules
keyword: lovable agents.md memory
description: Lovable now reads AGENTS.md in subfolders and keeps memory tidy with Dreaming. How project rules, memory and instructions differ, and how to set them up.
category: app-builders
cover: us-FCHlYvR5gJI
cover_alt: Person programming on a laptop, illustrating setting project rules and memory for the Lovable AI app builder
cover_credit: Photo by Danial Igdery on Unsplash
cover_source: https://unsplash.com/photos/man-programming-using-laptop-FCHlYvR5gJI?utm_source=aiuseflow&utm_medium=referral
seo_title: Lovable AGENTS.md Subfolders and Dreaming Memory Guide
seo_description: Lovable now reads AGENTS.md in subfolders and tidies memory with Dreaming. See how rules, memory and instructions differ and how to set them up.
schema_type: Article
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-lovable-agents-md-subfolders-project-memory-guide.html)*

**[Lovable](/t/lovable.html) changed how it handles lasting guidance this week. Its changelog says it now follows `AGENTS.md` files in your project's subfolders (3 November 2026) and that a background process called Dreaming keeps its memory up to date on paid plans (4 November 2026). If you keep repeating the same instructions in every prompt, this guide shows where each kind of rule belongs.** Everything below comes from Lovable's changelog and documentation, checked on 5 November 2026.

## Three places to put lasting guidance

Lovable's docs describe separate layers, and mixing them up is the most common source of confusion:

- **Instructions** are text you write yourself, at workspace level or project level, up to 10,000 characters each. They are always in context. Use them for rules you know up front, such as coding standards or brand guidelines.
- **Memory** is what Lovable saves while you chat: preferences, corrections, approaches you ruled out, design decisions and business facts such as prices. It is on by default on all plans.
- **`AGENTS.md` or `CLAUDE.md` files** live in your project. Lovable writes technical and architecture decisions there as short rules with a one-line reason, and you can edit the files like any other.

![Diagram of Lovable guidance layers: Instructions you write, Memory Lovable saves, and AGENTS.md rules stored in the project files](/img/blog/lovable-guidance-layers.svg)

## What is new: AGENTS.md in subfolders

Per the docs, Lovable reads any `AGENTS.md` or `CLAUDE.md` at the top level of your project with every message. A file in a subfolder, such as `src/components/AGENTS.md`, is read when Lovable opens or edits a file in that folder or a folder inside it. The changelog adds that it reads the file in the file's own folder and every folder above it.

That makes scoped rules practical. Put project-wide rules in the root file, and put rules that only apply to one part of the app next to that part. Lovable also does this itself: when the main file gets long, it moves rules covering one area into a second `AGENTS.md` beside that area.

A short, specific subfolder file works best. For example, in `src/components/`, one rule per line:

```text
Use named exports only.
Style with Tailwind, no inline styles.
```

## What is new: Dreaming

Memory can go stale as your app changes. On paid plans, Lovable now tidies project memory in the background. During Dreaming it checks what it remembers and the rules in your `AGENTS.md` files against your code and project chat, rewrites what changed, and removes what no longer applies or appears twice. Lovable says Dreaming does not use credits and never changes your app's code.

Things to know before relying on it:

- A rule you explicitly asked for stays as written, even if the code does not follow it yet. Lovable later flags the difference and asks whether to keep the rule or change the code.
- It checks a few memories and files at a time, so large projects need several passes.
- Changes to `AGENTS.md` show in chat and version history as Lovable tidying its notes. Use "View code changes" to see exact edits.
- Dreaming does not run in projects that use Git sync, in workspaces with EU inference enabled, or where Memory for the project is set to Nothing.

## A simple setup routine

1. Write 5 to 10 firm rules in project Instructions: stack, naming, brand tone.
2. Tell Lovable in chat what to remember or forget, for example "Remember that prices show as 39 kr."
3. Open the code editor and read the generated `AGENTS.md` files after a few sessions. Edit anything wrong; it syncs to GitHub with your project.
4. Review Settings, then Memory, from time to time and use "Change in chat" to fix a passage.
5. Never type passwords or personal data into chat. Lovable removes values in known secret formats, but the docs warn it can miss other confidential text, and everyone who can edit the project can read project memory.

![Checklist illustration: write instructions, let memory build, review AGENTS.md, check memory settings, keep secrets out](/img/blog/lovable-setup-checklist.svg)

## Where this fits

Good rules still need a good starting brief; our [project brief template for AI coding agents](/blog/project-brief-for-ai-coding-agents.html) covers that. For wording prompts, read [prompt tips for coding agents](/blog/prompt-tips-for-coding-agents.html), and if Lovable's plans or limits do not suit you, compare [Lovable alternatives](/blog/lovable-alternatives.html).

*Not tested by us:* we are summarizing vendor documentation and changelog entries, not measuring results.

## Sources

- [Lovable changelog (3 and 4 November 2026 entries)](https://docs.lovable.dev/changelog)
- [Memory: what Lovable remembers as you build, Lovable docs](https://docs.lovable.dev/features/memory)
- [Instructions, Lovable docs](https://docs.lovable.dev/features/knowledge)

## FAQ

### Does Lovable read AGENTS.md in subfolders?
Yes. Lovable reads a top-level AGENTS.md or CLAUDE.md with every message, and a subfolder file when it opens or edits a file in that folder or one inside it.

### What is Dreaming in Lovable?
A background process on paid plans that checks memory and AGENTS.md rules against your code and chat, rewriting or removing stale rules. Lovable says it uses no credits and never changes app code.

### When does Dreaming not run?
Lovable's docs say it does not run in projects using Git sync, in workspaces with EU inference enabled, or when project memory is set to Nothing.

### What is the difference between Memory and Instructions?
Instructions are rules you write and want followed as written. Memory is what Lovable saves as you build, and you can correct it in chat.
