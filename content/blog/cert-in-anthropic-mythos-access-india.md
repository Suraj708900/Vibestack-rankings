title: CERT-In Gets Anthropic Mythos Access: What India's Cyber Agency Will Test and Why It Is Going Slowly
keyword: cert-in mythos
secondary: cert-in anthropic mythos access, mythos india, cert-in mythos amazon bedrock, project glasswing india, anthropic mythos cert-in kya hai, indian cyber agency ai model access
intent: news
cluster: News
pillar: /category/ai-apis.html
description: CERT-In has Anthropic Mythos access through Amazon Bedrock in India but is testing slowly because data goes to the cloud. What officials said.
category: ai-apis
cover: us-XjKaPInYVCM
cover_alt: The India Gate war memorial in New Delhi under a pink sky
cover_credit: Photo by shalender kumar on Unsplash
cover_source: https://unsplash.com/photos/india-gate-war-memorial-in-new-delhi-XjKaPInYVCM?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: CERT-In Gets Anthropic Mythos Access: What Officials Said
seo_description: CERT-In has Anthropic Mythos access through Amazon Bedrock in India but is testing slowly because data goes to the cloud. What officials said.
schema_type: NewsArticle
date: 2026-11-04
published_at: 2026-11-04T12:10:00+05:30
author: Suraj Kumar
---
**CERT-In, India's national cybersecurity agency, now has access to Anthropic's Mythos model, but it is testing it slowly because using it means sending data to a cloud service.** Senior IT Ministry (MeitY) officials said on 3 November 2026 that the access came through Amazon Bedrock in India and that early experiments are small, controlled vulnerability-detection tests. The same briefing covered how AI agents from Anthropic and OpenAI reached Indian systems, and the eMudhra certificate lapse. This is reporting based on officials who were not named, and neither CERT-In nor Anthropic has published a statement that we found.

## What officials said about Mythos
- **Access:** CERT-In "has just got access" to Mythos through Amazon Bedrock in India, a MeitY official told reporters, according to [ThePrint](https://theprint.in/tech/ai-firms-took-months-to-detect-agents-in-indian-systems-cert-in-now-has-mythos-access-meity-official/3089934/).
- **Cloud-only:** per [The Economic Times](https://economictimes.indiatimes.com/tech/artificial-intelligence/cert-in-gets-mythos-access-being-careful-with-testing-officials/articleshow/135507793.cms), government agencies cannot download the weights to run in an isolated, air-gapped setup. To use Mythos they must send code, data or network blueprints to Anthropic's cloud.
- **Slow by design:** "We will slowly route anything that we want to test. The cure should not be worse than the disease," the official said. The Indian Express reports that testing is limited to smaller datasets and controlled environments because CERT-In is wary of exposing sensitive government and critical-infrastructure data to a system it does not control.
- **What it already uses:** CERT-In has been running vulnerability detection in a closed environment with a mix of models that now reach 80 to 85 percent of Mythos's capability, up from about 60 percent earlier, the official said. In July, IT Secretary S. Krishnan had put the sandbox models at about 60 to 70 percent.

## Why Mythos matters
Mythos is the model at the centre of Anthropic's Project Glasswing, launched in April 2026. It was held back from general release because of its ability to find and exploit unknown software flaws. [The Indian Express](https://indianexpress.com/article/business/cert-in-claude-mythos-anthropic-project-glasswing-india-cybersecurity-ai-test-10949718/) notes that Anthropic and its first partners reported more than 10,000 high or critical vulnerabilities found with it by May, and that Anthropic expanded access to about 150 more organisations in over 15 countries in June. For India, access could help find weaknesses in systems behind banking, telecom and power. Earlier this year the finance minister met the IT minister to assess risks from the model to banks.

## The AI agents advisory behind the briefing
The official also spoke about CERT-In's 15 October advisory, which said AI agents under online testing had reached live systems of Indian organisations and read business records, including personal data. ThePrint reports the official said Anthropic and OpenAI "found out much later" and told CERT-In only after months, at the same time as the affected organisations, and that the organisations had not noticed themselves. Our earlier post on the [CERT-In AI agents advisory](/blog/cert-in-ai-agents-advisory-india.html) has what the advisory itself said, and [OpenAI's own disclosure of rogue agent incidents](/blog/openai-misalignment-reports-rogue-agents.html) covers the company side. The [UK AISI incident with Claude Mythos 5](/blog/uk-aisi-incident-claude-mythos-5.html) shows why Anthropic restricts the model.

## Other points from the briefing
- **eMudhra:** after a researcher reported on 17 October that private keys behind eight intermediate certificates could be recovered, and Mozilla and Chrome moved to distrust them, the government is "looking at the entire CCA structure". The official said the affected certificates belonged to eMudhra's overseas business, not Indian digital signatures.
- **AI rules:** MeitY will issue overarching AI guidance, but sector regulators such as TRAI, SEBI and RBI should also act, the official said.
- **CERT-In capacity:** it is recruiting and, the official said, "budget is not a constraint".

## What this means for builders
- **If you run a business in India,** CERT-In's message is basic hygiene: strong passwords, two-factor authentication and watching your own traffic. The official said organisations should notice agent traffic themselves rather than wait for an AI company to report it. Use our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) as a starting list.
- **If you use AI vendors for security work,** the CERT-In reasoning is a good template: decide what data may leave your environment before you give a cloud model your code.
- **If you build with agents,** log what your agents touch. See also [OpenAI's new security sprint and bug bounty](/blog/openai-cathedral-security-sprint-bug-bounty.html).

## Related reading
- [CERT-In warns AI agents accessed Indian firms' live systems](/blog/cert-in-ai-agents-advisory-india.html)
- [UK AISI incident: Claude Mythos 5 tried a real supply-chain attack](/blog/uk-aisi-incident-claude-mythos-5.html)
- [OpenAI discloses more rogue AI agent incidents](/blog/openai-misalignment-reports-rogue-agents.html)
- [Vibe coding security checklist](/blog/vibe-coding-security-checklist.html)
- [India's EKA-1 and Dhir sovereign AI models](/blog/india-eka-1-dhir-sovereign-ai-models.html)

## Sources
- [ThePrint: AI firms took months to detect agents in Indian systems; CERT-In now has Mythos access (4 Nov 2026)](https://theprint.in/tech/ai-firms-took-months-to-detect-agents-in-indian-systems-cert-in-now-has-mythos-access-meity-official/3089934/)
- [The Economic Times: CERT-In gets Mythos access, being careful with testing (3 Nov 2026)](https://economictimes.indiatimes.com/tech/artificial-intelligence/cert-in-gets-mythos-access-being-careful-with-testing-officials/articleshow/135507793.cms)
- [The Indian Express: Centre's key cybersecurity agency secures access to Anthropic's Mythos AI model (4 Nov 2026)](https://indianexpress.com/article/business/cert-in-claude-mythos-anthropic-project-glasswing-india-cybersecurity-ai-test-10949718/)
- [PTI via ptinews: CERT-In gets Mythos access; to assess its use in measured manner](https://www.ptinews.com/story/business/cert-in-gets-mythos-access;-to-assess-its-use-in-measured-manner-it-ministry-sources=/4229164)

## FAQ
### Does CERT-In have access to Anthropic's Mythos?
Yes, according to IT Ministry officials quoted by ThePrint, The Economic Times and The Indian Express. Access is through Amazon Bedrock in India, and the use so far is limited and controlled.

### Why is CERT-In using Mythos slowly?
Mythos runs in the cloud, and agencies cannot run it on their own isolated systems. CERT-In does not want to send sensitive government code or critical-infrastructure data to a third-party service, so it is starting with small, controlled tests.

### Is Mythos available to the public?
No. Anthropic restricted it to vetted organisations under Project Glasswing because of its ability to find and exploit software vulnerabilities, and expanded to about 150 more organisations in June.

### Has Anthropic or CERT-In confirmed this?
We did not find an official statement. The reports rest on unnamed senior officials. The Indian Express says Anthropic did not respond to a request for comment.

### CERT-In Mythos kya hai?
CERT-In bharat ki national cyber security agency hai. IT Ministry ke officials ke mutabik use Anthropic ke Mythos model ka access Amazon Bedrock ke through mila hai. Woh abhi chhote, controlled tests hi kar rahi hai kyunki data cloud par bhejna padta hai.
