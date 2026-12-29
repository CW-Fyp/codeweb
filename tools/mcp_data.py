#!/usr/bin/env python3
"""Jana js/mcp-data.json (kod efek, animasi, komponen) dan js/mcp-rujukan.json (sumber luar, ralat) untuk MCP Katalog, daripada halaman sebenar.
   python3 tools/mcp_data.py          jana
   python3 tools/mcp_data.py --semak  gagal jika fail lapuk"""
import functools, http.server, json, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools')); import pameran
KELUAR = [R / 'js/mcp-data.json', R / 'js/mcp-rujukan.json']
DIR = {'api': 'API', 'aset': 'aset', 'ui': 'komponen UI', 'js': 'pustaka JavaScript', 'ai': 'alat AI'}
KOMP = [('komponen-data', 'komponen-salin'), ('corak-data', 'corak-susun-atur'), ('layout-unik-data', 'layout-unik'),
        ('prinsip-data', 'prinsip-animasi'), ('dashboard-data', 'dashboard-ui-lanjutan'), ('rtm-data', 'react-tailwind-motion'), ('css-baharu-data', 'css-baharu')]
RALAT = '''() => [...document.querySelectorAll('.rc')].map(a => ({nama: a.querySelector('h4 code').textContent.trim(), bahasa: a.dataset.c || '',
  info: (a.querySelector('p')?.innerText || '').trim(), mesej: (a.querySelector('pre.ro')?.textContent || '').trim()}))'''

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
        g.goto(asal + 'efek.html', wait_until='load'); efek = g.evaluate(EFEK)
        for x, penuh in zip(efek, g.evaluate((R / 'tools/efek_penuh.js').read_text().split('\n', 1)[1]), strict=True): x['kod'] = {'ringkas': x['kod']['kod'], **penuh}
        tambah('efek', 'efek', efek)
        g.goto(asal + 'pustaka.html', wait_until='load'); tambah('animasi', 'pustaka', g.evaluate(PUSTAKA))
        for fail, halaman in KOMP:
            g.goto(asal + 'robots.txt'); g.add_script_tag(path=str(R / f'js/{fail}.js'))
            d = g.evaluate('() => JSON.parse(JSON.stringify(window.KOMP))'); kat = dict(d['kat'])
            tambah('komponen.' + fail[:-5], halaman, [{'nama': i['n'], 'info': i['d'], 'kategori': kat.get(i['k'], ''), 'beban': '', 'anchor': '',
                'kod': {'html': i.get('h'), 'css': d['base'] + '\n' + (i.get('c') or ''), 'js': i.get('j'), 'react': i.get('r')}} for i in d['items']])
        g.goto(asal + 'robots.txt'); g.add_script_tag(path=str(R / 'js/banding-data.js'))
        tambah('komponen.banding', 'banding', [{'nama': i['nama'] + ' (CSS, Tailwind, Bootstrap)', 'info': i['nota'], 'kategori': 'Satu komponen, 3 cara', 'beban': '', 'anchor': '',
            'kod': {f'{c}_{k}': v for c in ('css', 'tw', 'bs') for k, v in i[c].items()}} for i in g.evaluate('() => window.BANDING')])
        item.extend({'nama': k['nama'], 'info': f"{k['baris']} {k['cara']} Sesuai untuk: {k['guna']}. three.js webgl blender 3d hero", 'kategori': 'Pameran 3D', 'beban': k['b'], 'id': 'karya-' + k['id'],
                     'jenis': 'karya', 'laman': f"pameran/{k['id']}.html", 'kod': {'html': pameran.salinan(k['id']), 'prompt': k['prompt']}} for k in pameran.KARYA)
        sumber = []
        for f, jenis in DIR.items():
            g.goto(asal + 'robots.txt'); g.add_script_tag(path=str(R / f'js/dir-{f}.js'))
            d = g.evaluate('() => window.DIR'); kat = dict(d['cats'])
            sumber += [{'nama': i[1], 'url': i[2], 'info': i[3], 'harga': i[4], 'tag': ' '.join(i[5] if len(i) > 5 and i[5] else []), 'nota': i[6] if len(i) > 6 else '',
                        'jenis': jenis, 'kategori': kat.get(i[0], ''), 'laman': f'direktori-{f}.html'} for i in d['items'] if i[2].startswith('http')]
        g.goto(asal + 'kamus-ralat.html', wait_until='load'); ralat = g.evaluate(RALAT)
        b.close()
    pelayan.shutdown()
    return [json.dumps(x, ensure_ascii=False, separators=(',', ':')) + '\n' for x in (item, {'sumber': sumber, 'ralat': ralat})]


class Senyap(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


if __name__ == '__main__':
    baru = jana()
    if '--semak' in sys.argv:
        if any(not f.exists() or f.read_text() != b for f, b in zip(KELUAR, baru)): raise SystemExit('GAGAL data MCP lapuk: python3 tools/mcp_data.py')
        print('OK data MCP terkini')
    else:
        for f, b in zip(KELUAR, baru): f.write_text(b); print(f.name, {k: len(v) for k, v in d.items()} if isinstance(d := json.loads(b), dict) else len(d), len(b.encode()) // 1024, 'KB')
