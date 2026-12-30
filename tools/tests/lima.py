"""Lima templat bukan 3D (v9.62): fungsi utama, muat di telefon dan salinan English."""
import sys
from playwright.sync_api import sync_playwright
U = 'http://localhost:8770/codeweb/'; G = 0
def cek(n, ok, x=''):
    global G; G += not ok; print('LULUS' if ok else 'GAGAL', n, x)
with sync_playwright() as p:
    b = p.chromium.launch()
    for lebar, dir in ((390, 'templates'), (1280, 'templates'), (360, 'templates-en')):
        en = dir[-2:] == 'en'; c = b.new_context(viewport={'width': lebar, 'height': 800}, has_touch=lebar < 500, is_mobile=lebar < 500, service_workers='block'); t = f'[{lebar} {dir[-2:]}]'
        c.route('**/api.waktusolat.app/**', lambda r: r.abort()); c.route('**/waktu-solat.php**', lambda r: r.abort())
        def buka(i):
            g = c.new_page(); g.ralat = []; g.set_default_timeout(30000); g.on('pageerror', lambda e: g.ralat.append(str(e))); g.goto(f'{U}{dir}/{i}.html'); g.wait_for_timeout(900)
            cek(f'{t} {i} muat', g.evaluate('innerWidth') == lebar and g.evaluate('document.documentElement.scrollWidth') <= lebar, g.evaluate('[innerWidth,document.documentElement.scrollWidth]')); return g
        def tutup(g, i): cek(f'{t} {i} tiada ralat', not g.ralat, g.ralat[:2]); g.close()
        W = lambda g, k: g.evaluate(f"getComputedStyle(document.querySelector('#lg')).getPropertyValue('--{k}')")
        # Masjid (luar talian: waktu contoh)
        g = buka('masjid'); cek(t + ' masjid: 6 waktu', g.locator('#times button').count() == 6 and 'err' in g.get_attribute('#src', 'class')); g.click('[data-k=dhuhr]'); g.wait_for_timeout(2500); a = W(g, 's1'); siang = g.get_attribute('#su', 'class'); g.evaluate("document.querySelector('[data-k=isha]').click()"); g.wait_for_timeout(2500); cek(t + ' masjid: langit berubah', W(g, 's1') != a and 'malam' in g.get_attribute('#su', 'class') and 'malam' not in siang)
        g.select_option('#zon', 'JHR02'); g.wait_for_timeout(300); cek(t + ' masjid: zon disimpan', 'JHR02' in g.evaluate("localStorage.getItem('masjid-zon')")); g.click('#sumb [data-r="50"]'); g.wait_for_timeout(1500); cek(t + ' masjid: tabung', g.inner_text('#gNow') == 'RM 98,450', g.inner_text('#gNow')); tutup(g, 'masjid')
        # Kurier
        g = buka('kurier'); g.fill('#no', 'salah'); g.click('#f .btn'); cek(t + ' kurier: nombor salah', g.locator('#sl').is_visible()); g.click('[data-n="LP2026MY44001"]'); g.wait_for_timeout(2500); cek(t + ' kurier: semua cop', g.locator('.cop').count() == 6); g.evaluate("document.querySelector('#kg').value=5;document.querySelector('#kg').dispatchEvent(new Event('input'))"); g.locator('[name=z]').nth(1).check(force=True); g.locator('[name=ty]').nth(1).check(force=True); cek(t + ' kurier: kadar', g.inner_text('#out') == 'RM 22.80', g.inner_text('#out'))
        g.click('#hs'); g.wait_for_timeout(1000); nb = g.evaluate('nb'); cek(t + ' kurier: label', nb in g.inner_text('#lb')); g.click('#jj'); g.wait_for_timeout(500); cek(t + ' kurier: jejak label baharu', g.inner_text('#rno') == nb and g.locator('.cop').count() == 1); tutup(g, 'kurier')
        # Salon
        g = buka('salon'); g.click('[data-g="0"]'); g.click('[data-w="3"]'); g.evaluate("document.querySelector('#pj').value=50;document.querySelector('#pj').dispatchEvent(new Event('input'))"); g.click('#pk'); g.wait_for_timeout(900); cek(t + ' salon: padan servis', g.inner_text('#tot') == 'RM485', g.inner_text('#tot')); g.check('#addon'); cek(t + ' salon: tambahan', g.inner_text('#tot') == 'RM515'); g.fill('#tl', '0123456789'); g.click('#bf .btn'); cek(t + ' salon: masa wajib', g.locator('#ok a').count() == 0 and g.locator('.ok').count() == 1); g.locator('#ms button:not(:disabled)').first.click(); g.click('#bf .btn'); cek(t + ' salon: hantar', 'wa.me' in g.get_attribute('#ok a', 'href')); tutup(g, 'salon')
        # HR
        g = buka('sis-hr'); k = g.locator('#cb').bounding_box(); L = g.locator('#ln').bounding_box(); X = k['x'] + 30; Y = k['y'] + 30
        g.mouse.move(X, Y); g.mouse.down(); g.mouse.move(X + 40, Y, steps=3); g.mouse.up(); g.wait_for_timeout(400); cek(t + ' HR: luncur separuh tidak daftar', not g.evaluate('!!D.att[today]')); g.mouse.move(X, Y); g.mouse.down(); g.mouse.move(X + L['width'], Y, steps=6); g.mouse.up(); g.wait_for_timeout(400); cek(t + ' HR: daftar masuk', g.evaluate('!!D.att[today]')); g.focus('#cb'); g.keyboard.press('Enter'); cek(t + ' HR: daftar keluar (kekunci)', g.locator('.siapk').count() == 1)
        g.click('[data-t=cuti]'); g.fill('#lr', '<b>ujian</b>'); g.click('#lf .btn'); g.click('[data-r=admin]'); g.wait_for_timeout(300); n = g.evaluate("D.lv.filter(l=>l.s==='" + ('Pending' if en else 'Menunggu') + "').length"); cek(t + ' HR: permohonan masuk', n == 4, n); q = g.locator('.kt').last.bounding_box(); g.mouse.move(q['x'] + 150, q['y'] + 60); g.mouse.down(); g.mouse.move(q['x'] + 320, q['y'] + 60, steps=6); g.mouse.up(); g.wait_for_timeout(700); cek(t + ' HR: leret lulus', g.evaluate('D.lv[0].s') == ('Approved' if en else 'Diluluskan'), g.evaluate('D.lv[0].s')); g.click('[data-p="0"]'); g.wait_for_timeout(700); cek(t + ' HR: tolak', g.evaluate('D.lv[1].s') == ('Rejected' if en else 'Ditolak')); g.click('[data-r=staf]'); g.click('[data-t=slip]'); cek(t + ' HR: slip', '4,442.40' in g.inner_text('.brh'), g.inner_text('.brh')); g.click('#sqlfab'); cek(t + ' HR: SQL', 'CREATE TABLE' in g.inner_text('#sqlp')); tutup(g, 'HR')
        # Gym
        g = buka('gym'); a = g.evaluate("+document.querySelector('#bb').style.getPropertyValue('--wg')"); g.click('[data-p="4"]'); g.wait_for_timeout(700); cek(t + ' gym: huruf bertambah berat', g.evaluate("+document.querySelector('#bb').style.getPropertyValue('--wg')") >= a and g.inner_text('#kg') == '160 kg', g.inner_text('#kg')); k = g.locator('#th').bounding_box(); g.mouse.move(k['x'] + 90, k['y'] + 30); g.mouse.down(); g.wait_for_timeout(2600); g.mouse.up(); g.wait_for_timeout(1200); cek(t + ' gym: angkat', g.inner_text('#ul') == '1' and g.inner_text('#jk') == '160 kg', g.inner_text('#ul')); g.locator('.kls:not(:disabled)').first.click(); cek(t + ' gym: tempah kelas', g.locator('.kls.ambil').count() == 1); g.evaluate("document.querySelector('#wt').value=95;document.querySelector('#wt').dispatchEvent(new Event('input'))"); cek(t + ' gym: BMI', g.inner_text('#bmiN') == '32.9'); tutup(g, 'gym'); c.close()
    b.close()
print('LULUS SEMUA' if not G else f'GAGAL {G}'); sys.exit(bool(G))
