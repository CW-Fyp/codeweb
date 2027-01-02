"""Kod penuh 300 efek (js/mcp-data.json) mesti berfungsi sendirian: tiada ralat JS, tidak kosong, rupa sama dengan demo asal. Juga butang Salin kod penuh."""
import json, os, re, sys
import cv2, numpy as np
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); A = 'http://127.0.0.1:8770/codeweb/'
D = [x for x in json.load(open(R + '/js/mcp-data.json')) if x['jenis'] == 'efek']; bad = []
RAWAK = {'Particle network', 'Matrix rain', 'Starfield (terbang angkasa)', 'Salji / hujan', 'Bunga api', 'Gelombang sinus', 'WebGL shader (gradient hidup)', 'SMIL <animate> (morph bentuk)', 'Blur-up (lazy load)',
         'SVG mask reveal', 'Gradient SVG beranimasi', 'Latar video', 'Tema warna dinamik (satu nilai hue)',
         'Bola graviti', 'Kain ditiup angin', 'Tali berayun', 'Lampu lava (metaball)', 'Kawanan burung (boids)', 'Game of Life', 'Riak air', 'Pasir jatuh', 'Gelombang bandul', 'Rumput ditiup angin', 'Medan aliran (flow field)', 'Api piksel', 'Kilat bercabang', 'Teks daripada zarah',
         'Spirograf', 'Pokok fraktal tumbuh', 'Fraktal Julia (WebGL)', 'Jubin Truchet', 'Sel Voronoi', 'Labirin terjana sendiri', 'Titik halftone ikut tetikus', 'Bukit berlapis bergerak', 'Kristal segi tiga (low poly)', 'Plasma ASCII', 'Bunga matahari (sudut emas)',
         'Papan lapangan terbang (split-flap)', 'Jam tujuh segmen', 'Gambar piksel jadi jelas', 'Visualizer muzik', 'Huruf gugur ke lantai', 'Sfera perkataan 3D', 'Kad foil hologram', 'Kanta pembesar', 'Sinar-X dalam bulatan', 'Jubin terbalik tukar gambar', 'Gambar bawah air'}   # rawak, berjalan ikut masa, atau butang ikut fon laman
BEKU = "()=>document.getAnimations({subtree:true}).forEach(a=>{try{a.pause();a.currentTime=700}catch(e){}})"
SOROK = '.demo.tap::after,nav,.bn,.owl,#owl,.filters,.fb-x,[class*=bn-],[class*=hantu]{display:none!important}.off *{animation-play-state:running!important}'
imej = lambda e: cv2.imdecode(np.frombuffer(e.screenshot(), np.uint8), 1)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); c = b.new_context(service_workers='block', viewport={'width': 1200, 'height': 900}, permissions=['clipboard-read', 'clipboard-write'])
    g = c.new_page()
    c.route('https://kataloghtml.unisoc.cc/**', lambda r: r.fulfill(path=p2) if os.path.isfile(p2 := R + '/' + r.request.url.split('.cc/')[1].split('?')[0]) else r.continue_())   # gambar baharu belum live
    for hal, pilih, jangka in (('index.html', '.kc button', 'https://kataloghtml.unisoc.cc/mcp/api'), ('index.html', '.sl', 'button{transition')):
        g.goto(A + hal, wait_until='load'); k = g.locator(pilih).first; asal = k.inner_text(); k.click(); g.wait_for_timeout(300); t = g.evaluate('navigator.clipboard.readText()'); siap = k.inner_text(); g.wait_for_timeout(2000)
        if not t.startswith(jangka) or siap != 'Disalin' or k.inner_text() != asal: bad.append(f'salin {pilih}: {t[:40]} {siap} {k.inner_text()}')
    for hal in ('index', 'efek', 'templat', 'pustaka', 'komponen-salin'):
        if 'href="sambung-claude.html"' not in open(f'{R}/{hal}.html').read(): bad.append('tiada pautan Claude: ' + hal)
    g.goto(A + 'efek.html', wait_until='load')
    k = g.locator('.kp').nth(13); k.click(); g.wait_for_timeout(1500); t = g.evaluate('navigator.clipboard.readText()')
    if not (t.startswith('<!DOCTYPE html>') and D[13]['kod']['css'] in t and D[13]['kod']['html'] in t and 'Disalin' in k.inner_text()): bad.append('butang salin')
    L = g.query_selector_all('article.fx'); g.add_style_tag(content=SOROK)
    if len(L) != len(D): bad.append(f'bilangan {len(L)} {len(D)}')
    q = c.new_page(); ralat = []; q.on('pageerror', lambda e: ralat.append(str(e)[:120]))
    for e0, x in zip(L, D):
        k = x['kod']; e = e0.query_selector('.demo'); e.scroll_into_view_if_needed(); g.wait_for_timeout(120); w = e.bounding_box()['width']
        if re.search(r'[\w-]+: ;', k['css']) or re.search(r'var\(--k[0-9a-f]{3}', k['css']): bad.append('CSS rosak: ' + x['nama'])
        q.goto('about:blank'); ralat.clear()
        q.set_content(f'<!DOCTYPE html><style>{k["css"]}</style><div style="width:{w}px">{k["html"]}</div><script>{k.get("js", "")}</script>', wait_until='domcontentloaded'); q.wait_for_timeout(200)
        g.evaluate(BEKU); q.evaluate(BEKU); a, y = imej(e), imej(q.query_selector('.demo'))
        if ralat: bad.append(f'{x["nama"]}: {ralat[0]}')
        if x['nama'] in RAWAK: continue
        if abs(a.shape[0] - y.shape[0]) > 2: bad.append(f'saiz {x["nama"]} {a.shape} {y.shape}'); continue
        H, W = min(a.shape[0], y.shape[0]) - 2, min(a.shape[1], y.shape[1]) - 2
        f = min(float((cv2.absdiff(a[u:u + H, v:v + W], y[1:1 + H, 1:1 + W]).max(2) > 40).mean() * 100) for u in (0, 1, 2) for v in (0, 1, 2))
        if f > 12: bad.append(f'rupa {x["nama"]} {f:.1f}%')
    b.close()
print('GAGAL ' + str(bad[:12]) if bad else f'efek penuh OK: {len(D)} efek'); sys.exit(bool(bad))
