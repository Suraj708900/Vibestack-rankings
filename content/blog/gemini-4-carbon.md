title: Gemini 4 Carbon: Google's New Frontier Model, Price, Benchmarks and Who Can Use It
keyword: gemini 4 carbon
secondary: gemini 4 carbon pricing, gemini 4 carbon benchmarks, gemini 4 carbon release date, gemini 4 carbon vs argon, gemini 4 carbon api, gemini carbon cybersecurity, fairwind program
intent: news
cluster: News
pillar: /blog/ai-api-pricing-guide.html
description: Gemini 4 Carbon is Google's new frontier model for security and long coding tasks: price, Google's benchmark claims, Carbon vs Argon and who can use it.
category: ai-apis
cover: us-cX8kNl8X0Ys
cover_alt: Padlock and keys resting on a computer keyboard
cover_credit: Photo by Sasun Bughdaryan on Unsplash
cover_source: https://unsplash.com/photos/padlock-and-keys-resting-on-a-computer-keyboard-cX8kNl8X0Ys?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Gemini 4 Carbon: Price, Benchmarks and Access Explained
seo_description: Gemini 4 Carbon is Google's new frontier model for security and long coding tasks: price, Google's benchmark claims, Carbon vs Argon and who can use it.
schema_type: NewsArticle
date: 2026-10-29
published_at: 2026-10-29T03:30:00+05:30
author: Suraj Kumar
---
**Gemini 4 Carbon is Google's newest frontier AI model, announced on 28 October 2026, and Google calls it its "strongest model" with state-of-the-art cybersecurity and long-horizon coding abilities.** You cannot use it yet unless you are a selected cyber defender: Google says access starts "this week" for a subset of cyber defenders through its Fairwind Program, and will reach developers, businesses and consumers later, with no date given. When it opens up, Google says it will launch at the same introductory price as Gemini 4 Argon: **$2 per million input tokens and $10 per million output tokens**, rising to $4 and $20 after the introductory period ([Google announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)).

All benchmark numbers below are Google's own claims from that announcement. We have not tested the model, because it is not publicly available.

## Gemini 4 Carbon at a glance (as of 29 Oct 2026)

| | Gemini 4 Carbon |
|---|---|
| Announced | 28 October 2026, by Koray Kavukcuoglu (SVP, Google DeepMind) |
| Built on | Gemini 4 Argon, launched about two weeks earlier |
| Focus | Cybersecurity defence, long-horizon agentic coding |
| Who can use it now | A subset of cyber defenders, then trusted partners via the Fairwind Program |
| Developers and consumers | "As soon as possible", no date announced |
| Introductory price | $2 / 1M input tokens, $10 / 1M output tokens |
| Price after intro period | $4 / 1M input tokens, $20 / 1M output tokens |
| Cached input | 95% off the input price |

Source: [Introducing Gemini 4 Carbon, Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/), 28 Oct 2026.

## What Google says Carbon is good at

### Long-horizon coding and agents
Google says Carbon is "built for sustained agentic workflows" and that its internal teams have seen it "run for days" on multi-step engineering tasks such as root-causing and patching subtle bugs across large codebases. Google also reports improvements in full-stack web development, scientific tasks and multimodal understanding. If you are new to this kind of tool, our explainer [what is a coding agent](/blog/what-is-a-coding-agent.html) covers how such agents work.

### Cybersecurity
This is the headline. Google reports these scores, which it says were evaluated without guardrails:

| Benchmark (Google's figures) | What it measures | Carbon score |
|---|---|---|
| SEC-bench Pro | Finding real vulnerabilities | 88.2% |
| ExploitGym | Checking whether a vulnerability is exploitable | 54.8% |
| CWE-bench (Collinear) | Patching the root cause | 71.0% |

Google also says Carbon scores 59 on version 5.0 of the Artificial Analysis Intelligence Index, and gains 89 Elo points on WebDev Arena to 1768. It says Carbon gives "more than 2x uplift" in success rate for generating secure code over Argon on internal benchmarks, and that the Chrome team found it "more than 10X better than another lab's large frontier model" at generating high-quality patches. Google does not name that other model.

## Safety claims

Google says Carbon uses the same safety stack as Argon (training, real-time misuse defences, prompt-injection resilience and chain-of-thought monitoring) and adds:

- **Less cheating:** successful cheating on Terminal-Bench 4.0 cut to 0.0%, with cheating attempts at 0.4%.
- **Fewer misalignment alerts:** high-severity alerts in internal live coding dropped "by almost 80%".
- **Fewer made-up claims:** unsupported claims cut by about 2x versus Argon.
- **Better scope control:** overreach down 26% and under-service down 29%.
- **Prompt injection:** 0.0% attack success on Gray Swan's Indirect Prompt Injection benchmark, versus 0.7% for Argon.

Google also says it is "actively engaged in the U.S. government's voluntary process for pre-release model testing", which is why access is being phased.

## Gemini 4 Carbon vs Gemini 4 Argon

| | Argon | Carbon |
|---|---|---|
| Release | About two weeks before Carbon; available to developers | Announced 28 Oct 2026; limited to cyber defenders for now |
| Introductory API price | $2 in / $10 out per 1M tokens | Same, per Google |
| Focus | General frontier model | Cybersecurity and long-horizon tasks |
| Prompt-injection attack success (Gray Swan IPI) | 0.7% | 0.0% |

For most builders today, Argon is the one you can actually call. Carbon matters for planning: if it ships at the same introductory price, you get a stronger model without a higher bill, at least until the introductory period ends.

## What it means for builders

1. **Nothing changes this week** unless your organisation is in the Fairwind Program. Keep your current model.
2. **Budget for the post-intro price.** Plan your costs at $4 / $20 per million tokens, not just the $2 / $10 launch price. Our [AI API pricing guide](/blog/ai-api-pricing-guide.html) and [how much does an AI API cost](/blog/how-much-does-an-ai-api-cost.html) show how to estimate token costs.
3. **Security teams should watch closely.** Vulnerability finding, exploit checking and patching are exactly what the announcement targets. Use the same review rules as for any AI code: see our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html).
4. **Use a router if you switch models often.** Services like [OpenRouter](/blog/openrouter-guide.html) let you change models without changing code, once a model is listed there.
5. **Treat benchmark numbers as vendor claims** until independent tests appear on public models.

## Honest limitations

- Every score here is from Google's announcement. Independent testing is not possible until the model is broadly available.
- Google has not given a public release date, a context-window size or the length of the introductory price period in the announcement.
- We will update this post when Carbon reaches the Gemini API or the Gemini app.

## FAQ

### What is Gemini 4 Carbon?
It is Google's new frontier AI model, announced on 28 October 2026. Google says it is its strongest model, with state-of-the-art cybersecurity and long-horizon coding capabilities, and it builds on Gemini 4 Argon.

### Can I use Gemini 4 Carbon now?
Not unless you are a selected cyber defender. Google is starting with a subset of cyber defenders and trusted partners through the Fairwind Program, and says broader access for developers, businesses and consumers will come "as soon as possible".

### How much does Gemini 4 Carbon cost?
Google says it will launch at an introductory price of $2 per million input tokens and $10 per million output tokens, with cached input 95% cheaper. After the introductory period, the price will be $4 input and $20 output per million tokens.

### Is Gemini 4 Carbon better than Gemini 4 Argon?
Google says yes on coding, security and safety: for example, more than 2x higher success at generating secure code and lower prompt-injection success (0.0% vs 0.7%). These are Google's own figures.

### What is the Fairwind Program?
It is the Google programme through which Carbon access is being phased to trusted partners, starting with cyber defenders, before a wider release.

## Sources

- [Introducing Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/), Google, 28 Oct 2026 (checked 29 Oct 2026)
- More on AIUseFlow: [Google Gemini API](/tools/google-gemini-api.html), [Gemini API alternatives](/alternatives/google-gemini-api.html), [Google Agent Compute Engine and Gemini API CLI](/blog/google-agent-compute-engine-gemini-api-cli.html), [GPT-6.1 Terra](/blog/gpt-6-1-terra.html)
