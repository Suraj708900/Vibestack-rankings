#!/usr/bin/env python3
"""Integration tests against a LOCAL php -S copy (needs the local setup-token path). Never prints secrets."""
import base64, hashlib, hmac, json, os, struct, sys, time, sqlite3, requests
BASE = sys.argv[1]; TOKFILE = sys.argv[2]; DATA = os.path.dirname(TOKFILE)
ORIGIN = BASE.split('/preview')[0]; API = BASE + 'api.php?a='
OWNER = 'kamdevsuraj03@gmail.com'; PW = 'Test-only-pass-123!'
fails = 0
def t(name, ok, extra=''):
    global fails; print(('PASS ' if ok else 'FAIL ') + name + (('  ' + extra) if extra and not ok else '')); fails += 0 if ok else 1
def totp(secret, step=None):
    key = base64.b32decode(secret + '=' * (-len(secret) % 8)); c = step if step is not None else int(time.time() // 30)
    h = hmac.new(key, struct.pack('>Q', c), hashlib.sha1).digest(); o = h[19] & 15
    return '%06d' % ((struct.unpack('>I', h[o:o + 4])[0] & 0x7fffffff) % 1000000)
import re
class _S:
    # Manual cookie jar: requests will not send Secure cookies over http://localhost, browsers do.
    def __init__(s): s.ck = None
    def _h(s, h):
        h = dict(h or {})
        if s.ck: h['Cookie'] = '__Host-aiuf_adm=' + s.ck
        return h
    def _keep(s, r):
        m = re.search(r'__Host-aiuf_adm=([^;]*)', r.headers.get('Set-Cookie', ''))
        if m: s.ck = m.group(1) or None
        return r
    def get(s, url, headers=None): return s._keep(requests.get(url, headers=s._h(headers)))
    def post(s, url, data=None, headers=None): return s._keep(requests.post(url, data=data, headers=s._h(headers)))
class C:
    def __init__(s): s.s = _S(); s.csrf = ''
    def get(s, a, q=''): r = s.s.get(API + a + q); return r
    def post(s, a, body=None, origin=ORIGIN, csrf=True):
        h = {'Content-Type': 'application/json'}
        if origin: h['Origin'] = origin
        if csrf and s.csrf: h['X-CSRF-Token'] = s.csrf
        return s.s.post(API + a, data=json.dumps(body or {}), headers=h)
    def status(s): j = s.get('status').json(); s.csrf = j.get('csrf', ''); return j
def cookie_ok(r):
    sc = r.headers.get('Set-Cookie', ''); return '__Host-aiuf_adm=' in sc and 'HttpOnly' in sc and 'Secure' in sc and 'SameSite=Strict' in sc and 'Path=/' in sc

a = C(); st = a.status(); t('status: setup open, google not configured', st['setup_open'] and not st['google_configured'])
r = a.get('index', ''); r = requests.get(BASE); t('index noindex + no-store headers', 'noindex' in r.headers.get('X-Robots-Tag', '') and 'no-store' in r.headers.get('Cache-Control', ''))
t('unauthenticated stats -> 401', a.get('stats').status_code == 401)
token = open(TOKFILE).read().strip()
t('setup: wrong token -> 403', a.post('setup', {'token': 'x' * 32, 'email': OWNER, 'password': PW}).status_code == 403)
t('setup: no Origin -> 403', a.post('setup', {'token': token, 'email': OWNER, 'password': PW}, origin=None).status_code == 403)
t('setup: foreign Origin -> 403', a.post('setup', {'token': token, 'email': OWNER, 'password': PW}, origin='https://evil.example').status_code == 403)
t('setup: non-allowlisted email -> 422', a.post('setup', {'token': token, 'email': 'other@example.com', 'password': PW}).status_code == 422)
t('setup: short password -> 422', a.post('setup', {'token': token, 'email': OWNER, 'password': 'short'}).status_code == 422)
r = a.post('setup', {'token': token, 'email': OWNER, 'name': 'Suraj', 'password': PW}); t('setup: owner created', r.status_code == 200 and r.json()['need'] == 'enroll', r.text)
t('setup: session cookie flags', cookie_ok(r))
t('setup token file deleted', not os.path.exists(TOKFILE))
t('setup: second use -> 410', C().post('setup', {'token': token, 'email': OWNER, 'password': PW}).status_code == 410)
st = a.status(); t('pending session: need enroll, no perms', st.get('need') == 'enroll' and 'perms' not in st)
t('pending session: stats blocked (2FA required) -> 403', a.get('stats').status_code == 403)
t('pending session: POST without CSRF -> 403', a.post('totp-start', {}, csrf=False).status_code == 403)
r = a.post('totp-start'); sec = r.json()['secret']; t('totp-start returns otpauth uri', r.json()['uri'].startswith('otpauth://totp/'))
t('totp-confirm wrong code -> 401', a.post('totp-confirm', {'code': '000000'}).status_code == 401)
r = a.post('totp-confirm', {'code': totp(sec)}); codes = r.json().get('recovery_codes', []); t('totp-confirm ok, 10 recovery codes', r.status_code == 200 and len(codes) == 10)
t('session id rotated after 2FA', cookie_ok(r))
st = a.status(); t('full session with owner perms', st.get('mfa') and 'team.manage' in st.get('perms', []))
s = a.get('stats').json(); t('stats real numbers', s['blogs']['value'] == 107 and s['tools']['value'] == 744 and s['products']['value'] == 11, json.dumps({k: s[k]['value'] for k in ['blogs', 'tools', 'products']}))
t('visitors honest (no data without pageviews)', s['visitors']['value'] is None)
t('search works', len(a.get('search', '&q=cursor').json()['results']) > 0)
t('tasks add (queued)', a.post('tasks', {'title': 'Test task'}).json()['tasks'][0]['status'] == 'queued')
t('tasks: empty title -> 422', a.post('tasks', {'title': ' '}).status_code == 422)
t('stats POST without CSRF -> 403', a.post('tasks', {'title': 'x'}, csrf=False).status_code == 403)
t('CSRF wrong token -> 403', a.s.post(API + 'tasks', data='{"title":"x"}', headers={'Content-Type': 'application/json', 'Origin': ORIGIN, 'X-CSRF-Token': 'bad'}).status_code == 403)
t('team list', a.get('team').json()['users'][0]['email'] == OWNER)
t('cannot change own role', a.post('set-role', {'id': 1, 'role': 'editor'}).status_code == 422)
t('audit visible to owner', a.get('audit').status_code == 200)
r = a.post('invite', {'email': 'editor@example.com', 'role': 'editor'}); inv = r.json()['link_path'].split('/')[-1]; t('invite created', r.status_code == 200)
t('invite: owner role for non-allowlisted -> 422', a.post('invite', {'email': 'x@example.com', 'role': 'owner'}).status_code == 422)
# editor accepts invite
e = C(); e.status(); r = e.post('accept-invite', {'token': inv, 'password': 'Editor-pass-12345'}); t('editor accepts invite', r.status_code == 200)
t('invite reuse -> 410', C().post('accept-invite', {'token': inv, 'password': 'Editor-pass-12345'}).status_code == 410)
e.status(); es = e.post('totp-start').json()['secret']
# wait for a fresh step so the code differs from the owner's last-used step logic (separate users anyway)
r = e.post('totp-confirm', {'code': totp(es)}); t('editor 2FA enabled', r.status_code == 200)
st = e.status(); t('editor perms limited', 'team.manage' not in st['perms'] and 'dashboard.view' in st['perms'])
t('editor: team -> 403', e.get('team').status_code == 403)
t('editor: audit -> 403', e.get('audit').status_code == 403)
t('editor: set-role -> 403', e.post('set-role', {'id': 1, 'role': 'editor'}).status_code == 403)
t('editor: snapshot -> 403', e.post('snapshot').status_code == 403)
t('editor: health run -> 403', e.post('health').status_code == 403)
t('editor: backups -> 403', e.get('backups').status_code == 403)
t('editor: can add task', e.post('tasks', {'title': 'Editor task'}).status_code == 200)
t('editor: cannot revoke owner session', e.post('revoke-session', {'ref': a.get('sessions').json()['sessions'][0]['ref']}).status_code == 403)
t('owner: promote editor to owner (not allowlisted) -> 422', a.post('set-role', {'id': 2, 'role': 'owner'}).status_code == 422)
t('owner: editor -> admin', a.post('set-role', {'id': 2, 'role': 'admin'}).status_code == 200)
st = e.status(); t('role change applies immediately', 'team.view' in st['perms'] and 'team.manage' not in st['perms'])
t('admin: team view ok', e.get('team').status_code == 200)
t('admin: still cannot manage', e.post('set-role', {'id': 1, 'role': 'admin'}).status_code == 403)
# login + 2FA flow and lockout
l = C()
for i in range(4): l.post('login', {'email': 'editor@example.com', 'password': 'wrong-password-x'})
r = l.post('login', {'email': 'editor@example.com', 'password': 'wrong-password-x'}); t('5th wrong password -> 401', r.status_code == 401)
r = l.post('login', {'email': 'editor@example.com', 'password': 'Editor-pass-12345'}); t('account locked even with right password -> 423', r.status_code == 423, str(r.status_code))
t('owner can unlock', a.post('unlock', {'id': 2}).status_code == 200)
l2 = C(); r = l2.post('login', {'email': OWNER, 'password': PW}); t('owner password login -> need totp', r.status_code == 200 and r.json()['need'] == 'totp')
l2.status(); t('pending: stats blocked', l2.get('stats').status_code == 403)
t('pending: wrong code -> 401', l2.post('totp-verify', {'code': '123456'}).status_code == 401)
t('pending: recovery code works', l2.post('totp-verify', {'code': codes[0]}).status_code == 200)
l3 = C(); l3.post('login', {'email': OWNER, 'password': PW}); l3.status(); t('recovery code single-use', l3.post('totp-verify', {'code': codes[0]}).status_code == 401)
for i in range(4): l3.post('totp-verify', {'code': '000000'})
l3.status(); t('5 bad 2FA codes revoke pending session', l3.get('status').json().get('user') is None)
t('sessions list (all)', len(a.get('sessions', '&all=1').json()['sessions']) >= 2)
ref = [x for x in a.get('sessions', '&all=1').json()['sessions'] if x['email'] == 'editor@example.com'][0]['ref']
t('owner revokes editor session', a.post('revoke-session', {'ref': ref}).status_code == 200)
t('revoked session -> 401', e.get('stats').status_code == 401)
h = a.get('history', '&all=1').json()['items']; t('login history has failures + successes', any(x['result'].startswith('bad') for x in h) and any(x['result'].endswith('ok') for x in h))
t('IP rate limit -> 429 after 10 tries', any(C().post('login', {'email': 'nobody@example.com', 'password': 'x' * 12}).status_code == 429 for _ in range(12)))
r = a.post('health'); t('health run stored', r.status_code == 200 and a.get('health').json()['last']['total'] == r.json()['total'])
r = a.post('snapshot'); t('staging snapshot created + verified', r.status_code == 200 and r.json()['verified'], r.text[:200])
t('backup list includes snapshot', any(b['kind'] == 'staging snapshot' for b in a.get('backups').json()['items']))
t('logout', a.post('logout').status_code == 200 and a.get('stats').status_code == 401)
db = sqlite3.connect(os.path.join(DATA, 'admin.sqlite')); row = db.execute('select pw_hash, recovery from users where id=1').fetchone()
t('password stored hashed, recovery hashed', row[0].startswith(('$2y$', '$argon2id$')) and codes[1] not in row[1])
print('FAILED: %d' % fails if fails else 'ALL API TESTS PASSED'); sys.exit(1 if fails else 0)
