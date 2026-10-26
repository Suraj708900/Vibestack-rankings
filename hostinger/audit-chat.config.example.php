<?php
// Private config for /api/audit-chat and /api/scan. Copy to the PRIVATE dir as audit-chat.php
// (same folder as config.php: preview -> public_html/preview/_data/, which .htaccess denies; or a folder outside public_html).
// NEVER commit a real key. NEVER put it in JS or HTML. Edit it only via Hostinger File Manager / SFTP.
// Any OpenAI-compatible provider works: set base_url (without /chat/completions), model and api_key.
//   Google Gemini : https://generativelanguage.googleapis.com/v1beta/openai   (model e.g. gemini-2.5-flash-lite / see AI Studio)
//   Groq          : https://api.groq.com/openai/v1                           (model e.g. openai/gpt-oss-20b)
//   OpenRouter    : https://openrouter.ai/api/v1                              (model e.g. a ":free" model id)
//   OpenAI        : https://api.openai.com/v1                                 (paid; model e.g. gpt-4o-mini)
return [
  'enabled' => true,                         // kill switch: false pauses the chat (no AI calls)
  'base_url' => '',
  'model' => '',
  'api_key' => 'PASTE_SERVER_SIDE_API_KEY_HERE',   // placeholder = "AI not configured yet" (honest state, no answers)
  'free_per_day' => 10,                      // free questions per visitor per day (₹0, no card)
  'per_ip_per_day' => 10,
  'per_net_per_day' => 40,
  'global_per_day' => 300,                   // keep at or below your provider's free daily limit
  'cooldown_seconds' => 8,
  'burst_max' => 5, 'burst_window' => 600,
  'timeout_seconds' => 25, 'max_tokens' => 600, 'temperature' => 0.3,
  // Optional live scan via Google PageSpeed Insights API (off unless both are set):
  'scan_enabled' => false,
  'psi_key' => '',
  'scan_per_ip_per_day' => 3, 'scan_global_per_day' => 100,
];
