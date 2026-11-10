title: Tinker पर Inkling 2 Small: हर टास्क की असली लागत, टोकन खर्च और ओपन वेट से पहले क्या उम्मीद करें
keyword: inkling 2 small
secondary: inkling 2 small tinker, thinking machines inkling कीमत
intent: informational
cluster: Open models
pillar: /blog/best-ai-coding-agents.html
description: Thinking Machines का Inkling 2 Small अभी Tinker पर है, Apache 2.0 वेट की योजना है। टोकन कीमत, हर टास्क की असली लागत, भारी टोकन खर्च और सीमाएँ।
category: open-models
cover: us-fPkvU7RDmCo
cover_alt: MacBook स्क्रीन पर कोड की लाइनें, जो Thinking Machines के Tinker पर Inkling 2 Small चलाने और फ़ाइन-ट्यून करने को दर्शाती हैं
cover_credit: Photo by Caspar Camille Rubin on Unsplash
cover_source: https://unsplash.com/photos/macbook-pro-with-images-of-computer-language-codes-fPkvU7RDmCo?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Tinker पर Inkling 2 Small: हर टास्क की लागत और टोकन खर्च
seo_description: Thinking Machines का Inkling 2 Small अभी Tinker पर है, Apache 2.0 वेट की योजना है। टोकन कीमत, हर टास्क की असली लागत, भारी टोकन खर्च और सीमाएँ।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/inkling-2-small-tinker-guide.html)*

**Thinking Machines Lab ने 5 नवंबर 2026 को Inkling 2 Small पेश किया: mixture-of-experts मॉडल जिसमें कुल 594B और 17B एक्टिव पैरामीटर हैं, इमेज इनपुट और बदली जा सकने वाली effort सेटिंग के साथ। यह Tinker और Tinker Playground पर बंद वेट के साथ लॉन्च हुआ, और लैब का कहना है कि बाहरी सेफ़्टी टेस्टिंग और red-teaming के बाद पूरे वेट Apache 2.0 के तहत जारी करने का इरादा है।** सस्ती दिखने वाली टोकन कीमत के पीछे एक ज़रूरी बात छिपी है, इसलिए जानिए इसे चलाने में असल में कितना खर्च आता है और लैब खुद कौन-सी कमियाँ बताती है।

## आज इसे कहाँ इस्तेमाल करें

Tinker Playground में इससे चैट कर सकते हैं, या Tinker पर sampling और फ़ाइन-ट्यूनिंग कर सकते हैं; फ़ाइन-ट्यून किए checkpoints वेट जारी होने पर डाउनलोड हो सकेंगे। लैब की पोस्ट में "अगले हफ़्ते" लिखा था, जबकि Artificial Analysis वेट की तारीख़ को अपुष्ट बताता है, इसलिए किसी तय दिन के भरोसे self-hosted डिप्लॉयमेंट प्लान न करें। दूसरे प्लेटफ़ॉर्म "आने वाले हफ़्तों में" आने हैं।

![Inkling 2 Small की टाइमलाइन: Tinker पर लॉन्च, सेफ़्टी टेस्टिंग के बाद वेट, बाद में और प्लेटफ़ॉर्म](/img/blog/inkling-2-small-timeline.svg)
*Thinking Machines के बताए रिलीज़ चरण; लॉन्च के बाद की तारीख़ें पक्की नहीं हैं। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

## कीमत, और हर टास्क की लागत ज़्यादा अहम क्यों है

Artificial Analysis के अनुसार कीमत $0.30 प्रति मिलियन इनपुट टोकन, $1.00 प्रति मिलियन आउटपुट टोकन और $0.03 प्रति मिलियन cached इनपुट टोकन है। यह बहुत सस्ता लगता है, पर मॉडल लंबा सोचता है: हर Intelligence Index टास्क पर लगभग 150K आउटपुट टोकन, जो Inkling Small के ~37K का लगभग चार गुना और Claude Sonnet 5.5 (medium) के ~31K से कहीं ज़्यादा है।

![Artificial Analysis के अनुसार हर Intelligence Index टास्क की लागत: Inkling Small $0.20, Inkling 2 Small $1.18, Gemini 3.8 Flash high $7.77, Claude Sonnet 5.5 medium $10.02](/img/blog/inkling-2-small-cost-per-task.svg)
*Artificial Analysis के 5 नवंबर 2026 के आँकड़े। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

नतीजा है $1.18 प्रति Index टास्क: Inkling Small के $0.20 का लगभग छह गुना, पर Gemini 3.8 Flash (high) के $7.77 और Claude Sonnet 5.5 (medium) के $10.02 से काफ़ी कम, और Index स्कोर मिलता-जुलता 31। सिर्फ़ टोकन कीमत से बजट बनाएँगे तो कम आँकेंगे। अपने टास्क पर आउटपुट टोकन मापें और आसान काम के लिए कम effort आज़माएँ।

## यह किसमें अच्छा है

Artificial Analysis के अनुसार Inkling Small के मुकाबले एजेंटिक काम में बड़ा सुधार है, जैसे FrontierCode 2.0 पर 5% से 25%, और hallucination दर 61% से घटकर 27%, मुख्यतः इसलिए कि यह ज़्यादा सवालों का जवाब देने से बचता है (attempt rate 53%)। लैब लंबे autoresearch काम दिखाती है: एक डेमो में मॉडल ने खुद Tinker पर Qwen3.5-4B को time-series forecasting के लिए फ़ाइन-ट्यून किया, लगभग 4 घंटे 17 मिनट में, $500 के बजट में से $426 खर्च करके। लैब ने शुरुआती checkpoints को OpenCode पर Fledge-Alpha नाम से भी परखा।

## बताई गई सीमाएँ

Thinking Machines के अनुसार मॉडल सबसे संक्षिप्त बात करने वाला नहीं है, बहुत सारी skills वाले codebase में हमेशा सही टूल नहीं चुनता, चैट के लिए कम निखरा है, और ऑडियो नहीं लेता। इसे एजेंट और फ़ाइन-ट्यूनिंग के काम में लें, सीधे चैटबॉट की जगह नहीं।

विकल्पों के लिए [Kimi K3.1 Pro ओपन वेट](/blog/kimi-k3-1-pro-open-weights.html), [Recursive Flint लोकल कोडिंग मॉडल](/blog/recursive-flint-local-coding-model.html) और हमारी [सबसे अच्छे AI कोडिंग एजेंट](/blog/best-ai-coding-agents.html) की लिस्ट देखें।

## स्रोत

- [Introducing Inkling 2 Small, Thinking Machines Lab (5 Nov 2026)](https://thinkingmachines.ai/news/inkling-2-small/)
- [Thinking Machines Inkling 2 Small, Artificial Analysis (5 Nov 2026)](https://artificialanalysis.ai/articles/thinking-machines-releases-inkling-2-small-highest-scoring-open-weights-model-outside-of-chinia-upon-weights-release-it)

## FAQ

### क्या Inkling 2 Small के वेट खुले हैं?
अभी नहीं। यह Tinker पर बंद वेट के साथ लॉन्च हुआ; Thinking Machines बाहरी सेफ़्टी टेस्टिंग के बाद Apache 2.0 रिलीज़ की योजना बता रहा है।

### Inkling 2 Small की कीमत क्या है?
Artificial Analysis के अनुसार $0.30 इनपुट और $1.00 आउटपुट प्रति मिलियन टोकन, और $1.18 प्रति Intelligence Index टास्क।

### क्या इसे फ़ाइन-ट्यून कर सकते हैं?
हाँ, Tinker पर। वेट जारी होने पर checkpoints डाउनलोड हो सकेंगे।

### क्या यह ऑडियो सपोर्ट करता है?
नहीं। यह टेक्स्ट और इमेज लेता है।
