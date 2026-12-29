"""port-kristal (baju 3D, pondok foto + kamera, perbandingan, jalur hover) dan biz-chalet-laut (sehari, lawatan, lampu, tempahan). 1366/390, tanpa WebGL, gerakan dikurangkan, English."""
import sys
from playwright.sync_api import sync_playwright
B = 'http://127.0.0.1:8770/codeweb/'; n = 0; gagal = []
def ok(nama, x):
    global n; n += 1
    if not x: gagal.append(nama); print(' GAGAL ', nama)
KE = "([s,o])=>{const e=document.querySelector(s);scrollTo({top:e.getBoundingClientRect().top+scrollY+(o||0)*Math.max(0,e.offsetHeight-innerHeight),behavior:'instant'})}"
ISI = "s=>{const k=document.querySelector(s),c=document.createElement('canvas');c.width=60;c.height=40;const x=c.getContext('2d');x.drawImage(k,0,0,60,40);const d=x.getImageData(0,0,60,40).data,S=new Set();for(let i=0;i<d.length;i+=4)S.add(d[i]>>4<<8|d[i+1]>>4<<4|d[i+2]>>4);return S.size}"
A3 = ['--enable-unsafe-swiftshader']
with sync_playwright() as p:
    def buka(b, w, h, fail, **k):
        c = b.new_context(viewport={'width': w, 'height': h}, **k); g = c.new_page(); g.r = []; g.on('pageerror', lambda e: g.r.append(str(e))); g.on('console', lambda m: g.r.append(m.text) if m.type == 'error' else None); g.set_default_timeout(20000); g.goto(B + fail); g.wait_for_timeout(1800); return g
    lebar = lambda g: g.evaluate('document.documentElement.scrollWidth<=innerWidth')
    b = p.chromium.launch(args=A3 + ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
    for w, h in ((1100, 640), (390, 844)):
        g = buka(b, w, h, 'templates/port-kristal.html'); ok(f'kristal limpah {w}', lebar(g)); ok('satu h1', g.locator('h1').count() == 1)
        ok('kanvas ombak', g.evaluate("document.querySelector('#ombak').height>10"))
        g.evaluate(KE, ['#jenama', 0]); g.wait_for_timeout(900); g.click('#pilih button:nth-child(3)'); ok('borang reka', g.locator('#bj-r').is_visible() and not g.locator('#bj-p').is_visible())
        g.fill('#bj-n', '<b>ALI</b>'); g.fill('#bj-o', '9x'); ok('nombor sahaja', g.input_value('#bj-o') == '9'); g.locator('#bj-w button').nth(1).click(); ok('warna', g.locator('#bj-w button').nth(1).get_attribute('aria-pressed') == 'true')
        g.evaluate(KE, ['#pf-w', .8]); g.wait_for_timeout(600); ok('simpan tersembunyi', not g.locator('#pf-s').is_visible()); g.evaluate("window.K0=navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);navigator.mediaDevices.getUserMedia=async o=>(window.AL=await K0(o));0")
        g.click('#pf-a'); g.wait_for_function("!document.querySelector('#pf-a').disabled", timeout=60000); ok('jalur siap', g.locator('#pf-s').is_visible() and (g.get_attribute('#pf-s', 'href') or '').startswith('data:image/png')); ok('kamera ditutup', g.evaluate("AL.getTracks().every(t=>t.readyState==='ended')"))
        g.evaluate(KE, ['#bz', 0]); g.locator('#bz input').focus(); g.keyboard.press('ArrowRight'); ok('banding papan kekunci', float(g.evaluate("getComputedStyle(document.querySelector('#bz')).getPropertyValue('--x')")) != 50)
        if w > 900:
            g.evaluate(KE, ['#sn', 0]); g.wait_for_timeout(300); g.locator('#sn li:not(.jr)').nth(1).hover(); g.wait_for_timeout(500); ok('jalur hover', g.evaluate("parseFloat(document.querySelector('.jr').style.height)>30") and g.locator('#pv.on').count() == 1)
        g.evaluate(KE, ['#fl-w', .5]); g.wait_for_timeout(300); t = g.inner_text('#fl-j'); g.click('#fl-j'); ok('jeda filem', g.inner_text('#fl-j') != t)
        g.evaluate(KE, ['#hubungi', 0]); g.click('#salin'); g.wait_for_timeout(100); ok('salin e-mel', g.inner_text('#salin') != 'Salin'); ok('ralat ' + '; '.join(g.r)[:200], not g.r); g.context.close()
        g = buka(b, w, h, 'templates/biz-chalet-laut.html'); ok(f'chalet limpah {w}', lebar(g)); ok('jam mula', g.inner_text('#jam') == '06:15')
        g.evaluate(KE, ['#atas', .95]); [g.wait_for_timeout(500) for _ in range(40) if g.inner_text('#jam') <= '20:30']; g.wait_for_timeout(600); ok('jam malam ' + g.inner_text('#jam'), g.inner_text('#jam') > '20:30'); ok('babak malam', g.locator('#ms button').nth(4).get_attribute('aria-current') == 'step'); ok('3D dilukis', g.evaluate(ISI, '#p1>canvas') > 25)
        for i, s in enumerate((.04, .4, .67, .95)): g.evaluate(KE, ['#lawat', s]); g.wait_for_timeout(2600); ok(f'bilik {i}', g.locator('#bk button').nth(i).get_attribute('aria-current') == 'step' and g.evaluate(ISI, '#p2>canvas') > 25)
        ok('tajuk bilik', g.inner_text('#lt') == 'Bilik utama'); g.evaluate(KE, ['.dk', 0]); g.locator('#sn button').nth(2).click(); ok('dekat', 'Enam anak tangga' in g.inner_text('#dp')); g.click('#lampu'); ok('lampu', g.get_attribute('#lampu', 'aria-pressed') == 'true')
        g.evaluate(KE, ['#tempah', 0]); g.fill('#tarikh', '2031-01-03'); ok('Jumaat+Sabtu', g.inner_text('#jumlah') == 'RM780'); g.click('[data-s=malam] button:last-child'); ok('tambah malam biasa', g.inner_text('#jumlah') == 'RM1,100'); g.locator('.tm').nth(0).click(); ok('BBQ', g.inner_text('#jumlah') == 'RM1,145' and 'set BBQ' in g.inner_text('#mesej'))
        for _ in range(4): g.locator('[data-s=tetamu] button').last.click(force=True)
        ok('had tetamu', g.inner_text('[data-s=tetamu] output') == '6' and g.locator('[data-s=tetamu] button').last.is_disabled()); g.fill('#tarikh', '2020-01-01'); ok('tarikh lalu', g.inner_text('#jumlah') == 'RM0' and g.locator('#salin').is_disabled()); ok('ralat ' + '; '.join(g.r)[:200], not g.r); g.context.close()
    # gerakan dikurangkan + English
    for f in ('port-kristal', 'biz-chalet-laut'):
        g = buka(b, 390, 844, f'templates/{f}.html', reduced_motion='reduce'); ok('gerakan dikurangkan ' + f, lebar(g) and not g.r); g.context.close()
        g = buka(b, 1100, 640, f'templates-en/{f}.html'); ok('English ' + f, lebar(g) and not g.r and g.evaluate('document.documentElement.lang') == 'en'); g.context.close()
    b.close()
    # tanpa WebGL dan tanpa kamera
    b = p.chromium.launch(args=['--disable-gpu', '--disable-3d-apis'])
    for f in ('port-kristal', 'biz-chalet-laut'):
        g = buka(b, 1100, 640, f'templates/{f}.html'); r = [x for x in g.r if 'WebGL' not in x]; ok(f'tanpa WebGL {f} {r[:1]}', not r and lebar(g))
        if f[0] == 'b': g.evaluate(KE, ['#tempah', 0]); g.fill('#tarikh', '2031-01-03'); ok('tempahan tanpa 3D', g.inner_text('#jumlah') == 'RM780')
        g.context.close()
    b.close()
print(f'{n - len(gagal)}/{n} lulus'); sys.exit(bool(gagal))
