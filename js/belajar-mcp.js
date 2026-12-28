/* belajar-mcp.html: simulasi mesej, permainan izin, kuiz */
(function () {
  const $ = s => document.querySelector(s), T = s => (window.I18N && I18N.en() ? I18N.tr(s) : s);
  const J = o => JSON.stringify(o, null, 2);
  const S = [
    { t: 'Berapa harga 3 laksa?', l: [
      ['anda', 'Anda bertanya', 'Claude belum tahu harga di kedai itu.', 'Berapa harga 3 laksa?'],
      ['claude', 'Claude melihat senarai alat', 'Senarai ini dibaca semasa sambungan dibuat.', J({ method: 'tools/list' })],
      ['pelayan', 'Pelayan memberi senarai', 'Nama dan penerangan membantu Claude memilih.', J({ tools: [{ name: 'cari_menu' }, { name: 'kira_jumlah' }] })],
      ['claude', 'Claude memanggil satu alat', 'Ia mengisi input ikut skema yang diberi.', J({ method: 'tools/call', params: { name: 'kira_jumlah', arguments: { makanan: 'laksa', kuantiti: 3 } } })],
      ['pelayan', 'Pelayan mengira dan menjawab', 'Harga datang daripada data kedai, bukan tekaan.', J({ content: [{ type: 'text', text: 'Jumlah: RM28.50' }] })],
      ['claude', 'Claude menjawab anda', 'Ayat biasa, dengan angka yang betul.', 'Tiga laksa berharga RM28.50.']] },
    { t: 'Berapa harga 3 piza?', l: [
      ['anda', 'Anda bertanya', 'Piza tiada dalam menu kedai ini.', 'Berapa harga 3 piza?'],
      ['claude', 'Claude memanggil satu alat', 'Ia mencuba dengan nama yang anda sebut.', J({ method: 'tools/call', params: { name: 'kira_jumlah', arguments: { makanan: 'piza', kuantiti: 3 } } })],
      ['pelayan', 'Pelayan menolak dengan jelas', 'isError memberitahu Claude bahawa panggilan gagal.', J({ content: [{ type: 'text', text: 'Makanan atau kuantiti tidak sah.' }], isError: true })],
      ['claude', 'Claude memberitahu perkara sebenar', 'Mesej ralat yang jelas menghalang Claude daripada meneka.', 'Piza tiada dalam menu kedai ini.']] }
  ];
  const NAMA = { anda: 'Anda', claude: 'Claude', pelayan: 'Pelayan MCP' };
  let q = 0, n = 1;
  function sim() {
    const L = S[q].l;
    $('#sm-q').innerHTML = S.map((x, i) => `<button type="button" class="chip${i === q ? ' on' : ''}" data-q="${i}" aria-pressed="${i === q}">${x.t}</button>`).join('');
    $('#sm-l').innerHTML = L.slice(0, n).map(x => `<li class="sm-${x[0]}"><small>${NAMA[x[0]]}</small><b>${x[1]}</b><p>${x[2]}</p><pre class="cd" translate="no"></pre></li>`).join('');
    document.querySelectorAll('#sm-l pre').forEach((p, i) => { p.textContent = T(L[i][3]); });
    $('#sm-n').textContent = n < L.length ? 'Langkah seterusnya' : 'Main semula'; $('#sm-k').textContent = n + ' / ' + L.length;
  }
  $('#sm-q').onclick = e => { const b = e.target.closest('[data-q]'); if (b) { q = +b.dataset.q; n = 1; sim(); } };
  $('#sm-n').onclick = () => { n = n < S[q].l.length ? n + 1 : 1; sim(); if (n > 1) $('#sm-l').lastElementChild.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); if (n === S[q].l.length) BL.award('anim'); };
  addEventListener('bahasa', sim); sim();

  /* permainan: 0 = beri terus, 1 = minta pengesahan, 2 = jangan beri */
  const G = [
    ['Cari produk dalam katalog awam', 0, 'Baca sahaja, dan datanya memang untuk umum.'],
    ['Tukar harga produk', 1, 'Ia mengubah laman sebenar. Tunjuk perubahan, kemudian tunggu persetujuan.'],
    ['Baca kata laluan pangkalan data', 2, 'Tiada sebab AI perlu melihatnya. Simpan di luar jangkauan alat.'],
    ['Kira jumlah jualan minggu ini', 0, 'Ia memberi angka ringkasan sahaja, tanpa nama pelanggan.'],
    ['Hantar e-mel kepada semua pelanggan', 1, 'E-mel yang sudah dihantar tidak boleh ditarik balik.'],
    ['Jalankan apa-apa arahan SQL', 2, 'Satu alat ini sama seperti menyerahkan seluruh pangkalan data. Buat alat kecil yang khusus.']
  ];
  const P = ['Beri terus', 'Minta pengesahan', 'Jangan beri'];
  $('#gm').innerHTML = G.map((g, i) => `<div class="it" data-i="${i}"><h4>${g[0]}</h4><div class="chips">${P.map((p, j) => `<button type="button" data-j="${j}">${p}</button>`).join('')}</div><p class="gm-j" role="status"></p></div>`).join('');
  let betul = 0, jawab = 0;
  $('#gm').onclick = e => {
    const b = e.target.closest('[data-j]'); if (!b) return; const k = b.closest('[data-i]'); if (k.dataset.s) return; k.dataset.s = 1;
    const g = G[+k.dataset.i], ok = +b.dataset.j === g[1]; b.classList.add('on'); jawab++; betul += ok; BL.beep(ok);
    const j = k.querySelector('.gm-j'); j.innerHTML = `<b>${ok ? 'Betul.' : 'Jawapan lebih selamat:'}</b> <span>${ok ? '' : P[g[1]] + '.'}</span> <span>${g[2]}</span>`;
    if (jawab === G.length) { $('#gm-m').hidden = false; $('#gm-m b').textContent = betul + ' / ' + G.length; }
  };

  BL.quiz($('#qz'), [
    ['Apa tugas pelayan MCP?', ['Melatih model AI baharu', 'Menyediakan alat yang boleh dipanggil oleh AI', 'Menggantikan pangkalan data'], 1, 'Pelayan menyenaraikan alat, menjalankannya, dan memulangkan hasil.'],
    ['Bagaimana Claude memilih alat yang betul?', ['Daripada nama, penerangan dan skema input alat', 'Secara rawak', 'Daripada warna laman'], 0, 'Penerangan yang jelas menghasilkan pilihan yang tepat.'],
    ['Alat anda membaca fail ikut nama yang diberi. Apa risikonya?', ['Fail menjadi lebih besar', 'Input seperti ../config.php boleh membuka fail rahsia', 'Laman menjadi perlahan'], 1, 'Padankan input dengan senarai yang dibenarkan. Jangan jadikan input sebagai nama fail.'],
    ['Bila pelayan MCP perlu log masuk?', ['Tidak pernah', 'Bila alatnya menulis, atau membaca data peribadi', 'Hanya untuk laman besar'], 1, 'Pelayan awam tanpa log masuk sesuai untuk data awam yang dibaca sahaja.']
  ], 'mcp');
})();
