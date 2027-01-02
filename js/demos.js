/* ===== Logik demo interaktif (tiada library) ===== */
const on = (sel, ev, fn, opt) => { const el = typeof sel === 'string' ? $(sel) : sel; el && el.addEventListener(ev, fn, opt); return el; };
const rel = (el, e) => { const r = el.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top, w: r.width, h: r.height }; };

/* ---------- 3D: carousel cincin ---------- */
(() => { const r = $('#ring3d'), col = ['#6d4aff', '#ff4f7b', '#16b8a6', '#ffb020', '#3b82f6', '#1c1b1f'];
  col.forEach((c, i) => r.insertAdjacentHTML('beforeend', `<i style="background:${c};transform:rotateY(${i * 60}deg) translateZ(90px)">${i + 1}</i>`)); })();

/* ---------- TEKS ---------- */
$$('[data-wavy]').forEach(h => { h.innerHTML = [...h.textContent].map((c, i) => `<span style="animation-delay:${i * .1}s">${c}</span>`).join(''); });

(() => { const el = $('#scr'), text = el.textContent, ch = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ#%&@$0123456789';
  function run() { let f = 0; const tot = 24;
    (function step() { el.textContent = [...text].map((c, i) => i < (f / tot) * text.length ? c : ch[Math.random() * ch.length | 0]).join('');
      if (f++ < tot) setTimeout(step, 45); else el.textContent = text; })(); }
  on(el.closest('.demo'), 'click', run); run(); })();

(() => { const box = $('#split'), h = box.querySelector('h5');
  h.innerHTML = [...h.textContent].map((c, i) => `<span style="animation-delay:${i * .06}s">${c}</span>`).join('');
  box.classList.add('go');
  on(box, 'click', () => { box.classList.remove('go'); void box.offsetWidth; box.classList.add('go'); }); })();

(() => { const el = $('#typer'), ws = ['Laju.', 'Ringan.', 'Cantik.', 'Mudah.']; let w = 0, i = 0, del = false;
  (function step() { if (isShown(el)) { const s = ws[w]; el.textContent = s.slice(0, i);
      if (!del && i++ > s.length) { del = true; return setTimeout(step, 900); }
      if (del && i-- === 0) { del = false; w = (w + 1) % ws.length; } }
    setTimeout(step, del ? 50 : 110); })(); })();

/* ---------- SCROLL ---------- */
$$('[data-sc]').forEach(b => on(b, 'click', () => { const s = $('#sc1'); s.scrollTop = b.dataset.sc === 'bot' ? s.scrollHeight : 0; }));

(() => { const px = $('#px'), lys = $$('.ly', px), sp = [.8, .55, .25];
  on(px, 'scroll', () => lys.forEach((l, i) => l.style.transform = `translateY(${px.scrollTop * sp[i]}px)`), { passive: true }); })();

(() => { const s = $('#hz'), row = s.querySelector('.row');
  on(s, 'scroll', () => { const p = s.scrollTop / (s.scrollHeight - s.clientHeight); row.style.transform = `translateX(${-p * (row.scrollWidth - s.clientWidth + 28)}px)`; }, { passive: true }); })();

(() => { const s = $('#zm'), el = s.querySelector('.hero div');
  on(s, 'scroll', () => { const p = s.scrollTop / (s.scrollHeight - s.clientHeight); el.style.transform = `scale(${1 + p * 1.8}) rotate(${p * 90}deg)`; }, { passive: true }); })();

(() => { const box = $('#iobox'); const o = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')), { root: box, threshold: .4 });
  $$('p', box).forEach(p => o.observe(p)); })();

(() => { const box = $('#infb'), il = $('.il', box), ld = $('.ld', box); let n = 0, sibuk = false;
  const o = new IntersectionObserver(e => { if (!e[0].isIntersecting || sibuk) return; sibuk = true; setTimeout(() => {
    for (let i = 0; i < 5; i++) il.insertAdjacentHTML('beforeend', `<p>Item ${++n}</p>`); sibuk = false;
    if (n >= 30) { ld.textContent = 'Tamat ✓'; o.disconnect(); } else { o.unobserve(ld); o.observe(ld); } }, n ? 450 : 0); }, { root: box, rootMargin: '20px' });
  o.observe(ld); })();
(() => { const box = $('#cerb'), ps = $$('p', box);
  on(box, 'scroll', () => { let a = ps[0]; ps.forEach(p => { if (p.offsetTop - box.scrollTop < box.clientHeight * .75) a = p; }); if (box.scrollTop + box.clientHeight >= box.scrollHeight - 2) a = ps[2]; box.dataset.n = a.dataset.n; ps.forEach(p => p.classList.toggle('on', p === a)); }, { passive: true }); ps[0].classList.add('on'); })();

/* ---------- KOMPONEN UI ---------- */
$$('details.acd').forEach(d => on(d.querySelector('summary'), 'click', e => {
  e.preventDefault();
  if (d.open) { d.classList.remove('op'); setTimeout(() => d.open = false, 400); }
  else { d.open = true; requestAnimationFrame(() => requestAnimationFrame(() => d.classList.add('op'))); }
}));

(() => { const dlg = $('#dlg'); on('#opendlg', 'click', () => dlg.showModal ? dlg.showModal() : dlg.setAttribute('open', ''));
  on('#closedlg', 'click', () => dlg.close ? dlg.close() : dlg.removeAttribute('open'));
  on(dlg, 'click', e => { if (e.target === dlg) dlg.close(); }); })();

(() => { const box = $('#toasts'), msg = ['Disimpan ✓', 'Fail dimuat naik', 'Mesej dihantar', 'Tetapan dikemas kini']; let n = 0;
  on('#toastbtn', 'click', () => { const t = document.createElement('div'); t.className = 'toast'; t.textContent = msg[n++ % msg.length]; box.appendChild(t);
    setTimeout(() => { t.classList.add('out'); setTimeout(() => t.remove(), 300); }, 2200); }); })();

(() => { const tabs = $('#tabs'), ind = tabs.querySelector('.ind'), bs = $$('button', tabs);
  const go = b => { bs.forEach(x => x.classList.toggle('on', x === b)); ind.style.width = b.offsetWidth + 'px'; ind.style.transform = `translateX(${b.offsetLeft - 4}px)`; };
  bs.forEach(b => on(b, 'click', () => go(b))); requestAnimationFrame(() => go(bs[0])); })();

(() => { const ba = $('#ba'), inp = ba.querySelector('input');
  on(inp, 'input', () => ba.style.setProperty('--cut', inp.value + '%')); })();

on('#ripbtn', 'click', e => { const b = e.currentTarget, r = rel(b, e), s = document.createElement('span'), d = Math.max(r.w, r.h);
  s.className = 'rp'; s.style.cssText = `width:${d}px;height:${d}px;left:${r.x - d / 2}px;top:${r.y - d / 2}px`; b.appendChild(s); setTimeout(() => s.remove(), 650); });

/* ---------- KURSOR ---------- */
(() => { const t = $('#tilt'), c = t.querySelector('.card');
  on(t, 'pointermove', e => { const r = rel(t, e), x = r.x / r.w - .5, y = r.y / r.h - .5; c.style.transform = `rotateX(${-y * 30}deg) rotateY(${x * 30}deg)`; });
  on(t, 'pointerleave', () => c.style.transform = ''); })();

on('#spot', 'pointermove', e => { const r = rel(e.currentTarget, e); e.currentTarget.style.setProperty('--x', r.x + 'px'); e.currentTarget.style.setProperty('--y', r.y + 'px'); });

(() => { const m = $('#mag'), b = m.querySelector('.btn');
  on(m, 'pointermove', e => { const r = b.getBoundingClientRect(); b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .3}px,${(e.clientY - r.top - r.height / 2) * .3}px)`; });
  on(m, 'pointerleave', () => b.style.transform = ''); })();

(() => { const box = $('#cur'), dot = box.querySelector('.cd'), ring = box.querySelector('.cr'); let mx = 0, my = 0, rx = 0, ry = 0;
  on(box, 'pointermove', e => { const r = rel(box, e); mx = r.x; my = r.y; dot.style.transform = `translate(${mx}px,${my}px)`; });
  (function loop() { if (isShown(box)) { rx += (mx - rx) * .15; ry += (my - ry) * .15; ring.style.transform = `translate(${rx}px,${ry}px)`; } requestAnimationFrame(loop); })(); })();

(() => { const m = $('#mpar'), ls = $$('.ly', m);
  on(m, 'pointermove', e => { const r = rel(m, e), x = r.x / r.w - .5, y = r.y / r.h - .5; ls.forEach(l => l.style.transform = `translate(${-x * l.dataset.d}px,${-y * l.dataset.d}px)`); });
  on(m, 'pointerleave', () => ls.forEach(l => l.style.transform = '')); })();

(() => { const b = $('#bcur'), c = b.querySelector('.bc');
  on(b, 'pointermove', e => { const r = rel(b, e); c.style.transform = `translate(${r.x}px,${r.y}px)`; }); })();

/* ---------- CSS MODEN ---------- */
on('#vt', 'click', () => { const g = $('#vt .gr'), swap = () => { $$('i', g).sort(() => Math.random() - .5).forEach(c => g.appendChild(c)); g.style.gridTemplateColumns = g.style.gridTemplateColumns ? '' : 'repeat(2,38px)'; };
  document.startViewTransition ? document.startViewTransition(swap) : swap(); });

(() => { const words = ['CSS', 'SVG', 'Canvas', 'WebGL', 'GSAP', 'Lottie']; let pc = 0;
  on('#addPill', 'click', () => { const p = $('#pills'); if (p.children.length >= 6) { p.innerHTML = ''; pc = 0; return; }
    const s = document.createElement('span'); s.textContent = words[pc++ % 6]; p.appendChild(s); }); })();

/* ---------- JAVASCRIPT ---------- */
on('#waapi', 'click', e => e.currentTarget.querySelector('.b').animate(
  [{ transform: 'none' }, { transform: 'rotate(360deg) scale(1.4)', borderRadius: '50%', background: '#ff4f7b' }, { transform: 'none' }],
  { duration: 900, easing: 'cubic-bezier(.3,1.4,.5,1)' }));

(() => { const el = $('#countup span');
  const run = (to = 12480, dur = 1400) => { const t0 = performance.now();
    (function tick(t) { const p = Math.min((t - t0) / dur, 1); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))).toLocaleString('en'); if (p < 1) requestAnimationFrame(tick); })(t0); };
  on('#countup', 'click', () => run());
  new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { run(); o.disconnect(); } }).observe(el); })();

(() => { const el = $('#odo');
  const odo = text => { el.innerHTML = ''; [...text].forEach(ch => { if (/\d/.test(ch)) { const c = document.createElement('span');
      c.style.cssText = 'display:flex;flex-direction:column;transition:transform 1.5s cubic-bezier(.2,.9,.2,1)';
      for (let r = 0; r < 2; r++) for (let i = 0; i < 10; i++) c.insertAdjacentHTML('beforeend', `<span>${i}</span>`);
      el.appendChild(c); requestAnimationFrame(() => requestAnimationFrame(() => c.style.transform = `translateY(-${(10 + +ch) * 1.15}em)`)); } else el.append(ch); }); };
  odo('48,920'); on('#odobox', 'click', () => odo(String(Math.floor(Math.random() * 90000 + 10000)).replace(/\B(?=(\d{3})+$)/, ','))); })();

(() => { const g = $('#flipgrid'), col = ['#6d4aff', '#ff4f7b', '#16b8a6', '#ffb020', '#3b82f6', '#1c1b1f'];
  col.forEach((c, i) => g.insertAdjacentHTML('beforeend', `<i style="width:50px;height:36px;border-radius:9px;background:${c};display:grid;place-items:center;color:#fff;font:700 12px system-ui;font-style:normal">${i + 1}</i>`));
  on('#flip', 'click', () => { const els = $$('i', g), first = new Map(els.map(e => [e, e.getBoundingClientRect()]));
    els.sort(() => Math.random() - .5).forEach(e => g.appendChild(e));
    els.forEach(e => { const a = first.get(e), b = e.getBoundingClientRect();
      e.animate([{ transform: `translate(${a.left - b.left}px,${a.top - b.top}px)` }, { transform: 'none' }], { duration: 500, easing: 'cubic-bezier(.3,1.3,.5,1)' }); }); }); })();

(() => { const box = $('#spring'), b = box.querySelector('.b'); let x = 0, y = 0, vx = 0, vy = 0, drag = false, sx, sy;
  on(b, 'pointerdown', e => { drag = true; b.setPointerCapture(e.pointerId); sx = e.clientX - x; sy = e.clientY - y; b.style.cursor = 'grabbing'; });
  on(b, 'pointermove', e => { if (!drag) return; x = e.clientX - sx; y = e.clientY - sy; });
  on(b, 'pointerup', () => { drag = false; b.style.cursor = 'grab'; });
  (function loop() { if (!drag) { vx += -x * .12; vy += -y * .12; vx *= .82; vy *= .82; x += vx; y += vy; }
    if (isShown(box)) b.style.transform = `translate(${x}px,${y}px)`; requestAnimationFrame(loop); })(); })();

/* ---------- CANVAS: pembantu ---------- */
function fit(c) { const r = c.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2); c.width = Math.max(1, r.width * d); c.height = Math.max(1, r.height * d); return d; }
const loops = [];
function canvasLoop(c, setup, draw) { const ctx = c.getContext('2d'); let d = fit(c), st = setup(c, d);
  loops.push(() => { d = fit(c); st = setup(c, d); });
  (function frame(t) { if (isShown(c)) draw(ctx, c, st, d, t); requestAnimationFrame(frame); })(0); return () => st; }
let rT; addEventListener('resize', () => { clearTimeout(rT); rT = setTimeout(() => loops.forEach(f => f()), 200); });

/* confetti */
(() => { const c = $('#conf'), ctx = c.getContext('2d'); let ps = [], run = false, d = 1;
  const burst = () => { d = fit(c); for (let i = 0; i < 120; i++) ps.push({ x: c.width / 2, y: c.height * .6, vx: (Math.random() - .5) * 12 * d, vy: (-Math.random() * 10 - 4) * d, w: (4 + Math.random() * 5) * d, h: (6 + Math.random() * 6) * d, r: Math.random() * 6, vr: (Math.random() - .5) * .3, col: ['#6d4aff', '#ff4f7b', '#ffb020', '#16b8a6'][i % 4] });
    if (!run) { run = true; loop(); } };
  const loop = () => { ctx.clearRect(0, 0, c.width, c.height);
    ps.forEach(p => { p.vy += .35 * d; p.x += p.vx; p.y += p.vy; p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.col; ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); ctx.restore(); });
    ps = ps.filter(p => p.y < c.height + 40); if (ps.length) requestAnimationFrame(loop); else run = false; };
  on('#confbox', 'click', burst); })();

/* particle network */
canvasLoop($('[data-cv=net]'), (c, d) => Array.from({ length: 40 }, () => ({ x: Math.random() * c.width, y: Math.random() * c.height, vx: (Math.random() - .5) * .6 * d, vy: (Math.random() - .5) * .6 * d })),
  (ctx, c, pts, d) => { ctx.clearRect(0, 0, c.width, c.height); const L = 70 * d;
    pts.forEach(p => { p.x += p.vx; p.y += p.vy; if (p.x < 0 || p.x > c.width) p.vx *= -1; if (p.y < 0 || p.y > c.height) p.vy *= -1; });
    for (let i = 0; i < pts.length; i++) { const a = pts[i];
      for (let j = i + 1; j < pts.length; j++) { const b = pts[j], dist = Math.hypot(a.x - b.x, a.y - b.y);
        if (dist < L) { ctx.strokeStyle = `rgba(167,139,250,${1 - dist / L})`; ctx.lineWidth = d; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); } }
      ctx.fillStyle = '#e9e3ff'; ctx.beginPath(); ctx.arc(a.x, a.y, 2 * d, 0, 7); ctx.fill(); } });

/* starfield */
canvasLoop($('[data-cv=star]'), c => Array.from({ length: 160 }, () => ({ x: (Math.random() - .5) * c.width, y: (Math.random() - .5) * c.height, z: Math.random() * c.width })),
  (ctx, c, st, d) => { ctx.fillStyle = 'rgba(5,4,10,.35)'; ctx.fillRect(0, 0, c.width, c.height); const cx = c.width / 2, cy = c.height / 2;
    st.forEach(s => { s.z -= 3 * d; if (s.z <= 1) { s.z = c.width; s.x = (Math.random() - .5) * c.width; s.y = (Math.random() - .5) * c.height; }
      const k = 120 * d / s.z, x = cx + s.x * k, y = cy + s.y * k, r = Math.max(.4, (1 - s.z / c.width) * 2.4 * d);
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }); });

/* matrix rain */
canvasLoop($('[data-cv=matrix]'), (c, d) => ({ fs: 12 * d, cols: Array(Math.ceil(c.width / (12 * d))).fill(0).map(() => Math.random() * -20), last: 0 }),
  (ctx, c, st, d, t) => { if (t - st.last < 55) return; st.last = t; ctx.fillStyle = 'rgba(0,0,0,.09)'; ctx.fillRect(0, 0, c.width, c.height);
    ctx.fillStyle = '#2bff88'; ctx.font = `${st.fs}px monospace`; const ch = 'アイウエオカキクケコ01ABCDEF';
    st.cols.forEach((y, i) => { ctx.fillText(ch[Math.random() * ch.length | 0], i * st.fs, y * st.fs); st.cols[i] = y * st.fs > c.height && Math.random() > .96 ? 0 : y + 1; }); });

/* snow */
canvasLoop($('[data-cv=snow]'), (c, d) => Array.from({ length: 70 }, () => ({ x: Math.random() * c.width, y: Math.random() * c.height, r: (1 + Math.random() * 2.5) * d, s: (.4 + Math.random()) * d, o: Math.random() * 6 })),
  (ctx, c, fl, d, t) => { ctx.clearRect(0, 0, c.width, c.height); ctx.fillStyle = 'rgba(255,255,255,.9)';
    fl.forEach(f => { f.y += f.s; f.x += Math.sin(t / 900 + f.o) * .4 * d; if (f.y > c.height + 5) { f.y = -5; f.x = Math.random() * c.width; }
      ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 7); ctx.fill(); }); });

/* gelombang sinus */
canvasLoop($('[data-cv=wave]'), () => ({}),
  (ctx, c, st, d, t) => { ctx.clearRect(0, 0, c.width, c.height); const cols = ['#6d4aff', '#ff4f7b', '#16b8a6'];
    cols.forEach((col, k) => { ctx.strokeStyle = col; ctx.lineWidth = 2.5 * d; ctx.globalAlpha = .85; ctx.beginPath();
      for (let x = 0; x <= c.width; x += 4) { const y = c.height / 2 + Math.sin(x * .02 / d + t / 600 * (1 + k * .3) + k) * (18 + k * 8) * d * Math.sin(x / c.width * Math.PI);
        x ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }); ctx.globalAlpha = 1; });

/* bunga api */
(() => { const c = $('[data-cv=fw]'); let parts = [];
  const boom = (x, y, d) => { const hue = Math.random() * 360; for (let i = 0; i < 70; i++) { const a = Math.random() * 7, s = Math.random() * 3.5 * d;
    parts.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s, a: 1, col: `hsl(${hue + Math.random() * 40},90%,65%)` }); } };
  let last = 0;
  canvasLoop(c, () => ({}), (ctx, cv, st, d, t) => { if (t - last > 1400) { last = t; boom(cv.width * (.25 + Math.random() * .5), cv.height * (.25 + Math.random() * .3), d); }
    ctx.fillStyle = 'rgba(10,8,18,.25)'; ctx.fillRect(0, 0, cv.width, cv.height);
    parts.forEach(p => { p.vy += .05 * d; p.x += p.vx; p.y += p.vy; p.a -= .015; ctx.globalAlpha = Math.max(p.a, 0); ctx.fillStyle = p.col; ctx.fillRect(p.x, p.y, 2 * d, 2 * d); });
    ctx.globalAlpha = 1; parts = parts.filter(p => p.a > 0); });
  on(c.closest('.demo'), 'click', e => { const r = rel(c, e), d = c.width / r.w; boom(r.x * d, r.y * d, d); }); })();

/* jejak kursor */
(() => { const c = $('#trail'); let pts = [];
  on(c.closest('.demo'), 'pointermove', e => { const r = rel(c, e), d = c.width / r.w; pts.push({ x: r.x * d, y: r.y * d, l: 1 }); });
  canvasLoop(c, () => ({}), (ctx, cv, st, d) => { ctx.clearRect(0, 0, cv.width, cv.height); pts.forEach(p => p.l -= .03); pts = pts.filter(p => p.l > 0);
    for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i]; ctx.strokeStyle = `hsla(${280 - i * 2},90%,65%,${b.l})`; ctx.lineWidth = 6 * b.l * d; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); } }); })();

/* WebGL shader */
(() => { const c = $('#gl'), gl = c.getContext('webgl');
  if (!gl) { c.parentNode.insertAdjacentHTML('beforeend', '<span style="position:absolute;font-size:12px">WebGL tak disokong</span>'); return; }
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; }, p = gl.createProgram();
  gl.attachShader(p, sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'));
  gl.attachShader(p, sh(gl.FRAGMENT_SHADER, 'precision mediump float;uniform float t;uniform vec2 r;void main(){vec2 u=gl_FragCoord.xy/r;float v=sin(u.x*6.0+t)+sin(u.y*5.0+t*1.3)+sin((u.x+u.y)*4.0+t*.7);vec3 col=.5+.5*cos(v+vec3(0.,2.,4.)+t*.3);gl_FragColor=vec4(mix(col,vec3(.43,.29,1.),.35),1.);}'));
  gl.linkProgram(p); gl.useProgram(p);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(p, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  const ut = gl.getUniformLocation(p, 't'), ur = gl.getUniformLocation(p, 'r');
  const size = () => { fit(c); gl.viewport(0, 0, c.width, c.height); }; size(); loops.push(size);
  (function loop(ms) { if (isShown(c)) { gl.uniform1f(ut, ms / 1000); gl.uniform2f(ur, c.width, c.height); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); } requestAnimationFrame(loop); })(0); })();

/* ---------- MEDIA ---------- */
(() => { const b = $('#blurup'); const load = () => { b.classList.remove('loaded'); setTimeout(() => b.classList.add('loaded'), 900); };
  on(b.querySelector('.btn'), 'click', load);
  new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { load(); o.disconnect(); } }).observe(b); })();

/* ---------- 17. LAYOUT ---------- */
$$('.lyw').forEach(r => on(r, 'input', () => r.nextElementSibling.style.setProperty('--w', r.value)));

/* ---------- 18. TEMA ---------- */
(() => { const d = $('.th1'); on(d, 'click', () => d.querySelector('b').textContent = d.classList.contains('on') ? '🌙 Mod gelap' : '☀️ Mod cerah'); })();
(() => { const d = $('.th3'), r = d.querySelector('input'); const set = () => d.style.setProperty('--c', `hsl(${r.value} 80% 60%)`); on(r, 'input', set); set(); })();
(() => { const d = $('.th4'), c = ['#6d4aff', '#ff4f7b', '#16b8a6', '#ffb020']; let i = 0;
  on(d, 'click', e => { if (e.target.closest('input,label')) return; d.style.setProperty('--ac', c[++i % c.length]); }); })();
(() => { const d = $('.th5'), r = d.querySelector('input'); on(r, 'input', () => d.style.setProperty('--h', r.value)); })();

/* ---------- 19. BORANG ---------- */
(() => { const i = $('#pwi'), m = $('#pwm'), l = $('#pwl'), cols = ['#e0445a', '#f08a24', '#f0b429', '#2fb36b'], txt = ['Lemah', 'Sederhana', 'Baik', 'Kuat 💪'];
  on(i, 'input', () => { const v = i.value; let s = 0;
    if (v.length >= 8) s++; if (/[A-Z]/.test(v) && /[a-z]/.test(v)) s++; if (/\d/.test(v)) s++; if (/[^\w]/.test(v)) s++;
    m.style.transform = `scaleX(${v ? Math.max(s, 1) / 4 : 0})`; m.style.background = cols[Math.max(s - 1, 0)]; l.textContent = v ? txt[Math.max(s - 1, 0)] : 'Taip kata laluan'; });
  on('#pwt', 'click', () => { i.type = i.type === 'password' ? 'text' : 'password'; }); })();
(() => { const ins = $$('#otp input');
  ins.forEach((x, k) => { on(x, 'input', () => { x.value = x.value.replace(/\D/g, '').slice(-1); if (x.value && ins[k + 1]) ins[k + 1].focus(); });
    on(x, 'keydown', e => { if (e.key === 'Backspace' && !x.value && ins[k - 1]) ins[k - 1].focus(); }); }); })();
(() => { const r = $('#rgi'), o = $('#rgo'), w = r.parentNode;
  const set = () => { const p = r.value / r.max * 100; w.style.setProperty('--p', p); o.textContent = 'RM ' + r.value; }; on(r, 'input', set); set(); })();
(() => { const d = $('#drop'), f = d.querySelector('input'), b = d.querySelector('b');
  const show = n => { b.textContent = '✅ ' + n; };
  ['dragenter', 'dragover'].forEach(ev => on(d, ev, e => { e.preventDefault(); d.classList.add('over'); }));
  ['dragleave', 'drop'].forEach(ev => on(d, ev, e => { e.preventDefault(); d.classList.remove('over'); }));
  on(d, 'drop', e => { const x = e.dataTransfer.files[0]; if (x) show(x.name); });
  on(f, 'change', () => f.files[0] && show(f.files[0].name)); })();

/* ---------- 20. NAVIGASI ---------- */
(() => { const s = $('#shrink'), h = s.querySelector('.hdr'); on(s, 'scroll', () => h.classList.toggle('small', s.scrollTop > 10), { passive: true }); })();
(() => { const s = $('#headroom'), h = s.querySelector('.hdr'); let last = 0;
  on(s, 'scroll', () => { const y = s.scrollTop; h.classList.toggle('hide', y > last && y > 40); last = y; }, { passive: true }); })();
(() => { const d = $('#drawer'); on(d, 'click', e => { if (e.target.closest('[data-open]')) d.classList.add('open'); if (e.target.closest('[data-close]')) d.classList.remove('open'); }); })();
(() => { const s = $('#totop'), b = $('#ttb'), pr = b.querySelector('.pr');
  on(s, 'scroll', () => { const p = s.scrollTop / (s.scrollHeight - s.clientHeight); b.classList.toggle('show', s.scrollTop > 30); pr.style.strokeDashoffset = 107 * (1 - p); }, { passive: true });
  on(b, 'click', () => s.scrollTo({ top: 0, behavior: 'smooth' })); })();
(() => { const n = $('#bn'), bs = $$('button', n), ind = n.querySelector('.ind'), scr = $('#bnscr'), lab = ['🏠 Utama', '🔍 Cari', '🛒 Troli', '👤 Profil'];
  bs.forEach((b, i) => on(b, 'click', () => { bs.forEach(x => x.classList.toggle('on', x === b)); ind.style.transform = `translateX(${i * 100}%)`; scr.textContent = lab[i]; })); })();
(() => { const box = $('#spy'), links = $$('#spyn a');
  const o = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) links.forEach(a => a.classList.toggle('on', a.dataset.t === e.target.id)); }), { root: box, threshold: .6 });
  $$('section', box).forEach(s => o.observe(s));
  links.forEach(a => on(a, 'click', () => { const t = document.getElementById(a.dataset.t); box.scrollTo({ top: t.offsetTop - box.offsetTop, behavior: 'smooth' }); })); })();

/* ===== v9.67: 65 efek tambahan ===== */
/* bola graviti */
(() => { const c = $('[data-cv=bola]'), W = ['#ffb020', '#ff4f7b', '#16b8a6', '#8b6dff', '#f4f1ff'];
  const baru = (x, y, d, i) => ({ x, y, vx: (Math.random() - .5) * 5 * d, vy: 0, r: (9 + Math.random() * 9) * d, w: W[i % 5] });
  const st = canvasLoop(c, (c, d) => Array.from({ length: 9 }, (_, i) => baru(c.width * (i + 1) / 10, (12 + Math.random() * 40) * d, d, i)),
    (ctx, c, b, d) => { ctx.clearRect(0, 0, c.width, c.height);
      b.forEach(p => { p.vy += .32 * d; p.x += p.vx; p.y += p.vy;
        if (p.x < p.r) { p.x = p.r; p.vx = Math.abs(p.vx) * .9; } if (p.x > c.width - p.r) { p.x = c.width - p.r; p.vx = -Math.abs(p.vx) * .9; }
        if (p.y > c.height - p.r) { p.y = c.height - p.r; p.vy *= -.78; p.vx *= .985; } });
      for (let i = 0; i < b.length; i++) for (let j = i + 1; j < b.length; j++) { const p = b[i], q = b[j], dx = q.x - p.x, dy = q.y - p.y, l = Math.hypot(dx, dy) || 1, t = p.r + q.r - l;
        if (t > 0) { const nx = dx / l, ny = dy / l, v = (p.vx - q.vx) * nx + (p.vy - q.vy) * ny; p.x -= nx * t / 2; p.y -= ny * t / 2; q.x += nx * t / 2; q.y += ny * t / 2;
          if (v > 0) { p.vx -= v * nx * .9; p.vy -= v * ny * .9; q.vx += v * nx * .9; q.vy += v * ny * .9; } } }
      b.forEach(p => { ctx.fillStyle = p.w; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 7); ctx.fill(); }); });
  on(c.closest('.demo'), 'click', e => { const r = rel(c, e), d = c.width / r.w, b = st(); b.push(baru(r.x * d, r.y * d, d, b.length)); if (b.length > 22) b.shift(); }); })();

/* kain (Verlet) */
(() => { const c = $('[data-cv=kain]'), N = 17, M = 9; let m = null;
  canvasLoop(c, (c, d) => { const s = Math.min(c.width / (N + 3), c.height / (M + 2.4)), x0 = (c.width - s * (N - 1)) / 2;
    return { s, p: Array.from({ length: N * M }, (_, i) => { const x = x0 + i % N * s, y = 10 * d + (i / N | 0) * s; return { x, y, a: x, b: y, t: i < N && i % 4 === 0 }; }) }; },
    (ctx, c, { s, p }, d, t) => { ctx.clearRect(0, 0, c.width, c.height);
      p.forEach((q, i) => { if (q.t) return; const vx = (q.x - q.a) * .98, vy = (q.y - q.b) * .98; q.a = q.x; q.b = q.y;
        q.x += vx + Math.sin(t / 700 + i * .07) * .09 * d; q.y += vy + .16 * d;
        if (m) { const dx = q.x - m.x * d, dy = q.y - m.y * d, l = Math.hypot(dx, dy); if (l < 30 * d && l) { q.x += dx / l * 3 * d; q.y += dy / l * 3 * d; } } });
      const ikat = (a, b) => { const dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || 1, k = (l - s) / l / 2; if (!a.t) { a.x += dx * k; a.y += dy * k; } if (!b.t) { b.x -= dx * k; b.y -= dy * k; } };
      for (let k = 0; k < 4; k++) p.forEach((q, i) => { if (i % N < N - 1) ikat(q, p[i + 1]); if (i + N < p.length) ikat(q, p[i + N]); });
      for (let y = 0; y < M - 1; y++) for (let x = 0; x < N - 1; x++) { const a = p[y * N + x], b = p[y * N + x + 1], e = p[(y + 1) * N + x + 1], f = p[(y + 1) * N + x];
        ctx.fillStyle = `hsl(${338 + y * 3} 85% ${Math.max(34, Math.min(74, 56 + (b.y - a.y) / s * 42))}%)`; ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.lineTo(e.x, e.y); ctx.lineTo(f.x, f.y); ctx.closePath(); ctx.fill(); ctx.stroke(); } });
  const k = c.closest('.demo'); on(k, 'pointermove', e => m = rel(c, e)); on(k, 'pointerleave', () => m = null); })();

/* tali */
(() => { const c = $('[data-cv=tali]'); let m = null;
  canvasLoop(c, c => Array.from({ length: 14 }, (_, i) => ({ x: c.width / 2 + i * 4, y: i * 4, a: c.width / 2, b: i * 4 })),
    (ctx, c, p, d, t) => { ctx.clearRect(0, 0, c.width, c.height); const L = c.height * .055;
      p[0].x += ((m ? m.x * d : c.width / 2 + Math.sin(t / 800) * c.width * .28) - p[0].x) * .2; p[0].y += ((m ? m.y * d : 8 * d) - p[0].y) * .2;
      p.slice(1).forEach(q => { const vx = (q.x - q.a) * .99, vy = (q.y - q.b) * .99; q.a = q.x; q.b = q.y; q.x += vx; q.y += vy + .5 * d; });
      for (let k = 0; k < 14; k++) for (let i = 0; i < p.length - 1; i++) { const a = p[i], b = p[i + 1], dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || 1, z = (l - L) / l; if (i) { a.x += dx * z / 2; a.y += dy * z / 2; b.x -= dx * z / 2; b.y -= dy * z / 2; } else { b.x -= dx * z; b.y -= dy * z; } }
      ctx.strokeStyle = '#7a4a12'; ctx.lineWidth = 4 * d; ctx.lineJoin = ctx.lineCap = 'round'; ctx.beginPath(); p.forEach((q, i) => i ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y)); ctx.stroke();
      const z = p[13]; ctx.fillStyle = '#e8434f'; ctx.beginPath(); ctx.arc(z.x, z.y, 13 * d, 0, 7); ctx.fill(); });
  const k = c.closest('.demo'); on(k, 'pointermove', e => m = rel(c, e)); on(k, 'pointerleave', () => m = null); })();

/* lampu lava */
(() => { const L = 150, T = 94, k = document.createElement('canvas'); k.width = L; k.height = T; const x = k.getContext('2d'), g = x.createImageData(L, T);
  canvasLoop($('[data-cv=lava]'), () => Array.from({ length: 7 }, (_, i) => ({ r: 9 + i % 3 * 4, f: i * 1.7, s: .5 + i * .09 })),
    (ctx, c, b, d, t) => { const P = b.map(o => [L / 2 + Math.sin(t / 2600 * o.s + o.f * 2) * L * .36, T / 2 + Math.cos(t / 1900 * o.s + o.f) * T * .46, o.r * o.r]);
      for (let i = 0, y = 0; y < T; y++) for (let u = 0; u < L; u++, i += 4) { let v = 0; for (const q of P) v += q[2] / ((u - q[0]) ** 2 + (y - q[1]) ** 2 + 1);
        const a = Math.max(0, Math.min(1, (v - .94) * 9)), h = y / T; g.data[i] = 255; g.data[i + 1] = 70 + h * 130 + Math.min(v, 3) * 10; g.data[i + 2] = 130 - h * 90; g.data[i + 3] = a * 255; }
      x.putImageData(g, 0, 0); ctx.clearRect(0, 0, c.width, c.height); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(k, 0, 0, c.width, c.height); }); })();

/* kawanan burung */
canvasLoop($('[data-cv=kawan]'), (c, d) => Array.from({ length: 46 }, () => ({ x: Math.random() * c.width, y: Math.random() * c.height, a: (Math.random() - .5) * 2 * d, b: (Math.random() - .5) * 2 * d })),
  (ctx, c, p, d) => { ctx.clearRect(0, 0, c.width, c.height); ctx.fillStyle = '#12344a';
    p.forEach(q => { let n = 0, vx = 0, vy = 0, cx = 0, cy = 0, sx = 0, sy = 0;
      p.forEach(o => { if (o === q) return; const dx = o.x - q.x, dy = o.y - q.y, l = Math.hypot(dx, dy); if (l < 42 * d) { n++; vx += o.a; vy += o.b; cx += dx; cy += dy; if (l < 13 * d) { sx -= dx; sy -= dy; } } });
      if (n) { q.a += (vx / n - q.a) * .05 + cx / n * .002 + sx * .03; q.b += (vy / n - q.b) * .05 + cy / n * .002 + sy * .03; }
      const s = Math.hypot(q.a, q.b) || 1, w = Math.max(1.1 * d, Math.min(2.2 * d, s)); q.a *= w / s; q.b *= w / s;
      q.x = (q.x + q.a + c.width) % c.width; q.y = (q.y + q.b + c.height) % c.height; const r = Math.atan2(q.b, q.a), z = 7 * d;
      ctx.beginPath(); ctx.moveTo(q.x + Math.cos(r) * z, q.y + Math.sin(r) * z); ctx.lineTo(q.x + Math.cos(r + 2.5) * z * .8, q.y + Math.sin(r + 2.5) * z * .8); ctx.lineTo(q.x + Math.cos(r - 2.5) * z * .8, q.y + Math.sin(r - 2.5) * z * .8); ctx.fill(); }); });

/* game of life */
(() => { const c = $('[data-cv=hidup]'), rawak = s => s.g = s.g.map(() => Math.random() < .28 ? 1 : 0);
  const st = canvasLoop(c, (c, d) => { const z = 8 * d, n = Math.ceil(c.width / z), m = Math.ceil(c.height / z), s = { z, n, m, g: Array(n * m).fill(0), t: 0, k: 0 }; rawak(s); return s; },
    (ctx, c, s, d, t) => { if (t - s.t < 120) return; s.t = t; const { n, m, g, z } = s; if (++s.k > 160) { s.k = 0; rawak(s); }
      ctx.clearRect(0, 0, c.width, c.height);
      g.forEach((v, i) => { if (!v) return; ctx.fillStyle = v > 1 ? '#3ddc84' : '#d6ff6b'; ctx.fillRect(i % n * z + d, (i / n | 0) * z + d, z - 2 * d, z - 2 * d); });
      s.g = g.map((v, i) => { const x = i % n, y = i / n | 0; let j = 0; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if ((a || b) && g[(y + b + m) % m * n + (x + a + n) % n]) j++; return j === 3 || (v && j === 2) ? v + 1 : 0; }); });
  on(c.closest('.demo'), 'click', () => { rawak(st()); st().k = 0; }); })();

/* riak air */
(() => { const c = $('[data-cv=riak]'), L = 160, T = 100, k = document.createElement('canvas'); k.width = L; k.height = T; const x = k.getContext('2d'), g = x.createImageData(L, T); let a = new Float32Array(L * T), b = new Float32Array(L * T), last = 0;
  const titis = (u, v, q) => { for (let j = -2; j < 3; j++) for (let i = -2; i < 3; i++) { const m = (u | 0) + i, n = (v | 0) + j; if (m > 0 && n > 0 && m < L - 1 && n < T - 1 && i * i + j * j < 6) a[n * L + m] = q; } };
  canvasLoop(c, () => ({}), (ctx, c, s, d, t) => { if (t - last > 1100) { last = t; titis(10 + Math.random() * (L - 20), 10 + Math.random() * (T - 20), 260); }
    for (let y = 1; y < T - 1; y++) for (let u = 1; u < L - 1; u++) { const i = y * L + u; b[i] = ((a[i - 1] + a[i + 1] + a[i - L] + a[i + L]) / 2 - b[i]) * .97; }
    [a, b] = [b, a];
    for (let i = 0; i < L * T; i++) { const q = (a[i + 1] || 0) - (a[i - 1] || 0) + (a[i + L] || 0) - (a[i - L] || 0), j = i * 4, y = (i / L | 0) / T; g.data[j] = 14 + q * 1.2; g.data[j + 1] = 118 - y * 46 + q * 1.7; g.data[j + 2] = 158 - y * 40 + q * 1.7; g.data[j + 3] = 255; }
    x.putImageData(g, 0, 0); ctx.drawImage(k, 0, 0, c.width, c.height); });
  on(c.closest('.demo'), 'pointermove', e => { const r = rel(c, e); titis(r.x / r.w * L, r.y / r.h * T, 120); });
  on(c.closest('.demo'), 'pointerdown', e => { const r = rel(c, e); titis(r.x / r.w * L, r.y / r.h * T, 320); }); })();

/* pasir jatuh */
(() => { const c = $('[data-cv=pasir]'); let m = null;
  canvasLoop(c, (c, d) => { const z = 4 * d, n = Math.ceil(c.width / z), h = Math.ceil(c.height / z); return { z, n, h, g: new Uint16Array(n * h), w: 20, k: 0 }; },
    (ctx, c, s, d, t) => { const { z, n, h, g } = s, x = m ? m.x * d / z | 0 : n / 2 + Math.sin(t / 1300) * n * .34 | 0; s.w = s.w % 359 + .4;
      for (let i = 0; i < 4; i++) { const q = x + (Math.random() * 5 | 0) - 2; if (q >= 0 && q < n && !g[q]) { g[q] = 20 + s.w % 45 + Math.random() * 12; s.k++; } }
      if (s.k > n * h * .55) { g.fill(0); s.k = 0; }
      for (let y = h - 2; y >= 0; y--) for (let u = 0; u < n; u++) { const i = y * n + u; if (!g[i]) continue; const a = Math.random() < .5 ? 1 : -1;
        const j = !g[i + n] ? i + n : u + a >= 0 && u + a < n && !g[i + n + a] ? i + n + a : 0; if (j) { g[j] = g[i]; g[i] = 0; } }
      ctx.clearRect(0, 0, c.width, c.height); for (let i = 0; i < g.length; i++) if (g[i]) { ctx.fillStyle = `hsl(${g[i]} 88% ${52 + g[i] % 7 * 3}%)`; ctx.fillRect(i % n * z, (i / n | 0) * z, z, z); } });
  const k = c.closest('.demo'); on(k, 'pointermove', e => m = rel(c, e)); on(k, 'pointerleave', () => m = null); })();

/* gelombang bandul */
canvasLoop($('[data-cv=bandul]'), () => ({}), (ctx, c, s, d, t) => { ctx.clearRect(0, 0, c.width, c.height); const n = 15;
  for (let i = 0; i < n; i++) { const a = Math.sin(t / 1000 * (22 + i) / 9) * .55, y0 = 8 * d, l = c.height * (.46 + i * .03), x0 = c.width * (.14 + .72 * i / (n - 1)), x = x0 + Math.sin(a) * l * .55, y = y0 + Math.cos(a) * l;
    ctx.strokeStyle = 'rgba(255,255,255,.28)'; ctx.lineWidth = d; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x, y); ctx.stroke();
    ctx.fillStyle = `hsl(${i * 24} 90% 66%)`; ctx.beginPath(); ctx.arc(x, y, 6 * d, 0, 7); ctx.fill(); } });

/* rumput */
(() => { const c = $('[data-cv=rumput]'); let m = null;
  canvasLoop(c, c => Array.from({ length: 130 }, (_, i) => ({ x: (i + Math.random()) / 130, t: .35 + Math.random() * .42, w: 88 + Math.random() * 44, g: 26 + Math.random() * 20, k: 0 })),
    (ctx, c, r, d, t) => { ctx.clearRect(0, 0, c.width, c.height); ctx.lineCap = 'round';
      r.forEach(b => { const x = b.x * c.width, h = b.t * c.height, dx = m ? x - m.x * d : 999, tolak = Math.abs(dx) < 45 * d && m.y * d > c.height - h ? Math.sign(dx) * (45 * d - Math.abs(dx)) : 0; b.k += (tolak - b.k) * .12;
        const z = (Math.sin(t / 900 + b.x * 7) + Math.sin(t / 370 + b.x * 19) * .35) * 13 * d + b.k;
        ctx.strokeStyle = `hsl(${b.w} 55% ${b.g}%)`; ctx.lineWidth = 3.4 * d; ctx.beginPath(); ctx.moveTo(x, c.height); ctx.quadraticCurveTo(x, c.height - h * .6, x + z, c.height - h); ctx.stroke(); }); });
  const k = c.closest('.demo'); on(k, 'pointermove', e => m = rel(c, e)); on(k, 'pointerleave', () => m = null); })();

/* medan aliran */
canvasLoop($('[data-cv=aliran]'), c => Array.from({ length: 260 }, (_, i) => ({ x: Math.random() * c.width, y: Math.random() * c.height, l: Math.random() * 120, w: 185 + i % 4 * 22 })),
  (ctx, c, p, d, t) => { ctx.fillStyle = 'rgba(7,18,31,.06)'; ctx.fillRect(0, 0, c.width, c.height); ctx.lineWidth = 1.1 * d;
    p.forEach(q => { const x = q.x / d, y = q.y / d, a = (Math.sin(x * .014 + t / 5200) + Math.cos(y * .021 - t / 6100) + Math.sin((x + y) * .009)) * 1.7, X = q.x + Math.cos(a) * 1.5 * d, Y = q.y + Math.sin(a) * 1.5 * d;
      ctx.strokeStyle = `hsl(${q.w} 95% 68% / .75)`; ctx.beginPath(); ctx.moveTo(q.x, q.y); ctx.lineTo(X, Y); ctx.stroke(); q.x = X; q.y = Y;
      if (++q.l > 130 || X < 0 || Y < 0 || X > c.width || Y > c.height) { q.x = Math.random() * c.width; q.y = Math.random() * c.height; q.l = 0; } }); });

/* api piksel */
(() => { const L = 96, T = 60, k = document.createElement('canvas'); k.width = L; k.height = T; const x = k.getContext('2d'), g = x.createImageData(L, T), h = new Uint8Array(L * T).fill(0); h.fill(36, L * (T - 1)); let last = 0;
  canvasLoop($('[data-cv=api]'), () => ({}), (ctx, c, s, d, t) => { if (t - last < 32) return; last = t;
    for (let i = L; i < L * T; i++) { const r = Math.random() * 3 | 0, j = i - L + 1 - r; if (j >= 0) h[j] = Math.max(0, h[i] - (r & 1) - (Math.random() < .42 ? 1 : 0)); }
    for (let i = 0; i < L * T; i++) { const v = h[i] / 36, j = i * 4; g.data[j] = Math.min(255, v * 520); g.data[j + 1] = Math.max(0, v * 440 - 130); g.data[j + 2] = Math.max(0, v * 700 - 520); g.data[j + 3] = Math.min(255, v * 900); }
    x.putImageData(g, 0, 0); ctx.clearRect(0, 0, c.width, c.height); ctx.imageSmoothingEnabled = false; ctx.drawImage(k, 0, 0, c.width, c.height); }); })();

/* kilat */
(() => { const c = $('[data-cv=kilat]'); let g = [], a = 0, last = -2200;
  const sambar = (x, d) => { g = []; a = 1; const jalar = (x, y, w, n) => { const p = [[x, y]]; while (y < c.height * (n ? .55 + Math.random() * .3 : 1) && p.length < 60) { x += (Math.random() - .5) * 20 * d + (n ? n * 5 * d : 0); y += (4 + Math.random() * 9) * d; p.push([x, y]); if (w > 1 && Math.random() < .17) jalar(x, y, w * .45, Math.random() < .5 ? -1 : 1); } g.push([p, w]); }; jalar(x, 0, 3, 0); };
  canvasLoop(c, () => ({}), (ctx, c, s, d, t) => { if (t - last > 2600) { last = t; sambar(c.width * (.2 + Math.random() * .6), d); }
    ctx.clearRect(0, 0, c.width, c.height); if (a <= 0) return; ctx.fillStyle = `rgba(190,205,255,${a * .12})`; ctx.fillRect(0, 0, c.width, c.height);
    ctx.lineJoin = 'round'; g.forEach(([p, w]) => [[w * 5, `rgba(130,160,255,${a * .25})`], [w, `rgba(245,248,255,${a})`]].forEach(([l, f]) => { ctx.lineWidth = l * d; ctx.strokeStyle = f; ctx.beginPath(); p.forEach((q, i) => i ? ctx.lineTo(...q) : ctx.moveTo(...q)); ctx.stroke(); })); a -= .022; });
  on(c.closest('.demo'), 'click', e => { const r = rel(c, e), d = c.width / r.w; last = performance.now(); sambar(r.x * d, d); }); })();

/* teks zarah */
(() => { const c = $('[data-cv=zarah]'); let m = null, last = 0;
  canvasLoop(c, (c, d) => { const x = c.getContext('2d', { willReadFrequently: true }); x.clearRect(0, 0, c.width, c.height); x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `900 ${Math.min(c.width / 3.7, c.height * .6)}px system-ui`; x.fillText('HELLO', c.width / 2, c.height / 2);
    const g = x.getImageData(0, 0, c.width, c.height).data, s = Math.round(3.2 * d), p = []; for (let y = 0; y < c.height; y += s) for (let u = 0; u < c.width; u += s) if (g[(y * c.width + u) * 4 + 3] > 128) p.push({ X: u, Y: y, x: Math.random() * c.width, y: Math.random() * c.height, a: 0, b: 0 }); return p; },
    (ctx, c, p, d, t) => { ctx.clearRect(0, 0, c.width, c.height); if (t - last > 4500) { last = t; p.forEach(q => { q.a += (Math.random() - .5) * 46 * d; q.b += (Math.random() - .5) * 46 * d; }); }
      p.forEach(q => { q.a += (q.X - q.x) * .03; q.b += (q.Y - q.y) * .03; if (m) { const dx = q.x - m.x * d, dy = q.y - m.y * d, l = Math.hypot(dx, dy) || 1; if (l < 34 * d) { q.a += dx / l * 3 * d; q.b += dy / l * 3 * d; } }
        q.a *= .84; q.b *= .84; q.x += q.a; q.y += q.b; ctx.fillStyle = `hsl(${40 + q.X / c.width * 300} 95% 66%)`; ctx.fillRect(q.x, q.y, 2.3 * d, 2.3 * d); }); });
  const k = c.closest('.demo'); on(k, 'pointermove', e => m = rel(c, e)); on(k, 'pointerdown', e => m = rel(c, e)); on(k, 'pointerleave', () => m = null); })();

/* spirograf */
canvasLoop($('[data-cv=spiro]'), () => ({ t: 0, k: 0 }), (ctx, c, s, d) => { const B = [[96, 36, 52], [105, 30, 64], [96, 52, 44], [100, 64, 58]][s.k % 4], z = c.height / 2 / (B[0] - B[1] + B[2]) * .94, f = t => { const a = B[0] - B[1]; return [c.width / 2 + (a * Math.cos(t) + B[2] * Math.cos(a / B[1] * t)) * z, c.height / 2 + (a * Math.sin(t) - B[2] * Math.sin(a / B[1] * t)) * z]; };
  if (!s.t) ctx.clearRect(0, 0, c.width, c.height); ctx.lineWidth = 1.4 * d; ctx.lineCap = 'round';
  for (let i = 0; i < 14 && s.t < 101; i++) { ctx.strokeStyle = `hsl(${s.k * 70 + s.t * 3} 78% 46%)`; ctx.beginPath(); ctx.moveTo(...f(s.t)); s.t += .025; ctx.lineTo(...f(s.t)); ctx.stroke(); }
  if (s.t >= 101 && (s.r = (s.r || 0) + 1) > 90) { s.t = s.r = 0; s.k++; } });

/* pokok fraktal */
(() => { const c = $('[data-cv=pokok]'), st = canvasLoop(c, () => ({ t: 0, r: Array.from({ length: 40 }, () => Math.random()) }), (ctx, c, s, d, t) => { ctx.clearRect(0, 0, c.width, c.height); s.t = Math.min(10, s.t + .05); ctx.lineCap = 'round';
    (function dahan(x, y, l, a, n, i) { const k = Math.max(0, Math.min(1, s.t - n)); if (!k) return; const u = x + Math.cos(a) * l * k, v = y + Math.sin(a) * l * k;
      ctx.strokeStyle = n < 6 ? '#5b3a22' : '#7a5a2c'; ctx.lineWidth = Math.max(.8, 9 - n * 1.1) * d; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(u, v); ctx.stroke();
      if (n > 7) { ctx.fillStyle = `hsl(${88 + s.r[i % 40] * 52} 58% ${36 + s.r[(i + 7) % 40] * 16}%)`; ctx.beginPath(); ctx.arc(u, v, 4.2 * d * k, 0, 7); ctx.fill(); return; }
      const g = Math.sin(t / 1100 + n) * .03; dahan(u, v, l * (.72 + s.r[i % 40] * .12), a - .28 - s.r[(i + 3) % 40] * .3 + g, n + 1, i * 2); dahan(u, v, l * (.7 + s.r[(i + 5) % 40] * .14), a + .26 + s.r[(i + 9) % 40] * .3 + g, n + 1, i * 2 + 1);
    })(c.width / 2, c.height, c.height * .23, -Math.PI / 2, 0, 1); });
  on(c.closest('.demo'), 'click', () => { const s = st(); s.t = 0; s.r = s.r.map(() => Math.random()); }); })();

/* fraktal Julia */
(() => { const c = $('#julia'), gl = c.getContext('webgl'); if (!gl) return;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; }, p = gl.createProgram();
  gl.attachShader(p, sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'));
  gl.attachShader(p, sh(gl.FRAGMENT_SHADER, 'precision highp float;uniform float t;uniform vec2 r;void main(){vec2 z=(gl_FragCoord.xy-r*.5)/r.y*2.1;vec2 c=vec2(-.765+.035*cos(t),.14+.06*sin(t*1.3));float n=0.;for(int i=0;i<90;i++){z=vec2(z.x*z.x-z.y*z.y,2.*z.x*z.y)+c;if(dot(z,z)>16.)break;n+=1.;}float s=n>89.?0.:n+1.-log2(log2(dot(z,z))*.5);vec3 q=n>89.?vec3(.03,0.,.1):.5+.5*cos(.17*s+vec3(3.6,4.6,5.7));gl_FragColor=vec4(q,1.);}'));
  gl.linkProgram(p); gl.useProgram(p); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  const ut = gl.getUniformLocation(p, 't'), ur = gl.getUniformLocation(p, 'r'), saiz = () => { fit(c); gl.viewport(0, 0, c.width, c.height); }; saiz(); loops.push(saiz);
  (function gelung(m) { if (isShown(c)) { gl.uniform1f(ut, 2.1 + m / 3500); gl.uniform2f(ur, c.width, c.height); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); } requestAnimationFrame(gelung); })(0); })();

/* jubin Truchet */
(() => { const b = $('#truchet'), pusing = i => { i.n = (i.n || 0) + 1; i.style.rotate = i.n * 90 + 'deg'; };
  b.innerHTML = '<i></i>'.repeat(60); [...b.children].forEach((i, k) => { i.n = k * 7 % 5 % 2; i.style.rotate = i.n * 90 + 'deg'; });
  on(b, 'click', e => e.target.matches('i') && pusing(e.target)); setInterval(() => isShown(b) && pusing(b.children[Math.random() * 60 | 0]), 420); })();

/* sel Voronoi */
(() => { const L = 200, T = 125, k = document.createElement('canvas'); k.width = L; k.height = T; const x = k.getContext('2d'), g = x.createImageData(L, T), W = [[255, 176, 32], [255, 107, 107], [78, 205, 196], [255, 230, 109], [150, 120, 255], [255, 159, 243], [84, 160, 255]];
  canvasLoop($('[data-cv=voronoi]'), () => ({}), (ctx, c, s, d, t) => { const P = Array.from({ length: 14 }, (_, i) => [L * (.5 + .52 * Math.sin(t / 5200 * (1 + i % 3 * .3) + i * 2.4)), T * (.5 + .52 * Math.cos(t / 4300 * (1 + i % 4 * .2) + i * 1.7))]);
    for (let i = 0, y = 0; y < T; y++) for (let u = 0; u < L; u++, i += 4) { let a = 1e9, b = 1e9, q = 0; for (let j = 0; j < 14; j++) { const e = (u - P[j][0]) ** 2 + (y - P[j][1]) ** 2; if (e < a) { b = a; a = e; q = j; } else if (e < b) b = e; }
      const z = Math.min(1, Math.max(0, (Math.sqrt(b) - Math.sqrt(a) - 1) / 2)), w = W[q % 7]; g.data[i] = 43 + (w[0] - 43) * z; g.data[i + 1] = 16 + (w[1] - 16) * z; g.data[i + 2] = 85 + (w[2] - 85) * z; g.data[i + 3] = 255; }
    x.putImageData(g, 0, 0); ctx.drawImage(k, 0, 0, c.width, c.height); }); })();

/* labirin */
canvasLoop($('[data-cv=sesat]'), (c, d) => { const n = Math.max(7, Math.round(c.width / (17 * d))), m = Math.max(5, Math.round(c.height / (17 * d))); return { n, m, mula: 1 }; },
  (ctx, c, s, d) => { const { n, m } = s, w = c.width / n, h = c.height / m, pos = i => [(i % n + .5) * w, ((i / n | 0) + .5) * h];
    if (s.mula) { Object.assign(s, { mula: 0, v: new Uint8Array(n * m), j: [0], r: 0 }); s.v[0] = 1; ctx.fillStyle = '#16324f'; ctx.fillRect(0, 0, c.width, c.height); }
    ctx.lineCap = 'square'; const i = s.j.at(-1); if (i === undefined) { if (++s.r > 110) s.mula = 1; return; }
    const pilih = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([a, b]) => { const x = i % n + a, y = (i / n | 0) + b; return x >= 0 && y >= 0 && x < n && y < m ? y * n + x : -1; }).filter(k => k >= 0 && !s.v[k]);
    const k = pilih.length ? pilih[Math.random() * pilih.length | 0] : s.j.at(-2), undur = !pilih.length; if (undur) s.j.pop(); else { s.v[k] = 1; s.j.push(k); } if (k === undefined) return;
    ctx.strokeStyle = undur ? '#fdf6e3' : '#ff8a5b'; ctx.lineWidth = Math.min(w, h) * .58; ctx.beginPath(); ctx.moveTo(...pos(i)); ctx.lineTo(...pos(k)); ctx.stroke(); });

/* titik halftone */
(() => { const c = $('[data-cv=titik]'); let m = null;
  canvasLoop(c, c => ({ x: c.width / 2, y: c.height / 2 }), (ctx, c, s, d, t) => { ctx.clearRect(0, 0, c.width, c.height); const X = m ? m.x * d : c.width * (.5 + .36 * Math.sin(t / 1500)), Y = m ? m.y * d : c.height * (.5 + .34 * Math.cos(t / 1100)); s.x += (X - s.x) * .12; s.y += (Y - s.y) * .12;
    ctx.fillStyle = '#fff3e0'; const g = 13 * d; ctx.beginPath(); for (let y = g / 2; y < c.height; y += g) for (let x = g / 2; x < c.width; x += g) { const r = Math.max(1.2, 7.4 - Math.hypot(x - s.x, y - s.y) / (13 * d)) * d; ctx.moveTo(x + r, y); ctx.arc(x, y, r, 0, 7); } ctx.fill(); });
  const k = c.closest('.demo'); on(k, 'pointermove', e => m = rel(c, e)); on(k, 'pointerleave', () => m = null); })();

/* bukit berlapis */
canvasLoop($('[data-cv=bukit]'), () => ({}), (ctx, c, s, d, t) => { ctx.clearRect(0, 0, c.width, c.height); ctx.fillStyle = '#fff1d0'; ctx.beginPath(); ctx.arc(c.width * .72, c.height * .34, 21 * d, 0, 7); ctx.fill();
  ['#e99a86', '#c46f7b', '#8b4a6f', '#54305c', '#2b1a40'].forEach((w, i) => { ctx.fillStyle = w; ctx.beginPath(); ctx.moveTo(0, c.height);
    for (let x = 0; x <= c.width + 6; x += 6) { const u = x / d + t * .006 * (i + 1) ** 1.6 + i * 300; ctx.lineTo(x, c.height * (.44 + i * .125) + (Math.sin(u * .018) * 13 + Math.sin(u * .041 + i) * 6 + (i > 2 ? Math.abs(Math.sin(u * .21)) * -5 : 0)) * d); }
    ctx.lineTo(c.width, c.height); ctx.fill(); }); });

/* low poly */
canvasLoop($('[data-cv=poli]'), (c, d) => { const n = Math.ceil(c.width / (34 * d)) + 1, m = Math.ceil(c.height / (34 * d)) + 1; return { n, p: Array.from({ length: n * m }, (_, i) => [(i % n + (Math.random() - .5) * .7) * c.width / (n - 1), ((i / n | 0) + (Math.random() - .5) * .7) * c.height / (m - 1), Math.random() * 7]) }; },
  (ctx, c, { n, p }, d, t) => { const z = p.map(q => Math.sin(t / 900 + q[2])); ctx.lineWidth = d;
    p.forEach((_, i) => { if (i % n === n - 1 || i + n >= p.length) return; [[i, i + 1, i + n], [i + 1, i + n + 1, i + n]].forEach(f => { const l = (z[f[0]] - z[f[1]] + z[f[2]]) * 13, x = p[f[0]][0] / c.width;
      ctx.fillStyle = ctx.strokeStyle = `hsl(${190 + x * 70} 78% ${44 + l}%)`; ctx.beginPath(); f.forEach((k, a) => { const [u, v] = p[k], X = i % n === 0 && u < 20 * d && a !== 1 ? u - 20 * d : u; a ? ctx.lineTo(X, v) : ctx.moveTo(X, v); }); ctx.closePath(); ctx.fill(); ctx.stroke(); }); }); });

/* plasma ASCII */
(() => { const p = $('#ascii'), A = ' .:-=+*#%@'; let last = 0;
  (function gelung(t) { if (t - last > 70 && isShown(p)) { last = t; const n = Math.ceil(p.parentNode.clientWidth / 6.2), m = Math.ceil(p.parentNode.clientHeight / 9); let o = '';
      for (let y = 0; y < m; y++) { for (let x = 0; x < n; x++) o += A[(Math.sin(x * .16 + t / 700) + Math.sin(y * .34 - t / 900) + Math.sin(Math.hypot(x - n / 2, (y - m / 2) * 2) * .2 - t / 500) + 3) / 6.01 * 10 | 0]; o += '\n'; } p.textContent = o; } requestAnimationFrame(gelung); })(0); })();

/* bunga matahari */
canvasLoop($('[data-cv=matahari]'), () => ({}), (ctx, c, s, d, t) => { ctx.clearRect(0, 0, c.width, c.height); const k = Math.sin(t / 5000), g = 2.39996 + k * k * k * .018, z = c.height / 2 / Math.sqrt(330) * .96;
  for (let i = 1; i < 330; i++) { const a = i * g, r = Math.sqrt(i) * z; ctx.fillStyle = `hsl(${48 - i * .09} 96% ${70 - i * .09}%)`; ctx.beginPath(); ctx.arc(c.width / 2 + Math.cos(a) * r, c.height / 2 + Math.sin(a) * r, (1.1 + i * .006) * d, 0, 7); ctx.fill(); } });

/* papan split-flap */
(() => { const p = $('#papan'), D = ['IPOH  ', 'LANGKA', 'KUCHIN', 'PENANG', 'TAWAU '], A = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ'; let k = 0; p.innerHTML = '<i> </i>'.repeat(6);
  const f = [...p.children], papar = () => { const s = D[k++ % D.length]; f.forEach((e, i) => { let n = 5 + i * 4; (function selak() { if (n-- > 0) { e.classList.add('sl'); e.textContent = A[Math.random() * 27 | 0]; setTimeout(selak, 62); } else { e.classList.remove('sl'); e.textContent = s[i]; } })(); }); };
  papar(); setInterval(() => isShown(p) && papar(), 4200); })();

/* jam tujuh segmen */
(() => { const j = $('#jam7'), S = ['1110111', '0010010', '1011101', '1011011', '0111010', '1101011', '1101111', '1010010', '1111111', '1111011'];
  const papar = () => { const t = new Date(), s = [t.getHours(), t.getMinutes(), t.getSeconds()].map(n => String(n).padStart(2, '0')); j.innerHTML = s.map(x => [...x].map(n => '<b>' + [...S[n]].map(v => `<u${v > 0 ? '' : ' class="x"'}></u>`).join('') + '</b>').join('')).join('<em></em>'); };
  papar(); setInterval(() => isShown(j) && papar(), 1000); })();

/* piksel ke gambar */
(() => { const c = $('#piksel'), x = c.getContext('2d'), g = new Image(); let n = 0;
  const lukis = p => { fit(c); const w = Math.max(6, c.width / p | 0), h = Math.max(4, c.height / p | 0), s = Math.max(c.width / g.width, c.height / g.height), a = c.width / s, b = c.height / s; x.imageSmoothingEnabled = p < 2; const k = document.createElement('canvas'); k.width = w; k.height = h; k.getContext('2d').drawImage(g, (g.width - a) / 2, (g.height - b) / 2, a, b, 0, 0, w, h); x.drawImage(k, 0, 0, c.width, c.height); };
  const ulang = () => { const aku = ++n, P = [64, 48, 36, 26, 18, 12, 8, 5, 3, 1]; let i = 0; (function langkah() { if (aku !== n) return; lukis(P[i]); if (++i < P.length) setTimeout(langkah, 150); })(); };
  g.onload = ulang; g.src = new URL('img/efek/seramik-kuning.webp', location.origin === 'null' || location.protocol === 'about:' ? 'https://kataloghtml.unisoc.cc/' : location.href).href; on(c, 'click', ulang); setInterval(() => isShown(c) && g.complete && g.width && ulang(), 5200); })();

/* mesin buah */
(() => { const b = $('#slot'), r = [...b.parentNode.querySelectorAll('span')], B = ['🍉', '🍌', '🥭', '🍍', '🥥', '🍒'];
  r.forEach(s => s.innerHTML = '<div>' + Array.from({ length: 25 }, (_, i) => `<i>${B[i % 6]}</i>`).join('') + '</div>');
  on(b, 'click', () => r.forEach((s, k) => { const d = s.firstChild, n = 18 + (Math.random() * 6 | 0); d.style.transition = 'none'; d.style.transform = `translateY(${-(d.n || 0) % 6 * 58}px)`; void d.offsetWidth; d.n = n; d.style.transition = `transform ${1 + k * .45}s cubic-bezier(.15,.8,.25,1.04)`; d.style.transform = `translateY(${-n * 58}px)`; })); })();

/* kad gores */
(() => { const c = $('#gores'), x = c.getContext('2d'); let d = 1, jalan = 0;
  const tutup = () => { d = fit(c); jalan = 0; c.style.opacity = 1; const g = x.createLinearGradient(0, 0, c.width, c.height); ['#b9c0c9', '#eef1f4', '#9aa3ae', '#dfe4e9'].forEach((w, i) => g.addColorStop(i / 3, w)); x.fillStyle = g; x.fillRect(0, 0, c.width, c.height); x.fillStyle = '#4a525c'; x.textAlign = 'center'; x.font = `700 ${18 * d}px system-ui`; x.fillText(document.documentElement.lang === 'en' ? 'Scratch here' : 'Gores di sini', c.width / 2, c.height / 2 + 6 * d); };
  const gores = e => { if (e.type === 'pointermove' && !e.buttons) return; const r = rel(c, e); x.globalCompositeOperation = 'destination-out'; x.lineWidth = 34 * d; x.lineCap = 'round'; x.beginPath(); if (e.type === 'pointerdown') { c.a = r.x * d; c.b = r.y * d; } x.moveTo(c.a, c.b); x.lineTo(r.x * d + .1, r.y * d); x.stroke(); jalan += Math.hypot(r.x * d - c.a, r.y * d - c.b); c.a = r.x * d; c.b = r.y * d; x.globalCompositeOperation = 'source-over';
    if (jalan > c.width * 2.4 && c.style.opacity === '1') { c.style.opacity = 0; setTimeout(tutup, 2600); } };
  tutup(); loops.push(tutup); on(c, 'pointerdown', gores); on(c, 'pointermove', gores); })();

/* visualizer muzik */
(() => { const c = $('#viz'), b = $('#vizb'); let ac, an, v, jam, n = 0, asal;
  const nota = (f, t, l, j, k) => { const o = ac.createOscillator(), g = ac.createGain(); o.type = j; o.frequency.value = f; g.gain.setValueAtTime(k, t); g.gain.exponentialRampToValueAtTime(.001, t + l); o.connect(g).connect(an); o.start(t); o.stop(t + l); };
  const henti = () => { clearInterval(jam); jam = 0; b.textContent = asal; b.classList.remove('kecil'); };
  on(b, 'click', () => { if (jam) return henti(); asal = b.textContent; ac = ac || new AudioContext(); ac.resume(); if (!an) { an = ac.createAnalyser(); an.fftSize = 128; an.smoothingTimeConstant = .8; an.connect(ac.destination); v = new Uint8Array(64); }
    b.textContent = '■'; b.classList.add('kecil'); const M = [262, 330, 392, 523, 440, 392, 330, 294]; jam = setInterval(() => { if (!isShown(c)) return henti(); const t = ac.currentTime; nota(M[n % 8], t, .32, 'triangle', .16); if (n % 4 === 0) nota(M[(n >> 2) % 8] / 4, t, .6, 'sawtooth', .07); if (n % 2) nota(M[(n * 3) % 8] * 2, t, .16, 'square', .025); n++; }, 190); });
  canvasLoop(c, () => ({}), (ctx, c, s, d, t) => { ctx.clearRect(0, 0, c.width, c.height); if (an) an.getByteFrequencyData(v); const N = 30, w = c.width / N;
    for (let i = 0; i < N; i++) { const h = Math.max(4 * d, jam ? v[i + 1] / 255 * c.height * .9 : (Math.sin(t / 600 + i * .4) + 1.2) * 9 * d); ctx.fillStyle = `hsl(${190 + i * 5} 90% 62%)`; ctx.fillRect(i * w + w * .15, c.height - h, w * .7, h); } }); })();

/* piano mini */
(() => { const p = $('#piano'); let ac; const N = [['C', 261.6], ['D', 293.7], ['E', 329.6], ['F', 349.2], ['G', 392], ['A', 440], ['B', 493.9]];
  const main = i => { const b = p.children[i]; if (!b) return; ac = ac || new AudioContext(); ac.resume(); const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime; o.type = 'triangle'; o.frequency.value = N[i][1]; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.3, t + .012); g.gain.exponentialRampToValueAtTime(.0001, t + .9); o.connect(g).connect(ac.destination); o.start(); o.stop(t + .95); b.classList.add('on'); setTimeout(() => b.classList.remove('on'), 160); };
  p.innerHTML = N.map(([n]) => `<button type="button" aria-label="${n}">${n}</button>`).join(''); [...p.children].forEach((b, i) => { on(b, 'pointerdown', () => main(i)); on(b, 'click', e => e.detail || main(i)); });
  on(document, 'keydown', e => { const i = 'asdfghj'.indexOf(e.key); if (i >= 0 && !e.repeat && p.matches(':focus-within, :hover')) main(i); }); })();

/* butang berbunyi */
(() => { const k = $('.q42'); let ac; const B = { tik: [[1400, 900, .04]], pop: [[300, 900, .09]], siap: [[523, 523, .12], [784, 784, .22]] };
  on(k, 'click', e => { const b = e.target.closest('button'); if (!b) return; ac = ac || new AudioContext(); ac.resume(); let t = ac.currentTime;
    B[b.dataset.n].forEach(([a, z, l]) => { const o = ac.createOscillator(), g = ac.createGain(); o.frequency.setValueAtTime(a, t); o.frequency.exponentialRampToValueAtTime(z, t + l); g.gain.setValueAtTime(.25, t); g.gain.exponentialRampToValueAtTime(.001, t + l); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + l); t += l * .8; }); }); })();

/* baca kuat */
(() => { const p = $('#bacap'), b = $('#bacab'); let jam = 0;
  const serlah = (s, i) => { p.replaceChildren(); let n = 0; s.split(' ').forEach((w, k) => { if (k) p.append(' '); if (i >= n && i < n + w.length + 1) { const m = document.createElement('mark'); m.textContent = w; p.append(m); } else p.append(w); n += w.length + 1; }); };
  on(b, 'click', () => { const s = p.textContent, habis = () => { clearInterval(jam); p.textContent = s; }; clearInterval(jam); let dengar = false;
    const S = window.speechSynthesis, u = S && new SpeechSynthesisUtterance(s); if (S) { S.cancel(); u.lang = document.documentElement.lang === 'en' ? 'en-US' : 'ms-MY'; u.rate = .9; u.onboundary = e => { dengar = true; serlah(s, e.charIndex); }; u.onend = habis; S.speak(u); }
    let i = 0; jam = setInterval(() => { if (dengar) return clearInterval(jam); if (i < 0) return habis(); serlah(s, i); i = s.indexOf(' ', i) + 1 || -1; }, 420); }); })();

/* condong telefon */
(() => { const k = $('#condong'), b = $('#condongb'), g = (x, y) => [...k.children].forEach((i, n) => i.style.transform = `translate(${x * (n + 1) * 15}px,${y * (n + 1) * 10}px)`), had = v => Math.max(-1, Math.min(1, v));
  on(k.parentNode, 'pointermove', e => { const r = rel(k, e); g(r.x / r.w * 2 - 1, r.y / r.h * 2 - 1); });
  on(b, 'click', async () => { const D = window.DeviceOrientationEvent; if (D && D.requestPermission && await D.requestPermission().catch(() => 'denied') !== 'granted') return; on(window, 'deviceorientation', e => e.gamma !== null && g(had(e.gamma / 30), had((e.beta - 40) / 30))); b.hidden = true; }); })();

/* huruf gugur */
(() => { const b = $('#gugur'); b.innerHTML = [...b.textContent].map(h => `<span>${h}</span>`).join('');
  const jatuh = () => [...b.children].forEach((h, i) => { const r = (Math.random() - .5) * 150, y = b.parentNode.clientHeight / 2 - 2; h.getAnimations().forEach(a => a.cancel());
    h.animate([{ translate: '0 0', rotate: '0deg', easing: 'cubic-bezier(.5,0,.9,.6)' }, { translate: `${r / 9}px ${y}px`, rotate: r + 'deg', offset: .22, easing: 'ease-out' }, { translate: `${r / 7}px ${y - 20}px`, rotate: r * 1.15 + 'deg', offset: .31, easing: 'ease-in' }, { translate: `${r / 6}px ${y}px`, rotate: r * 1.25 + 'deg', offset: .4 }, { translate: `${r / 6}px ${y}px`, rotate: r * 1.25 + 'deg', offset: .7, easing: 'cubic-bezier(.3,1.5,.5,1)' }, { translate: '0 0', rotate: '0deg' }], { duration: 2200, delay: i * 90 }); });
  on(b.parentNode, 'click', jatuh); setInterval(() => isShown(b) && jatuh(), 5000); })();

/* coverflow */
(() => { const k = $('#cf'), A = [['🌴', '#2a9d8f'], ['🌙', '#3d348b'], ['🔥', '#e76f51'], ['🌊', '#0077b6'], ['🍋', '#ffd60a'], ['🌸', '#ff8fab'], ['⚡', '#7209b7']]; let p = 3;
  k.innerHTML = A.map(([e, w], i) => `<button type="button" aria-label="Album ${i + 1}" style="background:${w}">${e}</button>`).join('');
  const susun = () => [...k.children].forEach((b, i) => { const n = i - p, s = Math.sign(n); b.style.transform = n ? `translateX(${s * (52 + Math.abs(n) * 24)}px) translateZ(${-60 - Math.abs(n) * 14}px) rotateY(${-s * 58}deg)` : 'translateZ(20px)'; b.style.zIndex = 9 - Math.abs(n); });
  on(k, 'click', e => { const i = [...k.children].indexOf(e.target.closest('button')); if (i >= 0) { p = i; susun(); } }); susun(); })();

/* sfera perkataan */
(() => { const k = $('#sfera'), W = 'HTML CSS JS PHP SQL React Vue Git API JSON SVG WebGL Node Python Figma Canvas Grid Flex'.split(' '); let a = .006, b = .003;
  const P = W.map((w, i) => { const s = document.createElement('span'), y = 1 - 2 * (i + .5) / W.length, r = Math.sqrt(1 - y * y), t = i * 2.39996; s.textContent = w; k.append(s); return { s, x: Math.cos(t) * r, y, z: Math.sin(t) * r }; });
  on(k.parentNode, 'pointermove', e => { const r = rel(k.parentNode, e); a = (r.x / r.w - .5) * .05; b = (r.y / r.h - .5) * -.05; });
  (function pusing() { if (isShown(k)) { const R = k.parentNode.clientHeight * .4; P.forEach(q => { let x = q.x * Math.cos(a) + q.z * Math.sin(a), z = q.z * Math.cos(a) - q.x * Math.sin(a), y = q.y * Math.cos(b) - z * Math.sin(b); z = z * Math.cos(b) + q.y * Math.sin(b); q.x = x; q.y = y; q.z = z;
      q.s.style.transform = `translate(${x * R * 1.5}px,${y * R}px) scale(${.75 + (z + 1) * .28})`; q.s.style.opacity = .25 + (z + 1) * .375; }); } requestAnimationFrame(pusing); })(); })();

/* foil hologram */
(() => { const k = $('#foil'), p = k.parentNode; let m = 0; const g = (x, y) => { k.style.setProperty('--x', x * 100 + '%'); k.style.setProperty('--y', y * 100 + '%'); k.style.transform = `rotateY(${(x - .5) * 44}deg) rotateX(${(.5 - y) * 32}deg)`; };
  on(p, 'pointermove', e => { const r = rel(p, e); m = performance.now(); g(r.x / r.w, r.y / r.h); });
  (function diam(t) { if (isShown(k) && t - m > 1500) g(.5 + Math.sin(t / 1100) * .4, .5 + Math.cos(t / 1500) * .35); requestAnimationFrame(diam); })(0); })();

/* kanta pembesar */
(() => { const k = $('#kanta'), p = k.parentNode, g = p.querySelector('img'), Z = 2.4; let m = 0;
  const gerak = (x, y) => { const w = p.clientWidth, h = p.clientHeight, s = Math.max(w / (g.naturalWidth || 560), h / (g.naturalHeight || 379)), a = (g.naturalWidth || 560) * s, b = (g.naturalHeight || 379) * s; k.style.backgroundImage = `url("${g.src}")`; k.style.backgroundSize = `${a * Z}px ${b * Z}px`; k.style.backgroundPosition = `${39 - (x + (a - w) / 2) * Z}px ${39 - (y + (b - h) / 2) * Z}px`; k.style.transform = `translate(${x - 43}px,${y - 43}px)`; };
  on(p, 'pointermove', e => { const r = rel(p, e); m = performance.now(); gerak(r.x, r.y); });
  (function diam(t) { if (isShown(k) && (!m || t - m > 2000)) gerak(p.clientWidth * (.5 + Math.sin(t / 1700) * .3), p.clientHeight * (.76 + Math.cos(t / 1300) * .1)); requestAnimationFrame(diam); })(0); })();

/* sinar-X */
(() => { const k = $('#sinar'), p = k.parentNode; let m = 0; const g = (x, y) => { k.style.setProperty('--x', x + 'px'); k.style.setProperty('--y', y + 'px'); };
  on(p, 'pointermove', e => { const r = rel(p, e); m = performance.now(); g(r.x, r.y); });
  (function diam(t) { if (isShown(k) && (!m || t - m > 2000)) g(p.clientWidth * (.5 + Math.cos(t / 1500) * .34), p.clientHeight * (.5 + Math.sin(t / 1900) * .24)); requestAnimationFrame(diam); })(0); })();

/* jubin terbalik */
(() => { const k = $('#jubin'), dasar = location.protocol === 'about:' || location.origin === 'null' ? 'https://kataloghtml.unisoc.cc/' : '', G = ['img/efek/seramik-kuning.webp', 'img/efek/seramik-biru.webp'];
  k.innerHTML = Array.from({ length: 28 }, (_, i) => { const x = i % 7, y = i / 7 | 0, g = s => `<i><img src="${dasar + s}" alt="" style="left:${-x * 100}%;top:${-y * 100}%"></i>`; return `<div style="transition-delay:${(x + y) * 55}ms">${G.map(g).join('')}</div>`; }).join('');
  const tukar = () => k.classList.toggle('blk'); on(k, 'click', tukar); setInterval(() => isShown(k) && tukar(), 3600); })();

/* dock membesar */
(() => { const k = $('#dock'), B = [...k.children], set = x => B.forEach(b => { const s = x === null ? 1 : 1 + Math.max(0, 1 - Math.abs(x - (b.offsetLeft + 20)) / 84) * .75; b.style.transform = `scale(${s})`; b.style.margin = `0 ${(s - 1) * 15}px`; });
  on(k, 'pointermove', e => set(rel(k, e).x)); on(k, 'pointerdown', e => set(rel(k, e).x)); on(k, 'pointerleave', () => set(null)); })();

/* kad dileret */
(() => { const k = $('#leret'), A = [['🍜', '#fff'], ['🍕', '#ffe066'], ['🍣', '#bde0fe'], ['🌮', '#caffbf']]; let n = 0;
  const atas = () => k.lastChild, tambah = () => { const b = document.createElement('b'), [e, w] = A[n++ % 4]; b.textContent = e; b.style.background = w; b.style.transform = 'scale(.92) translateY(8px)'; k.prepend(b); return b; };
  const sedia = () => { const b = atas(); b.style.transform = 'none'; b.tabIndex = 0; }, buang = s => { const b = atas(), f = document.activeElement === b; b.style.transform = `translateX(${s * 260}px) rotate(${s * 30}deg)`; setTimeout(() => { b.remove(); tambah(); sedia(); if (f) atas().focus(); }, 240); };
  tambah(); tambah(); tambah(); sedia(); let x0 = null, dx = 0;
  on(k, 'pointerdown', e => { if (e.target !== atas()) return; x0 = e.clientX; dx = 0; e.target.setPointerCapture(e.pointerId); e.target.style.transition = 'none'; });
  on(k, 'pointermove', e => { if (x0 === null) return; dx = e.clientX - x0; atas().style.transform = `translateX(${dx}px) rotate(${dx / 9}deg)`; });
  ['pointerup', 'pointercancel'].forEach(v => on(k, v, () => { if (x0 === null) return; x0 = null; atas().style.transition = ''; Math.abs(dx) > 55 ? buang(Math.sign(dx)) : atas().style.transform = 'none'; }));
  on(k, 'keydown', e => { const s = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (s) { e.preventDefault(); buang(s); } }); })();

/* tekan tahan */
(() => { const b = $('#tahan'), s = b.firstChild, asal = s.textContent; let j = 0;
  const mula = () => { if (b.classList.contains('ok') || j) return; b.classList.add('tk'); j = setTimeout(() => { j = 0; b.classList.replace('tk', 'ok'); const t = s.textContent; s.textContent = '✓'; setTimeout(() => { b.classList.remove('ok'); s.textContent = t || asal; }, 1400); }, 1100); }, lepas = () => { clearTimeout(j); j = 0; b.classList.remove('tk'); };
  on(b, 'pointerdown', mula); ['pointerup', 'pointerleave', 'pointercancel', 'blur'].forEach(v => on(b, v, lepas)); on(b, 'keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); mula(); } }); on(b, 'keyup', lepas); on(b, 'contextmenu', e => e.preventDefault()); })();

/* geser untuk sahkan */
(() => { const k = $('#geser'), b = k.querySelector('button'); let x0 = null, p = 0; const set = v => { p = Math.max(0, Math.min(100, v)); k.style.setProperty('--p', p); b.setAttribute('aria-valuenow', Math.round(p)); };
  const habis = () => { if (p > 92) { set(100); k.classList.add('ok'); b.textContent = '✓'; setTimeout(() => { k.classList.remove('ok'); b.textContent = '→'; set(0); }, 1600); } else set(0); };
  on(b, 'pointerdown', e => { if (k.classList.contains('ok')) return; x0 = e.clientX; b.setPointerCapture(e.pointerId); }); on(b, 'pointermove', e => x0 !== null && set((e.clientX - x0) / 1.52)); ['pointerup', 'pointercancel'].forEach(v => on(b, v, () => { if (x0 === null) return; x0 = null; habis(); }));
  on(b, 'keydown', e => { const s = { ArrowRight: 10, ArrowLeft: -10 }[e.key]; if (s) { e.preventDefault(); set(p + s); if (p >= 100) habis(); } }); })();
