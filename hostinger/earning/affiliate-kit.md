# AIUseFlow affiliate application kit (draft, 26 Oct 2026, IST)

Nothing has been applied for or signed up. Terms were re-read today from the official pages linked below; they change, so re-check on the day you apply. Where a fact was not on an official page it is marked **unconfirmed**.

## Summary

| Program | Apply here (official) | Commission | Cookie / window | Payout min | India | Fit for AIUseFlow (directory/review site) |
|---|---|---|---|---|---|---|
| n8n | https://n8n.io/affiliates/ → PartnerStack (`dash.partnerstack.com/application?company=n8n&group=affiliates2025`, from our 16 Oct research) | 30% of n8n Cloud referrals for 12 months | Not stated on page | EUR 100, monthly, **PayPal required** | Not restricted on page ("Anyone can become an n8n affiliate") | **Good**. Blog posts explicitly encouraged; no misleading promotion |
| ElevenLabs | https://elevenlabs.io/affiliates (terms: https://elevenlabs.io/affiliates-terms, updated 10 Jun 2026) | 22% Starter/Creator/Pro/Scale, 11% Business, first 12 months | 90 days (https://elevenlabs.io/affiliate) | $5 threshold (help centre); paid 1st-15th monthly via PartnerStack, commission becomes active 90 days after first payment | Not restricted on page; natural persons only, KYC + tax forms required | **Good**. Must be able to prove site ownership; no cookie stuffing/coupon claims |
| HeyGen | https://www.heygen.com/affiliate-program (now "Social Creator Program") | 35% recurring for 3 months | 30 days | $100, PayPal, 60-day verification | Not stated | **Not eligible as-is**: "Original video content only — no SEO/blog-only promotion"; wants 5K+ followers on one platform. Skip unless Suraj has a video channel with 5K+ followers |
| Notion | https://www.notion.com/affiliates (PartnerStack) | Up to $50 per activated signup + 20% year-one revenue | 180 days to upgrade, last click | Not stated | Not stated | **Closed now**: page says "Program is currently not accepting new affiliates". Check again later |
| Lovable | https://lovable.dev/partners/affiliates → "affiliate platform" (Impact per third-party sources, **unconfirmed**) | "Up to $100 for each first-time subscriber" (one-time) | Not on official page (third parties say 7 or 30 days, **unconfirmed**) | "Low minimum threshold", monthly | Not stated | **Good**. Blog/social/newsletter allowed on official page. Do not confuse with the Lovable *Partner* (agency) programme |

Recommended order: **ElevenLabs → n8n → Lovable**. HeyGen and Notion: no application now (record why).

## Site description (real facts only, paste as-is)

**Short (1-2 lines):**
AIUseFlow (https://aiuseflow.com) is an independent AI tools directory and blog run by Suraj Kumar from Patna, India. It lists about 760 AI tools with hands-on notes, pricing and official links, plus around 300 guides, comparisons and news posts.

**Long (application "describe your audience/promotion"):**
AIUseFlow.com is an independent directory of about 760 AI tools (coding agents, app builders, voice/audio, video, automation, writing and more) with roughly 300 blog posts: tutorials, "X vs Y" comparisons and AI news. Each tool has its own page with what it does, who it suits, pricing notes and a link to the official site. Readers are builders, creators and small teams choosing AI tools. I plan to promote [TOOL] on its tool page, in relevant category and comparison pages, and in tutorials (for example [n8n: automation workflow guides / ElevenLabs: AI voice and text-to-speech guides / Lovable: AI app builder comparisons]). Every page carries a clear affiliate disclosure, sponsored content is always labelled, and I do not use paid search on brand terms, coupons I was not given, or cookie stuffing.

Do **not** add traffic, subscriber or revenue numbers unless you copy them from GA/Search Console yourself.

Fields commonly asked: Website = https://aiuseflow.com · Country = India · Promotion methods = Website/blog, (newsletter only if you actually send one) · Paid ads = No.

## Step list for Suraj

1. Make sure you have: a PayPal account (n8n requires it), PAN, bank details, and are ready to fill the **W-8BEN** tax form (India, individual).
2. **ElevenLabs**: open https://elevenlabs.io/affiliates → "Join today" → sign up/log in to PartnerStack → paste the long description (TOOL = ElevenLabs) → set withdrawals (bank/PayPal) and tax form in PartnerStack.
3. **n8n**: open https://n8n.io/affiliates/ → apply (same PartnerStack account) → paste description (TOOL = n8n) → add PayPal email.
4. **Lovable**: open https://lovable.dev/partners/affiliates → "Apply" → (likely Impact.com account) → paste description (TOOL = Lovable) → note the cookie length shown in the dashboard and send it to me.
5. When approved, send me **only the referral link** each program gives you (never passwords). I will put it into `affiliates.json` on preview first.
6. HeyGen: skip (blog-only not allowed). Notion: closed; re-check https://www.notion.com/affiliates in a month.
7. GST/income tax on affiliate income: ask a CA; I cannot give tax advice.

## Affiliate disclosure text

**Hinglish:** Disclosure: AIUseFlow ke kuch links affiliate links hain. Agar aap in links se koi tool khareedte hain, to humein bina aapke extra kharch ke chhota commission mil sakta hai. Isse hamari rankings ya reviews par koi asar nahi padta; hum sirf wahi likhte hain jo humne check kiya hai. Sponsored listings hamesha "Sponsored" label ke saath dikhti hain.

**English:** Disclosure: Some links on AIUseFlow are affiliate links. If you buy through them, we may earn a commission at no extra cost to you. This never affects our rankings or reviews. Paid placements are always labelled "Sponsored".

**Short (next to a button):** "Affiliate link — we may earn a commission at no extra cost to you."

(The site footer already carries a similar disclosure; the plan is to also show the short line on any tool page whose /go/ link is active.)

## Plan: affiliate links via /go/ redirects (NOT deployed)

How it already works: `/go/<slug>` → `api/go.php` reads `affiliates.json`; it redirects to `affiliate_url` only when `status` is `active`, the URL is `https://` and today is inside `start`/`end`; otherwise it falls back to `official_url`. Every click is logged as kind `aff`. Slugs already present: `n8n`, `elevenlabs`, `heygen`, `lovable` (Notion has no entry; tool pages `t/notion.html`, `t/notion-ai.html` exist).

Steps once a link is approved:
1. In `affiliates.json` set for that slug: `affiliate_url` = exact link from the program, `program` = "PartnerStack"/"Impact", `commission_note` (e.g. "22% for 12 months"), `start` = approval date, `status` = "active". Never invent codes.
2. Make sure tool-page buttons point to `/go/<slug>` with `rel="sponsored nofollow noopener"`, and show the short disclosure line near the button when active.
3. Build preview (`VARIANT=preview bash hostinger/make_dist.sh`), upload to preview, test `curl -I https://preview.aiuseflow.com/go/<slug>` → 302 to the affiliate URL; set `status` back to `pending` → 302 to official URL.
4. Only after Suraj approves: production deploy.
5. Monthly: compare `aff` click logs with network dashboards; remove links for programs that close.
