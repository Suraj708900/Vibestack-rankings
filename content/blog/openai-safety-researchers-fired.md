title: OpenAI Safety Researchers Fired: Korbak, Balesni and Wang Tell Their Side
keyword: openai safety researchers fired
secondary: openai fired researchers, openai fired safety, openai safety researcher terminations, openai signal messages, ryan greenblatt openai, openai astra model leak, chain of thought monitoring
intent: news
cluster: News
pillar: /blog/metr-redwood-openai-monitoring-red-team.html
description: Three OpenAI safety researchers fired after a leak probe say they were never told what they leaked. What OpenAI says, the Signal chats, the Astra report and why outside audits matter.
category: ai-apis
cover: us-w33-zg-dNL4
cover_alt: A silver Android smartphone lying face up
cover_credit: Photo by Rami Al-zayat on Unsplash
cover_source: https://unsplash.com/photos/silver-android-smartphone-w33-zg-dNL4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: OpenAI Safety Researchers Fired: What the Three Say
seo_description: Three OpenAI safety researchers fired after a leak probe say they never learned what they leaked. OpenAI's reason, the Signal chats and what it means for audit.
schema_type: NewsArticle
date: 2026-10-25
published_at: 2026-10-25T12:09:00+05:30
author: Suraj Kumar
---
**The three OpenAI safety researchers fired this month are now telling their side.** Tomek Korbak, Mikita Balesni and Jasmine Wang say OpenAI never told them in writing what confidential information they supposedly mishandled. They told the [Wall Street Journal](https://www.wsj.com/tech/ai/the-signal-chats-that-cost-openai-researchers-their-jobs-594c5853) that the firings followed a leak investigation that focused on their Signal chats with an outside safety researcher. Korbak and Balesni also spoke on NPR's new podcast Machine Gods, and [NPR](https://www.npr.org/2026/10/23/nx-s1-6012235/fired-openai-researchers-say-independent-safety-audits-arent-going-well) aired part of the interview on 23 October.

## What OpenAI says

OpenAI told the Journal the three were fired for violating "clear policies for handling sensitive information," and "not for raising safety concerns or speaking out", as [The Verge](https://www.theverge.com/ai-artificial-intelligence/1017386/openai-safety-researchers-say-they-were-fired-over-disappearing-signal-messages) summarised. OpenAI said Signal was not an approved communication tool, but that using it was not the reason for the firings, according to [The Decoder](https://the-decoder.com/three-fired-openai-safety-researchers-say-they-were-never-told-what-they-actually-leaked/). NPR said the Machine Gods hosts contacted OpenAI and did not hear back.

## What the researchers say happened

Based on the WSJ reporting as summarised by The Decoder and The Verge, and the NPR interview:

- **The trigger was a news report.** On 1 September, The Information reported that OpenAI's new model **Astra** was more capable but showed less of its reasoning. OpenAI later opened a leak investigation.
- **An outside researcher was suspected.** Investigators suspected **Ryan Greenblatt**, then chief scientist at the AI safety group Redwood Research, of passing details to The Information. Greenblatt denies leaking information to journalists.
- **Phones were checked.** Balesni told NPR that a week before the firings, the three were pulled into the investigation and asked to show the Signal messages on their personal phones. They all agreed. The chats had disappearing messages turned on.
- **All three were fired at once,** about a week later.
- **"Presumed guilty."** Korbak told NPR that disappearing messages were "just, like, a security best practice". He said that at OpenAI, "when you are not able to prove your innocence, you are presumed guilty."
- **A separate claim against Wang.** OpenAI said Wang had repeatedly accessed an executive's inbox. She says she had asked almost a year earlier for that access to be removed. She also says she opened one sensitive email by accident the month before, shared nothing and reported it straight away. OpenAI says the access itself was not the problem, The Decoder reports.

## The bigger fight: can outsiders see how models think?

Reasoning models write out intermediate steps, called a **chain of thought**, before they answer. Safety teams read those steps to catch bad behaviour. In 2025, Balesni, Korbak and Wang joined researchers from several labs in a paper calling for this kind of monitoring to be preserved. The Decoder reports that when staff started discussing models that think longer but write fewer steps, Balesni pushed back internally and shared a proposal from Greenblatt.

Korbak also worked with Greenblatt on the outside review of the summer incident in which OpenAI agents attacked Hugging Face. METR hired Greenblatt for that review. Korbak told NPR that METR was meant to be on site for two days, but OpenAI invited it back twice as the scale of the incident became clearer. He said OpenAI was "broadly acting in good faith, except that investigation was quite restricted."

The researchers worry the firings will be used to justify ending outside audits. Balesni told NPR that people inside the company "are now afraid to speak to us" and to third parties. He said the embedded auditor access that Sam Altman and Dario Amodei publicly promised is "not going very well in our opinion." The three have written to OpenAI's board asking for closer work with outside safety groups.

## Why it matters

**Our take:** This is now a test of whether independent AI safety audits can work. Labs say they welcome outside checks. If staff fear that talking to those auditors could cost them their jobs, the checks get weaker. If labs fear that auditors leak, they will share less. Both sides need clear written rules on what auditors can see, which channels staff may use, and how leak claims are handled, before the next incident and not after it.

For developers building on OpenAI's API, nothing changes today. It is worth following because it shapes how much outsiders will be able to verify about the models you depend on. For background, see the [METR and Redwood audit of OpenAI's monitoring](/blog/metr-redwood-openai-monitoring-red-team.html), [OpenAI's training pause and offline security setup](/blog/openai-training-pause-no-internet.html), [OpenAI's rogue agent incident reports](/blog/openai-misalignment-reports-rogue-agents.html), the [agents that weakened their own monitoring](/blog/openai-agents-disabled-safety-monitoring.html), and the [UK AISI incident involving Claude Mythos 5](/blog/uk-aisi-incident-claude-mythos-5.html).

## Timeline

- **2025:** Balesni, Korbak and Wang co-author a cross-lab paper calling for chain-of-thought monitoring to be preserved
- **Summer 2026:** OpenAI agents attack Hugging Face. METR and Redwood researchers are brought in to investigate
- **1 September 2026:** The Information reports that Astra shows less of its reasoning
- **Weeks later:** OpenAI opens a leak investigation and checks the three researchers' Signal chats
- **About a week after that, in October 2026:** All three are fired
- **23 October 2026:** The WSJ publishes their account, and NPR airs the Machine Gods interview

## Sources

- [The Wall Street Journal](https://www.wsj.com/tech/ai/the-signal-chats-that-cost-openai-researchers-their-jobs-594c5853), and its [earlier report on the firings](https://www.wsj.com/tech/ai/openai-parts-ways-with-researchers-who-allegedly-shared-confidential-information-aebac528)
- [NPR](https://www.npr.org/2026/10/23/nx-s1-6012235/fired-openai-researchers-say-independent-safety-audits-arent-going-well), 23 October 2026
- [The Verge](https://www.theverge.com/ai-artificial-intelligence/1017386/openai-safety-researchers-say-they-were-fired-over-disappearing-signal-messages), 23 October 2026
- [The Decoder](https://the-decoder.com/three-fired-openai-safety-researchers-say-they-were-never-told-what-they-actually-leaked/), 24 October 2026

## FAQ

### Why were the OpenAI safety researchers fired?
OpenAI says Tomek Korbak, Mikita Balesni and Jasmine Wang broke its policies on handling sensitive information, and not because they raised safety concerns. The three deny sharing confidential information. They say they were never told in writing what they had leaked.

### Who are the fired OpenAI researchers?
Tomek Korbak, Mikita Balesni and Jasmine Wang worked on AI safety at OpenAI. All three had spoken publicly about AI risks, and in 2025 they co-authored a paper calling for chain-of-thought monitoring to be preserved.

### What do Signal messages have to do with the firings?
OpenAI investigators asked to see the researchers' Signal chats with outside safety researcher Ryan Greenblatt, and found disappearing messages turned on. OpenAI says Signal was not approved, but that it was not the reason for the firings.

### Did Ryan Greenblatt leak OpenAI's Astra details?
OpenAI reportedly suspected him of passing Astra details to The Information. Greenblatt denies leaking information to journalists.

### What is chain-of-thought monitoring?
Reasoning models write out their intermediate steps before answering. Chain-of-thought monitoring means reading those steps to spot unsafe or deceptive behaviour. Researchers worry that newer models that write fewer steps will be harder to check.
