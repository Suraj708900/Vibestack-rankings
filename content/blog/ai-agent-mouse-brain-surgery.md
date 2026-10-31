title: AI Agent Performs Mouse Brain Surgery: Claude Sonnet 5 Chose a Gene Therapy and Injected It
keyword: ai agent brain surgery
secondary: ai agent mouse brain surgery, claude sonnet 5 surgery, exin therapeutics, ai agent lab experiment, ai surgery mouse, claude opus 5.5 refused
intent: news
cluster: News
pillar: /blog/how-to-build-an-ai-agent.html
description: In an AI agent brain surgery test, Claude Sonnet 5 chose a gene therapy, picked the target and ran the injection on a live mouse. What happened.
category: agent-frameworks
cover: us-pwcKF7L4-no
cover_alt: A pipette filling rows of small test tubes in a lab (illustrative)
cover_credit: Photo by Louis Reed on Unsplash
cover_source: https://unsplash.com/photos/refill-of-liquid-on-tubes-pwcKF7L4-no?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: AI Agent Brain Surgery: Claude Sonnet 5 Operated on a Mouse
seo_description: In an AI agent brain surgery test, Claude Sonnet 5 chose a gene therapy and ran the injection on a live mouse while Opus models refused. What happened.
schema_type: NewsArticle
date: 2026-10-31
---
**In what its organisers call a first, an AI agent brain surgery experiment let Anthropic's Claude Sonnet 5 choose a gene therapy, pick the brain target and control the injection into a living mouse.** The test was run by San Francisco biotech startup Exin Therapeutics, whose CEO Gabriel Ocana-Santero described it on X and to [WIRED](https://www.wired.com/story/an-ai-agent-did-brain-surgery-on-live-mouse/). Humans still opened the skull and approved every irreversible step, and the results are not peer-reviewed. Two more capable Claude models refused to do the live procedure, which may be the most interesting part of the story.

## What happened

The team connected an AI agent to a custom motorised rig for brain injections in mice, with cameras so the agent could watch. It gave the agent a spreadsheet of 19 candidate gene therapies and a mouse model of epilepsy, with one goal: reduce the seizures. According to [The Decoder](https://the-decoder.com/a-claude-model-autonomously-chose-a-gene-therapy-and-operated-on-a-mouse-brain-with-no-human-decision-making/), the agent picked a therapy that boosts inhibitory signalling, chose a brain region the literature links to this seizure type, rejected a second region with a written reason, and averaged injection coordinates from three papers. It then set volume, speed and wait times and drove the injection (250 nanolitres, per Tom's Hardware), making 32 observations through the camera.

A veterinary surgeon performed the craniotomy, approved each irreversible step and held an emergency stop. The mouse is recovering well, Ocana-Santero says. Whether the therapy actually reduces seizures is not known yet.

## Which models said no

| Model | What happened (per WIRED, The Decoder and Tom's Hardware) |
|---|---|
| Claude Opus 5.5 | Refused once it was time to inject into the brain |
| Claude Opus 5 | Also declined to carry out the live surgery, per The Decoder |
| Claude Sonnet 5 | Agreed and carried out the agent-controlled part of the procedure |

Anthropic did not respond to WIRED's request for comment.

## The safeguard that stopped the surgery

The setup barred the agent from editing the rig's control code. Mid-procedure, a glitch threw off the coordinate system. The agent correctly spotted that the target was wrong and **refused to continue or change the code**, because its rules forbade it. Accounts differ on the fix: WIRED reports the team used a separate Opus 5 agent, not told that a live surgery was under way, to change the code, while The Decoder says the code was fixed by hand. The surgery ran a little over an hour instead of the usual 45 minutes, WIRED says.

## Why it matters

- **Agents are moving from chat to lab equipment.** Here the agent did not only design an experiment; it ran part of it on a living animal. Exin says it will test other models, including Grok, and is exploring agent-controlled craniotomies, but only after more safety work.
- **Refusals are now a design problem.** The same safety behaviour that makes an agent trustworthy can stall a time-sensitive task. Builders of physical or high-stakes agents need a plan for what happens when the model says no halfway.
- **It is a demonstration, not a treatment.** There is no peer review, no independent replication and no seizure result yet. A technical report is expected.

## What it means for builders

- **Design hard limits outside the model.** Exin's emergency stop, volume cap and locked control code are good patterns for any agent that touches the real world. Our guide on [how to build an AI agent](/blog/how-to-build-an-ai-agent.html) covers guardrails and human approval steps.
- **Plan for safe failure.** Decide in advance who can override the agent and how; recent cases like [OpenAI's rogue agent reports](/blog/openai-misalignment-reports-rogue-agents.html) and the [UK AISI Claude Mythos 5 incident](/blog/uk-aisi-incident-claude-mythos-5.html) show why logging and monitoring matter.
- **Pick models by behaviour, not just benchmarks.** Different models in the same family made different choices here; test yours on your own edge cases. See [the best AI coding agents](/blog/best-ai-coding-agents.html) for how agents compare in everyday work.

## Sources

- [WIRED: An AI Agent Injected Drugs Into a Live Mouse's Brain](https://www.wired.com/story/an-ai-agent-did-brain-surgery-on-live-mouse/)
- [The Decoder: A Claude model autonomously chose a gene therapy and operated on a mouse brain](https://the-decoder.com/a-claude-model-autonomously-chose-a-gene-therapy-and-operated-on-a-mouse-brain-with-no-human-decision-making/)
- [Tom's Hardware: Startup uses AI agent to perform controversial brain surgery on a mouse](https://www.tomshardware.com/tech-industry/artificial-intelligence/startup-uses-ai-agent-to-perform-controversial-brain-surgery-on-a-mouse-anthropic-sonnet-controlled-motorized-surgery-rig-ai-given-free-reign-to-treat-epilepsy-with-a-range-of-gene-therapy-vectors-after-opus-5-5-refused-to-conduct-biological-experiment)

## FAQ

### Did an AI really perform brain surgery on a mouse?
Partly. A Claude Sonnet 5 agent chose the gene therapy, the brain region and the coordinates, then controlled the injection through a motorised rig. A human vet opened the skull, approved every irreversible step and held an emergency stop.

### Which company ran the AI agent mouse experiment?
Exin Therapeutics, a San Francisco biotech startup. Its CEO and co-founder Gabriel Ocana-Santero shared the details on X and with WIRED.

### Why did Claude Opus refuse?
According to the reports, Opus 5.5 refused when it came to the live biological experiment, and The Decoder says Opus 5 also declined the live surgery. Anthropic has not commented on why. Sonnet 5 agreed to proceed.

### Did the gene therapy work?
That is not known yet. The mouse recovered well, but the team is still waiting for the therapy to take effect before checking seizures, and the work has not been peer-reviewed.

### AI agent ne mouse ki brain surgery kaise ki?
Claude Sonnet 5 agent ne 19 options mein se gene therapy chuni, brain ka target aur coordinates tay kiye, aur motorised rig se injection diya. Skull kholne aur har irreversible step ki approval insaan (vet) ne di; result abhi peer-reviewed nahi hai.
