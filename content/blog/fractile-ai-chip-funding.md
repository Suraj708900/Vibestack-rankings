title: Fractile AI Chip Funding: $720M Series C at a $7 Billion Valuation, Backed by the UK
keyword: fractile ai chip
secondary: fractile ai, fractile funding, fractile ai valuation, fractile series c, fractile chip architecture, fractile chips uk, fractile ai stock, fractile kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: Fractile AI chip startup raised a $720M Series C at a $7B valuation with UK Sovereign AI backing. How its stacked DRAM chip works and when it ships.
category: ai-apis
cover: us-bN5XdU-bap4
cover_alt: A close-up tilt-shift photo of a green computer motherboard
cover_credit: Photo by Chris Ried on Unsplash
cover_source: https://unsplash.com/photos/tilt-shift-photography-of-green-computer-motherboard-bN5XdU-bap4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Fractile AI Chip Funding: $720M Series C, $7B Valuation
seo_description: Fractile AI chip startup raised a $720M Series C at a $7B valuation, backed by the UK Sovereign AI fund. How its stacked DRAM chip works and when it ships.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T08:25:00+05:30
author: Suraj Kumar
---
**Fractile, the British AI chip startup, has raised a $720 million Series C at a $7 billion post-money valuation.** The UK government announced on 11 November 2026 that its Sovereign AI Venture Fund and the British Business Bank are in the round, which it describes as "worth more than £500 million" at a valuation of "over £5 billion". Fractile is building inference chips that stack DRAM memory directly on top of the processor, and says the money will let it ship its first chips and systems next year. Here is what was announced, how the design differs from Nvidia-style chips, and why it matters if you pay for AI inference.

## What was announced
- **The round:** investor Georgian, which took part, puts it at $720 million at a $7 billion post-money valuation, led by Thrive Capital, Founders Fund, Lightspeed and Redpoint. New investors include Dragoneer, DST Global, BlackRock, T. Rowe Price and CapitalG; Accel, Conviction and Felicis returned ([Georgian](https://georgian.io/posts/why-georgian-invested-in-fractile)).
- **UK state backing:** the [GOV.UK announcement](https://www.gov.uk/government/news/sovereign-ai-and-british-business-bank-invest-in-british-firm-developing-the-next-generation-of-ai-hardware) says Sovereign AI and the British Business Bank invested, without giving their amounts. AI Minister Kanishka Narayan said Britain "needs to build more of the technology that powers" AI.
- **Valuation check:** [TechCrunch](https://techcrunch.com/2026/11/11/with-720m-round-britains-fractile-gets-a-leg-up-in-the-race-for-ai-chips/) notes the $7 billion figure was also reported by the Financial Times and a Reuters source, in line with the government's "over £5 billion".
- **Timing:** CEO Walter Goodwin wrote on LinkedIn that the funding will let Fractile "ship [its] first chips and systems next year", per TechCrunch. Georgian says a platform ramp is targeted for the second half of 2027.

## Key facts at a glance
| Item | Detail | Source |
|---|---|---|
| Round | Series C, $720M (gov: "more than £500 million") | Georgian, GOV.UK |
| Valuation | $7B post-money (gov: "over £5 billion") | Georgian, GOV.UK |
| Lead investors | Thrive Capital, Founders Fund, Lightspeed, Redpoint | Georgian, TechCrunch |
| UK public investors | Sovereign AI Venture Fund, British Business Bank | GOV.UK |
| Based in | London and Bristol | GOV.UK |
| Founded | 2022, by Walter Goodwin (Oxford Robotics Institute PhD) | Georgian |
| Product | Inference chips and systems with DRAM stacked on the logic | Georgian, TechCrunch |
| First chips | "Next year" (2027); platform ramp targeted H2 2027 | TechCrunch, Georgian |
| UK commitment | £100M over three years, incl. a Bristol test facility | Georgian |

## How the Fractile chip works
When a model writes each token, the chip has to pull model weights and context from memory. Most of the time the processor is waiting on that memory, not computing. Today's options trade one problem for another: high-bandwidth memory (HBM), used by GPUs, holds a lot but cannot feed the chip fast enough for very fast generation, while on-chip SRAM, used by some speed-focused chips, is very fast but holds only a small part of a large model.

Fractile's answer, as Georgian describes it, is to stack ordinary DRAM directly on top of the logic die with advanced packaging. The aim is much higher bandwidth than HBM and much more capacity than SRAM, so large models with long contexts can run fast without splitting them over many chips. Fractile also builds its own compiler and software stack. Fractile claims models run at about 40 tokens per second on conventional chips and says it wants frontier models served "more than an order of magnitude faster" at a fraction of the cost. These are the company's goals; no production chip has shipped yet, so there are no independent benchmarks.

| Approach | Strength | Weakness |
|---|---|---|
| GPU + HBM | Large memory capacity, mature software | Memory bandwidth limits tokens per second |
| On-chip SRAM chips | Very high bandwidth | Small capacity, many chips per model |
| Fractile stacked DRAM (planned) | Aims for both high bandwidth and high capacity | Unproven until silicon ships in 2027 |

## Why it matters
Inference, not training, is now the main AI cost. Georgian cites estimates that inference made up about two thirds of AI compute in 2026. Agents and reasoning models produce far more tokens per task than chat, so faster and cheaper tokens directly cut what businesses pay. Fractile joins well-funded chip challengers like Etched and Axelera, per TechCrunch, and it fits the UK's push for "sovereign" AI hardware: in June 2026 the government's AI Hardware Plan set aside £150 million to buy inference chips from British firms, according to Georgian.

For memory supply it is also a bet on DRAM rather than scarce HBM, a theme we covered in our [memory chip shortage outlook](/blog/memory-chip-shortage-2027.html).

## What it means for builders
Nothing changes for your stack today: Fractile has no cloud API or chip you can buy yet. But the direction is clear, and you can already use fast-inference providers built on custom silicon:
- Try speed-focused hosts like [Groq](/t/groq.html) and [Cerebras](/t/cerebras.html), or compare free tiers on our [free LLM API list](/free-apis/llm/).
- Google is attacking the same problem with new TPUs; see [Google TPU 8i Max and TPU 8tx](/blog/google-tpu-8tx-tpu-8i-max.html).
- For the investing side of the chip race, read [AI chip stocks explained](/blog/ai-chip-stocks-explained.html). Fractile is private, so it has no stock you can buy.

## Timeline
- **2022:** Walter Goodwin founds Fractile.
- **Late 2023:** the team concludes memory capacity will limit speed-only designs and moves to stacked DRAM (Georgian).
- **June 2026:** UK AI Hardware Plan names Fractile among British AI hardware firms (Georgian).
- **11 Nov 2026:** $720M Series C announced with UK Sovereign AI and British Business Bank backing.
- **2027:** first chips and systems planned; platform ramp targeted for the second half.

## Sources
- [GOV.UK: Sovereign AI and British Business Bank invest in Fractile](https://www.gov.uk/government/news/sovereign-ai-and-british-business-bank-invest-in-british-firm-developing-the-next-generation-of-ai-hardware)
- [TechCrunch: With $720M round, Britain's Fractile gets a leg up in the race for AI chips](https://techcrunch.com/2026/11/11/with-720m-round-britains-fractile-gets-a-leg-up-in-the-race-for-ai-chips/)
- [Georgian: Why Georgian invested in Fractile](https://georgian.io/posts/why-georgian-invested-in-fractile)
- [Sifted: Fractile raises Series C, filings show](https://sifted.eu/articles/exclusive-fractile-series-c)

## FAQ
### What is Fractile AI?
Fractile is a London and Bristol based startup, founded in 2022, that designs chips and full systems for running AI models (inference). Its design stacks DRAM memory on top of the processor to move data faster, with its own compiler and software.

### What is Fractile's valuation?
Georgian, an investor in the round, says $7 billion post-money after the $720 million Series C. The UK government describes it as "over £5 billion".

### Can I buy Fractile stock or use its chips?
No. Fractile is a private company, so there is no public stock, and it has not shipped production chips yet. It plans to deliver its first chips and systems in 2027.

### Fractile kya hai?
Fractile ek British AI chip startup hai jo AI models ko tez aur sasta chalane wale inference chips bana raha hai. Isne 11 November 2026 ko UK sarkar ke Sovereign AI fund ke saath $720 million jutaye, aur pehle chips 2027 mein aane ki ummeed hai.
