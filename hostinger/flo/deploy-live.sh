#!/usr/bin/env bash
# ONE-COMMAND LIVE DEPLOY of Flo (approved by Suraj 26 Nov 13:05 IST, after preview pass).
# Usage: bash /workspace/flo/app/deploy-live.sh
set -euo pipefail
cd "$(dirname "$0")"
K=~/.ssh/hostinger_ed25519; H=u788467405@91.108.107.137; P=65002; JS=flo-66bc28347c3f.js
TS=$(date +%Y%m%d_%H%M)
scp -q -i $K -P $P -o BatchMode=yes release/$JS release/flo-chat.php release/flo-ai.php kbgen/build_kb.py $H:/tmp/
ssh -i $K -p $P -o BatchMode=yes $H "JS=$JS TS=$TS bash -s" <<'REMOTE'
set -euo pipefail
B=~/aiuseflow_live_backup_flo_$TS; mkdir -p $B; cd ~/domains/aiuseflow.com/public_html
for p in api/flo-chat.php api/flo-ai.php api/flo-kb.json assets/flo; do [ -e $p ] && { echo "ABORT: $p already exists"; exit 1; }; done
find . -path ./preview -prune -o -name '*.html' -print | xargs grep -l '</body>' | grep -v '/google[0-9a-f]*\.html$' | sort > $B/files.txt
tar czf $B/live-before-flo.tgz -T $B/files.txt
md5sum ads.txt $(ls assets/consent*.js js/consent*.js consent.js 2>/dev/null) > $B/protected-md5.txt 2>/dev/null || true
xargs -a $B/files.txt md5sum > $B/md5-before.txt
python3 /tmp/build_kb.py "$PWD" /tmp/flo-kb.json
mkdir -p assets/flo && cp /tmp/$JS assets/flo/ && cp /tmp/flo-chat.php /tmp/flo-ai.php /tmp/flo-kb.json api/
printf '%s\n' api/flo-chat.php api/flo-ai.php api/flo-kb.json assets/flo > $B/new-files.txt
JS=$JS B=$B python3 - <<'PY'
import hashlib,os
B=os.environ['B']; TAG=('<script src="/assets/flo/%s" defer data-flo></script>' % os.environ['JS']).encode()
md5=dict(reversed(l.rstrip('\n').split('  ',1)) for l in open(B+'/md5-before.txt'))
files=[l.strip() for l in open(B+'/files.txt') if l.strip()]; bad=n=0
for f in files:
    b=open(f,'rb').read()
    if b'data-flo' in b: continue
    i=b.rfind(b'</body>'); nb=b[:i]+TAG+b[i:]; open(f,'wb').write(nb); n+=1
    if hashlib.md5(nb.replace(TAG,b'',1)).hexdigest()!=md5[f]: bad+=1; print('DIFF',f)
print('live files',len(files),'tagged',n,'reverse-check bad',bad)
PY
md5sum -c $B/protected-md5.txt || echo "WARN protected md5 check"
echo "BACKUP $B"
echo "ROLLBACK: cd ~/domains/aiuseflow.com/public_html && tar xzf $B/live-before-flo.tgz && rm -rf api/flo-chat.php api/flo-ai.php api/flo-kb.json assets/flo"
REMOTE
