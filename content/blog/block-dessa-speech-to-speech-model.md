title: Block Dessa AI: Jack Dorsey's Lab Unveils a Voice Model Trained Only on Speech
keyword: block dessa ai
secondary: dessa ai, dessa speech model, full duplex speech model, speech to speech model, jack dorsey ai voice, block ai lab
intent: news
cluster: News
pillar: /blog/best-ai-voice-tools.html
description: Block's Dessa AI is a full-duplex speech-to-speech model trained from scratch only on human conversation audio, with no text. What it does, how it differs from voice AI today and who can try it.
category: ai-apis
cover: us-c1ZN57GfDB0
cover_alt: Macro photo of a silver and black studio condenser microphone in a dark room
cover_credit: Photo by Jonathan Velasquez on Unsplash
cover_source: https://unsplash.com/photos/macro-photography-of-silver-and-black-studio-microphone-condenser-c1ZN57GfDB0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Block Dessa AI: A Voice Model Trained Only on Human Speech
seo_description: Block Dessa AI is a full-duplex speech-to-speech model trained only on conversation audio, no text. How it works, what is new and who can try it.
schema_type: NewsArticle
date: 2026-10-24
published_at: 2026-10-24T12:08:00+05:30
author: Suraj Kumar
---
**Block Dessa AI** is a new voice model from a small research lab inside Block, the Jack Dorsey-led company behind Square and Cash App. Announced on **23 October 2026** on [block.xyz/dessa](https://block.xyz/dessa), Dessa is a **full-duplex speech-to-speech model** that Block says was trained from scratch on nothing but recordings of human conversation: no text, and no pretrained models. [The Verge](https://www.theverge.com/ai-artificial-intelligence/1017906/jack-dorsey-block-dessa-ai-voice-speech) and [Unite.AI](https://www.unite.ai/block-unveils-dessa-a-full-duplex-speech-model-trained-on-conversation/) covered the launch the same day.

Most voice assistants today turn your speech into text, think in text, then read the answer aloud. Dessa skips text entirely, which is why it is worth paying attention to if you build anything with voice.

## What Block released

Block published a demo page with live recordings of people talking to Dessa, plus a clip of Dessa chatting with another AI voice (GPT-Live-1). The key claims from Block's page:

| Detail | What Block says |
|---|---|
| Type | Speech in, speech out ("true speech-to-speech") |
| Training data | Only human conversation audio; no text, no pretrained models |
| Full-duplex | Listens and talks at the same time, can cut in and backchannel ("yeah!", "got it") |
| Speed | Inference runs faster than real time |
| Hardware | Runs locally on a MacBook Pro M4 Max or better |
| Training compute | One NVIDIA GB200 NVL72 system |
| Data efficiency | Learned language from "hundreds of times fewer words" than LLMs need |
| Access | Early access for a small group of AI safety researchers; no public release yet |

The lab is led by **Ragavan Thurairatnam** and was founded by former members of Dessa, the Toronto deep learning startup. It reports directly to Jack Dorsey.

## Why "trained only on speech" matters

When voice is converted to text, a lot is lost: tone, sarcasm, laughter, a sigh, a voice cracking. Block's argument is that a model that only ever heard sound can pick up these signals and answer with matching emotion and timing. In the demos, Dessa laughs mid-sentence, finishes a user's forgotten movie title and gets louder when asked to speak up, which Block says nobody explicitly taught it.

Block also frames this as a safety issue: a voice AI that cannot hear that someone is in distress may keep talking as if nothing is wrong. That is one reason it is giving outside safety researchers early access first.

## What we don't know yet

Block has not published benchmark scores, a model size, a paper, a licence or pricing. There is no API and no open download. Claims about quality come from Block's own hand-picked demo clips, so treat them as a preview, not a tested result. We will update this post if Block shares more.

## What it means for builders

**Our take:** Dessa is a research preview, not something you can ship with today. But it points in a clear direction: voice agents that feel natural need low latency and full-duplex turn-taking, not just a good text model with text-to-speech bolted on. If you are building a voice product now, look at speech-native or streaming options in our [best AI voice tools](/blog/best-ai-voice-tools.html) list, and if privacy matters, small local models like [NVIDIA's Nemotron 3.5 Bolt E4B](/blog/nvidia-nemotron-3-5-bolt-e4b.html) show how much can now run on your own hardware. Our guide to [tools for running LLMs locally](/blog/best-tools-to-run-llms-locally.html) is a good next step.

## Sources

- [Block: Dessa announcement page](https://block.xyz/dessa), 23 October 2026
- [The Verge](https://www.theverge.com/ai-artificial-intelligence/1017906/jack-dorsey-block-dessa-ai-voice-speech), 23 October 2026
- [Unite.AI](https://www.unite.ai/block-unveils-dessa-a-full-duplex-speech-model-trained-on-conversation/), October 2026
- [TSN Media](https://tsnmedia.org/block-dessa-speech-model/), October 2026

## FAQ

### What is Block Dessa AI?
Dessa is a full-duplex speech-to-speech AI model from a research lab at Block. It was trained only on recordings of human conversation, with no text, so it hears and speaks directly instead of converting speech to text first.

### What is a full-duplex speech model?
A full-duplex model can listen and talk at the same time, like people do on a phone call. It can interrupt, react with short sounds like "yeah", and handle overlapping speech instead of waiting for you to stop.

### Can I try Dessa?
Not publicly yet. Block says it is giving early access to a small group of AI safety researchers first. There is no public API or download.

### Does Dessa run locally?
Block says Dessa runs locally on a MacBook Pro with an M4 Max chip or better, and that inference runs faster than real time.

### Who built Dessa?
A small AI lab at Block led by Ragavan Thurairatnam, founded by former members of the Toronto startup Dessa. The lab reports directly to Block co-founder Jack Dorsey.
