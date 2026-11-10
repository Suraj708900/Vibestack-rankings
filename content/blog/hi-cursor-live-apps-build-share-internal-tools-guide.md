title: Cursor Live Apps: क्लाउड एजेंट से इंटरनल टूल कैसे बनाएँ, जाँचें और शेयर करें
keyword: cursor live apps
secondary: cursor build live apps, cursor cloud agent apps, cursor ऐप होस्टिंग
intent: informational
cluster: AI app builders
pillar: /blog/how-to-deploy-a-vibe-coded-app.html
description: Cursor के क्लाउड एजेंट अब Postgres और SSO के साथ वेब ऐप बनाकर होस्ट और शेयर करते हैं। प्रॉम्प्ट कैसे दें, पब्लिश से पहले चार जाँचें, शेयरिंग और प्लान की कीमत।
category: app-builders
cover: us-_rAKDw1Fd54
cover_alt: बिज़नेस चार्ट दिखाते लैपटॉप और फ़ोन, जैसे Cursor Live Apps से बना इंटरनल डैशबोर्ड
cover_credit: Photo by Neil Fernandez on Unsplash
cover_source: https://unsplash.com/photos/laptop-and-phone-displaying-financial-data-_rAKDw1Fd54?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Cursor Live Apps: इंटरनल टूल बनाएँ और शेयर करें
seo_description: Cursor के क्लाउड एजेंट अब Postgres और SSO के साथ वेब ऐप बनाकर होस्ट और शेयर करते हैं। प्रॉम्प्ट कैसे दें, पब्लिश से पहले चार जाँचें, शेयरिंग और प्लान की कीमत।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/cursor-live-apps-build-share-internal-tools-guide.html)*

**Cursor के 5 नवंबर 2026 के changelog में Live Apps जुड़ा: अब क्लाउड एजेंट वेब ऐप बना सकता है, ज़रूरत हो तो Postgres डेटाबेस बनाता है, ऐप को Cursor साइन-इन के पीछे रखता है और आपके चुने URL पर होस्ट करता है।** यहाँ एक इंटरनल टूल बनाने का तरीका, लाइव होने से पहले की जाँचें और जो अभी साफ़ नहीं है, वह है।

## कौन इस्तेमाल कर सकता है

Live Apps उन सभी पेड Cursor प्लान पर चलता है जिनमें क्लाउड एजेंट हैं; लोकल एजेंट से यह नहीं चलता। TechRepublic के अनुसार व्यक्तिगत यूज़र के लिए कम से कम $30 महीने का Premium प्लान चाहिए, $8 वाला Plus नहीं।

## पहला ऐप बनाएँ

1. क्लाउड एजेंट शुरू करें और साफ़ कहें कि आपको ऐप चाहिए। Cursor docs का उदाहरण: "Build an internal app where my team can submit bug reports and track their status."
2. शुरू से बनाएँ (Cursor Origin पर नई repository बनती है) या मौजूदा GitHub repository के लिए "Deploy this repo as an app" कहें।
3. अगर ऐप को डेटा वेयरहाउस जैसे सिस्टम से जुड़ना है, तो Cursor secrets माँगता है। docs के अनुसार एजेंट उनकी वैल्यू नहीं देखता।
4. ट्रे में प्रीव्यू देखें, फिर पब्लिश करें और URL चुनें।

![Cursor Live Apps का फ़्लो: क्लाउड एजेंट प्रॉम्प्ट से पब्लिश और शेयर किए गए ऐप तक](/img/blog/cursor-live-apps-flow.svg)
*Cursor changelog और docs के आधार पर, प्रॉम्प्ट से लाइव लिंक तक। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

## पब्लिश से पहले क्या जाँचा जाता है

चार जाँचें हमेशा चलती हैं, AI रिव्यू बंद हो तब भी: ऐप फ़ाइलों में लिखे secrets रोकना, private key जैसी credential फ़ाइलें रोकना, `.env` फ़ाइलें कभी पब्लिश न करना, और source maps कभी पब्लिश न करना। इसके बाद AI सिक्योरिटी रिव्यू फ़ाइलें पढ़कर गंभीर समस्याएँ रोकता है। कुछ फ़ेल हो तो एजेंट सुधार बताता है, और दोबारा पब्लिश करने तक कुछ लाइव नहीं होता।

टीम एडमिन अपने रिव्यू नियम जोड़ सकते हैं (बिल्ट-इन जाँचें हटा नहीं सकते) और कोई भी ऐप unpublish कर सकते हैं।

## कौन खोल सकता है, चुनें

![Cursor Live Apps शेयरिंग विकल्पों की तालिका: बुलाए गए लोग, टीम, पब्लिक लिंक और API key](/img/blog/cursor-live-apps-sharing.svg)
*Cursor Apps docs से शेयरिंग विकल्प। इलस्ट्रेशन, स्क्रीनशॉट नहीं।*

बुलाए गए लोगों और टीम वाले ऐप Cursor साइन-इन के पीछे रहते हैं। पब्लिक लिंक कोई भी खोल सकता है, पर Teams और Enterprise पर यह तब तक बंद रहता है जब तक एडमिन चालू न करे। स्क्रिप्ट और CI जॉब `x-cursor-app-token` हेडर में Cursor API key भेजकर प्राइवेट ऐप खोल सकते हैं।

## सबके साथ शेयर करने से पहले

TechRepublic बताता है कि Cursor ने यह नहीं कहा कि उसकी जाँचें authorization गड़बड़ियाँ पकड़ती हैं या नहीं, जैसे एक यूज़र को दूसरे के रिकॉर्ड दिखना। अलग रोल वाले दो अकाउंट से टेस्ट करें, पहला ऐप इंटरनल रखें और हमारी [vibe coding सिक्योरिटी चेकलिस्ट](/blog/vibe-coding-security-checklist.html) देखें। Cursor के बाहर होस्टिंग के लिए [vibe-coded ऐप डिप्लॉय करने का तरीका](/blog/how-to-deploy-a-vibe-coded-app.html), [Cursor वॉइस चैट गाइड](/blog/cursor-voice-chat-agents-guide.html) और [Cursor टूल पेज](/t/cursor.html) देखें।

## स्रोत

- [Build Live Apps in Cursor, Cursor changelog (5 Nov 2026)](https://cursor.com/changelog/build-live-apps)
- [Apps, Cursor docs](https://cursor.com/docs/cloud-agent/apps)
- [Cursor Can Now Build and Deploy Web Apps From Prompts, TechRepublic (6 Nov 2026)](https://www.techrepublic.com/article/news-cursor-build-live-apps-features-pricing-security/)

## FAQ

### क्या Cursor Live Apps लोकल एजेंट से चलता है?
नहीं, क्लाउड एजेंट ज़रूरी है।

### कौन-से प्लान में Live Apps है?
क्लाउड एजेंट वाले सभी पेड प्लान। TechRepublic के अनुसार व्यक्तिगत यूज़र के लिए यह $30 के Premium से शुरू होता है।

### क्या ऐप पब्लिक कर सकते हैं?
व्यक्तिगत प्लान पर हाँ। Teams और Enterprise पर एडमिन के चालू करने तक पब्लिक शेयरिंग बंद रहती है।

### क्या एजेंट मेरे secrets देखता है?
नहीं, docs के अनुसार एजेंट secret वैल्यू नहीं देखता।
