title: MiniCPM-OCR: Open-Source 1.3B OCR Model and Jev Quality Checker
keyword: minicpm-ocr
secondary: minicpm ocr, minicpm-ocr jev, open source ocr model, best open source ocr models 2026, openbmb ocr, document parsing model, minicpm v ocr
intent: news
cluster: News
pillar: /blog/best-tools-to-run-llms-locally.html
description: MiniCPM-OCR is a new open-source 1.3B OCR model from ModelBest and OpenBMB, with Jev, a 2B model that scores OCR output. Features, licence and how to run it.
category: ai-apis
cover: us-V29UWcALNko
cover_alt: A tall stack of paper documents
cover_credit: Photo by ron dyar on Unsplash
cover_source: https://unsplash.com/photos/stack-of-papers-V29UWcALNko?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: MiniCPM-OCR: Open-Source 1.3B OCR Model and Jev Checker
seo_description: MiniCPM-OCR is a new open-source 1.3B OCR model from ModelBest and OpenBMB, with Jev, a 2B model that scores OCR output. Features, licence and how to run it.
schema_type: NewsArticle
date: 2026-11-01
published_at: 2026-11-01T08:40:00+05:30
author: Suraj Kumar
---
**MiniCPM-OCR is a new open-source family of OCR models that Beijing's ModelBest and the OpenBMB community released on 31 October 2026.** It has two parts: MiniCPM-OCR 1.0, a 1.3-billion-parameter model that turns scans, photos and PDFs into Markdown, and MiniCPM-OCR Jev, a 2-billion-parameter model that checks whether OCR output is correct. Both are under the Apache 2.0 licence, with weights on [Hugging Face](https://huggingface.co/openbmb/MiniCPM-OCR-1.0) and code on [GitHub](https://github.com/OpenBMB/MiniCPM-OCR), according to the model cards and a [PR Newswire release](https://www.prnewswire.com/news-releases/modelbest-and-openbmb-open-source-minicpm-ocr-series-delivering-high-performance-document-parsing-and-ai-powered-quality-control-302925594.html). Here is what each model does, the claimed results, and how to try it.

## What was released

| | MiniCPM-OCR 1.0 | MiniCPM-OCR Jev |
|---|---|---|
| Size | 1.3B parameters | 2B parameters |
| Job | Reads documents: text, tables, formulas, charts, seals, plus key-field extraction | Scores an OCR result from 0 to 1 for how likely it is to be correct |
| Built on | MiniCPM-V 4.6 (SigLIP vision encoder + Qwen3.5 language model) | Qwen3.5-2B with a classification head |
| Languages | Mainly Chinese and English | Text, formula and table regions |
| Outputs | Markdown in reading order; tables as HTML; formulas as LaTeX; JSON for extracted fields | A score and a verdict |
| Licence | Apache 2.0 (weights, code, docs) | Apache 2.0 |
| Formats | BF16, GGUF, AWQ and GPTQ 4-bit, plus a "DSpark" draft model for faster decoding | BF16, GGUF, AWQ, GPTQ |

## MiniCPM-OCR 1.0: the document parser

The model card says MiniCPM-OCR 1.0 is the first OCR-specific model in the MiniCPM-V family. It is meant for messy real-world captures, including curved, skewed, photographed and screen-captured pages, without first straightening the image. A full parsing pipeline pairs it with the PP-DocLayoutV3 layout model and a `minicpmvocr` Python SDK: the layout model finds regions, MiniCPM-OCR reads each one, and the SDK assembles Markdown in reading order.

It can also do key information extraction. You ask for named fields, for example from an invoice, ID card or financial statement, and get JSON back, with "###" for anything not found.

**Claimed results (from the team, not independently checked):** 93.68 on Real5-OmniDocBench, 54.7 on OCRBench v2, and about 1.2 pages per second on a single RTX 5090 with DSpark turned on. The card says that is about 1.49 times the throughput of PaddleOCR-VL-1.6 and 3.62 times MinerU2.5 Pro in its setup.

## MiniCPM-OCR Jev: an "AI quality inspector" for OCR

Jev is the more unusual release. It does not read documents. You give it a cropped region from the page and a candidate OCR result, and it returns a score from 0 to 1. ModelBest calls it the first "OCR result decision model". Three uses are suggested:

- **Auto-accept or review:** pick a threshold; regions above it go straight through, the rest go to a human.
- **Best-of-N:** run several OCR engines on the same region and keep the highest-scoring answer.
- **Monitoring:** spot missing characters, wrong formulas or broken tables without checking every page.

The team reports a decision AUROC of 93.6 (×100) on its own JevOCRBench, above a 35B model it compares against. On 200 samples parsed by four OCR models (MiniCPM-OCR 1.0, GLM-OCR, PaddleOCR-VL-1.6 and Xiaomi-OCR-0), the score stayed between 91.9 and 93.4, which suggests Jev works with engines other than its sibling.

## How to run it

Both models support vLLM, SGLang, llama.cpp and Ollama, and the release says hardware support covers AMD, Arm, Intel and NVIDIA plus several Chinese chips through FlagOS. Per OpenBMB's [vLLM guide](https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/vllm_deploy_en.md), you serve `openbmb/MiniCPM-OCR-1.0` with its matching DSpark draft model and get an OpenAI-compatible endpoint. The team warns not to mix a DSpark draft from one release with a different main model. There are also online demos and a hosted API, and fine-tuning recipes for LLaMA-Factory and ms-swift.

## Our take: who should care

OCR is one of the most practical AI jobs: invoices, KYC documents, contracts, exam papers, old government records. Most small teams either pay per page for a cloud API or wrestle with older open tools. A 1.3B model that runs on one consumer GPU, under a licence that allows commercial use, changes that cost maths, especially at high volumes.

The bigger idea is Jev. The hard part of OCR in production is not reading the page, it is knowing which results you can trust. A separate scoring model that works across different OCR engines lets you send only doubtful regions to a person, which is where most of the cost sits.

Two cautions. First, all the benchmark numbers come from ModelBest and OpenBMB; test on your own documents. Second, MiniCPM-OCR 1.0 is built mainly for Chinese and English, so Indian users working with Hindi, Tamil or other Indic scripts should not assume it will handle them well. For Indic speech and text tools, look at Indian-built models instead.

## Sources

- [Hugging Face: openbmb/MiniCPM-OCR-1.0 model card](https://huggingface.co/openbmb/MiniCPM-OCR-1.0)
- [Hugging Face: openbmb/MiniCPM-OCR-Jev model card](https://huggingface.co/openbmb/MiniCPM-OCR-Jev)
- [GitHub: OpenBMB/MiniCPM-OCR](https://github.com/OpenBMB/MiniCPM-OCR)
- [PR Newswire: ModelBest and OpenBMB open-source MiniCPM-OCR series (31 Oct 2026)](https://www.prnewswire.com/news-releases/modelbest-and-openbmb-open-source-minicpm-ocr-series-delivering-high-performance-document-parsing-and-ai-powered-quality-control-302925594.html)

## Related reading

- [Best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html)
- [Nemotron 3.5 Transcribe: NVIDIA's open speech-to-text model](/blog/nemotron-3-5-transcribe.html)
- [Is Qwen safe to use?](/blog/is-qwen-safe.html)
- [How to automate your business with AI agents](/blog/how-to-automate-your-business-with-ai-agents.html)

## FAQ

### What is MiniCPM-OCR?
MiniCPM-OCR is an open-source OCR model family from ModelBest and OpenBMB. MiniCPM-OCR 1.0 (1.3B) converts documents and PDFs into Markdown, tables, formulas and JSON fields, and MiniCPM-OCR Jev (2B) scores how likely an OCR result is to be correct.

### Is MiniCPM-OCR free for commercial use?
The model cards say the weights, code and documentation are released under the Apache 2.0 licence, which allows commercial use. Check the licence file in the repository before you ship.

### What is the difference between MiniCPM-OCR and MiniCPM-V?
MiniCPM-V is a general vision-language model family. MiniCPM-OCR 1.0 is trained for OCR on top of MiniCPM-V 4.6 and focuses only on text-heavy documents.

### Does MiniCPM-OCR support Hindi?
The model card lists Chinese and English as its primary languages. It does not claim Hindi or other Indic-script support, so test carefully before using it for Indian documents.

### Can I run MiniCPM-OCR on my own computer?
Yes. It supports vLLM, SGLang, llama.cpp and Ollama, with GGUF and 4-bit versions. The team's speed figure of about 1.2 pages per second was measured on an RTX 5090.

### MiniCPM-OCR kya hai?
MiniCPM-OCR China ki ModelBest aur OpenBMB ka free, open-source OCR model hai. Ye scan, photo ya PDF ko text, table aur formula ke saath Markdown mein badal deta hai, aur iska Jev model batata hai ki OCR result sahi hai ya nahi. Abhi ye mainly Chinese aur English ke liye bana hai.
