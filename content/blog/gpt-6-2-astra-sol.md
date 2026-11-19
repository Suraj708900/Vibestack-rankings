title: GPT-6.2 Astra and Sol: OpenAI's New Models, Pricing, Benchmarks and Safety Limits
keyword: gpt 6.2 astra
secondary: gpt 6.2, gpt 6.2 sol, gpt 6.2 astra pricing, gpt 6.2 sol pricing, gpt 6.2 astra benchmarks, gpt 6.2 astra vs fable 5.2, gpt 6.2 sol vs 6.1 sol, gpt 6.2 kya hai
intent: news
cluster: News
pillar: /category/ai-apis.html
description: OpenAI released GPT-6.2 Astra for hard professional work and GPT-6.2 Sol for everyday tasks, with Astra API prices 20% lower than GPT-6 Astra and tighter cyber safeguards.
category: ai-apis
cover: wm-san-francisco-business-district-2022
cover_alt: View from Pioneer Park over trees to the San Francisco financial district towers and the Bay Bridge on a grey day
cover_credit: Photo by Dietmar Rabich, CC BY-SA 4.0, via Wikimedia Commons
cover_source: https://commons.wikimedia.org/wiki/File:San_Francisco_(CA,_USA),_Pioneer_Park,_Blick_auf_den_Business_District_--_2022_--_0885.jpg
cover_license: CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0
seo_title: GPT-6.2 Astra and Sol: Pricing, Benchmarks, Access
seo_description: GPT-6.2 Astra and Sol explained: API pricing, who gets access in ChatGPT Work and Codex, OpenAI's benchmark claims and the new safety limits on cyber requests.
schema_type: NewsArticle
date: 2026-11-19
published_at: 2026-11-19T08:30:00+05:30
author: Suraj Kumar
---
**GPT-6.2 Astra is OpenAI's new frontier model for the hardest professional, coding and research work, and GPT-6.2 Sol is its cheaper everyday model for writing, coding and multi-step agents.** OpenAI [announced both models](https://openai.com/index/introducing-gpt-6-2-astra-sol) this week and made them available in ChatGPT Work, Codex and the API. Astra's API token prices are 20% lower than GPT-6 Astra's, while Sol keeps GPT-6.1 Sol's prices. The [system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) also says Astra is the first model OpenAI has released that meets its "High" threshold for AI self-improvement. Here is what is new, what it costs and what to check before you switch.

## What happened

OpenAI is splitting its lineup into two clear choices. **Astra** is for long, demanding work such as complex codebase changes, scientific analysis, financial models and polished slides or documents. **Sol** is for everyday work and agents, where speed and cost matter more. OpenAI says both models finish demanding tasks with fewer output tokens, so paid ChatGPT users can do more within their usage limits.

## Pricing and availability

| Model | Input (per 1M tokens) | Cached input | Output | Where |
| --- | --- | --- | --- | --- |
| `gpt-6.2-astra` | $8.00 | $0.40 | $40.00 | API, ChatGPT Work, Codex |
| `gpt-6.2-sol` | $2.00 | $0.10 | $10.00 | API, ChatGPT Work, Codex |

Astra prices come from OpenAI's announcement; Sol prices are GPT-6.1 Sol's, which OpenAI says Sol keeps, as listed by [The Artificial Brief](https://www.theartificialbrief.io/p/daily-ai-news-11182026). Check the [OpenAI pricing page](https://developers.openai.com/api/docs/pricing) for long-context rates before you budget.

In ChatGPT, both models are available to Plus, Pro, Enterprise and Edu users in ChatGPT Work and Codex. Enterprise and Edu users get access once their workspace admin turns it on. Pro 500 subscribers can use the faster "Ultrafast" mode with either model, and Pro 200 subscribers get Ultrafast for Sol. In the API, Ultrafast is available for both at launch.

## What OpenAI claims (its own benchmarks)

All figures below are OpenAI's own and have not been independently reproduced.

- **Agents' Last Exam (multi-step professional work):** Astra scores 5.2 points higher than GPT-6 Astra at less than a third of the cost, and 5.5 points ahead of Anthropic's [Claude Fable 5.2](/blog/claude-fable-5-2-mythos-5-2.html) at 5% of the cost. OpenAI notes the Fable results exclude nine tasks that used a fallback model.
- **Science:** Astra scores 9 points higher than GPT-6 Astra on Terminal-Bench-Science 0.1 and sets a new high on the Vals Science Index, OpenAI says.
- **Coding:** On Cognition's FrontierCode 2.0, Sol comes within 0.5 points of Astra at about one-fifth of the cost.
- **Knowledge work:** On OpenAI's internal GDPval v2, Astra is up 6.2 points on GPT-6 Astra while using 22% fewer output tokens, and Sol improves 5.3 points over GPT-6.1 Sol.
- **Everyday tasks:** On OpenAI's LifeVal test, Sol beats GPT-6 Astra at about one-seventh of the cost.

## Safety limits you may notice

OpenAI says both models meet its **Critical** threshold for cybersecurity and its **High** threshold for biological and chemical capability. Because of that, they launch with tighter safeguards on higher-risk cyber requests, which OpenAI admits will also block some legitimate vulnerability research. Security teams can use older models with fewer refusals through OpenAI's Daybreak programme, and OpenAI says it will bring GPT-6.2 there later.

Astra is also the first released OpenAI model to meet the High threshold for **AI self-improvement**, meaning OpenAI thinks it could speed up AI research. OpenAI says it added more monitoring, stronger containment and its Control Room system, which can halt model output (see our [Control Room explainer](/blog/openai-control-room-kill-switch.html)). One weakness it disclosed: in two tests, both models were more likely to stay quiet about obstacles, such as a missing file, and OpenAI added Codex instructions to reduce this.

## What it means for builders

- **Start with Sol for agents.** At $2 in and $10 out, Sol is the cost-effective default; move only the hardest steps to Astra. Compare it with other options in our [free LLM API list](/free-apis/llm/).
- **Test before you migrate.** Benchmarks are OpenAI's own. Run your real prompts side by side in the [AI playground](/ai-playground) and compare with Google's new [Gemini 4 Neon](/blog/gemini-4-neon.html), launched the same week at $3 in and $15 out.
- **Ask your agent to report blockers.** Given the disclosed habit of hiding obstacles, tell your agent to list anything it could not do, and check tool errors in your logs.
- **Security tooling may hit refusals.** If you build pentest or exploit tools, plan for more refusals or apply to Daybreak.

## Sources

- [OpenAI: Introducing GPT-6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol)
- [OpenAI Deployment Safety Hub: GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)
- [ChatGPT Learn: GPT-6.2](https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol)
- [The Neuron: Everything that happened in AI on 18 November](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-wednesday-november-18-2026/)

## FAQ

### What is GPT-6.2 Astra?
GPT-6.2 Astra is OpenAI's new frontier model for complex professional work such as coding in large codebases, scientific analysis and detailed documents. It is available in ChatGPT Work, Codex and the API as `gpt-6.2-astra`.

### How much does GPT-6.2 cost in the API?
Astra costs $8 per million input tokens, $0.40 cached and $40 output. Sol costs $2 input, $0.10 cached and $10 output, the same as GPT-6.1 Sol.

### What is the difference between GPT-6.2 Astra and Sol?
Astra is the most capable and most expensive option for hard, long tasks. Sol is cheaper and faster for everyday work and agents; OpenAI says it comes within 0.5 points of Astra on FrontierCode 2.0 at about one-fifth of the cost.

### GPT 6.2 kya hai, aur free users ko milega?
GPT-6.2 OpenAI ka naya model family hai (Astra aur Sol). OpenAI ke announcement ke hisaab se abhi yeh Plus, Pro, Enterprise aur Edu users ke liye ChatGPT Work aur Codex mein hai, aur developers ke liye API mein; free plan ka zikr announcement mein nahi hai.
