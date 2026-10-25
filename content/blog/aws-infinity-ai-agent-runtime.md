title: AWS Open-Sources Infinity, an AI Agent Runtime for 75,000 Agents
keyword: ai agent runtime
secondary: aws infinity, infinity agent runtime, hydro project, serverless ai agents, agent concurrency, ai agent kya hai, aws lambda ai agents
intent: news
cluster: News
pillar: /blog/how-to-build-an-ai-agent.html
description: AWS and UC Berkeley open-sourced Infinity, an AI agent runtime that pauses agents at every tool call. How it works, what the 75,000-agent claim really measured and who should try it.
category: agent-frameworks
cover: us-pfR18JNEMv8
cover_alt: A close-up of a dark blue circuit board with fine metal traces
cover_credit: Photo by Vishnu Mohanan on Unsplash
cover_source: https://unsplash.com/photos/close-up-of-dark-blue-circuit-board-pfR18JNEMv8?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: AWS Infinity: Open-Source AI Agent Runtime for 75,000 Agents
seo_description: AWS open-sourced Infinity, an AI agent runtime that pauses agents at each tool call. How it works, what the 75,000-agent claim measured and who should try it.
schema_type: NewsArticle
date: 2026-10-25
published_at: 2026-10-25T20:15:00+05:30
author: Suraj Kumar
---
**A new open-source AI agent runtime wants idle agents to cost almost nothing.** On 23 October 2026, AWS [introduced Infinity](https://aws.amazon.com/blogs/opensource/introducing-infinity-a-runtime-for-extreme-agent-concurrency/), a Rust runtime built with UC Berkeley as part of the Hydro project. The code is on [GitHub](https://github.com/hydro-project/infinity) under the Apache 2.0 licence. AWS calls it an early research release. Independent write-ups from [alfw.ai](https://alfw.ai/article/aws-infinity-75000-agents-pi-claim/) and [Agent Ops Guide](https://agentopsguide.com/aws-infinity-agent-runtime/) have already picked apart its headline number.

## What problem Infinity solves

Most AI agents spend their time waiting. A coding agent starts a build and waits twenty minutes. A triage agent waits hours for the next pull request. An assistant waits overnight for someone to approve something. In many agent frameworks a tool call blocks the agent loop, so the process and its memory stay allocated the whole time, even though nothing is happening.

Infinity changes that. When an agent calls a tool, the runtime saves the conversation history, throws away everything else in memory and lets the process end. When the tool result or another message arrives, any worker can load the saved state and carry on. AWS compares this to how async functions in Rust become small state machines that store only what they need to resume.

## How the Infinity agent runtime works

- **One step at a time.** Each run is a short slice: load the history, get one model completion, save it, and send out at most one tool call.
- **Events as tool calls.** Outside events, such as a CI result, are delivered to the agent as synthetic tool calls named `receive_event__injected`, so the model sees them in a familiar shape.
- **Agent trees.** A parent agent can start child agents and hear back from them through `spawn_thread`, `report_to_parent` and `close_thread`.
- **Serverless option.** A step mode fits inside a single function call. The reference deployment uses Amazon SQS FIFO queues, AWS Lambda, Aurora DSQL, DynamoDB and EventBridge Scheduler, with CDK code in the repository.

AWS gives the example of an agent waiting on a three-day CI pipeline, which uses no compute until the pipeline reports back. Storage, queues and the model calls after it wakes still cost money, and AWS has not published a cost comparison in dollars.

## What the 75,000-agent number really means

AWS's headline says about 75,000 idle agents fit in 8 GB, the memory of a Raspberry Pi 5. That figure is AWS's own extrapolation, not a test run on a Pi.

The actual benchmark, also run by AWS, used 80,000 agents on one thread of an AMD EPYC 9R14 server chip, with in-memory storage and a simulated model. Each agent ran 20 turns with short completions of about 1.2 KB. Memory grew at roughly 100 KB per idle agent, and dividing 8 GB by that rate gives the Pi number.

As alfw.ai notes, real agents pile up tool outputs, file contents and logs, so their histories are much bigger. Treat the 100 KB figure as the cost of remembering a short conversation, not as a sizing guide for production.

## Open questions AWS lists itself

The AWS post is upfront about what is still unknown:

- Models are mostly trained on tool calls that return right away. Nobody has tested how well they reason when events arrive out of order.
- Scheduling is first come, first served, so a user-facing agent and a background job get the same priority.
- Compaction, which summarises long histories, has not been studied for big trees of parent and child agents.
- **Event authenticity** is unsolved. If any incoming message can wake an agent, the runtime needs a way to prove where that message came from.

That last point matters for security. Waking agents from outside events opens a path for prompt injection, which is why sandboxing and permission rules, like those in the [Agentic AI Foundation's new projects](/blog/agent-skills-agentic-ai-foundation.html), are becoming part of the stack.

## Who should try Infinity

Infinity suits teams running many long-lived agents that mostly wait, such as repo triage bots, CI watchers and approval assistants. If your agents compute non-stop, or you need a production-proven runtime today, wait for benchmarks with real models.

Even if you never use AWS, the design is worth borrowing: save the conversation at every tool call, treat results as queue messages and let the process stop in between. If you are just starting out, read our guide on [how to build an AI agent](/blog/how-to-build-an-ai-agent.html), compare ready-made options in our list of the [best AI agent builders](/blog/best-ai-agent-builders-2026.html), and see how agents reach tools through [MCP](/blog/mcp-explained.html).

## FAQ

### What is an AI agent runtime?

An AI agent runtime is the software that runs an agent's loop. It sends prompts to the model, executes the tools the model asks for, stores the conversation and decides when the agent continues or stops.

### What is AWS Infinity?

Infinity is an open-source AI agent runtime from AWS and UC Berkeley's Hydro project, released on 23 October 2026 under the Apache 2.0 licence. It pauses agents at every tool call and resumes them when a result or event arrives.

### Can Infinity really run 75,000 agents on a Raspberry Pi?

Not as tested. AWS measured about 100 KB per idle agent on a server with a simulated model and short conversations, and worked out that 75,000 agents would fit in 8 GB. Real agents with longer histories will need much more memory each.

### Does Infinity only work on AWS?

The runtime is open source and written in Rust. AWS provides a reference serverless deployment on Lambda, SQS, Aurora DSQL and DynamoDB, but the pause-and-resume design can be used on other stacks.

### Is Infinity ready for production?

AWS calls it an early research release and lists open problems, including event authenticity and scheduling priority. It is best for experiments and feedback for now.
