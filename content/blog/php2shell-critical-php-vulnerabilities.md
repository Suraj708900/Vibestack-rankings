title: PHP2Shell: Critical PHP Flaws Force Urgent Patching and Take Government Sites Offline
keyword: php2shell
secondary: php vulnerability october 2026, cve-2026-109618, cve-2026-109619, php 8.3.36, php security update
intent: news
cluster: News
pillar: /category/hosting.html
description: PHP released 8.5.12, 8.4.27, 8.3.36 and 8.2.35 on 21 October 2026 to fix two critical remote code execution flaws nicknamed PHP2Shell. Who is affected and what to do.
category: hosting
cover: p-11086520
cover_alt: Streak of light crossing a dark night sky
cover_credit: Photo via Pexels
cover_source: https://www.pexels.com/photo/11086520/
cover_license: Pexels License (free to use, no attribution required) https://www.pexels.com/license/
seo_title: PHP2Shell: Critical PHP Flaws and How to Patch
seo_description: PHP shipped 8.5.12, 8.4.27, 8.3.36 and 8.2.35 on 21 Oct 2026 to fix two critical remote code execution flaws called PHP2Shell. Who is at risk and what to do.
schema_type: NewsArticle
date: 2026-10-22
published_at: 2026-10-22T08:06:00+05:30
author: Suraj Kumar
updated: 2026-10-30
updated_at: 2026-10-30T14:30:00+05:30
---
On **21 October 2026**, the PHP project released emergency updates for two critical flaws that can let an attacker run code on a web server without logging in. US agencies CISA and the NSA urged immediate patching, and several European governments took websites offline as a precaution.

## What happened

According to the [PHP security advisory](https://www.php.net/), PHP 8.5.12, 8.4.27, 8.3.36 and 8.2.35 fix two vulnerabilities, CVE-2026-109618 and CVE-2026-109619, that "can allow unauthenticated remote code execution". The project says every PHP installation serving web requests is at risk, including PHP-FPM, Apache with mod_php, php-cgi, FrankenPHP and LiteSpeed, with mod_php the highest risk. The flaws were given the nickname "PHP2Shell".

[CISA](https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching) said it had not seen exploitation at the time it published, but told organisations that cannot update, or still run PHP 8.1 or older, to take PHP systems offline until patched. [CNBC](https://www.cnbc.com/2026/10/21/government-websites-go-dark-as-software-flaw-sparks-security-scramble.html) reported that government agencies in the Netherlands and Finland took sites offline before the fix landed, and [The Guardian](https://www.theguardian.com/technology/2026/oct/21/flaw-in-php-computer-language-leads-to-shutdown-of-websites-around-world) said Belgian, French and German sites were also taken down temporarily.

## Key details

| Item | Details (per PHP.net and CISA) |
|---|---|
| CVEs | CVE-2026-109618 (out-of-memory handling), CVE-2026-109619 (stale state between requests) |
| Severity | Critical; PHP's advance notice rated both CVSS v4.0 9.2 |
| Fixed versions | 8.5.12, 8.4.27, 8.3.36, 8.2.35 (and 8.6.0 RC4 for testers) |
| Older versions | 8.1 and earlier get no official updates; PHP published minimal source backports for 7.4, 8.0 and 8.1 |
| Released | 21 October 2026 |

## What it means for builders

- **Check your PHP version today.** If you run WordPress, Laravel or any PHP app on shared hosting, the fix is in the PHP runtime, not your plugins. As Wordfence told CNBC, WordPress auto-updates will not apply it, so ask your host or check your control panel.
- **Mitigations are partial.** PHP lists stopgaps (such as disabling `session.upload_progress`) but says only updating is a complete fix. A web application firewall may help briefly, according to CISA.
- **AI makes speed matter.** Experts quoted by CNBC warned that AI-assisted scanning could spread attacks quickly. Our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) and [free hosting guide](/blog/free-hosting-for-side-projects.html) cover the basics of keeping a small site patched.

## Timeline

- **20 October 2026:** PHP gives advance notice of a critical security release.
- **21 October 2026, about 14:00 UTC:** fixed versions released; CISA and NSA publish advisories.
- **21 October 2026:** government sites in several European countries go offline as a precaution (per CNBC and The Guardian).

## Sources

- [PHP.net: security advisory and releases](https://www.php.net/)
- [CISA: Critical Vulnerabilities in PHP Require Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching)
- [NSA advisory on PHP2Shell](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4630238/nsa-advisory-critical-patches-recommended-for-php-vulnerabilities/)
- [CNBC: Government websites go dark as software flaw sparks security scramble](https://www.cnbc.com/2026/10/21/government-websites-go-dark-as-software-flaw-sparks-security-scramble.html)
- [The Guardian: Flaw in PHP leads to shutdown of websites around world](https://www.theguardian.com/technology/2026/oct/21/flaw-in-php-computer-language-leads-to-shutdown-of-websites-around-world)

**Related reading:** [PHP2Shell Was Probed Four Days Before the Patch](/blog/php2shell-exploited-before-patch-amazon.html) and [How to Deploy a Vibe-Coded App](/blog/how-to-deploy-a-vibe-coded-app.html).

## FAQ

### Which PHP versions fix PHP2Shell?

PHP 8.5.12, 8.4.27, 8.3.36 and 8.2.35, all released on 21 October 2026, according to PHP.net.

### Is my WordPress site affected?

WordPress runs on PHP, so it depends on the PHP version your server runs. Wordfence told CNBC that WordPress automatic updates will not apply this fix, so check with your host.

### What if I cannot update right away?

CISA says organisations that cannot patch, or that run PHP 8.1 or older, should take PHP systems offline until they can update. PHP lists partial mitigations but says updating is the only safe choice.

### Has PHP2Shell been exploited?

CISA said it had not observed exploitation when it published its alert. CNBC reported claims of exploitation, and Cloudflare's CTO said early attacks were emerging.
