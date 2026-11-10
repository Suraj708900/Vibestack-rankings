title: Kimi Hosted Agents: अपना हार्नेस बनाए बिना लंबे एजेंट जॉब चलाएँ (kha CLI गाइड)
keyword: kimi hosted agents
secondary: kimi kha cli, moonshot hosted agents, harness as a service
intent: informational
cluster: Agent frameworks
pillar: /blog/ai-agent-hosting-options.html
description: Moonshot का Kimi Hosted Agents लंबे एजेंट जॉब मैनेज्ड सैंडबॉक्स में चलाता है। API के बजाय कब चुनें, kha CLI सेटअप, बिलिंग के हिस्से और सिर्फ़ एंटरप्राइज़ फ़ीचर।
category: agent-frameworks
cover: us-XkdQTjikmjI
cover_alt: तांबे की तारों से जुड़े सफ़ेद टावरों का एब्स्ट्रैक्ट चित्र, जो Kimi Hosted Agents के मैनेज्ड क्लाउड इंफ्रास्ट्रक्चर को दर्शाता है
cover_credit: Photo by Brecht Corbeel on Unsplash
cover_source: https://unsplash.com/photos/white-towers-with-copper-wiring-XkdQTjikmjI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Kimi Hosted Agents: kha CLI सेटअप, उपयोग और बिलिंग
seo_description: Moonshot का Kimi Hosted Agents लंबे एजेंट जॉब मैनेज्ड सैंडबॉक्स में चलाता है। API के बजाय कब चुनें, kha CLI सेटअप, बिलिंग के हिस्से और सिर्फ़ एंटरप्राइज़ फ़ीचर।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/kimi-hosted-agents-kha-cli-guide.html)*

**Moonshot AI ने 5 नवंबर 2026 को Kimi Hosted Agents औपचारिक रूप से लॉन्च किया। यह एजेंट हार्नेस, यानी सेशन, टूल चलाना, सैंडबॉक्स और रिकवरी, को क्लाउड सेवा के रूप में देता है, ताकि टीम पहले यह रनटाइम बनाए बिना लंबे या मल्टी-एजेंट जॉब चला सके।** यह कब ठीक है, पहला टास्क कैसे चलाएँ और पैसा किस चीज़ का लगता है।

## Hosted Agents या सीधा API?

Kimi के docs दोनों की तुलना करते हैं। मॉडल inference API उन टीमों के लिए है जो अपना हार्नेस और बारीक नियंत्रण चाहती हैं। Hosted Agents लंबे या asynchronous काम के लिए तैयार, कॉन्फ़िगर करने लायक सेवा है, जहाँ आप सैंडबॉक्स और सेशन स्टोरेज खुद नहीं बनाना चाहते।

![Kimi inference API और Kimi Hosted Agents की तुलना](/img/blog/kimi-hosted-agents-vs-api.svg)
*Kimi के Hosted Agents overview के आधार पर। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

## kha से पहला टास्क

Kimi kha CLI की सलाह देता है, जिसे Kimi Code, Claude Code या Codex जैसे कोडिंग असिस्टेंट से सामान्य भाषा में चलाया जा सकता है।

1. Kimi open platform अकाउंट बनाएँ और organisation management, फिर API management में API key बनाएँ।
2. macOS या Linux पर quickstart की install script चलाएँ, `~/.local/bin` को PATH में जोड़ें और `kha login` चलाकर छिपे प्रॉम्प्ट पर key पेस्ट करें।
3. एजेंट चुनें, उसका environment तैयार करें, सेशन बनाएँ, मैसेज भेजें, फिर आउटपुट फ़ाइलें डाउनलोड करें।

यही काम REST से, या बिना API key वेब कंसोल में भी हो सकता है। सेशन stateful हैं: हिस्ट्री, सैंडबॉक्स स्थिति और आउटपुट फ़ाइलें Kimi के सर्वर पर रहती हैं, जब तक आप archive करके डिलीट न करें।

## क्या मिलता है

- वेब रिट्रीवल, डेटा क्वेरी, ऑफ़िस डॉक्युमेंट और कंटेंट के लिए 140 से ज़्यादा skills और 30 से ज़्यादा plugins, साथ में आपके अपने टूल और MCP सेवाएँ।
- अलग सैंडबॉक्स, नेटवर्क एक्सेस कंट्रोल, रोके जा सकने वाले सेशन, execution रिकॉर्ड और audit export।
- आधिकारिक टेम्पलेट; Unite.AI के अनुसार 12, जिनमें आठ फ़ाइनेंस के और एक SRE incident-response उदाहरण है।

## बिलिंग और सीमाएँ

![Kimi Hosted Agents की बिलिंग के तीन हिस्से और कौन-से फ़ीचर सिर्फ़ एंटरप्राइज़ के लिए हैं](/img/blog/kimi-hosted-agents-billing.svg)
*बिलिंग के हिस्से Kimi docs से; सैंडबॉक्स दर Unite.AI के अनुसार। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

बिलिंग उपयोग के हिसाब से है, तीन हिस्सों में: मॉडल tokens, सैंडबॉक्स रनटाइम और plugin calls। Unite.AI के अनुसार सैंडबॉक्स दर ¥0.072 प्रति घंटा है; बजट से पहले Kimi का pricing पेज देखें। Kimi Inference Hook, जो हर मॉडल कॉल से पहले इनपुट और टूल नतीजों को आपके नियमों से जाँचता है, और self-hosted सैंडबॉक्स सिर्फ़ enterprise-verified यूज़र के लिए हैं। Kimi कहता है कि self-hosting प्राइवेट डिप्लॉयमेंट नहीं है, क्योंकि टूल डेटा फिर भी उसके inference इंटरफ़ेस से गुज़रता है।

मॉडल के लिए हमारी [Kimi K3.1 Pro गाइड](/blog/kimi-k3-1-pro-open-weights.html) देखें। [AI एजेंट होस्टिंग विकल्प](/blog/ai-agent-hosting-options.html), [AI एजेंट कैसे बनाएँ](/blog/how-to-build-an-ai-agent.html) या [Kimi टूल पेज](/t/kimi.html) भी देखें।

## स्रोत

- [Kimi Hosted Agents launch post, Kimi (5 Nov 2026, Chinese)](https://www.kimi.com/news/kimi-hosted-agents)
- [Hosted Agents overview, Kimi platform docs](https://platform.kimi.com/docs/hosted-agents/overview)
- [Hosted Agents quickstart, Kimi platform docs](https://platform.kimi.com/docs/hosted-agents/quickstart)
- [Kimi Formally Launches Hosted Agents, Unite.AI](https://www.unite.ai/kimi-formally-launches-hosted-agents-for-enterprise-ai-workloads/)

## FAQ

### क्या Kimi Hosted Agents मुफ़्त है?
नहीं। मॉडल tokens, सैंडबॉक्स समय और plugin calls का भुगतान होता है।

### क्या कोड लिखना ज़रूरी है?
नहीं। बेसिक सेटअप, रन और आउटपुट वेब कंसोल में हो जाते हैं; CLI और API डेवलपर्स के लिए हैं।

### क्या पूरा डेटा मेरे सर्वर पर रह सकता है?
नहीं। self-hosted सैंडबॉक्स सिर्फ़ एंटरप्राइज़ के लिए हैं, और मॉडल कॉल फिर भी Kimi से होती हैं।

### साइन अप कहाँ करें?
platform.kimi.com पर, Kimi open platform अकाउंट से।
