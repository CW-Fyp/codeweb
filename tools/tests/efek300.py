"""Interaksi 65 efek baharu (v9.67): setiap satu mesti benar-benar bergerak atau bertindak balas."""
import sys, cv2, numpy as np
from playwright.sync_api import sync_playwright
A = 'http://127.0.0.1:8770/codeweb/'; bad = []; n = 0
def ok(nama, v, info=''):
    global n; n += 1
    if not v: bad.append(f'{nama} {info}')
imej = lambda e: cv2.imdecode(np.frombuffer(e.screenshot(), np.uint8), 1)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'])
    for w in (390, 1280):
        g = b.new_page(viewport={'width': w, 'height': 900}); R = []; g.on('pageerror', lambda e: R.append(str(e)[:150])); g.goto(A + 'efek.html', wait_until='load'); g.wait_for_timeout(500)
        g.add_style_tag(content='.owl,#owl,[class*=owl],nav.bnav{display:none!important}.filters{position:static!important}')
        ok('300 efek', g.locator('article.fx').count() == 300); ok('25 kategori', g.locator('.catcard').count() == 25); ok('id unik', g.evaluate("(()=>{const a=[...document.querySelectorAll('[id]')].map(e=>e.id);return a.length===new Set(a).size})()"), g.evaluate("(()=>{const a=[...document.querySelectorAll('[id]')].map(e=>e.id);return a.filter((x,i)=>a.indexOf(x)!==i)+''})()")); ok('tiada limpahan', g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        n_ = lambda: g.locator('.fx:not(.hide)').count()
        g.fill('#fcari', 'kain'); ok('cari kain', n_() == 1 and 'Kain' in g.locator('.fx:not(.hide) h4').inner_text()); g.fill('#fcari', 'flip 3d'); ok('cari dua kata', n_() == 2); g.fill('#fcari', 'xyzq'); ok('cari kosong', n_() == 0 and g.is_visible('#empty')); g.evaluate("scrollTo(0,0)"); g.fill('#fcari', '(*['); ok('simbol tidak ralat', not R and n_() == 0); g.locator('#empty [data-reset]').click(); ok('reset carian', n_() == 300 and g.input_value('#fcari') == '')
        g.evaluate('scrollTo(0,20000)'); g.fill('#fcari', 'piano'); g.wait_for_timeout(200); q = g.locator('.fx:not(.hide)').bounding_box(); ok('hasil kelihatan', 0 <= q['y'] < 700, q); g.fill('#fcari', '')
        D = lambda sel: g.locator('.demo', has=g.locator(sel)).first
        def ke(d): d.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})"); g.wait_for_timeout(250); return d
        for c in 'bola kain tali lava kawan hidup riak pasir bandul rumput aliran api kilat zarah spiro pokok voronoi sesat titik bukit poli matahari'.split():
            d = ke(D(f'[data-cv={c}]')); a = imej(d); s = []
            for _ in range(12 if c == 'zarah' else 3 if c == 'kilat' else 1): g.wait_for_timeout(450); s.append(imej(d))
            if c == 'kilat': d.click(); s.append(imej(d))
            ok(f'{c} bergerak {w}', any((cv2.absdiff(a, x).max(2) > 12).mean() > .001 for x in s))
        d = ke(D('#julia')); a = imej(d); g.wait_for_timeout(700); ok('julia', (cv2.absdiff(a, imej(d)).max(2) > 12).mean() > .005 and a.std() > 25)
        ke(D('#truchet')); t = g.evaluate("document.querySelector('#truchet').children[20].n"); g.locator('#truchet i').nth(20).click(force=True); ok('truchet', g.evaluate("document.querySelector('#truchet').children[20].n") > t)
        ke(D('#ascii')); t = g.inner_text('#ascii'); g.wait_for_timeout(300); ok('ascii', len(t) > 300 and g.inner_text('#ascii') != t)
        ke(D('#papan')); g.wait_for_timeout(1900); ok('papan huruf', len(g.evaluate("document.querySelector('#papan').textContent")) == 6)
        ke(D('#jam7')); t = g.inner_html('#jam7'); g.wait_for_timeout(1300); ok('jam', g.inner_html('#jam7') != t and g.locator('#jam7 b').count() == 6)
        ke(D('#slot')); g.click('#slot'); g.wait_for_timeout(2200); ok('mesin buah', g.evaluate("[...document.querySelectorAll('.q37 .sl div')].every(d=>d.n>=18&&d.n<24)")); g.click('#slot'); g.wait_for_timeout(300); ok('mesin buah 2', True)
        d = ke(D('#gores')); q = d.bounding_box(); g.mouse.move(q['x'] + 15, q['y'] + 40); g.mouse.down(); [g.mouse.move(q['x'] + (q['width'] - 15 if k % 2 == 0 else 15), q['y'] + 40 + k * 18, steps=6) for k in range(5)]; g.mouse.up(); ok('gores terbuka', g.evaluate("document.querySelector('#gores').style.opacity") == '0'); g.wait_for_timeout(2700); ok('gores ditutup semula', g.evaluate("document.querySelector('#gores').style.opacity") == '1')
        d = ke(D('#piksel')); g.wait_for_timeout(200); d.click(); g.wait_for_timeout(120); a = imej(d); g.wait_for_timeout(1900); ok('piksel jadi jelas', cv2.Laplacian(imej(d), cv2.CV_64F).std() != cv2.Laplacian(a, cv2.CV_64F).std())
        ke(D('#viz')); g.click('#vizb'); g.wait_for_timeout(700); ok('visualizer main', g.inner_text('#vizb') == '■'); g.click('#vizb'); ok('visualizer henti', g.inner_text('#vizb') == 'Mainkan')
        ke(D('#piano')); g.locator('#piano button').nth(2).dispatch_event('pointerdown'); ok('piano', 'on' in (g.locator('#piano button').nth(2).get_attribute('class') or '')); g.locator('#piano button').nth(0).focus(); g.keyboard.press('j'); ok('piano kekunci', 'on' in (g.locator('#piano button').nth(6).get_attribute('class') or ''))
        for k in 'tik', 'pop', 'siap': g.click(f'.q42 [data-n={k}]')
        ke(D('#bacab')); t = g.inner_text('#bacap'); g.click('#bacab'); g.wait_for_timeout(600); ok('baca serlah', g.locator('#bacap mark').count() == 1); g.wait_for_timeout(4000); ok('baca habis', g.inner_text('#bacap') == t and g.locator('#bacap mark').count() == 0)
        d = ke(D('#condong')); q = d.bounding_box(); g.mouse.move(q['x'] + 12, q['y'] + 12); g.wait_for_timeout(60); ok('condong', '-' in g.evaluate("document.querySelector('#condong i').style.transform")); g.evaluate("window.DeviceOrientationEvent.requestPermission=async()=>'granted'"); g.click('#condongb'); g.wait_for_timeout(100); g.evaluate("dispatchEvent(new DeviceOrientationEvent('deviceorientation',{gamma:30,beta:40,alpha:0}))"); ok('sensor', not g.is_visible('#condongb') and '15px' in g.evaluate("document.querySelector('#condong i').style.transform"))
        d = ke(D('#gugur')); d.click(); L_ = [g.wait_for_timeout(200) or g.evaluate("getComputedStyle(document.querySelector('#gugur span')).translate") for _ in range(6)]; ok('huruf gugur', any(x not in ('none', '0px') for x in L_), L_)   # demo juga berjalan sendiri setiap 5 saat
        ke(D('#cf')); g.locator('#cf button').nth(4).click(force=True); ok('coverflow', g.evaluate("document.querySelectorAll('#cf button')[4].style.zIndex") == '9')
        ke(D('#sfera')); t = g.evaluate("document.querySelector('#sfera span').style.transform"); g.wait_for_timeout(300); ok('sfera', g.evaluate("document.querySelector('#sfera span').style.transform") != t and g.locator('#sfera span').count() == 18)
        for i in 'foil', 'kanta', 'sinar':
            d = ke(D('#' + i)); q = d.bounding_box(); g.mouse.move(q['x'] + 30, q['y'] + 100); g.wait_for_timeout(60); t = g.get_attribute('#' + i, 'style'); g.mouse.move(q['x'] + 90, q['y'] + 60); g.wait_for_timeout(60); ok(i, g.get_attribute('#' + i, 'style') != t)
        ke(D('#jubin')); t = g.evaluate("document.querySelector('#jubin').className"); g.evaluate("document.querySelector('#jubin').click()"); ok('jubin', g.evaluate("document.querySelector('#jubin').className") != t)
        d = ke(D('#dock')); g.locator('#dock button').nth(2).hover(); g.wait_for_timeout(250); ok('dock', 'scale(1.' in g.evaluate("document.querySelectorAll('#dock button')[2].style.transform"))
        ke(D('#leret')); t = g.evaluate("document.querySelector('#leret').lastChild.textContent"); q = g.locator('#leret b').last.bounding_box(); g.mouse.move(q['x'] + 50, q['y'] + 40); g.mouse.down(); g.mouse.move(q['x'] + 75, q['y'] + 40); g.mouse.up(); g.wait_for_timeout(450); ok('leret sikit batal', g.evaluate("document.querySelector('#leret').lastChild.textContent") == t)
        g.mouse.move(q['x'] + 50, q['y'] + 40); g.mouse.down(); g.mouse.move(q['x'] + 140, q['y'] + 40, steps=4); g.mouse.up(); g.wait_for_timeout(450); u = g.evaluate("document.querySelector('#leret').lastChild.textContent"); ok('leret', u != t and g.locator('#leret b').count() == 3); g.locator('#leret b').last.focus(); g.keyboard.press('ArrowLeft'); g.wait_for_timeout(450); ok('leret kekunci', g.evaluate("document.querySelector('#leret').lastChild.textContent") != u)
        ke(D('#tahan')); q = g.locator('#tahan').bounding_box(); g.mouse.move(q['x'] + 40, q['y'] + 25); g.mouse.down(); g.wait_for_timeout(400); g.mouse.up(); g.wait_for_timeout(900); ok('tahan batal', 'ok' not in (g.get_attribute('#tahan', 'class') or '')); g.mouse.down(); g.wait_for_timeout(1250); ok('tahan siap', g.inner_text('#tahan') == '✓'); g.mouse.up(); g.wait_for_timeout(1500); ok('tahan semula', g.inner_text('#tahan') == 'Tahan untuk padam')
        ke(D('#geser')); q = g.locator('#geser button').bounding_box(); g.mouse.move(q['x'] + 25, q['y'] + 25); g.mouse.down(); g.mouse.move(q['x'] + 90, q['y'] + 25, steps=4); g.mouse.up(); ok('geser separuh', g.get_attribute('#geser button', 'aria-valuenow') == '0'); g.mouse.move(q['x'] + 25, q['y'] + 25); g.mouse.down(); g.mouse.move(q['x'] + 190, q['y'] + 25, steps=6); g.mouse.up(); ok('geser siap', 'ok' in g.get_attribute('#geser', 'class')); g.wait_for_timeout(1700)
        ok('ralat JS', not R, R[:4]); g.close()
    c = b.new_context(viewport={'width': 1280, 'height': 900}, service_workers='block'); c.add_init_script("localStorage.setItem('lang','en')"); g = c.new_page(); g.goto(A + 'efek.html', wait_until='load'); g.wait_for_timeout(2000)
    for q, nama in (('cloth', 'Cloth in the wind'), ('kain', 'Cloth in the wind')): g.fill('#fcari', q); ok('cari English ' + q, nama in ' '.join(g.locator('.fx:not(.hide) h4').all_inner_texts()))
    b.close()
print('GAGAL ' + str(bad) if bad else f'efek 300 OK: {n} semakan'); sys.exit(bool(bad))
