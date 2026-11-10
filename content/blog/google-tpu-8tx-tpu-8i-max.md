title: Google TPU 8i Max and TPU 8tx: What the Two New TPUs Do and Who They Are For
keyword: tpu 8i max
secondary: tpu 8tx, google tpu 8i max, google eighth generation tpu, tpu 8t vs 8i, confidential computing tpu, google new ai chip november 2026, tpu kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Google added TPU 8i Max for huge context windows and TPU 8tx for confidential inference to its eighth-gen TPUs. How all four systems compare.
category: ai-apis
cover: us-klWUhr-wPJ8
cover_alt: Rows of black server racks in a data centre
cover_credit: Photo by imgix on Unsplash
cover_source: https://unsplash.com/photos/server-racks-in-data-center-klWUhr-wPJ8?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Google TPU 8i Max and TPU 8tx Explained
seo_description: Google's TPU 8i Max doubles TPU 8i compute and HBM bandwidth for huge context windows, and TPU 8tx adds confidential inference. How the four TPUs compare.
schema_type: NewsArticle
date: 2026-11-10
published_at: 2026-11-10T12:01:00+05:30
author: Suraj Kumar
---
**Google has added two more systems to its eighth-generation TPU family: TPU 8i Max, built for massive context windows, and TPU 8tx, built for secure and confidential inference.** Amin Vahdat, Google's SVP and Chief Technologist for AI and Infrastructure, announced them on 9 November 2026. With TPU 8t and TPU 8i from April, that makes four new TPU systems in one year, which Google says is a first.

## What Google announced
In April, at Google Cloud Next, Google introduced TPU 8t for large-scale training and TPU 8i for low-latency reasoning. Google says those deliver up to 2.7 times better training performance and 80% better inference price performance than its previous TPU generation. The two new systems are reconfigurations of that same silicon for two problems Google says customers keep raising: keeping sensitive data protected while it is being processed, and running agents over million-token contexts. Data Center Dynamics notes Google calls them "TPU systems" rather than new chips.

## TPU 8i Max: built for the memory wall
TPU 8i Max puts two TPU 8i chips on one package. Google says that gives it double the compute, double the on-chip SRAM and double the HBM bandwidth of a TPU 8i. The target is the "memory wall", where memory bandwidth, not raw compute, slows down big jobs such as many agents working across a whole codebase or hours of video. Because it fits twice the silicon into the same rack footprint, Google also pitches it as more compute per square foot and per watt.

## TPU 8tx: confidential inference
TPU 8tx uses the same silicon as TPU 8t, paired with 5th Generation AMD EPYC CPU hosts. It builds protection into the hardware so data and model weights stay isolated while they are in use, not just when stored or sent over a network. It also uses the low-latency Boardfly network Google built for TPU 8i. Google claims up to 2x lower latency than TPU 8t with a near-zero performance penalty, and says teams can fine-tune, distil and run reinforcement learning on private data on the same system. It is aimed at regulated enterprises and governments.

## The four eighth-gen TPUs at a glance
| System | Built for | Key claim (Google's own) |
| --- | --- | --- |
| TPU 8t | Large-scale training | Up to 2.7x better training performance than the previous generation |
| TPU 8i | Low-latency reasoning and inference | 80% better inference price performance |
| TPU 8tx | Confidential inference and small-scale training | Hardware-level protection for data and weights in use; up to 2x lower latency than TPU 8t |
| TPU 8i Max | Massive context windows, highest rack density | 2x compute, SRAM and HBM bandwidth of TPU 8i |

All performance figures are Google's own and have not been independently tested. Google has not published pricing or a general availability date for the two new systems in its announcement.

## What it means for builders
- **Long-context agents get cheaper to serve over time.** If you build agents that read whole repositories or long documents, more memory bandwidth per rack is the bottleneck being attacked. Compare today's long-context options in our [free LLM APIs list](/free-apis/llm/).
- **Confidential compute matters for regulated work.** Banks, hospitals and government teams that could not send data to a shared cloud model may get a path through TPU 8tx. For context on why that is in demand, see [Australia's new AI safety regulator](/blog/australia-ai-safety-regulator-openai-medicare-breach.html).
- **PyTorch support widens the audience.** Google says it is making TPUs easier to use with PyTorch, open-source software and automated tools, so you are less tied to JAX.
- **Watch the chip supply story.** Accelerator demand is also why [memory chips stay tight into 2027](/blog/memory-chip-shortage-2027.html) and why OpenAI is [bringing its models to Google Cloud](/blog/openai-models-google-cloud.html).

## Sources
- [Google: Introducing TPU 8tx and TPU 8i Max (Amin Vahdat)](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx/)
- [Google Cloud: Tensor Processing Units](https://cloud.google.com/tpu)
- [The Verge: Google announced two new versions of its eighth-gen AI chips](https://www.theverge.com/ai-artificial-intelligence/1029670/google-announced-two-new-versions-of-its-eighth-gen-ai-chips)
- [Data Center Dynamics: Google expands eighth-generation TPU portfolio with two new TPU systems](https://www.datacenterdynamics.com/en/news/google-expands-eighth-generation-tpu-portfolio-with-two-new-tpu-systems/)
- [Electronics Weekly: Google expands its 8th-Gen TPU portfolio for agentic AI](https://www.electronicsweekly.com/news/google-expands-its-8th-gen-tpu-portfolio-for-agentic-ai-2026-11/)

## FAQ
### What is TPU 8i Max?
TPU 8i Max is a Google TPU system that combines two TPU 8i chips on one package. Google says it has double the compute, SRAM and HBM bandwidth of TPU 8i and is built for massive context windows.

### What is TPU 8tx used for?
TPU 8tx is for secure and confidential inference and small-scale training. It keeps data and model weights protected in hardware while they are being processed, and it targets regulated enterprises and governments.

### What is the difference between TPU 8t and TPU 8i?
TPU 8t is built for large-scale training and TPU 8i for low-latency reasoning and inference. TPU 8tx is based on 8t silicon and TPU 8i Max on two 8i chips.

### How much does TPU 8i Max cost?
Google did not give pricing or an availability date in its 9 November announcement.
