title: Formal Verification AI Startup &Truth Raises $70M to Prove Code Is Safe
keyword: formal verification ai
secondary: andtruth, &truth formal verification, formal verification of ai generated code, ai code verification, lean theorem prover software, veri-coding, harmonic aristotle verification
intent: news
cluster: News
pillar: /blog/best-ai-coding-agents.html
description: &Truth came out of stealth with $70M in seed funding to use AI for formal verification, mathematically proving that code in any language is safe and correct.
category: coding-agents
cover: us-5mZ_M06Fc9g
cover_alt: Written equations on a brown wooden board
cover_credit: Photo by Roman Mager on Unsplash
cover_source: https://unsplash.com/photos/written-equations-on-brown-wooden-board-5mZ_M06Fc9g?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Formal Verification AI: &Truth Raises $70M Seed Round
seo_description: Formal verification AI startup &Truth raised $70M in seed funding to mathematically prove AI-written and legacy code is safe, building on the Lean prover.
schema_type: NewsArticle
date: 2026-10-30
published_at: 2026-10-30T16:45:00+05:30
author: Suraj Kumar
---
**Formal verification AI got a big new player on 29 October 2026: &Truth, a public benefit corporation based in Palo Alto and Singapore, came out of stealth with $70 million in seed funding to build what it calls a "universal verification machine" that reads code in any programming language and mathematically proves it is safe, secure and correct.** The company says the proofs can be checked independently by anyone ([&Truth](https://andtruth.com/press/andtruth-emerges-from-stealth/), [BusinessWire](https://www.businesswire.com/news/home/20261029287395/en/Truth-Emerges-From-Stealth-Pioneering-the-Universal-Verification-Machine-for-Code)).

## What happened

&Truth was founded in early 2026 and says its seed money came from "formative AI safety and venture capital leaders", without naming the investors in its announcement. It is led by co-CEOs Clark Barrett, a Stanford computer science professor who leads the cvc5 automated reasoning engine, and Chris Hsu, formerly of Kilometre Capital and Citadel. Ilya Sergey of the National University of Singapore is co-founder and chief science officer, and Lean 4 co-architect Sebastian Ullrich is on the team. The company plans to release its foundation libraries as open source and works with the Lean Focused Research Organization.

Wired framed the launch as part of a wider rush into software verification as AI writes more code than humans can review, and noted that rival Harmonic has raised $295 million and says its Aristotle agent can verify C code and Verilog hardware designs ([Wired](https://www.wired.com/story/software-verification-is-the-hot-new-answer-to-the-ai-safety-crisis/), [SiliconReport](https://www.siliconreport.com/truth-raises-70m-to-verify-any-programming-language)).

## What is formal verification, in plain words

Testing checks that code works for the inputs you tried. Formal verification writes down exactly what the code must do (a specification) and then proves, like a maths theorem, that it does so for every possible input, under stated assumptions. It has been used for decades on aircraft software, chips and cryptography, but writing proofs by hand is slow and needs rare experts. &Truth's pitch is that AI can now speed up proof writing dramatically, and that its own proof automation speeds it up again. Those speed claims ("100x or more") are the company's own and have not been independently tested.

| | Testing and code review | Formal verification |
| --- | --- | --- |
| What it checks | Chosen examples and human reading | Every input, against a precise spec |
| Guarantee | "No bugs found so far" | "Meets this spec, under these assumptions" |
| Main cost | Time for tests and reviewers | Writing specs and proofs (what AI aims to cut) |
| Weak spot | Misses untested cases | Wrong or incomplete spec, hardware faults |

## Why this matters for AI coding

Vibe coding and coding agents produce code fast, and most of it ships after a quick look. &Truth's co-founder Chris Hsu put it as "even 99% safe is certainly broken" in an era of AI-powered attackers. The company also talks about a "specification factory" that turns business requirements into formal specs, which is the hard part in practice. In our view this is the right problem, but the specification is where things will go wrong: a proof only shows code matches the spec, so a missing requirement is still a bug. Expect the first real users to be security-critical teams, not weekend projects.

This follows Anthropic's own work using Claude to [formally prove 123 open-source libraries crash-free under set conditions](/blog/anthropic-claude-formal-verification-123-libraries.html), so verification is quickly becoming a standard part of the AI coding stack.

## What it means for builders

- Proofs are not here for most apps yet. Until then, run our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) before every launch.
- Pick coding agents that write tests and explain changes; compare them in our [best AI coding agents](/blog/best-ai-coding-agents.html) list.
- New to AI coding? Start with [how to vibe code an app](/blog/how-to-vibe-code-an-app.html) or the Hinglish explainer [vibe coding kya hai](/blog/vibe-coding-kya-hai.html).

## Sources

- [&Truth: &Truth emerges from stealth](https://andtruth.com/press/andtruth-emerges-from-stealth/)
- [BusinessWire: &Truth press release](https://www.businesswire.com/news/home/20261029287395/en/Truth-Emerges-From-Stealth-Pioneering-the-Universal-Verification-Machine-for-Code)
- [Wired: The math that could save vibe coding from itself](https://www.wired.com/story/software-verification-is-the-hot-new-answer-to-the-ai-safety-crisis/)
- [SiliconReport: &Truth raises $70M to verify any programming language](https://www.siliconreport.com/truth-raises-70m-to-verify-any-programming-language)

## FAQ

### What is formal verification in AI?
Formal verification means writing a precise specification of what software must do and mathematically proving the code meets it for every input. AI is now used to write those proofs faster, and in &Truth's case also the specifications.

### How much did &Truth raise?
&Truth says it raised $70 million in seed capital. It did not name its investors in the launch announcement.

### Kya AI generated code ko formally verify kiya ja sakta hai?
Haan, yahi &Truth aur Harmonic jaise startups ka goal hai. Lekin proof sirf yeh dikhata hai ki code spec se match karta hai, isliye spec galat ho to bug reh sakta hai. Abhi yeh technology early stage mein hai.

### Is &Truth open source?
&Truth says it builds on the open-source Lean prover and CSLib and intends to release its foundational libraries as open source. Its main product is not yet publicly available.
