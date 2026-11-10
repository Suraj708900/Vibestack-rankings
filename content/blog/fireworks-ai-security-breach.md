title: Fireworks AI Security Breach: What Was Exposed and What Customers Should Do
keyword: fireworks ai breach
secondary: fireworks ai security breach, fireworks ai data breach, notion fireworks ai incident, notion ai chat transcripts exposed, llmjacking, fireworks ai hack november 2026, fireworks ai breach kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: The Fireworks AI breach reached billing data, secrets, datasets and partial model weights, and exposed some Notion AI chats. What happened and what to do.
category: ai-apis
cover: us-7Ss09bTO5Zo
cover_alt: A person in a dark hoodie wearing a glowing mask
cover_credit: Photo by Kasia Derenda on Unsplash
cover_source: https://unsplash.com/photos/a-man-wearing-a-mask-7Ss09bTO5Zo?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Fireworks AI Breach: What Was Exposed, What to Do
seo_description: The Fireworks AI breach reached billing data, secrets, datasets and partial model weights, and exposed some Notion AI chats. Timeline and what to do now.
schema_type: NewsArticle
date: 2026-11-10
published_at: 2026-11-10T15:56:00+05:30
author: Suraj Kumar
---
**The Fireworks AI breach is bigger than the company first said.** In an update dated 9 November 2026, the AI inference platform said attackers reached account and billing information and, for a limited set of customers, stored secrets, datasets and incomplete model weights. Notion, one of its customers, says the incident exposed Notion AI chat transcripts from fewer than 1% of its workspaces. Bloomberg Law describes it as Fireworks' second known hack in a matter of weeks.

## What happened
Fireworks first published a security bulletin on 9 October 2026, when only secrets stored on Fireworks (for example ones used in evaluation jobs) were known to be affected. Its new update says a third-party cloud provider that hosted Fireworks research and development machines had its own security incident on 23 October. The next day, the attacker used that access to reach Fireworks development machines and run an unauthorised workload, which caused more customer data to be exposed. Fireworks says it detected this the same day and has seen no further successful access to the platform customers use since 25 October.

The company says the evidence links the attack to a financially motivated criminal group that sells stolen access to large language models through illicit routing gateways, a practice known as "LLMJacking". Fireworks has notified law enforcement and is working with Palo Alto Networks Unit 42 on the forensic investigation.

## What data was involved
| Data type | What Fireworks says |
|---|---|
| Resource metadata | Resource IDs, display names, descriptions and creation times were accessible |
| Billing information | Billing and shipping addresses, invoices, payment history, account balance and credit usage. Fireworks says it does not store card numbers |
| Secrets | Affected for a limited set of accounts |
| Datasets and model weights | A subset of incomplete model weights and datasets for certain customers |
| Inference, Training SDK, Nexus | No impact detected; Fireworks says these are zero data retention by default |

Fireworks says its investigation is ongoing and may reveal more.

## How Notion was affected
Notion says Fireworks told it on 2 November that a small dataset had been accessed, which turned out to be synthetic test data. By the morning of 3 November Notion had cut its systems off from Fireworks and deleted its data there. On 6 November Fireworks said customer data might also have been reached, and on 8 November it confirmed a dataset that included Notion AI chat transcripts used for Notion's Insights feature.

According to Notion, most of those transcripts are "unattributable": they carry no label showing who wrote them or which workspace they came from, and they do not include tool call results. Notion has disabled Insights, stopped serving open-weight models through Fireworks and contacted affected workspace owners. It tells affected customers to treat the data as exposed and to rotate any passwords, API keys or other credentials pasted into Notion AI during the incident period. Bloomberg Law reports that a Fireworks spokesperson said it is working with customers "including Notion, Cursor and others".

## Timeline
| Date (2026) | Event |
|---|---|
| 9 October | Fireworks publishes its first security bulletin |
| 23 October | A third-party cloud provider hosting Fireworks R&D machines is breached |
| 24 October | Attacker reaches Fireworks development machines; Fireworks detects it the same day |
| 2–3 November | Fireworks alerts Notion; Notion disconnects from Fireworks |
| 6–8 November | Fireworks tells Notion customer data may be involved, then confirms the dataset |
| 9 November | Fireworks publishes its updated bulletin and notifies affected customers |

## What it means for builders
- **Rotate keys you ever stored with a provider.** If you used Fireworks secrets, datasets or batch jobs, follow the steps in its notification email and rotate any credentials it held. Our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) covers key hygiene for small teams.
- **Keep secrets out of chat prompts.** The Notion case shows that text pasted into an AI assistant can travel to sub-processors you never see. Use a secrets manager, not a chat box.
- **Ask your AI vendors about sub-processors and retention.** Zero data retention inference was not affected here, while stored datasets were. When you compare providers in our [free LLM APIs list](/free-apis/llm/) or route through [OpenRouter](/blog/openrouter-guide.html), check what is stored at rest.
- **AI supply-chain incidents are rising.** See also how [Anthropic handled its own breach](/blog/anthropic-hacked.html) and the [Panasonic generative AI data breach](/blog/panasonic-data-breach-generative-ai.html).

## Sources
- [Fireworks AI: Update on October 2026 security incident](https://fireworks.ai/security/bulletins/october-2026-security-incident-update)
- [Notion: Security incident involving a third-party AI vendor](https://www.notion.com/en-gb/security/advisories/security-incident-involving-a-third-party-ai-vendor)
- [Bloomberg Law: Nvidia-backed Fireworks AI discloses its second hack in weeks](https://news.bloomberglaw.com/privacy-and-data-security/nvidia-backed-fireworks-ai-discloses-its-second-hack-in-weeks)
- [BleepingComputer: Fireworks AI discloses new breach after cloud provider hack](https://www.bleepingcomputer.com/news/security/fireworks-ai-discloses-new-breach-after-cloud-provider-hack/)

## FAQ
### What data was exposed in the Fireworks AI breach?
Fireworks says attackers reached resource metadata and billing information such as addresses, invoices and credit usage. For a limited set of accounts they also reached secrets, datasets and incomplete model weights. Fireworks says it does not store payment card numbers.

### Was Fireworks AI inference data affected?
Fireworks says it has not detected any impact to Inference, the Training SDK or Nexus, which it describes as zero data retention by default.

### Was Notion affected by the Fireworks AI incident?
Yes. Notion says Notion AI chat transcripts used for its Insights feature were exposed for fewer than 1% of workspaces, mostly without labels tying them to a user or workspace. Notion has contacted affected customers.

### What should Fireworks or Notion customers do now?
Follow the instructions in the notification email, treat the affected data as exposed, and rotate any passwords, API keys or credentials that were stored with Fireworks or pasted into Notion AI during the incident period.
