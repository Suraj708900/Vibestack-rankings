title: OpenAI Usage Policy Update: Model Routers and AI Gateways Need Approval From 20 November
keyword: openai usage policy update
secondary: openai model router, openrouter openai, openai usage policies 2026, openai ai gateway approval, openai distillation policy, openai usage policies november 20
intent: news
cluster: News
pillar: /blog/openrouter-guide.html
description: OpenAI's usage policy update takes effect on 20 November 2026. Services that give third parties direct access to OpenAI models, such as model routers and AI gateways, will need OpenAI's prior review and approval. What the new rule says, who is exempt, the training-data clause and what builders should do now.
category: ai-apis
cover: us-XDVa7AHLSGA
cover_alt: An urban road junction with white lane markings and arrows splitting traffic in different directions
cover_credit: Photo by Alto Mezger on Unsplash
cover_source: https://unsplash.com/photos/urban-road-junction-with-white-markings-paving-and-a-building-XDVa7AHLSGA?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: OpenAI Usage Policy Update: Model Routers Need Approval
seo_description: OpenAI usage policy update, effective 20 Nov 2026: model routers and AI gateways need prior approval. Who is exempt, the new training rule and what to do.
schema_type: NewsArticle
date: 2026-10-24
published_at: 2026-10-24T20:20:00+05:30
author: Suraj Kumar
---
OpenAI's latest **usage policy update** adds a rule that matters to anyone who sells or runs access to GPT models. From **20 November 2026**, a service that lets third parties directly access OpenAI models, which OpenAI's blog says includes **model routers and AI gateways**, must get OpenAI's **prior review and approval**. OpenAI announced the change on **21 October 2026** in a post called [Broad access through consistent standards](https://openai.com/index/broad-access-through-consistent-standards/) and published the new text in its [Usage Policies](https://openai.com/policies/usage-policies/).

If you only call the OpenAI API from your own app, the rule is not aimed at you. If you resell, proxy or route OpenAI models to other developers, it is.

## What the new rule says

The updated policy has a new paragraph titled "Providing access to our models". In OpenAI's words, if you "operate a model-access intermediary platform or other service that enables third parties to directly access OpenAI models, you must obtain our prior review and approval."

It then adds the key exemption: the requirement "does not apply solely because an application integrates OpenAI models to power its features or functionality."

OpenAI's blog post explains the reasoning. It says partners that provide access to its models must "maintain safeguards consistent with our own, investigate potential violations, and take appropriate action when concerns are identified", and coordinate on enforcement so that restrictions stay effective across every service offering its models. In plain terms, OpenAI does not want a user it has banned, or a use it blocks, to simply reappear through a third-party endpoint.

## Who is likely affected and who is not

OpenAI has not published a list, so this is our reading of the policy text, not OpenAI's.

| Type of service | Likely covered by the approval rule? |
|---|---|
| Your own SaaS app that uses GPT for a feature (a chatbot, summaries, search) | No. OpenAI exempts apps that integrate its models to power their own features. |
| A hosted model router that resells OpenAI models to other developers | Very likely yes. OpenAI's blog names model routers directly. |
| A commercial AI gateway that gives customers an OpenAI-compatible endpoint | Very likely yes. AI gateways are named in the blog post. |
| An internal proxy your company runs only for its own staff | Unclear. The rule talks about access for third parties. |
| A self-hosted open-source proxy such as LiteLLM that you run with your own key | Unclear. OpenAI has not said how it treats software you host yourself. |

OpenAI's post does not name any company. Services such as [OpenRouter](/blog/openrouter-guide.html), which many developers use to reach OpenAI models with one key, fit the description of a model router, but whether and how they are approved is between them and OpenAI. As of 24 October we found no public statement from a router or gateway about the change.

## What OpenAI has not said yet

- **No application process.** There is no public form, criteria list or timeline for the review.
- **No approved list.** OpenAI has not said which services are already approved.
- **No transition rules.** It is not clear what happens on 20 November to a router that has applied but not yet been approved.

OpenAI says it will "keep explaining what's allowed, what's restricted, and how customers and partners can ask questions or resolve compliance concerns". Watch the [Usage Policies changelog](https://openai.com/policies/usage-policies/) and OpenAI's [help article on the update](https://help.openai.com/en/articles/12092907-were-updating-our-usage-policies).

## The other big change: training rival models

The same update rewrites the section on training models. You must not use OpenAI models or their outputs "to generate, prepare, select, or supply training material or signals for models that are intended as alternatives to or substitutes for OpenAI models or services". The policy spells out what counts: creating training data, tasks, rubrics or reinforcement-learning environments, giving labels, scores, rankings or rewards, and filtering or validating training data.

It applies whether you do the work yourself, for someone else or through a contractor, "even if you do not train the resulting model". Research, software development, evaluation, benchmarking and product development stay allowed within those limits. If your team uses GPT to generate synthetic data for a fine-tuned model, read this section carefully against your own contract with OpenAI, because uses expressly allowed by your agreement are carved out.

## Other changes in the 21 October update

According to OpenAI's changelog, the update also:

- clarifies protections for children and teens, with a longer list of prohibited uses involving minors
- tightens the rule on automating high-stakes actions without human review, listing areas such as housing, credit, insurance, medical, legal and migration
- folds in OpenAI's national security principles and requires approval for national security and law enforcement uses

OpenAI also says it is working with customers on **SafetyIDs**, identifiers a customer can pass so OpenAI can tell individual end users apart in an investigation without learning who they are.

## What builders should do now

1. **Work out which side of the line you are on.** If you only use GPT inside your own product, no approval is needed under this rule. If customers send their own prompts to OpenAI models through your endpoint, you are probably an intermediary.
2. **If you run a router or gateway,** contact OpenAI before 20 November rather than after.
3. **If you depend on a router,** ask your provider whether it has applied, and keep a direct OpenAI key or a second provider as a fallback. Our [AI API pricing guide](/blog/ai-api-pricing-guide.html) and the [free LLM API list](/free-apis/llm/) can help you plan a backup.
4. **Check any synthetic-data pipeline** that uses GPT outputs to train another model.
5. **Know your other routes.** OpenAI models are also offered through cloud partners such as [Google Cloud](/blog/openai-models-google-cloud.html) and Azure, which have their own direct agreements with OpenAI.

## Timeline

- **21 October 2026:** OpenAI publishes the updated Usage Policies and its blog post.
- **20 November 2026:** The new policies take effect, including the approval rule for model-access intermediaries.

## Sources

- [OpenAI: Broad access through consistent standards](https://openai.com/index/broad-access-through-consistent-standards/), 21 October 2026
- [OpenAI Usage Policies](https://openai.com/policies/usage-policies/), effective 20 November 2026, with changelog
- [OpenAI Help Center: We're updating our Usage Policies](https://help.openai.com/en/articles/12092907-were-updating-our-usage-policies)
- [OpenTools: OpenAI will require approval for model routers and AI gateways from November 20](https://opentools.ai/news/openai-model-router-ai-gateway-approval-november-20-2026)

## FAQ

### What is the OpenAI usage policy update of October 2026?
OpenAI published new Usage Policies on 21 October 2026, effective 20 November 2026. The main changes are an approval requirement for model routers and AI gateways, a stricter ban on using OpenAI outputs to train rival models, stronger protections for minors and rules for high-stakes automation.

### Do I need OpenAI's approval to use GPT in my app?
No, not under this rule. OpenAI says the approval requirement does not apply just because an application integrates OpenAI models to power its own features.

### Will OpenRouter still offer OpenAI models after 20 November?
OpenAI has not named OpenRouter or any other company, and we found no public statement yet. A router that gives third parties direct access to OpenAI models needs OpenAI's prior review and approval from 20 November.

### Does the rule cover LiteLLM or a self-hosted proxy?
OpenAI has not said. The rule targets services that let third parties access OpenAI models, so a proxy used only inside your own company may be treated differently, but there is no official guidance yet.

### Can I use GPT outputs to train my own model?
Not for a model meant as an alternative or substitute for OpenAI's models or services, unless your agreement with OpenAI expressly allows it. Research, evaluation, benchmarking and product development are still permitted.
