title: Nemotron 3.5 Transcribe: NVIDIA's Open Speech-to-Text Model with Hindi
keyword: nemotron 3.5 transcribe
secondary: nvidia nemotron transcribe, nvidia speech to text open source, nvidia speech to text model, nemotron transcribe hindi, open source speech to text hindi, nemotron 3.5 transcribe vs whisper, granary v2
intent: news
cluster: News
pillar: /blog/best-ai-voice-tools.html
description: Nemotron 3.5 Transcribe is NVIDIA's new open-weight speech-to-text model for 40 languages, with Hindi rated Leading. Features, benchmarks, hardware and license.
category: ai-apis
cover: us-bH5-rs3TZYk
cover_alt: Abstract waveform with orange and brown spikes and reflection
cover_credit: Photo by Ethos DG on Unsplash
cover_source: https://unsplash.com/photos/abstract-waveform-with-orange-and-brown-spikes-and-reflection-bH5-rs3TZYk?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Nemotron 3.5 Transcribe: NVIDIA Open Speech-to-Text Model
seo_description: Nemotron 3.5 Transcribe is NVIDIA's new open-weight speech-to-text model for 40 languages, with Hindi rated Leading. Features, benchmarks, hardware, license.
schema_type: NewsArticle
date: 2026-10-29
published_at: 2026-10-29T20:30:00+05:30
author: Suraj Kumar
---
**Nemotron 3.5 Transcribe is NVIDIA's new open-weight speech-to-text model, released on 28 October 2026, and it handles 40 languages in one checkpoint.** Besides plain transcription it can label who said what (up to eight speakers), translate 31 languages to or from English, add word timestamps and answer questions about a recording, all steered with a text prompt ([NVIDIA on Hugging Face](https://huggingface.co/blog/nvidia/nemotron-transcribe-granary)). For Indian builders the headline is that NVIDIA rates **Hindi as "Leading"**, its top quality band, with translation, speaker labels and Hindi-English code-switching support ([model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)).

The weights are free to download under NVIDIA's OpenMDW-1.1 license, which the model card says allows commercial and non-commercial use. All benchmark numbers below are NVIDIA's own; we have not tested the model ourselves.

## What happened

NVIDIA published the model, a [technical report](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf) and a [research page](https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Transcribe/) on 28 October, together with Granary v2, an open speech dataset and data pipeline with fine-tuning recipes. India's [Gadgets Now (Times of India)](https://gadgetsnow.indiatimes.com/tech-news/nvidias-nemotron-3-5-transcribe-tops-open-speech-models-from-mistral-alibaba-and-ibm/articleshow/135286877.cms) and [The Neuron](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-thursday-october-29-2026/) also covered the launch.

Unlike classic speech recognisers such as Whisper, which fix one output style at training time, Nemotron 3.5 Transcribe is a "speech-augmented language model": an audio encoder feeds a language model, so you can ask in plain words for verbatim or cleaned-up text, numbers written as digits, a translation, or correct spelling of a list of names you supply.

## Key details

| Item | What NVIDIA says |
| --- | --- |
| Size | 34B total parameters, about 4.3B active (mixture of experts) |
| Languages | 40 for transcription; 31 translate to or from English; speaker labels in 13 |
| Audio length | Recordings up to 1 hour, 65,536-token context |
| Speakers | Up to 8 per recording, with word-level timestamps on request |
| Mode | Offline (recorded audio), not live streaming |
| Formats | BF16, FP8 and NVFP4 checkpoints |
| Reference hardware | 1x H100 80 GB with vLLM 0.32.0 |
| License | OpenMDW-1.1, commercial use allowed |

The model card is explicit that this is **not a real-time model**. If you need live captions or a voice agent, look at smaller models built for voice agents, such as NVIDIA's own [Nemotron 3.5 Bolt E4B](/blog/nvidia-nemotron-3-5-bolt-e4b.html), or the options in our [AI voice tools guide](/blog/best-ai-voice-tools.html).

## Benchmarks (NVIDIA's own numbers)

- **English:** 4.71% mean word error rate (WER) on the 9 public sets of the Hugging Face Open ASR Leaderboard, which NVIDIA says is the best among open-weight models (next best Qwen3-ASR-1.7B at 4.94%).
- **Multilingual:** 4.62% mean WER on the multilingual Open ASR Leaderboard (7 languages, including Hindi), against 6.49% for Qwen3-ASR-1.7B.
- **Long recordings:** 10.98% WER on the long-form leaderboard, against 13.37% for Parakeet-TDT-0.6B-v3.
- **Meetings with overlapping speakers:** NVIDIA says it is the first model of its type to beat specialised multi-step diarization systems.

Lower WER is better. As [OrcaRouter's comparison with Whisper](https://www.orcarouter.ai/blog/nemotron-3-5-transcribe-vs-whisper-large-v3-turbo) points out, the same model can score differently on different hosted endpoints, so test on your own audio before switching.

## Hindi, Hinglish and Indian languages

According to the model card's language matrix, Hindi and Indian English get the full feature set. Bengali, Marathi, Tamil and Telugu are listed only as "Supported", meaning transcription and code-switching work but quality "may need fine-tuning", and translation is not listed for them.

Gadgets Now pulled the India-specific numbers from NVIDIA's report: 3.65% WER on Indian-accented English, 7.47% WER on Hindi (FLEURS), but 19.28% on Hindi-English mixed speech (MUCS 2021). In plain terms: clean Hindi or Indian English should work well, while real Hinglish calls will make noticeably more errors, so test with your own recordings.

## What it means for builders

- **Who should try it:** teams transcribing recorded calls, meetings, lectures, podcasts or YouTube videos, especially in Hindi or English, who want speaker labels and timestamps without paying per minute to a cloud API.
- **The catch is hardware.** NVIDIA's reference setup is one 80 GB data-centre GPU. The model card also lists NVFP4 on an RTX 5090, and NVIDIA says more quantized versions for local machines are coming. On a normal laptop, a hosted API or a smaller model is more realistic for now; see our [free LLM and AI API list](/free-apis/llm/).
- **Prompting helps accuracy:** pass a list of product names, people or places and the model is designed to spell them correctly, which NVIDIA says cuts named-entity errors six-fold on its test.
- **Running open models yourself:** our guide to the [best tools to run LLMs locally](/blog/best-tools-to-run-llms-locally.html) and the [local LLM hub](/open-source/local-llm/) cover the basics. For tiny on-device audio models, see [Liquid AI's LFM3](/blog/liquid-ai-lfm3.html).

## Sources

- [NVIDIA Nemotron 3.5 Transcribe and Granary v2 (Hugging Face blog, 28 Oct 2026)](https://huggingface.co/blog/nvidia/nemotron-transcribe-granary)
- [Model card on Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)
- [NVIDIA research page](https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Transcribe/) and [technical report (PDF)](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf)
- [Gadgets Now (Times of India)](https://gadgetsnow.indiatimes.com/tech-news/nvidias-nemotron-3-5-transcribe-tops-open-speech-models-from-mistral-alibaba-and-ibm/articleshow/135286877.cms)
- [OrcaRouter: Nemotron 3.5 Transcribe vs Whisper Large v3 Turbo](https://www.orcarouter.ai/blog/nemotron-3-5-transcribe-vs-whisper-large-v3-turbo)
- [The Neuron, 29 Oct 2026](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-thursday-october-29-2026/)

## FAQ

### What is Nemotron 3.5 Transcribe?

It is an open-weight speech-to-text model from NVIDIA, released on 28 October 2026. It transcribes recorded audio in 40 languages and can also label speakers, add timestamps, translate and answer questions about the audio.

### Is Nemotron 3.5 Transcribe free?

Yes, the weights are free to download from Hugging Face under the OpenMDW-1.1 license, which NVIDIA says allows commercial use. You still pay for the GPU you run it on.

### Does Nemotron 3.5 Transcribe support Hindi?

Yes. NVIDIA rates Hindi in its top "Leading" quality band, with transcription, translation to and from English, speaker labels and Hindi-English code-switching. Mixed Hinglish speech is harder: NVIDIA's report shows about 19% WER on that test.

### Is Nemotron 3.5 Transcribe better than Whisper?

On NVIDIA's numbers it beats other open-weight models on the Open ASR Leaderboard, but scores vary by setup and Whisper runs on far smaller hardware. Compare both on your own recordings before deciding.

### Can I use Nemotron 3.5 Transcribe for live captions?

No. The model card says it is an offline model for recorded audio, not a real-time streaming service.
