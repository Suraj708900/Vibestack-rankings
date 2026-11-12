title: AlphaGenome 2: Google DeepMind's DNA Model Now Predicts Effects in Individual Cell Types
keyword: alphagenome 2
secondary: alphagenome, alphagenome 2 deepmind, alphagenome api, alphagenome 2 paper, alphagenome atlas, google dna ai model, alphagenome kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: AlphaGenome 2 is Google DeepMind's new DNA model. It predicts how genetic variants act in specific cell types and is free for non-commercial research.
category: ai-apis
cover: wm-dna-helix-rendering-raytracing
cover_alt: A blue 3D rendering of a DNA double helix on a black background
cover_credit: Rendering by PantheraLeo1359531, CC0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:DNA-Helix-Rendering_Raytracing_20220603.png
cover_license: CC0 1.0 (public domain) https://creativecommons.org/publicdomain/zero/1.0/
seo_title: AlphaGenome 2: What's New in DeepMind's DNA AI Model
seo_description: AlphaGenome 2 is Google DeepMind's new DNA AI model that predicts how variants act in specific cell types. What changed, the numbers, and who can use the API.
schema_type: NewsArticle
date: 2026-11-12
published_at: 2026-11-12T11:56:00+05:30
author: Suraj Kumar
---
**AlphaGenome 2 is Google DeepMind's next-generation DNA model, and it predicts how genetic variants change gene activity inside specific human cell types rather than across whole tissues.** DeepMind [announced it on 11 November 2026](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/) and says it finds nearly twice as many expression-changing variants as the original AlphaGenome. It was trained on more than 100 million individual cell profiles across 68 tissues. Scientists can use AlphaGenome 2 today for non-commercial research through the AlphaGenome API, with commercial research access in private preview.

## What is new in AlphaGenome 2
- **Cell-type level predictions.** The first AlphaGenome, released last year, predicted variant effects across broad tissues. AlphaGenome 2 is a conditional model: it takes the target tissue, cell type or cell state as an input and predicts for one condition at a time, so it can learn how the same DNA is read differently in, for example, heart muscle cells versus immune cells ([DeepMind](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/)).
- **Bigger training data.** Bulk and single-cell data from human and mouse samples, including over 107 million individual cell profiles.
- **New readout.** It predicts the same readouts as before (gene expression, histone modifications, chromatin accessibility) and adds DNA methylation, which DeepMind says researchers often asked for.
- **Works on unseen states.** Researchers can upload their own single-cell RNA-seq data to adapt it to disease, drug-treatment or developmental states it has not seen, without fine-tuning ([AlphaGenome page](https://deepmind.google/science/alphagenome/)).
- **Fills in missing data.** If a scientist supplies one measurement, such as single-cell gene activity, the model can predict unmeasured ones, such as chromatin accessibility, to help pick the next experiment.

## Key numbers
| Measure | AlphaGenome 1 | AlphaGenome 2 | Source |
|---|---|---|---|
| Expression-changing variants found | Baseline | Nearly 2x | DeepMind |
| Cell-type expression differences explained (within tissues) | ~23% | ~34% | Genomics plc |
| Correct direction of effect at 90% precision (fine-mapped single-cell eQTLs) | 23% | 43% | Genomics plc |
| Linking enhancers to genes >100 kb away (AUPRC) | 0.48 | 0.62 | Genomics plc |
| Training data | Bulk tissue data | 100M+ single-cell profiles, 68 tissues | DeepMind |

The comparison figures come from a [review by Professor Sir Peter Donnelly](https://www.genomics.com/newsroom/alphagenome-2-a-step-change-in-predicting-what-dna-does-and-what-it-might-add-to-drug-discovery---by-professor-sir-peter-donnelly-ceo-genomics), CEO of Genomics plc, summarising DeepMind's paper. He calls it "an impressive step change" but adds that it makes confident predictions for only a small subset of variants, and that how much it adds to existing drug-target evidence is still unknown.

## Who can use it and how
- **Non-commercial research:** available now through the AlphaGenome API, with Colab tutorials for expression conditioning.
- **Commercial research:** private preview only.
- **Coming soon:** DeepMind says AlphaGenome 2 "Skills" will arrive in Google Antigravity, its agentic development platform.
- **Not a diagnostic tool:** coverage such as [The Neuron](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-thursday-november-12-2026/) notes it is not approved for clinical diagnosis. It is a research tool for ranking which variants to study.
- Genomics plc says it plans to offer AlphaGenome 2 through its Mystra platform for partners.

## Why it matters
Almost every cell carries the same DNA, but each cell type switches different genes on and off, so a variant can matter in one cell and do nothing in another ([The Verge](https://www.theverge.com/ai-artificial-intelligence/1031524/google-deepmind-alphagenome-2-genetic-ai-model)). Most disease-linked variants sit in the non-coding parts of the genome that control those switches, which is why a cell-level view helps researchers narrow down the cause of a genetic signal faster and cheaper than testing everything in the lab.

## What it means for builders
- If you build tools for labs or biotech teams, the API is the interesting part: it turns cell atlases into a service you can query, and the planned Antigravity Skills point to agents that run genomics analysis steps.
- AI for science is moving fast this month. See our coverage of [Deep Principle's open-weight Hydrogen-1 science model](/blog/deep-principle-hydrogen-1-open-weight-science-model.html), [Warp Sciences' AI chemistry labs](/blog/warp-sciences-215-million-ai-chemistry-labs.html) and DeepMind's [AlphaProof Code verifying Signal](/blog/alphaproof-code-signal.html).
- For general model APIs you can try for free, browse [/free-apis/llm/](/free-apis/llm/).

## Sources
- [Google DeepMind: AlphaGenome 2, deciphering how cells read DNA](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/)
- [Google DeepMind: AlphaGenome overview page](https://deepmind.google/science/alphagenome/)
- [The Verge: Google's AlphaGenome 2 zooms in on the cellular roots of disease](https://www.theverge.com/ai-artificial-intelligence/1031524/google-deepmind-alphagenome-2-genetic-ai-model)
- [Genomics plc: AlphaGenome 2, a step change in predicting what DNA does](https://www.genomics.com/newsroom/alphagenome-2-a-step-change-in-predicting-what-dna-does-and-what-it-might-add-to-drug-discovery---by-professor-sir-peter-donnelly-ceo-genomics)

## FAQ
### What is AlphaGenome 2?
It is Google DeepMind's second-generation DNA sequence model, announced on 11 November 2026. It reads up to a million letters of DNA and predicts how genetic variants affect gene activity and other molecular readouts in specific human cell types and states.

### Is AlphaGenome 2 free?
It is available for non-commercial research through the AlphaGenome API. Commercial research use is in private preview, and DeepMind has not published commercial pricing.

### How is AlphaGenome 2 different from AlphaGenome?
The original predicted effects across broad tissues. AlphaGenome 2 predicts for individual cell types and states, was trained on over 100 million single-cell profiles, adds DNA methylation, and identifies nearly twice as many expression-changing variants, according to DeepMind.

### AlphaGenome 2 kya hai?
AlphaGenome 2 Google DeepMind ka naya AI model hai jo DNA padhkar batata hai ki koi genetic badlav kis khaas cell type mein genes ko kaise badalta hai. Yeh research ke liye hai, bimari ki jaanch (diagnosis) ke liye nahi, aur non-commercial research ke liye API se milta hai.
