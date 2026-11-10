title: NVIDIA GR00T 2: The Robot Model That Learns From Human Video
keyword: nvidia gr00t 2
secondary: gr00t 2, nvidia gr00t, nvidia robot foundation model, world action model, gr00t 2 turbo, isaac lab 3.0, nvidia corl 2026, nvidia robot model kya hai
intent: news
cluster: News
pillar: /category/agent-frameworks.html
description: NVIDIA GR00T 2 is a world action model that learns robot skills from human video. Key results, GR00T 2 Turbo, Isaac Lab 3.0 and what it means.
category: agent-frameworks
cover: us-JUJzjthZnYU
cover_alt: An orange robotic arm on a white background
cover_credit: Photo by Sufyan on Unsplash
cover_source: https://unsplash.com/photos/a-robotic-arm-is-connected-to-a-computer-mouse-JUJzjthZnYU?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: NVIDIA GR00T 2 Explained: Robots That Learn From Video
seo_description: NVIDIA GR00T 2 learns robot skills from human video: 40% zero-shot success on 50 new tasks and 95% with five demos. What it does and why it matters.
schema_type: NewsArticle
date: 2026-11-10
published_at: 2026-11-10T15:56:00+05:30
author: Suraj Kumar
---
**NVIDIA GR00T 2 is a new robot foundation model that predicts what the world will look like next and the actions needed to get there.** NVIDIA introduced it on 9 November 2026 at the Conference on Robot Learning (CoRL) in Austin, Texas, calling it an open frontier "world action model" built on NVIDIA Cosmos. Its headline claim is that skills shown only by people, or with handheld tools, carry over to robots that never practised them.

## What GR00T 2 is
Most robot models map camera images straight to motor commands. GR00T 2 instead uses one diffusion transformer that generates future video and robot actions together. It reads the last 0.8 seconds from three cameras, a written instruction and the robot's joint state, imagines how the scene should change, and outputs a short chunk of actions through a small head for each type of robot. NVIDIA's research page says the same model runs on parallel-gripper arms, five-fingered hands and humanoids.

NVIDIA says it was pretrained on about 402,730 hours of first-person video of people working, 10,184 hours of handheld-gripper demonstrations and 23,500 hours of robot teleoperation. 100,000 hours of the human video are openly available on Hugging Face as Human-1M-100K.

## Key results (NVIDIA's own numbers)
| Test | Reported result |
|---|---|
| 50 tasks never seen on the target robot, zero-shot | 40% success; 40 of 50 tasks succeed at least once |
| Same tasks with one demonstration each | 71% success |
| Same tasks with five demonstrations (under 3 minutes of robot data) | 95% success after a 30-minute fine-tune on one RTX 5090 |
| Seating GB300 memory modules with two 22-joint hands | 85% |
| Toy assembly with a reasoning agent calling GR00T 2 | 97 to 98 successes out of 100 per toy |
| Real-robot reinforcement learning on insertion tasks | 88% to 96% |

These are NVIDIA's own benchmarks and have not been independently verified. NVIDIA's blog adds that GR00T 2 ranks among the top three models on the RoboCasa365, RoboLab, RoboDojo and MolmoSpaces benchmarks.

## GR00T 2 Turbo and agent control
GR00T 2 Turbo is a smaller version (NVIDIA lists 2 billion parameters for its transformer) built to run on the robot itself. NVIDIA says each prediction takes 124 milliseconds on the Jetson Thor computer inside a Unitree G1 humanoid, which it used to scoop and serve popcorn and clear tables. A frontier reasoning agent can also call GR00T 2 as a tool through a "WAM API" served over MCP: the agent plans the steps and checks progress, while GR00T 2 handles the hand movements.

## Who is using it
NVIDIA says Nexuni is testing GR00T 2 for robotic laundry handling, Foxconn is applying it to server manufacturing and Siemens is evaluating it for industrial uses. Alongside it, NVIDIA released Isaac Lab 3.0, its open robot-learning framework, which it says reaches up to 2.5 times the training throughput of Isaac Lab 2.3 on a dexterous benchmark when paired with the open Newton physics engine.

## What it means for builders
- **Robots are becoming agent tools.** The pattern of a reasoning model calling a physical skill model through MCP is the same one software agents use. Our guide to [MCP](/blog/mcp-explained.html) explains the protocol.
- **Video becomes training data.** If cheap first-person video can teach robots, data collection gets far cheaper than teleoperation.
- **Open models keep coming from NVIDIA.** See its small [Nemotron 3.5 Bolt E4B](/blog/nvidia-nemotron-3-5-bolt-e4b.html) model and the [Mistral and NVIDIA industrial engineering](/blog/mistral-nvidia-ai-industrial-engineering.html) deal.
- **Policy is catching up.** Robot imports are already a trade topic, as in the US [Section 232 robot tariffs](/blog/trump-robot-tariffs-section-232.html), and insurers are pricing robot risk, as with [Tokio Marine's AI robot insurance](/blog/tokio-marine-ai-robot-insurance.html).

## Sources
- [NVIDIA Blog: At CoRL, NVIDIA and partners reveal how robots rehearse delicate work in simulation](https://blogs.nvidia.com/blog/robotics-simulation-advancements-corl/)
- [NVIDIA Research: GR00T 2, scaling robot foundation models](https://research.nvidia.com/labs/gear/gr00t-2/)
- [TPS Report: NVIDIA GR00T 2 reaches 40% zero-shot success on 50 unseen robot tasks](https://tpsreport.news/news/nvidia-gr00t-2-human-video-robot-learning)

## FAQ
### What is NVIDIA GR00T 2?
GR00T 2 is NVIDIA's new robot foundation model, which it calls a world action model. It predicts future camera views and robot actions together and runs on robot arms, dexterous hands and humanoids.

### How is GR00T 2 different from GR00T N1?
Earlier GR00T models were vision-language-action models that turned images and text into actions. GR00T 2 also generates the future video it expects, which NVIDIA says lets it learn physics from human video and transfer skills between robot bodies.

### What is GR00T 2 Turbo?
GR00T 2 Turbo is a faster, smaller version that runs on the robot's own Jetson Thor computer, taking about 124 milliseconds per prediction on a Unitree G1 humanoid, according to NVIDIA.

### Is GR00T 2 open source?
NVIDIA describes GR00T 2 as an open model, and 100,000 hours of its human training video are on Hugging Face. Check NVIDIA's research page for the current availability of model weights and code.
