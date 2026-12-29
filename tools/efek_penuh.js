// Dijalankan oleh tools/mcp_data.py dalam efek.html: kod PENUH setiap efek (html, css, js) yang boleh terus digunakan di laman lain.
async () => {
  const [halaman, ...skrip] = await Promise.all(['efek.html', 'js/demos.js', 'js/tip-ux.js'].map(f => fetch(f).then(r => r.text())));
  const asal = new DOMParser().parseFromString(halaman, 'text/html');
  const ketul = s => { const o = []; let b = ''; for (const l of s.split('\n')) { b += l + '\n'; if (!b.trim()) { b = ''; continue; }
    try { new Function(b); } catch { continue; } o.push(b.trim()); b = ''; } return o; };
  const js = skrip.flatMap(ketul).filter(k => k.replace(/\/\*[\s\S]*?\*\//g, '').trim());
  const pembantu = {};   // fungsi kecil yang dikongsi
  js.forEach(k => { const m = k.match(/^(?:\/\*[\s\S]*?\*\/\s*)?(?:const|let|function) (\w+)/); if (m) pembantu[m[1]] = k; });
  const sasaran = k => { const m = k.match(/(?:\$\$?|\bon)\(\s*(['"`])(.+?)\1/); return m && m[2]; };
  const kelas = new Set([...asal.querySelectorAll('[class]')].flatMap(e => [...e.classList]));
  // Token tema laman ditukar kepada warna sebenar SEBELUM dihurai (CSSOM mengosongkan shorthand yang ada var)
  const contoh = getComputedStyle(document.querySelector('.fx .demo'));
  const helaian = await Promise.all(['main', 'demos', 'tip-ux'].map(async f => { let t = await fetch(`css/${f}.css`).then(r => r.text());
    const tempatan = new Set([...t.matchAll(/[{;\s](--[\w-]+)\s*:/g)].map(m => m[1]));
    for (let k = 0; k < 3; k++) t = t.replace(/var\((--[\w-]+)\)/g, (x, v) => tempatan.has(v) ? x : contoh.getPropertyValue(v).trim() || x);
    const s = new CSSStyleSheet(); s.replaceSync(t); return { nama: f, cssRules: s.cssRules }; }));
  const bersih = s => s.replace(/::[\w-]+(\([^()]*\))?/g, '').replace(/:(hover|active|focus-visible|focus-within|focus|checked|before|after|open|popover-open|target|invalid|valid|user-invalid|user-valid|placeholder-shown|disabled|indeterminate|first-letter)(?![\w-])/g, '')
    .replace(/\.([\w-]+)/g, (a, c) => kelas.has(c) ? a : '').replace(/(^|[\s>+~,(])(?=$|[\s>+~,)])/g, '$1').replace(/([>+~])\s*(?=$|[>+~])/g, '$1 *').trim();
  return [...document.querySelectorAll('article.fx')].map((a, n) => {
    const hidup = a.querySelector('.demo'), src = asal.querySelectorAll('article.fx')[n].querySelector('.demo');
    const gaya = getComputedStyle(hidup), skop = document.createElement('div');
    skop.append(src.cloneNode(true));
    const kena = k => { const t = sasaran(k); try { return t && skop.querySelector(t); } catch { return null; } };
    const tux = src.matches('[data-tux]') || !!src.querySelector('[data-tux]');
    let kod = tux ? js.filter(k => k.includes('data-tux')) : js.filter(kena);
    const teksJs = kod.join('\n');
    const padan = sel => { if (/^(\*|html|body|:root)$/.test(sel)) return false;
      const asing = [...sel.matchAll(/\.([\w-]+)/g)].map(m => m[1]).filter(c => !kelas.has(c));
      if (asing.some(c => !['on', 'off'].includes(c) && !teksJs.includes(c))) return false;
      if (/\.off\b/.test(sel)) return false;
      const b = bersih(sel); if (!b || /^[\s*>+~]*$/.test(b)) return asing.some(c => teksJs.includes(c));
      if (/^\.(info|tags|t|fx)\b/.test(b)) return false;
      try { return hidup.matches(b) || !!hidup.querySelector(b) || !!skop.querySelector(b); } catch { return false; } };
    const pilih = rs => { let o = ''; for (const r of rs) {
      if (r instanceof CSSStyleRule) { const s = r.selectorText.split(/,(?![^(]*\))/).map(x => x.trim()).filter(padan); if (s.length) o += s.join(', ') + r.cssText.slice(r.selectorText.length) + '\n'; }
      else if (r instanceof CSSKeyframesRule || r instanceof CSSPropertyRule || r instanceof CSSFontFaceRule) continue;
      else if (r.cssRules) { const d = pilih(r.cssRules); if (d && !/reduced-motion/.test(r.conditionText || '')) o += r.cssText.slice(0, r.cssText.indexOf('{')) + '{\n' + d + '}\n'; } }
      return o; };
    let html = src.outerHTML.replace(/\n\s*/g, '\n');
    let css = helaian.map(s => tux && s.nama === 'tip-ux' ? [...s.cssRules].filter(r => !(r instanceof CSSKeyframesRule) && !/\.(info|lebar|sec|tux-t)\b/.test(r.selectorText || '')).map(r => r.cssText).join('\n') + '\n' : pilih(s.cssRules)).join('');
    const semua = helaian.flatMap(s => [...s.cssRules]);
    const atribut = html + teksJs;
    for (let k = 0; k < 2; k++) for (const r of semua) if ((r instanceof CSSKeyframesRule || r instanceof CSSPropertyRule) && !css.includes(r.cssText) && new RegExp('(^|[^\\w-])' + r.name + '(?![\\w-])').test(css + atribut)) css += r.cssText + '\n';
    // token tema laman → warna sebenar
    const takrif = css + html + teksJs;
    const nilai = t => { for (let k = 0; k < 4; k++) t = t.replace(/var\((--[\w-]+)(?:\s*,\s*([^()]*))?\)/g, (x, v) => {
      if (new RegExp(`${v}["']?\\s*[:,]`).test(takrif.replace(/var\([^)]*\)/g, ''))) return x;
      return gaya.getPropertyValue(v).trim() || x; }); return t; };
    css = nilai(css); html = nilai(html);
    css = css.replace(/(^|[,{}\n]\s*|:is\()(?:\.(?:fx|minis|cat|wrap)|article)(?:\.[\w-]+)*\s*>?\s+(?=[.#\[a-z*])/g, '$1');
    const mutlak = t => t.replace(/((?:src|href|poster)=["'])(?!https?:|data:|#|\/)([^"']+)/g, (x, a, u) => a + 'https://kataloghtml.unisoc.cc/' + u);
    html = mutlak(html);
    // cssText Chromium menghilangkan background-clip:text pada latar berlapis
    css = css.replace(/-webkit-text-fill-color: transparent;([^}]*)\}/g, (x, r) => `-webkit-text-fill-color: transparent;${r}-webkit-background-clip: text; background-clip: text; }`);
    // penapis SVG atau elemen di luar demo yang dirujuk
    let luar = '';
    for (const [, id] of (css + html + teksJs).matchAll(/url\(["']?#([\w-]+)["']?\)|\$\(['"]#([\w-]+)/g)) if (id && !src.querySelector('#' + id)) { const e = asal.getElementById(id); if (e && e.closest('svg') && !luar.includes(`id="${id}"`)) luar += e.outerHTML; }
    if (luar) html = `<svg width="0" height="0" style="position:absolute" aria-hidden="true">${luar}</svg>\n` + html;
    // JS: pembantu yang diperlukan sahaja, mengikut susunan
    if (/\.on\b/.test(css) && src.classList.contains('tap') && !/classList\.(toggle|add)\('on'/.test(teksJs)) kod.push("document.querySelector('.demo').addEventListener('click', e => e.currentTarget.classList.toggle('on'));");
    const perlu = new Set(); const kutip = t => { for (const [n2, k] of Object.entries(pembantu)) if (!perlu.has(n2) && new RegExp('(^|[^\\w.$])' + n2 + '\\b').test(t) && !kod.includes(k)) { perlu.add(n2); kutip(k); } };
    if (!tux) kutip(kod.join('\n'));
    let siap = [...new Set(Object.keys(pembantu).filter(k => perlu.has(k)).map(k => pembantu[k])), ...kod].join('\n');
    const dasar = [];
    if (!tux) {
    if (/\$\$\(/.test(siap)) dasar.push('const $$ = (s, r = document) => [...r.querySelectorAll(s)];');
    if (/(^|[^$\w])\$\(|\$\(sel/.test(siap)) dasar.unshift('const $ = s => document.querySelector(s);');
    if (/isShown/.test(siap)) dasar.push('const isShown = () => !document.hidden;');
    }
    siap = [...dasar, siap].filter(Boolean).join('\n').replace(/\/\* -+.*?-+ \*\/\n?/g, '');
    css = '* { box-sizing: border-box; margin: 0; padding: 0 }\nbody { font-family: system-ui, sans-serif; line-height: 1.5; color: ' + gaya.color + ' }\n' + css.replace(/\.demo\.tap::after\s*\{[^}]*\}\n?/g, '');
    return { html, css: css.trim() + (hidup.closest('.minis') ? '\n.demo { height: 110px }' : ''), js: siap.trim() };
  });
}
