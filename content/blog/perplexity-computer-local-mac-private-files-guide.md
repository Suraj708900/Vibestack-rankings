title: Perplexity Computer Fully Local on Mac: Setup, Memory Needs and When to Use Hybrid Compute
keyword: perplexity computer local mac
secondary: perplexity computer offline, perplexity hybrid compute, pplx pro qwen 3.6 mac
intent: informational
cluster: AI agents
pillar: /blog/best-tools-to-run-llms-locally.html
description: Run Perplexity Computer fully on an Apple silicon Mac with Qwen 3.6 or PPLX Pro. Setup, the 36 GB memory advice, local vs Hybrid Compute, and limits.
category: agents
cover: us-sopDgxKFMj0
cover_alt: Desktop computer monitor on a wooden desk, representing a Mac running Perplexity Computer fully on device
cover_credit: Photo by Arthur Lambillotte on Unsplash
cover_source: https://unsplash.com/photos/a-computer-monitor-sitting-on-top-of-a-wooden-desk-sopDgxKFMj0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Perplexity Computer Local on Mac: Setup and RAM
seo_description: Run Perplexity Computer fully on an Apple silicon Mac with Qwen 3.6 or PPLX Pro. Setup, the 36 GB memory advice, local vs Hybrid Compute, and limits.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-perplexity-computer-local-mac-private-files-guide.html)*

**Since 20 October 2026, Perplexity Computer can run fully local on Apple silicon Macs: the model, the agent harness and task execution all stay on the device, and with your permission it works across local files and apps such as Notes, Messages, Mail and Numbers.** This guide covers who can use it, setup, hardware and when Hybrid Compute is the better choice.

## Who can use it

Fully local mode is for Perplexity Pro, Max and Enterprise subscribers, in the Perplexity Mac app on supported Apple silicon Macs. Perplexity's changelog lists Mac app 26.42.0 or later. Perplexity recommends 36 GB or more of unified memory. AppleInsider notes this is a recommendation rather than a hard minimum, that a standard M6 Mac mini tops out at 32 GB, and that an M5 Pro Mac mini with 48 GB or 64 GB meets it.

## Set it up

1. Download and open the latest Perplexity Mac app.
2. Follow the in-app steps to download a local model: Qwen 3.6, or PPLX Pro, Perplexity's post-trained version of Qwen.
3. Choose fully local for the task, and grant access only to the folders and apps it needs.

![Fully local mode compared with Hybrid Compute in Perplexity Computer for Mac](/img/blog/perplexity-local-vs-hybrid.svg)
*Based on Perplexity's 20 Oct 2026 announcement. Illustration, not a screenshot.*

## Local or Hybrid Compute?

Fully local starts on the Mac and keeps planning, reasoning and file processing on the device. Hybrid Compute starts in the cloud and coordinates research with local work on private files. Perplexity's own examples: a portfolio check on private holdings and downloaded market data can stay local, while a deal review that needs current market research suits Hybrid. A local task can also escalate to the cloud, with your authorisation, for current information, browsing, connected apps or one of 15+ frontier models.

## Good first tasks

- Morning priorities: read recent Messages and Mail, list deadlines in Notes and draft replies for review.
- A budget update from a spreadsheet, turned into a short status note.
- A client proposal built from confidential notes and an internal rate sheet.

## Limits to know

![Checklist of limits for running Perplexity Computer locally on a Mac](/img/blog/perplexity-local-mac-checklist.svg)
*Points from Perplexity and AppleInsider. Illustration, not a screenshot.*

Local does not mean offline for everything: sending an email or using an online service still needs a network, AppleInsider notes. Code and tools run in isolated sandboxes, but an agent can still mishandle a file or follow instructions hidden inside a document, so review outputs before they leave your Mac. Perplexity has not published full-workflow speed results across Mac configurations.

New to local models? Read our [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html), our look at [whether Qwen is safe](/blog/is-qwen-safe.html), and [best AI research tools](/blog/best-ai-research-tools.html), or open the [Perplexity tool page](/t/perplexity.html).

## Sources

- [Perplexity Computer now runs fully local on Mac, Perplexity blog (20 Oct 2026)](https://www.perplexity.ai/hub/blog/perplexity-computer-now-runs-fully-local-on-mac)
- [Teammates, fully local Computer on Mac, and Voice mode, Perplexity changelog](https://www.perplexity.ai/changelog/teammates-fully-local-computer-on-mac-and-voice-mode)
- [Perplexity Computer can run completely local on Mac, with a big caveat, AppleInsider](https://appleinsider.com/articles/26/10/20/perplexity-computer-can-run-completely-local-on-mac-with-a-big-caveat)

## FAQ

### Does local mode work without internet?
The model and agent run on the Mac, but tasks such as sending email or using online services still need a connection.

### Which local models are available?
Qwen 3.6 and PPLX Pro, a version of Qwen post-trained by Perplexity.

### Is 36 GB of memory required?
Perplexity recommends 36 GB or more; AppleInsider reports it is not a strict minimum.

### Which plans include it?
Perplexity Pro, Max and Enterprise.
