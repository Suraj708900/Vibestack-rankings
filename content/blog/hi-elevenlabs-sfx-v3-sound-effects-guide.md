title: ElevenLabs SFX v3: मल्टी-साउंड प्रॉम्प्ट कैसे लिखें और v2 से कैसे बदलें
keyword: elevenlabs sfx v3
description: ElevenLabs SFX v3 के प्रॉम्प्ट कैसे लिखें, duration और prompt influence कैसे सेट करें, और 1 मार्च 2027 को v2 हटने से पहले दोनों की तुलना कैसे करें।
category: audio
cover: us-sdtnZ4LgbWk
cover_alt: काले-सफ़ेद ऑडियो मिक्सिंग कंसोल के फ़ेडर और बटनों की क्लोज़-अप तस्वीर, जो ElevenLabs SFX v3 से साउंड-इफ़ेक्ट सीन बनाने को दर्शाती है
cover_credit: Photo by Adi Goldstein on Unsplash
cover_source: https://unsplash.com/photos/close-up-photo-of-audio-mixer-sdtnZ4LgbWk?utm_source=aiuseflow&utm_medium=referral
seo_title: ElevenLabs SFX v3: प्रॉम्प्टिंग गाइड और v2 माइग्रेशन
seo_description: ElevenLabs SFX v3 के मल्टी-साउंड प्रॉम्प्ट लिखें, duration और prompt influence ट्यून करें, और 1 मार्च 2027 से पहले v2 से तुलना करें।
schema_type: Article
---
*Also available in English: [Read this article in English](/blog/elevenlabs-sfx-v3-sound-effects-guide.html)*

**[ElevenLabs](/t/elevenlabs.html) ने SFX v3 जारी किया है। यह नया text-to-sound-effects मॉडल है, जिसे एक ही प्रॉम्प्ट में कई आवाज़ों का वर्णन संभालने के लिए बनाया गया है। अगर आप वीडियो, गेम या पॉडकास्ट के लिए साउंड इफ़ेक्ट बनाते हैं, तो असली सवाल तीन हैं: प्रॉम्प्ट कैसे लिखें, कौन-सी सेटिंग मायने रखती है, और पुराने v2 मॉडल का क्या करें जिसे ElevenLabs हटाने वाला है। यह गाइड सिर्फ़ ElevenLabs के अपने पन्नों और एक स्वतंत्र रिपोर्ट पर आधारित है। हमने ये प्रॉम्प्ट खुद नहीं चलाए हैं, इसलिए अपनी सामग्री पर जाँच लें।**

## क्या नया है और कब आया

ElevenLabs के ब्लॉग ने 29 अक्टूबर 2026 को ElevenCreative और ElevenAPI के लिए SFX v3 की घोषणा की। डेवलपर पोस्ट 2 नवंबर 2026 को आई और उसमें API मॉडल ID `eleven_text_to_sound_v3` का ज़िक्र है। ElevenLabs का कहना है कि v3 कई निर्देशों वाले प्रॉम्प्ट को ज़्यादा बारीकी से फ़ॉलो करता है, संगीत और वोकल्स बेहतर संभालता है, और गोंग, चाइम व केतली की सीटी जैसी ऊँची आवाज़ों पर क्लिप होने की संभावना कम है। ये कंपनी के अपने दावे हैं; पन्ने पर "बेंचमार्क टेस्टिंग" का ज़िक्र है, पर आँकड़े नहीं दिए गए। ElevenCreative में आप इसे Sound Effects टैब, Flows, Studio और Music Editor में इस्तेमाल कर सकते हैं, और कंपनी मोबाइल ऐप का भी ज़िक्र करती है।

## मल्टी-साउंड प्रॉम्प्ट कैसे लिखें

![पाँच चरणों का फ़्लो: घटनाएँ क्रम से लिखें, माहौल जोड़ें, अवधि चुनें, prompt influence बदलें, v2 और v3 की तुलना करें](/img/blog/sfx-v3-prompt-workflow.svg)

ElevenLabs की डेवलपर पोस्ट कहती है कि घटनाओं का क्रम मायने रखता है। उन्हें उसी क्रम में लिखें जिसमें वे होनी चाहिए, जैसे "Footsteps on gravel, then a metallic door opens"। एक अकेली आवाज़ के लिए छोटा और ठोस प्रॉम्प्ट सबसे अच्छा चलता है। डॉक्स जोड़ते हैं कि किसी बड़ी श्रेणी की जगह क्रिया, जगह, माहौल और प्रस्तुति बताएँ, जैसे "Rain against a window in a quiet apartment"।

ElevenLabs की ओर से दो सावधानियाँ। शब्दों का चुनाव नतीजा बदलता है: एक टेस्टर को "a couple arguing in French" बेहतर मिला, "a couple fighting in French" से, इसलिए दो-तीन तरह से लिखकर देखें। और "triangle hit 4 times" जैसे गिनती वाले प्रॉम्प्ट हमेशा फ़ॉलो नहीं होते।

## जानने लायक सेटिंग

| सेटिंग | डॉक्स क्या कहते हैं |
|---|---|
| `model_id` | POST `/v1/sound-generation` पर `eleven_text_to_sound_v3` |
| `duration_seconds` | वैकल्पिक, 0.1 से 30 सेकंड। न दें तो मॉडल प्रॉम्प्ट से लंबाई चुनता है। |
| लागत | अवधि तय करने पर 40 क्रेडिट प्रति सेकंड |
| `prompt_influence` | डिफ़ॉल्ट 0.3। नतीजे भटकें तो बढ़ाएँ; ऊँचा मान प्रॉम्प्ट को ज़्यादा फ़ॉलो करता है और बदलाव कम होते हैं। |
| `output_format` | कोडेक और सैंपल रेट तय करता है, जैसे `mp3_44100_128` या `pcm_48000` |

## v2 की समय-सीमा और looping का अनसुलझा सवाल

![टाइमलाइन: SFX v3 की घोषणा 29 अक्टूबर, डेवलपर रिलीज़ 2 नवंबर, v2 हटना 1 मार्च 2027](/img/blog/sfx-v2-v3-timeline.svg)

ElevenLabs के डॉक्स में अब चेतावनी है कि `eleven_text_to_sound_v2` डिप्रीकेट हो चुका है और 1 मार्च 2027 को हटा दिया जाएगा। साथ में कहा गया है कि अगर आपके रिक्वेस्ट में `model_id` नहीं है तो उसे साफ़ तौर पर सेट करें, क्योंकि v2 अभी भी डिफ़ॉल्ट मॉडल के रूप में लिखा है। इसलिए माइग्रेशन का पहला कदम है हर कॉल में मॉडल ID जोड़ना।

Looping पर तस्वीर साफ़ नहीं है। डेवलपर पोस्ट कहती है कि looping अभी सिर्फ़ v2 के साथ काम करता है और ज़रूरत हो तो `loop: true` के साथ v2 ही इस्तेमाल करें। वहीं डॉक्स का ओवरव्यू looping का वर्णन किसी मॉडल का नाम लिए बिना करता है। चूँकि दोनों पन्ने साफ़ तौर पर एक-दूसरे से मेल नहीं खाते, भरोसा करने से पहले v3 पर looping खुद आज़माएँ, और v2 हटने की तारीख से पहले ElevenLabs के डॉक्स दोबारा देखें।

## स्विच करने से पहले आसान A/B टेस्ट

ElevenLabs v3 को क्रमिक (incremental) अपडेट कहता है और बताता है कि दोनों मॉडल एक ही एंडपॉइंट पर चलते हैं, इसलिए तुलना सस्ती है। हमारा सुझाया तरीका, ElevenLabs का नियम नहीं:

1. अपने सबसे ज़्यादा इस्तेमाल होने वाले दस प्रॉम्प्ट चुनें।
2. हर एक को उसी अवधि के साथ v2 और v3 दोनों पर चलाएँ।
3. आवाज़ को अकेले नहीं, वीडियो या गेमप्ले के साथ सुनें। OpenTools की स्वतंत्र रिपोर्ट भी यही कहती है कि देखें कि आवाज़ें सही क्रम में आ रही हैं या नहीं।
4. v2 हटने तक हर प्रॉम्प्ट-प्रकार के लिए जो संस्करण बेहतर लगे, वही रखें।

आवाज़ और ऑडियो टूल्स के बारे में और पढ़ने के लिए हमारी [सबसे अच्छे AI वॉइस टूल्स](/blog/best-ai-voice-tools.html) गाइड, [ElevenLabs से हिंदी डबिंग वॉकथ्रू](/blog/elevenlabs-dubbing-youtube-video-hindi.html) और [गेम डेवलपर्स के लिए बेहतरीन AI टूल्स](/blog/best-ai-tools-for-game-developers.html) देखें।

## स्रोत

- [Introducing SFX v3 in ElevenCreative and ElevenAPI, ElevenLabs blog (29 अक्टूबर 2026)](https://elevenlabs.io/blog/sound-effects-v3)
- [Introducing SFX v3 for developers, ElevenLabs blog (2 नवंबर 2026)](https://elevenlabs.io/blog/sfx-v3-for-developers)
- [Sound effects, ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/sound-effects)
- [SFX v3 lets creators brief several scene sounds together, OpenTools (30 अक्टूबर 2026)](https://opentools.ai/news/elevenlabs-sfx-v3-multi-sound-scene-brief-listening-access)

## FAQ

### API में SFX v3 कैसे इस्तेमाल करें?
ElevenLabs की डेवलपर पोस्ट के अनुसार POST `/v1/sound-generation` एंडपॉइंट पर `model_id` को `eleven_text_to_sound_v3` सेट करें।

### SFX v2 कब बंद होगा?
ElevenLabs के डॉक्स के अनुसार `eleven_text_to_sound_v2` 1 मार्च 2027 को हटा दिया जाएगा और डेवलपर्स से मॉडल साफ़ तौर पर सेट करने को कहा गया है।

### क्या SFX v3 looping सपोर्ट करता है?
यह साफ़ नहीं है। डेवलपर पोस्ट कहती है कि looping अभी सिर्फ़ v2 के साथ काम करता है, जबकि डॉक्स ओवरव्यू looping का वर्णन बिना मॉडल का नाम लिए करता है। अपने अकाउंट पर जाँच लें।

### एक साउंड इफ़ेक्ट की लागत कितनी है?
डॉक्स के अनुसार अवधि तय करने पर 40 क्रेडिट प्रति सेकंड लगते हैं। मौजूदा क्रेडिट सीमा के लिए अपना प्लान पेज देखें।
