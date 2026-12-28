"""Pembina Laman, 12 ciri CSS baharu, Belajar MCP dan kit MCP."""
import html, json, re, subprocess, sys, time, urllib.request, zipfile
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[2]; B = 'http://127.0.0.1:8770/katalog-efek-html/'
n = 0; gagal = []
def ok(nama, x):
    global n; n += 1
    if not x: gagal.append(nama); print(' GAGAL ', nama)

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in ((1366, 900), (390, 844)):
        c = b.new_context(viewport={'width': w, 'height': h}, accept_downloads=True, reduced_motion='reduce'); g = c.new_page()
        ralat = []; g.on('pageerror', lambda e: ralat.append(str(e)))
        g.goto(B + 'bina-laman.html?set=kedai'); g.wait_for_timeout(700)
        ok('halaman tidak melompat', g.evaluate('scrollY') == 0)
        f = g.frame_locator('#pv'); baris = g.locator('#senarai > li')
        a = baris.count(); ok('bahagian awal', a >= 5)
        kotak = g.locator('#pv').bounding_box(); ok(f'pratonton cukup lebar {w}', kotak['width'] > w * .55)
        # ubah teks (dengan cubaan suntikan)
        h1 = f.locator('h1'); h1.click(); h1.fill('Kedai <b onclick=x>Uji</b>'); g.locator('#nama').click(); g.wait_for_timeout(200)
        ok('teks disimpan sebagai teks', '&lt;b onclick' in g.evaluate('BINA.eksport()'))
        g.fill('#nama', 'Warung Uji'); g.fill('#wa', '012-345 6789'); g.locator('#wa').blur(); g.wait_for_timeout(300)
        k = g.evaluate('BINA.eksport()'); ok('nama', 'Warung Uji' in k); ok('whatsapp', 'wa.me/60123456789' in k)
        # tambah, buang, undur
        g.click('#tambah'); ok('dialog', g.locator('#dlg').evaluate('d=>d.open')); g.locator('#pilihan button').nth(8).click(); g.wait_for_timeout(200)
        ok('tambah', baris.count() == a + 1)
        nama = baris.nth(1).inner_text(); baris.nth(1).locator('button').nth(-2).click(); g.wait_for_timeout(150); ok('susun', baris.nth(2).inner_text().split('\n')[0] == nama.split('\n')[0])
        baris.nth(2).locator('button').last.click(); g.wait_for_timeout(150); ok('buang', baris.count() == a)
        g.click('#undur'); g.wait_for_timeout(150); ok('undur', baris.count() == a + 1)
        # gambar sendiri
        g.goto(B + 'bina-laman.html?set=kedai'); g.wait_for_timeout(500)
        with g.expect_file_chooser() as fc: f.locator('[data-g]').first.click()
        fc.value.set_files(str(next((R / 'img/og').glob('*.png')))); g.wait_for_timeout(1200); ok('gambar', 'data:image/' in g.evaluate('BINA.eksport()'))
        g.reload(); g.wait_for_timeout(500)
        for s in ('kedai', 'servis', 'portfolio', 'acara'):
            g.goto(B + f'bina-laman.html?set={s}'); g.wait_for_timeout(400)
            with g.expect_download() as d: g.click('#muat')
            fail = Path(d.value.path()); kod = fail.read_text(); ok(f'{s} nama fail', d.value.suggested_filename == 'index.html')
            ok(f'{s} tiada JS', '<script' not in kod and 'contenteditable' not in kod and 'data-t=' not in kod)
            v = c.new_page(); v.set_content(kod)
            for lebar in (1366, 390, 320): v.set_viewport_size({'width': lebar, 'height': 800}); ok(f'{s} limpah {lebar}', v.evaluate('document.documentElement.scrollWidth<=innerWidth'))
            ok(f'{s} satu h1', v.locator('h1').count() == 1); v.close()
        # CSS baharu
        g.goto(B + 'css-baharu.html'); g.wait_for_timeout(600); ok('12 ciri disenarai', g.locator('#sk li').count() == 12)
        ok('12 demo', g.locator('#dir iframe').count() == 12); ok('limpah css', g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        # Belajar MCP
        g.goto(B + 'belajar-mcp.html'); g.wait_for_timeout(600)
        for i in range(5): g.click('#sm-n')
        ok('simulasi penuh', g.locator('#sm-l li').count() == 6 and g.inner_text('#sm-k') == '6 / 6'); g.click('#sm-n'); ok('main semula', g.locator('#sm-l li').count() == 1)
        g.locator('#sm-q button').nth(1).click(); [g.click('#sm-n') for _ in range(3)]; ok('simulasi ralat', 'isError' in g.inner_text('#sm-l'))
        for i, j in enumerate((0, 1, 2, 0, 1, 2)): g.locator('#gm .it').nth(i).locator('button').nth(j).click()
        ok('permainan 6/6', '6 / 6' in g.inner_text('#gm-m'))
        for i, j in enumerate((1, 0, 1, 1)): g.locator('#qz .qzb').nth(i).locator('.o').nth(j).click()
        ok('kuiz betul', g.locator('#qz .o.y').count() == 4 and g.locator('#qz .o.n').count() == 0); ok('limpah mcp', g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        ok('tiada ralat JS ' + '; '.join(ralat), not ralat); c.close()
    b.close()

# Kit MCP: kod di halaman = fail = ZIP, dan benar-benar berjalan
php = (R / 'php-kit/mcp-mula/index.php').read_text()
m = re.search(r'id="kod"[^>]*>(.*?)</pre>', (R / 'belajar-mcp.html').read_text(), re.S); ok('kod halaman = kit', html.unescape(m[1]) == php.rstrip())
with zipfile.ZipFile(R / 'php-kit/mcp-mula-php-kit.zip') as z: ok('zip = kit', z.read('mcp-mula/index.php').decode() == php)
s = subprocess.Popen(['php', '-S', '127.0.0.1:8793', '-t', str(R / 'php-kit/mcp-mula')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
def panggil(m, p=None):
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8793/index.php', json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p or {}}).encode(), {'Content-Type': 'application/json'})); return json.load(r)
try:
    ok('kit initialize', 'protocolVersion' in panggil('initialize', {'protocolVersion': '2025-06-18'})['result'])
    ok('kit 2 alat', [x['name'] for x in panggil('tools/list')['result']['tools']] == ['cari_menu', 'kira_jumlah'])
    ok('kit kira', '28.50' in str(panggil('tools/call', {'name': 'kira_jumlah', 'arguments': {'makanan': 'laksa', 'kuantiti': 3}})))
    for a in ({'makanan': 'piza', 'kuantiti': 3}, {'makanan': 'laksa', 'kuantiti': -1}, {'makanan': ['x'], 'kuantiti': 1}, {}):
        r = panggil('tools/call', {'name': 'kira_jumlah', 'arguments': a}); ok(f'kit tolak {a}', 'error' in r or r['result'].get('isError'))
finally: s.terminate()
print(f'{n - len(gagal)}/{n} lulus'); sys.exit(bool(gagal))
