title: JetBrains Air में GitHub Copilot: Local बनाम Cloud Tasks और ध्यान देने की बातें
keyword: github copilot jetbrains air हिंदी
secondary: jetbrains air cloud tasks copilot
intent: informational
cluster: AI coding agents
pillar: /category/coding-agents.html
description: GitHub Copilot अब JetBrains Air में agent है (3 Nov)। Local और cloud सेटअप, cloud tasks आपके Copilot plan पर कैसे चलते हैं, और credits व branch की सावधानियाँ।
category: coding-agents
cover: us-Im_cQ6hQo10
cover_alt: दो developers monitors पर code पर साथ काम करते हुए, JetBrains Air में GitHub Copilot tasks चलाने का प्रतीक
cover_credit: Photo by Compagnons on Unsplash
cover_source: https://unsplash.com/photos/people-coding-at-monitors-in-workspace-Im_cQ6hQo10?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: JetBrains Air में GitHub Copilot: Local बनाम Cloud Tasks
seo_description: GitHub Copilot अब JetBrains Air में, local या cloud में आपके Copilot plan पर। सेटअप के कदम, task lifecycle और credits की सावधानियाँ।
schema_type: Article
language: hi
date: 2026-11-05
published_at: 2026-11-05T12:30:00+05:30
author: Suraj Kumar
---
*English version: [Read this article in English](/blog/github-copilot-jetbrains-air-cloud-tasks-guide.html)*

**3 नवंबर 2026 को GitHub और JetBrains ने बताया कि [GitHub Copilot](/t/github-copilot.html) को अब [JetBrains](/t/jetbrains.html) Air में agent के रूप में चुना जा सकता है। आप Copilot tasks अपनी मशीन पर JetBrains IDE के अंदर चला सकते हैं, या Air Teams के ज़रिए cloud में, और दोनों आपके मौजूदा Copilot plan पर चलते हैं, JetBrains AI credits पर नहीं।** अगर आपकी कंपनी पहले से Copilot के पैसे देती है और आप Air का multi-agent workflow चाहते हैं, तो यह काम का है। यह गाइड दोनों modes, उनका सेटअप, और वे बातें बताती है जिन्हें GitHub और JetBrains दोनों चूक जाने लायक बताते हैं। दोनों की घोषणाओं से 5 नवंबर 2026 को मिलाया गया।

## क्या बदला

Air JetBrains का वह app है जिसमें आप coding tasks agents को सौंपते हैं। अब यह Agent Client Protocol (ACP) के ज़रिए official GitHub Copilot CLI चलाता है, उन agents के साथ जो वह पहले से देता है। GitHub के changelog के अनुसार आप कई agent sessions एक साथ देख सकते हैं, उन्हें project context और IDE tools दे सकते हैं, और बदलावों की समीक्षा अपने code के बगल में कर सकते हैं। Air में Copilot को सामान्य GitHub Copilot plugin के साथ इस्तेमाल कर सकते हैं।

## Local tasks: जल्दी शुरुआत

Local mode में Copilot subscription चाहिए, Air Teams नहीं। अपने JetBrains IDE में Air install करें, agent picker में GitHub Copilot चुनें, GitHub से sign in करें, task लिखें और Send दबाएँ। Editors की तुलना कर रहे हों तो हमारी [Copilot vs Cursor तुलना](/blog/github-copilot-vs-cursor.html) और [best AI code editors सूची](/blog/best-ai-code-editor-2026.html) संदर्भ देती हैं।

## Cloud tasks: क्या चाहिए

Cloud mode के लिए चाहिए: Air Teams इस्तेमाल करने वाले संगठन (business plan) में JetBrains Account, एक Copilot subscription, और आपके Air administrator द्वारा चालू किया गया Copilot। दो रास्ते हैं:

- **Browser:** Air खोलें, Settings, VCS Providers में जाकर GitHub जोड़ें। Task बनाएँ, repository और remote branch चुनें, GitHub Copilot चुनें और prompt भेजें।
- **IDE:** Air plugin में environment selector से **Cloud** चुनें, repository और branch चुनें, पूछे जाने पर GitHub app authorize करें, फिर Copilot चुनें।

पहले अपना काम push करें। JetBrains कहता है कि cloud agents remote branch से काम करते हैं, इसलिए आपके unpushed local बदलाव उन्हें नहीं दिखते।

![Air में local और cloud Copilot tasks की तुलना: सेटअप के कदम और ज़रूरतें](/img/blog/copilot-air-local-vs-cloud.svg)
*GitHub और JetBrains के बताए local और cloud रास्ते। यह illustration है, screenshot नहीं।*

## Cloud task कैसे चलता और खत्म होता है

हर cloud task को नई virtual machine मिलती है। Copilot एक Docker container में काम करता है जिसमें आपका GitHub account sign in होता है, traffic एक proxy से गुज़रता है, और अगले task तक कुछ आगे नहीं जाता। Air के docs lifecycle की तीन बातें जोड़ते हैं:

- हर agent turn के बाद उसका output अलग task branch पर commit और push हो जाता है। आपकी समीक्षा के लिए पहले कुछ stage नहीं होता।
- आपके हाथ से किए बदलाव uncommitted रहते हैं, इसलिए अगले prompt से पहले उन्हें commit करें, वरना वे agent के commit में चले जाएँगे।
- 75 मिनट की निष्क्रियता के बाद environment suspend हो जाता है (आप resume कर सकते हैं), और 24 घंटे की निष्क्रियता के बाद task archive हो जाता है। Archive हुए tasks resume नहीं होते, पर नतीजे branch पर बने रहते हैं।

![Air cloud task की timeline: agent turn का task branch पर commit, 75 मिनट निष्क्रिय रहने पर suspend, 24 घंटे निष्क्रिय रहने पर archive, नतीजे branch पर रहते हैं](/img/blog/copilot-air-cloud-task-lifecycle.svg)
*JetBrains के Air documentation की lifecycle समय-सीमाएँ। यह illustration है, screenshot नहीं।*

आप task branch से pull request खोल सकते हैं। Air के docs कहते हैं कि browser में built-in review pass नहीं है, जबकि Air app में है।

## Rollout से पहले की सावधानियाँ

- **Credits।** Air Copilot usage देख या सीमित नहीं कर सकता, और Air administrators Copilot को बंद कर सकते हैं पर spending limits नहीं लगा सकते। Usage GitHub पर देखें। JetBrains कहता है कि credits खत्म होने पर Air चेतावनी नहीं देता, इसलिए शुरू होते ही fail होने वाला task बता सकता है कि credits नहीं बचे।
- **Plan का चुनाव।** आप हर task के लिए यह नहीं चुन सकते कि निजी Copilot plan इस्तेमाल हो या संगठन का।
- **Automations।** Air schedule पर या नए pull request जैसी घटनाओं पर tasks चला सकता है, आपके Copilot plan से। JetBrains पहली automation के रूप में हफ़्ते की dependency update सुझाता है, और चेताता है कि व्यस्त repository पर review automation credits तेज़ी से खर्च कर सकती है।
- **Permissions।** Copilot को Air से जोड़ने पर Copilot permissions नहीं माँगी जातीं; Air शायद cloud environment शुरू होते समय ही आपका subscription या credits जाँचे।

## हमारी राय

अगर आप पहले से IntelliJ IDEA, PyCharm या WebStorm में काम करते हैं और Copilot के पैसे देते हैं, तो local mode आज़माने में कोई अतिरिक्त खर्च नहीं। Cloud tasks में ज़्यादा सावधानी रखें: task branch पर अपने-आप push सुविधाजनक है, पर usage limits न होने से automation की एक गलती आपका plan खत्म कर सकती है। एक छोटा manual cloud task आज़माएँ, GitHub का usage पेज देखें, और उसके बाद ही कुछ schedule करें। दोनों घोषणाएँ उन्हीं कंपनियों की हैं जो यह integration बेच रही हैं, इसलिए नतीजों की तुलना अपने सामान्य workflow से करें।

## Sources

- [GitHub Changelog: GitHub Copilot is now available in JetBrains Air (3 Nov 2026)](https://github.blog/changelog/2026-11-03-github-copilot-is-now-available-in-jetbrains-air/)
- [JetBrains Air blog: GitHub Copilot in Air](https://blog.jetbrains.com/air/2026/11/github-copilot-in-air/)
- [JetBrains Air docs: Run tasks in the cloud](https://www.jetbrains.com/help/air/run-tasks-in-cloud.html)

## FAQ

### क्या Air में Copilot tasks JetBrains AI credits इस्तेमाल करते हैं?

नहीं। GitHub के changelog के अनुसार tasks आपके मौजूदा GitHub Copilot plan पर चलते हैं, JetBrains AI credits पर नहीं।

### क्या Air में Copilot के लिए Air Teams चाहिए?

सिर्फ़ cloud tasks के लिए। Local tasks में Copilot subscription चाहिए, पर Air Teams नहीं।

### मेरे Copilot credits खत्म हो जाएँ तो क्या होगा?

Task session में error के साथ fail हो जाता है। JetBrains कहता है कि Air पहले से चेतावनी नहीं देता, इसलिए GitHub पर अपना usage देखते रहें।

### क्या archive हुआ cloud task फिर शुरू कर सकते हैं?

नहीं। Archive हुए tasks resume नहीं होते, पर उनके नतीजे task branch पर रहते हैं और वहाँ से pull request खोली जा सकती है।
