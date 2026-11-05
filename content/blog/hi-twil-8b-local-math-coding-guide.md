---
title: "TwIL-8B: webAI का नया 8B Reasoning Model Maths और Code के लिए Local कैसे चलाएँ"
description: "webAI का TwIL-8B एक 8B reasoning model है, जिसकी GGUF file करीब 5 GB की है। llama.cpp से इसे चलाने, सही variant चुनने और इसकी सीमाओं की आसान गाइड।"
seo_title: "TwIL-8B गाइड: webAI का 8B Reasoning Model अपने laptop पर चलाएँ"
seo_description: "webAI का TwIL-8B एक 8B reasoning model है, जिसकी GGUF file करीब 5 GB की है। llama.cpp से इसे चलाने, सही variant चुनने और इसकी सीमाओं की आसान गाइड।"
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-OPpCbAAKWv8"
---

# TwIL-8B: webAI का नया 8B Reasoning Model Maths और Code के लिए Local कैसे चलाएँ

English version: Read this article in English

TwIL-8B एक छोटा open-weight reasoning model है, जिसे webAI ने 4 नवंबर 2026 को जारी किया। इसमें करीब 8.8 billion parameters हैं, 131,072 tokens की context window है, और इसकी 4-bit GGUF file 5 GB से थोड़ी कम है। यानी यह एक साधारण laptop या एक consumer GPU पर चल सकता है। webAI ने इसे IBM के Granite 4.2 8B पर बनाया है और step-by-step maths, coding और निर्देश मानने के लिए tune किया है। इस गाइड में बताया गया है कि इसे local कैसे चलाएँ, इसके दो variants में से कौन सा चुनें, और यह कहाँ कमज़ोर है।

Model card के अनुसार, TwIL-8B एक dense 8.79B-parameter model है जो सिर्फ़ English text समझता है। इसके दो variants हैं। Balanced default है और repository के root में है। Verbose एक verbose folder में है, ज़्यादा देर तक सोचता है और कुछ tests में थोड़ा बेहतर score करता है। दोनों webAI Non-Commercial License v1.0 के तहत जारी हुए हैं, यानी आप इसे testing और research के लिए इस्तेमाल कर सकते हैं, पर webAI से बात किए बिना किसी paid product में नहीं डाल सकते।

नीचे के सभी numbers webAI द्वारा बताए गए (vendor-reported) हैं और पूरे bf16 weights पर मापे गए हैं। लिखते समय कोई स्वतंत्र नतीजे उपलब्ध नहीं थे।

इसकी ताकत competition maths (MATH-500 पर 98.2, AIME 2026 पर 88.3) और coding (verbose variant का LiveCodeBench पर 81.6) है। Science की व्यापक जानकारी (GPQA Diamond पर 70.2) और बहुत कठिन सवालों (HLE पर 12.6) में यह कमज़ोर है। webAI यह भी कहता है कि यह हर AIME 2026 सवाल पर करीब 19.5k tokens इस्तेमाल करता है, जबकि Qwen3.5-9B 31.2k। जब हर token का खर्च समय या बिजली में चुकाना हो, तब यह मायने रखता है।

1. File चुनें। ज़्यादातर laptops के लिए Q4_K_M GGUF (4.98 GiB) सबसे व्यावहारिक है। यह दोनों variants के लिए मौजूद है। Verbose variant के Q8_0 (8.70 GiB) और F16 (16.38 GiB) builds भी हैं।

2. llama.cpp से chat शुरू करें। Model card यह command देता है:

बड़ी -n value ज़रूरी है। Reasoning लंबी होती है, और webAI 32,768 नए tokens तक की छूट देने की सलाह देता है। Output छोटा काटेंगे तो model जवाब देने से पहले ही रुक सकता है।

3. या पूरे weights इस्तेमाल करें। बड़े GPU पर Hugging Face से सिर्फ़ balanced bf16 files download करें:

फिर इन्हें Transformers में default generation settings (temperature 1.0, top_p 0.95) के साथ load करें। Chat template तेज़ जवाबों के लिए enable_thinking=False और reasoning_effort="low" भी लेता है, पर webAI के अनुसार दोनों से scores घटते हैं।

हमारी राय: TwIL-8B अपनी machine पर रखने लायक एक अच्छा मुफ़्त tutor और puzzle-solver है। जब तक स्वतंत्र tests न आएँ, scores को दावे ही मानें, और हर अंतिम जवाब खुद जाँचें।

Weights मुफ़्त download होते हैं, पर webAI Non-Commercial License v1.0 सिर्फ़ non-commercial उपयोग की अनुमति देता है।

Model card के अनुसार Q4_K_M GGUF file 4.98 GiB की है और पूरे bf16 weights 16.38 GiB के। Context के लिए भी जगह चाहिए।

नहीं। Model card इसे सिर्फ़ English, text-only बताता है।

नहीं। ये webAI द्वारा बताए गए हैं और bf16 weights पर मापे गए हैं।

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### क्या TwIL-8B मुफ़्त है?
Weights मुफ़्त download होते हैं, पर webAI Non-Commercial License v1.0 सिर्फ़ non-commercial उपयोग की अनुमति देता है।

### TwIL-8B को कितनी memory चाहिए?
Model card के अनुसार Q4_K_M GGUF file 4.98 GiB की है और पूरे bf16 weights 16.38 GiB के। Context के लिए भी जगह चाहिए।

### क्या TwIL-8B Hindi या images समझता है?
नहीं। Model card इसे सिर्फ़ English, text-only बताता है।

### क्या benchmark scores स्वतंत्र हैं?
नहीं। ये webAI द्वारा बताए गए हैं और bf16 weights पर मापे गए हैं।

## Sources

- https://huggingface.co/webAI-Official/TwIL-8B
- https://www.marktechpost.com/2026/11/04/webai-twil-8b-reasoning-model/
