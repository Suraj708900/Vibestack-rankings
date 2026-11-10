title: Deep Agents Async Subagents: बैकग्राउंड में वर्कर चलते रहें और एजेंट जवाब देता रहे
keyword: deep agents async subagents
secondary: langchain async subagents, start_async_task, deepagents AsyncSubAgent
intent: informational
cluster: Agent frameworks
pillar: /blog/how-to-build-an-ai-agent.html
description: LangChain Deep Agents में अब async subagents हैं। पाँच टास्क टूल, interrupt बनाम enqueue, नतीजे कैसे लौटते हैं, और self-hosted व Managed सेटअप।
category: agent-frameworks
cover: us-wdnpaTNwOEQ
cover_alt: कागज़ पर बना workflow डायग्राम और लक्ष्य, जैसे बैकग्राउंड subagents वाले orchestrator की योजना
cover_credit: Photo by Kelly Sikkema on Unsplash
cover_source: https://unsplash.com/photos/workflow-diagram-product-brief-and-user-goals-are-shown-wdnpaTNwOEQ?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Deep Agents Async Subagents: टूल और सेटअप
seo_description: LangChain Deep Agents में अब async subagents हैं। पाँच टास्क टूल, interrupt बनाम enqueue, नतीजे कैसे लौटते हैं, और self-hosted व Managed सेटअप।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/langchain-deep-agents-async-subagents-guide.html)*

**LangChain ने 5 नवंबर 2026 को Deep Agents में async subagents जोड़े। Supervisor लंबे काम बैकग्राउंड वर्कर को देता है और यूज़र से बात करने के लिए खाली रहता है; काम पूरा होने पर नतीजे लौटते हैं।** यह Python और JavaScript वाले Deep Agents और Managed Deep Agents में उपलब्ध है।

## Async क्यों

सामान्य ReAct लूप में हर लंबी टूल कॉल लूप रोक देती है और बाकी टास्क पीछे कतार में लगते हैं। LangChain, async subagent की तुलना `asyncio.create_task` से शुरू किए टास्क या बिना await किए Promise से करता है: कॉल तुरंत लौटती है और नतीजा बाद में आता है। लंबे, समानांतर या बीच में दिशा बदलने वाले काम के लिए इसे इस्तेमाल करें; जब supervisor को इंतज़ार करना हो, सामान्य subagents रखें।

![Supervisor बैकग्राउंड में researcher और coder subagents शुरू करता है और यूज़र से बात करता रहता है](/img/blog/deep-agents-async-flow.svg)
*LangChain के ब्लॉग और docs के आधार पर। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

## पाँच टूल

- `start_async_task` अपने थ्रेड पर subagent शुरू करता है और तुरंत task ID लौटाता है।
- `check_async_task` स्टेटस और, काम पूरा होने पर, नतीजा देता है।
- `update_async_task` चलते टास्क को नए निर्देश भेजता है।
- `cancel_async_task` उसे रोकता है।
- `list_async_tasks` हर टास्क और उसका लाइव स्टेटस दिखाता है।

Task IDs एक अलग `async_tasks` state channel में रहते हैं, इसलिए supervisor के मैसेज हिस्ट्री छोटा करने पर भी बचे रहते हैं।

## Interrupt या enqueue

![Deep Agents में interrupt और enqueue update strategy की तुलना की तालिका](/img/blog/deep-agents-update-strategy.svg)
*LangChain async subagents docs से। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

`update_strategy` डिफ़ॉल्ट में "interrupt" है, जो नए निर्देश के साथ subagent दोबारा शुरू करता है, जैसे "use Postgres instead"। "enqueue" मौजूदा रन ख़त्म होने तक रुकता है, जैसे "run the tests when you're done"। इसके लिए `deepagents>=0.7.30` चाहिए और यह beta में है।

## नतीजे कैसे लौटते हैं

Agent Protocol सर्वर पर पूरे हुए subagents, supervisor को सूचना देते हैं। एक ही deployment में supervisor idle हो तो subagent उसे जगाता है; नहीं तो अगले रन की शुरुआत में अपडेट मिलता है। जिस subagent को मंज़ूरी चाहिए वह `waiting` दिखता है, और यूज़र उसी subagent के थ्रेड पर जवाब देता है, क्योंकि supervisor यूज़र की जगह मंज़ूरी नहीं दे सकता।

## सेटअप

Self-hosted: `name`, `description` और `graph_id` के साथ `AsyncSubAgent` spec बनाएँ (रिमोट सर्वर के लिए `url` जोड़ें) और उन्हें `create_deep_agent` में दें। लोकल पर `langgraph dev --n-jobs-per-worker 10` से वर्कर बढ़ाएँ। Managed Deep Agents में subagent पर `"async": True` लिखें। अगर supervisor शुरू करते ही बार-बार check करे, तो system prompt में लिखें कि launch के बाद कंट्रोल यूज़र को लौटाए।

एजेंट डिज़ाइन पर और: [AI एजेंट कैसे बनाएँ](/blog/how-to-build-an-ai-agent.html), [बेस्ट AI एजेंट बिल्डर](/blog/best-ai-agent-builders-2026.html) और [DeepSeek Super Agent](/blog/deepseek-super-agent.html)।

## स्रोत

- [Agents Are Going Async, LangChain blog (5 Nov 2026)](https://www.langchain.com/blog/agents-are-going-async)
- [Async subagents, LangChain docs](https://docs.langchain.com/oss/python/deepagents/async-subagents)

## FAQ

### क्या यह सिर्फ़ LangSmith के लिए है?
नहीं। Async subagents, Agent Protocol लागू करने वाले किसी भी सर्वर से बात करते हैं, self-hosted भी।

### क्या चलता subagent रद्द कर सकते हैं?
हाँ, `cancel_async_task` से।

### क्या सूचनाएँ स्थिर हैं?
नहीं। Task notifications और waiting स्टेटस beta में हैं और बदल सकते हैं।

### क्या यह JavaScript में चलता है?
हाँ। LangChain के अनुसार async subagents, Python और JavaScript दोनों में उपलब्ध हैं।
