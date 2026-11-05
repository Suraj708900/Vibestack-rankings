title: Claude Code, Codex और Cursor के लिए Runway Dev Plugin: Install और पहले काम
keyword: runway dev plugin claude code codex cursor हिंदी
secondary: runway api coding agent skills mcp
intent: informational
cluster: AI video tools
pillar: /category/video.html
description: Runway Dev plugins (2 Nov) से Claude Code, Codex और Cursor Runway के API के साथ बना सकते हैं। Install commands, सात skills और agent क्या नहीं कर सकता।
category: video
cover: us-pXNvEWIJNk4
cover_alt: Tripod पर रखा काला video camera, coding agent के ज़रिए Runway API से generative video features बनाने का प्रतीक
cover_credit: Photo by Billy Freeman on Unsplash
cover_source: https://unsplash.com/photos/black-video-camera-on-tripod-pXNvEWIJNk4?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Runway Dev Plugin: Claude Code, Codex, Cursor में Install करें
seo_description: Claude Code, Codex और Cursor के लिए Runway Dev plugins: सटीक install commands, सात bundled skills, और coding agent क्या कर सकता है और क्या नहीं।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T12:30:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/runway-dev-plugin-claude-code-codex-cursor-guide.html)*

**2 नवंबर 2026 को [Runway](/t/runway.html) ने Claude Code, Codex और Cursor के लिए Runway Dev plugins लॉन्च किए। एक install आपके coding agent को आपके Runway Dev account से जोड़ता है और उसे Runway का API सिखाता है, ताकि आप कह सकें "मेरे store के हर item के लिए product video" और agent integration लिख दे।** पहले एक बात समझ लें: plugin वीडियो नहीं बनाता। Runway के docs कहते हैं कि generations आपके अपने app में API के ज़रिए चलते हैं। Plugin सिर्फ़ coding agent को वह app बनाने में बेहतर करता है। यहाँ सब कुछ Runway के अपने docs और launch post से है, जिन्हें 5 नवंबर 2026 को देखा गया।

## Plugin के अंदर क्या है

Plugin दो हिस्से जोड़ता है। पहला **Runway Dev MCP** है, जो agent को आपके account से जोड़ता है। इसके ज़रिए agent देख सकता है कि आपका project कौन से models इस्तेमाल कर सकता है (उनकी सीमाओं और कीमतों के साथ), Model Routers सेट कर सकता है, Characters सँभाल सकता है, और failed tasks तथा routing decisions की जाँच कर सकता है। दूसरा हिस्सा **skills** हैं, जो agent को official SDKs इस्तेमाल करना और models, Model Routers, Characters, Recipes और Workflows के साथ बनाना सिखाते हैं। Runway के launch post के अनुसार agent आपके projects, model access, कीमतें और credit balance पढ़ता है, ताकि integration उसी के हिसाब से बने जो आपके पास सच में है।

| Skill | क्या कवर करती है |
| --- | --- |
| `runway-dev-setup` | Account और project जोड़ना |
| `runway-dev` | मौजूदा docs, credentials, SDKs और errors |
| `runway-dev-models` | Video, image और audio model endpoints |
| `runway-dev-model-routers` | Model Routers |
| `runway-dev-characters` | Characters और real-time sessions |
| `runway-dev-recipes` | Recipes |
| `runway-dev-workflows` | Published Workflows |

## Install कैसे करें

इन्हें terminal में चलाएँ, फिर नया session शुरू करें। Claude Code और Codex में आख़िरी command आपका browser खोलता है ताकि आप खुद sign in करें; Runway कहता है कि इसे agent से automate न करवाएँ।

**Claude Code**

```sh
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install runway-api@claude-plugins-official
claude mcp login plugin:runway-api:runway-dev
```

2.1.186 से पुराने Claude Code पर login command की जगह session के अंदर `/mcp` चलाएँ और Runway Dev server चुनें। आप `/plugin install runway-api@claude-plugins-official` भी इस्तेमाल कर सकते हैं।

**Codex**

```sh
codex plugin marketplace add runwayml/skills
codex plugin add runway-api@runway-dev
codex mcp login runway-dev
```

Runway इस plugin को उस directory में भी सूचीबद्ध करता है जिसे ChatGPT और Codex साझा करते हैं। सिर्फ़ एक install रास्ता चुनें, और ध्यान रखें कि Codex IDE extension plugins को support नहीं करता।

**Cursor:** Agent chat में `/add-plugin runway-api` टाइप करें और Install चुनें।

![Runway Dev plugin के तीन install रास्ते: Claude Code, Codex और Cursor, हर एक के बाद sign-in और नया session](/img/blog/runway-dev-plugin-install-routes.svg)
*Runway की plugin guide से install रास्ते। यह illustration है, screenshot नहीं।*

अगर आपके agent में plugin support नहीं है, तो Runway एक manual रास्ता बताता है: `https://dev.runwayml.com/mcp` पर MCP server जोड़ें और skills को `npx skills add runwayml/skills --skill runway-dev-setup --skill runway-dev` से install करें (model endpoints के लिए `--skill runway-dev-models`, और `-a` के साथ अपने agent का नाम)। हर integration को पहली दो skills चाहिए।

## आज़माने के लिए पहले काम

Install के बाद Runway तीन prompts सुझाता है: "Help me integrate video generation into this app", "Help me investigate a failed Runway task", और "Configure a Model Router to favor lower-cost models"। अगर आपके पास पहले से integration है तो दूसरे से शुरू करें। Failed task अच्छी परीक्षा है क्योंकि agent error का ब्योरा पढ़ सकता है और देख सकता है कि Model Router ने कोई खास model क्यों चुना।

## क्या कर सकता है और क्या नहीं

![दो कॉलम: Runway Dev plugin किसमें मदद करता है, और क्या नहीं करता](/img/blog/runway-dev-plugin-can-and-cannot.svg)
*Runway के docs का सार। यह illustration है, screenshot नहीं।*

Agent आपका account पढ़ सकता है, SDK code लिख सकता है, Model Routers और Characters बना सकता है, और failed tasks debug कर सकता है। वह editor के अंदर media generate नहीं करता, और आपकी API key अपने पास नहीं रखता। आपका app अपनी key इस्तेमाल करता है, जो Runway Dev account में बनती है और आपके server पर `RUNWAYML_API_SECRET` के रूप में रहती है; Runway कहता है कि इसे कभी plugin या MCP config में न डालें। Claude Code की एक सीमा: plugin एक Claude-specific MCP endpoint से जुड़ता है जो नए Characters नहीं बना सकता, इसलिए उन्हें अपने Runway Dev account में बनाएँ।

## हमारी राय

Prompts में API docs चिपकाने से बचने का यह समझदार तरीका है, ख़ासकर उन टीमों के लिए जो agent को निर्देश देकर shipping करती हैं। भरोसा करने से पहले अपने projects की लागत देख लें: agent कीमतें और सीमाएँ पढ़ सकता है, पर आपका usage फिर भी बिल होता है। दूसरे video APIs से कीमतों की तुलना के लिए हमारी [AI video API pricing guide](/blog/ai-video-generation-api-pricing.html) और [Luma pricing breakdown](/blog/luma-ai-pricing.html) देखें। Account से जुड़ने के पीछे के protocol को समझना हो तो [MCP explained](/blog/mcp-explained.html) पढ़ें। यहाँ सारे दावे Runway के अपने हैं, इसलिए पहले एक छोटे project पर सेटअप आज़माएँ।

## Sources

- [Runway Dev docs: Install the Runway Dev plugin](https://docs.dev.runwayml.com/guides/plugin/)
- [Runway News: Runway Dev is in Claude Code, Codex and Cursor (2 Nov 2026)](https://runway.com/news/developers/runway-dev-plugins-for-coding-agents)

## FAQ

### क्या Runway Dev plugin Claude Code या Codex के अंदर videos बनाता है?

नहीं। Runway के docs कहते हैं कि plugin media generate नहीं करता। Generations आपके app में Runway API के ज़रिए चलते हैं।

### अपनी Runway API key कहाँ रखूँ?

अपने server पर `RUNWAYML_API_SECRET` के रूप में, जो आपके Runway Dev account में बनती है। Runway कहता है कि key को plugin या MCP config में कभी न रखें।

### क्या plugin और `npx skills` दोनों से install कर सकते हैं?

Runway कहता है कि एक ही रास्ता चुनें। दोनों करने से agent के पास हर skill की दो copies हो जाती हैं।

### कौन से agents supported हैं?

Claude Code, Codex और Cursor के लिए plugins हैं। MCP और Agent Skills support करने वाले दूसरे agents manual रास्ता इस्तेमाल कर सकते हैं।
