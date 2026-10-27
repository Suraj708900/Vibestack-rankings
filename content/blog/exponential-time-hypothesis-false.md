title: Exponential Time Hypothesis Is False? OpenAI's Claim, Kakeya and Yang-Mills Explained
keyword: exponential time hypothesis is false
secondary: exponential time hypothesis, exponential time hypothesis eth, openai exponential time hypothesis, openai kakeya conjecture, openai yang mills, local smoothing conjecture, openai math proof, ai math discovery 2026
intent: news
cluster: News
pillar: /category/ai-apis.html
description: OpenAI says an internal model showed the Exponential Time Hypothesis is false and also proved local smoothing and Yang-Mills existence. What is claimed, who will check it, and what is still unproven.
category: ai-apis
cover: us-gYrYa37fAKI
cover_alt: A chalkboard with some writing on it
cover_credit: Photo by Artturi Jalli on Unsplash
cover_source: https://unsplash.com/photos/a-chalkboard-with-some-writing-on-it-gYrYa37fAKI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Exponential Time Hypothesis Is False? OpenAI's Claim
seo_description: OpenAI says its AI showed the exponential time hypothesis is false and proved Kakeya and Yang-Mills results. What is claimed, who checks it, what is unproven.
schema_type: NewsArticle
date: 2026-10-27
published_at: 2026-10-27T08:30:00+05:30
author: Suraj Kumar
---
**Is the exponential time hypothesis false? OpenAI says one of its internal AI models has shown that it is.** On 26 October 2026 the company [announced three results](https://openai.com/index/building-scientific-understanding-with-academic-communities/): a claimed refutation of the Exponential Time Hypothesis (ETH) in computer science, a proof of the local smoothing conjecture in mathematics, and an existence proof for key quantum field theories in physics. None of these has been independently confirmed yet, and the experts brought in to check them say so clearly.

*Everything below describes OpenAI's claims. Independent verification has only just started.*

## What is the Exponential Time Hypothesis?

ETH is a conjecture from 1999 by Russell Impagliazzo, Ramamohan Paturi and Francis Zane. Roughly, it says that 3-SAT, a classic logic puzzle where you must find true/false values that satisfy a formula, cannot be solved in "subexponential" time. Put simply: as the puzzle grows, the time needed must blow up exponentially, with no clever shortcut.

It matters because hundreds of papers assume ETH is true to prove that problems in graph theory, databases, computational biology and other fields cannot be solved quickly, as [The Next Web](https://thenextweb.com/news/openai-exponential-time-hypothesis-false-kakeya-yang-mills) explains. If ETH falls, many of those "this is the best possible" results lose their footing.

## What OpenAI claims

According to OpenAI's GitHub summary, quoted by [The Verge](https://www.theverge.com/ai-artificial-intelligence/1019143/openai-eth-kaseya-science-math-physics), the paper gives a deterministic algorithm that exactly counts the satisfying assignments of fixed-width CNF formulas in subexponential time and polynomial space. Applied to 3-SAT, that would refute ETH.

- **16 October:** the model produced the claimed disproof.
- **17 October:** OpenAI checked it in Lean, a language that verifies proofs by machine.
- **26 October:** the write-up and Lean proof were published on GitHub, at the request of the checking group.

A Lean check confirms that the formal proof follows from its formal statement. Experts still need to confirm that the formal statement really captures ETH and that nothing was lost in translation, which is why human review matters.

## Who will check it

A working group led by **Russell Impagliazzo and Ramamohan Paturi of UC San Diego**, two of ETH's original authors, and **Ryan Williams of MIT** will examine and explain the proof. In an open letter they wrote: "Our involvement should not be taken as certification of the claim. A result of this significance requires careful, independent scrutiny."

Williams said the group signed no non-disclosure agreements and is not being paid. The group asked OpenAI to release its raw data and to fund a conference for the research community, and OpenAI agreed to both, according to The Next Web.

## The other two claims: Kakeya and Yang-Mills

- **Mathematics:** OpenAI says its models proved Christopher Sogge's 1991 local smoothing conjecture for the wave equation in every dimension. That would also settle the Kakeya conjecture and Stein's restriction conjecture in all dimensions. Hong Wang won a Fields Medal this year for resolving Kakeya in three dimensions. Here OpenAI released the model output and a Lean proof directly, as it did with its 6 October release.
- **Physics:** OpenAI says its models produced a mathematically rigorous existence proof for certain four-dimensional quantum field theories with gauge fields and fermions, including quantum chromodynamics (QCD) and a unified completion of the Standard Model. This includes pure Yang-Mills existence, part of one of the Clay Institute's Millennium Prize problems. A group led by Nobel laureate **David Gross**, with Michael Douglas, Arthur Jaffe, Igor Klebanov and Nikita Nekrasov, will shepherd the work, and has chosen not to release the AI material yet.

## Why the release method is controversial

OpenAI says it does not want academic credit and has given $5 million to the Simons Foundation for workshops on AI-produced results. But The Verge notes that OpenAI's own panel of maths advisers recommended, the day before, that AI companies should *not* hand results to selected experts first, citing unequal access, borrowed reputation and biased selection. The ETH group's open letter also asks how credit should be shared between whoever finds a result and the people who check, fix and explain it.

## What it means for you

- **Do not cite it as settled yet.** Students and researchers in India preparing for exams or papers should treat ETH as "claimed refuted, under review" until the working group reports.
- **AI for research is moving fast.** Proof assistants like Lean are becoming the standard way to check AI output. If you build with AI, the same lesson applies at smaller scale: verify output automatically wherever you can, as covered in our guide to [what a coding agent is](/blog/what-is-a-coding-agent.html).
- **The same lab shipped a new model the same day.** OpenAI also launched [GPT-6.1 Terra](/blog/gpt-6-1-terra.html), its cheaper model for agents. For the bigger picture on OpenAI's money and compute, read [OpenAI's reported $30 billion raise](/blog/openai-30-billion-funding-1-25-trillion.html).

## Sources

- [OpenAI: Working with academic communities to build scientific understanding (26 Oct 2026)](https://openai.com/index/building-scientific-understanding-with-academic-communities/)
- [The Verge: OpenAI announces three big science discoveries and a new way to work with academics](https://www.theverge.com/ai-artificial-intelligence/1019143/openai-eth-kaseya-science-math-physics)
- [The Next Web: OpenAI says its AI model has disproved the Exponential Time Hypothesis](https://thenextweb.com/news/openai-exponential-time-hypothesis-false-kakeya-yang-mills)

## FAQ

### Is the exponential time hypothesis false?
OpenAI claims it is. Its internal model produced an algorithm that would solve 3-SAT in subexponential time, and the proof was checked in Lean. It is not yet accepted: a group led by Russell Impagliazzo, Ramamohan Paturi and Ryan Williams is now examining it and says its involvement is not a certification.

### What is the exponential time hypothesis (ETH)?
ETH is a 1999 conjecture that 3-SAT cannot be solved in subexponential time. Researchers use it to show that many other problems cannot be solved quickly, so a refutation would affect a large part of theoretical computer science.

### Does this mean P = NP?
No. Refuting ETH would mean 3-SAT is faster to solve than believed, but subexponential time is still not polynomial time. The claim, even if correct, does not prove P = NP.

### Did OpenAI solve a Millennium Prize problem?
OpenAI says its models proved that pure Yang-Mills theory exists, which is part of a Millennium Prize problem. The physics material has not been released yet and must be checked by experts. OpenAI has said before that it would not claim the prize for an earlier Navier-Stokes result.

### What is the Kakeya conjecture claim?
OpenAI says its model proved the local smoothing conjecture in every dimension, which would settle the Kakeya and Stein restriction conjectures in all dimensions. The model output and Lean proof were released for mathematicians to study.
