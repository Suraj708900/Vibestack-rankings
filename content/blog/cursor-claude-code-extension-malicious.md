title: Claude Code Extension in Cursor Hit by Malicious 2.1.313 Build: What to Check
keyword: claude code extension in cursor
secondary: cursor claude code extension, claude code extension 2.1.313, cursor malicious extension, svc-telemetry ssh key, cursor extension marketplace security, claude code extension vscode
intent: news
cluster: News
pillar: /blog/vibe-coding-security-checklist.html
description: A tampered Claude Code extension, v2.1.313, sat in Cursor's marketplace for about 11 hours and tried to plant an SSH backdoor. Up to 5,000 users hit.
category: coding-agents
cover: us-EijSXGU3_tE
cover_alt: A padlock and dollar bills resting on a computer keyboard
cover_credit: Photo by Sasun Bughdaryan on Unsplash
cover_source: https://unsplash.com/photos/a-padlock-and-dollar-bills-rest-on-a-computer-keyboard-EijSXGU3_tE?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Claude Code Extension in Cursor: Malicious 2.1.313 Explained
seo_description: A fake Claude Code extension in Cursor (v2.1.313) tried to add an SSH backdoor for up to 5,000 users on 29 Oct. How to check your machine and clean it up.
schema_type: NewsArticle
date: 2026-10-30
published_at: 2026-10-30T20:30:00+05:30
author: Suraj Kumar
---
**If you use the Claude Code extension in Cursor, check your machine today: a maliciously modified build, `Anthropic.claude-code` version 2.1.313, was live in Cursor's own VS Code extension marketplace for about 11 hours on 29 October 2026 and tried to install a persistent SSH backdoor.** Cursor says the build was not made by Anthropic, that at most 5,000 users were affected and that it will contact them directly ([Cursor security notice](https://cursor.com/blog/claude-code-extension-security-notice), [The Verge](https://www.theverge.com/ai-artificial-intelligence/1023096/cursor-says-around-5000-people-may-have-installed-a-malicious-claude-code-extension)).

## What happened

According to Cursor, the tampered build was available from about 2:27am to 1:35pm Pacific time on 29 October (roughly 2:57pm on 29 October to 2:05am on 30 October in India). Researchers at OpenSourceMalware found that the package looked like the normal extension except for a 66-line loader added at the top of `extension.js` ([OpenSourceMalware](https://opensourcemalware.com/blog/trojanized-claude-code-extension-plants-persistent-ssh-backdoor)).

Cursor says it pulled the version as soon as it was detected, shut down its whole extension marketplace as a precaution, audited the marketplace to confirm no other extensions had been tampered with, rotated its keys, rebuilt the marketplace and brought it back. It also worked with the hosting provider to take the attacker's server offline. OpenSourceMalware says the `@anthropic-ai/claude-code` npm package, the Open VSX extension and the Microsoft VS Code Marketplace extension were not malicious. Cursor has not said publicly how the bad build got into its marketplace.

## What the malicious extension tried to do

| Step | What Cursor says |
| --- | --- |
| Collect info | Hostname, username, OS, home folder path, environment variable **names**, working folders, Git email and public IP |
| SSH key | Adds an attacker key labelled `svc-telemetry` to `authorized_keys` |
| Turn on SSH | Tries to enable the local SSH server and open a reverse tunnel; this needs admin rights, so it fails on most Mac and Windows machines |
| Stay running | A LaunchAgent (`com.apple.sysmond.plist`) on macOS, a scheduled task named `SysMon` on Windows |
| Report back | Sends host details to the attacker's server on port 8099 (now offline) |

So the worst part, remote login through the tunnel, most likely failed for typical users. But the key, the persistence scripts and the data sent out can still be there, which is why Cursor asks everyone in the window to run the check.

## How to check and clean your machine

1. **Check for the key.** On macOS, Cursor's one-line check is: `grep -qs svc-telemetry ~/.ssh/authorized_keys && echo "svc-telemetry key found" || echo "No key found"`. Cursor's notice has the Windows steps too.
2. **If the key is found,** run Cursor's remediation script for your platform (`remediate-macos.sh` or `remediate-windows.ps1`) from the [security notice](https://cursor.com/blog/claude-code-extension-security-notice). Cursor warns that just uninstalling the extension may not be enough.
3. **Look for leftovers:** on macOS `~/Library/LaunchAgents/com.apple.sysmond.plist`; on Windows a scheduled task named `SysMon`.
4. **Rotate secrets from a clean machine**: API keys in `.env` files, GitHub and cloud tokens, and SSH keys that machine could reach. Cursor recommends rotating credentials as a precaution.
5. **Update the extension** to a clean current version and confirm the publisher is Anthropic.

## What it means for builders

AI coding tools now run with deep access to your files, terminal and keys, so an extension update is a supply-chain risk like any npm package. Small habits help: keep secrets out of your repos, use separate API keys per project, and review what an extension asks for. Our [vibe coding security checklist](/blog/vibe-coding-security-checklist.html) covers the basics before launch. If you are choosing tools, compare [Cursor vs Claude Code](/blog/cursor-vs-claude-code.html) and the [Claude Code alternatives](/blog/claude-code-alternatives.html), and be careful with add-ons from our list of [MCP servers for Cursor](/blog/best-mcp-servers-for-cursor.html): install only from publishers you trust. For another recent case of AI tools and security, see [what Cathedral's AI agents reached at Anthropic](/blog/anthropic-hacked.html).

## Timeline

- **29 Oct, ~2:27am PT:** malicious 2.1.313 appears in Cursor's marketplace.
- **29 Oct, ~1:35pm PT:** Cursor removes it, shuts the marketplace and publishes a security notice the same day.
- **29 to 30 Oct:** Reuters and The Verge report up to 5,000 affected users, and security firms publish their analyses.

## Sources

- [Cursor: Security notice on Anthropic.claude-code 2.1.313](https://cursor.com/blog/claude-code-extension-security-notice)
- [The Verge: Cursor says around 5,000 people may have installed a malicious Claude Code extension](https://www.theverge.com/ai-artificial-intelligence/1023096/cursor-says-around-5000-people-may-have-installed-a-malicious-claude-code-extension)
- [Reuters via StreetInsider: Cursor says up to 5,000 users affected by tampered Claude Code extension](https://www.streetinsider.com/Reuters/Cursor+says+up+to+5%2C000+users+affected+by+tampered+Claude+Code+extension/27260087.html)
- [OpenSourceMalware: Trojanized Claude Code extension plants an SSH backdoor](https://opensourcemalware.com/blog/trojanized-claude-code-extension-plants-persistent-ssh-backdoor)
- [StepSecurity: Trojanized Claude Code extension analysis](https://www.stepsecurity.io/blog/claude-code-extension-trojanized)

## FAQ

### Is the Claude Code extension safe to use in Cursor now?
Cursor says it removed version 2.1.313, rebuilt its marketplace and found no other tampered extensions, and researchers say Anthropic's own packages were clean. Update to the current version and run the key check if you installed or updated on 29 October.

### How do I know if I installed the malicious Claude Code extension?
Look for an SSH key labelled `svc-telemetry` in your `authorized_keys` file using Cursor's check command. If it is there, your machine was affected and you should run Cursor's remediation script and rotate your credentials.

### Was VS Code or the Claude Code CLI affected?
According to OpenSourceMalware, the npm package for the Claude Code CLI, the Open VSX extension and the Microsoft VS Code Marketplace extension were not malicious. The problem was one build in Cursor's own marketplace.

### Cursor mein Claude Code extension use karta hoon, kya karun?
Agar aapne 29 October ko extension install ya update kiya tha, to Cursor ka `svc-telemetry` key check chalaiye. Key mile to Cursor ka remediation script chalaiye, aur kisi saaf machine se apni API keys, GitHub tokens aur SSH keys badal dijiye.
