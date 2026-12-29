#!/usr/bin/env python3
"""Rakam klip pratonton (klip/<id>.mp4 960x600, 24 bingkai sesaat), poster (klip/<id>.jpg) dan gambar latar (aset/latar-*.webp).
Bingkai demi bingkai melalui window.bingkai(), jadi lancar walaupun tanpa GPU. Perlu playwright, opencv dan ffmpeg.
Guna: python3 tools/pameran/rakam.py [klip|latar] [id ...]"""
import functools, http.server, os, subprocess, sys, threading
import cv2, numpy as np
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = R + '/pameran/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from senarai import KARYA
SAAT = {'dakwat': (3.5, 9.5), 'kain': (1, 7), 'kamera-terurai': (0, 8), 'pulau': (0, 8), 'bilik': (0, 8), 'zarah': (0, 8), 'laut': (0, 8), 'kaca': (0, 8), 'pecah': (0, 6)}   # asal 0-6
BESAR = {'dakwat', 'kain', 'pecah', 'kota-malam', 'pulau', 'bilik', 'kaca'}   # keadaan bergantung pada masa lalu: mesti dilangkah dari mula
SEMBUNYI = '.h,.t,#n,#s,#g,.ti,#m,main .s,#p{visibility:hidden!important}'
class S(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
def main(mod, pilih):
    h = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(S, directory=R)); threading.Thread(target=h.serve_forever, daemon=True).start()
    os.makedirs(P + 'klip', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for id in pilih:
            g = b.new_page(viewport={'width': 960, 'height': 600} if mod == 'klip' else {'width': 1600, 'height': 1000}); g.add_init_script('window.rakam=1')
            g.on('pageerror', lambda e: print('RALAT', id, e)); g.goto(f'http://127.0.0.1:{h.server_port}/pameran/{id}.html'); g.add_style_tag(content=SEMBUNYI)
            g.wait_for_function('window.bingkai&&!window.muat', timeout=120000)
            def ambil(t, dt): g.evaluate(f'bingkai({t},{dt})'); return g.screenshot(type='jpeg', quality=95)
            if mod == 'latar':
                t = {'pulau': 1.2, 'bilik': 1, 'laut': 1.5}.get(id, 2)
                if id in BESAR:
                    for i in range(int(t * 10)): g.evaluate(f'bingkai({i / 10},.1)')
                cv2.imwrite(f'{P}aset/latar-{id}.webp', cv2.imdecode(np.frombuffer(ambil(t, .03), np.uint8), 1), [cv2.IMWRITE_WEBP_QUALITY, 82]); print(id, flush=True); g.close(); continue
            a, z = SAAT.get(id, (0, 6)); n = round((z - a) * 24)
            if a and id in BESAR:
                for i in range(int(a * 24)): g.evaluate(f'bingkai({i / 24},{1 / 24})')
            f = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-maxrate', '1100k', '-bufsize', '2200k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'{P}klip/{id}.mp4'], stdin=subprocess.PIPE)
            for i in range(n):
                j = ambil(a + i / 24, 1 / 24); f.stdin.write(j)
                if i == round(n * {'kamera-terurai': .42, 'laut': .1, 'pecah': .2, 'zarah': .1, 'pulau': .04}.get(id, .35)): cv2.imwrite(f'{P}klip/{id}.jpg', cv2.imdecode(np.frombuffer(j, np.uint8), 1), [cv2.IMWRITE_JPEG_QUALITY, 82])
            f.stdin.close(); f.wait(); print(id, os.path.getsize(f'{P}klip/{id}.mp4') // 1024, 'KB', flush=True); g.close()
        b.close()
if __name__ == '__main__':
    a = sys.argv[1:]; mod = a.pop(0) if a and a[0] in ('klip', 'latar') else 'klip'
    main(mod, a or [k['id'] for k in KARYA])
