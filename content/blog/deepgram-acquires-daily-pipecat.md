title: Deepgram Acquires Daily, the Maker of Pipecat: What Changes for Voice AI
keyword: deepgram pipecat
secondary: deepgram acquires daily, pipecat foundation, deepgram think-live, real-time context standard, pipecat vs livekit, deepgram voice agent platform, pipecat open source
intent: news
cluster: News
pillar: /blog/best-ai-voice-tools.html
description: Deepgram is acquiring Daily, maker of the open-source Pipecat framework. Pipecat stays BSD-2 licensed under a new foundation, plus Think-Live and RCS.
category: voice
cover: us-Qruwi3Ur3Ak
cover_alt: A black and silver studio microphone in front of a brown wall
cover_credit: Photo by Chris Lynch on Unsplash
cover_source: https://unsplash.com/photos/black-and-silver-microphone-on-brown-wall-Qruwi3Ur3Ak?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Deepgram Pipecat Deal: Deepgram Acquires Daily
seo_description: Deepgram is acquiring Daily, maker of the open-source Pipecat framework. Pipecat stays BSD-2 licensed under a new foundation, plus Think-Live and RCS.
schema_type: NewsArticle
date: 2026-10-30
published_at: 2026-10-30T12:30:00+05:30
author: Suraj Kumar
---
**Deepgram Pipecat news: the speech AI company Deepgram is acquiring Daily, the real-time video and audio company that created Pipecat, a popular open-source framework for building voice agents.** Deepgram announced the deal at its Deepgram Speak event on 29 October 2026 and said it will build its new Voice Agent Platform on top of Pipecat ([Deepgram](https://deepgram.com/blog/daily-pipecat-deepgram)). The price was not disclosed ([TechCrunch](https://techcrunch.com/2026/10/29/deepgram-acquires-pipecat-maker-daily-to-bolster-its-voice-ai-infrastructure/)).

## What happened

Daily's team is joining Deepgram, and Daily co-founder Kwindla Hultman Kramer becomes Deepgram's Head of Open Source. The big question for developers was whether Pipecat would stay open. Both companies say it will: Pipecat keeps its BSD-2 license, and an independent Pipecat Foundation with its own steering committee is being set up to guide the project ([Daily](https://www.daily.co/blog/deepgram-is-acquiring-daily-and-establishing-an-independent-pipecat-foundation/)). Deepgram's chief product officer Ed Anuff wrote that Pipecat will keep supporting "any model from any provider, including ones that aren't ours" ([Deepgram](https://deepgram.com/blog/voice-agents-that-keep-the-thread)).

## What else Deepgram launched

- **Real-Time Context Standard (RCS):** an open standard, built with the Pipecat team, that adds three fields to the usual chat-completions format. One carries how the caller sounded, one tells the LLM what to do about it, and one tells the text-to-speech model how to say the reply. It is open for comment.
- **Think-Live LLM:** a model that handles the conversation itself, deciding when to listen, wait or respond, adding short "mhmm" style backchannels and filler while tools run. Deepgram's blog calls it generally available in the Voice Agent API, while its developer docs still label it invite-only early access, so check your account before relying on it.
- **Think-Fast LLM:** the model for the work behind the call (following rules, calling tools, writing spoken replies), in early access on the Deepgram LLM API.
- **Voice Agent Platform:** Pipecat plus RCS plus Deepgram models, hosted by Deepgram or in your own cloud. Deepgram says timing will be shared soon.
- **More languages:** Flux TTS is now generally available in nine languages including Hindi, and Deepgram listed regional endpoints for the US, EU, India and Australia, with the US one launching first ([BusinessWire](https://www.businesswire.com/news/home/20261028989750/en/Deepgram-Is-Acquiring-Daily-Makers-of-Pipecat-to-Offer-the-First-Complete-Production-Ready-Open-Stack-for-Conversational-Voice-AI)).

## Why this deal matters

Most voice agents today chain three models: speech-to-text, an LLM, then text-to-speech. Pipecat became popular because it lets developers swap any of those parts. Deepgram owning the team behind it gives Deepgram a direct line to the framework many voice agents already run on, which is why the foundation and license promises matter so much. In our view the foundation is the right move, but its real test is the steering committee: if it includes people from other speech and LLM vendors, Pipecat stays neutral. If it is mostly Deepgram staff, competitors like LiveKit Agents will pitch themselves as the safer open choice.

For Indian teams the Hindi TTS and the planned India regional endpoint are the practical part. Many Indian voice bots mix one vendor for listening and another for speaking, and callers can hear the gap. One provider for Hindi speech in and out, with processing kept in India, makes compliance conversations with banks and insurers easier.

## What it means for builders

- If you already run Pipecat, nothing breaks today. Pin your version, and watch the foundation's first announcements.
- Try RCS in Pipecat if your agent struggles with interruptions or tone; it is the most interesting idea in this launch because it is vendor-neutral.
- Compare options in our [best AI voice tools guide](/blog/best-ai-voice-tools.html) and see how voice fits a full agent in [how to build an AI agent](/blog/how-to-build-an-ai-agent.html).
- For support bots, our [best AI customer support agents](/blog/best-ai-customer-support-agents.html) list covers hosted alternatives, and [AI agent hosting options](/blog/ai-agent-hosting-options.html) helps if you self-host Pipecat.

## Sources

- [Deepgram: Deepgram is acquiring Daily, makers of Pipecat](https://deepgram.com/blog/daily-pipecat-deepgram)
- [Daily: Deepgram is acquiring Daily and establishing an independent Pipecat Foundation](https://www.daily.co/blog/deepgram-is-acquiring-daily-and-establishing-an-independent-pipecat-foundation/)
- [Deepgram: Voice agents that keep the thread (RCS, Think-Live, Think-Fast)](https://deepgram.com/blog/voice-agents-that-keep-the-thread)
- [TechCrunch: Deepgram acquires Pipecat maker Daily](https://techcrunch.com/2026/10/29/deepgram-acquires-pipecat-maker-daily-to-bolster-its-voice-ai-infrastructure/)
- [BusinessWire: Deepgram press release](https://www.businesswire.com/news/home/20261028989750/en/Deepgram-Is-Acquiring-Daily-Makers-of-Pipecat-to-Offer-the-First-Complete-Production-Ready-Open-Stack-for-Conversational-Voice-AI)
- [Deepgram docs: Think Live](https://developers.deepgram.com/docs/voice-agent-think-live)

## FAQ

### Is Pipecat still open source after the Deepgram deal?
Yes. Deepgram and Daily say Pipecat keeps its BSD-2 license, and an independent Pipecat Foundation with a steering committee will guide it. It will keep supporting models from other providers.

### Deepgram ne Daily ko kitne mein khareeda?
Deal ki price public nahi ki gayi hai. Daily ki team Deepgram join kar rahi hai aur Kwindla Hultman Kramer Deepgram ke Head of Open Source bane hain.

### What is the Real-Time Context Standard?
RCS is an open standard from Deepgram and Pipecat that adds three fields to the chat-completions format, carrying how the caller sounded, what the LLM should do about it, and how the reply should be spoken.

### Pipecat vs LiveKit: which should I use now?
Both remain open source. Pipecat is a Python pipeline framework now backed by Deepgram; LiveKit Agents comes with LiveKit's own media infrastructure. Pick based on your hosting and model choices, not on this deal alone.

### Does Deepgram support Hindi voice agents?
Deepgram says Flux TTS is generally available in Hindi and eight other languages, and it plans an India regional endpoint for in-country processing.
