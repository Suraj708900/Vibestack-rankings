# Preview only: Patna / Bihar website service page (1 Dec 2026)

Live `public_html` outside `preview/` was not touched.

## Preview URL
https://preview.aiuseflow.com/websites-patna.html

Canonical (for when the page is approved to go live): https://aiuseflow.com/websites-patna.html

The preview copy has `meta robots noindex, nofollow`. The preview host already sends `X-Robots-Tag: noindex, nofollow, noarchive`. The page is **not** in the live sitemap or live nav.

## Draft prices (for Suraj to confirm — not a live offer)
Market context: Patna agencies such as Givni list websites from Rs 5,900. AIUseFlow tooling cost is ₹0. Domain and hosting are paid separately by the client.

| Tier | Draft price | Scope |
|---|---|---|
| Starter | ₹7,999 | 1–3 pages |
| Business | ₹14,999 | up to 8 pages |
| Complete | ₹24,999 | up to 15 pages |

## WhatsApp
Placeholder only: `https://wa.me/91XXXXXXXXXX`. Visible banner: "WhatsApp number pending confirmation." No number was guessed.

## Form
POST to existing `https://aiuseflow.com/api/business-lead.php` (same field names as the homepage AI Solutions form: name, email, phone, phone_country, message, source, website, elapsed). `source=websites-patna`. Mailto fallback: contact@aiuseflow.com. Preview has no copy of this PHP, so the form uses a classic POST to the live API (JSON fetch would be cross-origin and rejected). No test lead was submitted.

## Files on preview
- `~/domains/aiuseflow.com/public_html/preview/websites-patna.html`
- `~/domains/aiuseflow.com/public_html/preview/assets/patna-websites/websites-patna-c25419e244ae.css`
- `~/domains/aiuseflow.com/public_html/preview/assets/patna-websites/websites-patna-form-dc20220aec61.js`

## Backup
`~/aiuseflow_preview_backup_20261201_patna_page/`

To remove this preview page:

```
rm -f ~/domains/aiuseflow.com/public_html/preview/websites-patna.html
rm -rf ~/domains/aiuseflow.com/public_html/preview/assets/patna-websites
```
