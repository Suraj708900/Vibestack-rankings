title: Sarvam Token Factory: Why Hosting Chinese AI Models Sparked a Backlash, and Sarvam's Reply
keyword: sarvam token factory
secondary: sarvam ai deepseek, sarvam token factory pricing, sarvam chinese models, sarvam ai vs deepseek, sarvam indiaai mission gpu, sarvam token factory kya hai, sovereign ai india
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Sarvam Token Factory serves DeepSeek, Kimi and GLM from Indian GPUs. Critics call it a step back for sovereign AI; Sarvam says no subsidised GPUs are used.
category: ai-apis
cover: wm-bangalore-skyline-2012
cover_alt: Bengaluru skyline at night, with the lit-up UB City tower among office buildings
cover_credit: Photo by Saad Faruque from Bangalore, India, CC BY-SA 2.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Bangalore_skyline_(7121517855).jpg
cover_license: CC BY-SA 2.0 https://creativecommons.org/licenses/by-sa/2.0
seo_title: Sarvam Token Factory: Chinese Models Row Explained
seo_description: Sarvam Token Factory hosts DeepSeek, Kimi and GLM in India. Why it drew a backlash, Sarvam's reply on IndiaAI GPUs, rupee pricing and what it means for you.
schema_type: NewsArticle
date: 2026-11-19
published_at: 2026-11-19T12:09:00+05:30
author: Suraj Kumar
---
**Sarvam Token Factory, the new inference platform from Bengaluru's Sarvam AI, is facing an online backlash because it sells access to Chinese open-weight models such as DeepSeek, Kimi and GLM alongside Sarvam's own model.** Critics say a company that was backed by India's sovereign AI push should be shipping its own research, not reselling foreign models. Sarvam replied on 18 November that Token Factory runs only on GPUs it bought privately, not on compute subsidised under the IndiaAI Mission, according to [The Economic Times](https://economictimes.indiatimes.com/tech/artificial-intelligence/sarvam-defends-token-factory-strategy-amid-criticism-over-chinese-ai-models/articleshow/135967050.cms) and [businessline](https://www.thehindubusinessline.com/info-tech/sarvams-token-factory-puts-inference-business-in-focus/article71716834.ece). Here is what the platform is, what it costs and why the row matters.

## What happened

Sarvam opened Token Factory to everyone in a [launch post dated 16 November 2026](https://www.sarvam.ai/blogs/sarvam-token-factory). It is an inference service: instead of buying GPUs and running models yourself, you call several models through one OpenAI-compatible API, with the servers located in India. The catalogue includes Sarvam 105B plus open-weight models from China's DeepSeek, Moonshot AI (Kimi) and Z.ai (GLM), and Google's Gemma 4 31B.

Within two days the launch turned into a debate on social media. [YourStory](https://yourstory.com/2026/11/sarvams-move-to-host-chinese-ai-models-triggers-debate) quotes Sanchit Monga, CEO of Runanywhere AI, writing that he wanted Sarvam "to be the lab that ships frontier research out of India" and that "after that much capital and subsidized compute, this is not it". [Bloomberg](https://www.business-standard.com/technology/artificial-intelligence/sarvam-faces-backlash-for-offering-chinese-ai-models-on-its-platform-126111900268_1.html) (via Business Standard) notes that Sarvam, valued at $1.5 billion in April, built its frontier model with IndiaAI Mission backing and was one of the first startups to receive subsidised compute.

## Sarvam's reply

- **No subsidised GPUs.** Sarvam told The Economic Times that Token Factory "is not using any GPU capacity subsidised under the IndiaAI mission" and runs on GPUs it procured privately.
- **The subsidy has ended.** Co-founder Pratyush Kumar told businessline that Sarvam got a 40% discount on GPUs in India to train models, that the result was open-weight models published on Hugging Face and AIKosh, and that "our access to these GPUs ended in March 2026".
- **Same mission, new revenue.** Kumar told Bloomberg that Sarvam will still "build AI models for India" and that selling tokens makes the capital-heavy business sustainable. Co-founder Vivek Raghavan said the chips are "entirely funded by private money" and that hosting in India keeps Indian users' data inside the country.

Investors and commentators split. YourStory reports that Lightspeed partner Hemant Mohapatra, a Sarvam investor, defended the launch, as did Nikhil Pahwa, while an engineer at rival host JarvisLabs claimed JarvisLabs is as fast or faster and cheaper on three models. In businessline, analyst Sanchit Vir Gogia called inference a viable business for Indian firms, while Path in AI founder Kanishk Agrawal called hosting foreign models only "partial" sovereignty.

## Sarvam Token Factory pricing

Prices are in rupees per million tokens, excluding GST, from Sarvam's [official pricing page](https://www.sarvam.ai/token-factory/pricing). Sarvam's docs say introductory prices run until the end of 2026.

| Model | Maker | Input (₹/1M) | Output (₹/1M) | Access |
| --- | --- | --- | --- | --- |
| Sarvam 105B (introductory) | Sarvam | 10 | 25 | Serverless |
| DeepSeek V4.1 Flash 1017 Standard (introductory) | DeepSeek | 14 | 55 | Serverless |
| DeepSeek V4.1 Flash 1017 Interactive | DeepSeek | 25 | 105 | Serverless |
| GLM 5.3 Flash | Z.ai | 13.50 | 45 | Serverless |
| GLM 5.3 | Z.ai | 126 | 390 | Serverless |
| Gemma 4 31B | Google | 35 | 90 | Serverless |
| DeepSeek V4 Pro | DeepSeek | 115 | 350 | Provisioned throughput |
| Kimi K3.1 Pro | Moonshot AI | 200 | 950 | Provisioned throughput |
| Qwen 3.8 27B | Alibaba | 18 | 230 | Provisioned throughput |

Sarvam also claims, in its own launch post, that it serves more than 450 billion tokens a day on DeepSeek V4.1 Flash with 95.7% of prompt tokens served from cache, and that it runs India's largest B200 cluster. These are company figures we could not check independently.

## Why the row matters

India's AI strategy rests on two ideas that can pull in different directions: building home-grown models, and keeping data and compute in India. Token Factory scores on the second (Indian servers, rupee billing) but not on the first when a developer picks a Chinese model. [YourStory](https://yourstory.com/2026/11/sarvams-move-to-host-chinese-ai-models-triggers-debate) points out that the IndiaAI Mission has an outlay of about ₹10,372 crore and that Sarvam received subsidised access to 4,096 Nvidia H100 GPUs (a reported ₹98.68 crore subsidy). That is why critics hold Sarvam to a higher bar than an ordinary cloud host.

The timing added fuel. A day earlier, at the Bengaluru Tech Summit, Raghavan warned that India is "exporting data and importing intelligence", YourStory reports. Hosting foreign models is a different achievement from building them, but the two are not mutually exclusive if inference revenue funds research, which is the bet Sarvam is making.

## What it means for builders

- **A new India-hosted option.** If data residency or rupee billing matters, Token Factory is worth testing. OpenAI also processes some API requests in India now; see our [OpenAI data residency in India](/blog/openai-data-residency-india.html) explainer.
- **Know what you are calling.** An open-weight model hosted in India runs on Indian servers, but the weights were trained elsewhere. Check each model's license and your client's policy on Chinese models. Our [Kimi K3.1 Pro guide](/blog/kimi-k3-1-pro-open-weights.html) covers one of the models on the list.
- **Benchmark before you switch.** Rivals dispute Sarvam's speed claims, so run your own prompts. Compare hosted options in our [free LLM API list](/free-apis/llm/) or run models yourself with our [local LLM guide](/open-source/local-llm/).
- **Sarvam's own models.** For Sarvam's earlier work, read about [Sarvam Prism](/blog/sarvam-prism-decision-model.html) and [Sarvam's share of Indic AI funding](/blog/sarvam-indic-ai-funding-tracxn.html).

## Timeline

- **2025:** Sarvam is selected under the IndiaAI Mission for indigenous model development and gets subsidised GPU access (YourStory).
- **March 2026:** Sarvam's subsidised GPU access ends, according to Pratyush Kumar.
- **16 November 2026:** Sarvam publishes its Token Factory launch post.
- **17 November 2026:** Raghavan's "exporting data and importing intelligence" remark at the Bengaluru Tech Summit.
- **18 November 2026:** Backlash grows online; Sarvam says Token Factory uses only privately bought GPUs.

## Sources

- [Sarvam AI: Introducing Sarvam Token Factory](https://www.sarvam.ai/blogs/sarvam-token-factory)
- [Sarvam: Token Factory pricing](https://www.sarvam.ai/token-factory/pricing)
- [The Economic Times: Sarvam defends token factory strategy amid criticism over Chinese AI models](https://economictimes.indiatimes.com/tech/artificial-intelligence/sarvam-defends-token-factory-strategy-amid-criticism-over-chinese-ai-models/articleshow/135967050.cms)
- [businessline: Sarvam's Token Factory puts inference business in focus](https://www.thehindubusinessline.com/info-tech/sarvams-token-factory-puts-inference-business-in-focus/article71716834.ece)
- [Business Standard (Bloomberg): Sarvam faces backlash for offering Chinese AI models on its platform](https://www.business-standard.com/technology/artificial-intelligence/sarvam-faces-backlash-for-offering-chinese-ai-models-on-its-platform-126111900268_1.html)
- [YourStory: Sarvam's move to host Chinese AI models triggers debate](https://yourstory.com/2026/11/sarvams-move-to-host-chinese-ai-models-triggers-debate)
- [India Today: Sarvam opens AI token factory](https://www.indiatoday.in/technology/news/story/sarvam-opens-ai-token-factory-indias-answer-to-openrouter-and-hugging-face-3040507-2026-11-17)

## FAQ

### What is Sarvam Token Factory?
It is Sarvam AI's inference platform, launched on 16 November 2026. It serves Sarvam 105B and open-weight models such as DeepSeek V4.1 Flash, Kimi K3.1 Pro, GLM 5.3 and Gemma 4 31B through one OpenAI-compatible API, from GPU clusters in India.

### Why is Sarvam facing criticism over Chinese AI models?
Critics say Sarvam, which received subsidised compute under the IndiaAI Mission to build Indian models, is now reselling access to Chinese models instead of focusing on its own frontier research.

### Does Token Factory use IndiaAI Mission GPUs?
Sarvam says no. It told The Economic Times that Token Factory runs on privately procured GPUs, and co-founder Pratyush Kumar said Sarvam's subsidised GPU access ended in March 2026.

### Sarvam Token Factory ka price kya hai?
Introductory rates start at ₹10 per million input tokens and ₹25 per million output tokens for Sarvam 105B, and ₹14 / ₹55 for DeepSeek V4.1 Flash Standard, excluding GST. Bigger models such as Kimi K3.1 Pro cost ₹200 / ₹950.
