title: Gemini Robotics 2.5: DeepMind's Robot Model Hits 96% in a Mercedes-Benz Pilot
keyword: gemini robotics 2.5
secondary: gemini robotics 2.5 physical intelligence, gemini robotics, asimov-jailbreak benchmark, apptronik apollo 2 mercedes, gemini robotics er, gemini robotics 2.5 kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Gemini Robotics 2.5 is Google DeepMind's new robot AI model. It scored 96% in a Mercedes-Benz factory pilot and ships with an open safety benchmark.
category: ai-apis
cover: us-sz1CHL7Pky0
cover_alt: A blue industrial robot arm working on a factory line
cover_credit: Photo by Homa Appliances on Unsplash
cover_source: https://unsplash.com/photos/blue-industrial-robot-arm-in-factory-sz1CHL7Pky0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Gemini Robotics 2.5: What's New, Mercedes Pilot, Safety
seo_description: Gemini Robotics 2.5 is DeepMind's new robot AI model. What changed, the 96% Mercedes-Benz factory pilot, the ASIMOV-Jailbreak benchmark and who can use it.
schema_type: NewsArticle
date: 2026-11-11
published_at: 2026-11-11T12:10:00+05:30
author: Suraj Kumar
---
**Gemini Robotics 2.5 is Google DeepMind's newest vision-language-action (VLA) model, the part of its robot AI that turns instructions and camera input into hand and arm movements.** DeepMind [announced it on 10 November 2026](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) and says it is its most capable robot model so far. In a pilot on live Mercedes-Benz production lines, Apptronik's Apollo 2 humanoid sorted car parts with a 96% success rate. The model is rolling out to DeepMind's robotics partners only, so there is no public API or price yet.

## What Google DeepMind announced
DeepMind's robot stack has two layers. **Gemini Robotics ER** (embodied reasoning) looks at live video and plans the steps. **Gemini Robotics** is the action model that moves the robot, and that is the part now at version 2.5. DeepMind tested it on more than 200 different tasks, such as serving food with tongs, tying a bow on a gift box and pipetting liquid.

| Claim (DeepMind's own testing) | Figure |
|---|---|
| Success rate vs previous baselines | 30% to 100% higher, depending on task type |
| Speed | Tasks finished 20% to 30% faster |
| Mercedes-Benz kitting pilot | 96% success rate |
| Safe task completion near obstacles | Up 33% with the new safety guidance |
| Safe task completion near people | Up 43% |
| Jailbreak resistance on ASIMOV-Jailbreak | 99.5% for Gemini 4 Argon, vs 82% for Gemini Robotics ER 2 |
| Availability | Rolling out to robotics partners; no public API announced |

All of these numbers come from DeepMind's own evaluations. No independent group has repeated them yet.

## The Mercedes-Benz factory pilot
DeepMind worked with Apptronik and Mercedes-Benz to put Apollo 2 humanoids on active production lines in Kecskemét, Hungary, and Sindelfingen, Germany. The job was **kitting**: taking metal brackets out of bulk bins and placing them into trays in the exact order each car on the line needs. Gemini Robotics ER kept track of the workflow, and Gemini Robotics 2.5 controlled the hands and arms. Apollo 2 uses a five-finger hand with 22 degrees of freedom.

96% is a strong result for a general-purpose robot, but it is not yet factory-grade. DeepMind director Kanishka Rao said, according to [Ars Technica](https://arstechnica.com/google/2026/11/deepmind-reveals-gemini-robotics-2-5-and-open-safety-benchmark-asimov-jailbreak/), that closing the last 4% will be a "steep road". Robotics head Carolina Parada said the team is choosing breadth over perfect scores in a single task. A robot programmed for one job can still beat it on that job.

## Safety: steering and a new jailbreak benchmark
The new model uses "inference-time reasoning guidance" to steer around hazards as it moves, which DeepMind compares to the safety classifiers around Gemini's text answers. DeepMind is also releasing **ASIMOV-Jailbreak** as open source. It has hundreds of prompts that hide unsafe requests inside normal-looking tasks across dozens of scenes, so other labs can test whether a robot can be tricked into doing something dangerous.

## How Gemini 4 Argon helped train it
Real robot training data is scarce. DeepMind says [Gemini 4 Argon](/blog/gemini-4-carbon.html) acted as a "simulation engine": from one real camera scene it can generate thousands of varied practice runs and a digital twin of the scene. Researchers combined those with real demonstrations and also used Argon to work out why a task failed from video. It is a similar idea to [Genie 4](/blog/genie-4.html), DeepMind's world model: simulate first, then act.

## What it means for builders
- **You cannot call it yet.** Gemini Robotics 2.5 is for DeepMind's hardware partners. If you build agents in software, the models you can use today are in our [free LLM APIs list](/free-apis/llm/) and our [Gemini 4 Carbon explainer](/blog/gemini-4-carbon.html).
- **Other robot models are coming fast.** NVIDIA is building its own robot foundation model; see our [GR00T 2 explainer](/blog/nvidia-gr00t-2-robot-model.html). Robots sold by the hour, like [Tutor Intelligence's](/blog/tutor-intelligence-75-million-series-b.html), show the business side.
- **Borrow the safety idea.** ASIMOV-Jailbreak tests disguised harmful requests. If your agent controls real tools such as payments, email or files, test it with disguised harmful prompts too, not just obvious ones.

## Timeline
| Date | Event |
|---|---|
| Earlier in 2026 | DeepMind brings whole-body control to many robot types, including humanoids |
| 10 November 2026 | Gemini Robotics 2.5 and ASIMOV-Jailbreak announced; rollout to partners begins |

## Sources
- [Google DeepMind: Gemini Robotics 2.5 accelerates real-world general dexterity](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)
- [Ars Technica: DeepMind reveals Gemini Robotics 2.5 and open safety benchmark ASIMOV-jailbreak](https://arstechnica.com/google/2026/11/deepmind-reveals-gemini-robotics-2-5-and-open-safety-benchmark-asimov-jailbreak/)
- [The Robotics Media: Apptronik's Apollo 2 hits 96% on Mercedes-Benz line](https://theroboticsmedia.com/article/apptronik-apollo-2-gemini-robotics-2-5-mercedes-benz)

## FAQ
### What is Gemini Robotics 2.5?
Gemini Robotics 2.5 (Gemini Robotics 2.5 kya hai, in simple words) is Google DeepMind's AI model that controls a robot's arms and hands. It takes a plan from Gemini Robotics ER and live camera input and turns them into movements. It was announced on 10 November 2026.

### Can developers use Gemini Robotics 2.5?
Not publicly yet. DeepMind says it is rolling out to its robotics partners, and it has not announced a public API, pricing or an India launch.

### What did Gemini Robotics 2.5 do at Mercedes-Benz?
In a proof of concept at plants in Hungary and Germany, Apptronik's Apollo 2 humanoid used the model to sort metal car parts from bins into vehicle-specific trays, with a 96% success rate according to DeepMind.

### What is the ASIMOV-Jailbreak benchmark?
It is an open-source set of hundreds of prompts that hide unsafe requests inside robot tasks. DeepMind says Gemini 4 Argon resisted 99.5% of them, up from 82% for Gemini Robotics ER 2.
