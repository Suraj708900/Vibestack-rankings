<?php
// GET /api/oauth_facebook.php        -> redirect to Facebook Login (state cookie, scope email,public_profile)
// GET /api/oauth_facebook.php?code&state (callback) -> exchange code server-side, /me?fields=id,name,email -> session cookie -> /account
require __DIR__ . '/_boot.php';
require __DIR__ . '/_social.php';
const FB_V = 'v21.0';
$id = (string) vs_cfg('FB_APP_ID'); $secret = (string) vs_cfg('FB_APP_SECRET'); $cb = vs_cb_url('oauth_facebook.php');
if ($id === '' || $secret === '') vs_oauth_done('facebook_disabled');
if (vs_method() !== 'GET') vs_send_json(405, ['error' => 'Method not allowed.']);
if (vs_rate_limited('oauth_facebook', 30, 900)) vs_oauth_done('rate_limited');
if (isset($_GET['error'])) vs_oauth_done('cancelled');
$code = (string) ($_GET['code'] ?? '');
if ($code === '') {
  $state = vs_oauth_start('facebook'); header('Cache-Control: no-store');
  header('Location: https://www.facebook.com/' . FB_V . '/dialog/oauth?' . http_build_query(['client_id' => $id, 'redirect_uri' => $cb, 'state' => $state, 'scope' => 'email,public_profile', 'response_type' => 'code']), true, 302); exit;
}
if (!vs_oauth_check('facebook', (string) ($_GET['state'] ?? ''))) vs_oauth_done('state');
$t = vs_http('GET', 'https://graph.facebook.com/' . FB_V . '/oauth/access_token?' . http_build_query(['client_id' => $id, 'client_secret' => $secret, 'redirect_uri' => $cb, 'code' => $code]));
$tok = (string) ($t['json']['access_token'] ?? '');
if ($tok === '') { error_log('facebook token exchange failed ' . $t['code']); vs_oauth_done('facebook_failed'); }
$me = vs_http('GET', 'https://graph.facebook.com/' . FB_V . '/me?' . http_build_query(['fields' => 'id,name,email', 'access_token' => $tok, 'appsecret_proof' => hash_hmac('sha256', $tok, $secret)]))['json'];
if (!is_array($me) || empty($me['id'])) vs_oauth_done('facebook_failed');
if (empty($me['email'])) vs_oauth_done('facebook_noemail');
try { vs_social_login('facebook', (string) $me['id'], (string) $me['email'], (string) ($me['name'] ?? '')); }
catch (Throwable $e) { error_log('facebook login: ' . $e->getMessage()); vs_oauth_done('facebook_failed'); }
vs_oauth_done();
