---
title: "Gemini 2.5 Pro और Flash रिटायर हो रहे हैं: 1 दिसंबर से पहले Migration Checklist"
description: "Google gemini-2.5-pro और gemini-2.5-flash को रिटायर कर रहा है। 1 दिसंबर 2026 से calls नए models पर जाएँगी। क्या बदलेगा, खर्च कितना होगा और migrate कैसे करें।"
seo_title: "Gemini 2.5 Pro और Flash बंद: Migration Checklist हिंदी में"
seo_description: "Google gemini-2.5-pro और gemini-2.5-flash को रिटायर कर रहा है। 1 दिसंबर 2026 से calls नए models पर जाएँगी। क्या बदलेगा, खर्च कितना होगा और migrate कैसे करें।"
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-XDVa7AHLSGA"
---

# Gemini 2.5 Pro और Flash रिटायर हो रहे हैं: 1 दिसंबर से पहले Migration Checklist

English version: Read this article in English

Google ने Gemini API में gemini-2.5-pro और gemini-2.5-flash को deprecate कर दिया है। 1 दिसंबर 2026 से gemini-2.5-pro की requests अपने-आप gemini-3.8-flash पर जाएँगी, और gemini-2.5-flash की requests gemini-3.5-flash-lite पर, और billing नए model की दरों पर होगी। आपका app “model not found” error से नहीं टूटेगा, लेकिन code बदले बिना ही उसके जवाब, speed और bill बदल सकते हैं। उससे पहले क्या जाँचें, यहाँ पढ़ें।

Google के Gemini API changelog की 2 नवंबर 2026 की entry और deprecations page के अनुसार:

Google की प्रकाशित paid-tier कीमतों (standard, प्रति million tokens) के अनुसार:

ज़्यादातर 2.5 Pro users के लिए reroute हुई calls प्रति token सस्ती पड़ेंगी, कम से कम 2026 के अंत तक। Flash users के लिए list price वही है। बड़ा खतरा quality और व्यवहार का है: Flash या Flash-Lite model उस model की हूबहू copy नहीं है जिसे आपने test किया था।

अगर आप 2.5 Pro को कठिन reasoning या coding के लिए इस्तेमाल करते थे, तो gemini-3.8-flash से शुरू करें, जिसे Google लंबे engineering कामों और agents के लिए अपना सबसे समझदार Flash model बताता है। अगर 2.5 Flash ज़्यादा मात्रा वाले chat, tagging या translation के लिए था, तो पहले gemini-3.5-flash-lite test करें। Quality गिरे तो ship करने से पहले उससे ऊपर वाला model आज़माएँ।

हमारी राय: auto-routing आपको outage से बचाता है, surprises से नहीं। अपने models pin करें, इसी महीने test करें, ताकि switch आपके हाथ में रहे, Google के calendar के नहीं।

नहीं। Google के अनुसार requests अपने-आप gemini-3.8-flash पर जाएँगी और उसकी दरों पर bill होंगी, यानी calls चलती रहेंगी पर जवाब बदल सकते हैं।

नहीं। Google की घोषणा सिर्फ़ gemini-2.5-pro और gemini-2.5-flash पर लागू है।

मौजूदा list prices पर gemini-3.8-flash प्रति token gemini-2.5-pro से सस्ता है, पर 1 जनवरी 2027 को इसकी कीमत दोगुनी हो जाएगी। gemini-3.5-flash-lite की list price gemini-2.5-flash जितनी ही है।

नहीं। Google के अनुसार यह अब AI Studio में चुनने के लिए उपलब्ध नहीं है।

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### क्या 1 दिसंबर 2026 को मेरा gemini-2.5-pro code बंद हो जाएगा?
नहीं। Google के अनुसार requests अपने-आप gemini-3.8-flash पर जाएँगी और उसकी दरों पर bill होंगी, यानी calls चलती रहेंगी पर जवाब बदल सकते हैं।

### क्या gemini-2.5-flash-lite भी deprecated है?
नहीं। Google की घोषणा सिर्फ़ gemini-2.5-pro और gemini-2.5-flash पर लागू है।

### क्या नए models ज़्यादा महँगे होंगे?
मौजूदा list prices पर gemini-3.8-flash प्रति token gemini-2.5-pro से सस्ता है, पर 1 जनवरी 2027 को इसकी कीमत दोगुनी हो जाएगी। gemini-3.5-flash-lite की list price gemini-2.5-flash जितनी ही है।

### क्या मैं अब भी Google AI Studio में gemini-2.5-pro चुन सकता हूँ?
नहीं। Google के अनुसार यह अब AI Studio में चुनने के लिए उपलब्ध नहीं है।

## Sources

- https://ai.google.dev/gemini-api/docs/changelog
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/pricing
- https://neuralbrew.ai/en/articles/2026/11/google-gemini-2-5-pro-flash-deprecation-reroute/
- https://omniakey.com/blog/gemini-2-5-pro-deprecated-migration-guide
