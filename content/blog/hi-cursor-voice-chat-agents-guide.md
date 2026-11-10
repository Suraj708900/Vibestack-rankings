title: Cursor Voice Chat with Agents: कॉल कैसे शुरू करें, यह क्या कर सकता है और बटन क्यों नहीं दिखता
keyword: cursor voice chat
secondary: cursor voice chat एजेंट, cursor grok voice
intent: informational
cluster: AI coding agents
pillar: /blog/cursor-vs-claude-code.html
description: Cursor अब डेस्कटॉप, वेब और iOS पर कोडिंग एजेंट से रियल-टाइम बात करने देता है। कॉल कैसे शुरू करें, वॉइस एजेंट क्या करता है, सीमाएँ और बटन क्यों छिपता है।
category: coding-agents
cover: us-4-EeTnaC1S4
cover_alt: MacBook के सामने हेडफ़ोन पहने डेवलपर, जो Cursor कोडिंग एजेंट के साथ वॉइस चैट को दर्शाता है
cover_credit: Photo by Wes Hicks on Unsplash
cover_source: https://unsplash.com/photos/man-wearing-headphones-while-sitting-on-chair-in-front-of-macbook-4-EeTnaC1S4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Cursor Voice Chat with Agents: सेटअप, सीमाएँ और समाधान
seo_description: डेस्कटॉप, वेब और iOS पर Cursor कोडिंग एजेंट से रियल-टाइम बात करें। वॉइस कॉल कैसे शुरू करें, वॉइस एजेंट क्या करता है, सीमाएँ और बटन क्यों छिपता है।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/cursor-voice-chat-agents-guide.html)*

**Cursor के 6 नवंबर 2026 के changelog में Voice Chat with Agents जोड़ा गया: Agents Window, IDE, वेब ऐप और Cursor for iOS में एजेंट से रियल-टाइम बोलकर बातचीत। आप बोलते हैं, वॉइस एजेंट बोलकर जवाब देता है, और आपके बात करते रहने के दौरान वह कोडिंग का काम उसी चैट के एजेंट को सौंप देता है।** यहाँ बताया गया है कि कॉल कैसे शुरू करें, यह क्या कर सकता है, और बटन कभी-कभी क्यों नहीं दिखता।

## कॉल कैसे शुरू करें

1. एजेंट चैट खोलें। Agents Window में कोई भी चैट चलेगी, नई भी; IDE में चैट में कम से कम एक मैसेज होना चाहिए।
2. चैट इनपुट खाली करें और एजेंट के idle होने तक रुकें।
3. **Start voice chat** लेबल वाला waveform बटन दबाएँ, जो आम तौर पर Send की जगह होता है। उसके पास वाला माइक्रोफ़ोन बटन डिक्टेशन है।
4. माइक्रोफ़ोन की अनुमति दें। बोलना शुरू करें, या कुछ सेकंड में एजेंट खुद पूछेगा।

Cursor अकाउंट में साइन इन होना ज़रूरी है; API key से चल रहे सेशन वॉइस चैट शुरू नहीं कर सकते और "Realtime voice requires sign-in" दिखाते हैं।

![Cursor वॉइस कॉल का फ़्लो: आप बोलते हैं, वॉइस एजेंट काम कोडिंग एजेंट को देता है, प्रोग्रेस बोलकर बताई जाती है](/img/blog/cursor-voice-chat-flow.svg)
*Cursor docs के आधार पर, कॉल आपके, वॉइस एजेंट और कोडिंग एजेंट के बीच कैसे चलती है। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

## वॉइस एजेंट क्या कर सकता है

सुनना और बोलना Grok Voice पर चलता है, जबकि कोडिंग एजेंट वही मॉडल इस्तेमाल करता है जो आपने चुना है। कॉल के दौरान वॉइस एजेंट काम या follow-up सौंप सकता है, diffs, runs और agents पढ़कर सवालों के जवाब दे सकता है (सिर्फ़ पढ़ना), उस एजेंट के पुराने मैसेज और कॉल खोज सकता है, Project workers के बीच बदल सकता है, और आपके "बस" कहने पर कॉल काट सकता है। कोडिंग एजेंट छोटे बोले गए अपडेट चुनता है, और ट्रांसक्रिप्ट चैट में रहता है। आवाज़ों में Ara, Eve, Leo, Rex और Sal हैं।

iPhone पर फ़ोन अनलॉक हो तो "Hey Siri, call Cursor" कह सकते हैं, फिर Lock Screen से mute या कॉल बंद कर सकते हैं।

## बटन क्यों नहीं दिखता

![उन जगहों की चेकलिस्ट जहाँ Cursor Start voice chat बटन छिपाता है](/img/blog/cursor-voice-chat-missing-button.svg)
*Cursor के voice chat FAQ में बताई शर्तें। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

Waveform बटन तभी दिखता है जब एजेंट idle हो और इनपुट खाली हो। यह subagents और Project workers, archived चैट, Claude Code चैट और किसी दूसरे teammate की चैट में भी छिपा रहता है। IDE में यह अभी stream हो रहे cloud agents के लिए और डिक्टेशन बंद होने पर भी छिपता है। इनमें से कुछ लागू न हो तो Cursor अपडेट करें।

## सीमाएँ और प्राइवेसी

अगर आप लगभग 10 मिनट चुप रहें और एजेंट का कोई काम न चल रहा हो, तो कॉल कट जाती है। रोज़ की कॉल सीमा है, पर Cursor इसकी संख्या नहीं बताता; Data Studios के अनुसार एजेंट कॉल के प्लान और कीमत की जानकारी भी नहीं दी गई है। Privacy Mode चालू होने पर वॉइस चैट zero data retention के साथ चलता है, इसलिए क्लाइंट के नाम या अंदरूनी जानकारी बोलने से पहले इसे चालू करें।

वॉइस पहले से चल रहे काम की निगरानी के लिए सबसे अच्छा है। लंबे और सटीक प्रॉम्प्ट के लिए डिक्टेशन (IDE में `Cmd+Shift+Space`, Agents Window में `Ctrl+M` दबाए रखें) से पहले टेक्स्ट जाँच सकते हैं। हमारी [Cursor बनाम Claude Code तुलना](/blog/cursor-vs-claude-code.html), [Cursor rules के उदाहरण](/blog/cursor-rules-examples.html) और [कोडिंग एजेंट के लिए प्रॉम्प्ट टिप्स](/blog/prompt-tips-for-coding-agents.html) देखें, या [Cursor टूल पेज](/t/cursor.html)।

## स्रोत

- [Voice Chat with Agents, Cursor changelog (6 Nov 2026)](https://cursor.com/changelog/voice-chat)
- [Voice chat, Cursor docs](https://cursor.com/docs/agent/voice-chat)
- [Cursor adds real-time voice chat with coding agents, Data Studios](https://www.datastudios.org/post/cursor-voice-chat-coding-agents-grok-voice-ios-siri)

## FAQ

### क्या वॉइस चैट और डिक्टेशन एक ही हैं?
नहीं। डिक्टेशन आपके शब्द इनपुट में लिखता है ताकि आप भेजें; वॉइस चैट दो-तरफ़ा कॉल है।

### Cursor वॉइस चैट कौन-सा मॉडल इस्तेमाल करता है?
सुनना और बोलना Grok Voice करता है। कोडिंग एजेंट आपका चुना मॉडल ही रखता है।

### क्या API key से वॉइस चैट चला सकते हैं?
नहीं। Cursor के अनुसार API-key सेशन वॉइस चैट शुरू नहीं कर सकते; अपने अकाउंट से साइन इन करें।

### कॉल कितनी देर चुप रह सकती है?
लगभग 10 मिनट, अगर एजेंट का कोई काम न चल रहा हो; फिर कॉल कट जाती है।
