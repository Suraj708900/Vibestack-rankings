title: Langfuse AI Gateway: Claude Code और Codex का खर्च हर डेवलपर के हिसाब से ट्रैक करें
keyword: langfuse ai gateway claude code codex हिंदी
secondary: claude code cost per developer tracking
intent: informational
cluster: AI coding agents
pillar: /category/coding-agents.html
description: Langfuse AI Gateway (public beta, 4 Nov) से टीम provider keys बाँटे बिना Claude Code और Codex चला सकती है। सेटअप, ट्रैकिंग और beta की सीमाएँ।
category: coding-agents
cover: us-VM_6EtTAfDQ
cover_alt: डेस्क पर कई monitors में analytics charts, Langfuse AI Gateway से AI coding agent का खर्च ट्रैक करने का उदाहरण
cover_credit: Photo by Jakub Żerdzicki on Unsplash
cover_source: https://unsplash.com/photos/stock-charts-are-displayed-on-multiple-screens-VM_6EtTAfDQ?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Langfuse AI Gateway से Claude Code और Codex का खर्च ट्रैक करें
seo_description: टीम में Claude Code और Codex बिना API keys बाँटे चलाएँ और हर व्यक्ति का खर्च देखें। Langfuse AI Gateway का सेटअप, tracing modes और beta सीमाएँ।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T12:30:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/langfuse-ai-gateway-claude-code-codex-cost-tracking.html)*

**[Langfuse](/t/langfuse.html) ने 4 नवंबर 2026 को अपना AI Gateway public beta में लॉन्च किया। यह आपके coding agents और OpenAI या Anthropic के बीच बैठता है: हर साथी को अपनी अलग gateway key मिलती है, असली provider key Langfuse के अंदर रहती है, और हर call उसकी लागत के साथ दर्ज होती है।** जो टीम पहले से [Claude Code](/t/claude-code.html) या Codex इस्तेमाल करती है, उसके दो मुश्किल सवाल एक साथ हल हो जाते हैं: कौन कितना खर्च कर रहा है, और API keys को आपस में बाँटना कैसे बंद करें? नीचे सेटअप, मिलने वाली जानकारी और Langfuse की बताई beta सीमाएँ हैं। सब कुछ 5 नवंबर 2026 को Langfuse के docs से मिलाया गया है।

## Gateway क्या करता है

आपका tool अपनी सामान्य OpenAI या Anthropic request provider की जगह Langfuse के URL पर भेजता है। Langfuse उसे admin की रखी provider credential के साथ आगे भेजता है और call को generation के रूप में दर्ज करता है। आपको सिर्फ base URL और key बदलनी होती है। Gateway native OpenAI Responses, OpenAI Chat Completions और Anthropic Messages formats को streaming के साथ चलाता है, और इनके बीच translation नहीं करता। Model का बिल provider आपके अपने account पर ही भेजता है।

![Developer tool से Langfuse AI Gateway और फिर model provider तक request का flow, जिसमें trace दर्ज होता है](/img/blog/langfuse-gateway-request-flow.svg)
*Langfuse के core-concepts पेज पर आधारित request का रास्ता। यह illustration है, screenshot नहीं।*

## तीन चरणों में सेटअप

**1. Admin।** Organization settings → AI Gateway में OpenAI और Anthropic credentials जोड़ें, तय करें कि gateway keys कौन से models call कर सकती हैं, traces पाने वाला project चुनें और टीम को invite करें।

**2. हर developer।** उसी settings पेज में अपनी gateway key बनाएँ। Keys की expiry रखी जा सकती है और revoke करते ही वह तुरंत बंद हो जाती है। जब कोई व्यक्ति organization छोड़ता है तो उसकी user key काम करना बंद कर देती है।

**3. Tool को gateway की ओर मोड़ें।** Claude Code के लिए (Langfuse के अनुसार version 2.1 या नया) पहले मौजूदा Claude login से log out करें, क्योंकि बचा हुआ login conflicting credentials वाला `401` error दे सकता है। फिर यह सेट करें:

```sh
export ANTHROPIC_BASE_URL="https://gateway.cloud.langfuse.com/anthropic"
export ANTHROPIC_AUTH_TOKEN="<your-gateway-key>"
unset ANTHROPIC_API_KEY
```

Langfuse के उदाहरण में Anthropic URL पर `/v1` नहीं है। Anthropic की अपनी gateway guide भी यही तरीका बताती है: address के लिए `ANTHROPIC_BASE_URL` और bearer credential के लिए `ANTHROPIC_AUTH_TOKEN`। Gateway keys को project की committed `.claude/settings.json` में न रखें।

Codex के लिए (CLI 0.157 या नया) `LANGFUSE_GATEWAY_KEY` export करें, फिर `~/.codex/config.toml` में यह जोड़ें:

```toml
model_provider = "langfuse"

[model_providers.langfuse]
name = "Langfuse AI Gateway"
base_url = "https://gateway.cloud.langfuse.com/openai/v1"
env_key = "LANGFUSE_GATEWAY_KEY"
wire_api = "responses"
```

ये Langfuse के docs में दिखाया Cloud host है। Langfuse Cloud के regions (EU, US, JP और HIPAA) के अपने-अपने hosts हैं, इसलिए अपने region वाला इस्तेमाल करें।

## आपको क्या दिखता है

Analytics tab में कुल लागत, requests और tokens, समय के साथ लागत, और सबसे ज़्यादा इस्तेमाल करने वाले users, keys और models दिखते हैं; बिना कीमत वाले models के लिए alert भी है। `team: platform` जैसा key metadata जोड़ें तो वह उस key की हर call के साथ लग जाता है। Codex के turns अपने आप एक trace में जुड़ते हैं; Claude Code, OpenCode और Pi में डिफ़ॉल्ट रूप से हर model call का अलग trace बनता है।

Tracing के दो मुख्य modes हैं। `USAGE` डिफ़ॉल्ट है: यह model, token usage, लागत और latency दर्ज करता है, बिना prompts या outputs के। `FULL` inputs और outputs भी दर्ज करता है, इसलिए इसे चालू करने से पहले privacy देखने वाले व्यक्ति से तय कर लें।

## Beta की सीमाएँ, पहले पढ़ लें

Langfuse का अपना known-limitations पेज साफ़ बताता है, और अगर आप आँकड़ों पर भरोसा करना चाहते हैं तो यह मायने रखता है:

| समस्या | Langfuse क्या कहता है |
| --- | --- |
| लागत के bugs | OpenAI route की failed या cancelled calls पर अनुमानित लागत लगती है (लंबी cancelled Codex calls पर लगभग $6 प्रति call दिखे); OpenAI cache-write tokens का दाम $0 है; Anthropic 1-hour cache writes का दाम 37.5% कम लगता है। Fixes पर काम जारी है। |
| बड़ी calls | 5 MiB से बड़ा input दर्ज नहीं होता; 1 MiB से बड़ा output आंशिक रहता है। |
| अनुपलब्ध features | Retries, fallbacks या caching नहीं; websockets नहीं; decision models पर 404 आता है। |
| Rate limits (Cloud) | Hobby पर 100 requests/min, Core पर 500, Pro, Team और Enterprise पर 10,000। |

![Langfuse AI Gateway beta के plan के अनुसार rate limits: Hobby 100, Core 500, Pro Team Enterprise 10,000 requests प्रति मिनट](/img/blog/langfuse-gateway-beta-limits.svg)
*Langfuse के 5 नवंबर 2026 के docs के अनुसार rate limits; beta के दौरान ये बदल सकते हैं।*

हर दर्ज generation Langfuse पर एक billable unit भी है, और हर call की सीमा 600 सेकंड है।

## हमारी राय

अगर आपकी समस्या coding agents के साझा access और खर्च की visibility है, तो यह उपयोगी है। अभी production traffic इससे चलाने की वजह नहीं बनती: लागत के आँकड़ों में ज्ञात bugs हैं, fallbacks नहीं हैं, और हर request अब एक और service पर निर्भर है। छोटे pilot से शुरू करें, Langfuse के totals को provider के invoice से मिलाएँ, और ज़रूरी काम के लिए अपनी key रखें।

एक policy बिंदु: [OpenAI की नई usage policy](/blog/openai-usage-policy-update-model-routers.html) कहती है कि जो services तीसरे पक्षों को उसके models का access देती हैं उन्हें 20 नवंबर से approval चाहिए। अपने कर्मचारियों के लिए internal gateway इस नियम में अस्पष्ट श्रेणी है, और न Langfuse के docs न OpenAI इसे सीधे बताते हैं, इसलिए OpenAI models के लिए इस पर निर्भर होने से पहले जाँच लें।

## Sources

- [Langfuse AI Gateway public beta (changelog, 4 Nov 2026)](https://langfuse.com/changelog/2026-11-04-ai-gateway-public-beta)
- [Langfuse: Trace Claude Desktop and Claude Code with the AI Gateway (beta)](https://langfuse.com/integrations/developer-tools/claude-code-gateway)
- [Langfuse: Trace OpenAI Codex with the AI Gateway (beta)](https://langfuse.com/integrations/developer-tools/codex-gateway)
- [Langfuse: How the AI Gateway works (beta)](https://langfuse.com/docs/ai-gateway/concepts)
- [Langfuse: known limitations of the AI Gateway beta](https://langfuse.com/faq/all/ai-gateway-known-limitations)
- [Anthropic: Connect Claude Code to an LLM gateway](https://code.claude.com/docs/en/llm-gateway-connect)

## FAQ

### क्या Langfuse AI Gateway मेरी OpenAI या Anthropic key की जगह ले लेता है?

नहीं। Admin आपकी अपनी provider key Langfuse में रखता है, और हर developer एक अलग gateway key इस्तेमाल करता है। Model usage का बिल provider सीधे आपको ही भेजता है।

### क्या इसे Claude Code और Codex दोनों के साथ चला सकते हैं?

हाँ, अगर आप Anthropic और OpenAI दोनों credentials जोड़ें। Claude Code Anthropic route से और Codex OpenAI route से जाता है; gateway दोनों formats के बीच बदलाव नहीं करता।

### क्या यह मुफ़्त है?

पूरी तरह नहीं। Langfuse के अनुसार हर दर्ज generation एक billable unit है, और model usage का बिल provider अलग से भेजता है। पूरी टीम पर लगाने से पहले अपना Langfuse plan देख लें।

### क्या इसे self-host कर सकते हैं?

Langfuse कहता है कि self-hosted open-source gateway उपलब्ध है। ऊपर के आँकड़े Langfuse Cloud के हैं, इसलिए self-hosted सीमाओं के लिए उसके docs पढ़ें।
