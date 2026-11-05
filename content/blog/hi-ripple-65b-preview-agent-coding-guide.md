---
title: "Ripple-65B Preview: Ricursive का Open-Weight Agentic Coding Model कैसे आज़माएँ"
description: "Ricursive का Ripple-65B Preview agentic coding के लिए 65B open-weight model है। इसे कहाँ आज़माएँ, OpenRouter पर खर्च कितना है और सुरक्षित test कैसे करें।"
seo_title: "Ripple-65B Preview गाइड: Open Coding Model सस्ते में आज़माएँ"
seo_description: "Ricursive का Ripple-65B Preview agentic coding के लिए 65B open-weight model है। इसे कहाँ आज़माएँ, OpenRouter पर खर्च कितना है और सुरक्षित test कैसे करें।"
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-fdGTi4IcaJc"
---

# Ripple-65B Preview: Ricursive का Open-Weight Agentic Coding Model कैसे आज़माएँ

English version: Read this article in English

Ripple-65B Preview एक open-weight coding model है, जिसे Ricursive ने 4 नवंबर 2026 को जारी किया। यह 65 billion parameters वाला dense model है, जिसे 12 trillion tokens पर शुरू से train किया गया है, इसकी context 1 million tokens तक है और licence Apache 2.0 है। Ricursive के मुताबिक यह Terminal-Bench 2.1 पर 80.5 score करता है, जो कहीं बड़े open models से आगे है। इस गाइड में इसे आज़माने का सबसे सस्ता तरीका, अपने code पर निष्पक्ष test, और ध्यान रखने वाली बातें हैं। (Ricursive, Recursive से अलग company है, जिसका Flint model हमने पहले cover किया था।)

Ricursive chip design के लिए AI बनाती है। Ripple उसी platform के पीछे वाले model का general-purpose version है, जिसकी हल्की post-training agentic coding पर केंद्रित है, यानी ऐसे काम जहाँ model commands चलाता है, output पढ़ता है और loop में files बदलता है। Hugging Face पर तीन checkpoints हैं: BF16 में instruct model, एक experimental NVFP4 instruct model (MLP layers NVFP4 में, attention BF16 में) और एक BF16 base model। Ricursive के अनुसार पूरी research की लागत $32 million रही।

ये Ricursive की घोषणा से लिए गए vendor-reported, खुद चलाए गए scores हैं।

Company SWE-bench Verified पर 76.5 और SWE-bench Pro v2.0 Hard पर 79.1 भी बताती है। यह हर चीज़ में सबसे आगे नहीं है: DeepSWE 1.1 (44.3 बनाम 60.0) और MCP Atlas (71.67 बनाम 89.2) पर यह Muse Spark Open से पीछे है, और MarkTechPost के अनुसार SciCode पर इसका 39.4 Ricursive की अपनी table में सबसे कम है।

इसके लिए datacenter नहीं चाहिए। Ripple OpenRouter, Together AI और GMI Cloud पर उपलब्ध है। OpenRouter पर model ID ricursiveai/ripple-65b-preview है, और 5 नवंबर को जाँचने पर इसके models API में $0.20 प्रति million input tokens और $0.60 प्रति million output tokens दिखा। OpenRouter OpenAI जैसी API इस्तेमाल करता है:

इसे खुद चलाना मुश्किल है। Ricursive दो NVIDIA B200 GPUs पर batch size 8 में 250 tokens प्रति second बताती है, और कहती है कि experimental NVFP4 build एक NVIDIA DGX Spark पर फिट हो सकता है।

हमारी राय: Apache 2.0 के तहत frontier-स्तर की terminal coding का दावा करने वाला 65B dense model OpenRouter पर एक सस्ते test के लायक है। Launch chart से ज़्यादा अपने पाँच-bug वाले test पर भरोसा करें।

Weights Hugging Face पर Apache 2.0 licence के तहत BF16 instruct, NVFP4 instruct और BF16 base versions में जारी हुए हैं।

5 नवंबर 2026 को OpenRouter के models API में $0.20 प्रति million input tokens और $0.60 प्रति million output tokens दिखा। कीमतें बदल सकती हैं।

व्यावहारिक रूप से नहीं। BF16 के लिए Ricursive datacenter GPUs को लक्ष्य करती है, और कहती है कि experimental NVFP4 build NVIDIA DGX Spark पर फिट हो सकता है।

नहीं। Ripple, chip-design AI company Ricursive का है। Flint, Recursive नाम की एक अलग company का है।

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### क्या Ripple-65B Preview open source है?
Weights Hugging Face पर Apache 2.0 licence के तहत BF16 instruct, NVFP4 instruct और BF16 base versions में जारी हुए हैं।

### OpenRouter पर Ripple-65B Preview का खर्च कितना है?
5 नवंबर 2026 को OpenRouter के models API में $0.20 प्रति million input tokens और $0.60 प्रति million output tokens दिखा। कीमतें बदल सकती हैं।

### क्या Ripple-65B Preview laptop पर चल सकता है?
व्यावहारिक रूप से नहीं। BF16 के लिए Ricursive datacenter GPUs को लक्ष्य करती है, और कहती है कि experimental NVFP4 build NVIDIA DGX Spark पर फिट हो सकता है।

### क्या Ripple और Recursive का Flint model एक ही है?
नहीं। Ripple, chip-design AI company Ricursive का है। Flint, Recursive नाम की एक अलग company का है।

## Sources

- https://www.ricursive.com/ripple
- https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- https://huggingface.co/ricursiveAI/Ripple-65B-Preview-NVFP4
- https://www.marktechpost.com/2026/11/04/ricursive-ripple-65b-preview-open-weight-model/
- https://openrouter.ai/api/v1/models
