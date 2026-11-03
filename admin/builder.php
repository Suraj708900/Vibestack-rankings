<?php
// Website Builder v1 (GrapesJS, self-hosted). Data access goes through api.php with the same session, role and CSRF checks.
declare(strict_types=1);
require __DIR__ . '/lib/bootstrap.php';
a_security_headers();
if (empty($_SERVER['HTTPS']) && getenv('AIUF_TEST') !== '1') { header('Location: https://' . ($_SERVER['HTTP_HOST'] ?? '') . ($_SERVER['REQUEST_URI'] ?? '/admin/'), true, 301); exit; }
$s = a_session(true); if (!$s || !$s['mfa'] || !a_can($s['user'], 'content.view')) { header('Location: ./', true, 302); exit; }
// GrapesJS needs inline styles and renders its canvas in a same-origin iframe; scripts stay 'self' only.
header("Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:; media-src 'self' https:; connect-src 'self'; frame-src 'self' https://www.youtube.com https://www.youtube-nocookie.com https://player.vimeo.com; frame-ancestors 'none'; base-uri 'none'; form-action 'none'; object-src 'none'");
$v = substr(hash_file('sha256', __DIR__ . '/assets/builder.js'), 0, 10);
?><!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow,noarchive"><title>Website Builder · AIUseFlow Admin</title><link rel="icon" href="../favicon.svg">
<link rel="stylesheet" href="assets/vendor/grapesjs/grapes.min.css?v=0.23.9"><link rel="stylesheet" href="assets/builder.css?v=<?= $v ?>">
</head><body data-pin-css="<?= A_PIN_CSS ?>" data-can-publish="<?= a_can($s['user'], 'content.publish') ? '1' : '0' ?>" data-can-edit="<?= a_can($s['user'], 'content.edit') ? '1' : '0' ?>">
<header class="bar"><a class="b" href="./#/builder">&larr; Pages</a><input id="ptitle" aria-label="Page title" placeholder="Page title"><span class="st" id="pst"></span><span class="sp"></span>
<div class="grp" role="group" aria-label="Device"><button class="b on" data-dev="Desktop">Desktop</button><button class="b" data-dev="Tablet">Tablet</button><button class="b" data-dev="Mobile">Mobile</button></div>
<button class="b" id="undo" title="Undo (Ctrl+Z)">Undo</button><button class="b" id="redo" title="Redo (Ctrl+Shift+Z)">Redo</button>
<button class="b pri" id="save">Save draft</button><button class="b" id="pub">Publish to staging</button><a class="b" id="view" target="_blank" rel="noopener" hidden>View</a>
<button class="b" disabled title="Production publish: requires approval workflow, coming in Phase 9">Production publish</button></header>
<div id="msg" role="status"></div><div id="gjs"></div>
<script src="assets/vendor/grapesjs/grapes.min.js?v=0.23.9"></script><script src="assets/builder.js?v=<?= $v ?>"></script></body></html>
