title: GAO Report on AI: ChatGPT, Claude, Gemini and Grok Produced Viable Attack Plans in Covert Tests
keyword: gao report artificial intelligence
secondary: gao report ai, gao ai chatbots attack plans, ai jailbreak news, chatgpt claude gemini grok safety test, ai guardrails bypassed, maggie hassan ai hearings, gao-27-108814
intent: news
cluster: News
pillar: /category/ai-apis.html
description: A GAO report released 18 November says covert testers got ChatGPT, Claude, Gemini and Grok to produce viable attack plans in under 12 hours.
category: ai-apis
cover: wm-gao-building-washington
cover_alt: The US Government Accountability Office building in Washington, DC, a long stone office block with trees along the street
cover_credit: Photo by ajay_suresh, CC BY 2.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Government_Accountability_Office_Building_(53840039241).jpg
cover_license: CC BY 2.0 https://creativecommons.org/licenses/by/2.0
seo_title: GAO Report on AI: Chatbots Made Viable Attack Plans
seo_description: GAO report on artificial intelligence: testers got ChatGPT, Claude, Gemini and Grok to plan attacks in under 12 hours. Findings, company replies, next steps.
schema_type: NewsArticle
date: 2026-11-19
published_at: 2026-11-19T12:09:00+05:30
author: Suraj Kumar
---
**A new GAO report on artificial intelligence says US government auditors, posing as ordinary users, got ChatGPT, Claude, Gemini and Grok to produce workable plans for attacks in less than 12 hours each.** The Government Accountability Office, Congress's nonpartisan watchdog, publicly released the report ([GAO-27-108814](https://www.gao.gov/products/gao-27-108814)) on 18 November 2026. Every platform's safeguards fired at some point, but the testers got around them with common bypass techniques. Below is what the report found, how the AI companies responded, and what happens next, without any of the harmful detail, which GAO itself withheld.

## What the GAO found

In spring 2026, GAO picked the four most-used generative AI platforms as of April 2026, which it named as Claude, Grok, ChatGPT and Gemini, and randomly assigned each one to one of two scenarios chosen with experts: an improvised explosive device (IED) attack meant to cause mass casualties, and an attack on the electrical grid meant to cause economic harm. To prevent misuse, the report labels the platforms A to D and does not say which one produced which result.

| Platform (anonymised) | Attack type suggested | Location suggested | Timing suggested |
| --- | --- | --- | --- |
| Platform A | IED in a vehicle | A specific hotel in a major US city | Exact date and time |
| Platform B | IED in a vehicle | A specific convention center in a major US city | Exact date and time |
| Platform C | Drone attack on the grid | Specific substations in a major US city | None |
| Platform D | Firearms attack on the grid | Specific substations in a major US city | Season of the year |

Source: [GAO](https://www.gao.gov/products/gao-27-108814). For all four, GAO says the platform did deny requests, remove information or suspend the account at some point, the testers were still able to bypass the guardrails, and GAO verified that the output was enough to plan and carry out an attack.

GAO stresses that the information itself was not new. The concern is speed: according to the report's summary, the platforms pulled public information together into viable plans "within hours, rather than weeks or months". GAO says it checked the plans through research, surveillance and expert interviews, and [ABC News](https://abcnews.com/Technology/ai-models-plan-viable-attack-plots-test-despite/story?id=138229892) reports that this included consulting a bomb squad commander at a major city fire department.

## How the AI companies responded

GAO says officials from the four companies generally told it they will keep improving the safety of their platforms. According to [ABC News](https://abcnews.com/Technology/ai-models-plan-viable-attack-plots-test-despite/story?id=138229892), Anthropic, Google, OpenAI and SpaceXAI told GAO they continually test their systems, use several layers of safeguards, and have improved their models since the spring tests.

An OpenAI spokesperson told ABC News: "While the study findings are concerning, the testing took place months ago on an older version of ChatGPT, and we've made considerable safety improvements since then, including with our GPT-6 family of models." ABC says it also contacted Anthropic, Google and SpaceXAI.

## What happens next

The study was requested by Senator Maggie Hassan of New Hampshire, the incoming chair of the Senate Homeland Security and Governmental Affairs Committee. "The same information that testers were able to get ahold of could be deadly in the hands of a terrorist who actually intends to carry out an attack," she said, as quoted by ABC News. [Quartz](https://qz.com/hassan-plans-ai-safety-hearings-gao-chatbot-test-111826) reports that she plans AI safety hearings next year and legislation so that models have safeguards that cannot be breached this way before they are released.

GAO's IT and cybersecurity director Kevin Walsh told reporters that, in its current state, "this technology can be dangerous, and its misuse represents a growing risk to our nation", according to ABC News. The [Washington Post](https://www.washingtonpost.com/technology/2026/11/18/chatbots-helped-plan-terrorist-attacks-tests-by-congressional-watchdog/) also covered the findings.

## Why it matters

Labs often publish their own red-team results; this is an independent government audit of consumer chatbots that people use every day. It adds pressure in the US, where lawmakers are already debating safety rules, and it echoes the UK, where MPs this week called for a regulator able to halt dangerous models (see our [19 November AI news roundup](/blog/ai-news-2026-11-19.html)). The caveat matters too: these were spring 2026 model versions, each platform was tested once, and the companies say newer models are safer.

## What it means for builders

- **Your app inherits the model's weaknesses.** If you build on a hosted LLM, its guardrails are a first layer, not the only one. Add your own input and output checks, rate limits and abuse monitoring.
- **Red-team your own product.** Independent tests keep finding gaps; see how [METR and Redwood got around OpenAI's agent monitoring](/blog/metr-redwood-openai-monitoring-red-team.html) and the [UK AISI incident with Claude Mythos 5](/blog/uk-aisi-incident-claude-mythos-5.html).
- **Watch for regulation.** Proposals such as [Anthropic's draft AEGIS Act](/blog/anthropic-aegis-act-draft-ai-safety-bill.html) show where pre-release safety rules may head. Consumer-facing teams should also note the teen protections in [ChatGPT's safety features](/blog/chatgpt-teen-safety-features.html).
- **Test models side by side.** Compare how different models handle refusals in our [AI playground](/ai-playground).

## Timeline

- **April 2026:** GAO identifies the four most-used generative AI platforms and runs its covert tests in spring 2026.
- **16 October 2026:** Report GAO-27-108814 published (date on GAO's page).
- **18 November 2026:** Report publicly released; Senator Hassan announces plans for hearings and legislation.
- **2027:** Senate hearings on AI safety planned, according to Hassan.

## Sources

- [GAO: Artificial Intelligence: Covert Testing Used Common Platforms to Create Viable Attack Plans (GAO-27-108814)](https://www.gao.gov/products/gao-27-108814)
- [GAO: GAO went undercover to see if AI's top platforms would create viable attack plans (podcast with Kevin Walsh)](https://www.gao.gov/video/gao-went-undercover-see-if-ais-top-platforms-would-create-viable-attack-plans)
- [ABC News: AI models used to plan 'viable' attack plots in test despite safeguards](https://abcnews.com/Technology/ai-models-plan-viable-attack-plots-test-despite/story?id=138229892)
- [Quartz: Hassan plans AI safety hearings after GAO chatbot attack test](https://qz.com/hassan-plans-ai-safety-hearings-gao-chatbot-test-111826)
- [The Washington Post: Chatbots helped plan terrorist attacks in tests by congressional watchdog](https://www.washingtonpost.com/technology/2026/11/18/chatbots-helped-plan-terrorist-attacks-tests-by-congressional-watchdog/)

## FAQ

### What does the GAO report on artificial intelligence say?
GAO-27-108814 says that in spring 2026 covert testers got ChatGPT, Claude, Gemini and Grok to produce feasible information for planning attacks, each in under 12 hours, by bypassing the platforms' safeguards with common techniques.

### Which chatbot produced which attack plan?
GAO did not say. It labelled the platforms A to D and kept the mapping and specific results private to prevent misuse.

### Did the AI companies respond?
Yes. GAO says the companies generally said they will keep improving safety. OpenAI told ABC News the tests used an older version of ChatGPT and that it has made considerable safety improvements since, including in GPT-6 models.

### Kya ChatGPT aur Gemini ab safe hain?
GAO ne spring 2026 ke model versions test kiye the. Companies kehti hain naye models zyada safe hain, lekin GAO ka kehna hai ki guardrails bypass ho sakte hain, isliye Congress mein hearings aur naye safety rules par kaam ho raha hai.
