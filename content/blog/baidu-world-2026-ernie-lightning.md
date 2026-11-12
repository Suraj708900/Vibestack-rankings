title: Baidu World 2026: ERNIE Lightning, Kunlun M300 Roadmap, Token Exchange and Everything Announced
keyword: baidu world 2026
secondary: ernie lightning, baidu ernie, ernie wizshot me, baidu kunlunxin m300, tianchi 1024 supernode, baidu token exchange, baidu ai cloud qianfan, apollo go 2026, baidu world 2026 kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Baidu World 2026 brought ERNIE Lightning, the ERNIE-Wizshot-ME video model, a Token Exchange marketplace, the Kunlun M300 chip roadmap and Apollo Go updates.
category: ai-apis
cover: wm-baidu-hq-shangdi-beijing
cover_alt: Baidu headquarters building at Shangdi in Beijing with flags in front of the curved glass facade
cover_credit: Photo by N509FZ, CC BY-SA 4.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Baidu_headquarters_at_Shangdi_(20220509112427).jpg
cover_license: CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0
seo_title: Baidu World 2026: ERNIE Lightning, Kunlun M300 and More
seo_description: Baidu World 2026 recap. ERNIE Lightning reasoning model, ERNIE-Wizshot-ME video at 0.7 yuan a second, Token Exchange, Kunlun M300 chip plans and Apollo Go.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T19:51:00+05:30
author: Suraj Kumar
---
**Baidu World 2026, held in Beijing on 12 November, was less about one giant model and more about making AI cheaper to run: Baidu launched ERNIE Lightning, a fast reasoning model built for search and agents, and ERNIE-Wizshot-ME, an expressive talking-video model, both live as APIs on its Qianfan cloud platform.** Founder and CEO Robin Li also opened a model marketplace called Token Exchange, laid out a Kunlunxin AI chip roadmap through 2028, and shared new numbers for the Apollo Go robotaxi service ([ChosunBiz](https://biz.chosun.com/en/en-international/2026/11/12/U3ZYVLUTYZEATCCAH35K7CSX3Q/), [42HOW](https://ai.42how.com/en/article/2684380f-b574-4c9f-bac4-36adb6514880)). Here is everything announced, what is actually available today, and what it means if you build with AI.

## Baidu World 2026 at a glance

| Announcement | What it is | Status |
|---|---|---|
| ERNIE Lightning | Deep-thinking (reasoning) model, built first for Baidu Search | API live on Qianfan for enterprise customers and partners |
| ERNIE-Wizshot-ME | Micro-expression video model that makes a person in a photo speak | API live on Qianfan; list price 0.7 yuan per second |
| ERNIE 5.5 Flash Preview | 280B-total, 14B-active model with 1M-token context | API on Qianfan; weights promised under Apache 2.0 "soon" |
| Token Exchange | Marketplace to buy and call tokens from many model providers, with verification and credit ratings | Live for about a month |
| Tianchi 1024 supernode | System linking 1,024 Kunlunxin AI chips | Shown at the event; ChosunBiz reports launch in 2027 |
| Kunlunxin chips | M100 on sale now; M300 planned for 2027; "N architecture" chips in 2028 | Roadmap |
| Apollo Go | Robotaxi service | 28 cities, over 350 million km driven |

## ERNIE Lightning: a reasoning model tuned for speed and cost

Baidu says ERNIE Lightning was first built for Baidu Search, where answers now involve agents and multi-step tasks but still have to come back fast for a huge number of users ([TPS Report](https://tpsreport.news/news/baidu-ernie-lightning-wizshot-me-qianfan)). It has thinking and non-thinking modes and covers coding, logical reasoning, agent and text-processing work.

Baidu credits two design choices. The first is Baidu Sparse Attention (BSA), a change to the standard Transformer based on compressing the KV cache using feedback. The second is a loop in which a fast-thinking model serves live requests while a slower model acts as a judge and feeds improvements back. With Kunlunxin hardware co-optimisation, Baidu says the model runs fast inference on a single eight-card Kunlunxin server and cuts inference engine cost by more than 30%.

Two caveats matter. Baidu has not published benchmarks, parameter counts or the context length, so you cannot yet compare its reasoning quality with GPT, Claude, Gemini or DeepSeek models. And Qianfan and OpenRouter also list a model called ERNIE-Light-DT-1.0, which Baidu describes as built on open-source GLM models with findings from the Lightning search model; Baidu has not said whether that is the same product, according to TPS Report. Do not assume the two behave the same until Baidu clarifies.

## ERNIE-Wizshot-ME: AI video with real facial expressions

ERNIE-Wizshot-ME (Chinese outlets also translate it as the "micro-expression" or "One-Camera" model) targets a common weakness of AI talking-head video: flat, robotic faces. Baidu says it models text, vision and speech together, accepts scripts up to 4,000 characters, and maps emotion onto facial expressions and body movement using a description system with six dimensions and 200 sub-dimensions. It voices a whole passage in one pass instead of stitching 30-second clips, which Baidu says keeps tone consistent.

According to the Qianfan product page cited by TPS Report, it animates a person in a still image into a 4 to 15 second 1080p video at a list price of 0.7 yuan per second, which works out to about 7 yuan for a 10-second clip. Baidu claims video production costs about 50% below the industry level. Separately, Baidu's digital-human agent Baidu Yijing launched a Short Comic Drama Studio that covers scripting to rendering at RMB 0.2 per second, using Baidu's own video model ([42HOW](https://ai.42how.com/en/article/2684380f-b574-4c9f-bac4-36adb6514880)).

## Token Exchange: a verified marketplace for model tokens

Robin Li argued that with new models launching almost every day, some resellers do not guarantee that the model you pay for is the model you get, or that it is fast and stable ([ChosunBiz](https://biz.chosun.com/en/en-international/2026/11/12/U3ZYVLUTYZEATCCAH35K7CSX3Q/)). Token Exchange is Baidu's answer: it checks providers with model fingerprint matching, capability tests and availability testing, then runs spot checks and call-chain monitoring to give each provider a credit rating. Baidu says that in its first month more than 100 supply sources joined, daily calls passed 50 million and the platform now serves over 700 billion tokens a day ([42HOW](https://ai.42how.com/en/article/2684380f-b574-4c9f-bac4-36adb6514880)).

This is a real gap. If you have ever used a cheap third-party API that claimed to serve a frontier model, you know quality can quietly differ. Whether Token Exchange's ratings are trustworthy will depend on how transparent Baidu makes its tests.

## Chips: Tianchi 1024, Kunlunxin M100, M300 and beyond

Li said inference, not training, will drive most AI chip demand as agents take on longer tasks. Baidu showed the Tianchi 1024 supernode, which links 1,024 of its own AI chips with optical interconnects into one system. ChosunBiz reports Baidu plans to launch it in 2027 and claims three times the chip-to-chip bandwidth of existing systems, 2.5 times the training performance and three times the inference performance ([ChosunBiz](https://biz.chosun.com/en/en-international/2026/11/12/U3ZYVLUTYZEATCCAH35K7CSX3Q/)). These are Baidu's own figures.

On the chip roadmap, the Kunlunxin M100 is commercially available and positioned on cost; the flagship M300, with upgraded compute, memory and interconnect, is planned for 2027; and several chips on a new "N architecture" are planned for 2028. The context is US export controls: China's big tech firms are building their own stacks so they depend less on Nvidia. We covered the policy side in our explainer on [China's AI export controls](/blog/china-ai-export-controls-draft.html).

## Agents inside Baidu, and Robin Li's "intelligent organization"

Li's keynote said AI's next phase is the "intelligent organization", built on three principles: organise work around tasks rather than job titles, write down employees' tacit know-how so people and agents can reuse it, and close the loop by measuring each workflow's results ([TechNode](https://technode.com/2026/11/12/baidus-robin-li-says-ais-next-phase-is-the-intelligent-organization-outlines-three-principles/)). He predicted jobs will converge into "builders" who create things and "sellers" who handle communication and trust.

Baidu used itself as the example. Daily active internal AI agents grew from about 5,000 a year ago to 37,000, and weekly tasks they complete rose from 84,000 to more than 1 million, according to Baidu. Its agent Baidu Dazi now acts as a single entry point for Baidu's other agents and has opened its Harness engine and an Agent API. Baidu says Dazi's first-pass acceptance rate on tasks of 15 or more steps rose from 54.6% to 88.2%. Baidu Famou was upgraded to version 3.0, and the document tool Kuku (KOOKO overseas) from Baidu Wenku and Netdisk was also updated.

## Apollo Go robotaxi numbers

Baidu said Apollo Go now runs in 28 cities worldwide, has logged more than 350 million kilometres of autonomous driving, and operates fully driverless commercial service in Dubai and Abu Dhabi. It also announced a partnership with car-rental firm CAR Inc. Li said embodied AI today is roughly where autonomous driving was around 2016 ([42HOW](https://ai.42how.com/en/article/2684380f-b574-4c9f-bac4-36adb6514880)).

## What Baidu World 2026 means for builders

- **Cheap Chinese reasoning APIs keep coming.** ERNIE Lightning joins a crowded field of low-cost models. Until benchmarks appear, test it on your own prompts next to the options in our [free LLM API list](/free-apis/llm/) or the [AI Playground](/ai-playground).
- **Talking-head video is getting cheap.** At 0.7 yuan per second list price, Wizshot-ME targets explainer videos, short dramas and ads. Check the rights to any face you animate.
- **Open weights are still coming from Baidu.** If you want to self-host, the ERNIE 5.5 Flash line is the one to watch; see our guide to [fine-tuning ERNIE 5.5 Flash Base](/blog/ernie-5-5-flash-base-fine-tuning-guide.html) and compare with [Kimi K3.1 Pro open weights](/blog/kimi-k3-1-pro-open-weights.html).
- **Access outside China may be limited.** Both new models are opened to enterprise customers and partners on Qianfan, so individual developers in India or elsewhere may need a Baidu AI Cloud international account or a reseller.

For the rest of today's AI news, read our [AI news roundup for 12 November 2026](/blog/ai-news-2026-11-12.html).

## Sources

- [Baidu unveils AI chip roadmap, to launch 1,024-accelerator system in 2027](https://biz.chosun.com/en/en-international/2026/11/12/U3ZYVLUTYZEATCCAH35K7CSX3Q/), ChosunBiz, 12 November 2026
- [Baidu Unveils AI Products and Proposes "Three Principles of Organizational Evolution"](https://ai.42how.com/en/article/2684380f-b574-4c9f-bac4-36adb6514880), 42HOW, 12 November 2026
- [Baidu launches ERNIE Lightning reasoning model and ERNIE-Wizshot-ME video model on Qianfan](https://tpsreport.news/news/baidu-ernie-lightning-wizshot-me-qianfan), TPS Report, 12 November 2026
- [Baidu's Robin Li says AI's next phase is the "intelligent organization"](https://technode.com/2026/11/12/baidus-robin-li-says-ais-next-phase-is-the-intelligent-organization-outlines-three-principles/), TechNode, 12 November 2026
- [Baidu Releases Two ERNIE Application Models](https://longbridge.com/news/305248754), etnet via Longbridge, 12 November 2026
- [Introducing ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview/), Baidu, 11 November 2026

## FAQ

### What was announced at Baidu World 2026?
Baidu launched two application models, ERNIE Lightning (reasoning) and ERNIE-Wizshot-ME (expressive video), opened the Token Exchange model marketplace, showed the Tianchi 1024 supernode, set out a Kunlunxin chip roadmap with the M300 in 2027, updated its agents (Dazi, Kuku, Yijing, Famou) and shared Apollo Go robotaxi figures.

### What is ERNIE Lightning and can I use it?
ERNIE Lightning is Baidu's fast deep-thinking model, built first for Baidu Search, with thinking and non-thinking modes. Its API is live on Baidu AI Cloud's Qianfan platform for enterprise customers and partners. Pricing, benchmarks and context length have not been published yet.

### How much does ERNIE-Wizshot-ME cost?
The Qianfan product page lists 0.7 yuan per second of generated video, with clips of 4 to 15 seconds in 1080p, according to TPS Report. That is about 7 yuan for a 10-second clip at list price.

### Baidu World 2026 kya hai?
Baidu World Baidu ka saalana AI event hai. 2026 edition 12 November ko Beijing mein hua, jahan Baidu ne ERNIE Lightning reasoning model, ERNIE-Wizshot-ME video model, Token Exchange marketplace aur Kunlun M300 chip plan announce kiya.
