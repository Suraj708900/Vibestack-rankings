title: OpenAI Data Residency India: GPT-6 Luna API Requests Now Processed in India
keyword: openai data residency india
secondary: openai india, openai inference residency india, gpt-6 luna india, in.api.openai.com, openai api india data localisation, openai india pricing, openai data residency kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: OpenAI data residency in India now covers processing, not just storage. Eligible API customers can run GPT-6 Luna requests inside India through a regional endpoint.
category: ai-apis
cover: wm-balticservers-data-center
cover_alt: Rows of server racks lit with blue lights inside a data centre
cover_credit: Photo by BalticServers.com, CC BY-SA 3.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg
cover_license: CC BY-SA 3.0 https://creativecommons.org/licenses/by-sa/3.0
seo_title: OpenAI Data Residency India: GPT-6 Luna Runs In-Country
seo_description: OpenAI data residency in India now includes in-country processing for GPT-6 Luna on the API. Who is eligible, the endpoint, limits and what it costs.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T15:53:00+05:30
author: Suraj Kumar
---
**OpenAI data residency in India now goes beyond storage: eligible API customers can have their requests processed and answered by GPT-6 Luna on servers inside India.** OpenAI announced the launch on 12 November 2026, according to [The Economic Times](https://economictimes.indiatimes.com/ai/ai-insights/openai-brings-local-inference-to-india-starting-with-gpt-6-luna/articleshow/135760461.cms) and [BusinessLine](https://www.thehindubusinessline.com/info-tech/openaiannounceslocalaiprocessinginindiawithapi-inferenceresidency/article71692832.ece). Until now, OpenAI's India option kept supported customer content stored in the country. The new "inference residency" means both the handling of an API call and the model computation that writes the reply also stay in India.

## What OpenAI launched
- **In-country processing for the API.** For supported workloads, the request is processed and the response is generated in India, and supported customer content is stored there too ([BusinessLine](https://www.thehindubusinessline.com/info-tech/openaiannounceslocalaiprocessinginindiawithapi-inferenceresidency/article71692832.ece)).
- **One model to start: GPT-6 Luna.** OpenAI describes Luna as its most efficient model for focused, high-volume tasks ([OpenAI model page](https://developers.openai.com/api/docs/models/gpt-6-luna)).
- **Two APIs.** Local processing covers GPT-6 Luna input and output through the Responses API and the Chat Completions API, for direct API use only.
- **Aimed at regulated sectors.** OpenAI pointed to financial services and other organisations with localisation rules. "Some Indian businesses have not fully deployed AI for important work because they need the information involved to be processed within the country," Nitin Bawankule, OpenAI's head of enterprise for India, said in the announcement ([The Economic Times](https://economictimes.indiatimes.com/ai/ai-insights/openai-brings-local-inference-to-india-starting-with-gpt-6-luna/articleshow/135760461.cms)).

## Key details at a glance
| Item | Detail | Source |
|---|---|---|
| Regional endpoint | `in.api.openai.com` | [OpenAI docs](https://developers.openai.com/api/docs/guides/your-data) |
| Model with India processing | `gpt-6-luna` only | OpenAI docs |
| APIs | `/v1/responses` and `/v1/chat/completions` | OpenAI docs |
| Inputs and outputs | Text and image in, text out | OpenAI docs |
| Who qualifies | Organisations with active Zero Data Retention (ZDR) | OpenAI docs |
| Processing mode | Standard pay-as-you-go only (no Batch or Flex for India processing) | OpenAI docs |
| Hosted tools | Not available with India processing (no hosted web search, file search or code interpreter) | OpenAI docs |
| Price | Luna lists $0.10 per million input tokens and $0.50 per million output tokens; regional processing adds a 10% premium where available | [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Other new regions | Australia and Japan got the same option | OpenAI docs, The Economic Times |

## How to turn it on
OpenAI says customers start by creating a **new API project with India selected for both storage and processing**, then sending requests to the India regional endpoint. In practice that means pointing your SDK's base URL at `https://in.api.openai.com/v1` and using the model `gpt-6-luna`. Existing projects are not switched over automatically, and OpenAI's documentation notes that regional storage support does not by itself mean regional processing support.

The ZDR requirement is the main gate. Zero Data Retention is an arrangement OpenAI grants to eligible customers, so an account without it has to request it from OpenAI before it can use India processing.

## Storage vs processing: why the change matters
Many Indian banks, insurers and health companies were already allowed to store data with a vendor in India, but their compliance teams also asked where the data is processed. If a prompt containing customer details travels abroad to be read by the model, even briefly, it can fall outside an internal localisation policy. Inference residency closes that gap for text workloads on Luna, such as summarising documents, drafting replies and analysing internal information. India's wider rules on AI are still being written; see our report on the [upcoming AI law consultation paper](/blog/new-ai-law-in-india-consultation-paper.html).

## What it means for builders
- If you build for BFSI clients in India, you can now offer an OpenAI-based feature with in-country processing, as long as the work fits Luna and you do not need hosted tools. Plan to run your own retrieval and search instead of OpenAI's hosted file and web search.
- Budget for the regional premium on top of Luna's base price. OpenAI's own [Decisions API](/blog/openai-decisions-api.html) and larger models such as [GPT-6.1 Terra](/blog/gpt-6-1-terra.html) are not on the India processing list yet.
- Keep security basics in place: CERT-In's recent [advisory on AI agents](/blog/cert-in-ai-agents-advisory-india.html) still applies whatever region your model runs in.
- For context on OpenAI's push into business customers, see our story on its [Q3 revenue and losses](/blog/openai-q3-revenue-loss.html).

## Sources
- [The Economic Times: OpenAI brings local inference to India, starting with GPT-6 Luna](https://economictimes.indiatimes.com/ai/ai-insights/openai-brings-local-inference-to-india-starting-with-gpt-6-luna/articleshow/135760461.cms)
- [BusinessLine: OpenAI announces local AI processing in India with API inference residency](https://www.thehindubusinessline.com/info-tech/openaiannounceslocalaiprocessinginindiawithapi-inferenceresidency/article71692832.ece)
- [OpenAI API docs: data controls and regional support](https://developers.openai.com/api/docs/guides/your-data)
- [OpenAI API docs: GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)

## FAQ
### What is OpenAI data residency in India?
It is an option for eligible OpenAI customers to keep supported data in India. Since 12 November 2026 it also covers inference residency for the API, meaning GPT-6 Luna requests are processed and answered on infrastructure in India, not only stored there.

### Which OpenAI model can run in India?
Only GPT-6 Luna for now, through the Responses and Chat Completions APIs, with text and image input and text output. OpenAI has not said when other models will be added.

### Who can use OpenAI's India endpoint?
OpenAI's documentation says organisations need active Zero Data Retention, a new API project with India chosen for storage and processing, and Standard pay-as-you-go processing. Hosted tools are not available in this mode.

### Does OpenAI India processing cost more?
Yes. GPT-6 Luna lists $0.10 per million input tokens and $0.50 per million output tokens, and OpenAI's model page says regional processing adds a 10% premium where it is available.
