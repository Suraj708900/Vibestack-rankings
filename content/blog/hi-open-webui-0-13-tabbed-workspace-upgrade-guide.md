title: Open WebUI 0.13: Tabbed Workspace, Desktop और Browser Tabs, और सुरक्षित Upgrade Checklist
keyword: open webui 0.13 हिंदी
secondary: open webui upgrade guide
intent: informational
cluster: Open-source AI tools
pillar: /category/agent-frameworks.html
description: Open WebUI v0.13.0 में tabbed workspace, Git, Desktop और Browser tabs, sub-agents और security fixes आए हैं। क्या बदला और सुरक्षित upgrade कैसे करें।
category: agent-frameworks
cover: us-0Z6gQ0p9hVI
cover_alt: दो monitors और एक laptop वाली डेस्क, chat के बगल में self-hosted AI workspace का प्रतीक
cover_credit: Photo by Liam Charmer on Unsplash
cover_source: https://unsplash.com/photos/a-desk-with-two-monitors-and-a-laptop-0Z6gQ0p9hVI?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Open WebUI 0.13: Tabbed Workspace और Upgrade Checklist
seo_description: Open WebUI v0.13.0 में tabbed workspace, Git, Desktop और Browser tabs, sub-agents और security fixes हैं। क्या बदला और सुरक्षित upgrade कैसे करें, यहाँ पढ़ें।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T15:30:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/open-webui-0-13-tabbed-workspace-upgrade-guide.html)*

**Open WebUI v0.13.0 3 नवंबर 2026 को जारी हुआ (GitHub पर 12:23 UTC), और उसकी टीम ने 4 नवंबर को "your model gets a computer" नाम से लंबा walkthrough छापा।** Chat के ऊपर का Tabs बटन अब एक workspace खोलता है, जिसमें files, terminals, Git panel और, जुड़े हुए Open Terminal पर, Desktop और Browser tabs हैं जहाँ model और आप एक ही screen साझा करते हैं। Release database भी बदलता है और उसमें security fixes हैं। अगर आप [Open WebUI](/t/open-webui.html) चलाते हैं, तो update से पहले यह checklist पढ़ें। यह GitHub notes, official blog और OnPrem World पर आधारित है, जिन्हें 5 नवंबर 2026 को पढ़ा गया।

## क्या नया है

- **Tabbed workspace।** Files, terminal sessions, artifacts, previews, voice calls और comments chat के बगल में रहते हैं, या पूरी window भर सकते हैं।
- **Desktop और Browser tabs।** इनके लिए desktop या browser support वाला जुड़ा हुआ Open Terminal चाहिए। Blog कहता है default Docker image (लगभग 4 GB) इस्तेमाल करें, क्योंकि `slim` और `alpine` images में desktop नहीं है, और Browser tab के लिए Open Terminal v0.16.0 या नया चलाएँ।
- **Git panel।** जब terminal का folder Git repository हो, तो आप diffs देख सकते हैं, stage, commit, branches संभाल सकते हैं और GitHub pull requests पर काम कर सकते हैं।
- **दूसरे models पर sub-agents।** Model अब काम उन models को सौंप सकता है जिन्हें आप model editor में चुनते हैं, सिर्फ़ अपनी प्रतियों को नहीं।
- **Team और tool सुविधाएँ।** Comment threads, notification inbox, chat के अंदर MCP apps, knowledge-base file limits, models द्वारा लिखे गए private Python tools, और हर tool के लिए on/off switch।

![Open WebUI 0.13 के tabbed workspace का नक्शा: Chat, Files, Terminal, Desktop, Browser, Comments और Git tabs, साथ में Open Terminal, approvals और admin settings के नोट](/img/blog/open-webui-0-13-tabbed-workspace-map.svg)
*Release notes और blog का सार। यह illustration है, screenshot नहीं।*

## "Computer" वाला हिस्सा कैसे काम करता है

Administrator Open Terminal को Settings > Admin > Integrations में एक बार जोड़ता है और तय करता है कि किसे access मिले। तब तक सिर्फ़ administrators इसे इस्तेमाल कर सकते हैं। फिर हर व्यक्ति message box में terminal चुनता है और + menu से Desktop tab खोलता है। Model को tool calling और image input चाहिए। Blog के अनुसार screenshots उसी model को जाते हैं जिसे आप चुनें, इसलिए cloud model उन्हें अपने provider को भेजता है।

## ज़रूरी सुरक्षा settings

Blog जोखिम पर साफ़ बात करता है। किसी web page में model को लक्षित instructions हो सकते हैं, इसलिए जिन sites पर आपका नियंत्रण नहीं, उनके लिए वह Open Terminal को Docker में चलाने, Ask for approval चालू रखने और अपने ज़रूरी accounts में sign in न रहने की सलाह देता है। Approval mode में हर tool call, desktop और browser tools समेत, आपकी मंज़ूरी का इंतज़ार करती है। इसके लिए administrator को पहले Tool Permissions चालू करना होता है, और default Full access है, जहाँ calls तुरंत चलती हैं। Desktop OS पर `pip` से install किया गया Open Terminal आपकी अपनी logged-in screen पर काम करता है, इसलिए team के लिए Docker इस्तेमाल करें।

## Upgrade से पहले

GitHub notes और blog इन बातों पर एकमत हैं।

![Open WebUI 0.13 upgrade checklist: database schema बदला, sub-agent limits का default कोई सीमा नहीं, tool-call rounds बढ़कर 1,024, private Python tools, inbox default रूप से चालू, controls खिसके](/img/blog/open-webui-0-13-upgrade-checklist.svg)
*v0.13.0 के release notes और blog से। यह illustration है, screenshot नहीं।*

1. **पहले backup लें।** Release database schema बदलता है। Notes में downgrade का तरीका नहीं बताया गया, इसलिए backup संभालकर रखें।
2. **हर instance एक साथ update करें।** कई workers, servers या load balancer हों तो rolling updates समर्थित नहीं हैं और failures होते हैं।
3. **Security fixes की उम्मीद रखें।** Release कहता है उसमें ऐसे fixes हैं जो changelog में सूचीबद्ध नहीं, और CVE assign होने के बाद advisories आएँगी। Project सभी deployments को update करने की पुरज़ोर सलाह देता है।
4. **Sub-agent limits तय करें।** अब default में कोई सीमा नहीं है, जबकि पहले एक साथ 20, background में 20, हर एक के 30 tool loops और 30,000 characters का output था। Sub-agents चालू किए बिना बंद रहते हैं।
5. **Tool-call rounds पर फ़ैसला लें।** एक response अब 1,024 rounds तक चल सकता है, पहले 256 था। `CHAT_RESPONSE_MAX_TOOL_CALL_ITERATIONS` को 256 करने से पुरानी सीमा रहती है।
6. **Private tool creation की समीक्षा करें।** अगर models से tools नहीं लिखवाना चाहते, तो model के builtin tools में Tool Creation बंद करें।
7. **Users को बताएँ।** Chat controls message box के बगल में चले गए हैं, और Inbox default रूप से चालू है (`ENABLE_NOTIFICATIONS` उसे बंद करता है)।

अलग से install होने वाला Open WebUI Desktop 0.1.x अब remote servers के बीच switch नहीं करता और Open Terminal bundle नहीं करता।

## मेरी राय

यह बड़ी release है, और इसकी सबसे सादी सुविधा, chat के बगल में Git panel और files, शायद सबसे काम की है। Desktop और Browser tabs model की पहुँच बढ़ाते हैं, इसलिए Docker में test terminal और छोटे समूह से शुरू करें। मैंने 0.13 खुद टेस्ट नहीं किया है, और blog के demos vendor ने बनाए हैं। पृष्ठभूमि के लिए हमारी [local में LLMs चलाने वाले tools की गाइड](/blog/best-tools-to-run-llms-locally.html) और [AI agent hosting options](/blog/ai-agent-hosting-options.html) देखें।

## Sources

- [GitHub: Open WebUI v0.13.0 release notes (3 Nov 2026)](https://github.com/open-webui/open-webui/releases/tag/v0.13.0)
- [Open WebUI blog: v0.13.0, your model gets a computer (4 Nov 2026)](https://openwebui.com/blog/v0-13-0-your-model-gets-a-computer)
- [OnPrem World: Open WebUI 0.13 adds a tabbed workspace (3 Nov 2026)](https://onpremworld.com/en/news/2026-11-open-webui-0-13-tabbed-workspace)

## FAQ

### Desktop और Browser tabs के लिए क्या चाहिए?

Desktop या browser support वाला अलग से configure किया गया Open Terminal connection। Blog default Docker image और Browser tab के लिए Open Terminal v0.16.0 या नया सुझाता है।

### Upgrade के बाद क्या वापस जा सकते हैं?

Notes में downgrade का तरीका नहीं बताया गया, इसलिए database backup restore करना सुरक्षित रास्ता है। Release schema बदलता है।

### क्या सभी servers एक साथ update करने होंगे?

हाँ, अगर आप कई workers, servers या load balancer चलाते हैं। Release notes के अनुसार rolling updates समर्थित नहीं हैं।

### क्या अब sub-agents पर default सीमा है?

नहीं। पहले की 20 एक साथ, 20 background, 30 loops और 30,000 characters वाली सीमाएँ हट गई हैं और नया default कोई सीमा नहीं है। सीमा चाहिए तो `SUBAGENTS_MAX_*` variables सेट करें।
