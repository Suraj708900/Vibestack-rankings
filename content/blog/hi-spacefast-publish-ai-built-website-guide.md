title: Automattic का Spacefast: AI से बनी वेबसाइट कैसे पब्लिश करें, प्लान और सीमाएँ
keyword: spacefast automattic
secondary: ai से बनी वेबसाइट पब्लिश, spacefast कीमत
intent: informational
cluster: Hosting
pillar: /blog/how-to-deploy-a-vibe-coded-app.html
description: Automattic का Spacefast ChatGPT, Claude या Cursor में बनी साइट और ऐप को ऑनलाइन करता है। प्लगइन और sf CLI कैसे चलते हैं, प्लान की कीमत और क्या अभी बाकी है।
category: hosting
cover: us-Px3iBXV-4TU
cover_alt: डेस्क पर ग्रे मग के पास खुला लैपटॉप, जो Spacefast से AI असिस्टेंट की बनाई वेबसाइट पब्लिश करने को दर्शाता है
cover_credit: Photo by Igor Miske on Unsplash
cover_source: https://unsplash.com/photos/turned-on-macbook-pro-beside-gray-mug-Px3iBXV-4TU?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Spacefast: AI से बनी साइट पब्लिश करें (प्लान और CLI गाइड)
seo_description: Automattic का Spacefast ChatGPT, Claude या Cursor में बनी साइट ऑनलाइन करता है। प्लगइन बनाम sf CLI, रोलबैक, अपना डोमेन, प्लान की कीमत और कमियाँ।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/spacefast-publish-ai-built-website-guide.html)*

**9 नवंबर 2026 को WordPress.com की कंपनी Automattic ने Spacefast लॉन्च किया। यह एक नई कंपनी और सर्विस है जो AI असिस्टेंट से बनाई गई वेबसाइट और छोटे ऐप को ऑनलाइन करती है। अलग ऐप-बिल्डर पर जाने की बजाय आप ChatGPT, Claude, Cursor या किसी दूसरे एजेंट में ही काम करते रहते हैं और उससे पब्लिश करने को कहते हैं।** नीचे इसके दो तरीके, प्लान और अभी क्या तैयार नहीं है, यह Automattic की घोषणा, Spacefast के docs और TechCrunch के आधार पर बताया गया है। हमने पेड अकाउंट खुद टेस्ट नहीं किया है।

## Spacefast क्या करता है

Automattic के मुताबिक Spacefast "आपके AI को शुरुआती बढ़त" देता है: एजेंट को आम सेटअप सवालों के तैयार जवाब और एक डेटाबेस मिलता है, फिर आपका काम एक प्राइवेट लिंक पर पब्लिश होता है जिस पर टीम कमेंट कर सकती है। एजेंट उन कमेंट को सुधार में बदल सकता है। यह WordPress.com के इन्फ्रास्ट्रक्चर पर चलता है। Claude, ChatGPT और Grok Bot के लिए आधिकारिक प्लगइन हैं, और दूसरे एजेंट के लिए API, CLI और MCP सर्वर। TechCrunch के अनुसार आप Git रिपॉज़िटरी से भी शुरू कर सकते हैं।

![AI चैट से प्राइवेट Spacefast लिंक, टीम कमेंट, सुधार और रोलबैक तक का फ़्लो](/img/blog/spacefast-publish-flow.svg)
*Spacefast quickstart के आधार पर, चैट से शेयर करने लायक लिंक तक प्रोजेक्ट कैसे पहुँचता है। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

## तरीका 1: चैट प्लगइन

ChatGPT में Spacefast प्लगइन की लिस्टिंग में वेबसाइट बनाने, अपडेट करने, डोमेन ढूँढने या जोड़ने, सही लोगों से शेयर करने और डिप्लॉयमेंट ठीक या रीस्टोर करने की skills हैं। अकाउंट जोड़ें, फिर सीधे शब्दों में कहें, जैसे "मेरी ट्यूशन क्लास के लिए एक पेज की साइट बनाओ और Spacefast पर पब्लिश करो"। टर्मिनल न चलाने वालों के लिए यह आसान रास्ता है।

## तरीका 2: sf कमांड लाइन

जिन डेवलपर के पास बनी हुई फ़ाइलें हैं, वे CLI इस्तेमाल कर सकते हैं। Quickstart के अनुसार:

1. `npm install -g spacefast` से इंस्टॉल करें (Node.js 20.3 या नया)।
2. `sf login` से साइन इन करें, या बिना साइन इन के पब्लिश करें।
3. `sf publish ./dist` चलाएँ; लाइव `space.fast` URL और वर्ज़न URL मिलेगा।
4. `.spacefast/space.json` को commit करें ताकि अगला publish उसी Space को अपडेट करे।
5. वापस जाने के लिए `sf versions ls` और `sf rollback v1`, अपने डोमेन के लिए `sf domains add example.com --role primary`।

बिना क्लेम किया गया anonymous Space आखिरी बदलाव के बाद 33 घंटे 20 मिनट तक चलता है, अधिकतम 30 दिन, इसलिए रखना हो तो उसे क्लेम कर लें।

## प्लान और जो अभी आना बाकी है

![Spacefast प्लान की तुलना: Personal, Go $5 प्रति माह, Pro $15 प्रति सदस्य, Enterprise कस्टम](/img/blog/spacefast-plans.svg)
*कीमतें Automattic की 9 नवंबर की घोषणा से। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

Personal प्लान में हर महीने $1 का मुफ़्त इस्तेमाल, कस्टम डोमेन और बिल्ट-इन डेटाबेस है। Go $5 प्रति माह है, जिसमें अनलिमिटेड Spaces और ज़्यादा इस्तेमाल मिलता है। Pro $15 प्रति सदस्य प्रति माह है और टीम फ़ीचर जोड़ता है; docs कहते हैं कि Personal और Go में सिर्फ़ मालिक पब्लिश कर सकता है, दूसरे सदस्य के लिए Pro चाहिए। Automattic के अनुसार बिल्ट-इन ऐप ऑथेंटिकेशन, ट्रांज़ैक्शनल ईमेल और शेयर्ड टीम नॉलेज "अगले कुछ हफ़्तों में" आएँगे, इसलिए लॉगिन वाला ऐप अभी Spacefast पर प्लान न करें।

लाइव URL के दूसरे रास्तों के लिए हमारी [vibe-coded ऐप डिप्लॉय करने की गाइड](/blog/how-to-deploy-a-vibe-coded-app.html), [फ़्री होस्टिंग की तुलना](/blog/free-hosting-for-side-projects.html) और [Lovable के विकल्प](/blog/lovable-alternatives.html) देखें। ऑल-इन-वन बिल्डर चाहिए तो [Lovable](/t/lovable.html) से तुलना करें।

## स्रोत

- [Automattic launches Spacefast, PR Newswire (9 Nov 2026)](https://www.prnewswire.com/news-releases/automattic-launches-spacefast-a-new-company-that-gets-apps-and-websites-live-in-seconds-302933038.html)
- [Spacefast quickstart docs](https://spacefast.com/for-developers/)
- [Spacefast plugin for ChatGPT, OpenAI](https://openai.com/business/plugins/spacefast/)
- [Automattic debuts a platform to deploy vibe-coding apps, TechCrunch (9 Nov 2026)](https://techcrunch.com/2026/11/09/automattic-debuts-a-platform-to-deploy-vibe-coding-apps-amid-a-changing-internet/)

## FAQ

### क्या Spacefast मुफ़्त है?
शुरुआत मुफ़्त है। Automattic के अनुसार Personal प्लान में हर महीने $1 का इस्तेमाल मुफ़्त है; पेड प्लान Go ($5 प्रति माह) और Pro ($15 प्रति सदस्य प्रति माह) हैं।

### कौन-से AI टूल Spacefast के साथ चलते हैं?
Automattic ChatGPT, Claude, Grok Bot और Claude Code, Codex, Cursor जैसे कोडिंग एजेंट का नाम लेता है, जो प्लगइन, API, CLI या MCP से जुड़ते हैं।

### क्या अपना डोमेन लगा सकते हैं?
हाँ। Docs में `sf domains add` कमांड और DNS प्रोवाइडर पर बनाने वाले TXT और A रिकॉर्ड बताए गए हैं।

### क्या Spacefast यूज़र लॉगिन संभालता है?
अभी नहीं। Automattic के अनुसार बिल्ट-इन ऑथेंटिकेशन और ट्रांज़ैक्शनल ईमेल अगले कुछ हफ़्तों में आएँगे।
