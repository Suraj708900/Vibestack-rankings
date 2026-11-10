title: बिना क्रेडिट कार्ड Google AI Studio में Google Maps ऐप बनाएँ: Demo Key की सीमाएँ और अपग्रेड का रास्ता
keyword: google maps ai studio
secondary: maps demo key, google ai studio मैप्स ऐप
intent: informational
cluster: App builders
pillar: /blog/how-to-vibe-code-an-app.html
description: मुफ़्त Maps Demo Key से, बिना क्रेडिट कार्ड, AI Studio ऐप में Google Maps Platform जोड़ें। कौन-से API शामिल हैं, रोज़ 100 कॉल की सीमा और प्रोडक्शन का रास्ता।
category: app-builders
cover: us-AJZQgfUdPz0
cover_alt: मेज़ पर रखे काग़ज़ी नक्शे का क्लोज़-अप, जो Google AI Studio में Google Maps Platform से बने लोकेशन ऐप को दर्शाता है
cover_credit: Photo by Etienne Girardet on Unsplash
cover_source: https://unsplash.com/photos/a-close-up-of-a-map-on-a-table-AJZQgfUdPz0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: AI Studio में Google Maps: मुफ़्त Demo Key, सीमाएँ और अपग्रेड
seo_description: मुफ़्त Maps Demo Key से, बिना क्रेडिट कार्ड, AI Studio ऐप में Google Maps Platform जोड़ें। कौन-से API शामिल हैं, रोज़ 100 कॉल की सीमा और प्रोडक्शन का रास्ता।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/google-ai-studio-google-maps-app-guide.html)*

**9 नवंबर 2026 से आप Google AI Studio के अंदर Google Maps Platform से चलने वाले ऐप बना सकते हैं। किसी लोकेशन ऐप का वर्णन करें, जैसे स्टोर लोकेटर या रूट प्लानर, और AI Studio आपके लिए Maps सेट कर देता है, जिसमें ऐसी Maps Demo Key भी शामिल है जिसके लिए क्रेडिट कार्ड या Google Cloud बिलिंग अकाउंट नहीं चाहिए।** असली बात सीमाओं में है। यह गाइड बताती है कि आपको कौन-सी key मिलती है, उसमें कौन-से API हैं, रोज़ का कोटा खत्म होने पर क्या होता है और कोड बदले बिना प्रोडक्शन तक कैसे पहुँचें।

## यह कैसे काम करता है

1. AI Studio में Gemini को कोई असली आइडिया दें, जैसे "पुणे में मेरी तीन बेकरी के लिए खुलने के समय के साथ स्टोर फ़ाइंडर बनाओ"।
2. AI Studio लोकेशन वाला इरादा पहचानकर Google Maps Platform चालू करता है, या तो नई Demo Key से या मौजूदा Cloud प्रोजेक्ट जोड़कर।
3. Key आपके ऐप की secrets सेटिंग में रखी जाती है, और प्रीव्यू में लाइव मैप लोड हो जाता है।

AI Studio गैलरी में ऐसे उदाहरण हैं जिन्हें आप remix कर सकते हैं: City Immersive Tour (3D flyover), Pet Grooming Route Optimizer (मोबाइल सर्विस टीम के लिए कई स्टॉप वाले रूट) और Store Locator & Near Me Finder।

## आपको कौन-सी key मिलती है

![AI Studio में Google Maps key पाने के तीन रास्ते: नए यूज़र की demo key, मौजूदा यूज़र की demo key, बिलिंग वाला Cloud प्रोजेक्ट](/img/blog/ai-studio-maps-key-paths.svg)
*Google की तुलना तालिका का सार, 9 नवंबर 2026 को अपडेट। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

- **Google Cloud में नए:** AI Studio एक मुफ़्त प्रोजेक्ट और Maps Demo Key बनाता है, जिसमें Route Optimization, Solar और Nav Connect को छोड़कर सभी Maps Platform API हैं।
- **मौजूदा Cloud यूज़र, मुफ़्त प्रोटोटाइप:** कुछ API वाली Demo Key: Maps JavaScript API (Places UI Kit सहित), फ़ोटो और रिव्यू के बिना Places API, Routes API और Compute Routes Matrix, Geocoding, Weather और Maps Experience agent tools।
- **बिलिंग वाले प्रोजेक्ट के मौजूदा यूज़र:** 100% API और सामान्य कोटा वाली standard API key।

Demo Keys पर Maps Demo Project Terms of Service लागू होती हैं।

## रोज़ 100 कॉल की सीमा

Demo Key में हर API के लिए रोज़ 100 कॉल मिलती हैं, जो हर 24 घंटे में रीसेट होती हैं। सीमा पार होने पर ऐप को `RESOURCE_EXHAUSTED` या quota error मिलता है। ऐप बनाने और क्लाइंट को डेमो दिखाने के लिए इतना काफ़ी है, पर पब्लिक लॉन्च के लिए नहीं: हर विज़िट पर रीलोड होने वाला मैप 100 कॉल जल्दी खत्म कर सकता है। अगर मौजूदा यूज़र की Demo Key `ApiTargetBlockedMapError` जैसी गलती दे, तो वह API उस key के subset में नहीं है।

![AI Studio में बने Google Maps ऐप के लिए प्रॉम्प्ट से डेमो और फिर प्रोडक्शन तक के स्टेप](/img/blog/ai-studio-maps-build-steps.svg)
*Google docs के अनुसार प्रोटोटाइप से प्रोडक्शन तक का रास्ता। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

## प्रोडक्शन में ले जाना

नए यूज़र प्रोजेक्ट से Cloud Billing अकाउंट जोड़ें; Google के अनुसार मौजूदा demo key काम करती रहती है, इसलिए कोड बदलने की ज़रूरत नहीं। मौजूदा यूज़र इसकी जगह AI Studio में बिलिंग वाला Cloud प्रोजेक्ट जोड़ते हैं। इसके बाद सामान्य Maps Platform कीमत लगती है, जिसमें हर महीने मुफ़्त इस्तेमाल शामिल है। The Tech Outlook की रिपोर्ट भी बिना कार्ड सेटअप और रोज़ कोटा रीसेट की पुष्टि करती है।

लॉन्च से पहले हमारी [vibe coding सिक्योरिटी चेकलिस्ट](/blog/vibe-coding-security-checklist.html) चलाएँ और key पर restrictions लगाएँ। बड़ी तस्वीर के लिए [vibe code से ऐप कैसे बनाएँ](/blog/how-to-vibe-code-an-app.html), [सबसे अच्छे AI ऐप बिल्डर](/blog/best-ai-app-builders.html) और [Google AI Studio टूल पेज](/t/google-ai-studio.html) देखें।

## स्रोत

- [From prompt to app: Build with Google Maps in AI Studio, Google Developers Blog (9 Nov 2026)](https://developers.googleblog.com/from-prompt-to-app-build-with-google-maps-in-ai-studio/)
- [Google Maps Platform in AI Studio, Google for Developers (updated 9 Nov 2026)](https://developers.google.com/maps/ai/ai-studio)
- [Developers can now build apps powered by the Google Maps platform in Google AI Studio, The Tech Outlook](https://www.thetechoutlook.com/new-release/software-apps/developers-can-now-build-apps-powered-by-the-google-maps-platform-in-google-ai-studio/)

## FAQ

### क्या AI Studio में Google Maps के लिए क्रेडिट कार्ड चाहिए?
नहीं। Maps Demo Key के लिए क्रेडिट कार्ड या बिलिंग अकाउंट नहीं चाहिए।

### Demo Key में कितनी मैप कॉल मिलती हैं?
हर API के लिए रोज़ 100 कॉल, जो हर 24 घंटे में रीसेट होती हैं।

### क्या अपग्रेड करने पर ऐप टूटेगा?
Google के अनुसार बिलिंग जोड़ने के बाद मौजूदा demo key काम करती रहती है, इसलिए कोड बदलने की ज़रूरत नहीं।

### Demo Key में कौन-से API नहीं हैं?
Route Optimization, Solar और Nav Connect के लिए सभी को standard key चाहिए।
