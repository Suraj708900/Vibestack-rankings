title: AI Training Opt-Out in robots.txt: The New __usage_ai-training Rule Explained
keyword: ai training opt out robots.txt
secondary: __usage_ai-training, opt out of ai training, block ai training robots.txt, google-extended, aipref ietf, robots txt ai training, opt out of ai training google
intent: news
cluster: News
pillar: /category/ai-apis.html
description: AI training opt-out in robots.txt: OpenAI, Google, Microsoft and Anthropic will honour one __usage_ai-training rule. What to add, when it starts, its limits.
category: ai-apis
cover: us-NYcUkFJuxg0
cover_alt: A computer screen with lines of code text
cover_credit: Photo by FONG on Unsplash
cover_source: https://unsplash.com/photos/a-computer-screen-with-a-bunch-of-text-on-it-NYcUkFJuxg0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: AI Training Opt-Out in robots.txt: New Shared Rule
seo_description: AI training opt-out in robots.txt: OpenAI, Google, Microsoft and Anthropic will honour one __usage_ai-training rule. What to add, when, and its limits.
schema_type: NewsArticle
date: 2026-10-31
published_at: 2026-10-31T08:45:00+05:30
author: Suraj Kumar
updated: 2026-11-05
updated_at: 2026-11-05T14:30:00+05:30
---
A single **AI training opt-out in robots.txt** is coming. On 30 October 2026, OpenAI, Google, Microsoft and Anthropic said they will respect a shared robots.txt "policy token", `__usage_ai-training`, that lets a website tell all of them at once whether its pages may be used to train AI models. Until now, site owners had to block each company's crawler by name (GPTBot, Google-Extended, ClaudeBot and so on). Here is what was announced, the exact lines to add, when each company starts honouring it, and the limits you should know before you rely on it.

## What was announced on 30 October

The rule comes from an Internet-Draft published at the IETF (the body that writes internet standards) on 30 October: [draft-kelley-aipref-training-preference-signal-00](https://datatracker.ietf.org/doc/html/draft-kelley-aipref-training-preference-signal-00), written by K. Kelley of Anthropic and connected to the IETF's AI Preferences (AIPREF) working group. It is a draft, not a finished standard, and it expires in May 2027 unless it is updated.

The same day, the four companies said they would adopt it voluntarily:

- **Google** said in a [Search Central blog post](https://developers.google.com/search/blog/2026/10/ai-training-control) by John Mueller that it plans to support the shared control in 2027. Its crawler documentation now says it intends to support `user-agent: __usage_ai-training` in early 2027.
- **OpenAI** published [its own announcement](https://openai.com/index/helping-websites-express-ai-training-preferences/) and, according to The Verge, plans to support it in the coming months.
- **Microsoft** plans support next year, The Verge reported, and is also offering finer opt-outs for training or for "grounding" (using a page to answer a question), while sites stay in Bing search.
- **Anthropic**, whose employee wrote the draft, has already adopted it, per The Verge.

Meta told The Verge it supports the effort but did not commit to adopting it.

## How to opt out of AI training with robots.txt

The token is used as if it were a user-agent name. To opt your whole site out of AI training, add this group to `robots.txt`:

```
User-Agent: __usage_ai-training
Disallow: /
```

You can also opt out only part of a site. For example, to keep everything out of training except a press kit you want AI models to learn from:

```
User-Agent: __usage_ai-training
Disallow: /
Allow: /press-kit/
```

Three details from the draft matter a lot:

1. **It starts with two underscores.** Several early write-ups dropped them. Copy the token exactly as `__usage_ai-training`.
2. **`User-Agent: *` does not count.** The draft says the wildcard group does not match this token, so a blanket `Disallow: /` for all bots is not read as a training preference. You need the explicit group.
3. **No group means no preference.** If your file has no `__usage_ai-training` group, you have simply not stated a view, and each company's own rules apply.

Older robots.txt parsers that do not know the token just ignore it, so adding it will not break normal crawling.

## How it interacts with GPTBot, Google-Extended and other bot rules

Company-specific rules do not go away. Google says that if a site opts out with the shared token and does not mention Google-Extended, Google will treat it as if Google-Extended were disallowed. If you do name Google-Extended, that specific rule is what Google follows. Sites that explicitly allow Google-Extended stay eligible to appear, with clicks, in grounded answers in Gemini Apps.

That gives you a simple pattern:

| What you want | What to put in robots.txt |
|---|---|
| No AI training by any participating company | A `__usage_ai-training` group with `Disallow: /` |
| No training, except one company | The shared opt-out plus an `Allow` group for that company's own token (for Google, `Google-Extended`) |
| Training allowed everywhere | Nothing new, or a `__usage_ai-training` group with `Allow: /` |
| Keep blocking crawlers before 2027 | Keep your existing GPTBot, Google-Extended and ClaudeBot rules |

Since Google and Microsoft only start in 2027 and OpenAI in "the coming months", keep your existing per-bot rules for now and add the shared group alongside them.

## What the AI training opt-out does not do

- **It is a preference, not a lock.** robots.txt asks; it cannot stop a crawler that chooses to ignore it.
- **It covers training only.** The draft defines AI training as using content to change the learned parameters of a generative AI model. Search indexing, AI search answers and grounding are separate questions. Microsoft is handling grounding with its own control, and Google keeps Google-Extended and its Search Console options for that.
- **It does not touch search rankings.** Google and Microsoft both say the training signal is separate from normal search crawling.
- **It is not final.** Publisher advocate Nate Hake pointed out on X, as quoted by Search Engine Roundtable, that the proposal is not finalised at the IETF and disagreements remain on the rest of the AIPREF vocabulary.

## Why this matters for site owners and builders

The number of AI crawlers keeps growing, and keeping a robots.txt list up to date by hand is a chore that most small sites never finish. A shared signal turns that into one line. Google also says the approach is consistent with the EU's Code of Practice for general-purpose AI models, which treats robots.txt as a main way to state machine-readable preferences. Japan's new [AI Principle Code](/blog/japan-ai-principle-code.html) asks AI firms to disclose how their crawlers treat such signals, and India's [DEPA for AI training](/blog/depa-for-ai-training.html) proposal tackles the consent question from the data side.

For AIUseFlow readers who run their own sites, the practical step is small: decide whether you want your content used for model training, add the group, and keep it next to your existing bot rules. If your site is on shared hosting, `robots.txt` sits in the site root (for example `public_html`). Our guides on [free hosting for side projects](/blog/free-hosting-for-side-projects.html) and [deploying a vibe-coded app](/blog/how-to-deploy-a-vibe-coded-app.html) show where that root is on common hosts. Remember that opting out of training is not the same as opting out of AI search, which is where [ads in AI Mode](/blog/ads-in-ai-mode.html) and other traffic now come from.

**Related reading:** [NYT Sues Brave: Complaint, Claims and What Builders Should Know](/blog/nyt-sues-brave-ai-scraping.html), [Elvis Presley Anthropic Lawsuit: 274 Songs, $41M Claim](/blog/elvis-presley-anthropic-lawsuit.html) and [OpenAI Training Pause Ends: Frontier AI Now Trains Offline](/blog/openai-training-pause-no-internet.html).

## FAQ

### What is __usage_ai-training?

It is a robots.txt policy token from an IETF draft published on 30 October 2026. A `User-Agent: __usage_ai-training` group with `Disallow` rules tells participating AI companies not to use those pages for training AI models.

### Does User-Agent: * block AI training?

No. Under the draft, the wildcard group does not match the training token. You need an explicit `__usage_ai-training` group to state a training preference.

### When will Google and OpenAI respect the new robots.txt rule?

Google says early 2027. OpenAI said it plans support in the coming months, Microsoft next year, and Anthropic has already adopted it, according to The Verge.

### Will opting out of AI training hurt my Google rankings?

Google and Microsoft say the training signal is separate from search crawling, so it should not affect normal search. Allowing Google-Extended is what keeps you eligible for grounded answers in Gemini Apps.

### Robots.txt se AI training kaise band karein?

Apni `robots.txt` file mein `User-Agent: __usage_ai-training` aur uske neeche `Disallow: /` likh dijiye. Shuru mein do underscore zaroor lagayein, aur abhi ke liye GPTBot ya Google-Extended jaise purane rules bhi rehne dein, kyunki Google aur Microsoft ise 2027 se support karenge.

### Is the AI training opt-out legally binding?

No. It is a voluntary signal that the four companies have said they will follow. Legal rules on training data, such as the EU AI Act's copyright duties, are separate.

Sources: [IETF draft](https://datatracker.ietf.org/doc/html/draft-kelley-aipref-training-preference-signal-00) · [Google Search Central](https://developers.google.com/search/blog/2026/10/ai-training-control) · [OpenAI](https://openai.com/index/helping-websites-express-ai-training-preferences/) · [The Verge](https://www.theverge.com/tech/1023763/openai-google-microsoft-ai-scraping-standard-opt-out) · [Search Engine Roundtable](https://www.seroundtable.com/google-ai-training-control-42430.html)
