"""Pameran: setiap karya melukis sesuatu (1100 dan 390 px), English, kod yang disalin berdiri sendiri, galeri, ZIP; Belajar Blender: penulis skrip, banding, kuiz."""
import os, re, sys, zipfile, cv2, numpy as np
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); B = 'http://localhost:8770/codeweb/'; bad = []
sys.path.insert(0, R + '/tools'); import pameran as P
def ok(n, x):
    if not x: bad.append(n); print('GAGAL', n)
IM = lambda g: cv2.imdecode(np.frombuffer(g.screenshot(), np.uint8), 1)
G = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
for k in P.KARYA:
    ok('halaman terkini ' + k['id'], P.halaman(k['id']) == open(f"{P.P}{k['id']}.html").read())
    z = zipfile.ZipFile(f"{P.P}zip/{k['id']}.zip"); N = z.namelist(); h = z.read('index.html').decode(); ok('zip ' + k['id'], 'BACA-SAYA.txt' in N and 'cw-->' not in h and 'pameran.html' not in h and all('aset/' + a in N for a in re.findall(r"aset/([\w-]+\.(?:js|glb|webp))", h)))
with sync_playwright() as p:
    b = p.chromium.launch(args=G); c = b.new_context(viewport={'width': 1100, 'height': 700}, service_workers='block', permissions=['clipboard-read', 'clipboard-write'])
    def buka(ctx, url, rakam=True):
        g = ctx.new_page(); g.on('pageerror', lambda e: ok(f'ralat JS {url}: {str(e)[:100]}', False)); g.on('response', lambda r: r.status >= 400 and ok(f'{r.status} {r.url}', False))
        if rakam: g.add_init_script('window.rakam=1')
        g.goto(url if '://' in url else B + url); return g
    m = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', has_touch=True); m.add_init_script("localStorage.setItem('lang','en')")
    for k in P.KARYA:
        for n, x in (('besar', c), ('kecil', m)):
            g = buka(x, f"pameran/{k['id']}.html"); g.wait_for_function('window.bingkai&&!window.muat', timeout=90000)
            for i in range(4): g.evaluate(f'bingkai({.7 + i * .05},.05)')
            ok(f"{k['id']} kosong {n}", IM(g).std() > 12); ok(f"{k['id']} limpah {n}", g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
            if n == 'kecil': ok(f"{k['id']} English", g.evaluate("document.documentElement.lang==='en'&&document.querySelector('.h a').getAttribute('aria-label')==='Back to the Showcase'"))
            g.close()
    # tanpa WebGL: mesej dan gambar sandaran, bukan skrin kosong
    g = c.new_page(); g.add_init_script("HTMLCanvasElement.prototype.getContext=()=>null"); g.goto(B + 'pameran/krom.html'); g.wait_for_timeout(500); ok('sandaran WebGL', g.locator('.tiada').count() == 1); g.close()
    # galeri
    for w, H in ((1366, 850), (390, 844)):
        x = b.new_context(viewport={'width': w, 'height': H}, service_workers='block', permissions=['clipboard-read', 'clipboard-write']); g = buka(x, 'pameran.html', False); g.wait_for_timeout(500); ok('13 karya', g.locator('.ky').count() == len(P.KARYA) == 13); ok(f'galeri limpah {w}', g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        V = "!!document.querySelectorAll('.ky video')[11].src"; awal = g.evaluate(V); g.evaluate("document.querySelectorAll('.ky')[11].scrollIntoView({behavior:'instant'})"); g.wait_for_timeout(700); ok('video dimuat bila kelihatan', not awal and g.evaluate(V))
        g.click('.pm-p [data-k=blender]'); g.wait_for_timeout(300); ok('pilihan', g.locator('.ky.kena').count() == 4); g.click('.pm-p [data-k=blender]')
        g.click('#krom summary'); g.click('[data-kod=krom]'); g.wait_for_timeout(400); kod = g.evaluate('navigator.clipboard.readText()'); ok('salin kod', kod.startswith('<!DOCTYPE') and 'cw-->' not in kod and 'pameran.html' not in kod)
        g.click('[data-prompt=krom]'); g.wait_for_timeout(300); ok('salin prompt', 'raymarching' in g.evaluate('navigator.clipboard.readText()')); ok('sasaran sentuh', g.evaluate("[...document.querySelectorAll('.pm main button,.pm main .ky-b a,.pm main summary')].filter(e=>e.offsetHeight).every(e=>e.offsetHeight>=44)")); x.close()
    q = c.new_page(); q.on('pageerror', lambda e: ok('kod salinan: ' + str(e)[:80], False)); q.route('https://kataloghtml.unisoc.cc/**', lambda r: r.fulfill(path=R + '/pameran/aset/three.js', content_type='text/javascript'))
    for i in ('krom', 'kain'):
        open('/tmp/salin.html', 'w').write(P.salinan(i)); q.goto('file:///tmp/salin.html'); q.wait_for_timeout(1500); ok('kod salinan berdiri sendiri ' + i, IM(q).std() > 12)
    # belajar blender
    g = buka(m, 'belajar-blender.html', False); g.wait_for_timeout(700); ok('blender limpah', g.evaluate('document.documentElement.scrollWidth<=innerWidth')); s = [g.evaluate(f'skripBlender({{bentuk:{i},bahan:{i % 4},bilangan:{i % 3},cahaya:{i % 3},warna:{i}}})') for i in range(5)]
    for i, x in enumerate(s):
        try: compile(x, 's', 'exec')
        except SyntaxError as e: ok(f'skrip {i}: {e}', False)
    ok('skrip berbeza', len(set(s)) == 5); g.locator('#s-3').scroll_into_view_if_needed(); g.wait_for_function('window.THREE', timeout=20000); g.click('[data-g=bentuk][data-n="4"]'); ok('skrip ikut pilihan', 'ico_sphere' in g.inner_text('#sb-p')); ok('kuiz', g.locator('#qz .qzb').count() == 4)
    b.close()
print('pameran: GAGAL ' + str(len(bad)) if bad else 'pameran: lulus'); raise SystemExit(bool(bad))
