title: ElevenLabs SFX v3: How to Prompt Multi-Sound Effects and Move from v2
keyword: elevenlabs sfx v3
description: How to write prompts for ElevenLabs SFX v3, set duration and prompt influence, and A/B test against v2 before it is removed on 1 March 2027.
category: audio
cover: us-sdtnZ4LgbWk
cover_alt: Close-up of the faders and buttons on a black-and-white audio mixing console, illustrating building a sound effect scene with ElevenLabs SFX v3
cover_credit: Photo by Adi Goldstein on Unsplash
cover_source: https://unsplash.com/photos/close-up-photo-of-audio-mixer-sdtnZ4LgbWk?utm_source=aiuseflow&utm_medium=referral
seo_title: ElevenLabs SFX v3: Prompting Guide and v2 Migration
seo_description: Write multi-sound prompts for ElevenLabs SFX v3, tune duration and prompt influence, and compare it with v2 before v2 is removed on 1 March 2027.
schema_type: Article
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-elevenlabs-sfx-v3-sound-effects-guide.html)*

**[ElevenLabs](/t/elevenlabs.html) has released SFX v3, a new text-to-sound-effects model that is meant to handle a prompt describing several sounds in one go. If you already generate sound effects for videos, games or podcasts, the practical questions are how to word those prompts, which settings matter, and what to do about the older v2 model that ElevenLabs says it will remove. This guide covers all three, using only ElevenLabs' own pages plus one independent report. We have not run these prompts ourselves, so test on your own material.**

## What is new, and when

ElevenLabs' blog announced SFX v3 on 29 October 2026 for ElevenCreative and ElevenAPI. The developer post followed on 2 November 2026 and documents the API model ID `eleven_text_to_sound_v3`. ElevenLabs says v3 follows prompts with several instructions more closely, handles music and vocals better, and is less likely to clip on high-frequency sounds such as gongs, chimes and kettle whistles. These are vendor claims; ElevenLabs refers to "benchmark testing" without publishing numbers on the page we read. In ElevenCreative you can use it in the Sound Effects tab, Flows, Studio and the Music Editor, and the company also mentions the mobile app.

## How to write a multi-sound prompt

![Five-step flow: list events in order, add setting, choose duration, adjust prompt influence, compare v2 and v3](/img/blog/sfx-v3-prompt-workflow.svg)

ElevenLabs' developer post says the order of events matters. List them in the sequence they should happen, for example "Footsteps on gravel, then a metallic door opens." For a single sound, a short and concrete prompt works best. The docs add that you should describe action, setting, atmosphere and performance instead of a broad category, such as "Rain against a window in a quiet apartment."

Two cautions from ElevenLabs itself. Wording changes results: a tester found "a couple arguing in French" worked better than "a couple fighting in French", so try two or three phrasings. And prompts asking for an exact count, like "triangle hit 4 times", are not always followed.

## Settings worth knowing

| Setting | What the docs say |
|---|---|
| `model_id` | `eleven_text_to_sound_v3` on POST `/v1/sound-generation` |
| `duration_seconds` | Optional, 0.1 to 30 seconds. If omitted, the model picks a length from the prompt. |
| Cost | 40 credits per second when you specify a duration |
| `prompt_influence` | Default 0.3. Raise it if results drift; higher values follow the prompt more closely and vary less. |
| `output_format` | Sets codec and sample rate, for example `mp3_44100_128` or `pcm_48000` |

## The v2 deadline and an unresolved looping question

![Timeline: SFX v3 announced 29 Oct, developer release 2 Nov, v2 removal 1 March 2027](/img/blog/sfx-v2-v3-timeline.svg)

The ElevenLabs docs now carry a warning that `eleven_text_to_sound_v2` is deprecated and will be removed on 1 March 2027. They also say that if your requests do not set `model_id`, you should set it explicitly, because v2 is still listed as the default model. So the first migration step is simply to add the model ID to every call.

Looping is less clear. The developer post says looping currently works only with v2 and tells you to keep using v2 with `loop: true` if you need it. The docs overview, however, describes looping without naming a model. Because those two pages do not clearly agree, test looping on v3 yourself before relying on it, and recheck ElevenLabs' docs before the v2 removal date.

## A simple A/B test before you switch

ElevenLabs calls v3 an incremental update and notes both models share one endpoint, so comparing is cheap. Our suggested routine, not an ElevenLabs rule:

1. Collect your ten most used prompts.
2. Run each through v2 and v3 with the same duration.
3. Listen against picture or gameplay, not in isolation. An independent report from OpenTools makes the same point: check whether cues land in the right order.
4. Keep the version that wins per prompt type until v2 goes away.

For more on voices and audio tools, see our [best AI voice tools](/blog/best-ai-voice-tools.html) guide, the [ElevenLabs Hindi dubbing walkthrough](/blog/elevenlabs-dubbing-youtube-video-hindi.html), and [best AI tools for game developers](/blog/best-ai-tools-for-game-developers.html).

## Sources

- [Introducing SFX v3 in ElevenCreative and ElevenAPI, ElevenLabs blog (29 Oct 2026)](https://elevenlabs.io/blog/sound-effects-v3)
- [Introducing SFX v3 for developers, ElevenLabs blog (2 Nov 2026)](https://elevenlabs.io/blog/sfx-v3-for-developers)
- [Sound effects, ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/sound-effects)
- [SFX v3 lets creators brief several scene sounds together, OpenTools (30 Oct 2026)](https://opentools.ai/news/elevenlabs-sfx-v3-multi-sound-scene-brief-listening-access)

## FAQ

### How do I use SFX v3 in the API?
Set `model_id` to `eleven_text_to_sound_v3` on the POST `/v1/sound-generation` endpoint, as described in ElevenLabs' developer post.

### When will SFX v2 stop working?
ElevenLabs' documentation says `eleven_text_to_sound_v2` will be removed on 1 March 2027 and asks developers to set the model explicitly.

### Does SFX v3 support looping?
It is unclear. The developer post says looping currently works only with v2, while the docs overview describes looping without naming a model. Test it on your account.

### What does a sound effect cost?
The docs list 40 credits per second when you specify a duration. Check your plan page for current credit allowances.
