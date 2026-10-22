#!/usr/bin/env bash
# AI Studio tests (mock provider + fake upstreams). Needs php-cli with pdo_sqlite + curl. No real network, no real keys.
# Usage: bash hostinger/tests/run_ai_tests.sh [PUBLIC_HTML]   (default: preview dist)
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; P="${1:-/workspace/aiuseflow-dist-preview/public_html}"; T="$(mktemp -d)"; FAIL=0
cleanup(){ kill $(jobs -p) 2>/dev/null; rm -rf "$T"; }; trap cleanup EXIT
cfg(){ mkdir -p "$T/$1"; printf '<?php return [%s];\n' "'AUTH_SECRET' => '$(printf 'x%.0s' {1..40})', 'STAGING' => true, $2" > "$T/$1/config.php"; }
unit(){ echo "== unit: $1"; API_DIR="$P/api" VS_PRIVATE_DIR="$T/$2" CASE="$1" AIQANA_API_KEY= GROQ_API_KEY= php "$HERE/ai_unit.php" || FAIL=1; }
MOCK_MODE=500 php -S 127.0.0.1:18901 "$HERE/ai_upstream_mock.php" >/dev/null 2>&1 & MOCK_MODE=ok php -S 127.0.0.1:18902 "$HERE/ai_upstream_mock.php" >/dev/null 2>&1 & sleep 0.6
cfg mock "'AI_PROVIDER' => 'mock'"; unit mock mock
cfg fb "'AI_PROVIDER' => 'aiqana', 'AIQANA_API_KEY' => 'test-a', 'AIQANA_BASE_URL' => 'http://127.0.0.1:18901', 'GROQ_API_KEY' => 'test-g', 'GROQ_BASE_URL' => 'http://127.0.0.1:18902'"; unit fallback fb
cfg ok "'AI_PROVIDER' => 'aiqana', 'AIQANA_API_KEY' => 'test-a', 'AIQANA_BASE_URL' => 'http://127.0.0.1:18902'"; unit aiqana_ok ok
cfg nk "'AI_PROVIDER' => 'aiqana'"; unit nokeys nk
# ---- integration over HTTP: copy of the dist api + router, mock provider, small limits ----
echo "== integration (php -S, mock provider)"
W="$T/web"; mkdir -p "$W"; cp -a "$P/api" "$W/api"; cp "$P/404.html" "$W/"; mkdir -p "$W/_data"
printf '<?php return [%s];\n' "'AUTH_SECRET' => '$(printf 'x%.0s' {1..40})', 'STAGING' => true, 'AI_PROVIDER' => 'mock', 'AI_USER_DAILY' => 2, 'AI_DAILY_SPEND_CAP_USD' => 0.01, 'CHAT_PER_IP_HOUR' => 5" > "$W/_data/config.php"
php -S 127.0.0.1:18903 -t "$W" "$HERE/../router.php" >/dev/null 2>&1 & sleep 0.6
COOKIE="$(API_DIR="$W/api" VS_PRIVATE_DIR="$W/_data" php -r 'define("VS_API",1);require getenv("API_DIR")."/_lib.php";$u=["k"=>hash("sha256","t@e.st"),"email"=>"t@e.st","name"=>"Tester","sv"=>1,"created"=>"2026-10-22"];vs_save_user($u);echo vs_sign_session($u);')"
B=http://127.0.0.1:18903/api/ai; O="Origin: http://127.0.0.1:18903"; J="Content-Type: application/json"
req(){ curl -s -o "$T/out" -w '%{http_code}' "$@"; }
chk(){ local want="$1" got="$2" name="$3" pat="${4:-}"; if [ "$got" = "$want" ] && { [ -z "$pat" ] || grep -q -- "$pat" "$T/out"; }; then echo "  PASS $name"; else echo "  FAIL $name (http $got: $(head -c 200 "$T/out"))"; FAIL=1; fi; }
chk 200 "$(req $B)" "GET lists models" '"key":"deepseek-v4.1-flash"'
chk 200 "$(req $B)" "GET hides keys" '"enabled":true'; ! grep -qi 'test-\|api_key' "$T/out" || { echo "  FAIL key leak"; FAIL=1; }
chk 403 "$(req -X POST -H "$J" -d '{"messages":[{"role":"user","content":"hi"}]}' $B)" "POST without Origin -> 403"
chk 200 "$(req -X POST -H "$O" -H "$J" -d '{"tool":"chat","model":"groq-oss-20b","messages":[{"role":"user","content":"SECRETPROMPT hi"}]}' $B)" "anon free model ok" '"provider":"mock"'
chk 401 "$(req -X POST -H "$O" -H "$J" -d '{"tool":"chat","model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"hi"}]}' $B)" "anon premium -> 401 login" '"login":true'
chk 200 "$(req -X POST -H "$O" -H "$J" -d '{"tool":"chat","model":"not-a-model","messages":[{"role":"user","content":"hi"}]}' $B)" "unknown model -> anon default free" '"model":"groq-oss-20b"'
chk 200 "$(req -b "vs_session=$COOKIE" -X POST -H "$O" -H "$J" -d '{"tool":"code","model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"SECRETPROMPT code"}]}' $B)" "logged-in premium code ok" '```js'
chk 200 "$(req -b "vs_session=$COOKIE" -X POST -H "$O" -H "$J" -d '{"tool":"site","model":"mimo-v2.6-flash","messages":[{"role":"user","content":"cafe page"}]}' $B)" "website builder html" 'doctype html'
chk 429 "$(req -b "vs_session=$COOKIE" -X POST -H "$O" -H "$J" -d '{"tool":"chat","model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"hi"}]}' $B)" "per-user daily limit (2) -> 429" 'user_day'
chk 200 "$(req -b "vs_session=$COOKIE" $B)" "GET shows user usage" '"used_today":2'
# spend cap: fresh user, claude-haiku worst case with 1500 code tokens = 1500*7.2/1e6 = $0.0108 > $0.01 cap
C2="$(API_DIR="$W/api" VS_PRIVATE_DIR="$W/_data" php -r 'define("VS_API",1);require getenv("API_DIR")."/_lib.php";$u=["k"=>hash("sha256","u2@e.st"),"email"=>"u2@e.st","name"=>"U2","sv"=>1];vs_save_user($u);echo vs_sign_session($u);')"
chk 429 "$(req -b "vs_session=$C2" -X POST -H "$O" -H "$J" -d '{"tool":"code","model":"claude-haiku-4-5","messages":[{"role":"user","content":"hi"}]}' $B)" "site spend cap -> 429" '"limit":"spend"'
chk 200 "$(req -X POST -H "$O" -H "$J" -d '{"tool":"chat","messages":[{"role":"user","content":"hi"}]}' $B)" "free model still works at spend cap"
for i in 1 2; do req -X POST -H "$O" -H "$J" -d '{"tool":"chat","messages":[{"role":"user","content":"hi"}]}' $B >/dev/null; done
chk 429 "$(req -X POST -H "$O" -H "$J" -d '{"tool":"chat","messages":[{"role":"user","content":"hi"}]}' $B)" "anon hourly limit (5) -> 429"
DB="$W/_data/storage/vs.sqlite"
if php -r '$d=new PDO("sqlite:".$argv[1]);$n=$d->query("SELECT COUNT(*) FROM ai_log")->fetchColumn();$c=implode(",",array_column($d->query("PRAGMA table_info(ai_log)")->fetchAll(),"name"));echo "  ai_log rows=$n cols=$c\n";exit($n>=5?0:1);' "$DB" && ! grep -aq SECRETPROMPT "$DB" "$DB-wal" 2>/dev/null; then echo "  PASS metadata-only log (no prompt text in SQLite)"; else echo "  FAIL logging"; FAIL=1; fi
[ $FAIL = 0 ] && echo "ALL AI TESTS PASSED" || echo "SOME AI TESTS FAILED"; exit $FAIL
