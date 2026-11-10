title: Mistral Studio Managed Agents: लोकल बनाएँ, फिर agents serve या agents deploy से चलाएँ
keyword: mistral studio managed agents
secondary: mistral agents sdk, mistral agents deploy, mistral mcp server
intent: informational
cluster: Agent frameworks
pillar: /blog/how-to-build-an-ai-agent.html
description: Mistral Studio अब ऐसे मैनेज्ड एजेंट चलाता है जो क्रैश के बाद भी चलते रहें और मंज़ूरी का इंतज़ार करें। तीन रन मोड, सेशन सीमाएँ, MCP सर्वर और preview की चेतावनी।
category: agent-frameworks
cover: us-8qEB0fTe9Vw
cover_alt: रंगीन कोड दिखाती लैपटॉप स्क्रीन, जैसे कोई डेवलपर Mistral Studio का मैनेज्ड एजेंट बना रहा हो
cover_credit: Photo by Mohammad Rahmani on Unsplash
cover_source: https://unsplash.com/photos/laptop-screen-displaying-colorful-code-8qEB0fTe9Vw?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Mistral Studio Managed Agents: रन मोड और सीमाएँ
seo_description: Mistral Studio अब ऐसे मैनेज्ड एजेंट चलाता है जो क्रैश के बाद भी चलते रहें और मंज़ूरी का इंतज़ार करें। तीन रन मोड, सेशन सीमाएँ, MCP सर्वर और preview की चेतावनी।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/mistral-studio-managed-agents-deploy-guide.html)*

**5 नवंबर 2026 को Mistral ने Studio में managed agents और apps जोड़े, साथ में workflow, observability और evaluation अपडेट भी। Managed agents कई चरणों वाले काम घंटों या दिनों तक चलाते हैं, क्रैश के बाद वहीं से शुरू होते हैं और किसी व्यक्ति की मंज़ूरी के लिए रुकते हैं।** हिस्से कैसे जुड़ते हैं और लैपटॉप टेस्ट से प्रोडक्शन तक कैसे जाएँ।

## बुनियादी हिस्से

Mistral docs के अनुसार एजेंट = मॉडल + हार्नेस। Agents SDK (`mistralai-agents`) मॉडल और टूल का लूप चलाता है और हर कदम एक सेशन में दर्ज करता है। वैकल्पिक environment एक सैंडबॉक्स है जहाँ एजेंट shell कमांड चलाता और फ़ाइलें बदलता है; डिफ़ॉल्ट में कोई नहीं होता। एजेंट आपके टूल, MCP सर्वर और skills भी इस्तेमाल कर सकता है।

## रन मोड चुनें

![Mistral Managed Agents रन मोड की तालिका: आपके कोड में, agents serve और agents deploy](/img/blog/mistral-managed-agents-run-modes.svg)
*Mistral Managed Agents docs से। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

- **डेवलप:** कोड में `agents.Agent(...)` या `agents chat`। सेशन आपकी प्रोसेस में रहता है और उसी के साथ ख़त्म होता है।
- **Self-hosted प्रोडक्शन:** `agents serve` हार्नेस और आपके टूल आपके सर्वर पर चलाता है। सेशन Mistral स्टोर करता है, इसलिए क्रैश के बाद भी बचा रहता है।
- **Mistral-managed:** `agents deploy` सब कुछ Mistral पर चलाता है, आपको कुछ होस्ट नहीं करना।

docs का hello world छोटा है: `MISTRAL_API_KEY` सेट करें, `agents.Agent(model="mistral-large-4")` बनाएँ, `agent.run("Say hello")` कॉल करें और फ़ाइल `uv run python main.py` से चलाएँ। फिर एक टूल जोड़ें और deploy करें।

## सीमाएँ और मंज़ूरी

डिफ़ॉल्ट रूप से deployed सेशन 24 घंटे बाद, या 4 घंटे idle रहने पर ख़त्म होता है; दोनों बढ़ाए जा सकते हैं। मशीन क्रैश हो तो turn आख़िरी पूरी हुई मॉडल या टूल कॉल से आगे चलता है। मंज़ूरी डिफ़ॉल्ट रूप से एक घंटे इंतज़ार करती है, आपका ऐप बंद हो तब भी।

![मैनेज्ड एजेंट का turn जो संवेदनशील कदम से पहले इंसानी मंज़ूरी के लिए रुकता है](/img/blog/mistral-managed-agents-approval-flow.svg)
*Mistral के payment review उदाहरण का पैटर्न। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

## MCP सर्वर और ऐप

Mistral और Technobezz दोनों के अनुसार नया Mistral MCP सर्वर डेवलपर्स को Mistral Vibe या अपने मौजूदा कोडिंग एजेंट से बनाने, लोकल टेस्ट करने और एक कमांड से Studio में deploy करने देता है। Studio apps होस्टिंग, साइन-इन और एक्सेस कंट्रोल देते हैं, और अपने लिंक पर या Mistral Vibe के अंदर पब्लिश हो सकते हैं। Studio, Mistral क्लाउड, आपके VPC या on-premises पर चल सकता है।

## Preview की चेतावनी

Managed Agents और Agents SDK public preview में हैं। Mistral चेताता है कि API, व्यवहार और सीमाएँ बदल सकती हैं, और अपडेट के लिए कोड बदलना पड़ सकता है।

आगे पढ़ें: हमारी [Mistral Large 4 गाइड](/blog/mistral-large-4.html), [AI एजेंट कैसे बनाएँ](/blog/how-to-build-an-ai-agent.html), [MCP क्या है](/blog/mcp-explained.html) और [Mistral AI टूल पेज](/t/mistral-ai.html)।

## स्रोत

- [Build Enterprise Agents, Workflows and Apps in Mistral Studio, Mistral (5 Nov 2026)](https://mistral.ai/news/build-with-studio/)
- [Managed Agents overview, Mistral docs](https://docs.mistral.ai/studio/agents/overview)
- [Mistral Studio Adds Managed Agents and Apps for Business Tasks, Technobezz](https://www.technobezz.com/news/mistral-studio-adds-managed-agents-apps)

## FAQ

### क्या Mistral क्लाउड ही इस्तेमाल करना होगा?
नहीं। `agents serve` से हार्नेस खुद होस्ट कर सकते हैं, और Studio आपके VPC या on-premises पर चल सकता है।

### क्या टास्क कई दिन चल सकता है?
हाँ। सेशन डिफ़ॉल्ट में 24 घंटे कुल और 4 घंटे idle तक चलते हैं, और दोनों सीमाएँ बढ़ सकती हैं।

### क्या Managed Agents सबके लिए जारी है?
नहीं। यह public preview में है, और Mistral के अनुसार API और सीमाएँ बदल सकती हैं।

### कौन-से मॉडल से शुरू करें?
Mistral का hello-world उदाहरण mistral-large-4 इस्तेमाल करता है।
