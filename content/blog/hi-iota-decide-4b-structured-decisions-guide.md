title: IOTA Decide 4B: Ticket Triage के लिए Open-Weight Decision Model
keyword: iota decide 4b macrocosmos हिंदी
secondary: open weights decision model apache 2.0
intent: informational
cluster: Open-source AI models
pillar: /category/ai-apis.html
description: Macrocosmos ने 4 Nov को IOTA Decide 4B (Apache-2.0) जारी किया: यह text नहीं, calibrated probabilities देता है। काम करने का तरीका, vendor scores और सीमाएँ।
category: ai-apis
cover: us-BeVGrXEktIk
cover_alt: Laptop के पास रखा headset, उस support desk का प्रतीक जहाँ AI decision model आने वाले tickets छाँटता है
cover_credit: Photo by Petr Macháček on Unsplash
cover_source: https://unsplash.com/photos/black-and-brown-headset-near-laptop-computer-BeVGrXEktIk?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: IOTA Decide 4B: Ticket Triage के लिए Open Decision Model
seo_description: IOTA Decide 4B Apache-2.0 model है जो text नहीं, calibrated probabilities लौटाता है। Ticket triage उदाहरण, vendor-reported scores और सीमाएँ।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T12:30:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/iota-decide-4b-structured-decisions-guide.html)*

**4 नवंबर 2026 को Macrocosmos ने IOTA Decide 4B v0.4 प्रकाशित किया, एक open-weights model जो text बिल्कुल नहीं लिखता: आप उसे एक स्थिति और कुछ typed सवाल देते हैं, और वह calibrated probabilities लौटाता है।** यह Apache-2.0 licence पर है, और weights [Hugging Face](/t/hugging-face.html) पर हैं। अगर आप support tools, approval flows या routers बनाते हैं, तो yes/no, multiple-choice और rating वाले फ़ैसलों के लिए यह एक छोटा model है जिसे आप खुद चला सकते हैं। यह गाइड बताती है कि यह कैसे काम करता है, ticket-triage का उदाहरण दिखाती है, और यह भी कि vendor के scores क्या साबित करते हैं और क्या नहीं।

## यह किस तरह का model है?

IOTA Decide एक "decision model" है। यह paragraph लिखने के बजाय एक state (जैसे कोई ticket) और एक या अधिक typed सवाल लेता है, और हर सवाल का जवाब एक forward pass में देता है। Model card के अनुसार एक ही request के सवालों का जवाब एक-दूसरे से स्वतंत्र रूप से दिया जाता है। यह Qwen3.5-4B पर बना है, जिसमें LoRA fine-tuning merge की गई है, और Macrocosmos के अनुसार इसे internet पर 16 consumer RTX A4000 GPUs के across streaming DiLoCo से train किया गया। Weights bf16 में 8.41 GB के हैं, सिर्फ़ text।

सवालों के तीन प्रकार हैं:

- **noul** बताता है कि कोई कथन सच होने की probability क्या है।
- **choice** चुना गया विकल्प, confidence और हर विकल्प की probability देता है (2 से 26 विकल्प)।
- **score** अपेक्षित level, confidence और हर level की probability देता है।

## Ticket-triage का उदाहरण

Model card का अपना quickstart एक refund ticket है: ग्राहक खरीद के 45 दिन बाद पैसे वापस माँगता है, जबकि policy 30 दिन की है। आप तीन बातें एक साथ पूछेंगे। क्या ग्राहक eligible है (`noul`)? कौन सी queue इसे सँभाले (`choice`: refunds, tech या sales)? कितना urgent है (`score`, 1 से 3)? हर सवाल के लिए संख्याएँ मिलती हैं, तो फ़ैसला आपका अपना code कर सकता है: threshold से ऊपर auto-route करें, बाकी इंसान को भेजें।

![Refund ticket का तीन typed सवालों noul, choice और score में बँटना, हर एक probabilities लौटाता है](/img/blog/iota-decide-triage-question-types.svg)
*Model card के सवाल-प्रकार, card के refund-ticket उदाहरण पर लागू। यह illustration है, screenshot नहीं।*

Thresholds सावधानी से तय करें। Model card के अनुसार yes/no जवाब चुनी हुई तरफ़ कम से कम 0.801 के साथ बताए जाते हैं, क्योंकि benchmark 0.2 से 0.8 को abstain मानता है। इसलिए "90% sure" जैसे fixed cut-off को आपके अपने tickets पर परखना ज़रूरी है।

## Local चलाना

Card में दी dependencies install करें: `pip install torch "transformers>=5" accelerate safetensors huggingface_hub`। फिर साथ आया `letter_decide.py` loader (`load_release_model` और `systemone`) इस्तेमाल करें। आम `model.generate` इस्तेमाल न करें। Version 0.4 अपनी full-attention layers में two-way attention इस्तेमाल करता है, इसलिए vLLM, SGLang, llama.cpp और सामान्य generate कम scores देते हैं, और कोई GGUF file नहीं है। अगर आप इसे [Ollama या LM Studio](/blog/best-tools-to-run-llms-locally.html) से चलाना चाहते थे, तो यह मायने रखता है। सिर्फ़ weights 8.41 GB के हैं, इसलिए इससे काफ़ी ज़्यादा memory वाला GPU सोचकर चलें। Macrocosmos अपना IOTA SDK "coming soon" बताता है।

## Vendor-reported scores

JevBench (Benchmark Heaven v1.8.1) पर v0.4 का composite 78.6 है, Torchcast Decision 4B v1.3 (80.5) से पीछे और OpenAI Decisions (62.4) से आगे। Composite intelligence, calibration, speed और cost का बराबर औसत है। v0.4 ने intelligence में 60.2, calibration में 87.8, speed में 92.2 और cost में 83.0 पाया, और एक GPU पर लगभग 33 ms प्रति decision।

![JevBench composite scores का bar chart, vendor-reported: Torchcast 80.5, iota-decide-4b v0.4 78.6, H2O Lightning 77.9, Liquid AI d1-ultra 76.0, Perplexity Decider 74.9, v0.3 72.8, Microsoft Decision-1 69.1, Cloudflare Clef 69.0, OpenAI Decisions 62.4](/img/blog/iota-decide-jevbench-composite.svg)
*Hugging Face model card से vendor-reported JevBench composites। स्वतंत्र रूप से सत्यापित नहीं।*

इन्हें vendor-reported मानें। v0.4 की Benchmark Heaven board listing अभी pending है। Macrocosmos की अपनी cross-domain जाँच (15 benchmarks) में v0.4 को 63.0 और Torchcast को 65.6 मिले, और वह मानता है कि 9,012 में से 387 सवाल (4.3%) training data से text साझा करते हैं। उसने checkpoint भी public JevBench split से चुना था, इसलिए वह split स्वतंत्र परीक्षा नहीं है।

## कमज़ोरियाँ

Card multi-step arithmetic, causal और multi-step narrative reasoning और humour को कमज़ोर बताता है। यह सिर्फ़ text वाला है, और सिर्फ़ अंग्रेज़ी पर evaluate हुआ। चिकित्सा, कानूनी, credit या hiring जैसे ऊँचे जोखिम वाले फ़ैसलों में इंसान को शामिल रखें, और third-party training datasets के licences जाँचें।

## तुलना

[OpenAI का Decisions API](/blog/openai-decisions-api.html) एक hosted service है, ऐसे weights नहीं जिन्हें आप चलाएँ। [Sarvam Prism](/blog/sarvam-prism-decision-model.html) भी एक open decision model है, पर उसे कहीं बड़ा GPU चाहिए। IOTA Decide का दावा छोटा, self-hosted विकल्प होना है। Langfuse users के लिए एक सावधानी: Langfuse AI Gateway अभी decision models नहीं चलाता, इसलिए ये calls उससे होकर नहीं जा सकतीं।

## Sources

- [macrocosm-os/iota-decide-4b-v0.4 model card (Hugging Face)](https://huggingface.co/macrocosm-os/iota-decide-4b-v0.4)
- [tao.media: Macrocosmos releases IOTA Decide 4B, fine-tuned across 16 distributed GPUs (4 Nov 2026)](https://www.tao.media/macrocosmos-releases-iota-decide-4b-fine-tuned-across-16-distributed-gpus/)
- [Langfuse: known limitations of the AI Gateway beta](https://langfuse.com/faq/all/ai-gateway-known-limitations)

## FAQ

### क्या IOTA Decide 4B व्यावसायिक इस्तेमाल के लिए मुफ़्त है?

Model Apache-2.0 के तहत जारी है। Model card कहता है कि training में इस्तेमाल हुए third-party datasets के अपने licences हैं, इसलिए product भेजने से पहले उन्हें देख लें।

### क्या इसे Ollama या llama.cpp से चला सकते हैं?

अच्छे नतीजों के साथ नहीं। Card कहता है कि two-way attention के कारण v0.4 को अपना loader चाहिए, और सामान्य generate, vLLM, SGLang और llama.cpp कम scores देते हैं। GGUF नहीं है।

### क्या यह OpenAI Decisions से बेहतर है?

Macrocosmos के बताए JevBench composite में इसे 78.6 मिले हैं, जबकि OpenAI Decisions को 62.4। ये vendor-reported आँकड़े हैं, इसलिए दोनों को अपने डेटा पर परखें।

### क्या यह अपने जवाबों की व्याख्या लिखता है?

नहीं। यह probabilities लौटाता है, text नहीं। अगर लिखित कारण चाहिए तो इसे किसी सामान्य language model के साथ जोड़ें।
