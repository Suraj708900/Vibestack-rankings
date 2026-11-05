title: Xcode के Coding Assistant में GitHub Copilot: Public Preview का सेटअप और सीमाएँ
keyword: github copilot xcode हिंदी
secondary: xcode 27.3 beta copilot
intent: informational
cluster: AI coding agents
pillar: /category/coding-agents.html
description: GitHub Copilot अब Xcode के built-in coding assistant में है (public preview, Xcode 27.3 beta)। ज़रूरतें, सेटअप के कदम, MDM नियंत्रण और जाँचने लायक बातें।
category: coding-agents
cover: us-0l1QuxkBDUw
cover_alt: डेस्क पर रखा MacBook Pro, Mac पर Xcode और GitHub Copilot से coding का प्रतीक
cover_credit: Photo by Marcin Nowak on Unsplash
cover_source: https://unsplash.com/photos/macbook-pro-0l1QuxkBDUw?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Xcode के Coding Assistant में GitHub Copilot: सेटअप गाइड
seo_description: GitHub Copilot अब Xcode 27.3 beta के built-in coding assistant में public preview के रूप में है। ज़रूरतें, सेटअप के कदम, MDM नियंत्रण और जाँचने लायक बातें।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T15:30:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/github-copilot-xcode-public-preview-guide.html)*

**4 नवंबर 2026 को GitHub ने बताया कि [GitHub Copilot](/t/github-copilot.html) अब Xcode के built-in coding assistant के अंदर काम करता है। यह public preview है और Xcode 27.3 beta से शुरू होता है।** एक दिन पहले आए Apple के अपने beta 1 release notes में भी इसे Coding Intelligence के तहत नई सुविधा बताया गया है। अगर आपकी टीम पहले से Copilot के पैसे देती है, तो अब आप Apple के native assistant में भी उसे इस्तेमाल कर सकते हैं, सिर्फ़ पुराने Copilot extension से नहीं। यह गाइड बताती है कि दोनों कंपनियाँ क्या कहती हैं, शुरुआत कैसे करें, और beta पर भरोसा करने से पहले क्या जाँचें। यह GitHub के changelog, Apple के documentation और 9to5Mac की रिपोर्ट पर आधारित है, जिन्हें 5 नवंबर 2026 को पढ़ा गया।

## क्या पुष्ट है

GitHub के changelog के अनुसार integration public preview में है और Xcode 27.3 beta से उपलब्ध है। मौजूदा GitHub Copilot for Xcode extension "अलग विकल्प" के रूप में बना रहता है, इसलिए आप अपना पसंदीदा workflow चुन सकते हैं। सभी Copilot plans समर्थित हैं। आपको Apple Developer Downloads से Xcode 27.3 beta चाहिए और Mac पर macOS Tahoe 26.6 या उससे नया संस्करण।

9to5Mac में उद्धृत Apple के release notes सिर्फ़ इतना कहते हैं: "GitHub Copilot is now available in the coding assistant." 9to5Mac जोड़ता है कि Xcode 27.3 के दिसंबर में macOS 27.3 और बाक़ी counterparts के साथ आने की उम्मीद है। यानी आज का संस्करण beta है और release से पहले Apple इसे बदल सकता है।

## Xcode की agent कहानी में यह कहाँ बैठता है

9to5Mac बताता है कि assistant कैसे बढ़ा: Xcode 26 में ChatGPT integration आया, फिर Anthropic का Claude। Xcode 26.3 ने OpenAI के Codex और Anthropic के Claude Agent के ज़रिए agentic क्षमताएँ जोड़ीं। Xcode 27 में Google Gemini, नया interface, interactive planning और multi-turn conversations आए। Copilot इस सूची का ताज़ा नाम है।

![Xcode में agent समर्थन की timeline: Xcode 26 में ChatGPT, फिर Claude, 26.3 में agentic Codex और Claude Agent, 27 में Gemini, 27.3 beta 1 में GitHub Copilot](/img/blog/xcode-coding-assistant-agent-timeline.svg)
*9to5Mac की रिपोर्ट से सरल की गई timeline। यह illustration है, screenshot नहीं।*

## शुरुआत कैसे करें

![Xcode में GitHub Copilot शुरू करने के चार कदम: Xcode 27.3 beta install करें, Settings और Intelligence खोलें, Copilot सेट करके sign in करें, फिर coding assistant sidebar में prompt दें](/img/blog/xcode-copilot-setup-steps.svg)
*GitHub के changelog और Apple के docs से लिए गए कदम। यह illustration है, screenshot नहीं।*

1. **Xcode 27.3 beta install करें**, macOS Tahoe 26.6 या नए पर। Production builds के लिए अपना stable Xcode रखें।
2. **Xcode > Settings > Intelligence खोलें।** GitHub के अनुसार coding assistant में Copilot यहीं सेट होता है। Apple के docs जोड़ते हैं कि coding assistant sidebar में "Get Started with Agents" भी वही settings खोलता है।
3. **Copilot चालू करें और sign in करें।** Agents के लिए Apple का सामान्य flow है: Get पर क्लिक करें, फिर Install, फिर Account row से sign in। Apple के पेज पर Copilot का नाम नहीं है और beta की screens अलग हो सकती हैं, इसलिए Xcode जो दिखाए वही अपनाएँ।
4. **Coding assistant में prompt दें।** Apple के अनुसार चालू agent को Xcode की क्षमताओं, जैसे आपका app build और test करना, तक अपने-आप पहुँच मिलती है।

## भरोसा करने से पहले क्या जाँचें

- **Project तक पहुँच।** Apple चेताता है कि चालू agent आपके prompts पर काम करते समय "आपकी project files और अन्य जानकारी" तक पहुँच सकता है। Client code पर इस्तेमाल से पहले Intelligence settings में "About Intelligence in Xcode & Privacy" पढ़ें।
- **Licence और policy।** GitHub कहता है सभी Copilot plans समर्थित हैं, पर अपने संगठन की Copilot policies अपने admin से जाँच लें।
- **Beta का व्यवहार।** यह public preview है। GitHub feedback GitHub Copilot for Xcode repository या Apple Feedback Assistant से माँगता है।
- **Managed Macs।** Apple के अनुसार MDM profile में `CodingAssistantAllowExternalIntegrations` को `false` करके coding assistant बंद किया जा सकता है। Apple के पेज पर यहाँ Copilot का नाम नहीं है, इसलिए IT टीमें test Mac पर पक्का कर लें कि key उसे भी कवर करती है।

## Copilot assistant या extension?

GitHub दोनों में कोई दर्जा नहीं देता। समझदारी यह है कि अपना मौजूदा extension setup रखें, assistant को किसी side project या throwaway branch पर आज़माएँ, और अपने Swift कामों पर दोनों की तुलना करें। दूसरे agents से तुलना के लिए हमारी [best AI coding agents](/blog/best-ai-coding-agents.html) गाइड देखें। अगर आप JetBrains tools भी इस्तेमाल करते हैं, तो हमारी [JetBrains Air में Copilot गाइड](/blog/github-copilot-jetbrains-air-cloud-tasks-guide.html) एक मिलते-जुलते launch को कवर करती है।

## मेरी राय

यह छोटी घोषणा है, पर असली फ़ायदा देती है: Copilot पर टिकी टीमों को Apple का native assistant इस्तेमाल करने के लिए दूसरा assistant नहीं चाहिए। लेकिन मुझे अभी कोई hands-on review या benchmark नहीं मिला, इसलिए गुणवत्ता या गति पर कोई दावा नहीं करता। इसे beta मानें, ग़ैर-ज़रूरी काम पर टेस्ट करें और Xcode 27.3 की अंतिम release में बदलावों पर नज़र रखें।

## Sources

- [GitHub Changelog: GitHub Copilot is now available in Xcode's coding assistant (4 Nov 2026)](https://github.blog/changelog/2026-11-04-github-copilot-is-now-available-in-xcodes-coding-assistant/)
- [9to5Mac: Xcode 27.3 adds GitHub Copilot to its built-in coding assistant (3 Nov 2026)](https://9to5mac.com/2026/11/03/xcode-27-3-adds-github-copilot-to-its-built-in-coding-assistant/)
- [Apple Developer: Setting up coding intelligence](https://developer.apple.com/documentation/xcode/setting-up-coding-intelligence.md)

## FAQ

### Coding assistant में Copilot के लिए कौन-सा Xcode संस्करण चाहिए?

GitHub के changelog के अनुसार Xcode 27.3 beta, macOS Tahoe 26.6 या नए वाले Mac पर। 9to5Mac के अनुसार Xcode 27.3 के दिसंबर में आने की उम्मीद है।

### क्या यह GitHub Copilot for Xcode extension की जगह लेता है?

नहीं। GitHub कहता है extension अलग विकल्प के रूप में बना रहता है, इसलिए आप अपने अनुकूल workflow चुन सकते हैं।

### कौन-से Copilot plans चलते हैं?

GitHub के changelog के अनुसार सभी Copilot plans समर्थित हैं। फिर भी आपके संगठन की policies सीमा लगा सकती हैं।

### क्या IT Xcode coding assistant को ब्लॉक कर सकता है?

Apple के docs के अनुसार managed devices पर `CodingAssistantAllowExternalIntegrations` MDM key को `false` करके coding assistant बंद किया जा सकता है।
