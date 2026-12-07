title: FlashProve: Anthropic's Open-Source Tool to Prove an AI Reply Came From a Specific Model
keyword: flashprove
secondary: anthropic flashprove, provable inference, zero knowledge proof ai inference, zkml, zksnark llm, verify ai model output, anthropic provable inference, llama 4 maverick proof, flashprove kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: FlashProve is Anthropic's open-source prototype that proves a reply came from a committed model without revealing weights. Speed, proof size and limits.
category: ai-apis
cover: us-fzPusoj22AY
cover_alt: A padlock resting on top of a green circuit board
cover_credit: Photo by Sasun Bughdaryan on Unsplash
cover_source: https://unsplash.com/photos/a-padlock-on-top-of-a-circuit-board-fzPusoj22AY?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: FlashProve: Anthropic's Provable Inference Tool Explained
seo_description: FlashProve is Anthropic's open-source prototype that proves a reply came from a committed model without revealing weights. Speed, proof size and limits.
schema_type: NewsArticle
date: 2026-11-04
published_at: 2026-11-04T12:10:00+05:30
author: Suraj Kumar
---
**FlashProve is an open-source research prototype from Anthropic that can prove a reply really came from one specific AI model, without revealing the model's weights.** Anthropic published it on 2 November 2026 under the Apache 2.0 licence, together with a technical report, a protocol specification and Lean proofs. In the test, a single H100 GPU produced these "provable inference" proofs for Llama 4 Maverick at about 110 tokens per second, and a normal computer can check each proof in about 17 seconds. It is early research, not a product, and the limits below matter.

## What FlashProve does
Today, when you send a prompt to an AI service, you cannot check which model answered. A routing service could quietly swap in a cheaper model, or an attacker who has broken into a server could change the text. FlashProve tries to fix this with a zero-knowledge proof (a "zkSNARK"), a short cryptographic certificate that a computation was done correctly.

Anthropic describes two phases:
- **Offline commitment:** the model provider publishes a short fingerprint of its exact weights. The weights stay hidden.
- **Online proofs:** for each request, the provider produces a proof file that says "the committed model produces these output tokens for this prompt".

Anyone with the commitment, the prompt and the reply can check the proof on a CPU, without the weights and without a GPU. If the reply came from a different model, the check fails.

## The numbers Anthropic reports
These come from Anthropic's own tests on Llama 4 Maverick (a 400-billion-parameter mixture-of-experts model from Meta, in a public 4-bit version) on one H100 GPU:
- **Speed:** about 110 tokens per second of proving, in batches of 24 requests.
- **Proof size:** about 18.8 MB per 1,024-token request, and a one-time commitment of about 6.5 MB for the verifier.
- **Checking time:** 17 seconds on 24 CPU threads, or 21 seconds on one thread.
- **Cost of proving:** roughly 70 to 95 times the GPU time that vLLM, a common open-source inference engine, needs for the same requests.
- **Setup:** about 39 minutes once per model. The commitment is good for roughly 16 million requests before the provider must commit again.

For comparison, Anthropic says an earlier open-source proof of the same model (VerInf) ran at about 0.02 tokens per second, and that a commercial system, Attestable, reports 53 to 77 tokens per second on a different, 31-billion-parameter model but has not released its code.

## Why it matters
Anthropic lists four uses for this kind of proof:
- **Tamper detection:** a company could require a valid proof for every response, so a compromised server or a substituted model cannot hide among genuine replies.
- **Model verification for evaluators and customers:** outside testers could confirm that the model they tested is the model being served, and customers of a reseller could confirm the model they paid for.
- **Text provenance:** a developer could show that code was really scanned by a named model, not a cheaper one.
- **Regulation:** a regulator could check that a provider serves only approved models, or that hardware is serving inference, without seeing the weights.

The release also connects to Anthropic's own safety plans. Its Frontier Safety Roadmap promised a prototype of "provable inference" by 30 September 2026. Anthropic says it met that goal through a separate project that signs its inference traffic and recomputes it on a trusted server, and that FlashProve pursues the same aim by a different method. It has also renamed the goal "inference verification".

## Limits you should know about
Anthropic is clear that this is intermediate research. Its post and the GitHub page list these limits:
- **Short context:** it currently proves contexts of up to 1,024 tokens, far below a normal chat or coding session.
- **Greedy decoding and an integer model:** the proof covers an integer version of the weights and the model's single most likely token each time. A floating-point run or sampled output can drift from what is proved.
- **Mixture-of-experts only:** the architecture is not hidden, and the design relies on MoE models for its speed.
- **No side-channel protection:** measuring how long a proof takes could leak information about the weights.
- **Not all code is formally proved:** the Lean verifier has machine-checked soundness, but the fast C++ verifier and the GPU prover are tested, not proved.
- **Unmaintained:** the [FlashProve GitHub repository](https://github.com/anthropics/FlashProve) is labelled "Not maintained", so treat it as something to learn from, not to deploy.

Claude was used to write much of the system and its protocol specification, which is why Anthropic gives auditable Lean statements for the security claims.

## What this means for builders
If you resell or route model calls, proofs like these could one day let customers check that you served the model you advertised. Today the overhead (about two orders of magnitude) and the 1,024-token limit rule it out for production. Watch it if you build AI gateways, evaluation tools or audit tooling. For context on why verification is getting attention, read about [Anthropic's formal proofs of 123 open-source libraries](/blog/anthropic-claude-formal-verification-123-libraries.html) and the [&Truth formal verification funding](/blog/andtruth-formal-verification-ai-funding.html). For the AI-gateway angle, see the [OpenAI usage policy update on model routers](/blog/openai-usage-policy-update-model-routers.html). Our [Anthropic Aegis Act explainer](/blog/anthropic-aegis-act-draft-ai-safety-bill.html) covers the regulation side.

## Related reading
- [Anthropic used Claude to formally prove 123 open-source libraries](/blog/anthropic-claude-formal-verification-123-libraries.html)
- [&Truth raises $70M for formal verification of code](/blog/andtruth-formal-verification-ai-funding.html)
- [OpenAI usage policy: model routers and AI gateways](/blog/openai-usage-policy-update-model-routers.html)
- [Anthropic's draft AI safety bill (AEGIS Act)](/blog/anthropic-aegis-act-draft-ai-safety-bill.html)

## Sources
- [Anthropic: Progress on provable inference for large language models](https://www.anthropic.com/research/provable-inference)
- [GitHub: anthropics/FlashProve](https://github.com/anthropics/FlashProve)
- [Anthropic: FlashProve technical report (PDF)](https://assets.claude.com/a492b1fea80e6dcfe4e908ed77bd44961f8c02c2.pdf)
- [TechCrunch: Anthropic is working on a system to prove AI models' identity](https://techcrunch.com/2026/11/03/anthropic-is-working-on-a-system-to-prove-ai-models-identity/)
- [Mint: What is FlashProve?](https://www.livemint.com/ai/what-is-flashprove-anthropic-s-open-source-tool-to-prove-which-ai-model-generated-a-response-11793771819498.html)

## FAQ
### What is FlashProve?
FlashProve is Anthropic's open-source research prototype for provable inference. It produces a cryptographic proof that a set of output tokens came from a specific committed model, without revealing the model's weights.

### Is FlashProve ready to use in production?
No. Anthropic calls it an intermediate research prototype, it proves contexts of only up to 1,024 tokens, and its GitHub repository is marked "Not maintained".

### How fast is FlashProve?
Anthropic reports about 110 tokens per second of proving for Llama 4 Maverick on one H100, with proofs of about 18.8 MB per request. That is roughly 70 to 95 times the GPU time of plain inference with vLLM.

### Does FlashProve reveal a model's weights?
No. The proof is zero-knowledge, so the verifier learns nothing about the weights. The model's architecture is not hidden, though, and side-channel attacks such as timing are out of scope.

### Can I verify a Claude or ChatGPT reply with FlashProve?
Not today. The demo covers Llama 4 Maverick, and Anthropic says its own inference signing is a separate project. FlashProve shows the idea can scale, but it is not a tool for checking Claude or ChatGPT replies.

### FlashProve kya hai?
FlashProve Anthropic ka open-source research prototype hai (2 November 2026). Yeh cryptographic proof banata hai ki ek AI reply kisi khaas committed model se hi aaya, aur model ke weights chhupe rehte hain. Abhi yeh sirf research stage mein hai.
