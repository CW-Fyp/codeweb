#!/usr/bin/env python3
"""Jana js/mcp-data.json (kod efek, animasi, komponen) untuk MCP Katalog, daripada halaman sebenar.
   python3 tools/mcp_data.py          jana
   python3 tools/mcp_data.py --semak  gagal jika fail lapuk"""
import functools, http.server, json, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
KELUAR = R / 'js/mcp-data.json'
KOMP = [('komponen-data', 'komponen-salin'), ('corak-data', 'corak-susun-atur'), ('layout-unik-data', 'layout-unik'),
        ('prinsip-data', 'prinsip-animasi'), ('dashboard-data', 'dashboard-ui-lanjutan'), ('rtm-data', 'react-tailwind-motion')]

EFEK = r'''() => [...document.querySelectorAll('article.fx')].map(a => ({
  nama: a.querySelector('h4').textContent.trim(), info: (a.querySelector('.info p')?.textContent || '').trim(),
  kategori: [...a.closest('section.cat').querySelector('h2').childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('').replace(/^\s*\d+\.\s*/, '').trim(), beban: a.dataset.b || '',
  anchor: a.id || a.closest('section.cat')?.id || '',
  kod: {kod: [...a.querySelectorAll('.info code, .info pre')].filter(x => !x.parentElement.closest('pre')).map(x => x.textContent.trim()).join('\n\n')} }))'''
PUSTAKA = r'''() => { const G = {kfgrid:'Keyframe', btn:'Butang', card:'Kad', load:'Loader', txt:'Teks', mi:'Mikro-interaksi', mg:'Motion graphic', bgs:'Latar & corak'};
  return Object.entries(G).flatMap(([id, g]) => [...document.querySelectorAll('#' + id + ' .tile')].map(t => {
    const b = t.querySelector('.copy'); if (!b) return null;
    const c = t.querySelector('.stg'); const kod = {css: b.dataset.copy};
    if (!['kfgrid', 'bgs'].includes(id)) kod.html = c.innerHTML.replaceAll(new RegExp('\\b' + id + '-\\d+\\b', 'g'), 'contoh').trim();
    return {nama: t.querySelector('.meta b').textContent.trim(), info: (t.querySelector('.meta small')?.textContent || '').trim(), kategori: g,
      beban: {C:'g', P:'y', L:'r', H:'r'}[t.dataset.c] || '', anchor: t.closest('.psec')?.id || '', kod}; }).filter(Boolean)); }'''


def jana():
    pelayan = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Senyap, directory=str(R)))
    threading.Thread(target=pelayan.serve_forever, daemon=True).start()
    asal = f'http://127.0.0.1:{pelayan.server_port}/'
    item = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        g = b.new_context(service_workers='block', locale='ms-MY').new_page()
        def tambah(jenis, halaman, senarai):
            for n, x in enumerate(senarai):
                kod = {k: v for k, v in x['kod'].items() if v}
                if not kod: raise SystemExit(f'Tiada kod: {jenis} {x["nama"]}')
                a = x.pop('anchor')
                item.append({**x, 'id': f'{jenis}-{n + 1}', 'jenis': jenis.split('.')[0], 'laman': halaman + '.html' + (f'#{a}' if a else ''), 'kod': kod})
        g.goto(asal + 'efek.html', wait_until='load'); tambah('efek', 'efek', g.evaluate(EFEK))
        g.goto(asal + 'pustaka.html', wait_until='load'); tambah('animasi', 'pustaka', g.evaluate(PUSTAKA))
        for fail, halaman in KOMP:
            g.goto(asal + 'robots.txt'); g.add_script_tag(path=str(R / f'js/{fail}.js'))
            d = g.evaluate('() => JSON.parse(JSON.stringify(window.KOMP))'); kat = dict(d['kat'])
            tambah('komponen.' + fail[:-5], halaman, [{'nama': i['n'], 'info': i['d'], 'kategori': kat.get(i['k'], ''), 'beban': '', 'anchor': '',
                'kod': {'html': i.get('h'), 'css': d['base'] + '\n' + (i.get('c') or ''), 'js': i.get('j'), 'react': i.get('r')}} for i in d['items']])
        g.goto(asal + 'robots.txt'); g.add_script_tag(path=str(R / 'js/banding-data.js'))
        tambah('komponen.banding', 'banding', [{'nama': i['nama'] + ' (CSS, Tailwind, Bootstrap)', 'info': i['nota'], 'kategori': 'Satu komponen, 3 cara', 'beban': '', 'anchor': '',
            'kod': {f'{c}_{k}': v for c in ('css', 'tw', 'bs') for k, v in i[c].items()}} for i in g.evaluate('() => window.BANDING')])
        b.close()
    pelayan.shutdown()
    return json.dumps(item, ensure_ascii=False, separators=(',', ':')) + '\n'


class Senyap(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


if __name__ == '__main__':
    baru = jana()
    if '--semak' in sys.argv:
        if not KELUAR.exists() or KELUAR.read_text() != baru: raise SystemExit('GAGAL js/mcp-data.json lapuk: python3 tools/mcp_data.py')
        print('OK mcp-data.json terkini')
    else:
        KELUAR.write_text(baru); print(len(json.loads(baru)), 'item,', len(baru.encode()) // 1024, 'KB')
