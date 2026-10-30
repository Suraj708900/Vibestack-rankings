title: DEPA for AI Training: India's Draft Plan to Unlock Private Data for AI Models
keyword: depa for ai training
secondary: depa training, depa ai training handbook, meity depa framework, ai training data india, secure data environment, differential privacy india, data empowerment and protection architecture
intent: news
cluster: News
pillar: /blog/new-ai-law-in-india-consultation-paper.html
description: MeitY unveiled the DEPA for AI Training handbook, a draft plan to let startups train AI on hospital, bank and agency data without seeing raw records.
category: ai-apis
cover: us-J5UTvRgse7Q
cover_alt: A doctor showing a patient something on a tablet
cover_credit: Photo by Nappy on Unsplash
cover_source: https://unsplash.com/photos/a-doctor-showing-a-patient-something-on-the-tablet-J5UTvRgse7Q?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: DEPA for AI Training: India's Data Plan for AI Explained
seo_description: DEPA for AI Training is MeitY's draft plan to let startups train AI on hospital, bank and public data in secure environments without raw data. How it works.
schema_type: NewsArticle
date: 2026-10-30
published_at: 2026-10-30T20:30:00+05:30
author: Suraj Kumar
---
**DEPA for AI Training is India's new draft plan to let startups, researchers and companies train AI models on data now locked inside hospitals, banks and public agencies, without ever handing over the raw data.** MeitY Secretary S Krishnan unveiled the DEPA for AI Training handbook at a roundtable in Bengaluru on 30 October 2026, Business Standard reports. The framework estimates it could unlock about $500 billion of AI-driven value for India's GDP by 2030 ([Business Standard](https://www.business-standard.com/technology/artificial-intelligence/india-proposes-framework-to-unlock-data-for-ai-training-protect-privacy-126103001392_1.html)).

## What happened

DEPA stands for Data Empowerment and Protection Architecture. The training version was prepared with the iSPIRT Foundation, a technology think tank. Speakers at the launch included Principal Scientific Adviser Ajay Kumar Sood, Infosys co-founder Kris Gopalakrishnan, iSPIRT co-founder Sharad Sharma and Sarvam's Ashwani Sharma, according to Business Standard. It is still a draft, and the $500 billion figure is the framework's own estimate.

It is different from the existing DEPA used for Account Aggregators in finance, which moves an individual's data with their consent. DEPA Training is about bulk, de-identified data used to build models in the first place.

## How DEPA for AI Training would work

| Piece | What it does |
| --- | --- |
| Data Exchange Platform | Data providers (hospitals, banks, agencies) register datasets; consumers (startups, researchers) request them for a stated use |
| Electronic contracts | Machine-readable agreements set what the data can be used for |
| Secure data environment | Training runs inside a controlled "clean room", so developers do not take raw data home |
| Differential privacy | Adds mathematical noise so a trained model cannot easily reveal any one person |
| Data Collabs | Intermediaries that combine and standardise data from many sources |

The report sets out two options: either the provider anonymises data and the consumer downloads it or uses a secure environment, or the exchange platform handles anonymisation and encryption and access happens only inside the secure environment. Personal and sensitive data would not be shared raw, and trained models would face bias, security and explainability checks before use, with a government authority able to certify models and stop non-compliant work. Pilots are planned first in finance and healthcare, with regulatory sandboxes alongside ([Business Standard](https://www.business-standard.com/technology/artificial-intelligence/india-proposes-framework-to-unlock-data-for-ai-training-protect-privacy-126103001392_1.html)).

The idea is not just on paper: iSPIRT already publishes an open-source reference implementation on GitHub that supports PyTorch, scikit-learn and XGBoost, with sample training scenarios ([iSPIRT on GitHub](https://github.com/iSPIRT/depa-training)).

## Why it matters

Most Indian AI startups train on public web data or buy small datasets, while the most valuable data (patient records, loan histories) sits behind privacy and regulatory walls. The framework calls this a "data deadlock". If DEPA Training works, a health-AI startup could train on many hospitals' scans without any hospital sharing files. The open questions are cost, how fast approvals will be, and whether data providers will want to join.

It sits next to other recent moves on Indian AI rules: TRAI's [draft AI guidelines for telecom](/blog/trai-ai-guidelines-telecom.html), the planned [AI law consultation paper](/blog/new-ai-law-in-india-consultation-paper.html) and DSCI's take on [agentic AI liability](/blog/dsci-agentic-ai-liability.html). On the funding side, see how [Sarvam dominates Indic AI money](/blog/sarvam-indic-ai-funding-tracxn.html).

## What it means for builders

- If you build in health, finance or education, follow the finance and healthcare pilots; that is where access will open first.
- Learn the basics of differential privacy and federated or clean-room training now; the iSPIRT repo is a free place to start.
- Until then, prototype with open models you can run privately; see our [local LLM guide](/open-source/local-llm/) and the [free LLM APIs list](/free-apis/llm/).

## Sources

- [Business Standard: India proposes framework to unlock data for AI training, protect privacy](https://www.business-standard.com/technology/artificial-intelligence/india-proposes-framework-to-unlock-data-for-ai-training-protect-privacy-126103001392_1.html)
- [iSPIRT: depa-training reference implementation on GitHub](https://github.com/iSPIRT/depa-training)
- [MeitY: draft AI framework page](https://www.meity.gov.in/draft-ai-framework)

## FAQ

### What is DEPA for AI Training?
It is a draft framework steered by MeitY, prepared with iSPIRT, that lets AI developers train models on data from hospitals, banks and public agencies through a data exchange platform, electronic contracts, secure data environments and differential privacy, so raw personal data is not handed over.

### How is DEPA Training different from Account Aggregator?
Account Aggregator (DEPA Inference) moves one person's data with their consent, mostly in finance. DEPA Training deals with large de-identified datasets used to train AI models.

### Is DEPA for AI Training already live?
No. It is a draft. The roadmap begins with pilots in finance and healthcare and regulatory sandboxes, according to Business Standard.

### DEPA se Indian AI startups ko kya fayda hoga?
Agar yeh lagu hota hai, to startups hospitals aur banks ke data par secure tareeke se model train kar payenge, bina raw data dekhe. Isse health aur finance AI products banana aasaan ho sakta hai, lekin abhi yeh sirf draft hai.
