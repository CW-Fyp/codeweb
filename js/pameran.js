/* pameran.html: video main bila kelihatan, pilihan meredupkan yang lain, salin kod dan prompt */
(function () {
  const $ = s => document.querySelector(s), kurang = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection || {}).saveData, st = $('#pm-st');
  const main = v => { if (!v.src && v.dataset.src) v.src = v.dataset.src; v.play().catch(() => {}); };
  if (kurang) { $('#pm-hv').removeAttribute('autoplay'); $('#pm-hv').pause(); }
  else { const io = new IntersectionObserver(E => E.forEach(e => e.isIntersecting ? main(e.target) : e.target.pause()), { rootMargin: '80px', threshold: .15 }); document.querySelectorAll('.pm video').forEach(v => io.observe(v)); }
  const B = [...document.querySelectorAll('.pm-p button')], G = $('.pm-g');
  B.forEach(b => b.onclick = () => {
    const on = b.getAttribute('aria-pressed') !== 'true'; B.forEach(x => x.setAttribute('aria-pressed', x === b && on)); G.classList.toggle('pilih', on);
    G.querySelectorAll('.ky').forEach(k => k.classList.toggle('kena', on && k.dataset.k === b.dataset.k));
    if (on) G.querySelector('.kena').scrollIntoView({ behavior: kurang ? 'auto' : 'smooth', block: 'start' });
  });
  let m; const kata = s => { st.textContent = s; clearTimeout(m); m = setTimeout(() => st.textContent = '', 2600); };
  /* buang bahagian CodeWeb supaya kod berdiri sendiri; Three.js terus dimuat dari CodeWeb */
  const bersih = h => h.replace(/<!--cw-->[\s\S]*?<!--\/cw-->\n?/g, '').replace(' — CodeWeb Pameran', '').replace('src="aset/three.js"', 'src="https://kataloghtml.unisoc.cc/pameran/aset/three.js"');
  G.addEventListener('click', async e => {
    const b = e.target.closest('[data-kod],[data-prompt]'); if (!b) return;
    /* ClipboardItem dengan janji: Safari menolak salinan yang dibuat selepas fetch */
    const teks = b.dataset.prompt ? Promise.resolve(PAMERAN[b.dataset.prompt]) : fetch(`pameran/${b.dataset.kod}.html`).then(r => r.text()).then(bersih);
    try { await navigator.clipboard.write([new ClipboardItem({ 'text/plain': teks.then(x => new Blob([x], { type: 'text/plain' })) })]); kata(b.dataset.prompt ? 'Prompt disalin. Tampal dalam Claude.' : 'Kod disalin. Simpan sebagai index.html.'); }
    catch { kata('Tidak dapat menyalin. Muat turun ZIP.'); }
  });
})();
