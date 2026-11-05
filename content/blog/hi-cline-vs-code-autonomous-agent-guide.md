title: Cline IDE गाइड: Real Coding Tasks के लिए Human-in-the-Loop तरीका
keyword: cline vs code agent गाइड हिंदी
secondary: cline ai coding agent tutorial hindi
intent: informational
cluster: AI coding agents
pillar: /category/coding-agents.html
description: Cline VS Code और अन्य IDEs के लिए open-source coding agent है। Install करें, model path चुनें, और असली bug पर approve-every-step workflow चलाएँ।
category: coding-agents
cover: us-DuHKoV44prg
cover_alt: Desk पर काला computer keyboard, Cline IDE agent workflows का उदाहरण
cover_credit: Photo by Fotis Fotopoulos on Unsplash
cover_source: https://unsplash.com/photos/black-computer-keyboard-DuHKoV44prg?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Cline IDE Agent गाइड: Install, Approve, सुरक्षित Bug Fix
seo_description: VS Code और अन्य IDEs के लिए Cline गाइड: extension install, Cline provider/ClinePass/BYOK चुनें, और human-in-the-loop coding सुरक्षित रखें।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T10:32:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/cline-vs-code-autonomous-agent-guide.html)*

[Cline](/t/cline.html) open-source AI coding agent है जो आपके editor में रहता है (CLI, desktop app और SDK भी)। आधिकारिक docs के अनुसार यह files पढ़/लिख सकता है, terminal commands चला सकता है और browser इस्तेमाल कर सकता है — **हर action के लिए आपकी स्पष्ट अनुमति** के साथ। यही इस गाइड का केंद्र है: Cline install करके असली task पर repo सौंपे बिना काम करना।

## IDE में इंस्टॉल

[Cline install docs](https://docs.cline.bot/getting-started/installing-cline) से:

1. VS Code, Cursor, Windsurf, VSCodium या Antigravity में Extensions खोलें (`Ctrl/Cmd+Shift+X`)।
2. **Cline** खोजकर install करें (Windsurf/VSCodium पर Open VSX; flow वही)।
3. Sidebar से Cline खोलें।
4. Provider setup पूरा करें: Cline usage-billing, **ClinePass**, या अपना key।

JetBrains: Plugins Marketplace से install, restart, फिर **View → Tool Windows → Cline**। CLI के लिए `npm install -g cline` और open-weight models के लिए desktop app भी है।

[VS Marketplace listing](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev) वही बात कहती है: permission के बाद ही files, commands और browser।

![Cline human-in-the-loop approval workflow](/img/blog/cline-approval-loop.svg)

## Model access कैसे चुनें

Cline overview तीन मुख्य रास्ते बताता है:

- **Cline provider (usage billing):** तेज़ sign-in, built-in billing, docs में बताए free model options।
- **ClinePass:** docs में flat **$9.99/month** — लोकप्रिय open coding models पर ज़्यादा usage का दावा; खरीदने से पहले live price जाँचें।
- **Bring your own key:** Anthropic, OpenAI, Gemini, OpenRouter, Bedrock, local Ollama/LM Studio आदि।

![Cline के तीन model access विकल्प](/img/blog/cline-model-access.svg)

## एक असली bug के लिए सुरक्षित workflow

1. पहले **commit या stash** करें।
2. File explorer के साथ Cline खोलें ताकि workspace changes दिखें।
3. **संकीर्ण task** दें: क्या टूटता है, reproduce कैसे, “done” की परिभाषा (tests, lint)।
4. Cline को explore करने दें — Marketplace के अनुसार वह structure पढ़ता है, search करता है और context संभालता है।
5. Approve से पहले **हर diff और command** पढ़ें। Secrets, production deploy या unrelated folders पर reject करें।
6. खत्म होने पर अपने tests चलाएँ। गलत रास्ते पर Marketplace में वर्णित checkpoints (compare/restore) उपयोगी हैं।

उदाहरण prompt:

> “Failing test: `tests/auth.test.ts` missing token पर 401 expect करता है। Handler ढूँढो, सिर्फ वही path ठीक करो, auth test file चलाओ, और रुको। Unrelated modules refactor मत करो।”

## कब चमकता है (और कब नहीं)

**अच्छा fit:** multi-step bug fixes, tests के साथ छोटा feature, अपरिचित module explore करना, या MCP से tools बढ़ाना जब approval UI चाहिए।

**कमज़ोर fit:** बड़े mechanical renames जो script से हो जाएँ, जहाँ diffs review न हों, या जहाँ terminal access अस्वीकार्य हो।

तुलना के लिए देखें: [Claude Code alternatives](/blog/claude-code-alternatives.html) और [best AI coding agents](/blog/best-ai-coding-agents.html)।

## Sources

- [Cline overview (docs.cline.bot)](https://docs.cline.bot/cline-overview)
- [Installing Cline](https://docs.cline.bot/getting-started/installing-cline)
- [Cline docs index (llms.txt)](https://docs.cline.bot/llms.txt)
- [VS Marketplace: Cline (saoudrizwan.claude-dev)](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev)
- [cline.bot](https://cline.bot/)

## FAQ

### क्या Cline मुफ़्त है?

Extension open source है और VS Marketplace पर है। Model usage आपके path पर निर्भर करता है (Cline credits, ClinePass, या अपने API/local models)। वर्तमान कीमत Cline site/docs पर देखें।

### क्या हर command की approval ज़रूरी है?

Docs और Marketplace human-in-the-loop approval पर ज़ोर देते हैं। असली repositories पर इसे चालू रखें।

### क्या Cline के साथ local models चल सकते हैं?

हाँ। Docs में Ollama, LM Studio आदि local guides हैं।

### Cline और कहाँ चलता है?

VS Code-compatible editors के अलावा JetBrains, CLI (`npm i -g cline`), desktop app, SDK (`@cline/sdk`) और parallel agents के लिए Kanban preview।
