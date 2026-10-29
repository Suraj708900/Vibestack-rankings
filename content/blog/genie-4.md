title: Genie 4: Google DeepMind's New World Model, Features, Release Date and Limits
keyword: genie 4
secondary: genie 4 world model, genie 4 google deepmind, genie 4 release date, genie 4 google, project genie, genie 4 vs genie 3
intent: news
cluster: News
pillar: /blog/best-ai-video-generators.html
description: Genie 4 is Google DeepMind's new real-time world model with native audio and text steering. Features, release date, who can use it and its limits.
category: ai-apis
cover: us-dsOhZmwjudc
cover_alt: Woman wearing a VR headset sitting in an armchair
cover_credit: Photo by Vitaly Gariev on Unsplash
cover_source: https://unsplash.com/photos/woman-wearing-vr-headset-sitting-in-armchair-dsOhZmwjudc?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Genie 4 World Model: Features, Release Date and Limits
seo_description: Genie 4 is Google DeepMind's new real-time world model with native audio and text steering. Features, release date, who can use it and its limits.
schema_type: NewsArticle
date: 2026-10-29
published_at: 2026-10-29T08:07:00+05:30
author: Suraj Kumar
---
**Genie 4 is Google DeepMind's new real-time world model, announced on 27 October 2026: you type or show it a scene, then walk through it with keyboard controls while it generates the world, its sound and its characters live.** It is the first Genie model that creates audio itself (ambient noise, music and spoken dialogue), and you can change the scene mid-simulation with plain text, such as "make it rain" or "add a person". Right now only trusted testers can use it. Google says it is coming next to Google AI Ultra subscribers in Project Genie and to early-access partners in the Gemini API and Google AI Studio ([DeepMind announcement](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)).

Everything below comes from Google's own posts and press coverage. We have not used Genie 4, because it is not publicly available.

## Genie 4 at a glance (as of 29 Oct 2026)

| | |
|---|---|
| Made by | Google DeepMind |
| Announced | 27 October 2026 |
| What it is | A real-time, interactive world model (it generates explorable worlds frame by frame) |
| New in Genie 4 | Native audio and dialogue, text steering during a simulation, more realistic physics and people |
| Built on | Gemini Omni for realistic appearance, with Gemini 3.8 Flash as a planning agent in the loop |
| Who can use it now | Trusted testers (research preview) |
| Next | Google AI Ultra subscribers in Project Genie, and early-access partners in the Gemini API and AI Studio |
| Watermark | SynthID on all video and audio |
| Price | Not announced |

## What is new in Genie 4

### It makes sound
Google says Genie 4 is its first real-time world model to generate audio natively. Every world gets its own ambient sound, like wind in trees or waves on a beach, and characters can talk and react to what you do. Earlier Genie versions were silent.

### You can steer it with text while it runs
You move around with standard keyboard controls, and you can type changes at any point: change the weather, move the camera or add a new object or person. A Gemini model rewrites your prompt to fit the scene and keeps the world progressing between your inputs.

### More realistic physics and people
DeepMind says it simulates aerodynamics and collisions, and its examples include a maple seed falling into grass and a busy train platform full of people. It also shows crowds of people who move and respond naturally. Google calls the jump in how it simulates people "the most dramatic leap".

### Gemini plans multi-step events
Gemini 3.8 Flash watches each frame, breaks a goal into steps and checks whether each step happened. DeepMind also showed Gemini 4 Argon planning a task that Genie 4 then rendered: Apptronik's Apollo humanoid robot playing checkers. That is the robotics angle: cheap, endless practice worlds for robots and AI agents.

## Genie 4 vs Genie 3

TechCrunch reports that Genie 4 keeps a scene consistent for up to about two minutes, roughly double Genie 3, and adds audio and live text steering that Genie 3 did not have ([TechCrunch](https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/)). Bloomberg noted that the earlier Genie release had rattled video-game stocks, which is why investors watch these launches ([Bloomberg](https://www.bloomberg.com/news/articles/2026-10-27/google-upgrades-ai-world-model-that-rattled-video-game-stocks)).

## Genie 4 release date: when can you use it?

There is no public release date. The order Google gives is:

1. **Now:** research preview for trusted testers in creative industries, journalism, education, gaming and engineering.
2. **Coming soon:** Google AI Ultra subscribers in [Project Genie](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-genie-4/), which has a waitlist.
3. **Coming soon:** early-access partners in the Gemini API and Google AI Studio.

Google has not said if or when free users or regular API customers will get it, or what it will cost.

## What people are testing it for

DeepMind lists four early uses from its testers:

- **Film pre-visualisation:** running several "takes" of a scene live and changing camera, light and dialogue.
- **Archive photos:** turning one historical photo into an explorable scene.
- **Game prototypes:** going from an idea to a playable mock-up before writing engine code.
- **Simulation:** generating scenarios for robots and enterprise testing.

## Honest limitations

Google is clear that Genie 4 is early and experimental:

- Details and objects can drift or change over longer sessions, after many prompt edits, or as you move around.
- Complex physics, accurate real-time audio, readable text inside the world, spatial accuracy and long-term consistency are still unsolved.
- Short sessions only: consistency is measured in minutes, not hours.

## What it means for builders

- **Do not plan a product on it yet.** There is no public API, price or rate limit. Watch the Gemini API changelog.
- **For video today, use what is available.** Compare current options in our [best AI video generators](/blog/best-ai-video-generators.html) guide.
- **Agent builders should pay attention.** Using a world model as a training ground for agents is the stated goal. Our [how to build an AI agent](/blog/how-to-build-an-ai-agent.html) guide covers the basics.
- **Gemini keeps moving fast.** Google also announced [Gemini 4 Carbon](/blog/gemini-4-carbon.html) on 28 October.

## FAQ

### What is Genie 4?
Genie 4 is Google DeepMind's newest world model, announced on 27 October 2026. It generates an explorable, interactive world in real time, with sound and talking characters, that you can move through and change with text prompts.

### What is the Genie 4 release date?
There is no public date. It launched on 27 October 2026 as a research preview for trusted testers, and Google says it is coming soon to Google AI Ultra subscribers in Project Genie and early-access partners in the Gemini API and Google AI Studio.

### Is Genie 4 free?
Google has not announced any price or free access. The first wider rollout is to Google AI Ultra subscribers, which is Google's top paid AI plan.

### How is Genie 4 different from Genie 3?
Genie 4 adds native audio and dialogue, live text steering, more realistic physics and people, and keeps scenes consistent for longer (about two minutes, per TechCrunch, roughly double Genie 3).

### Is Genie 4 a video generator?
Not exactly. A video generator makes a fixed clip. Genie 4 builds the world frame by frame as you move and react, more like a game engine driven by AI.

## Sources

- [Genie 4: A new generation of world simulation](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/), Google DeepMind, 27 Oct 2026 (checked 29 Oct 2026)
- [Introducing Genie 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-genie-4/), Google blog, 27 Oct 2026
- [Google's Genie 4 world model adds audio, more realistic worlds and real-time steering](https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/), TechCrunch, 27 Oct 2026
- [Google upgrades AI world model that rattled video game stocks](https://www.bloomberg.com/news/articles/2026-10-27/google-upgrades-ai-world-model-that-rattled-video-game-stocks), Bloomberg, 27 Oct 2026
- More on AIUseFlow: [Gemini 4 Carbon](/blog/gemini-4-carbon.html), [best AI video generators](/blog/best-ai-video-generators.html), [how to build an AI agent](/blog/how-to-build-an-ai-agent.html), [AI news for 29 October 2026](/blog/ai-news-2026-10-29.html)
