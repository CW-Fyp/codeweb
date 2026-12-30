# Ujian laman berbilang halaman: setiap laluan dibuka, dan aliran beli/langgan/tempah dijalankan hingga tamat.
# Guna: python3 tools/tests/laman_penuh.py [url asas] [id ...]
import sys, re
from playwright.sync_api import sync_playwright
U = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8770/codeweb'
SEMUA = ['app-muzik', 'shop-minyak-wangi', 'korp-jentera', 'hotel', 'travel']
IDS = sys.argv[2:] or SEMUA
LULUS = GAGAL = 0
MELAYU = re.compile(r'\b(yang|untuk|dengan|anda|kami|tidak|semua|boleh|sudah|dalam|daripada|sebelum|selepas|pilih|tambah|hari|malam|bilik|jumlah|bayaran|kembali)\b', re.I)

def ok(n, k, x=''):
    global LULUS, GAGAL
    if k: LULUS += 1
    else: GAGAL += 1; print('  GAGAL', n, x)

def tanda(g, s):
    # Tatal ke tengah dahulu supaya bar tetap (pemain, tempahan) tidak menutup kotak
    e = g.locator(s).first; e.evaluate("x=>x.scrollIntoView({block:'center',behavior:'instant'})"); g.wait_for_timeout(120); e.check(force=True)

def isi(g, d):
    for k, v in d.items(): g.fill(f'#u [name={k}]', v)

def ke(g, h): g.evaluate('h=>location.hash=h', '#/' + h); g.wait_for_timeout(350)
def T(g, s): return g.locator(s).first.inner_text()

def kad(g, borang):
    """Tukar ke kad, pastikan nombor salah ditolak, kemudian guna kad ujian."""
    tanda(g, f'{borang} input[value=kad]')
    g.fill(f'{borang} [name=kad]', '4242424242424241'); g.fill(f'{borang} [name=luput]', '0120'); g.fill(f'{borang} [name=cvv]', '1')
    ok('nombor kad berjarak', g.input_value(f'{borang} [name=kad]') == '4242 4242 4242 4241')
    g.locator(f'{borang} button:not([type=button])').last.click(); g.wait_for_timeout(200)
    ok('kad salah ditolak', g.locator(f'{borang} [aria-invalid=true]').count() >= 3)
    g.click(f'{borang} [data-a=kadUji]')

def rangkak(g, i, en, lebar):
    lihat, giliran = set(), ['#/']
    while giliran:
        h = giliran.pop(0)
        if h in lihat: continue
        lihat.add(h); g.evaluate('h=>location.hash=h', h); g.wait_for_timeout(160)
        r = g.evaluate('''()=>({w:Math.max(innerWidth,document.documentElement.scrollWidth),h1:document.querySelectorAll('#u h1').length,t:document.title,x:document.querySelector('#u').innerText,
          img:[...document.querySelectorAll('#u img')].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src')),L:[...document.querySelectorAll('a[href^="#/"]')].map(a=>a.getAttribute('href'))})''')
        ok(f'{i} {h} lebar', r['w'] <= lebar, r['w']); ok(f'{i} {h} h1', r['h1'] >= 1, r['h1']); ok(f'{i} {h} gambar', not r['img'], r['img'][:3])
        ok(f'{i} {h} tiada undefined', not re.search(r'undefined|NaN|\[object', r['x'] + r['t']), re.findall(r'.{20}(?:undefined|NaN|\[object).{10}', r['x'])[:2])
        if en: m = MELAYU.findall(re.sub(r'Malam Pasar|Sebelum Subuh|Surat Lama', '', r['x'] + r['t'])); ok(f'{i} {h} English', len(m) == 0, m[:6])
        giliran += [x for x in r['L'] if x not in lihat]
    return len(lihat)

def muzik(g, en):
    ke(g, 'album/malam'); g.click('#u .lg [data-a=mainLagu][data-v="1"]'); g.wait_for_timeout(1600)
    ok('lagu bermain', g.evaluate('S.main&&kedudukan()>.4')); ok('tajuk pemain', 'Apam Balik' in T(g, '#mt'))
    ok('bunyi keluar', g.evaluate('(()=>{const d=new Uint8Array(64);anal.getByteFrequencyData(d);return d.some(x=>x>20)})()'))
    g.evaluate("A.giliran()"); g.wait_for_timeout(200); ok('giliran', g.locator('#gil .lg li').count() == 4); g.click('#gil [data-a=tutup]')
    g.evaluate("$('#gs').value=500;$('#gs').dispatchEvent(new Event('change',{bubbles:true}))"); g.wait_for_timeout(200); ok('lompat ke tengah', 0 < g.evaluate('kedudukan()/lama(skrg())-.45') < .15)
    g.evaluate('for(let i=0;i<7;i++)pindah(1)'); g.wait_for_timeout(200); ok('had langkau pelan percuma', g.locator('#kt[open]').count() == 1); g.click('#kt [data-a=tutup]')
    g.evaluate("muat(['hujan0'])"); ok('muat turun perlu Pro', g.locator('#kt[open]').count() == 1); g.click('#kt [data-a=tutup]')
    g.evaluate("A.senBaru('hujan1')"); g.fill('#kt [name=nama]', '<b>Uji</b>'); g.click('#kt form .bt'); g.wait_for_timeout(400)
    ok('senarai baharu selamat', g.locator('#u h1 b').count() == 0 and '<b>Uji</b>' in T(g, '#u h1')); ok('lagu masuk senarai', g.locator('#u .lg li').count() == 1)
    ke(g, 'pelan'); g.click('[data-a=kitar][data-v=t]'); ok('harga tahunan', '12.42' in T(g, '#pl .ut'), T(g, '#pl .ut')[:40]); g.click('#pl .ut a'); g.wait_for_timeout(400)
    g.click('#bf button.bt'); ok('borang kosong ditolak', g.locator('#bf [aria-invalid=true]').count() >= 2)
    isi(g, dict(nama='Aina Contoh', emel='aina@contoh.my')); kad(g, '#bf'); g.click('#bf > button.bt'); g.wait_for_timeout(1500)
    ok('langganan aktif', g.evaluate("location.hash==='#/berjaya'&&pelan()==='pro'"))
    with g.expect_download(timeout=60000) as d: g.evaluate("void muat(['tiga3'])")
    b = open(d.value.path(), 'rb').read(); ok('WAV sah', b[:4] == b'RIFF' and len(b) > 2e6 and max(b[5000:400000:2]) > 0, len(b))
    ke(g, 'akaun'); g.click('[data-a=batal]'); g.click('[data-a=batalYa]'); g.wait_for_timeout(200); ok('batal langganan', g.locator('[data-a=sambung]').count() == 1)
    g.reload(); g.wait_for_timeout(400); ok('kekal selepas muat semula', g.evaluate("pelan()==='pro'&&S.sen.length===1"))

def wangi(g, en):
    ke(g, ''); a = T(g, '#jn'); g.evaluate("$('#js').value=14;$('#js').oninput()"); ok('waktu tukar wangi', T(g, '#jn') == 'Melur' and g.locator('#gm img.on').count() == 1, T(g, '#jn'))
    ke(g, 'wangian/kayu'); ok('tapis kayu', g.locator('#ks .pk').count() == 1)
    ke(g, 'wangi/hujan'); g.click('.sz button >> nth=2'); g.fill('#ui', 'Untuk Mak'); ok('ukiran dipapar', g.is_visible('#uk')); g.click('#tb'); g.wait_for_timeout(400)
    ok('laci terbuka', g.locator('#laci[open] .it').count() == 1 and 'RM 319' in T(g, '#laci')); g.click('#laci [data-a=lebih]'); ok('kuantiti', 'RM 638' in T(g, '#laci footer')); g.click('#laci [data-a=kurang]')
    ke(g, 'kuiz')
    for _ in range(3): g.locator('#kz [data-j]').last.click(); g.wait_for_timeout(120)
    ok('hasil kuiz', T(g, '#kz h1') == 'Gaharu', T(g, '#kz h1'))
    ke(g, 'troli'); g.fill('#ki', 'senja10'); g.click('#kf button'); g.wait_for_timeout(200); ok('kod promosi', '32' in T(g, '.rs') and 'RM 287' in T(g, '.rs .jl2'), T(g, '.rs .jl2')); g.check('#bg'); g.wait_for_timeout(200); ok('balutan', 'RM 299' in T(g, '.rs .jl2'))
    ke(g, 'bayar'); g.click('[data-n="1"]'); ok('langkah 1 ditahan', g.locator('#bf section.on').get_attribute('data-l') == '0')
    isi(g, dict(nama='Aina Contoh', emel='aina@contoh.my', telefon='012-345 6789')); g.click('[data-n="1"]'); g.wait_for_timeout(200)
    isi(g, dict(alamat='1 Jalan Contoh', poskod='93000', bandar='Kuching')); ok('negeri ikut poskod', 'Sarawak' in T(g, '#ng')); tanda(g, '#bf input[name=hantar][value="1"]'); ok('penghantaran laju', '314' in T(g, '#by'), T(g, '#by'))
    g.click('[data-n="2"]'); g.wait_for_timeout(200); kad(g, '#bf'); g.click('#by'); g.wait_for_timeout(1500)
    ok('pesanan siap', '#/pesanan/SK-' in g.url, g.url); r = g.url.split('/')[-1]; ok('troli kosong', T(g, '#bl') == '0'); ke(g, 'jejak'); g.fill('#jf [name=ruj]', r.lower()); g.click('#jf .bt'); g.wait_for_timeout(300); ok('jejak pesanan', r in g.url)
    ke(g, 'hubungi'); g.fill('#hf [name=emel]', 'salah'); g.click('#hf .bt'); ok('emel salah', '@' in T(g, '#hf label:has([name=emel]) .rl'))

def jentera(g, en):
    ke(g, 'barisan'); g.evaluate("$('#zl').value=130;$('#zl').oninput({target:$('#zl')})"); g.check('#zr'); g.wait_for_timeout(200)
    ok('barisan 5 mesin', g.locator('#zs figure').count() == 5); ok('mesin selari dikira', '3 unit' in T(g, '#zs figure') or '3 units' in T(g, '#zs figure'), T(g, '#zs figure')); g.click('#zq'); g.wait_for_timeout(400)
    ok('masuk sebut harga', g.locator('#u .sr2 li').count() == 5 and T(g, '.nq').strip() != '' if g.viewport_size['width'] > 1120 else g.locator('#u .sr2 li').count() == 5)
    g.click('#u [data-a=buang] >> nth=0'); g.wait_for_timeout(150); ok('buang', g.locator('#u .sr2 li').count() == 4)
    g.click('#qf .bt'); ok('sebut harga kosong ditolak', g.locator('#qf [aria-invalid=true]').count() >= 4); isi(g, dict(syarikat='Sos Contoh', nama='Aina', telefon='0123456789', emel='a@contoh.my')); g.click('#qf .bt'); g.wait_for_timeout(1400); ok('permintaan diterima', g.url.endswith('#/terima') and 'SH-' in T(g, '#u'))
    ke(g, 'mesin'); g.select_option('#mf', 'label'); ok('tapis fungsi', g.locator('#mg2 .ms').count() == 1); g.select_option('#mf', 'semua')
    for k in range(3): g.locator('#mg2 [data-b]').nth(k).check()
    g.locator('#mg2 [data-b]').nth(3).click(); ok('maksimum tiga', g.locator('#mg2 [data-b]:checked').count() == 3); g.click('#bnd a'); g.wait_for_timeout(300); ok('banding', g.locator('#u thead th').count() == 4)
    ke(g, 'servis'); g.fill('#ac', 'VF'); ok('cari alat ganti', g.locator('#al li').count() == 2); isi(g, dict(siri='JR-1', cerita='Bocor', nama='Aina', telefon='0123456789')); g.click('#sf .bt'); g.wait_for_timeout(1300); ok('tiket servis', 'SV-' in T(g, '#sf'))
    ke(g, 'kerjaya'); g.select_option('#kl', 'Kulim'); ok('tapis lokasi', g.locator('#kj li').count() == 2); ke(g, 'kerjaya/plc'); isi(g, dict(nama='Aina', emel='a@contoh.my', telefon='0123456789')); g.set_input_files('#kf [type=file]', dict(name='cv.pdf', mimeType='application/pdf', buffer=b'%PDF-1.4')); g.click('#kf .bt'); g.wait_for_timeout(1300); ok('permohonan kerja', 'JB-' in T(g, '#kf'))

def hotel(g, en):
    ke(g, 'bilik/warisan'); g.evaluate('A.kal()'); g.wait_for_timeout(200); B = g.locator('#kl .hr7 button:not(:disabled)'); g.click('#kl [data-a=bulan][data-v="1"]'); g.locator('#kl .hr7').first.locator('button').nth(9).click(); g.locator('#kl .hr7').first.locator('button').nth(12).click(); g.click('#kl [data-a=tutupK]'); ok('julat 3 malam', g.evaluate('mlm()') == 3)
    g.evaluate("R.forEach(r=>r.u=99);S.d=2"); ke(g, 'tempah'); ok('senarai bilik', g.locator('.pl').count() >= 3, g.locator('.pl').count()); g.locator('.kd button').nth(1).click(); g.wait_for_timeout(300)
    ok('ke tambahan', g.url.endswith('#/tambahan')); a = T(g, '.rs .jm'); tanda(g, '[data-t=sarapan]'); ok('jumlah berubah', T(g, '.rs .jm') != a); k = g.evaluate('(()=>{const k=kira();return [k.b,k.t[0][1],k.c,k.w,k.j]})()'); ok('kiraan', k[1] == 58 * 3 * 2 and k[4] == k[0] + k[1] + k[2] + k[3] and k[3] == 9, k)
    ke(g, 'bayar'); g.click('#bf button.e'); ok('borang ditolak', g.locator('#bf [aria-invalid=true]').count() >= 3); isi(g, dict(nama='Aina Contoh', emel='a@contoh.my', telefon='0123456789')); g.check('[name=setuju]'); kad(g, '#bf'); g.click('#bf button.e'); g.wait_for_timeout(1500); ok('disahkan', '#/sah/SR-' in g.url, g.url)
    with g.expect_download() as d: g.click('[data-a=ics]')
    s = open(d.value.path()).read(); ok('fail kalendar', 'DTSTART' in s and 'END:VCALENDAR' in s)
    ok('kadar awal tak boleh batal', g.locator('[data-a=batal]').count() == 0); g.evaluate("(()=>{const o=simpan('tempahan');o[0].kadar='fleksi';simpan('tempahan',o)})();segar()"); g.click('[data-a=batal]'); g.click('[data-a=batalYa]'); g.wait_for_timeout(300); ok('batal', g.evaluate("simpan('tempahan')[0].batal===1"))
    ke(g, 'makan'); g.locator('#mj button:not(:disabled)').first.click(); isi(g, dict(nama='Aina', telefon='0123456789')); g.click('#mf .bt'); g.wait_for_timeout(1300); ok('meja ditempah', 'MJ-' in T(g, '#mf'))
    ke(g, 'galeri'); g.click('.ft button >> nth=2'); g.keyboard.press('ArrowRight'); ok('galeri', T(g, '#lb header span').startswith('4')); g.keyboard.press('Escape'); ok('tutup galeri', g.locator('#lb[open]').count() == 0)

def travel(g, en):
    ke(g, ''); g.wait_for_timeout(1300); ok('papan', g.locator('#pr a').count() >= 6); ok('huruf papan betul', 'BALI' in g.evaluate("[...document.querySelectorAll('#pr .fl')].map(f=>f.textContent.trim()).join('|')")); g.select_option('#cf [name=b]', '2000'); g.click('#cf .bt'); g.wait_for_timeout(300); ok('carian bajet', g.locator('#tg .tk').count() == 4, g.locator('#tg .tk').count())
    g.click('#tg .ht >> nth=0'); ok('simpan trip', T(g, '#sv') == '1'); ke(g, 'simpan'); ok('halaman simpanan', g.locator('#u .tk').count() == 1)
    ke(g, 'ke/rockies'); g.locator('.th button:not(:disabled)').last.click(); g.click('#tp'); g.wait_for_timeout(300); n = g.evaluate("+$('.sn span').textContent"); ok('mula 2 orang', n in (1, 2)); 
    while g.evaluate("+$('.sn span').textContent") > 1: g.click('[data-n="-1"]')
    tanda(g, '[data-x=bagasi]'); j = g.evaluate("$('#rs').innerText"); ok('ringkasan', '120' in j); g.click('#bf > .bt'); g.wait_for_timeout(200); isi(g, dict(n0='Aina Contoh', emel='a@contoh.my', telefon='0123456789')); g.click('#bf button:not([type=button])'); g.wait_for_timeout(200)
    tanda(g, '#bf input[name=pen][value="1"]'); ok('bayar penuh', T(g, '#rs .jm').split('RM')[1].strip() in j, T(g, '#rs .jm')); tanda(g, '#bf input[name=pen][value="0"]'); kad(g, '#bf'); g.click('#byr'); g.wait_for_timeout(1500); ok('pas dijana', '#/pas/JL-' in g.url and g.locator('.ps .ka svg path').count() == 2, g.url)
    p = g.evaluate("(()=>{const o=simpan('beli')[0];return [o.jum,o.by]})()"); ok('deposit 20%', p[1] == -(-p[0] * 2 // 10), p); tanda(g, '[data-p="0"]'); g.reload(); g.wait_for_timeout(500); ok('senarai bawaan kekal', g.is_checked('[data-p="0"]'))
    ke(g, 'khas'); isi(g, dict(mana='<i>x</i>', bila='2027-05', nama='Aina', telefon='0123456789')); g.click('#kf .bt'); g.wait_for_timeout(1300); ok('trip khas selamat', 'KH-' in T(g, '#kf') and g.locator('#kf i').count() == 0)

F = {'app-muzik': muzik, 'shop-minyak-wangi': wangi, 'korp-jentera': jentera, 'hotel': hotel, 'travel': travel}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for d, w, h, en in (('templates', 390, 844, 0), ('templates', 1280, 800, 0), ('templates-en', 360, 740, 1)):
        for i in IDS:
            c = b.new_context(viewport=dict(width=w, height=h), is_mobile=w < 500, has_touch=w < 500, accept_downloads=True); g = c.new_page(); E = []
            g.on('pageerror', lambda e: E.append(str(e)[:200])); g.on('console', lambda m: E.append(m.text[:160]) if m.type == 'error' else None)
            print(f'== {i} {w}px {"EN" if en else "BM"}', flush=True)
            try:
                g.goto(f'{U}/{d}/{i}.html'); g.wait_for_timeout(500); n = rangkak(g, i, en, w); ok(i + ' banyak halaman', n >= 14, n); F[i](g, en); print('  ', n, 'halaman', flush=True)
            except Exception as e: ok(f'{i} aliran', False, str(e)[:500])
            ok(i + ' tiada ralat', not E, E[:3]); c.close()
    b.close()
print(f'{LULUS} lulus, {GAGAL} gagal'); print('LULUS SEMUA' if not GAGAL else 'ADA GAGAL'); sys.exit(bool(GAGAL))
