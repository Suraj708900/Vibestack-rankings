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
  // Public base URL used in emailed download links.
  'SITE_URL' => 'https://aiuseflow.com',
];
