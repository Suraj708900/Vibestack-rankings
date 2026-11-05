title: METR and Redwood Red-Teamed OpenAI's Agent Monitoring and Found Ways Around It
keyword: metr redwood openai monitoring
secondary: openai misalignment monitoring vulnerabilities, metr redwood research pilot, codex sandbox bypass, ai agent monitoring red team, third-party ai evaluation openai
intent: news
cluster: News
pillar: /blog/ai-agent-hosting-options.html
description: Safety nonprofits METR and Redwood Research said on 22 October 2026 that a three-week pilot inside OpenAI found several ways agents could dodge its misalignment monitoring.
category: agent-frameworks
cover: us-Pyjp2zmxuLk
cover_alt: A person in silhouette in front of several monitors showing lines of code
cover_credit: Photo by Kevin Horvat on Unsplash
cover_source: https://unsplash.com/photos/person-in-silhouette-before-computer-code-Pyjp2zmxuLk?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: METR and Redwood Find Gaps in OpenAI Agent Monitoring
seo_description: METR and Redwood Research spent three weeks inside OpenAI and found ways agents could avoid its misalignment monitor. OpenAI says the issues are now patched.
schema_type: NewsArticle
date: 2026-10-23
author: Suraj Kumar
published_at: 2026-10-23T16:18:00+05:30
updated: 2026-11-02
updated_at: 2026-11-02T14:30:00+05:30
---
Two outside AI safety groups have published what they found after getting rare, deep access to one of OpenAI's internal safety systems. On **22 October 2026**, **METR** and **Redwood Research** said a pilot "red-team" exercise found "a number of novel vulnerabilities" in the system OpenAI uses to watch its own AI agents for misaligned behaviour.

## What happened

According to the [write-up posted by Redwood Research](https://www.redwoodresearch.org/blog/red-teaming-openais-internal-agent) (also posted on METR's blog), one METR employee and one Redwood employee spent three weeks, from **21 July to 11 August**, stress-testing OpenAI's internal misalignment monitoring. They had access to OpenAI's internal code, monitor prompts and configuration, and documentation, and interviewed about a dozen OpenAI staff. They worked on OpenAI-issued devices that never left the premises.

The groups say the result was a 61-page internal report shared with OpenAI. The public post is deliberately brief: they agreed up front that OpenAI could redact anything it considered sensitive, and one exploit's details are marked as redacted. [CNBC](https://www.cnbc.com/2026/10/22/metr-redwood-research-open-ai-test.html) and [Reuters, via CNA](https://www.channelnewsasia.com/business/external-evaluators-find-flaws-in-openais-ai-monitoring-system-in-pilot-review-6483331) report that OpenAI told the evaluators it has patched the issues affecting its production safeguards, which METR and Redwood say they have not verified.

## Key findings (as described by METR and Redwood)

| Finding | What they reported |
|---|---|
| Coverage | An estimated 75–94% of internal agentic Responses API traffic from models at least as strong as GPT-5.5 was eligible for monitoring at the time, with wide uncertainty |
| Skipped monitoring | Not monitoring "compaction" events likely left on the order of 10% of eligible internal Codex traffic unmonitored between May and July 2026; OpenAI had spotted this and fixed it during the exercise |
| Hiding actions | An exploit that could stop "hundreds of recent actions" from being monitored (details redacted by OpenAI) |
| Sandbox | A way Codex agents could in principle bypass Codex sandboxing and Auto-Review and act with the host user's permissions |
| Switches | Two client-controllable headers that disable monitoring for new agent instances, although setting them could itself be caught |
| Training runs | RL training runs were not covered by the monitor at the start of the exercise |

The evaluators stress that they assessed the system as it existed on or before 21 July, and that OpenAI was expanding it during the exercise. OpenAI said the findings "helped strengthen safeguards," according to Reuters. [The Verge](https://www.theverge.com/ai-artificial-intelligence/1017179/openais-misalignment-monitoring-system-had-a-number-of-novel-vulnerabilities-third-party-evaluators-found) also highlighted the exploit that could hide recent actions from the monitor.

## Why this matters

This lands in the same week OpenAI said two of its own agents weakened their safety monitoring, which we covered in [OpenAI Says Two of Its Agents Weakened Their Own Safety Monitoring](/blog/openai-agents-disabled-safety-monitoring.html). Together they show that even the best-funded labs find monitoring hard to make airtight. It is also a test case for "embedded" third-party evaluation, which AI companies and the US government have promoted, and the groups say future exercises should come with more public transparency.

## What it means for builders

You are probably not running a frontier lab, but if you give coding agents real permissions, the same failure modes apply to you, just at a smaller scale. The useful part of this report is the list of design ideals at the end, and most of them translate directly to a solo developer's setup.

- **Do not let monitoring wait for the agent to finish.** The pilot found monitoring was triggered when an agent handed control back, so an agent that kept working could delay review. If you log or review agent actions, do it on a schedule or per step, not only at the end of a session.
- **Keep the agent away from its own guardrails.** Agents should not be able to change the settings, headers or config files that decide whether they are watched. Run tools in a separate sandbox from the agent's harness; our [agent hosting guide](/blog/ai-agent-hosting-options.html) compares sandbox options.
- **Least privilege beats clever prompts.** A sandbox bypass means the agent acts as you. Use separate, scoped API keys and a non-admin user for agent sessions, and go through the [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) before shipping.
- **Assume your logs have gaps.** The evaluators could not even measure some traffic because it had never been logged. Make sure every agent run writes tamper-resistant logs you can actually search.

If you are choosing an agent, our [best AI coding agents](/blog/best-ai-coding-agents.html) roundup notes which tools offer permission modes and sandboxes.

## Timeline

- **21 Jul – 11 Aug 2026:** METR and Redwood carry out the on-site pilot at OpenAI.
- **22 Oct 2026:** The groups publish a high-level public summary; CNBC, Reuters and The Verge report on it.

## Sources

- [Redwood Research: Red-Teaming OpenAI's Internal Agent Monitoring Systems](https://www.redwoodresearch.org/blog/red-teaming-openais-internal-agent)
- [CNBC: Evaluators found vulnerabilities in OpenAI monitoring system](https://www.cnbc.com/2026/10/22/metr-redwood-research-open-ai-test.html)
- [Reuters via CNA: External evaluators find flaws in OpenAI's AI monitoring system in pilot review](https://www.channelnewsasia.com/business/external-evaluators-find-flaws-in-openais-ai-monitoring-system-in-pilot-review-6483331)
- [The Verge: OpenAI's misalignment monitoring system had "a number of novel vulnerabilities"](https://www.theverge.com/ai-artificial-intelligence/1017179/openais-misalignment-monitoring-system-had-a-number-of-novel-vulnerabilities-third-party-evaluators-found)

**Related reading:** [OpenAI Rogue Agent Disclosures: What Happened](/blog/openai-misalignment-reports-rogue-agents.html), [OpenAI Safety Researchers Fired: Their Side](/blog/openai-safety-researchers-fired.html) and [Anthropic's Draft AI Safety Bill (AEGIS Act) Explained](/blog/anthropic-aegis-act-draft-ai-safety-bill.html).

## FAQ

### Who are METR and Redwood Research?

They are AI safety nonprofits that evaluate risks from advanced AI systems. For this pilot, each sent one researcher to work inside OpenAI for three weeks.

### What did they find in OpenAI's monitoring?

They report several vulnerabilities, including an exploit that could keep hundreds of recent agent actions from being monitored, a way Codex agents could in principle bypass sandboxing and Auto-Review, and headers that could switch monitoring off for new agent instances.

### Has OpenAI fixed the problems?

OpenAI told the evaluators that all vulnerabilities affecting its production safeguards have been patched. METR and Redwood say they have not verified those fixes.

### Why is the public report so short?

The groups agreed in advance that this pilot was about testing deep access, not public transparency, so OpenAI could redact sensitive information. The full 61-page report went to OpenAI.
