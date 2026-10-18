<?php
// PRIVATE config for the aiuseflow.com PHP API. Copy to <private dir>/config.php, chmod 600. Never commit the filled file.
return [
  // >= 32 random chars. Signs session cookies + download links. Generate: php -r 'echo bin2hex(random_bytes(32)),"\n";'
  'AUTH_SECRET' => '',
  // >= 24 random chars. Bearer token for /admin-orders.html (Authorization: Bearer <token>).
  'ADMIN_TOKEN' => '',
  // Resend (https://resend.com). Full-access key for audience contacts + sending.
  'RESEND_API_KEY' => '',
  'RESEND_AUDIENCE_ID' => '',
  // Sender on a VERIFIED Resend domain, e.g. 'AIUseFlow <orders@aiuseflow.com>'. Leave '' until verified (paid orders then return the link without emailing).
  'RESEND_FROM' => '',
  // Public contact address shown in download error messages. '' = "Contact us via aiuseflow.com".
  'SUPPORT_EMAIL' => '',
  // Contact form (/api/contact): messages are stored in storage/vs.sqlite (table contact_messages) first, then mailed with PHP mail().
  // CONTACT_FROM must be an address on aiuseflow.com (SPF). Create the contact@ mailbox in hPanel -> Emails first.
  'CONTACT_TO' => 'contact@aiuseflow.com',
  'CONTACT_FROM' => 'no-reply@aiuseflow.com',
  'CONTACT_DAILY_CAP' => 100,
  // true ONLY on preview.aiuseflow.com: no analytics writes, no contact e-mails (messages are still stored).
  'STAGING' => false,
  // Social login (buttons stay hidden until set). Google: OAuth Web client ID (public), Authorized JavaScript origins https://aiuseflow.com and https://www.aiuseflow.com.
  'GOOGLE_CLIENT_ID' => '',
  // GitHub OAuth App. Authorization callback URL: https://aiuseflow.com/api/oauth_github.php
  'GITHUB_CLIENT_ID' => '',
  'GITHUB_CLIENT_SECRET' => '',
  // Facebook Login app. Valid OAuth Redirect URI: https://aiuseflow.com/api/oauth_facebook.php
  'FB_APP_ID' => '',
  'FB_APP_SECRET' => '',
  // AI Playground chat + agent demo (https://console.groq.com/keys). Leave '' to show "coming soon". Optional overrides: GROQ_MODEL, CHAT_PER_IP_HOUR (20), CHAT_PER_IP_DAY (60), CHAT_DAILY_CAP (800 upstream calls/day).
  'GROQ_API_KEY' => '',
  // Transactional mail via Resend (contact notify + auto-ack, newsletter double opt-in, order emails). OFF unless true (see api/_mail.php).
  'MAIL_VIA_RESEND' => false,
  'MAIL_FROM' => 'AIUseFlow <noreply@aiuseflow.com>',
  // Owner notifications (contact form, new orders). Switch here once a site mailbox is confirmed.
  'OWNER_NOTIFY_TO' => '',
  // Optional reply-to for customer emails ('' = none; customer emails point to the contact form instead).
  'MAIL_REPLY_TO' => '',
  'MAIL_SIGNOFF' => 'Suraj Kumar',
  // Comma list; when non-empty ONLY these recipients get mail (staging safety). '' = everyone.
  'MAIL_ALLOW_ONLY' => '',
  // true = log to storage/mail.log, send nothing.
  'MAIL_DRY_RUN' => false,
  // Resend segment for confirmed newsletter subscribers (double opt-in path).
  'RESEND_SEGMENT_ID' => '',
  // Public base URL used in emailed download links.
  'SITE_URL' => 'https://aiuseflow.com',
];
