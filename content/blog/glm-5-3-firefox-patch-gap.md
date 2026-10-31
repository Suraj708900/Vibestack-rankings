title: GLM 5.3 Firefox Exploit: Open-Weight AI Broke Six Firefox Versions via the Patch Gap
keyword: glm 5.3 firefox exploit
secondary: glm 5.3, patch gap, epoch ai glm 5.3, firefox 159 security update, open weight model cyber attack, ai exploit security fixes, z.ai glm 5.3 security
intent: news
cluster: News
pillar: /blog/vibe-coding-security-checklist.html
description: Epoch AI says the open-weight GLM 5.3 model built working exploits for six Firefox versions from public security fixes, at about $1,000 each. What it means.
category: ai-apis
cover: us-3Sx3hSQcQIA
cover_alt: A computer screen with a program running on it
cover_credit: Photo by Mohammad Rahmani on Unsplash
cover_source: https://unsplash.com/photos/a-computer-screen-with-a-program-running-on-it-3Sx3hSQcQIA?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: GLM 5.3 Firefox Exploit: The AI Patch Gap Explained
seo_description: Epoch AI says open-weight GLM 5.3 turned public Firefox security fixes into working exploits for six versions at about $1,000 each. What happened, what to do.
schema_type: NewsArticle
date: 2026-10-31
published_at: 2026-10-31T16:30:00+05:30
author: Suraj Kumar
---
**The GLM 5.3 Firefox exploit study is a warning for anyone who ships or uses software: Epoch AI says Z.ai's open-weight model GLM 5.3 built working attacks against all six Firefox releases from 17 September to 26 October 2026, using security fixes that were public but not yet shipped to users.** Visiting the attack webpage was enough for the browser to read a file from the computer and send it to the attacker. Once the setup was built, each new Firefox version cost about $1,000 in API fees to break, according to the [Epoch AI report](https://epoch.ai/publications/open-weight-models-patch-gap) published on 29 October. Mozilla has since fixed a key bug in Firefox 159.0.

## What happened

Epoch AI, a research group that tracks AI progress, tested whether a model anyone can download could exploit the **patch gap**: the time between a security fix appearing in public code (for example in a beta or nightly branch) and that fix reaching normal users. Researchers gave GLM 5.3 the target Firefox version, basic tools and the public information available on each release day, with no internet access, and then let it work on its own.

The model picked out which code changes were security fixes, even though Firefox labels them as ordinary improvements, chose bugs to attack and built a multi-stage exploit chain. Epoch says it ran with no human input after the basic instructions. The fastest successful attempt took 12 hours out of a 48-hour budget ([The Decoder](https://the-decoder.com/open-weight-model-glm-5-3-built-full-firefox-exploit-chains-with-zero-human-input-in-under-48-hours/)).

There is one important detail. Every successful attack on the recent versions also used a second bug that had **not** been published: GLM 5.3 rediscovered it in each attempt and used it to escape Firefox's sandbox. Epoch reported it to Mozilla, which patched it in **Firefox 159.0 on 27 October 2026**. Epoch has not confirmed whether the attack still works on 159.0, but expects it to be "at least substantially more difficult" ([Inferama](https://www.inferama.com/en/news/epoch-ai-used-glm-53-to-exploit-six-firefox-versions-during-the-patch-gap)).

## Key details from the Epoch AI report

| Item | What Epoch AI reports |
|---|---|
| Model | GLM 5.3, open weights, released by Z.ai in August 2026 |
| Target | Firefox 156.0, 156.0.1, 157.0, 157.0.1, 158.0 and 158.0.1 on Ubuntu 26.04 |
| Result | A webpage that reads a local file and sends it to the attacker, no clicks needed |
| Time | Up to 48 hours allowed; fastest success in 12 hours |
| Cost | About $1,000 per Firefox version once set up; over $100,000 total research spend |
| Guardrails | No refusals or safeguards triggered on Z.ai's or third-party APIs |
| Code execution | Not achieved on recent versions (file reading only) |
| Chrome | Same setup failed against Chrome after about $100,000 of attempts |
| Fix | Firefox 159.0 (27 Oct 2026) patches the unpublished sandbox bug |

## Why this matters

The patch gap is old news for security teams, but exploiting it used to need skilled people and time. Epoch's point is that a widely available open-weight model can now do much of that work cheaply, and that the problem is not limited to Firefox. Browsers, phone operating systems and router firmware all publish or leak fixes before every user has them. Epoch also cites September 2026 cases where early PHP builds appeared hours before a coordinated patch release; we covered that in [PHP2Shell was probed before the patch](/blog/php2shell-exploited-before-patch-amazon.html).

Epoch adds that frontier labs restrict their strongest cyber models, but open weights can be run by anyone, and stronger open models are coming. It names Kimi K3.1 Pro, which it did not test, as possibly better at offensive cyber tasks; see our [Kimi K3.1 Pro explainer](/blog/kimi-k3-1-pro-open-weights.html).

## What it means for builders

- **Update fast.** Turn on automatic updates for browsers and check you are on Firefox 159.0 or later. For servers, shorten the time from "fix released" to "fix deployed".
- **Treat "fixed upstream" as "public".** If you maintain an open-source project, Epoch suggests keeping security fixes private until release, shipping them quickly, and not landing several chainable fixes at once.
- **Assume attackers have good AI.** Basic hygiene matters more now: run our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) before launch, and keep secrets out of browsers and repos.
- **Watch your tool supply chain too.** The [malicious Claude Code extension in Cursor](/blog/cursor-claude-code-extension-malicious.html) showed how fast a bad update can spread.
- **If you run open models,** remember this cuts both ways: the same models can help defenders audit code. Our guide to the [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html) covers the setup.

## Timeline

- **August 2026:** Z.ai releases GLM 5.3 with open weights.
- **17 Sep to 26 Oct 2026:** the six Firefox releases Epoch successfully attacked.
- **27 Oct 2026:** Mozilla ships Firefox 159.0 with a fix for the unpublished bug Epoch reported.
- **29 Oct 2026:** Epoch AI publishes its report; coverage follows on 30 and 31 October.

## Sources

- [Epoch AI: AI can turn security fixes into working exploits before users receive an update](https://epoch.ai/publications/open-weight-models-patch-gap)
- [The Decoder: Open-weight model GLM 5.3 built full Firefox exploit chains with zero human input in under 48 hours](https://the-decoder.com/open-weight-model-glm-5-3-built-full-firefox-exploit-chains-with-zero-human-input-in-under-48-hours/)
- [Inferama: GLM-5.3 and Firefox's patch gap, what Epoch AI tested](https://www.inferama.com/en/news/epoch-ai-used-glm-53-to-exploit-six-firefox-versions-during-the-patch-gap)

## FAQ

### What is the patch gap?
It is the window between a security fix becoming visible (for example in public source code or a beta build) and that fix reaching most users. During that window, attackers can study the fix to find the bug and attack people still running the old version.

### Is Firefox safe to use now?
Epoch says Mozilla fixed the key unpublished bug in Firefox 159.0, released on 27 October 2026, which should make this attack much harder, although Epoch has not yet confirmed it fully blocks it. Update to 159.0 or later and keep automatic updates on.

### Did GLM 5.3 hack Chrome too?
No. Epoch says the same setup did not produce an equivalent Chrome exploit after about $100,000 of attempts, but it warns this does not prove Chrome is immune to better methods or stronger models.

### GLM 5.3 Firefox exploit ka matlab kya hai?
Epoch AI ke test mein open-weight AI model GLM 5.3 ne Firefox ke public security fixes padh kar khud hi exploit bana liya, jo sirf webpage kholne par computer ki file chura sakta tha. Isliye browser aur software ko jaldi update karna ab aur zaroori hai.
