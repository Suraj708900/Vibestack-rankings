---
title: "LongCat-2.5 API: Meituan का नया Multimodal Model Images, Video और Agents के लिए कैसे इस्तेमाल करें"
description: "Meituan का LongCat-2.5 OpenAI और Anthropic-compatible APIs से images और video पढ़ता है। Setup code, media limits, कीमत और इसे कब इस्तेमाल करें।"
seo_title: "LongCat-2.5 API गाइड: Meituan के Model को Images और Videos भेजें"
seo_description: "Meituan का LongCat-2.5 OpenAI और Anthropic-compatible APIs से images और video पढ़ता है। Setup code, media limits, कीमत और इसे कब इस्तेमाल करें।"
schema_type: Article
date: 2026-11-05
published_at: 2026-11-05T10:30:00+05:30
author: Suraj Kumar
cover: "us-yk9VXp4W5-Q"
---

# LongCat-2.5 API: Meituan का नया Multimodal Model Images, Video और Agents के लिए कैसे इस्तेमाल करें

English version: Read this article in English

LongCat-2.5 एक native multimodal model है, जिसे Meituan ने सोमवार, 2 नवंबर 2026 को launch किया। Caixin के अनुसार इसमें 1.6 trillion parameters हैं, इसे पूरी तरह चीन में बने chips पर train किया गया है और यह लंबे agent कामों के लिए बनाया गया है। Developers इसे अभी से LongCat की API से इस्तेमाल कर सकते हैं, जो images और videos लेती है और मौजूदा OpenAI व Anthropic client libraries के साथ चलती है। इस गाइड में बताया गया है कि इसे media कैसे भेजें, किन limits का ध्यान रखें, और खर्च कितना है।

LongCat API docs में दो endpoints हैं। OpenAI-compatible endpoint https://api.longcat.chat/openai है (requests /v1/chat/completions पर जाती हैं), और Anthropic-compatible endpoint https://api.longcat.chat/anthropic है। Model का नाम LongCat-2.5 है। यानी आम तौर पर सिर्फ़ base URL, API key और model name बदलकर मौजूदा app switch किया जा सकता है।

Images image_url block में जाती हैं, public link या base64 data: URL के रूप में। Videos video_url block में जाते हैं और public URL ही होने चाहिए; LongCat file खुद download करके पढ़ता है। यह OpenAI SDK वाला Python उदाहरण docs पर आधारित है:

व्यावहारिक उपयोग: demo videos से product names और timestamps निकालना, support queue में screenshots जाँचना, receipts या menus पढ़ना, या किसी agent को bug की screen recording देना।

दो आम गलतियाँ: local video file भेजना (यह ऐसा URL होना चाहिए जिस तक server पहुँच सके) और SVG logos या iPhone की HEIC photos भेजना, जो reject हो जाती हैं। पहले इन्हें PNG या JPG में बदलें।

LongCat के pricing page पर प्रति million tokens सीमित समय की दर दी गई है: uncached input के लिए $0.30, cached input के लिए $0.006 और output के लिए $1.20 (¥2, ¥0.04 और ¥8)। Page पर चेतावनी है कि कीमतें बदल सकती हैं, इसलिए बड़े batch से पहले इसे देख लें।

सस्ती cached-input दर का फ़ायदा तब मिलता है जब हर request की शुरुआत में एक लंबा, तय system prompt या reference document रखा जाए, जो agents में आम तरीका है।

हमारी राय: LongCat-2.5 आज़माना आसान है क्योंकि यह OpenAI और Anthropic code में सीधे फिट हो जाता है, और URL से video देने की सुविधा काम की है। Promo कीमत को अस्थायी और benchmarks को दावे ही मानें।

हाँ। LongCat ने https://api.longcat.chat/openai पर OpenAI-compatible और https://api.longcat.chat/anthropic पर Anthropic-compatible endpoint बताया है, model name LongCat-2.5 है।

नहीं। Videos को video_url block में public URL के रूप में देना होता है। हर video 100 MB तक और 3,600 seconds से कम हो सकता है।

LongCat सीमित समय के लिए $0.30 प्रति million uncached input tokens, cached के लिए $0.006 और output के लिए $1.20 बताता है। कीमतें बदल सकती हैं।

चीन की on-demand services company Meituan ने। Caixin के अनुसार इसे 2 नवंबर 2026 को launch किया गया।

Suraj Kumar builds and edits AIUseFlow, a directory of AI tools for vibe coders, agent builders and creators. News summaries are written in our own words and link to the original reporting. How we rank tools.

## FAQ

### क्या LongCat-2.5 API OpenAI-compatible है?
हाँ। LongCat ने https://api.longcat.chat/openai पर OpenAI-compatible और https://api.longcat.chat/anthropic पर Anthropic-compatible endpoint बताया है, model name LongCat-2.5 है।

### क्या मैं video file सीधे upload कर सकता हूँ?
नहीं। Videos को video_url block में public URL के रूप में देना होता है। हर video 100 MB तक और 3,600 seconds से कम हो सकता है।

### LongCat-2.5 का खर्च कितना है?
LongCat सीमित समय के लिए $0.30 प्रति million uncached input tokens, cached के लिए $0.006 और output के लिए $1.20 बताता है। कीमतें बदल सकती हैं।

### LongCat-2.5 किसने बनाया?
चीन की on-demand services company Meituan ने। Caixin के अनुसार इसे 2 नवंबर 2026 को launch किया गया।

## Sources

- https://longcat.ai/platform/docs/image-video-understanding
- https://longcat.chat/platform/docs/pricing/longcat-2.5
- https://www.caixinglobal.com/2026-11-03/meituan-unveils-new-ai-model-trained-on-homegrown-chips-102500305.html
