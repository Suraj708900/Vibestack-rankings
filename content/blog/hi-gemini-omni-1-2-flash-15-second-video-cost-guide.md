title: Gemini Omni 1.2 Flash: 15 सेकंड के वीडियो क्लिप, उनकी लागत और ड्राफ़्ट-फिर-अपस्केल वर्कफ़्लो
keyword: gemini omni 1.2 flash
secondary: gemini omni 1.2 flash कीमत, 15 सेकंड ai वीडियो
intent: informational
cluster: AI video
pillar: /blog/ai-video-generation-api-pricing.html
description: Gemini Omni 1.2 Flash 720p पर $0.07 प्रति सेकंड में 3-15 सेकंड के क्लिप बनाता है, 1.1 से 30% सस्ता। हर क्लिप की लागत, वर्कफ़्लो और कहाँ आज़माएँ।
category: video
cover: us-u4bvBOOpZB4
cover_alt: मॉनिटर पर खुला वीडियो एडिटिंग सॉफ़्टवेयर, जो Gemini Omni 1.2 Flash से बने 15 सेकंड के क्लिप एडिट करने को दर्शाता है
cover_credit: Photo by Sanjeev Nagaraj on Unsplash
cover_source: https://unsplash.com/photos/video-editing-software-on-monitor-u4bvBOOpZB4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Gemini Omni 1.2 Flash: 15 सेकंड वीडियो की लागत और वर्कफ़्लो
seo_description: Gemini Omni 1.2 Flash 720p पर $0.07 प्रति सेकंड में 3-15 सेकंड के क्लिप बनाता है, 1.1 से 30% सस्ता। हर क्लिप की लागत, वर्कफ़्लो और कहाँ आज़माएँ।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/gemini-omni-1-2-flash-15-second-video-cost-guide.html)*

**Google DeepMind ने 5 नवंबर 2026 को Gemini Omni 1.2 Flash जारी किया और इसे Gemini API और Google Cloud पर generally available किया। यह 3 से 15 सेकंड तक के क्लिप एक-एक सेकंड के स्टेप में बनाता और एडिट करता है, जबकि Omni 1.1 में सीमा 10 सेकंड थी, और Google ने कीमत 30% घटाकर 720p वीडियो के लिए $0.07 प्रति सेकंड कर दी।** यह गाइड बताती है कि एक क्लिप कितने का पड़ता है, खर्च कम रखने का Google का सुझाया वर्कफ़्लो क्या है, और इसे कहाँ आज़माएँ।

## Omni 1.1 से क्या बदला

- **लंबे क्लिप:** नेटिव 15 सेकंड जनरेशन और एडिटिंग, अवधि 3 से 15 सेकंड तक तय कर सकते हैं।
- **मल्टी-टर्न एडिटिंग:** प्रोडक्ट, बैकग्राउंड, रोशनी या aspect ratio अगले टर्न में बदलें, शुरू से बनाने की ज़रूरत नहीं।
- **बेहतर रेफ़रेंस:** कैरेक्टर, प्रोडक्ट या स्टाइल इमेज को तीन सेकंड तक के मोशन क्लिप और ऑडियो संकेतों के साथ मिलाएँ।
- **आवाज़ और कैमरा:** ज़्यादा स्वाभाविक संवाद और लिप-सिंक, और लंबे कैमरा मूव में कम अनचाहे jump cuts।

Google के अनुसार आउटपुट में न दिखने वाला SynthID वॉटरमार्क होता है, और बिज़नेस के लिए Provisioned Throughput उपलब्ध है। Google यह भी मानता है कि तेज़ खेल एक्शन, स्क्रिप्ट में तेज़ बदलाव और जटिल physics पर अभी काम चल रहा है।

## एक क्लिप की लागत

![Gemini Omni 1.2 Flash 720p क्लिप की लागत: 5 सेकंड $0.35, 10 सेकंड $0.70, 15 सेकंड $1.05](/img/blog/gemini-omni-1-2-cost-bars.svg)
*Google की $0.07 प्रति सेकंड 720p कीमत पर हमारा हिसाब। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

720p पर $0.07 प्रति सेकंड के हिसाब से 5 सेकंड का क्लिप $0.35, 10 सेकंड $0.70 और पूरे 15 सेकंड $1.05 का पड़ता है। दस 15-सेकंड के ऐड वेरिएंट अपस्केल से पहले लगभग $10.50 के होंगे। कैंपेन का बजट बनाने से पहले 360p, 1080p और 4K की दरें Gemini API pricing पेज पर देखें।

## ड्राफ़्ट-एडिट-अपस्केल वर्कफ़्लो

![वर्कफ़्लो: 360p या 720p पर ड्राफ़्ट, follow-up एडिट से सुधार, फिर सबसे अच्छे टेक को 1080p या 4K पर अपस्केल](/img/blog/gemini-omni-1-2-workflow.svg)
*Google की घोषणा में बताया गया खर्च बचाने वाला वर्कफ़्लो। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

Google की अपनी सलाह है कि 360p या 720p पर तेज़ी से ड्राफ़्ट बनाएँ, पूरा क्लिप दोबारा बनाने की बजाय follow-up एडिट से एक डिटेल ठीक करें, और सिर्फ़ सबसे अच्छे टेक को 1080p या 4K पर अपस्केल करें। व्यवहार में:

1. शॉट लिस्ट लिखें और 16:9 या 9:16 चुनें।
2. फ़्रेमिंग और मोशन जाँचने के लिए छोटा 720p ड्राफ़्ट बनाएँ।
3. छोटे सुधारों के लिए follow-up टर्न इस्तेमाल करें।
4. लुक सही होने पर ही पूरी लंबाई का क्लिप बनाएँ, फिर अपस्केल करें।

डेवलपर के लिए Google Cloud docs में मॉडल ID `gemini-omni-1.2-flash` global region में, हर प्रॉम्प्ट में 10 इमेज और 3 वीडियो तक, और first/last-frame व extension आउटपुट 3 से 10 सेकंड के बताए गए हैं।

## कहाँ इस्तेमाल करें

[Google AI Studio](/t/google-ai-studio.html) या Google Cloud console में प्रोटोटाइप बना सकते हैं। गैर-डेवलपर के लिए Google ने सीन डायरेक्शन के लिए [Flow](/t/google-flow.html), Google Vids (Google अकाउंट या Workspace के साथ 15 सेकंड के क्लिप बिना अतिरिक्त कीमत), Gemini ऐप (Google AI Ultra सब्सक्राइबर के लिए रोल आउट) और Google Ads बताए हैं। The Verge भी 15 सेकंड की लंबाई और कीमत में कटौती की पुष्टि करता है।

तुलना के लिए हमारी [AI वीडियो API कीमत गाइड](/blog/ai-video-generation-api-pricing.html), [सबसे अच्छे AI वीडियो जनरेटर](/blog/best-ai-video-generators.html) और [Kling 4.0 Flash](/blog/kling-4-0-flash-open-to-everyone-guide.html) देखें।

## स्रोत

- [Gemini Omni 1.2 Flash: fast and cost-effective with longer clips, Google (5 Nov 2026)](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- [Google's Gemini Omni 1.2 Flash can generate clips up to 15 seconds long, The Verge (5 Nov 2026)](https://www.theverge.com/tech/1027845/googles-gemini-omni-1-2-flash-can-generate-clips-up-to-15-seconds-long)
- [Gemini Omni 1.2 Flash, Google Cloud documentation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash)

## FAQ

### Gemini Omni 1.2 Flash के वीडियो कितने लंबे हो सकते हैं?
3 से 15 सेकंड तक, एक-एक सेकंड के स्टेप में। Omni 1.1 में अधिकतम 10 सेकंड था।

### Gemini Omni 1.2 Flash की कीमत क्या है?
Google 720p के लिए $0.07 प्रति सेकंड बताता है, जो Omni 1.1 से 30% कम है, यानी 15 सेकंड का क्लिप लगभग $1.05।

### क्या वीडियो पर वॉटरमार्क होता है?
हाँ। Google के अनुसार आउटपुट में न दिखने वाला SynthID वॉटरमार्क होता है।

### क्या बिना कोडिंग के इस्तेमाल कर सकते हैं?
हाँ, Flow, Google Vids, AI Ultra सब्सक्राइबर के लिए Gemini ऐप और Google Ads के ज़रिए।
