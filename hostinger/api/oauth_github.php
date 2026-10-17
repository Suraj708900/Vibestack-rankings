<?php
// GET /api/oauth_github.php        -> redirect to GitHub (state cookie, scope read:user user:email)
// GET /api/oauth_github.php?code&state (callback) -> exchange code server-side, primary verified email -> session cookie -> /account
require __DIR__ . '/_boot.php';
require __DIR__ . '/_social.php';
$id = (string) vs_cfg('GITHUB_CLIENT_ID'); $secret = (string) vs_cfg('GITHUB_CLIENT_SECRET'); $cb = vs_cb_url('oauth_github.php');
if ($id === '' || $secret === '') vs_oauth_done('github_disabled');
if (vs_method() !== 'GET') vs_send_json(405, ['error' => 'Method not allowed.']);
if (vs_rate_limited('oauth_github', 30, 900)) vs_oauth_done('rate_limited');
if (isset($_GET['error'])) vs_oauth_done('cancelled');
$code = (string) ($_GET['code'] ?? '');
if ($code === '') {
  $state = vs_oauth_start('github'); header('Cache-Control: no-store');
  header('Location: https://github.com/login/oauth/authorize?' . http_build_query(['client_id' => $id, 'redirect_uri' => $cb, 'scope' => 'read:user user:email', 'state' => $state, 'allow_signup' => 'true']), true, 302); exit;
}
if (!vs_oauth_check('github', (string) ($_GET['state'] ?? ''))) vs_oauth_done('state');
$t = vs_http('POST', 'https://github.com/login/oauth/access_token', ['Accept: application/json', 'Content-Type: application/x-www-form-urlencoded'],
  http_build_query(['client_id' => $id, 'client_secret' => $secret, 'code' => $code, 'redirect_uri' => $cb]));
$tok = (string) ($t['json']['access_token'] ?? '');
if ($tok === '') { error_log('github token exchange failed ' . $t['code']); vs_oauth_done('github_failed'); }
$H = ['Accept: application/vnd.github+json', 'Authorization: Bearer ' . $tok, 'X-GitHub-Api-Version: 2022-11-28'];
$me = vs_http('GET', 'https://api.github.com/user', $H)['json'];
$em = vs_http('GET', 'https://api.github.com/user/emails', $H)['json'];
$email = ''; foreach ((is_array($em) ? $em : []) as $e) if (!empty($e['primary']) && !empty($e['verified']) && !empty($e['email'])) { $email = (string) $e['email']; break; }
if (!is_array($me) || empty($me['id'])) vs_oauth_done('github_failed');
if ($email === '') vs_oauth_done('github_noemail');
try { vs_social_login('github', (string) $me['id'], $email, (string) (($me['name'] ?? '') ?: ($me['login'] ?? ''))); }
catch (Throwable $e) { error_log('github login: ' . $e->getMessage()); vs_oauth_done('github_failed'); }
vs_oauth_done();
