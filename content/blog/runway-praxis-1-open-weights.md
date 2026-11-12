title: Runway Praxis-1: Open-Weight Robot Model Released Under Apache 2.0
keyword: runway praxis 1
secondary: praxis-1, runway praxis, runway robotics, world action model, open weight robot model, praxis-1 hugging face, runway praxis 1 kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Runway Praxis-1 is now open weight under Apache 2.0. The 27B robot model learns from video, tops NVIDIA's RoboLab-120 and runs on an RTX 5090.
category: ai-apis
cover: wm-robotic-arm-lab-automation
cover_alt: A robotic arm and laboratory equipment in an automated lab setup
cover_credit: Photo by Shixart1985, CC BY 2.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:Industrial_automation_setup_shows_robotic_arm_and_equipment_for_laboratory_tasks.jpg
cover_license: CC BY 2.0 https://creativecommons.org/licenses/by/2.0
seo_title: Runway Praxis-1: Open-Weight Robot Model, Specs, How to Run
seo_description: Runway Praxis-1 is now open weight under Apache 2.0. The 27B world action model turns video into robot control and runs from H100s down to an RTX 5090.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T11:56:00+05:30
author: Suraj Kumar
---
**Runway Praxis-1, the video company's robot control model, is now available to everyone with open weights under the Apache 2.0 licence, including for commercial use.** Runway [announced the release on 11 November 2026](https://runway.com/news/company-news/praxis-1-is-now-available), two months after it first introduced Praxis-1 in September. It is a 27-billion-parameter "world action model" that predicts video and robot actions together, learned largely from ordinary video rather than expensive robot demonstrations. Weights and code are on Hugging Face and GitHub, and it runs on hardware from data-centre GPUs down to a single RTX 5090.

## What Runway released
- **Open weights plus code.** The weights, inference code and fine-tuning code (full fine-tuning and LoRA) are all Apache 2.0, per [Runway](https://runway.com/news/company-news/praxis-1-is-now-available). The code is at [runwayml/praxis-1-oss on GitHub](https://github.com/runwayml/praxis-1-oss) and the weights are in the [Praxis-1 collection on Hugging Face](https://huggingface.co/collections/runwayml/praxis-1), with native LeRobot support.
- **Where to run it.** Also in vLLM-Omni, with hosted inference on Reactor, and as a trial on Runway Dev.
- **Hardware.** Runway lists H100 and B200 data-centre GPUs, RTX 5090 and RTX PRO 6000 workstation GPUs, and Jetson Thor on the robot itself. [GIGAZINE](https://gigazine.net/gsc_news/en/20261112-praxis-1/) reports an NVFP4-quantised version for the GeForce RTX 5090.
- **Launch partners.** Noble Machines, Standard Bots and Ultra have run it on a legged humanoid, a six-axis industrial arm and a dual-arm warehouse robot.

## Key specs and benchmarks
| Item | Detail |
|---|---|
| Model type | World action model: mixture-of-experts diffusion transformer predicting video and actions |
| Size | 27B parameters |
| Licence | Apache 2.0, commercial use allowed |
| RoboLab-120 (NVIDIA leaderboard) | 46.2% success over 1,200 episodes |
| FLUX 3 Action / Cosmos3 Nano / π0.5 | 42.9% / 36.8% / 28.0% |
| SimplerEnv after fine-tuning on Google's RT-1 robot | 80.0% vs 52.4% for the original RT-1 policy |

All benchmark figures are Runway's own, as published in its announcement.

## Why video pretraining matters
Collecting robot demonstration data is slow and costly, so Runway's bet is that everyday video is the most scalable teacher. It says its research found web video matches teleoperated robot video as pretraining data for policy performance, which means the limit becomes how much general video a model can learn from. A single checkpoint has then adapted to different robots with light fine-tuning, and LoRA lets you adapt it to your own robot, cameras and tasks without retraining the full model.

Runway also frames the open release as part of US physical-AI policy: it is a founding member of the Cosmos Coalition for open world models, working with NVIDIA, and says open weights let hardware makers run, inspect and adapt the model on their own terms.

## What it means for builders
- **The open robot-model field is crowded this month.** Compare it with NVIDIA's [GR00T 2](/blog/nvidia-gr00t-2-robot-model.html), Google DeepMind's partner-only [Gemini Robotics 2.5](/blog/gemini-robotics-2-5.html) and the open [PAN-2 world model](/blog/pan-2-open-world-model-guide.html).
- **Apache 2.0 is the headline.** Unlike partner-only robot models, you can ship a product on Praxis-1 without a separate licence deal.
- **Start in simulation.** If you do not own a robot arm, the LeRobot integration and SimplerEnv-style benchmarks are the cheapest way to test it. Runway points to NVIDIA NeMo Automodel tutorials for post-training.
- Runway's creative tools are listed on our [Runway tool page](/tools/runway.html), and alternatives are on [Runway alternatives](/alternatives/runway.html).

## Sources
- [Runway: Praxis-1 is now available](https://runway.com/news/company-news/praxis-1-is-now-available)
- [GitHub: runwayml/praxis-1-oss](https://github.com/runwayml/praxis-1-oss)
- [Hugging Face: Praxis-1 collection](https://huggingface.co/collections/runwayml/praxis-1)
- [GIGAZINE: Runway unveils Praxis-1](https://gigazine.net/gsc_news/en/20261112-praxis-1/)
- [Humanoid Beat: Runway releases Praxis-1, an open-weight world action model for robots](https://humanoidbeat.com/news/runway-praxis-1-open-weights.html)

## FAQ
### What is Runway Praxis-1?
Praxis-1 is Runway's world action model for robots: a 27B-parameter model that predicts video and robot actions together, pretrained mostly on everyday video. It was introduced in September 2026 and released with open weights on 11 November 2026.

### Is Praxis-1 free for commercial use?
Yes. Runway released the weights, inference code and fine-tuning code under Apache 2.0, which allows commercial use. You still pay for your own GPUs, or for hosted inference if you use it.

### What hardware do I need to run Praxis-1?
Runway lists NVIDIA H100 and B200, RTX 5090 and RTX PRO 6000 workstation cards, and Jetson Thor on the robot. A quantised NVFP4 version is reported for the RTX 5090.

### Runway Praxis 1 kya hai?
Praxis-1 Runway ka open-weight AI model hai jo videos se seekh kar robots ko control karna sikhata hai. Yeh Apache 2.0 licence par free hai, commercial use bhi allowed hai, aur Hugging Face aur GitHub par mil jaata hai.
