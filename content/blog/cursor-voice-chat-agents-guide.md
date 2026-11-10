title: Cursor Voice Chat with Agents: How to Start a Call, What It Can Do and Why the Button Is Missing
keyword: cursor voice chat
secondary: cursor voice chat agents, cursor grok voice
intent: informational
cluster: AI coding agents
pillar: /blog/cursor-vs-claude-code.html
description: Talk to Cursor coding agents in real time on desktop, web and iOS. How to start a voice call, what the voice agent can do, call limits and why the button hides.
category: coding-agents
cover: us-4-EeTnaC1S4
cover_alt: Developer wearing headphones at a MacBook, illustrating a spoken voice chat with a Cursor coding agent
cover_credit: Photo by Wes Hicks on Unsplash
cover_source: https://unsplash.com/photos/man-wearing-headphones-while-sitting-on-chair-in-front-of-macbook-4-EeTnaC1S4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Cursor Voice Chat with Agents: Setup, Limits and Fixes
seo_description: Talk to Cursor coding agents in real time on desktop, web and iOS. How to start a voice call, what the voice agent can do, call limits and why the button hides.
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-cursor-voice-chat-agents-guide.html)*

**Cursor's 6 November 2026 changelog added Voice Chat with Agents: a real-time spoken conversation with an agent in the Agents Window, the IDE, the web app and Cursor for iOS. You talk, a voice agent answers out loud, and it hands coding work to the agent in that chat while you keep talking.** Here is how to start a call, what it can do, and why the button sometimes does not show.

## How to start a call

1. Open an agent chat. In the Agents Window any chat works, even a new one; in the IDE the chat needs at least one message.
2. Clear the chat input and wait until the agent is idle.
3. Click the waveform button labelled **Start voice chat**, which sits where Send usually is. The microphone button next to it is dictation.
4. Allow microphone access. Start talking, or the agent checks in after a few seconds.

You must be signed in to a Cursor account; sessions authenticated with an API key cannot start voice chat and show "Realtime voice requires sign-in".

![Flow of a Cursor voice call: you speak, the voice agent hands work to the coding agent, progress is spoken back](/img/blog/cursor-voice-chat-flow.svg)
*How a call moves between you, the voice agent and the coding agent, based on Cursor's docs. Illustration, not a screenshot.*

## What the voice agent can do

Listening and speaking run on Grok Voice, while the coding agent keeps the model you picked. During a call the voice agent can hand off a task or follow-up, answer questions by reading diffs, runs and agents (read-only), search earlier messages and calls with that agent, switch between Project workers and hang up when you say you are done. The coding agent chooses short spoken updates, and the transcript stays in the chat. Voices include Ara, Eve, Leo, Rex and Sal.

On iPhone you can say "Hey Siri, call Cursor" with the phone unlocked, then mute or hang up from the Lock Screen.

## Why the button is missing

![Checklist of places where Cursor hides the Start voice chat button](/img/blog/cursor-voice-chat-missing-button.svg)
*Conditions listed in Cursor's voice chat FAQ. Illustration, not a screenshot.*

The waveform appears only when the agent is idle and the input is empty. It is also hidden in subagents and Project workers, archived chats, Claude Code chats and chats owned by another teammate. In the IDE it is hidden for cloud agents still streaming and when dictation is turned off. If none of these apply, update Cursor.

## Limits and privacy

A call hangs up after about 10 minutes of silence from you while the agent has no work running. There is a daily call limit, but Cursor does not publish the number; Data Studios notes that plan and pricing details for agent calls are not stated either. With Privacy Mode on, voice chat runs with zero data retention, so turn it on before speaking client names or internal details.

Voice works best for supervising work that is already running. For precise, long prompts, dictation (`Cmd+Shift+Space` in the IDE, hold `Ctrl+M` in the Agents Window) lets you review the text first. See our [Cursor vs Claude Code comparison](/blog/cursor-vs-claude-code.html), [Cursor rules examples](/blog/cursor-rules-examples.html) and [prompt tips for coding agents](/blog/prompt-tips-for-coding-agents.html), or the [Cursor tool page](/t/cursor.html).

## Sources

- [Voice Chat with Agents, Cursor changelog (6 Nov 2026)](https://cursor.com/changelog/voice-chat)
- [Voice chat, Cursor docs](https://cursor.com/docs/agent/voice-chat)
- [Cursor adds real-time voice chat with coding agents, Data Studios](https://www.datastudios.org/post/cursor-voice-chat-coding-agents-grok-voice-ios-siri)

## FAQ

### Is voice chat the same as dictation?
No. Dictation types your words into the input for you to send; voice chat is a two-way call.

### Which model does Cursor voice chat use?
Grok Voice handles listening and speaking. The coding agent keeps the model you selected.

### Can I use voice chat with an API key?
No. Cursor says API-key sessions cannot start voice chat; sign in with your account.

### How long can a call stay silent?
About 10 minutes of silence with no agent work in progress, then it hangs up.
