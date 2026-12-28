/* Pembina Laman: pilih blok → sunting dalam pratonton → muat turun satu fail HTML tanpa JavaScript.
   Tanda dalam templat blok: data-e = teks boleh ubah, data-g = tempat gambar, data-nama = nama laman, data-wa = pautan WhatsApp.
   Teks pengguna sentiasa dimasukkan sebagai textContent, dan pratonton tidak menjalankan skrip (sandbox). */
(function () {
  const $ = s => document.querySelector(s), KUNCI = 'bina-laman';
  const EN = s => (window.I18N && I18N.en() ? I18N.html(s) : s);
  const gb = (n, c = '') => `<div class="gb ${c}" data-g role="img" aria-label="${n}"></div>`;
  const wa = t => `<a class="bt" data-wa href="#"><span data-e>${t}</span></a>`;
  const kad = (t, p) => `<div class="kd"><h3 data-e>${t}</h3><p data-e>${p}</p></div>`;
  const BLOK = {
    menu: ['Menu atas', 'Nama laman dan pautan', `<header class="mn"><a class="jn" href="#" data-nama></a><nav><a href="#tentang" data-e>Tentang</a><a href="#hubungi" data-e>Hubungi</a></nav></header>`],
    tengah: ['Tajuk di tengah', 'Tajuk besar dan butang', `<section class="hr tg"><h1 data-e>Tulis janji utama anda di sini</h1><p class="ld" data-e>Satu ayat yang menerangkan apa yang anda buat dan untuk siapa.</p>${wa('Tanya melalui WhatsApp')}</section>`],
    gambar: ['Tajuk dengan gambar', 'Teks di kiri, gambar di kanan', `<section class="hr dua"><div><h1 data-e>Sarapan panas, siap dalam 10 minit</h1><p class="ld" data-e>Pesan dahulu, ambil semasa lalu. Buka setiap hari kecuali Isnin.</p>${wa('Pesan sekarang')}</div>${gb('Gambar utama', 'tg4')}</section>`],
    warna: ['Tajuk berwarna penuh', 'Latar warna utama', `<section class="hr pn"><h1 data-e>Datang, belajar dan pulang dengan hasil</h1><p class="ld" data-e>Bengkel sehari untuk pemula. Tempat terhad.</p><a class="bt sb" data-wa href="#"><span data-e>Tempah tempat</span></a></section>`],
    tentang: ['Tentang kami', 'Cerita ringkas dan gambar', `<section class="dua" id="tentang">${gb('Gambar tentang kami', 'tg3')}<div><h2 data-e>Tentang kami</h2><p data-e>Ceritakan bagaimana semuanya bermula, dalam dua atau tiga ayat.</p><p data-e>Kemudian terangkan apa yang membuatkan pelanggan kembali.</p></div></section>`],
    ciri: ['Tiga kelebihan', 'Kad ringkas', `<section><h2 data-e>Kenapa pilih kami</h2><div class="gr">${kad('Cepat', 'Terangkan masa siap yang sebenar.')}${kad('Jelas', 'Terangkan cara harga dikira.')}${kad('Dekat', 'Sebut kawasan yang anda layan.')}</div></section>`],
    langkah: ['Cara ia berfungsi', 'Tiga langkah berturutan', `<section><h2 data-e>Tiga langkah sahaja</h2><ol class="lk"><li><h3 data-e>Hubungi kami</h3><p data-e>Beritahu apa yang anda perlukan.</p></li><li><h3 data-e>Terima sebut harga</h3><p data-e>Kami jawab pada hari yang sama.</p></li><li><h3 data-e>Kerja dimulakan</h3><p data-e>Anda terima kemas kini sehingga siap.</p></li></ol></section>`],
    senarai: ['Senarai harga', 'Menu atau servis', `<section><h2 data-e>Menu pilihan</h2><ul class="hg">${[['Nasi lemak ayam', 'RM0.00'], ['Laksa', 'RM0.00'], ['Roti bakar', 'RM0.00'], ['Kopi panas', 'RM0.00']].map(x => `<li><span data-e>${x[0]}</span><b data-e>${x[1]}</b></li>`).join('')}</ul></section>`],
    galeri: ['Galeri', 'Empat gambar', `<section><h2 data-e>Galeri</h2><div class="gl">${[1, 2, 3, 4].map(n => gb('Gambar galeri ' + n, 'tg1')).join('')}</div></section>`],
    angka: ['Angka penting', 'Tiga nombor besar', `<section class="ak"><div><b data-e>00</b><span data-e>projek siap</span></div><div><b data-e>00</b><span data-e>tahun pengalaman</span></div><div><b data-e>00</b><span data-e>pelanggan tetap</span></div></section>`],
    ulasan: ['Ulasan pelanggan', 'Ruang untuk ulasan sebenar', `<section class="ul"><blockquote data-e>Tampal ulasan sebenar pelanggan anda di sini, dengan izin mereka.</blockquote><p data-e>Nama pelanggan, tempat</p></section>`],
    soalan: ['Soalan lazim', 'Boleh dibuka dan ditutup', `<section><h2 data-e>Soalan lazim</h2>${[['Bagaimana cara menempah?', 'Hantar mesej WhatsApp dengan tarikh dan butiran.'], ['Berapa lama siap?', 'Tulis jangka masa sebenar di sini.'], ['Apa cara bayaran?', 'Senaraikan cara bayaran yang anda terima.']].map(x => `<details name="sl"><summary data-e>${x[0]}</summary><p data-e>${x[1]}</p></details>`).join('')}</section>`],
    waktu: ['Waktu & lokasi', 'Bila buka dan di mana', `<section class="dua"><div><h2 data-e>Waktu operasi</h2><ul class="hg"><li><span data-e>Selasa hingga Jumaat</span><b data-e>8 pagi – 5 petang</b></li><li><span data-e>Sabtu dan Ahad</span><b data-e>8 pagi – 2 petang</b></li><li><span data-e>Isnin</span><b data-e>Tutup</b></li></ul></div><div><h2 data-e>Lokasi</h2><p data-e>Tulis alamat penuh dan tanda tempat yang mudah dikenali.</p></div></section>`],
    ajak: ['Ajakan akhir', 'Butang WhatsApp', `<section class="hr pn" id="hubungi"><h2 data-e>Ada soalan? Mesej sahaja.</h2><a class="bt sb" data-wa href="#"><span data-e>Buka WhatsApp</span></a></section>`],
    kaki: ['Kaki laman', 'Nama dan hak cipta', `<footer class="kk"><b data-nama></b><p data-e>Tulis alamat, e-mel atau nombor pendaftaran perniagaan.</p></footer>`]
  };
  const SET = {
    kedai: ['Kedai makan', 'Warung Contoh', '#9a3412', ['menu', 'gambar', 'senarai', 'galeri', 'waktu', 'ajak', 'kaki']],
    servis: ['Servis', 'Servis Contoh', '#14532d', ['menu', 'tengah', 'ciri', 'langkah', 'ulasan', 'soalan', 'ajak', 'kaki']],
    portfolio: ['Portfolio', 'Nama Anda', '#1e3a8a', ['menu', 'tengah', 'galeri', 'tentang', 'angka', 'ajak', 'kaki']],
    acara: ['Acara', 'Bengkel Contoh', '#6b21a8', ['menu', 'warna', 'tentang', 'langkah', 'waktu', 'soalan', 'ajak', 'kaki']]
  };
  const WARNA = ['#14532d', '#0f766e', '#1e3a8a', '#6b21a8', '#9f1239', '#9a3412', '#ffc928', '#1f2937'];
  const FON = { kemas: 'system-ui,-apple-system,"Segoe UI",sans-serif', klasik: 'Georgia,"Times New Roman",serif', bulat: 'ui-rounded,"Arial Rounded MT Bold",Nunito,system-ui,sans-serif' };

  /* ---------- warna: tulisan mesti sentiasa boleh dibaca ---------- */
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const lum = c => c.map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4).reduce((a, v, i) => a + v * [.2126, .7152, .0722][i], 0);
  const beza = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + .05) / (y + .05); };
  const atas = h => (beza(rgb(h), [255, 255, 255]) >= beza(rgb(h), [17, 24, 39]) ? '#ffffff' : '#111827');
  const gelap = h => { let c = rgb(h); while (beza(c, [255, 255, 255]) < 5) c = c.map(v => Math.floor(v * .92)); return '#' + c.map(v => v.toString(16).padStart(2, '0')).join(''); };

  /* ---------- keadaan ---------- */
  let no = 0, S, lama = [], tunggu = false;
  const blokBaru = k => ({ id: ++no, k, t: {}, g: {} });
  const daripada = s => ({ nama: SET[s][1], wa: '', warna: SET[s][2], fon: 'kemas', bulat: 14, blok: SET[s][3].map(blokBaru) });
  const sah = d => d && typeof d.nama === 'string' && typeof d.wa === 'string' && /^#[0-9a-f]{6}$/i.test(d.warna) && FON[d.fon] && Number.isFinite(d.bulat) && Array.isArray(d.blok) && d.blok.every(b => BLOK[b.k] && b.t && b.g);
  function simpan() { try { localStorage.setItem(KUNCI, JSON.stringify(S)); } catch (e) { pesan('Gambar terlalu besar untuk disimpan dalam pelayar. Muat turun sekarang supaya kerja tidak hilang.'); } }
  function ingat() { lama.push(JSON.stringify(S)); if (lama.length > 30) lama.shift(); $('#undur').disabled = false; }
  function pesan(t) { $('#nota').textContent = window.I18N && I18N.en() ? I18N.tr(t) : t; }

  /* ---------- bina HTML ---------- */
  const css = () => `:root{--p:${S.warna};--pt:${atas(S.warna)};--pl:${gelap(S.warna)};--r:${S.bulat}px}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font:17px/1.6 ${FON[S.fon]};color:#1b2420;background:#fff}h1,h2,h3{line-height:1.15;text-wrap:balance;margin:0 0 .5em}h1{font-size:clamp(2.1rem,6vw,3.9rem)}h2{font-size:clamp(1.6rem,3.6vw,2.4rem)}h3{font-size:1.2rem}p{margin:0 0 1em;text-wrap:pretty}section,.mn,.kk{padding:clamp(48px,8vw,92px) max(20px,calc((100% - 1080px)/2))}a{color:var(--pl)}:focus-visible{outline:3px solid var(--pl);outline-offset:3px}
.mn{padding-block:14px;display:flex;flex-wrap:wrap;gap:4px 20px;align-items:center;justify-content:space-between}.jn{font-weight:800;font-size:1.2rem;text-decoration:none;color:inherit;padding:8px 0}.mn nav{display:flex;flex-wrap:wrap;gap:4px 20px}.mn nav a{padding:10px 0;text-decoration:none;font-weight:600;color:inherit}
.hr>*{max-width:46rem}.tg{text-align:center}.tg>*{margin-inline:auto}.ld{font-size:1.18rem}.pn{background:var(--p);color:var(--pt)}.bt{display:inline-flex;align-items:center;min-height:52px;padding:8px 26px;border-radius:var(--r);background:var(--p);color:var(--pt);font-weight:700;text-decoration:none}.sb{background:var(--pt);color:${atas(atas(S.warna))}}
.dua{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:clamp(24px,5vw,64px);align-items:center}.dua>*{max-width:none}.gb{width:100%;display:block;object-fit:cover;border-radius:var(--r);background:linear-gradient(135deg,var(--p),#d9e2dc)}.tg4{aspect-ratio:4/3}.tg3{aspect-ratio:3/2}.tg1{aspect-ratio:1}
.gr{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:18px}.kd{padding:24px;border-radius:var(--r);background:#f2f5f3}.kd p{margin:0}.lk{list-style:none;counter-reset:l;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:28px}.lk li{counter-increment:l}.lk li::before{content:counter(l);display:grid;place-items:center;width:44px;height:44px;margin-bottom:12px;border-radius:50%;background:var(--p);color:var(--pt);font-weight:800}
.hg{list-style:none;margin:0;padding:0;max-width:46rem}.hg li{display:flex;justify-content:space-between;gap:20px;padding:13px 0;border-bottom:1px solid #d5ddd8}.hg b{text-align:right}.gl{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(46%,220px),1fr));gap:12px}
.ak{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:24px;text-align:center}.ak b{display:block;font-size:clamp(2.4rem,6vw,3.6rem);line-height:1.1;color:var(--pl)}.ul{background:#f2f5f3;text-align:center}.ul blockquote{margin:0 auto 16px;max-width:44rem;font-size:clamp(1.25rem,3vw,1.7rem);line-height:1.4}.ul p{margin:0;font-weight:700}
details{border-bottom:1px solid #d5ddd8;max-width:46rem}summary{padding:16px 0;font-weight:700;cursor:pointer}.kk{padding-block:32px;border-top:1px solid #d5ddd8}.kk p{margin:6px 0 0}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}`;
  const pautanWa = () => { const n = S.wa.replace(/\D/g, '').replace(/^0/, '60'); return n.length > 8 ? 'https://wa.me/' + n : '#hubungi'; };
  function isiBlok(b, eksport) {
    const t = document.createElement('template'); t.innerHTML = EN(BLOK[b.k][2]);
    const r = t.content.firstElementChild;
    r.querySelectorAll('[data-e]').forEach((e, i) => { if (typeof b.t[i] === 'string') e.textContent = b.t[i]; if (eksport) e.removeAttribute('data-e'); else e.dataset.e = i; });
    r.querySelectorAll('[data-nama]').forEach(e => { e.textContent = S.nama; if (eksport) e.removeAttribute('data-nama'); });
    r.querySelectorAll('[data-wa]').forEach(e => { e.href = pautanWa(); if (eksport) e.removeAttribute('data-wa'); });
    r.querySelectorAll('[data-g]').forEach((e, i) => {
      let x = e;
      if (/^data:image\/(webp|jpeg|png);base64,[A-Za-z0-9+/=]+$/.test(b.g[i] || '')) { x = document.createElement('img'); x.src = b.g[i]; x.alt = e.getAttribute('aria-label'); x.className = e.className; x.setAttribute('data-g', ''); e.replaceWith(x); }
      if (eksport) x.removeAttribute('data-g'); else x.dataset.g = i;
    });
    if (!eksport) r.dataset.blok = b.id;
    return r;
  }
  function dokumen(eksport) {
    const w = document.createElement('div'); S.blok.forEach(b => w.append(isiBlok(b, eksport), '\n'));
    const p = w.querySelector('.ld,section p'), q = document.createElement('div'); q.textContent = S.nama;
    const kemas = s => { q.textContent = s; return q.innerHTML.replace(/"/g, '&quot;'); };
    return `<!DOCTYPE html>\n<html lang="${window.I18N && I18N.en() ? 'en' : 'ms'}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>${kemas(S.nama)}</title>\n<meta name="description" content="${kemas((p ? p.textContent : S.nama).slice(0, 160))}">\n<style>\n${css()}\n</style>${eksport ? '' : '<style>[data-e]{cursor:text;border-radius:4px}[data-e]:hover{outline:2px dashed currentColor;outline-offset:3px}[data-g]{cursor:pointer}[data-g]:hover{filter:brightness(.92)}</style>'}\n</head>\n<body>\n${w.innerHTML}</body>\n</html>\n`;
  }

  /* ---------- pratonton ---------- */
  const F = $('#pv');
  function lukis(skrol) {
    const y = skrol === undefined && F.contentWindow ? F.contentWindow.scrollY : 0;
    F.onload = () => { pasang(F.contentDocument); if (skrol) ke(skrol); else F.contentWindow.scrollTo({ top: y, behavior: 'instant' }); };
    F.srcdoc = dokumen(false);
    senarai(); simpan();
  }
  function ke(id) { const e = F.contentDocument.querySelector(`[data-blok="${id}"]`); if (e) F.contentWindow.scrollTo({ top: e.getBoundingClientRect().top + F.contentWindow.scrollY, behavior: 'instant' }); /* scrollIntoView turut menggerakkan halaman luar */ }
  function pasang(d) {
    d.querySelectorAll('[data-e]').forEach(e => { e.contentEditable = 'plaintext-only'; if (e.contentEditable !== 'plaintext-only') e.contentEditable = 'true'; e.spellcheck = false; });
    d.querySelectorAll('[data-g]').forEach(e => { e.tabIndex = 0; e.setAttribute('role', 'button'); });
    const cari = e => S.blok.find(b => b.id === +e.closest('[data-blok]').dataset.blok);
    d.addEventListener('focusin', () => { tunggu = true; });
    d.addEventListener('beforeinput', () => { if (tunggu) { ingat(); tunggu = false; } });
    d.addEventListener('input', e => { const x = e.target.closest('[data-e]'); if (x) { cari(x).t[x.dataset.e] = x.textContent; simpan(); } });
    d.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.closest('[data-e]')) { e.preventDefault(); e.target.blur(); } else if ((e.key === 'Enter' || e.key === ' ') && e.target.closest('[data-g]')) { e.preventDefault(); pilihGambar(cari(e.target), e.target.dataset.g); } });
    d.addEventListener('click', e => {
      if (e.target.closest('a')) e.preventDefault();
      if (e.target.closest('summary')) e.preventDefault(), e.target.closest('details').open = true;
      const g = e.target.closest('[data-g]'); if (g) pilihGambar(cari(g), g.dataset.g);
    });
  }
  function pilihGambar(b, i) {
    const f = $('#fail'); f.value = '';
    f.onchange = async () => {
      if (!f.files[0]) return;
      try {
        const m = await createImageBitmap(f.files[0]), k = Math.min(1, 1200 / Math.max(m.width, m.height)), c = document.createElement('canvas');
        c.width = Math.round(m.width * k); c.height = Math.round(m.height * k);
        const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(m, 0, 0, c.width, c.height);
        ingat(); b.g[i] = c.toDataURL('image/webp', .8); lukis();
      } catch (e) { pesan('Fail itu bukan gambar yang boleh dibuka.'); }
    };
    f.click();
  }

  /* ---------- panel ---------- */
  function senarai() {
    const L = $('#senarai');
    L.innerHTML = S.blok.length ? S.blok.map((b, i) => `<li data-id="${b.id}"><button type="button" class="nm" data-a="ke">${BLOK[b.k][0]}</button><button type="button" class="ik" data-a="naik" aria-label="Naikkan"${i ? '' : ' disabled'}>↑</button><button type="button" class="ik" data-a="turun" aria-label="Turunkan"${i < S.blok.length - 1 ? '' : ' disabled'}>↓</button><button type="button" class="ik" data-a="buang" aria-label="Buang">×</button></li>`).join('') : '<li class="ks">Belum ada bahagian. Tekan Tambah bahagian.</li>';
    $('#nama').value = S.nama; $('#wa').value = S.wa; $('#fon').value = S.fon; $('#bulat').value = S.bulat; $('#warnaX').value = S.warna;
    document.querySelectorAll('#warna button').forEach(b => b.setAttribute('aria-pressed', b.dataset.w === S.warna));
  }
  $('#senarai').onclick = e => {
    const a = e.target.closest('[data-a]'); if (!a) return;
    const id = +a.closest('li').dataset.id, i = S.blok.findIndex(b => b.id === id), k = a.dataset.a;
    if (k === 'ke') return ke(id);
    ingat();
    if (k === 'buang') { S.blok.splice(i, 1); lukis(); pesan('Bahagian dibuang. Tekan Undur untuk kembalikan.'); $('#tambah').focus(); return; }
    const j = k === 'naik' ? i - 1 : i + 1; [S.blok[i], S.blok[j]] = [S.blok[j], S.blok[i]]; lukis(id);
    const b = document.querySelector(`#senarai [data-id="${id}"] [data-a="${k}"]`); (b.disabled ? b.closest('li').querySelector('.nm') : b).focus();
  };
  $('#pilihan').innerHTML = Object.entries(BLOK).map(([k, b]) => `<button type="button" data-k="${k}"><b>${b[0]}</b><small>${b[1]}</small></button>`).join('');
  $('#tambah').onclick = () => $('#dlg').showModal(); $('#tutup').onclick = () => $('#dlg').close();
  $('#dlg').onclick = e => {
    if (e.target === $('#dlg')) return $('#dlg').close();
    const k = e.target.closest('[data-k]'); if (!k) return;
    ingat(); const b = blokBaru(k.dataset.k), kaki = S.blok.findIndex(x => x.k === 'kaki');
    if (b.k === 'menu') S.blok.unshift(b); else if (kaki > -1 && b.k !== 'kaki') S.blok.splice(kaki, 0, b); else S.blok.push(b);
    $('#dlg').close(); lukis(b.id);
  };
  $('#set').innerHTML = Object.entries(SET).map(([k, s]) => `<button type="button" class="bn-b" data-s="${k}">${s[0]}</button>`).join('');
  $('#set').onclick = e => { const b = e.target.closest('[data-s]'); if (!b) return; ingat(); const w = S.wa; S = daripada(b.dataset.s); S.wa = w; lukis(S.blok[0].id); pesan('Laman ditukar. Tekan Undur untuk kembali kepada yang tadi.'); };
  $('#warna').innerHTML = WARNA.map(w => `<button type="button" data-w="${w}" style="background:${w}" aria-label="Warna ${w}"></button>`).join('') + '<input type="color" id="warnaX" aria-label="Warna lain">';
  $('#warna').onclick = e => { const b = e.target.closest('[data-w]'); if (b) { ingat(); S.warna = b.dataset.w; lukis(); } };
  $('#warnaX').onchange = e => { ingat(); S.warna = e.target.value; lukis(); };
  [['nama', v => v.slice(0, 80)], ['wa', v => v.slice(0, 20)], ['fon', v => v], ['bulat', Number]].forEach(([k, f]) => { $('#' + k).onchange = e => { ingat(); S[k] = f(e.target.value); lukis(); }; });
  $('#undur').onclick = () => { if (!lama.length) return; S = JSON.parse(lama.pop()); $('#undur').disabled = !lama.length; lukis(); pesan('Perubahan terakhir dibatalkan.'); };
  document.querySelectorAll('[data-lebar]').forEach(b => { b.onclick = () => { $('.bn-s').classList.toggle('hp', b.dataset.lebar === 'hp'); document.querySelectorAll('[data-lebar]').forEach(x => x.setAttribute('aria-pressed', x === b)); }; });
  $('#muat').onclick = () => {
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([dokumen(true)], { type: 'text/html' })); a.download = 'index.html'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    pesan(S.wa ? 'index.html dimuat turun. Muat naik ke public_html dalam cPanel.' : 'index.html dimuat turun. Butang WhatsApp belum ada nombor.');
  };
  $('#salin').onclick = async () => { try { await navigator.clipboard.writeText(dokumen(true)); pesan('Kod HTML disalin.'); } catch (e) { pesan('Pelayar tidak membenarkan salinan. Guna Muat turun.'); } };

  /* ---------- mula ---------- */
  const minta = new URLSearchParams(location.search).get('set'); let ada = null;
  try { ada = JSON.parse(localStorage.getItem(KUNCI)); } catch (e) { /* simpanan rosak: mula baharu */ }
  if (sah(ada)) { S = ada; no = Math.max(0, ...S.blok.map(b => b.id)); if (SET[minta]) { ingat(); S = daripada(minta); } } else S = daripada(SET[minta] ? minta : 'kedai');
  addEventListener('bahasa', () => lukis());
  lukis(S.blok[0] && S.blok[0].id);
  window.BINA = { eksport: () => dokumen(true), BLOK, SET };
})();
