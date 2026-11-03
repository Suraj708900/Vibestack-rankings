<?php
// CLI only. Creates the private data dir + non-secret config, and writes a one-time setup token file (chmod 600). Prints nothing secret.
declare(strict_types=1);
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require __DIR__ . '/../lib/bootstrap.php';
$d = a_data_dir(); @chmod($d, 0700);
$cfg = "$d/config.php";
if (!is_file($cfg)) { $owner = $argv[1] ?? ''; if (!a_valid_email(a_norm_email($owner))) { fwrite(STDERR, "usage: init.php owner@email [https://origin1,https://origin2]\n"); exit(2); }
  file_put_contents($cfg, "<?php\n// AIUseFlow admin config (non-secret). GOOGLE_CLIENT_ID: set a Google OAuth web client ID authorised for this origin to enable Google login.\nreturn [\n  'OWNER_EMAILS' => [" . var_export(a_norm_email($owner), true) . "],\n  'GOOGLE_CLIENT_ID' => '',\n  'GOOGLE_ALLOWED_EMAILS' => [],\n  'ALLOWED_ORIGINS' => " . var_export(array_values(array_filter(array_map('trim', explode(',', (string) ($argv[2] ?? ''))))), true) . ",\n];\n"); chmod($cfg, 0600); echo "config created\n"; }
a_db(); @chmod("$d/admin.sqlite", 0600);
if ((int) a_q("SELECT COUNT(*) FROM users WHERE role='owner'")->fetchColumn() > 0) { echo "owner exists; setup stays closed\n"; exit(0); }
$t = "$d/setup-token"; if (!is_file($t)) { $old = umask(0077); file_put_contents($t, a_token(24) . "\n"); umask($old); chmod($t, 0600); echo "setup token written to $t (600)\n"; } else echo "setup token already present\n";
