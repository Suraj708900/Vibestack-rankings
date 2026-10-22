#!/usr/bin/env python3
"""AI Studio pages (preview only): /ai/ hub, /ai/chat, /ai/code, /ai/builder, and the upgraded Chat tab on /ai-playground.
Usage: ai_pages.py PUBLIC_HTML. Reuses the built ai-playground.html as the page shell (header, footer, GA, consent untouched)."""
import os, re, sys, shutil, html
P = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
shell = open(os.path.join(P, 'ai-playground.html')).read()
os.makedirs(os.path.join(P, 'ai'), exist_ok=True)
for f in ('ai-studio.js', 'ai-studio.css'): shutil.copy(os.path.join(HERE, 'ai', f), os.path.join(P, 'ai', f))
V = str(int(os.path.getmtime(os.path.join(HERE, 'ai', 'ai-studio.js'))))
CSS = f'<link rel="stylesheet" href="/ai/ai-studio.css?v={V}">'; JS = f'<script src="/ai/ai-studio.js?v={V}" defer></script>'
E = html.escape
def app(tool, ph, ex, extra=''):
    return (f'<div class="ai-app" data-tool="{tool}"><div class="ai-bar"><label>Model <select aria-label="Model"><option>Loading…</option></select></label><span class="ai-badge">…</span>'
            + ('<button type="button" class="ai-ghost ai-clear">New chat / नई चैट</button>' if tool != 'site' else '') + '</div>'
            '<p class="ai-login ai-gate" hidden></p><div class="ai-log" aria-live="polite"></div>'
            '<div class="ai-ex">' + ''.join(f'<button type="button">{E(x)}</button>' for x in ex) + '</div>'
            f'<form class="ai-form"><label class="vh" for="ai-in-{tool}">Message</label><textarea id="ai-in-{tool}" rows="{4 if tool=="site" else 2}" maxlength="6000" placeholder="{E(ph)}" required></textarea><button type="submit" class="ai-btn">{"Build" if tool=="site" else "Send"}</button></form>'
            + extra +
            '<p class="ai-note">Free model works without login (fair-use limits per visitor). Premium models (★) need a free account and have a daily limit per user and a daily budget for the whole site. '
            'We never store your prompts: only request metadata (time, model, token counts). Don&rsquo;t enter personal data. <span lang="hi">अपनी निजी जानकारी न डालें।</span></p></div>')
BUILDER_X = ('<div class="ai-ptools" hidden><button type="button" class="ai-btn ai-dl">⬇ Download HTML</button><button type="button" class="ai-ghost ai-tsrc">View code</button></div>'
             '<div class="ai-preview" hidden><iframe title="Generated website preview" sandbox="allow-scripts" referrerpolicy="no-referrer"></iframe></div>'
             '<div class="ai-code ai-src" hidden><button type="button" class="ai-copy">Copy</button><pre><code></code></pre></div>')
CARDS = ('<div class="ai-cards"><a href="/ai/chat"><b>💬 Chat Playground</b><span>Pick a model, keep the conversation. / मॉडल चुनें और बात करें।</span></a>'
         '<a href="/ai/code"><b>🧑‍💻 Coding Assistant</b><span>Code answers with one-click Copy. / कोड लिखवाएँ।</span></a>'
         '<a href="/ai/builder"><b>🌐 Website Builder</b><span>Describe a page, get one HTML file. / एक लाइन में वेबसाइट।</span></a></div>')
PAGES = {
 'ai/index.html': ('AI Studio: Chat, Coding Assistant & Website Builder', 'Free AI chat, a coding assistant and a prompt-to-website builder on AIUseFlow. Hindi and English.', 'AI Studio',
   'AI Studio: chat, code and build websites', 'हिंदी या English में पूछें। Free model without login, premium models with a free account.', CARDS),
 'ai/chat.html': ('AI Chat Playground: pick a model and chat', 'Chat with free and premium AI models on AIUseFlow. History stays in your browser tab.', 'Chat Playground',
   'Chat Playground', 'मॉडल चुनें, सवाल पूछें — हिंदी, Hinglish या English।', app('chat', 'Ask anything… / कुछ भी पूछें…', ['Explain MCP in two sentences', 'UPI payment gateway kaise integrate karein?', 'Give me 3 names for a vibe-coding app'])),
 'ai/code.html': ('AI Coding Assistant: code with Copy buttons', 'Ask for code, fixes and explanations. Code blocks with one-click Copy.', 'Coding Assistant',
   'Coding Assistant', 'कोड लिखवाएँ, बग ठीक करवाएँ, समझें।', app('code', 'Describe the code you need… / कौन सा कोड चाहिए?', ['Write a PHP function to validate an Indian PIN code', 'Fix: TypeError cannot read properties of undefined', 'Supabase RLS policy for a todos table'])),
 'ai/builder.html': ('AI Website Builder: prompt to a single HTML file', 'Describe a web page and get one self-contained HTML file, previewed safely in a sandbox. Download it.', 'Website Builder',
   'Website Builder', 'एक लाइन लिखें, पूरी वेबसाइट पाएँ। Preview runs in a locked sandbox; download the HTML file.', app('site', 'e.g. Landing page for a Jaipur chai café with menu and WhatsApp button / जयपुर की चाय की दुकान का पेज', ['Portfolio page for a freelance designer in Pune', 'Diwali sale landing page with countdown timer', 'Simple to-do app with local storage'], BUILDER_X)),
}
pre, rest = shell.split('<main>', 1); post = rest.split('</main>', 1)[1]
def mk(path, t, d, crumb, h1, hi, body):
    url = '/' + path.replace('index.html', '').replace('.html', '')
    h = re.sub(r'<title>.*?</title>', f'<title>{E(t)} | AIUseFlow</title>', pre, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + E(d), h, count=1)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + 'https://aiuseflow.com' + url, h, count=1)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)  # playground JSON-LD does not describe these pages
    h = re.sub(r'<meta property="og:(title|description|url)"[^>]*>', '', h).replace('</head>', CSS + '</head>', 1)
    crumbs = '<a href="/">Home</a> › ' + ('<a href="/ai/">AI Studio</a> › ' if crumb != 'AI Studio' else '') + E(crumb)
    main = (f'<nav class="crumbs sub" aria-label="Breadcrumb">{crumbs}</nav><section class="g-hero"><span class="at-pill">◆ AI Studio · Preview</span><h1>{E(h1)}</h1><p class="sub g-lead ai-hero-hi">{E(hi)}</p></section>'
            + body + (CARDS if path != 'ai/index.html' else '') + JS)
    open(os.path.join(P, path), 'w').write(h + '<main>' + main + '</main>' + post)
for k, v in PAGES.items(): mk(k, *v)
# upgrade the playground Chat tab: replace the Groq-only chat widget with the model-picker app (agent tab keeps /api/chat)
pg = open(os.path.join(P, 'ai-playground.html')).read()
a = pg.find('<div class="pg-chat" data-mode="chat">'); b = pg.find('<h3 class="pg-h3">', a)
assert a > 0 and b > a, 'playground chat panel not found'
pg = pg[:a] + app('chat', 'Ask anything… / कुछ भी पूछें…', ['Explain MCP in two sentences', 'UPI payment gateway kaise integrate karein?', 'Give me 3 names for a vibe-coding app']) + CARDS + pg[b:]
pg = pg.replace('</head>', CSS + '</head>', 1).replace('</main>', JS + '</main>', 1)
open(os.path.join(P, 'ai-playground.html'), 'w').write(pg)
print('ai pages: /ai/, /ai/chat, /ai/code, /ai/builder + playground chat upgraded')
# clean URL /api/ai (preview .htaccess only)
hp = os.path.join(P, '.htaccess'); ht = open(hp).read()
if 'api/ai.php' not in ht:
    ht = ht.replace('RewriteRule ^api/[^.]*$ - [R=404,L]', 'RewriteRule ^api/ai/?$ api/ai.php [QSA,L]\nRewriteRule ^api/[^.]*$ - [R=404,L]', 1)
    assert 'api/ai.php' in ht, '.htaccess api rule not found'; open(hp, 'w').write(ht)
