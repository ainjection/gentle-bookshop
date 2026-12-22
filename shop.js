// The 3D shop: scroll depth, foil tilt, embers, and the things to play with.
(() => {
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)], root = document.documentElement;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const worlds = $$('.world'), gates = worlds.map(w => w.querySelector('.gate')), flows = $$('.flow');
  let mx = .5, tx = .5, dirty = true, col = '#fac846';

  // ---------- book shelves: a ring of cards that turns as you slide it ----------
  const turn = f => { const m = f.scrollLeft + f.clientWidth / 2; [...f.children].forEach(c => { const o = Math.max(-2.2, Math.min(2.2, (c.offsetLeft + c.offsetWidth / 2 - m) / (c.offsetWidth * 1.6))); c.style.setProperty('--o', o.toFixed(3)); c.style.setProperty('--a', Math.abs(o).toFixed(3)); }); };
  flows.forEach(f => {
    const sh = f.parentNode, step = d => f.scrollBy({ left: d * (f.children[0].offsetWidth + 30) * 2, behavior: still ? 'auto' : 'smooth' });
    f.addEventListener('scroll', () => requestAnimationFrame(() => turn(f)), { passive: true });
    sh.querySelectorAll('.ar').forEach(b => b.onclick = () => step(+b.dataset.d));
    const all = sh.querySelector('.all'), label = all.textContent;
    all.onclick = () => { const o = sh.classList.toggle('open'); all.setAttribute('aria-pressed', o); all.textContent = o ? 'Back to 3D' : label; turn(f); };
    f.addEventListener('focusin', e => e.target.closest('.bk')?.scrollIntoView({ block: 'nearest', inline: 'center' }));
  });
  const settle = () => { flows.forEach(f => { if (!f.parentNode.classList.contains('open') && !f.dataset.moved) { const c = f.children[Math.min(2, (f.children.length - 1) >> 1)]; f.scrollLeft = c.offsetLeft + c.offsetWidth / 2 - f.clientWidth / 2; } turn(f); }); dirty = true; };
  flows.forEach(f => ['pointerdown', 'wheel', 'touchstart', 'keydown'].forEach(e => f.addEventListener(e, () => f.dataset.moved = 1, { passive: true })));
  settle(); addEventListener('resize', settle); addEventListener('load', settle);

  // ---------- light follows the pointer across each card ----------
  document.addEventListener('pointermove', e => { tx = e.clientX / innerWidth; const c = e.target.closest?.('.foil,.portal'); if (!c || still) return; const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    c.style.setProperty('--cx', x.toFixed(3)); c.style.setProperty('--cy', y.toFixed(3)); c.style.setProperty('--rx', (x - .5).toFixed(3)); c.style.setProperty('--ry', (y - .5).toFixed(3)); }, { passive: true });
  document.addEventListener('pointerout', e => { const c = e.target.closest?.('.foil,.portal'); if (c && !c.contains(e.relatedTarget)) ['--cx', '--cy', '--rx', '--ry'].forEach(k => c.style.removeProperty(k)); });

  // ---------- embers in the color of the world you are in ----------
  const cv = $('#embers'), g = cv.getContext('2d'); let W, H; const size = () => { W = cv.width = innerWidth; H = cv.height = innerHeight; }; size(); addEventListener('resize', size);
  const em = Array.from({ length: innerWidth < 800 ? 26 : 60 }, () => ({ x: Math.random(), y: Math.random(), s: .6 + Math.random() * 2, v: .02 + Math.random() * .05, f: Math.random() * 6 }));
  addEventListener('scroll', () => dirty = true, { passive: true });
  const links = new Map($$('.links a').map(a => [a.getAttribute('href').slice(1), a]));
  let last = 0;
  function frame(now) {
    const t = now / 1000, dt = Math.min(.05, t - last); last = t; mx += (tx - mx) * .06; root.style.setProperty('--mx', mx.toFixed(3));
    let here = null;
    gates.forEach((s, i) => { const r = s.getBoundingClientRect(), w = worlds[i].getBoundingClientRect(); if (w.top < innerHeight * .5 && w.bottom > innerHeight * .5) here = worlds[i];
      if (r.bottom < -100 || r.top > innerHeight + 100) return; if (dirty) s.style.setProperty('--p', ((innerHeight / 2 - (r.top + r.height / 2)) / innerHeight).toFixed(4)); s.style.setProperty('--fl', (Math.sin(t * .9 + i) * 12).toFixed(1) + 'px'); });
    dirty = false; col = here ? here.dataset.c : '#fac846'; links.forEach((a, k) => a.classList.toggle('on', here?.id === k));
    g.clearRect(0, 0, W, H);
    if ($('.packs').getBoundingClientRect().bottom < H * .5) { g.fillStyle = col; em.forEach(p => { p.y -= p.v * dt; if (p.y < -.02) { p.y = 1.02; p.x = Math.random(); } const a = .35 + .35 * Math.sin(t * 1.4 + p.f), x = (p.x + Math.sin(t * .3 + p.f) * .02) * W, y = p.y * H; g.globalAlpha = a * .22; g.beginPath(); g.arc(x, y, p.s * 3.4, 0, 6.3); g.fill(); g.globalAlpha = a; g.beginPath(); g.arc(x, y, p.s, 0, 6.3); g.fill(); }); }
    requestAnimationFrame(frame);
  }
  if (!still) requestAnimationFrame(frame);

  // ---------- color a real page (flood fill on the actual book page) ----------
  { const PAGES = [['capybara', 3], ['capybara', 2], ['capybara', 4], ['redpanda', 3]], COLORS = ['#f08c34', '#fac846', '#e86a8a', '#8fd16a', '#5ab4d6', '#a07ad6', '#b8865a', '#ffffff'];
    const cv = $('#cpage'), cx = cv.getContext('2d', { willReadFrequently: true }), N = 800; let color = COLORS[0], page = 0, base = null;
    const pick = (box, b) => [...box.children].forEach(x => x.setAttribute('aria-pressed', x === b));
    const btn = (box, i, label, fn) => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', label); b.setAttribute('aria-pressed', i === 0); b.onclick = () => { fn(); pick(box, b); }; box.append(b); return b; };
    COLORS.forEach((c, i) => btn($('#palette'), i, c === '#ffffff' ? 'Eraser (white)' : 'Color ' + (i + 1), () => color = c).style.background = c);
    PAGES.forEach(([k, n], i) => btn($('#picker'), i, 'Page ' + (i + 1), () => load(i)).innerHTML = `<img src="assets/samples/${k}/${n}-thumb.jpg" alt="" loading="lazy">`);
    function load(i) { page = i; const [k, n] = PAGES[i], im = new Image(); im.onload = () => { cx.fillStyle = '#fff'; cx.fillRect(0, 0, N, N); cx.drawImage(im, 0, 0, N, N); try { base = cx.getImageData(0, 0, N, N).data; } catch { base = null; } }; im.src = `assets/samples/${k}/${n}.jpg`; $('#cbook').href = `https://www.amazon.com/dp/${k === 'capybara' ? 'B0H4C8BW8Z' : 'B0H4R6WCTP'}?tag=gentlebooksho-20`; }
    load(0); $('#cclear').onclick = () => load(page);
    cv.addEventListener('click', e => {
      if (!base) return; const r = cv.getBoundingClientRect(), x = Math.min(N - 1, Math.floor((e.clientX - r.left) / r.width * N)), y = Math.min(N - 1, Math.floor((e.clientY - r.top) / r.height * N)), img = cx.getImageData(0, 0, N, N), d = img.data;
      const lum = k => base[k * 4] * .3 + base[k * 4 + 1] * .59 + base[k * 4 + 2] * .11, rgb = [1, 3, 5].map(i => parseInt(color.slice(i, i + 2), 16)), seen = new Uint8Array(N * N), st = [y * N + x]; if (lum(st[0]) < 120) return;
      while (st.length) { const k = st.pop(); if (seen[k] || lum(k) < 120) continue; seen[k] = 1; const a = Math.min(1, (lum(k) - 110) / 120); for (let c = 0; c < 3; c++) d[k * 4 + c] = rgb[c] * a + base[k * 4 + c] * (1 - a); const X = k % N; if (X) st.push(k - 1); if (X < N - 1) st.push(k + 1); if (k >= N) st.push(k - N); if (k < N * N - N) st.push(k + N); }
      cx.putImageData(img, 0, 0);
    }); }

  // ---------- question cards ----------
  { const QA = window.GENTLE_QA; let n = 0; const deal = () => { const box = $('#qgrid'); box.innerHTML = ''; for (let i = 0; i < 4; i++) { const q = QA[n++ % QA.length], c = document.createElement('button'); c.type = 'button'; c.className = 'qcard';
      c.innerHTML = `<span class="f"><b>${q.q}</b><i aria-hidden="true">?</i></span><span class="b"><span>${q.a}</span><small>From ${q.book === 'gross-book-of-why' ? "The Curious Kid's Gross Book of Why" : 'Big Book of Why for Little Ones'}</small></span>`; c.onclick = () => c.classList.toggle('flip'); box.append(c);
      if (!still) c.animate([{ transform: 'translateY(120px) rotateY(-90deg) scale(.4)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 650, delay: i * 110, easing: 'cubic-bezier(.3,1.4,.5,1)', fill: 'backwards' }); } }; deal(); $('#deal').onclick = deal; }

  // ---------- trace a letter in light ----------
  { const L = [['a', 'M390 300 A95 95 0 1 0 390 301 M390 200 V430'], ['b', 'M200 90 V430 M200 330 A95 95 0 1 1 200 331'], ['c', 'M395 245 A110 110 0 1 0 395 405'], ['d', 'M400 90 V430 M400 330 A95 95 0 1 0 400 331'], ['e', 'M200 330 H400 A100 100 0 1 0 380 400']];
    const cv = $('#tcanvas'), c = cv.getContext('2d'), path = document.createElementNS('http://www.w3.org/2000/svg', 'path'); let li = 0, pts, hit, prev = null, done;
    const dot = (x, y, r, col) => { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); };
    const start = () => { path.setAttribute('d', L[li][1]); pts = []; for (let s = 0, n = path.getTotalLength(); s < n; s += 14) { const p = path.getPointAtLength(s); pts.push([p.x, p.y]); } hit = pts.map(() => 0); done = false; $('#star').classList.remove('on'); $('#tracepct').textContent = `Letter ${L[li][0]}. Follow the dots.`;
      c.shadowBlur = 0; c.fillStyle = '#050818'; c.fillRect(0, 0, 600, 600); c.strokeStyle = '#1b2a55'; c.lineWidth = 3; [150, 300, 430].forEach(y => { c.beginPath(); c.moveTo(30, y); c.lineTo(570, y); c.stroke(); }); pts.forEach(p => dot(...p, 6, '#8fa6e0')); dot(...pts[0], 14, '#fac846'); };
    const at = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 600, (e.clientY - r.top) / r.height * 600]; };
    cv.onpointerdown = e => { prev = at(e); cv.setPointerCapture(e.pointerId); }; cv.onpointerup = cv.onpointercancel = () => prev = null;
    cv.onpointermove = e => { if (!prev || done) return; const p = at(e); c.lineCap = 'round'; c.shadowColor = '#7fb4ff'; c.shadowBlur = 26; for (const [w, k] of [[20, '#4f7dff'], [8, '#eaf2ff']]) { c.lineWidth = w; c.strokeStyle = k; c.beginPath(); c.moveTo(...prev); c.lineTo(...p); c.stroke(); } prev = p; pts.forEach(([x, y], i) => { if (Math.hypot(x - p[0], y - p[1]) < 30) hit[i] = 1; });
      const n = hit.reduce((a, b) => a + b) / hit.length; $('#tracepct').textContent = `${Math.round(n * 100)}% traced`; if (n >= .85) { done = true; $('#star').classList.add('on'); $('#tracepct').textContent = 'Gold star! Beautiful letter.'; } };
    $('#tclear').onclick = start; $('#tnext').onclick = () => { li = (li + 1) % L.length; start(); }; start(); }

  // ---------- pour color over the gray page; pick a birth year ----------
  { const b = $('#brushpage'); b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect(); b.style.setProperty('--bx', e.clientX - r.left + 'px'); b.style.setProperty('--by', e.clientY - r.top + 'px'); }); }
  $$('#years button').forEach(b => b.onclick = () => { $$('#years button').forEach(x => x.setAttribute('aria-pressed', x === b)); $$('.yset').forEach(s => s.hidden = s.dataset.y !== b.dataset.y); });
})();
