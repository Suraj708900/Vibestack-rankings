title: Anthropic FlashProve क्या है? AI जवाब किस model ने दिया, अब इसका cryptographic सबूत
keyword: anthropic flashprove
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Anthropic का FlashProve open-source prototype cryptographic proof से साबित करता है कि जवाब उसी AI model ने दिया जिसका दावा है। आसान हिंदी में समझें।
category: ai-apis
cover: us-fzPusoj22AY
cover_alt: एक green circuit board पर रखा padlock
cover_credit: Photo by Sasun Bughdaryan on Unsplash
cover_source: https://unsplash.com/photos/a-padlock-on-top-of-a-circuit-board-fzPusoj22AY?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Anthropic FlashProve क्या है? AI model की पहचान का सबूत (हिंदी)
seo_description: Anthropic का FlashProve open-source prototype cryptographic proof से साबित करता है कि जवाब उसी AI model ने दिया जिसका दावा है। आसान हिंदी में समझें।
schema_type: NewsArticle
language: hi
date: 2026-11-05
published_at: 2026-11-05T00:04:00+05:30
author: Suraj Kumar
---
**सार:** Anthropic ने 2 नवंबर 2026 को FlashProve नाम का एक open-source research prototype जारी किया। इसका मकसद है कि AI कंपनी हर जवाब के साथ एक छोटा cryptographic proof दे सके, जिससे कोई भी अपने साधारण CPU पर जाँच ले कि जवाब सच में उसी model से आया जिसका दावा किया गया है, और इसके लिए model के weights दिखाने की ज़रूरत नहीं पड़ती। अभी यह सिर्फ़ research है, किसी product में लागू नहीं है।

> यह लेख हिंदी में है। English में पढ़ें: [FlashProve: Anthropic's Provable Inference Tool Explained](/blog/anthropic-flashprove-provable-inference.html)

## समस्या क्या है?

जब आप ChatGPT, Claude या किसी API से सवाल पूछते हैं, तो आपको सिर्फ़ जवाब दिखता है। आप पक्का नहीं कह सकते कि जवाब उसी model ने दिया जिसके पैसे आप दे रहे हैं। बीच में कोई routing service सस्ता model लगा सकती है, या कोई attacker token stream में छेड़छाड़ कर सकता है। Anthropic की research post कहती है कि सिर्फ़ जवाब की quality देखकर यह तय करना भरोसेमंद तरीका नहीं है।

TechCrunch ने इसे email signature से तुलना करके समझाया है: जैसे digital signature से पता चलता है कि mail सच में भेजने वाले का ही है, वैसे ही FlashProve से पता चल सकता है कि output किस model का है, भले ही धोखा देने वाला खुद वही lab हो जो model चलाती है।

## FlashProve कैसे काम करता है?

इसमें दो पक्ष हैं: model चलाने वाली कंपनी (prover) और जाँच करने वाला user (verifier)। काम दो चरणों में होता है:

1. **Commit (एक बार):** कंपनी model के weights का एक छोटा "fingerprint" यानी commitment publish करती है। इससे weights का एक तय set बंध जाता है, पर weights खुद छिपे रहते हैं।
2. **Prove (हर जवाब पर):** कंपनी का GPU हर जवाब के लिए एक proof file बनाता है, जो साबित करती है कि यही committed model इस prompt पर यही tokens देता है।
3. **Verify:** जिसके पास commitment, prompt और जवाब है, वह proof को अपने CPU पर जाँच सकता है। GPU या weights की ज़रूरत नहीं।

तकनीकी भाषा में यह "zkSNARK" नाम के cryptographic proof पर आधारित है। "Zero-knowledge" का मतलब है कि proof से weights के बारे में कुछ पता नहीं चलता, और "succinct" का मतलब है कि proof छोटा है और जल्दी जाँचा जा सकता है। ध्यान दें: model का architecture छिपाना इस system का लक्ष्य नहीं है।

## Anthropic के बताए आंकड़े

ये सभी आंकड़े Anthropic के अपने test के हैं, किसी बाहरी संस्था ने अभी इनकी जाँच नहीं की है:

- Test model: Meta का Llama 4 Maverick (400B parameters वाला mixture-of-experts), 4-bit weights के साथ।
- एक Nvidia H100 GPU पर proof बनाने की रफ़्तार लगभग 110 tokens प्रति सेकंड।
- हर 1,024-token request का proof लगभग 19 MB (18.78 MB)।
- Verifier को CPU पर एक proof जाँचने में 24 threads के साथ करीब 17 सेकंड लगे।
- खर्च: proof बनाने में model को सीधे vLLM पर चलाने से लगभग 70 से 95 गुना ज़्यादा GPU time लगता है।

Anthropic के मुताबिक पहले के open-source systems इससे कई गुना धीमे थे। Post यह भी कहती है कि इस काम में Claude ने zkSNARK सुधारों में मदद की, और सुरक्षा के मुख्य दावे Lean नाम की formal verification भाषा में लिखे गए हैं ताकि उन्हें audit किया जा सके।

## इसका इस्तेमाल कहाँ हो सकता है?

Anthropic ने कुछ संभावित उपयोग बताए हैं:

- **Model swap पकड़ना:** कोई कंपनी चुपचाप सस्ता model न लगा दे।
- **Server में छेड़छाड़ पकड़ना:** अगर server hack हो जाए या कोई दूसरा model खुद को अधिकृत model बताए, तो proof fail होगा।
- **दावों की जाँच:** जैसे कोई कहे कि उसके code को किसी बड़े security model ने scan किया था, तो उसका सबूत मांगा जा सके।
- **Regulation:** अगर नियम कहें कि सिर्फ़ मंज़ूर models ही चलें, तो regulator हल्के तरीके से जाँच कर सके।

## सीमाएं, ईमानदारी से

Anthropic खुद मानती है कि यह अधूरा काम है:

- अभी सिर्फ़ 1,024 tokens तक का context proof होता है, जबकि chat में context इससे बहुत बड़ा होता है।
- Proof एक integer version और greedy decoding के लिए है; sampling वाले जवाब exact match नहीं होंगे।
- Fast C++ code पर formal guarantee नहीं है, सिर्फ़ Lean version पर है।
- Timing जैसे side-channel attacks इस release के दायरे से बाहर हैं।

TechCrunch के अनुसार Anthropic या किसी दूसरी lab में इसे लागू करने की अभी कोई योजना नहीं है। Code, Lean proofs और documentation Apache 2.0 license के तहत GitHub पर हैं।

## आपके लिए इसका मतलब

अगर आप AI API इस्तेमाल करने वाले developer हैं, तो आज आपके workflow में कुछ नहीं बदलता। लेकिन यह दिशा अहम है: आगे चलकर "कौन सा model जवाब दे रहा है" पर भरोसे के लिए सिर्फ़ कंपनी के वादे की जगह गणित पर आधारित सबूत मिल सकता है। अभी proof महंगा है और context छोटा, इसलिए इसे production में आने में समय लग सकता है।

## Sources

- [Anthropic: Progress on provable inference for large language models](https://www.anthropic.com/research/provable-inference)
- [TechCrunch: Anthropic is working on a system to prove AI models' identity](https://techcrunch.com/2026/11/03/anthropic-is-working-on-a-system-to-prove-ai-models-identity/)
- [GitHub: anthropics/FlashProve](https://github.com/anthropics/FlashProve)
