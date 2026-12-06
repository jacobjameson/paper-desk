// CHDS Repository front end. The browser drives the batch: one request per paper,
// a few at a time, and finished results are kept in this browser so a server
// restart only costs the papers that were in progress.
(() => {
  const $ = (id) => document.getElementById(id);
  const STORE = 'paperdesk.results.v1';
  const MAX_RETRIES = 2;
  let config = { skills: [], parallel: 3, maxUploadMb: 30 };
  let files = [];          // File objects waiting to run
  let skillId = null;
  let items = load();      // [{key, paper, skill, status, text, files, error}]
  let selected = items.length ? items[0].key : null;
  let busy = false;

  function load() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORE) || '[]');
      return saved.filter((i) => i.status === 'done' || i.status === 'error');
    } catch { return []; }
  }
  function save() {
    try {
      const keep = items.filter((i) => i.status === 'done' || i.status === 'error')
        .map(({ file, ...rest }) => rest);
      localStorage.setItem(STORE, JSON.stringify(keep));
    } catch { /* storage full or blocked: results stay for this visit only */ }
  }
  function el(tag, props = {}, ...kids) {
    const n = Object.assign(document.createElement(tag), props);
    kids.forEach((k) => n.append(k));
    return n;
  }
  async function api(path, opts) {
    const r = await fetch(path, opts);
    if (r.status === 401) { location.href = '/login'; throw new Error('signed out'); }
    return r;
  }

  // ----- rendering -----
  function renderFiles() {
    const list = $('fileList');
    list.replaceChildren(...files.map((f, i) => {
      const x = el('button', { className: 'x', type: 'button', textContent: '×' });
      x.setAttribute('aria-label', `Remove ${f.name}`);
      x.onclick = () => { files.splice(i, 1); renderFiles(); };
      return el('li', {}, el('span', { textContent: f.name }), x);
    }));
    renderRun();
  }
  function renderSkills() {
    const box = $('skills');
    if (!config.skills.length) {
      box.replaceChildren(el('p', { className: 'muted', textContent: 'No skills are available yet. If this stays empty after a minute, reload the page.' }));
      return;
    }
    box.replaceChildren(...config.skills.map((s) => {
      const b = el('button', { className: 'skill', type: 'button' },
        el('b', { textContent: s.label }), el('small', { textContent: s.description }));
      b.setAttribute('role', 'radio');
      b.setAttribute('aria-checked', String(s.id === skillId));
      b.onclick = () => { skillId = s.id; renderSkills(); renderRun(); };
      return b;
    }));
  }
  function renderRun() {
    const n = files.length;
    $('run').disabled = busy || !n || !skillId;
    $('run').textContent = busy ? 'Running…' : n ? `Run on ${n} paper${n === 1 ? '' : 's'}` : 'Run';
  }
  const LABELS = { waiting: 'Waiting', running: 'Running', done: 'Done', error: 'Failed' };
  function renderResults() {
    $('results').replaceChildren(...items.map((it) => {
      const b = el('button', { type: 'button' },
        el('span', { className: 'name', textContent: it.paper }),
        el('span', { className: `badge ${it.status}`, textContent: LABELS[it.status] }));
      b.setAttribute('aria-current', String(it.key === selected));
      b.onclick = () => { selected = it.key; renderResults(); };
      return el('li', {}, b);
    }));
    const anyDone = items.some((i) => i.status === 'done');
    $('zip').hidden = !anyDone;
    $('clear').hidden = busy || !items.length;
    $('empty').hidden = items.length > 0;
    renderOutput();
  }
  function renderOutput() {
    const it = items.find((i) => i.key === selected);
    $('output').hidden = !it;
    if (!it) return;
    const doc = it.status === 'done' ? (it.files || []).find((f) => /\.docx$/i.test(f.name)) : null;
    $('outSkill').textContent = it.skill;
    $('outName').textContent = it.paper;
    const note = $('outNote');
    note.hidden = !(it.error || it.truncated || it.notice);
    note.textContent = it.error || (it.truncated ? 'This output hit the length limit and may be cut off.' : '') || it.notice || '';
    const notes = $('outText');
    notes.classList.toggle('notes', !!doc);
    notes.hidden = it.status === 'error' || !!doc;   // with a document to read, the run notes are not shown
    notes.textContent = it.status === 'done' ? (it.text || '(No text output. See the files above.)')
      : it.status === 'error' ? '' : 'Working on this paper…';
    showDocument(it, doc);
    const actions = [];
    if (it.status === 'done' && it.text && !doc) {
      const copy = el('button', { className: 'ghost', type: 'button', textContent: 'Copy text' });
      copy.onclick = async () => {
        try { await navigator.clipboard.writeText(it.text); copy.textContent = 'Copied'; }
        catch { copy.textContent = 'Copy failed'; }
        setTimeout(() => { copy.textContent = 'Copy text'; }, 1500);
      };
      actions.push(copy);
    }
    (it.files || []).forEach((f) => {
      actions.push(el('a', { className: 'ghost', textContent: `Download ${f.name}`,
        href: `/api/files/${encodeURIComponent(f.id)}?name=${encodeURIComponent(f.name)}` }));
    });
    if (it.status === 'error' && it.file) {
      const retry = el('button', { className: 'ghost', type: 'button', textContent: 'Try again' });
      retry.onclick = () => { it.status = 'waiting'; it.error = ''; it.tries = 0; startBatch(); };
      actions.push(retry);
    }
    $('outActions').replaceChildren(...actions);
  }

  // The Word document, converted by the server to clean HTML, shown in a scrollable reader.
  const previews = new Map();   // file id -> html
  async function showDocument(it, doc) {
    const box = $('outDoc');
    box.hidden = !doc;
    if (!doc) { box.replaceChildren(); return; }
    const paint = (html) => {
      box.classList.remove('loading');
      box.innerHTML = html;        // sanitized on the server
      box.querySelectorAll('a').forEach((a) => { a.target = '_blank'; a.rel = 'noopener noreferrer'; });
      box.scrollTop = 0;
    };
    if (box.dataset.file === doc.id && previews.has(doc.id)) return;   // already showing it
    box.dataset.file = doc.id;
    if (previews.has(doc.id)) { paint(previews.get(doc.id)); return; }
    box.classList.add('loading');
    box.textContent = 'Loading the document…';
    try {
      const r = await api(`/api/preview/${encodeURIComponent(doc.id)}`);
      const body = await r.json();
      if (!r.ok) throw new Error(body.error || 'Preview failed.');
      previews.set(doc.id, body.html);
      if (selected === it.key) paint(body.html);
    } catch (e) {
      if (selected === it.key) { box.classList.add('loading'); box.textContent = e.message === 'signed out' ? '' : (e.message || 'This document could not be shown here. Download it instead.'); }
    }
  }

  // ----- running -----
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  async function runOne(it) {
    it.status = 'running'; renderResults();
    for (it.tries = it.tries || 0; it.tries <= MAX_RETRIES; it.tries++) {
      try {
        const form = new FormData();
        form.append('skill_id', it.skillId);
        form.append('paper', it.file, it.paper);
        const start = await api('/api/jobs', { method: 'POST', body: form });
        const started = await start.json();
        if (!start.ok) { it.status = 'error'; it.error = started.error || 'Upload failed.'; break; }
        let lost = false;
        for (;;) {
          await sleep(3000);
          const r = await api(`/api/jobs/${started.job}`);
          if (r.status === 404) { lost = true; break; }       // server restarted: resubmit
          if (!r.ok) continue;
          const job = await r.json();
          if (job.status === 'done') { Object.assign(it, { status: 'done', text: job.text, files: job.files, truncated: job.truncated, notice: job.notice }); break; }
          if (job.status === 'error') { it.status = 'error'; it.error = job.error; break; }
        }
        if (!lost) break;
      } catch (e) {
        if (e.message === 'signed out') return;
        await sleep(5000);                                      // network blip or server waking up
      }
    }
    if (it.status === 'running') { it.status = 'error'; it.error = 'The server kept restarting. Try again.'; }
    save(); renderResults();
  }
  async function startBatch() {
    if (busy) return;
    busy = true; renderRun(); renderResults();
    const queue = items.filter((i) => i.status === 'waiting');
    const workers = Array.from({ length: Math.max(1, config.parallel) }, async () => {
      for (let it = queue.shift(); it; it = queue.shift()) await runOne(it);
    });
    await Promise.all(workers);
    busy = false; renderRun(); renderResults();
    if (items.some((i) => i.status === 'waiting')) startBatch();
  }

  // ----- events -----
  function addFiles(list) {
    const limit = config.maxUploadMb * 1024 * 1024;
    const skipped = [];
    [...list].forEach((f) => {
      if (!/\.pdf$/i.test(f.name) || f.size > limit) { skipped.push(f.name); return; }
      if (!files.some((x) => x.name === f.name && x.size === f.size)) files.push(f);
    });
    banner(skipped.length ? `Skipped (not a PDF, or over ${config.maxUploadMb} MB): ${skipped.join(', ')}` : '');
    renderFiles();
  }
  function banner(text) { $('banner').hidden = !text; $('banner').textContent = text; }

  $('picker').onchange = (e) => { addFiles(e.target.files); e.target.value = ''; };
  const drop = $('drop');
  ['dragenter', 'dragover'].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.add('over'); }));
  ['dragleave', 'drop'].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.remove('over'); }));
  drop.addEventListener('drop', (e) => addFiles(e.dataTransfer.files));

  $('run').onclick = () => {
    const skill = config.skills.find((s) => s.id === skillId);
    const fresh = files.map((f) => ({
      key: `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`,
      paper: f.name, file: f, skillId, skill: skill.label, status: 'waiting',
    }));
    items = [...fresh, ...items];
    selected = fresh[0].key;
    files = []; renderFiles();
    startBatch();
  };
  $('clear').onclick = () => { items = []; selected = null; save(); renderResults(); };
  $('zip').onclick = async () => {
    const btn = $('zip'); btn.disabled = true; btn.textContent = 'Preparing…';
    try {
      const body = { items: items.filter((i) => i.status === 'done').map((i) => ({ paper: i.paper, skillId: i.skillId, text: i.text, files: i.files })) };
      const r = await api('/api/zip', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
      if (!r.ok) throw new Error('zip failed');
      const a = el('a', { href: URL.createObjectURL(await r.blob()), download: 'CHDS_Repository_results.zip' });
      a.click(); URL.revokeObjectURL(a.href);
    } catch { banner('Could not build the zip. Try again.'); }
    btn.disabled = false; btn.textContent = 'Download all (.zip)';
  };
  window.addEventListener('beforeunload', (e) => { if (busy) e.preventDefault(); });

  (async () => {
    try {
      config = await (await api('/api/config')).json();
      $('appName').textContent = config.appName; document.title = config.appName;
      if (config.skills.length === 1) skillId = config.skills[0].id;
      if (!config.ready) banner('The server has no Claude API key yet, so runs will fail. Add ANTHROPIC_API_KEY in the host settings.');
      else if ((config.skillErrors || []).length) banner('A skill could not be set up. ' + config.skillErrors.join(' | '));
    } catch { banner('Could not reach the server. Reload the page in a minute.'); }
    renderSkills(); renderFiles(); renderResults();
  })();
})();
