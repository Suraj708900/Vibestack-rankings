(() => {
'use strict';
const $ = s => document.querySelector(s), B = document.body.dataset, slug = decodeURIComponent(location.hash.slice(1));
let csrf = '', dirty = false, editor;
const msg = (t, bad) => { const d = document.createElement('div'); d.textContent = t; if (bad) d.className = 'bad'; $('#msg').appendChild(d); setTimeout(() => d.remove(), 4500); };
async function api(a, body, q = '') {
  const o = { method: body ? 'POST' : 'GET', credentials: 'same-origin', headers: { Accept: 'application/json' } };
  if (body) { o.headers['Content-Type'] = 'application/json'; o.headers['X-CSRF-Token'] = csrf; o.body = JSON.stringify(body); }
  const r = await fetch('api.php?a=' + a + q, o); let j = {}; try { j = await r.json(); } catch (e) { j = { error: 'Unexpected response (' + r.status + ')' }; }
  if (!r.ok) throw new Error(j.error || 'Request failed (' + r.status + ')'); return j;
}
const status = (s, ch) => { $('#pst').textContent = s + (ch && s !== 'draft' ? ' · unpublished changes' : '') + (dirty ? ' · unsaved edits' : ''); };
async function start() {
  if (!/^[a-z0-9][a-z0-9-]{1,98}[a-z0-9]$/.test(slug)) { location.href = './#/builder'; return; }
  csrf = (await api('status')).csrf || '';
  const [pg, media] = await Promise.all([api('page-get', null, '&slug=' + slug), api('media-list').catch(() => ({ items: [] }))]);
  const it = pg.item; $('#ptitle').value = it.data.title || ''; let st = it.status, ch = it.changed;
  const vw = $('#view'); const showView = () => { vw.hidden = st !== 'published'; vw.href = '..' + pg.url; }; showView();
  editor = grapesjs.init({
    container: '#gjs', cssIcons: 'assets/vendor/font-awesome/css/font-awesome.min.css', height: '100%', fromElement: false, storageManager: false, noticeOnUnload: false,
    components: it.data.html || '', style: it.data.css || '',
    canvas: { styles: ['/style.min.css?v=' + B.pinCss] },
    deviceManager: { devices: [{ id: 'Desktop', name: 'Desktop', width: '' }, { id: 'Tablet', name: 'Tablet', width: '768px', widthMedia: '992px' }, { id: 'Mobile', name: 'Mobile', width: '375px', widthMedia: '480px' }] },
    assetManager: { assets: media.items.map(m => ({ src: '..' + m.path, name: m.alt || m.orig || m.path })), uploadFile: async e => {
      const files = (e.dataTransfer || e.target).files; for (const f of files) { const fd = new FormData(); fd.append('file', f); fd.append('alt', ''); fd.append('webp', '0');
        try { const r = await fetch('api.php?a=media-upload', { method: 'POST', credentials: 'same-origin', headers: { 'X-CSRF-Token': csrf, Accept: 'application/json' }, body: fd }); const j = await r.json(); if (!r.ok) throw new Error(j.error || 'Upload failed');
          editor.AssetManager.add({ src: '..' + j.path, name: f.name }); msg('Uploaded ' + f.name); } catch (x) { msg(x.message, 1); } } } },
    blockManager: { blocks: [
      { id: 'section', label: 'Section', category: 'Layout', content: '<section style="padding:48px 20px;max-width:1100px;margin:0 auto"><h2>Section title</h2><p>Write something here.</p></section>' },
      { id: 'cols2', label: '2 Columns', category: 'Layout', content: '<div style="display:flex;flex-wrap:wrap;gap:20px;padding:20px"><div style="flex:1 1 260px;min-height:60px;padding:10px"><p>Column one</p></div><div style="flex:1 1 260px;min-height:60px;padding:10px"><p>Column two</p></div></div>' },
      { id: 'cols3', label: '3 Columns', category: 'Layout', content: '<div style="display:flex;flex-wrap:wrap;gap:20px;padding:20px"><div style="flex:1 1 200px;padding:10px"><p>One</p></div><div style="flex:1 1 200px;padding:10px"><p>Two</p></div><div style="flex:1 1 200px;padding:10px"><p>Three</p></div></div>' },
      { id: 'heading', label: 'Heading', category: 'Basic', content: '<h2>Heading</h2>' },
      { id: 'text', label: 'Text', category: 'Basic', content: '<div data-gjs-type="text"><p>Click to edit this text.</p></div>' },
      { id: 'image', label: 'Image', category: 'Basic', select: true, activate: true, content: { type: 'image', style: { 'max-width': '100%' } } },
      { id: 'video', label: 'Video', category: 'Basic', content: { type: 'video', provider: 'yt', videoId: '', style: { width: '100%', 'max-width': '720px', height: '400px' } } },
      { id: 'button', label: 'Button', category: 'Basic', content: '<a href="/" class="btn" style="display:inline-block;padding:12px 22px;border-radius:10px;background:#7c3aed;color:#fff;text-decoration:none;font-weight:600">Button text</a>' },
    ] },
  });
  const um = editor.UndoManager;
  editor.on('update', () => { dirty = true; status(st, ch); });
  document.querySelectorAll('[data-dev]').forEach(b => b.onclick = () => { editor.setDevice(b.dataset.dev); document.querySelectorAll('[data-dev]').forEach(x => x.classList.toggle('on', x === b)); });
  $('#undo').onclick = () => um.undo(); $('#redo').onclick = () => um.redo();
  const save = async () => { const r = await api('page-save', { slug, title: $('#ptitle').value, html: editor.getHtml(), css: editor.getCss() }); dirty = false; st = r.item.status; ch = true; status(st, ch); msg('Draft saved (new version)'); };
  const sb = $('#save'), pb = $('#pub');
  if (B.canEdit !== '1') { sb.disabled = true; sb.title = 'Your role cannot edit'; }
  sb.onclick = async () => { sb.disabled = true; try { await save(); } catch (e) { msg(e.message, 1); } sb.disabled = false; };
  if (B.canPublish !== '1') { pb.disabled = true; pb.title = 'An Admin or Owner publishes'; }
  pb.onclick = async () => { if (!confirm('Save and publish this page to staging ' + pg.url + '?')) return; pb.disabled = true;
    try { await save(); await api('page-publish', { slug }); st = 'published'; ch = false; status(st, ch); showView(); msg('Published to staging ' + pg.url); } catch (e) { msg(e.message, 1); } pb.disabled = false; };
  window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });
  dirty = false; status(st, ch); window.__builderReady = true; window.gjsEditor = editor;
}
start().catch(e => { msg(e.message, 1); $('#gjs').textContent = 'Could not load the builder: ' + e.message; });
})();
