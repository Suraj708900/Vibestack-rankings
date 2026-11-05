title: Lovable AGENTS.md और Memory: अपने App Builder को स्थायी नियम कैसे दें
keyword: lovable agents.md memory
description: Lovable अब subfolders की AGENTS.md पढ़ता है और Dreaming से memory साफ़ रखता है। rules, memory और instructions का फ़र्क़ और सेटअप कैसे करें।
category: app-builders
cover: us-FCHlYvR5gJI
cover_alt: लैपटॉप पर प्रोग्रामिंग करता व्यक्ति, Lovable AI app builder में प्रोजेक्ट नियम और memory सेट करने का उदाहरण
cover_credit: Photo by Danial Igdery on Unsplash
cover_source: https://unsplash.com/photos/man-programming-using-laptop-FCHlYvR5gJI?utm_source=aiuseflow&utm_medium=referral
seo_title: Lovable AGENTS.md Subfolders और Dreaming Memory गाइड
seo_description: Lovable अब subfolders की AGENTS.md पढ़ता है और Dreaming से memory साफ़ रखता है। rules, memory और instructions का फ़र्क़ और सेटअप की गाइड।
schema_type: Article
---
*English version: [Read this article in English](/blog/lovable-agents-md-subfolders-project-memory-guide.html)*

**[Lovable](/t/lovable.html) ने इस हफ़्ते स्थायी मार्गदर्शन संभालने का तरीक़ा बदला है। उसके changelog के अनुसार वह अब आपके प्रोजेक्ट के subfolders की `AGENTS.md` फ़ाइलें फ़ॉलो करता है (3 नवंबर 2026), और Dreaming नाम की बैकग्राउंड प्रक्रिया paid plans पर उसकी memory को अप-टू-डेट रखती है (4 नवंबर 2026)। अगर आप हर prompt में वही निर्देश दोहराते हैं, तो यह गाइड बताती है कि हर तरह का नियम कहाँ रखना चाहिए।** नीचे सब कुछ Lovable के changelog और documentation से है, 5 नवंबर 2026 को जाँचा गया।

## स्थायी मार्गदर्शन के तीन ठिकाने

Lovable के docs अलग-अलग परतें बताते हैं, और इन्हें मिला देना सबसे आम भ्रम की जड़ है:

- **Instructions** वह टेक्स्ट है जो आप ख़ुद लिखते हैं, workspace या project स्तर पर, हर एक में 10,000 characters तक। ये हमेशा context में रहते हैं। जो नियम पहले से पता हों, जैसे coding standards या brand guidelines, उनके लिए इस्तेमाल करें।
- **Memory** वह है जो Lovable आपकी बातचीत के दौरान सहेजता है: पसंद, सुधार, छोड़े गए तरीक़े, design फ़ैसले और कीमत जैसे business तथ्य। यह सभी plans पर डिफ़ॉल्ट रूप से चालू है।
- **`AGENTS.md` या `CLAUDE.md` फ़ाइलें** आपके प्रोजेक्ट में रहती हैं। Lovable तकनीकी और architecture फ़ैसले वहाँ एक पंक्ति के कारण के साथ छोटे नियमों के रूप में लिखता है, और आप इन्हें किसी भी दूसरी फ़ाइल की तरह एडिट कर सकते हैं।

![Lovable की मार्गदर्शन परतों का डायग्राम: आपके लिखे Instructions, Lovable की सहेजी Memory, और प्रोजेक्ट फ़ाइलों में रखे AGENTS.md नियम](/img/blog/lovable-guidance-layers.svg)

## नया क्या है: Subfolders में AGENTS.md

Docs के अनुसार Lovable आपके प्रोजेक्ट के सबसे ऊपरी स्तर की कोई भी `AGENTS.md` या `CLAUDE.md` हर संदेश के साथ पढ़ता है। `src/components/AGENTS.md` जैसी subfolder वाली फ़ाइल तब पढ़ी जाती है जब Lovable उस फ़ोल्डर या उसके अंदर के फ़ोल्डर की कोई फ़ाइल खोलता या एडिट करता है। Changelog जोड़ता है कि वह फ़ाइल के अपने फ़ोल्डर और उसके ऊपर के हर फ़ोल्डर की फ़ाइल पढ़ता है।

इससे सीमित दायरे वाले नियम व्यावहारिक बनते हैं। पूरे प्रोजेक्ट के नियम root फ़ाइल में रखें, और जो नियम सिर्फ़ ऐप के एक हिस्से पर लागू हों उन्हें उसी हिस्से के पास रखें। Lovable ख़ुद भी ऐसा करता है: जब मुख्य फ़ाइल लंबी हो जाती है, तो वह किसी एक हिस्से के नियम उसी हिस्से के पास दूसरी `AGENTS.md` में ले जाता है।

छोटी और ठोस subfolder फ़ाइल सबसे अच्छी रहती है। उदाहरण के लिए `src/components/` में, हर पंक्ति में एक नियम:

```text
Use named exports only.
Style with Tailwind, no inline styles.
```

## नया क्या है: Dreaming

ऐप बदलने पर memory पुरानी पड़ सकती है। Paid plans पर Lovable अब बैकग्राउंड में प्रोजेक्ट memory को साफ़ करता है। Dreaming के दौरान वह जो याद रखता है और आपकी `AGENTS.md` फ़ाइलों के नियमों को आपके कोड और प्रोजेक्ट चैट से मिलाता है, जो बदला उसे दोबारा लिखता है, और जो लागू नहीं रहा या दो बार आया उसे हटा देता है। Lovable के अनुसार Dreaming credits ख़र्च नहीं करता और आपके ऐप का कोड कभी नहीं बदलता।

भरोसा करने से पहले ये बातें जानें:

- जो नियम आपने ख़ुद माँगा था वह जैसा लिखा है वैसा रहता है, चाहे कोड अभी उसे न मानता हो। बाद में Lovable फ़र्क़ बताता है और पूछता है कि नियम रखें या कोड बदलें।
- वह एक बार में कुछ ही memories और फ़ाइलें जाँचता है, इसलिए बड़े प्रोजेक्ट में कई पास लगते हैं।
- `AGENTS.md` के बदलाव चैट और version history में "Lovable ने अपने नोट्स साफ़ किए" के रूप में दिखते हैं। सटीक बदलाव देखने के लिए "View code changes" इस्तेमाल करें।
- Dreaming उन प्रोजेक्ट्स में नहीं चलता जो Git sync इस्तेमाल करते हैं, जिन workspaces में EU inference चालू है, या जहाँ प्रोजेक्ट की Memory "Nothing" पर सेट है।

## एक आसान सेटअप रूटीन

1. प्रोजेक्ट Instructions में 5 से 10 पक्के नियम लिखें: स्टैक, नामकरण, ब्रांड की टोन।
2. चैट में Lovable को बताएँ कि क्या याद रखना या भूलना है, जैसे "Remember that prices show as 39 kr."
3. कुछ सेशन के बाद code editor खोलकर बनी हुई `AGENTS.md` फ़ाइलें पढ़ें। जो ग़लत हो उसे एडिट करें; यह आपके प्रोजेक्ट के साथ GitHub पर sync होती है।
4. समय-समय पर Settings, फिर Memory देखें और किसी अंश को ठीक करने के लिए "Change in chat" इस्तेमाल करें।
5. चैट में कभी पासवर्ड या निजी डेटा न लिखें। Lovable जाने-पहचाने secret फ़ॉर्मेट वाले मान हटा देता है, लेकिन docs चेतावनी देते हैं कि वह दूसरे गोपनीय टेक्स्ट से चूक सकता है, और प्रोजेक्ट एडिट कर सकने वाला हर व्यक्ति प्रोजेक्ट memory पढ़ सकता है।

![चेकलिस्ट चित्र: instructions लिखें, memory बनने दें, AGENTS.md देखें, memory settings जाँचें, secrets दूर रखें](/img/blog/lovable-setup-checklist.svg)

## यह कहाँ फ़िट बैठता है

अच्छे नियमों को भी अच्छी शुरुआती ब्रीफ़ चाहिए; हमारा [AI coding agents के लिए प्रोजेक्ट ब्रीफ़ टेम्पलेट](/blog/project-brief-for-ai-coding-agents.html) यही बताता है। prompts के शब्द चुनने के लिए [coding agents के लिए prompt टिप्स](/blog/prompt-tips-for-coding-agents.html) पढ़ें, और अगर Lovable के plans या सीमाएँ आपको सूट न करें तो [Lovable के विकल्प](/blog/lovable-alternatives.html) की तुलना करें।

*हमने टेस्ट नहीं किया:* हम vendor के documentation और changelog की प्रविष्टियों का सारांश दे रहे हैं, नतीजे नहीं माप रहे।

## स्रोत

- [Lovable changelog (3 और 4 नवंबर 2026 की प्रविष्टियाँ)](https://docs.lovable.dev/changelog)
- [Memory: what Lovable remembers as you build, Lovable docs](https://docs.lovable.dev/features/memory)
- [Instructions, Lovable docs](https://docs.lovable.dev/features/knowledge)

## FAQ

### क्या Lovable subfolders की AGENTS.md पढ़ता है?
हाँ। Lovable ऊपरी स्तर की AGENTS.md या CLAUDE.md हर संदेश के साथ पढ़ता है, और subfolder की फ़ाइल तब पढ़ता है जब वह उस फ़ोल्डर या उसके अंदर की कोई फ़ाइल खोलता या एडिट करता है।

### Lovable में Dreaming क्या है?
यह paid plans पर बैकग्राउंड प्रक्रिया है जो memory और AGENTS.md के नियमों को आपके कोड और चैट से मिलाकर पुराने नियम दोबारा लिखती या हटाती है। Lovable के अनुसार यह credits ख़र्च नहीं करती और ऐप का कोड नहीं बदलती।

### Dreaming कब नहीं चलता?
Lovable के docs के अनुसार यह Git sync वाले प्रोजेक्ट्स में, EU inference चालू वाले workspaces में, या प्रोजेक्ट memory "Nothing" पर होने पर नहीं चलता।

### Memory और Instructions में क्या फ़र्क़ है?
Instructions वे नियम हैं जो आप लिखते हैं और जैसा लिखा है वैसा मनवाना चाहते हैं। Memory वह है जो Lovable आपके बनाते समय सहेजता है, और आप उसे चैट में सुधार सकते हैं।
