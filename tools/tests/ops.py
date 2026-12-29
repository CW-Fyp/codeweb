"""Job Operasi dan Inventori QR: aliran penuh pada 390px (jualan -> job -> serah; imbas -> stok -> label), QR sah, tiada XSS, pautan antara dua templat, kit PHP."""
import base64, math, os, re, subprocess, tempfile, shutil, sqlite3, time
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); B = 'http://localhost:8770/codeweb/'; bad = []
def ok(n, x):
    if not x: bad.append(n); print('GAGAL', n)
JS_BACA = "async t=>{const i=new Image();i.src='data:image/svg+xml,'+encodeURIComponent(qr(t).replace('<svg','<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"310\" height=\"310\"'));await i.decode();const c=document.createElement('canvas');c.width=c.height=310;const x=c.getContext('2d');x.drawImage(i,0,0,310,310);return jsQR(x.getImageData(0,0,310,310).data,310,310)?.data}"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream']); c = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, permissions=['camera'], service_workers='block')
    g = c.new_page(); g.on('pageerror', lambda e: ok('ralat JS: ' + str(e)[:120], False)); w = g.wait_for_timeout
    g.goto(B + 'templates/ops-job-operasi.html'); w(700); ok('mula di OS', g.locator('#os.on .kad-ops').count() == 1); g.click('.mod[data-ke=jual]'); w(600)
    g.fill('[name=nama]', '<img src=x onerror=alert(1)> Sdn'); g.fill('[name=orang]', 'Ali'); g.fill('[name=tel]', '012-3456789'); g.fill('.brg input[name=b]', 'Mesin A'); g.click('#borang .besar'); w(200); ok('alamat wajib', 'alamat' in g.inner_text('#kata'))
    g.fill('[name=alamat]', 'Jalan 1'); g.check('[name=pasang]'); g.check('[name=urgent]'); g.click('#borang .besar'); w(800); ok('masuk operasi', g.evaluate('location.hash') == '#hari' and 'masuk ke Operasi' in g.inner_text('#kata')); ok('XSS', g.locator('.job img').count() == 0)
    ok('satu invois satu job', g.evaluate('(()=>{const n=D.job.length;jobDaripadaDokumen(D.dok[0]);jobDaripadaDokumen(D.dok[0]);return D.job.length===n})()'))
    JB = "D.job.find(j=>j.pelanggan.nama.includes('Sdn'))"; buka = lambda: (g.evaluate(f'butiran({JB}.id)'), w(500))
    def leret():
        x = g.locator('[data-geser]').bounding_box(); y = x['y'] + 36; g.mouse.move(x['x'] + 30, y); g.mouse.down(); g.mouse.move(x['x'] + 180, y, steps=4); g.mouse.move(x['x'] + x['width'] - 5, y, steps=4); g.mouse.up(); w(400)
    g.locator('.job .utama').first.click(); w(500); g.fill('[data-m=tarikh]', g.evaluate('HARI()')); w(200); g.fill('[data-m=masa]', '18:00'); w(200); g.click('[data-jadual]'); w(200); g.click('[data-sah]'); w(200)
    leret(); ok('krew wajib', g.evaluate(JB + '.status') == 'jadual'); g.click('[data-krew=k1]'); leret(); ok('barang wajib', g.evaluate(JB + '.status') == 'jadual'); g.check('[data-brg="0"]'); leret(); ok('bertolak', g.evaluate(JB + '.status') == 'jalan')
    buka(); leret(); ok('sampai', g.evaluate(JB + '.status') == 'sampai'); buka(); g.fill('#bk-n', 'Siti'); leret(); ok('tandatangan wajib', g.evaluate(JB + '.status') == 'sampai')
    g.evaluate("document.querySelector('#tt').scrollIntoView({block:'center'})"); w(300); x = g.locator('#tt').bounding_box(); g.mouse.move(x['x'] + 40, x['y'] + 80); g.mouse.down(); [g.mouse.move(x['x'] + 40 + i * 8, x['y'] + 80 + math.sin(i / 2) * 30) for i in range(25)]; g.mouse.up(); leret(); ok('siap', g.evaluate(JB + '.status') == 'siap')
    g.reload(); w(600); ok('kekal selepas muat semula', g.evaluate(JB + '.bukti.nama') == 'Siti'); g.evaluate("pergi('jual')"); w(600); g.click('[data-invois]'); ok('sebut harga jadi invois', g.evaluate("D.job.find(j=>j.id=='JOB-0149').status") == 'baru' and g.evaluate('D.job.length') == 10)
    for m in ('os', 'hari', 'jadual', 'jual'): g.evaluate(f"pergi('{m}')"); w(500); ok('limpah ' + m, g.evaluate('document.documentElement.scrollWidth') <= 390)
    # inventori
    g.goto(B + 'templates/ops-inventori-qr.html'); w(900); g.add_script_tag(url='../templates/pustaka/jsqr.min.js'); ok('semua QR sah', all(g.evaluate(JS_BACA, f'BRG-{i:04}') == f'BRG-{i:04}' for i in range(1, 60, 3)))
    g.click('.im'); w(900); g.click('[data-cuba="BRG-0002"]'); [g.evaluate("terima('BRG-0002')") for _ in range(12)]; g.evaluate("terima('brg-0005')"); ok('tak lebih stok', g.evaluate("troli.find(t=>t.id=='BRG-0002').q") == 9); g.fill('#kod', '8'); g.click('#manual button'); ok('habis disekat', 'habis' in g.inner_text('#kmsg'))
    g.click('#simpan'); w(500); ok('stok keluar', g.evaluate("cariId('BRG-0002').q") == 0 and g.evaluate("cariId('BRG-0005').q") == 85); ok('kamera ditutup', g.evaluate('strim===null')); g.click('#kata button'); ok('batal', g.evaluate("cariId('BRG-0002').q") == 9)
    g.click('.navb [data-ke=barang]'); w(300); g.click('[data-baru]'); g.fill('[name=n]', '<b>X</b>'); g.fill('[name=q]', '7'); g.click('#bf .besar'); w(300); ok('barang baharu', g.evaluate("cariId('BRG-0019').q") == 7 and g.locator('#dl-n b').count() == 0); g.click('[data-tutup]')
    g.click('.navb [data-ke=label]'); g.click('[data-pilih="1"]'); g.evaluate('window.print=()=>{window.pp=1}'); g.click('#b-cetak'); ok('cetak 19', g.evaluate("pp===1&&document.querySelectorAll('#cetak .c').length===19"))
    g.click('.navb [data-ke=rekod]'); g.keyboard.type('BRG-0006'); g.keyboard.press('Enter'); w(500); ok('pembaca USB', g.evaluate("muka=='imbas'&&troli[0].id=='BRG-0006'")); g.click('[data-keluar]')
    g.evaluate("cariId('BRG-0010').q=5;catat('keluar',[{id:'BRG-0010',q:1}],'JOB-0144')"); ok('job bertanda', g.evaluate("bacaJob().job.find(j=>j.id=='JOB-0144').barang[0].ok") == 1)
    for m in ('rak', 'barang', 'label', 'rekod'): g.evaluate(f"pergi('{m}')"); w(300); ok('limpah ' + m, g.evaluate('document.documentElement.scrollWidth') <= 390)
    # kit PHP dengan SQLite
    if shutil.which('php'):
        T = tempfile.mkdtemp(); shutil.copy(R + '/php-kit/ops/api.php', T); sqlite3.connect(T + '/d.db').executescript(open(R + '/php-kit/ops/skema.sql').read().replace('AUTO_INCREMENT', 'AUTOINCREMENT')); open(T + '/config.php', 'w').write(f"<?php return ['dsn'=>'sqlite:{T}/d.db','staf'=>fn()=>isset($_COOKIE['tetamu'])?null:'u1'];")
        s = subprocess.Popen(['php', '-S', '127.0.0.1:8792', '-t', T], stderr=subprocess.DEVNULL); time.sleep(1); A = 'http://127.0.0.1:8792/api.php'; q = b.new_context().request
        try:
            k = q.get(A + '?stok=1').json()['csrf']; H = {'X-CSRF': k}; post = lambda d: q.post(A, headers=H, data=d); ok('CSRF', q.post(A, data={'jenis': 'job', 'data': {}}).status == 403)
            ok('barang API', post({'jenis': 'barang', 'data': {'id': 'BRG-0001', 'n': 'Pita', 'lok': 'A-1-1', 'q': 3, 'min': 1, 'maks': 9}}).json()['barang'][0]['q'] == 3); gr = lambda n, i='BRG-0001': post({'jenis': 'gerak', 'data': {'jenis': 'keluar', 'baris': [{'id': i, 'q': n}], 'job': ''}}).status
            ok('stok tak negatif', (gr(2), gr(2), gr(1)) == (200, 409, 200)); ok('kuantiti pelik', gr(-5) == 409 and gr(1, "x' OR 1=1") == 409); j = {'id': 'JOB-0001', 'dok': 'INV-2001', 'status': 'baru'}
            ok('job API', post({'jenis': 'job', 'data': j}).status == 200 and post({'jenis': 'job', 'data': {**j, 'status': 'siap'}}).status == 200); ok('job lain tak ditindih', post({'jenis': 'job', 'data': {**j, 'dok': 'INV-2002'}}).status == 409); ok('invois sama tak berganda', post({'jenis': 'job', 'data': {**j, 'id': 'JOB-0002'}}).status == 409)
            ok('perlu log masuk', q.get(A, headers={'Cookie': 'tetamu=1'}).status == 401)
        finally: s.terminate(); shutil.rmtree(T)
    b.close()
print('ops: GAGAL ' + str(len(bad)) if bad else 'ops: lulus')
raise SystemExit(bool(bad))
