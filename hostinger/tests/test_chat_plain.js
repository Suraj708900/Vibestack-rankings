// node tests/test_chat_plain.js : widget Markdown -> plain text stripping (replies are rendered with textContent only).
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../earning/chat/audit-chat.js'), 'utf8');
const plain = new Function(src.match(/function plain\(x\) \{[\s\S]*?\n  \}\n/)[0] + '; return plain;')();
const cases = [['**bold** text', 'bold text'], ['| A | B |\n|---|:---:|\n| **LCP** | ≤ 2.5 s |', 'A - B\nLCP - ≤ 2.5 s'], ['* one\n• two', '- one\n- two'],
  ['## Head\n```\ncode\n```', 'Head\ncode'], ['[PSI](https://pagespeed.web.dev)', 'PSI (https://pagespeed.web.dev)'], ['2*3*4 and <b>x</b>', '2*3*4 and <b>x</b>'], ['a\n\n\n\nb', 'a\n\nb']];
let ok = 0; for (const [i, o] of cases) { const r = plain(i); if (r === o) ok++; else console.log('FAIL', JSON.stringify(i), '->', JSON.stringify(r)); }
console.log(`${ok}/${cases.length} passed`); process.exit(ok === cases.length ? 0 : 1);
