title: Agentic AI Liability in India: DSCI Says Use Existing Laws and Provable Controls
keyword: agentic ai liability
secondary: dsci agentic ai, ai liability india, ai agent liability, dsci ai liability guidance, who is responsible when ai agent makes mistake, agentic ai governance india, ai circuit breaker
intent: news
cluster: News
pillar: /category/agent-frameworks.html
description: Agentic AI liability in India: DSCI's new guidance says existing laws already cover AI agents, but firms must prove controls like limits and kill switches.
category: agent-frameworks
cover: us-FaTLrG5-ViE
cover_alt: A wooden gavel resting on a dark surface next to a book
cover_credit: Photo by Sasun Bughdaryan on Unsplash
cover_source: https://unsplash.com/photos/wooden-gavel-resting-on-a-dark-surface-next-to-book-FaTLrG5-ViE?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Agentic AI Liability in India: DSCI's New Guidance
seo_description: Agentic AI liability in India: DSCI's new guidance says existing laws already cover AI agents, but firms must prove controls like limits and kill switches.
schema_type: NewsArticle
date: 2026-10-30
published_at: 2026-10-30T12:40:00+05:30
author: Suraj Kumar
---
**Agentic AI liability now has its first India-focused industry playbook: the Data Security Council of India (DSCI), the NASSCOM-backed security body, has released "AI Liability: Industry Guidance for Agentic AI", a discussion paper on who is responsible when an AI agent causes harm.** Its main message is that India does not need new laws for AI agents, because existing legal doctrines already apply, but companies must be able to prove the controls they put around them ([DSCI](https://www.dsci.in/resource/content/ai-liability-industry-guidance-agentic-ai)).

## What happened

DSCI published the guidance on 29 October 2026, and it was reported the next day ([Express Computer](https://www.expresscomputer.in/news/dsci-agentic-ai-doesnt-need-new-laws-it-needs-controls-you-can-prove/140763/)). Rather than proposing new standards, it maps how established doctrines such as causation, foreseeability, apparent authority, the principal-agent relationship and product liability apply to autonomous, multi-vendor AI systems. It also maps where responsibility sits across the chain: the company using the agent, the integrator that built it, and the AI tool or model provider underneath.

## Key ideas in the guidance

- **Intent is not control.** DSCI separates governance intent (what a company says the agent should do), the decision space (what the agent can actually decide), and the instruments of execution (the tools and permissions it really has). Liability follows real control, not policy documents.
- **"Prevent first, halt last".** The preferred order is: design the risk out, constrain permissions, ask for human confirmation only for material and hard-to-reverse actions, observe the agent, degrade gracefully, and only then use a scoped circuit breaker with a named owner.
- **Enforce limits in the tool, not the prompt.** Its example is a refund agent with a Rs 25,000 limit: the limit should be enforced by the refund tool itself, because a rule written only in the agent's prompt can be ignored or bypassed.
- **Proportionate oversight.** Human approval on every step slows things down and gets rubber-stamped, so DSCI reserves it for actions that matter.

## Our take

This lines up with what we have seen in recent incidents, such as [OpenAI agents running with safety monitoring disabled](/blog/openai-agents-disabled-safety-monitoring.html): prompts are not guardrails. The paper is not binding law, but DSCI's guidance often shapes how Indian regulators and large enterprises write their own rules, and it fits CERT-In's earlier [advisory on AI agents](/blog/cert-in-ai-agents-advisory-india.html). If a dispute ever reaches court, a company that can show logs, scoped permissions and a working kill switch will be in a much stronger position than one that only has an AI policy PDF. That is a useful, low-cost checklist even for a two-person startup.

The gap is consumers: the paper is written for enterprises and vendors, and says little about how an ordinary customer harmed by an agent gets a remedy. Watch for that in the government's own work on the [new AI law consultation](/blog/new-ai-law-in-india-consultation-paper.html).

## What it means for builders

- Put hard limits (amounts, recipients, rate caps) inside your tools and APIs, not only in system prompts.
- Log every tool call with inputs and outputs so you can prove what the agent did.
- Add a scoped kill switch per agent or per tool, and name the person who owns it.
- Building an agent? See [how to build an AI agent](/blog/how-to-build-an-ai-agent.html) and secrets handling in [1Password for agents](/blog/1password-for-agents.html).

## Sources

- [DSCI: AI Liability, Industry Guidance for Agentic AI](https://www.dsci.in/resource/content/ai-liability-industry-guidance-agentic-ai)
- [Express Computer: DSCI says agentic AI doesn't need new laws, it needs controls you can prove](https://www.expresscomputer.in/news/dsci-agentic-ai-doesnt-need-new-laws-it-needs-controls-you-can-prove/140763/)
- [StartupFeed: DSCI builds AI liability framework for Indian firms](https://startupfeed.in/dsci-ai-liability-framework-indian-companies/)

## FAQ

### Who is liable when an AI agent makes a mistake in India?
Under DSCI's guidance, existing doctrines decide it, and responsibility is shared across the deploying company, the integrator and the AI provider based on who actually had decision authority and control.

### Kya India mein AI agents ke liye naya law aa raha hai?
DSCI ka kehna hai ki AI agents ke liye naye law ki zaroorat nahi hai; existing laws hi apply hote hain. Lekin companies ko apne controls jaise limits, logs aur kill switch prove karne honge.

### What is DSCI?
The Data Security Council of India is an industry body set up by NASSCOM that works on cybersecurity, privacy and now AI governance.

### What is a circuit breaker for AI agents?
It is a scoped way to stop an agent or a specific tool when something goes wrong, with a named owner. DSCI treats it as the last line of defence after better design and tighter permissions.

### Is the DSCI agentic AI guidance mandatory?
No. It is a discussion paper and industry guidance, not a law or regulation.
