"""Enam templat yang dibina semula dengan gambar 3D (v9.61): fungsi utama, muat di telefon, salinan English, dan gambar sandaran."""
import sys, cv2, numpy as np
from playwright.sync_api import sync_playwright
U = 'http://localhost:8770/codeweb/'; G = 0
def cek(n, ok, x=''):
    global G; G += not ok; print('LULUS' if ok else 'GAGAL', n, x)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    for lebar, dir in ((390, 'templates'), (1280, 'templates'), (360, 'templates-en')):
        en = dir[-2:] == 'en'; c = b.new_context(viewport={'width': lebar, 'height': 800}, has_touch=lebar < 500, is_mobile=lebar < 500, service_workers='block', permissions=['clipboard-read', 'clipboard-write']); t = f'[{lebar} {dir[-2:]}]'
        def buka(i, q=''):
            g = c.new_page(); R = []; g.set_default_timeout(60000); g.on('pageerror', lambda e: R.append(str(e))); g.on('response', lambda r: R.append(r.url) if r.status >= 400 else 0); g.goto(f'{U}{dir}/{i}.html{q}'); g.wait_for_timeout(1200); g.ralat = R
            cek(f'{t} {i} muat', g.evaluate('innerWidth') == lebar and g.evaluate('document.documentElement.scrollWidth') <= lebar); return g
        def tutup(g, i): cek(f'{t} {i} tiada ralat', not g.ralat, g.ralat[:2]); g.close()
        js = lambda g, s: g.evaluate(s)
        # Gerai
        g = buka('biz-gerai-menu-qr', '?meja=7'); a = g.inner_text('#pn'); g.focus('.lauk'); g.keyboard.press('ArrowRight'); g.wait_for_timeout(1500); cek(t + ' gerai: meja berpusing', g.inner_text('#pn') != a)
        g.click('#pt'); g.click('#pt'); g.wait_for_timeout(700); g.click('#bo'); g.wait_for_timeout(500); cek(t + ' gerai: pesanan', g.locator('.brs').count() == 1 and g.input_value('#nj') == '7'); g.click('.brs [data-m]'); g.click('.brs [data-m]'); cek(t + ' gerai: dulang kosong', g.locator('.brs').count() == 0 and g.inner_text('#dt') == 'RM0'); g.click('#dx')
        g.locator('.tegak svg').nth(3).scroll_into_view_if_needed(); g.wait_for_timeout(500); cek(t + ' gerai: QR sebenar', cv2.QRCodeDetector().detectAndDecode(cv2.imdecode(np.frombuffer(g.locator('.tegak svg').nth(3).screenshot(), np.uint8), 1))[0].endswith('?meja=4')); tutup(g, 'gerai')
        # POS
        g = buka('sis-pos'); I = g.locator('.it'); I.nth(0).click(); I.nth(0).click(); I.nth(4).click()
        if lebar < 861: g.click('#mb'); g.wait_for_timeout(600)
        g.click('#ds [data-v="10"]'); cek(t + ' POS: jumlah', g.inner_text('#gt') == 'RM 21.45', g.inner_text('#gt')); g.click('#pay'); g.wait_for_timeout(400); cek(t + ' POS: kurang bayar dihalang', g.locator('#ok').is_disabled()); g.click('#cg [data-v="20"]'); g.click('#cg [data-v="5"]'); cek(t + ' POS: baki', 'RM 3.55' in g.inner_text('#ch') and g.locator('.pcs i').count() == 3, g.inner_text('#ch')); g.click('#ok'); g.wait_for_timeout(700); cek(t + ' POS: resit', 'RM 21.45' in g.inner_text('#rcb')); g.click('#nw'); g.wait_for_timeout(700); g.click('#hb'); g.wait_for_timeout(400); cek(t + ' POS: laporan', g.inner_text('#ht') == 'RM 21.45' and g.locator('#hl tr').count() == 1); tutup(g, 'POS')
        # Bunga
        g = buka('shop-kedai-bunga'); n = g.locator('.b').count(); g.click('#tg [data-t="3"]'); g.wait_for_timeout(600); cek(t + ' bunga: tambah', g.locator('.b').count() == n + 1); h = g.inner_text('#jh'); g.locator('.b').last.press('Enter'); g.wait_for_timeout(600); cek(t + ' bunga: buang', g.locator('.b').count() == n and g.inner_text('#jh') != h)
        r = g.locator('.b').nth(0).bounding_box(); x0 = js(g, "document.querySelector('.b')._b.x"); js(g, "document.querySelector('#ps').scrollIntoView({block:'center'})"); g.wait_for_timeout(500); r = js(g, "(()=>{const e=[...document.querySelectorAll('.b')].sort((a,b)=>b.style.zIndex-a.style.zIndex)[0],r=e.getBoundingClientRect();window.EE=e;return[r.x+r.width/2,r.y+r.height*.45,e._b.x]})()"); g.mouse.move(r[0], r[1]); g.mouse.down(); g.mouse.move(r[0] + 60, r[1] - 20, steps=5); g.mouse.up(); cek(t + ' bunga: seret', js(g, 'EE._b.x') > r[2] + 5 and g.locator('.b:not(.gugur)').count() == n)
        g.click('#jt'); g.click('[data-f="1"] [data-a]'); g.click('#bo'); g.wait_for_timeout(500); cek(t + ' bunga: troli', g.locator('.ln').count() == 2); g.click('#dx')
        with g.expect_download() as d: g.click('#kd')
        cek(t + ' bunga: kad PNG', d.value.suggested_filename.endswith('.png')); tutup(g, 'bunga')
        # Bengkel
        g = buka('bengkel'); g.wait_for_timeout(1500); g.click('.pin[data-i="3"]'); cek(t + ' bengkel: titik', g.locator('#svc input').nth(3).is_checked() and '260' in g.inner_text('#list')); g.locator('#cc input').nth(1).check(force=True); g.wait_for_timeout(700); cek(t + ' bengkel: saiz enjin', g.inner_text('#tot') == 'RM 312', g.inner_text('#tot')); g.fill('#pl', 'abc1234'); cek(t + ' bengkel: plat', g.input_value('#pl') == 'ABC 1234'); g.click('#book'); cek(t + ' bengkel: masa wajib', g.locator('.salah').count() == 1); g.locator('#times button:not(:disabled)').first.click(); g.click('#book'); cek(t + ' bengkel: kad kerja', 'ABC 1234' in g.inner_text('.kerja') and 'wa.me' in g.get_attribute('.kerja a', 'href')); tutup(g, 'bengkel')
        # Futsal
        g = buka('biz-futsal-sewa'); g.locator('.gl:not(:disabled)').first.click(); cek(t + ' futsal: pilih pada gambar', g.locator('.gl.on').count() == 1 and g.locator('#sm-tempah .ln').count() == 1); js(g, "(()=>{const j=document.querySelector('#jm');j.value=4;j.dispatchEvent(new Event('input'))})()"); cek(t + ' futsal: malam', js(g, "getComputedStyle(document.querySelector('#ar')).getPropertyValue('--m').trim()") == '1' and g.inner_text('#jo') == '22:00'); g.locator('.sl button:not(:disabled):not(.on)').first.click(); cek(t + ' futsal: jadual', g.locator('#sm-tempah .ln').count() == 2); a = g.inner_text('#ko'); g.click('#kn'); cek(t + ' futsal: bahagi kos', g.inner_text('#ko') != a); tutup(g, 'futsal')
        # Kek
        g = buka('kek'); g.wait_for_timeout(1500); cek(t + ' kek: kanvas 3D', g.locator('#ps canvas').count() == 1); js(g, "document.querySelectorAll('[name=saiz]')[1].click();document.querySelector('[value=\"Red velvet\"]').click();document.querySelector('[value=bunga]').click()"); cek(t + ' kek: harga', g.inner_text('#tot') == 'RM 222', g.inner_text('#tot')); a = g.inner_text('#tp'); js(g, "document.querySelector('#tp').click()"); cek(t + ' kek: tiup lilin', g.inner_text('#tp') != a); tutup(g, 'kek'); c.close()
    # salinan di tempat lain: gambar diambil dari CodeWeb
    c = b.new_context(); g = c.new_page(); L = []; c.route('**/kataloghtml.unisoc.cc/**', lambda r: (L.append(r.request.url), r.abort())); c.route('**/templates/aset/**', lambda r: r.abort() if 'localhost' in r.request.url else r.fallback()); g.goto(U + 'templates/sis-pos.html'); g.wait_for_timeout(1500); cek('gambar sandaran', len(L) > 5); b.close()
print('LULUS SEMUA' if not G else f'GAGAL {G}'); sys.exit(bool(G))
