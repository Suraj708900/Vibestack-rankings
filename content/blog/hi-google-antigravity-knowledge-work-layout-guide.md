title: Google Antigravity का Knowledge Work लेआउट: क्या बदलता है और गैर-डेवलपर के लिए सेटअप कैसे करें
keyword: google antigravity knowledge work
secondary: antigravity इंटरफ़ेस लेआउट, गैर डेवलपर के लिए antigravity
intent: informational
cluster: AI coding agents
pillar: /blog/what-is-a-coding-agent.html
description: Google Antigravity में अब Knowledge Work लेआउट है जो Git, टर्मिनल और diffs छिपाता है। कैसे बदलें, बैकग्राउंड में क्या चलता रहता है और सेटअप चेकलिस्ट।
category: coding-agents
cover: us-ZT5v0puBjZI
cover_alt: मीटिंग में लैपटॉप पर काम करते चार सहकर्मी, जो रिसर्च और दस्तावेज़ों के लिए Google Antigravity के Knowledge Work लेआउट को दर्शाते हैं
cover_credit: Photo by Mapbox on Unsplash
cover_source: https://unsplash.com/photos/four-people-all-on-laptops-two-men-and-two-women-listen-to-person-talking-in-a-board-meeting-ZT5v0puBjZI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Antigravity Knowledge Work लेआउट: टीम के लिए सेटअप गाइड
seo_description: Google Antigravity का Knowledge Work लेआउट Git, टर्मिनल और कोड diffs छिपाता है, पर एजेंट वही है। कैसे बदलें, क्या बदलता है और सुरक्षित सेटअप चेकलिस्ट।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/google-antigravity-knowledge-work-layout-guide.html)*

**9 नवंबर 2026 को Google ने Google Antigravity ऐप में Knowledge Work इंटरफ़ेस लेआउट जोड़ा। एजेंट वही Antigravity है, वही मॉडल, फ़ाइलें, प्लगइन, skills और MCP सर्वर, लेकिन स्क्रीन से Git worktrees, टर्मिनल पैन और लाइन-दर-लाइन कोड diffs हट जाते हैं।** Google के अनुसार सेल्स, फ़ाइनेंस, लीगल, डिज़ाइन और दूसरी टीमों के दसियों हज़ार Googlers हर हफ़्ते Antigravity इस्तेमाल करते हैं। अगर आप चाहते हैं कि कोड न लिखने वाला साथी इसे रिसर्च, दस्तावेज़ या डेटा के काम के लिए चलाए, तो जानिए क्या बदलता है और पहले क्या जाँचें।

## लेआउट कैसे बदलें

Settings > General > Interface Layout खोलें (macOS पर `Cmd+,`, Windows और Linux पर `Ctrl+,`) और Knowledge Work या Software Engineering चुनें। मौजूदा यूज़र के लिए Software Engineering ही डिफ़ॉल्ट रहता है। Google कहता है कि बदलाव खुली और नई बातचीत पर तुरंत लागू होता है, रीस्टार्ट की ज़रूरत नहीं। नए यूज़र को अब रोल चुनने वाली ऑनबोर्डिंग स्क्रीन दिखती है, जिसमें Software Engineering, Knowledge Work, Data & Analytics, Science और Design हैं; इससे शुरुआती लेआउट, स्टार्टर प्रॉम्प्ट और सुझाए गए प्लगइन तय होते हैं।

![Google Antigravity में Software Engineering और Knowledge Work लेआउट की तुलना](/img/blog/antigravity-layouts-compared.svg)
*Google और 9to5Google के बताए अंतरों का सार। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

## Knowledge Work लेआउट में क्या बदलता है

- **प्रोजेक्ट:** फ़ोल्डर वाले प्रोजेक्ट और "No Project" चैट, बिना worktree प्रॉम्प्ट के। Git ब्रांच पिकर और Open in IDE बटन छिप जाते हैं, और forks उसी फ़ोल्डर में रहते हैं।
- **बातचीत:** tool-call ग्रुप, inline diffs और subagent कार्ड की जगह एक लाइव प्रोग्रेस लाइन दिखती है, और permission प्रॉम्प्ट आसान भाषा में सार देते हैं।
- **साइड पैनल:** आउटपुट आने तक छिपा रहता है, Review और Terminal हट जाते हैं, Files का नाम Folders हो जाता है और फ़ोकस Documents, Artifacts, Links, Uploads और Background Tasks पर रहता है।
- **Settings:** Installed टैब में सिर्फ़ Plugins दिखते हैं, जबकि डेवलपर कंट्रोल और विस्तृत permission नियम Advanced Settings में चले जाते हैं।

## सौंपने से पहले यह ज़रूर जाँचें

Installed टैब में सिर्फ़ Plugins दिखने का मतलब यह नहीं कि बाकी बंद है। Google के अनुसार कॉन्फ़िगर की गई skills, rules, custom agents और MCP सर्वर बैकग्राउंड में चलते रहते हैं। यह काम का है, पर इसका मतलब यह भी है कि गैर-डेवलपर को शायद पता न चले कि कोई MCP सर्वर शेयर्ड ड्राइव या टिकट सिस्टम तक पहुँच सकता है। किसी साथी का लेआउट बदलने से पहले:

![गैर-डेवलपर को Antigravity का Knowledge Work लेआउट देने से पहले की चेकलिस्ट](/img/blog/antigravity-handover-checklist.svg)
*Google जो सक्रिय बताता है उसके आधार पर हमारी सुझाई चेकलिस्ट। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

1. Software Engineering लेआउट में MCP सर्वर, skills और rules देखें, और जिनकी उस व्यक्ति को ज़रूरत नहीं उन्हें हटाएँ।
2. Advanced Settings में permission नियम देखें, क्योंकि आसान भाषा वाले प्रॉम्प्ट भी असली काम मंज़ूर करते हैं।
3. उन्हें ऐसे फ़ोल्डर वाले प्रोजेक्ट से शुरू कराएँ जिसमें सिर्फ़ वही फ़ाइलें हों जिन पर उन्हें काम करना है।
4. उन्हें Background Tasks लिस्ट दिखाएँ ताकि लंबे चलने वाले काम दिखें।

एजेंट चुन रहे हैं तो हमारी [Claude Code बनाम Antigravity तुलना](/blog/claude-code-vs-antigravity.html), [कोडिंग एजेंट क्या है](/blog/what-is-a-coding-agent.html) वाला लेख और [Google के Agent Compute Engine](/blog/google-agent-compute-engine-gemini-api-cli.html) पर रिपोर्ट पढ़ें।

## स्रोत

- [Google Antigravity for Knowledge Work, Google Antigravity blog (9 Nov 2026)](https://antigravity.google/blog/antigravity-for-knowledge-work)
- [Google Antigravity adds Knowledge Work interface, 9to5Google (9 Nov 2026)](https://9to5google.com/2026/11/09/google-antigravity-knowledge-work/)

## FAQ

### क्या Knowledge Work लेआउट अलग एजेंट है?
नहीं। Google के अनुसार दोनों लेआउट वही Antigravity एजेंट चलाते हैं, जिसके पास मॉडल, लोकल फ़ाइलें, प्लगइन, skills, rules, custom agents और MCP सर्वर की पूरी पहुँच है।

### क्या लेआउट बदलने के लिए Antigravity रीस्टार्ट करना पड़ता है?
नहीं। Google कहता है कि बदलाव खुली और नई बातचीत पर तुरंत लागू होता है।

### क्या Knowledge Work में MCP सर्वर बंद हो जाते हैं?
नहीं। वे Installed टैब से छिपते हैं, पर skills, rules और custom agents के साथ बैकग्राउंड में चलते रहते हैं।

### मौजूदा यूज़र को कौन-सा लेआउट मिलता है?
मौजूदा यूज़र के लिए Software Engineering ही डिफ़ॉल्ट रहता है।
