title: Microsoft Says China-Aligned Hackers Used an AI Agent Framework in the ConnectWise Supply-Chain Attack
keyword: storm-0940 artex connectwise
secondary: artex agentic ai pentest framework, connectwise cloud backup attack, ai-driven cyberattack microsoft, storm-0940 china hackers, oauth app abuse microsoft 365
intent: news
cluster: News
pillar: /blog/vibe-coding-security-checklist.html
description: Microsoft said on 21 October 2026 that China-aligned Storm-0940 used ARTEX, an open-source agentic AI pentest framework, to automate attacks including the ConnectWise compromise.
category: agent-frameworks
cover: us-dYEuFB8KQJk
cover_alt: A person in a dark room working at a laptop lit by blue light
cover_credit: Photo by Clint Patterson on Unsplash
cover_source: https://unsplash.com/photos/man-siting-facing-laptop-dYEuFB8KQJk?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Storm-0940 Used ARTEX AI Agents in ConnectWise Attack
seo_description: Microsoft says China-aligned Storm-0940 used the ARTEX AI agent framework to hit 2,250+ tenants via ConnectWise Cloud Backup. What happened and what to check.
schema_type: NewsArticle
date: 2026-10-23
author: Suraj Kumar
updated: 2026-11-03
updated_at: 2026-11-03T14:30:00+05:30
---
One of the clearest public examples so far of attackers using AI agents at scale has been laid out by Microsoft. In a [Microsoft Security blog post](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/) published on **21 October 2026**, the company said a China-state aligned group it tracks as **Storm-0940** used **ARTEX**, an open-source "agentic AI penetration testing framework", to automate attacks on hundreds of organisations, and that the group was behind the recent compromise of **ConnectWise's Cloud Backup** service.

## What happened

Microsoft says that from as early as September 2026, Storm-0940 used ARTEX against organisations in sectors including aerospace and defence, energy, financial services, government, manufacturing, semiconductors and technology. In several cases the group gained privileged access to cloud infrastructure, sometimes in **under three hours** from first targeting.

The ConnectWise campaign worked through trust that already existed. Cloud Backup is a multi-tenant app that customers had already granted access to their Microsoft 365 environments. By abusing it, the AI agents could authenticate to customer tenants without anyone signing in interactively. In some environments, Microsoft says they then moved on to Microsoft Graph and directory activity: reconnaissance, changing application credentials to keep access, and changes to identities, groups and privileged roles.

## Key numbers (as reported)

| Detail | Figure |
|---|---|
| Tenants reached in the ConnectWise campaign | More than 2,250 |
| Peak pace | 2,900 sign-in attempts per minute |
| Password spray before the compromise | 327 accounts at eight organisations, more than 151,000 failed logons over four days ending 14 October ([CyberScoop](https://cyberscoop.com/microsoft-attributes-connectwise-supply-chain-attack-china-storm-0940/)) |
| Fastest path to privileged access | Under three hours |

Microsoft did not say how many customers were actually compromised, and stresses that a successful sign-in does not necessarily mean data was accessed or stolen. It also says the activity did not come from a vulnerability in Microsoft's own systems. CyberScoop reports ConnectWise temporarily shut services down on Saturday and began restoring them in phases on Wednesday, with recovery expected to take several days.

## What is ARTEX?

According to [The Record](https://therecord.media/china-cyber-connectwise-ai), ARTEX was released on GitHub earlier this year by an account called "Autumn-27". Microsoft describes it as a system of LLM-driven agents that can run a penetration test from reconnaissance to data exfiltration with little human input, and says it works with any AI model. The developer, whom Zscaler researchers identified as Chinese security engineer Li Puhua, posted on 8 October that the tool had been misused and would be converted to closed source. Microsoft says multiple threat actors from various regions are now using ARTEX. China's Foreign Ministry denied the allegations, according to The Record.

## What it means for builders

- **Review third-party apps with access to your accounts.** Any OAuth app you approved for Microsoft 365, Google Workspace or GitHub is a door. Remove ones you no longer use and prefer the narrowest scopes.
- **Watch app sign-ins, not just user sign-ins.** Microsoft's advice is to review service principal sign-ins and investigate unexpected changes to app credentials or privileges.
- **Agents change the speed, not the basics.** Password spraying and over-privileged apps are old problems. MFA, lockouts and least privilege still stop most of it; our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) covers the essentials for small apps.
- **If you build agents, constrain them.** The same autonomy that helps a coding agent helps an attacker. See how sandboxes and permissions compare in our [agent hosting guide](/blog/ai-agent-hosting-options.html).

## Timeline

- **September 2026:** Microsoft says Storm-0940 begins using ARTEX.
- **8 October:** The ARTEX developer says the tool was abused and will go closed source.
- **10 to 14 October:** A password-spray campaign hits 327 accounts at eight organisations.
- **15 October onward:** ConnectWise Cloud Backup customers' Microsoft 365 environments are compromised.
- **21 October:** Microsoft attributes the attack to Storm-0940; ConnectWise starts restoring services.

## Sources

- [Microsoft Security Blog: AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)
- [The Record: Microsoft blames ConnectWise attacks on Chinese state hacker using ARTEX AI agents](https://therecord.media/china-cyber-connectwise-ai)
- [CyberScoop: Microsoft pins ConnectWise supply-chain attack to China-state aligned threat group](https://cyberscoop.com/microsoft-attributes-connectwise-supply-chain-attack-china-storm-0940/)

**Related reading:** [CERT-In Warns AI Agents Accessed Indian Firms' Live Systems](/blog/cert-in-ai-agents-advisory-india.html), [Anthropic Hacked? What Cathedral's AI Agents Reached](/blog/anthropic-hacked.html) and [1Password for Agents: Logins Without Seeing the Password](/blog/1password-for-agents.html).

## FAQ

### What is Storm-0940?
It is Microsoft's name for a China-state aligned threat group active since 2021 that targets organisations across many industries for data theft, often starting with password spraying and abusing OAuth applications.

### What is ARTEX?
An open-source framework of LLM-driven agents built for automated penetration testing. Microsoft says it works with any AI model and has been adopted by several threat actors.

### Was my data stolen if I use ConnectWise Cloud Backup?
Not necessarily. Microsoft says a successful sign-in does not prove data was accessed. Follow ConnectWise's containment guidance and check your tenant's app sign-ins and credential changes.

### What should Microsoft 365 admins check?
Microsoft recommends reviewing service principal sign-ins, investigating unexpected application credential or privilege changes, and preserving evidence before cleaning up.
