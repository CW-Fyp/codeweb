# Ujian laman berbilang halaman: setiap laluan dibuka, dan aliran beli/langgan/tempah dijalankan hingga tamat.
# Guna: python3 tools/tests/laman_penuh.py [url asas] [id ...]
import sys, re
from playwright.sync_api import sync_playwright
U = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8770/codeweb'
SEMUA = ['biz-arked-retro', 'konten-undang-web', 'shop-seramik', 'shop-daging', 'app-muzik', 'shop-minyak-wangi', 'korp-jentera', 'hotel', 'travel',
         'shop-jam', 'shop-perabot', 'biz-bank-digital', 'app-filem', 'app-makan', 'konten-berita', 'acara-konsert', 'hartanah', 'klinik', 'kursus']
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

def klik(g, s, t=350): g.locator(s).first.evaluate("x=>x.scrollIntoView({block:'center',behavior:'instant'})"); g.locator(s).first.click(); g.wait_for_timeout(t)
ORANG = dict(nama='Aina Contoh', emel='aina@contoh.my', telefon='012-345 6789')

def beli(g, awal):
    """Troli kongsi: 3 langkah bayaran, resit dan jejak."""
    ke(g, 'bayar'); klik(g, '.lk .on .bt'); ok('borang kosong ditolak', g.locator('.lk .on [aria-invalid=true]').count() >= 3)
    isi(g, ORANG); klik(g, '.lk .on .bt'); isi(g, dict(alamat='1 Jalan Contoh', poskod='84000', bandar='Muar')); klik(g, '.lk .on .bt')
    kad(g, '.lk .on form'); klik(g, '.lk .on .bt.p', 1500); ok('pesanan siap', f'#/selesai/{awal}-' in g.url, g.url)
    r = g.url.split('/')[-1]; ok('troli kosong', g.evaluate('kira().n') == 0); ke(g, 'jejak'); g.fill('#jr', r.lower()); klik(g, '#jf .bt'); ok('jejak', g.locator('.ps .on').count() >= 1)

def jamtangan(g, en):
    ke(g, 'jam/subuh'); a = g.evaluate("getComputedStyle($('.wj .sa')).transform"); g.wait_for_timeout(700); ok('jarum bergerak', a != g.evaluate("getComputedStyle($('.wj .sa')).transform"))
    d = g.evaluate("(()=>{const n=new Date(),m=new DOMMatrix(getComputedStyle($('.wj .mi')).transform),a=(Math.atan2(m.b,m.a)*180/Math.PI+360)%360;return Math.abs(a-(n.getMinutes()+n.getSeconds()/60)*6)%360})()"); ok('minit tepat', d < 1 or d > 359, d)
    klik(g, '[data-a=tali][data-v="subuh|emas"]'); ok('tali tukar harga', '5,540' in T(g, '.hg'), T(g, '.hg')); ke(g, 'bina/subuh'); klik(g, '[data-a=bl][data-v=ukir]'); g.fill('#ukir', '<b>Aina</b>'); ok('ukiran selamat', g.locator('#uk b').count() == 0 and '5,690' in T(g, '.pd div .hg')); klik(g, '[data-a=beli]')
    ke(g, 'troli'); g.fill('#kod', 'zohra5'); klik(g, '[data-a=kod]'); ok('diskaun 5%', '284.5' in T(g, '.rs'), T(g, '.rs')); beli(g, 'ZH')
    ke(g, 'temu'); isi(g, dict(nama='Aina', telefon='0123456789')); klik(g, '#tm .bt'); ok('masa wajib', T(g, '#tr2') != ''); klik(g, '[data-a=masa]:not(:disabled)'); klik(g, '#tm .bt', 1300); ok('temu janji', g.evaluate("simpan('temu').length") == 1)

def perabot(g, en):
    ke(g, ''); klik(g, '.tk:not([hidden])'); ok('titik harga', 'RM' in T(g, '.kad3')); ke(g, 'susun'); n = g.locator('.pr2').count(); klik(g, '[data-a=letak][data-v=lampu]'); ok('tambah barang', g.locator('.pr2').count() == n + 1)
    e = g.locator('.pr2.on'); x = g.evaluate('S.I.at(-1).x'); e.focus(); g.keyboard.press('ArrowLeft'); ok('anak panah', g.evaluate('S.I.at(-1).x') == x - 2)
    b = g.locator('.pr2.on').bounding_box(); g.evaluate("$('#pn').scrollIntoView({block:'center'})"); b = g.locator('.pr2.on').bounding_box(); x = g.evaluate('S.I.at(-1).x'); g.mouse.move(b['x'] + b['width'] / 2, b['y'] + b['height'] / 2); g.mouse.down(); g.mouse.move(b['x'] + b['width'] / 2 - 40, b['y'] + b['height'] / 2, steps=4); g.mouse.up(); ok('seret', g.evaluate('S.I.at(-1).x') < x or x <= 2, x)
    a = g.locator('.pr2').first.evaluate('x=>x.offsetWidth'); g.evaluate("$('#lb').value=640;$('#lb').dispatchEvent(new Event('input',{bubbles:true}))"); ok('skala ikut dinding', g.locator('.pr2').first.evaluate('x=>x.offsetWidth') < a); klik(g, '[data-a=beliBilik]'); ok('bilik ke troli', g.evaluate('kira().n') == n + 1)
    beli(g, 'SL'); ke(g, 'kain')
    for k in range(4): g.locator('.kf input').nth(k).click()
    ok('maksimum tiga kain', g.locator('.kf input:checked').count() == 3); ke(g, 'hantar'); g.fill('#ht [name=poskod]', '88000'); klik(g, '#ht .bt'); ok('poskod Sabah', 'Sabah' in T(g, '#hs')); g.evaluate("$('#q').value='meja';$('#cr').requestSubmit()") if not en else g.evaluate("$('#q').value='table';$('#cr').requestSubmit()"); g.wait_for_timeout(300); ok('carian', g.locator('.pr article').count() >= 2)

def arked(g, en):
    ke(g, ''); g.evaluate("localStorage.clear()"); g.reload(); g.wait_for_timeout(2500); px = lambda: g.evaluate("(()=>{const c=$('#wr'),d=c.getContext('2d').getImageData(0,c.height*.6|0,c.width,c.height*.35|0).data;let n=0;for(let i=3;i<d.length;i+=40)n+=d[i]>0;return n})()"); ok('syiling jatuh', px() > 300); a = g.evaluate("$('#wr').toDataURL().length"); klik(g, '[data-a=gegar]', 300); ok('gegar', g.evaluate("$('#wr').toDataURL().length") != a)
    g.locator('#pf').scroll_into_view_if_needed(); g.wait_for_timeout(2600); ok('papan selak', all(x.strip().isdigit() for x in g.evaluate("$$('#pf a .fl:first-child').map(e=>e.textContent)"))); klik(g, '[data-a=putar]', 2200); ok('pilih mesin', g.locator('#glh a').count() == 1 and g.evaluate("$('#glh a').hash.split('/')[2]").isalpha()); i = g.evaluate("$('#glh a').hash.split('/')[2]"); ok('gelendong sama dengan jawapan', g.evaluate("i=>$$('#gl span').every(s=>{const r=s.getBoundingClientRect(),e=$$('i',s).find(x=>Math.abs(x.getBoundingClientRect().top-r.top)<3);return e&&e.innerHTML===(()=>{const d=document.createElement('i');d.innerHTML=pik(GP[i]);return d.innerHTML})()})", i))
    ke(g, 'mesin/main'); ok('tapis mesin', g.locator('.kb').count() == 3)
    ke(g, 'main/ular'); klik(g, '[data-a=mula]', 100); ok('ular mula', g.evaluate('MSN.kd') == 'main'); g.keyboard.press('ArrowDown'); g.wait_for_timeout(600); klik(g, '[data-a=jeda]', 100); ok('jeda', g.evaluate('MSN.kd') == 'jeda'); klik(g, '[data-a=jeda]', 100); g.evaluate("(()=>{window.__i=setInterval(()=>MSN&&MSN.kd==='main'&&MSN.g.auto(),15)})()"); g.wait_for_timeout(7000); ok('ular makan epal', g.evaluate('MSN.g.skor') >= 10); g.evaluate('clearInterval(window.__i)'); g.wait_for_timeout(4200); ok('ular tamat', g.evaluate('MSN.kd') == 'tamat'); s0 = int(T(g, '#sk'))
    g.fill('#sf [name=tiga]', 'uji'); klik(g, '#sf .bt', 1300); ok('skor disimpan', 'UJI' in T(g, '#jd') and g.locator('#jd .s').count() == 1); ok('skor betul', str(s0) in T(g, '#jd .s'))
    ke(g, 'main/bata'); klik(g, '[data-a=mula]', 60); g.evaluate("(()=>{window.__i=setInterval(()=>MSN&&MSN.kd==='main'&&MSN.g.auto(),10)})()"); g.wait_for_timeout(5000); ok('bata pecah', g.evaluate('MSN.g.skor') > 0); g.evaluate('clearInterval(window.__i)'); ke(g, 'main/pong'); klik(g, '[data-a=mula]', 60); g.evaluate("(()=>{window.__i=setInterval(()=>MSN&&MSN.kd==='main'&&MSN.g.auto(),10)})()"); g.wait_for_timeout(4500); ok('pong', g.evaluate('MSN.g.skor') > 0); g.evaluate('clearInterval(window.__i)'); ke(g, 'skor'); ok('skor anda', g.locator('.jd .s').count() == 1)
    ke(g, 'tempah'); ok('tiada Isnin', g.evaluate("hariBuka().every(h=>dariKH(h).getDay()!==1)")); g.locator('.hari button:not(:disabled)').nth(4).click(); g.wait_for_timeout(150); b = g.locator('.gs button'); b.focus(); g.keyboard.press('Enter'); g.wait_for_timeout(300); ok('masa wajib', T(g, '#slr') != '' and 'tempah' in g.url); g.locator('.slt button:not(:disabled)').first.click(); g.wait_for_timeout(150); klik(g, '[data-a=orang][data-v="1"]'); ok('harga 3 orang', 'RM 54' in T(g, '#tk2')); klik(g, '[data-a=pakej][data-v=petang]'); ok('harga petang', 'RM 105' in T(g, '#tk2')); b = g.locator('.gs button'); b.focus(); g.keyboard.press('Enter'); g.wait_for_timeout(300); ok('nama wajib', 'tempah' in g.url)
    if g.locator('.slt [aria-pressed=true]').count() == 0: g.locator('.slt button:not(:disabled)').first.click()
    isi(g, {'nama': 'Aina Uji', 'telefon': '0123456789', 'emel': 'aina@contoh.my'}); q = g.locator('.gs').bounding_box(); g.locator('.gs').scroll_into_view_if_needed(); g.wait_for_timeout(300); q = g.locator('.gs').bounding_box(); g.mouse.move(q['x'] + 30, q['y'] + 33); g.mouse.down(); g.mouse.move(q['x'] + q['width'] * .5, q['y'] + 33, steps=4); g.mouse.up(); ok('geser separuh batal', g.get_attribute('.gs button', 'aria-valuenow') == '0'); g.mouse.move(q['x'] + 30, q['y'] + 33); g.mouse.down(); g.mouse.move(q['x'] + q['width'] - 10, q['y'] + 33, steps=6); g.mouse.up(); g.wait_for_timeout(1900); ok('tiket', '/tiket/GG-' in g.url, g.url); ok('tiket betul', 'RM 105' in T(g, '#tk0') and 'Aina Uji' in T(g, '#tk0'))
    with g.expect_download() as d: g.locator('[data-a=ics]').click()
    ok('kalendar', d.value.suggested_filename.endswith('.ics')); q = g.locator('#btl').bounding_box(); g.mouse.move(q['x'] + 20, q['y'] + 20); g.mouse.down(); g.wait_for_timeout(300); g.mouse.up(); g.wait_for_timeout(1000); ok('tahan sekejap tidak batal', not g.evaluate("simpan('tiket')[0].btl")); g.mouse.down(); g.wait_for_timeout(1300); g.mouse.up(); ok('batal tiket', g.evaluate("simpan('tiket')[0].btl") == 1)
    ke(g, 'kurungan'); g.fill('#kf [name=pemain]', 'Aina'); klik(g, '#kf .bt', 1300); ok('kurungan perlu 2', T(g, '#kre') != ''); g.fill('#kf [name=pemain]', 'Aina\nBoon\nChandra\nDania\n<b>Eli</b>'); klik(g, '#kf .bt', 1300); ok('kurungan 5 pemain', g.locator('.kr0>div').count() == 3 and g.locator('.pd b').count() == 0)
    for _ in range(4):
        x = g.evaluate("(()=>{const b=$$('.pd').find(p=>!$('.mg0',p)&&$$('button:not(:disabled)',p).length===2);return b?$('button',b).dataset.v:''})()"); x and klik(g, f'[data-v="{x}"]', 120)
    ok('juara', g.locator('#jr .tj').count() == 1); j = T(g, '#jr .tj'); g.locator('.kr0>div').first.locator('button.mg0:not(:disabled)').first.evaluate("b=>[...b.parentNode.children].find(x=>x!==b).click()"); g.wait_for_timeout(200); ok('ubah pemenang awal membersihkan pusingan', g.evaluate("(()=>{const P=KR().P;return P.slice(1).every((p,r)=>p.every((n,i)=>!n||P[r].slice(i*2,i*2+2).includes(n)))})()"))
    ke(g, 'makan'); klik(g, '[data-a=qm][data-v="burger,1"]'); klik(g, '[data-a=qm][data-v="burger,1"]'); klik(g, '[data-a=qm][data-v="teh,1"]'); ok('jumlah makan', 'RM 38' in T(g, '#jmT')); klik(g, '#mb0', 1300); ok('pesanan dapur', g.locator('#stt .s').count() >= 1 and 'RM 0' in T(g, '#jmT'))
    ke(g, 'ganjaran'); a = g.evaluate('baki()'); q = g.locator('#gs').bounding_box(); g.mouse.move(q['x'] + 20, q['y'] + 40); g.mouse.down(); [g.mouse.move(q['x'] + (q['width'] - 20 if k % 2 == 0 else 20), q['y'] + 50 + k * 30, steps=6) for k in range(5)]; g.mouse.up(); g.wait_for_timeout(300); b = g.evaluate('baki()'); ok('kad gores', b - a in (5, 10, 15, 20, 50), b - a); g.wait_for_timeout(2900); ok('sekali sehari', g.locator('#gs').count() == 0); g.evaluate("syiling(20,'uji')"); ke(g, 'skor'); ke(g, 'ganjaran'); b = g.evaluate('baki()'); h = g.locator('.hdh').first; h.scroll_into_view_if_needed(); q = h.bounding_box(); g.mouse.move(q['x'] + 20, q['y'] + 20); g.mouse.down(); g.wait_for_timeout(1300); g.mouse.up(); ok('tebus hadiah', g.evaluate('baki()') == b - 15 and g.evaluate("simpan('tebus').length") == 1)
    for k in ('pasir', 'air', 'kain'):
        ke(g, 'fizik/' + k); g.wait_for_timeout(700); a = g.evaluate("$('#fz').toDataURL()"); g.wait_for_timeout(500); ok('fizik ' + k, g.evaluate("$('#fz').toDataURL()") != a)

def undang(g, en):
    g.evaluate("localStorage.clear()"); ke(g, ''); klik(g, '.sui [data-v=b]'); ok('contoh selepas', g.locator('.ms.b .pn').count() == 18); ok('20 perkara', g.locator('.sn a').count() == 20)
    ke(g, 'perkara/12'); klik(g, '[data-a=siapkan]'); ok('tanda siap', '1 / 20' in T(g, '#km')); g.context.grant_permissions(['clipboard-read', 'clipboard-write']); klik(g, '[data-a=salinKod]'); ok('salin kod', '--teks' in g.evaluate('navigator.clipboard.readText()'))
    ke(g, 'penjana'); g.fill('#pf [name=nama]', 'Kedai Uji'); ok('notis dwibahasa', all(x in g.input_value('#ot') for x in ('Kedai Uji', 'NOTIS PRIVASI', 'PRIVACY NOTICE', 'kurier' if 0 else 'penghantaran'))); g.locator('#pf [value=alamat]').check(); ok('data ikut pilihan', 'alamat rumah' in g.input_value('#ot')); klik(g, '[data-a=dok][data-v=pulangan]'); g.select_option('#pf [name=hari]', '30'); ok('polisi pulangan', '30 hari' in g.input_value('#ot') and '30 days' in g.input_value('#ot'))
    for j, k in (((0, 0, 0, 0), ('Tidak perlu', 'No banner')), ((1, 0, 0, 0), ('Sangat digalakkan', 'Strongly')), ((1, 1, 1, 0), ('Ya, perlu', 'Yes'))):
        ke(g, 'kuki'); [klik(g, f'[data-a=jk][data-i="{i}"][data-v="{v}"]', 20) for i, v in enumerate(j)]; ok('kuki ' + k[0], k[en] in T(g, '#jw'), T(g, '#jw'))
    ke(g, 'kontras'); g.fill('#w1', '#777777'); ok('kontras tepat', '4.47:1' in T(g, '.nis'), T(g, '.nis')); klik(g, '[data-a=pakai]'); ok('cadangan lulus', g.evaluate("nis(hex($('#w1').value),[255,255,255])") >= 4.5); g.fill('#w1', 'abc!'); ok('warna salah', g.locator('.nis').count() == 0)
    ke(g, 'undang'); n = g.locator('#ll li').count(); klik(g, '[data-a=jb][data-v=makan]'); ok('undang ikut perniagaan', g.locator('#ll li').count() > n); ke(g, 'semak'); g.locator('.smk input').nth(0).check(); ok('senarai semak', g.evaluate('SD().length') == 2); ke(g, 'arahan'); a = g.input_value('#ar'); ok('arahan baki 18', a.count(chr(10)) >= 20 and '\n1. ' not in a and '\n2. ' in a)

def seramik(g, en):
    g.evaluate("localStorage.clear()"); g.reload(); g.wait_for_timeout(500); R = []; g.on('request', lambda r: R.append(r.url)); ke(g, 'kedai'); ok('banner kuki', g.is_visible('#kk')); ok('tiada jejak sebelum izin', g.evaluate("simpan('lawatan')") is None)
    b = g.locator('#kk .ak .bt'); ok('Tolak sama besar dengan Terima', abs(b.nth(0).bounding_box()['width'] - b.nth(1).bounding_box()['width']) < 2 and b.nth(0).evaluate('x=>getComputedStyle(x).backgroundColor') == b.nth(1).evaluate('x=>getComputedStyle(x).backgroundColor')); klik(g, '[data-a=tolakK]'); ke(g, 'studio'); ok('tolak dihormati', g.evaluate("simpan('lawatan')") is None and not any('openstreetmap' in x for x in R) and not g.is_visible('#kk')); g.reload(); g.wait_for_timeout(500); ok('tidak tanya semula', not g.is_visible('#kk'))
    klik(g, 'footer [data-a=tetapKuki]'); klik(g, '#kk [data-v=statistik]'); klik(g, '[data-a=simpanK]'); ke(g, 'bukti'); ke(g, 'kredit'); ok('statistik selepas izin', g.evaluate("simpan('lawatan').bukti") >= 1)
    ke(g, 'barang/teko'); ok('ulasan perlu beli', g.locator('#uf').count() == 0); klik(g, '[data-a=qb][data-v="1"]'); ok('jumlah pada butang', 'RM 336' in T(g, '#tb')); klik(g, '#tb'); ke(g, 'bayar'); isi(g, {'nama': 'Aina Uji', 'emel': 'aina@contoh.my', 'telefon': '0123456789'}); g.locator('.lk .on .bt.p').click(); g.wait_for_timeout(400); isi(g, {'alamat': '1 Jalan Uji', 'poskod': '40000', 'bandar': 'Shah Alam'}); g.locator('.lk .on .bt.p').click(); g.wait_for_timeout(400)
    ok('kotak bermula kosong', not g.is_checked('[name=terma]') and not g.is_checked('[name=promosi]')); g.locator('.lk .on .bt.p').click(); g.wait_for_timeout(500); ok('terma wajib', 'bayar' in g.url and g.get_attribute('[name=terma]', 'aria-invalid') == 'true'); tanda(g, '[name=terma]'); g.locator('.lk .on .bt.p').click(); g.wait_for_timeout(1500); ok('pesanan siap', '/selesai/JL-' in g.url, g.url); r = g.url.split('/')[-1]; ok('tiada promosi tanpa izin', g.evaluate("simpan('promosi')") is None)
    ke(g, 'barang/teko'); isi(g, {'nama': 'Aina', 'teks': '<b>Elok</b>'}); klik(g, '#uf .bt', 1300); ok('ulasan pembeli', g.locator('.ul0 li').count() == 1 and g.locator('.ul0 b b').count() == 0)
    ke(g, 'mohon'); g.fill('#mf [name=ruj]', 'JL-TIADA'); klik(g, '#mf .bt', 1300); ok('pesanan palsu ditolak', T(g, '#mr') != ''); g.fill('#mf [name=ruj]', r); klik(g, '#mf .bt', 1300); ok('pulangan diterima', g.locator('.ul0 li').count() == 1)
    g.evaluate("(()=>{const o=simpan('pesanan');for(const k in o)o[k].t-=20*864e5;simpan('pesanan',o)})()"); ke(g, 'data'); ke(g, 'mohon'); g.fill('#mf [name=ruj]', r); g.select_option('#mf [name=sebab]', index=2); klik(g, '#mf .bt', 1300); ok('lepas 14 hari ditolak', '14' in T(g, '#mr'))
    g.fill('#sbe', 'aina@contoh.my'); klik(g, '#sb .bt'); ok('langgan perlu izin', g.evaluate("simpan('promosi')") is None); tanda(g, '#sb [name=setuju]'); klik(g, '#sb .bt'); ok('langgan', g.evaluate("simpan('promosi').emel") == 'aina@contoh.my'); ke(g, 'data'); klik(g, '[data-a=henti]'); ok('berhenti langgan', g.evaluate("simpan('promosi')") is None)
    with g.expect_download() as d: g.locator('[data-a=unduh]').click()
    ok('muat turun data', d.value.suggested_filename == 'data-jeluk.json'); klik(g, '[data-a=tanyaPadam]'); klik(g, '[data-a=padamData]'); ok('data dipadam', g.evaluate("simpan('alamat')") is None and 'aina' not in g.evaluate('JSON.stringify(localStorage)').lower() and g.evaluate("Object.keys(simpan('pesanan')).length") == 1)
    ke(g, 'privasi'); klik(g, f'[data-a=bhs][data-v={"ms" if en else "en"}]'); ok('notis dua bahasa', ('Mengapa' if en else 'Purpose') in T(g, '.dok') and g.get_attribute('.dok', 'lang') == ('ms' if en else 'en')); klik(g, '[data-a=paparan]'); klik(g, '[data-a=saizT][data-v="1.3"]'); klik(g, '[data-a=papar1][data-v=kt]'); ok('paparan', g.evaluate("getComputedStyle(document.body).fontSize") == '22.1px' and g.evaluate("document.documentElement.classList.contains('kt')")); klik(g, '#pp [data-a=tutup]'); ok('200% teks tiada limpahan', g.evaluate('document.documentElement.scrollWidth<=innerWidth')); ke(g, 'hubungi'); ok('peta tidak dimuat sendiri', g.locator('#u iframe').count() == 0); ke(g, 'barang/cawan'); ok('semua gambar ada alt', g.evaluate("[...document.images].every(i=>i.hasAttribute('alt'))"))

def daging(g, en):
    g.evaluate("localStorage.clear()"); ke(g, ''); klik(g, '.dg [data-v="2"]') if g.locator('.dg').is_visible() else 0; klik(g, '.kd [data-a=cepat]'); ok('tambah cepat', g.evaluate('troli().length') == 1 and '500 g' in T(g, '#sn'), T(g, '#sn'))
    ke(g, 'potongan/ribeye'); klik(g, '[data-a=berat][data-v="1"]', 60); klik(g, '[data-a=berat][data-v="1"]', 60); ok('berat dan harga', '1 kg' in T(g, '#kgm') and T(g, '#bhg') == 'RM 128', T(g, '#bhg')); [klik(g, '[data-a=berat][data-v="-1"]', 20) for _ in range(6)]; ok('berat minimum 250 g', T(g, '#kgm') == '250 g')
    a = T(g, '#mo'); klik(g, '[data-a=matang][data-v="2"]'); ok('tahap masak', T(g, '#mo') != a and '71' in T(g, '#mt')); klik(g, '[data-a=pilihan][data-v="2"]'); klik(g, '[data-a=ambil]', 800); ok('tebal masuk troli', g.evaluate("troli().some(x=>x.v==='4 cm'&&x.q===.25)")); klik(g, '.pd [data-a=hati]'); ke(g, 'simpan'); ok('simpan', g.locator('.kd').count() == 1); klik(g, '.kd [data-a=hati]'); ok('buang simpanan', g.locator('.kosong').count() == 1)
    ke(g, 'peta'); klik(g, '.z[data-v=dada]'); ok('peta lembu', g.locator('#kz li').count() == 2); g.locator('.z[data-v=pinggang]').focus(); g.keyboard.press('Enter'); ok('peta papan kekunci', 'Tenderloin' in T(g, '#kz'))
    ke(g, 'resipi/bakar'); klik(g, '[data-a=orang][data-v="1"]'); klik(g, '[data-a=orang][data-v="1"]'); ok('resipi ikut orang', '1.2 kg' in T(g, '#bh'), T(g, '#bh')); klik(g, '[data-a=pemasa]', 1300); ok('pemasa', T(g, '[data-a=pemasa]').startswith('1:5')); n = g.evaluate('troli().length'); klik(g, '[data-a=beliR]'); ok('beli daging resipi', g.evaluate('troli().length') == n + 1 and g.evaluate('troli().at(-1).q') == 1.25)
    ke(g, 'kotak'); ok('kotak belum penuh', g.locator('#kg').is_disabled()); [klik(g, '#kl [data-i=brisket][data-v="1"]', 20) for _ in range(6)]; ok('kotak penuh', g.locator('#kg').is_enabled() and g.locator('#kl button[data-v="1"]:not([disabled])').count() == 0); klik(g, '[data-a=saiz][data-v="3"]'); ok('kecilkan kotak', g.evaluate('jk()') == 3); klik(g, '#kg'); ok('kotak dalam troli', g.evaluate("troli().at(-1).id") == 'kotak')
    ke(g, 'kenduri'); klik(g, '[data-v=bbq]'); g.evaluate("$('#kr2').value=100;$('#kr2').dispatchEvent(new Event('input',{bubbles:true}))"); ok('kira kenduri', '25 kg' in T(g, '#ko')); ke(g, 'akaun'); klik(g, '[data-a=tema][data-v=gelap]'); ok('mod gelap', g.evaluate("document.documentElement.dataset.t") == 'gelap'); klik(g, '[data-a=tema][data-v=cerah]')
    ke(g, 'troli'); q = g.evaluate('troli()[0].q'); klik(g, '[data-a=lebih]'); ok('langkah troli', g.evaluate('troli()[0].q') == q + .25); [klik(g, '[data-a=kurang]', 40) for _ in range(3)]; ok('buang dari troli', g.evaluate("!troli().some(x=>x.q<=0)")); beli(g, 'KR'); ke(g, 'hantar'); g.fill('#ht [name=poskod]', '88000'); klik(g, '#ht .bt', 1300); ok('poskod jauh', '2' in T(g, '#hs')); ke(g, 'semua'); g.select_option('#su', 'murah'); g.wait_for_timeout(300); ok('susun harga', 'RM 38' in T(g, '.kd')); g.fill('#q', 'kari' if not en else 'curry'); g.keyboard.press('Enter'); g.wait_for_timeout(500); ok('carian daging', g.locator('.kd').count() >= 1)

def bank(g, en):
    ke(g, 'buka'); klik(g, '#wf .bt'); ok('nama wajib', g.locator('#wf [aria-invalid=true]').count() == 1); isi(g, dict(nama='Aina Contoh')); klik(g, '#wf .bt'); isi(g, dict(emel='a@contoh.my', telefon='0123456789')); klik(g, '#wf .bt'); g.locator('.op label').nth(2).click(); klik(g, '#wf .bt'); g.check('[name=setuju]'); klik(g, '#wf .bt', 1400); ok('akaun dibuka', g.url.endswith('#/akaun') and 'Aina' in T(g, '#u h1'), g.url)
    b = g.evaluate('S.baki'); ke(g, 'pindah'); klik(g, '[data-a=semakT]', 100); ok('jumlah wajib', T(g, '#te') != ''); [klik(g, f'[data-a=papan][data-v="{x}"]', 40) for x in '25.505']; ok('dua perpuluhan', T(g, '#tj') == 'RM 25.50', T(g, '#tj')); klik(g, '[data-a=semakT]'); klik(g, '[data-a=hantarT]', 1300); ok('baki tepat', abs(g.evaluate('S.baki') - (b - 25.5)) < .001, g.evaluate('S.baki'))
    klik(g, '[data-a=lagiT]'); [klik(g, f'[data-a=papan][data-v="{x}"]', 30) for x in '99999']; klik(g, '[data-a=semakT]'); ok('lebih baki ditolak', g.evaluate('T.l') == 0)
    ke(g, 'tabung'); isi(g, dict(n='<i>Uji</i>', mahu='100')); klik(g, '#tf .bt'); ok('tabung selamat', g.locator('.tg').count() == 4 and g.locator('.tg i').count() == 0); g.locator('.tg').nth(3).locator('button').first.click(); ok('isi tabung', 'RM 50' in g.locator('.tg').nth(3).inner_text())
    ke(g, 'kadsaya'); g.check('[data-k=beku]'); ke(g, 'akaun'); ok('kad beku', g.evaluate('S.kad.beku')); ke(g, 'pinjam'); ok('ansuran betul', '1,826' in T(g, '#pa'), T(g, '#pa')); ke(g, 'imbas'); ok('kod QR', g.locator('#qr svg').count() == 1); ke(g, 'belanja'); klik(g, '[data-a=tapis]'); ok('tapis jenis', g.locator('.ur li').count() < g.evaluate('S.trx.length'))

def filem(g, en):
    ke(g, 'pelan'); klik(g, '[data-a=kitar][data-v="1"]'); ok('tahunan', '350' in T(g, '.pl .u')); klik(g, '.pl .u .bt'); klik(g, '#df > .bt'); ok('borang ditolak', g.locator('#df [aria-invalid=true]').count() >= 2); isi(g, dict(nama='Aina', emel='a@contoh.my')); kad(g, '#df'); klik(g, '#df > .bt', 1400); ok('ke profil', g.url.endswith('#/profil')); g.locator('.pf button').nth(3).click(); g.wait_for_timeout(400)
    ok('profil budak hanya U', g.evaluate("[...document.querySelectorAll('.br .kd')].every(a=>f(a.hash.split('/')[2]).u==='U')")); ke(g, 'profil'); g.locator('.pf button').first.click(); g.wait_for_timeout(400); ke(g, 'filem/kota'); klik(g, '[data-a=senarai]'); klik(g, '[data-a=turun]', 1700); ok('muat turun', g.evaluate("D.turun.includes('kota')&&D.senarai.includes('kota')"))
    ke(g, 'main/kota'); g.wait_for_timeout(900); t = g.evaluate('P.t'); ok('tayangan berjalan', t > .3, t); g.evaluate('A.pLompat(10)'); g.wait_for_timeout(300); ok('sari kata', T(g, '#sk') != '', g.evaluate('P.t')); g.keyboard.press(' '); g.wait_for_timeout(100); a = g.evaluate('P.t'); g.wait_for_timeout(300); ok('jeda', g.evaluate('P.t') == a); g.evaluate('A.pBunyi()'); ok('bunyi', g.evaluate('!!P.ac')); ke(g, 'rumah'); ok('sambung tonton', g.evaluate('D.maju.kota>5&&P===null'))
    ke(g, 'cari'); g.fill('#cr', 'zzz'); ok('carian kosong', g.locator('#ch .kosong').count() == 1); ke(g, 'akaun'); klik(g, '[data-a=batal]'); ok('batal langganan', g.evaluate("simpan('ahli')===null"))

def makan(g, en):
    ke(g, 'r/utara'); klik(g, '.hd button'); g.check('#of [name=x] >> nth=0'); klik(g, '#q\\+', 100); ok('harga pilihan', '28.00' in T(g, '#ob'), T(g, '#ob')); klik(g, '#ob'); ok('diskaun kedai', abs(g.evaluate('kira().dk') - 5.6) < .01); ke(g, 'r/bara'); klik(g, '.hd button'); klik(g, '#ob'); ok('satu kedai sahaja', g.evaluate("S.kedai==='bara'&&S.I.length===1&&kira().p===0"))
    ke(g, 'troli'); klik(g, '#by'); ok('borang ditolak', g.locator('#bf [aria-invalid=true]').count() >= 2); isi(g, dict(nama='Aina', telefon='0123456789', nota='<b>x</b>')); tanda(g, '#bf input[name=tip][value="4"]'); ok('tip', '18.90' in T(g, '#by'), T(g, '#by')); kad(g, '#bf'); klik(g, '#by', 1500); ok('jejak langsung', '#/jejak/LP-' in g.url and T(g, '#je') != '', g.url)
    r = g.url.split('/')[-1]; g.evaluate("r=>{const O=simpan('pesan');O[r].t-=8e4;simpan('pesan',O);segar()}", r); g.wait_for_timeout(300); ok('sampai', g.locator('#lk .on').count() == 5); ke(g, 'pesanan'); klik(g, '[data-a=lagi]'); ok('pesan semula', g.evaluate('S.I.length') == 1); ke(g, 'kedai'); klik(g, '.ht'); ok('kegemaran', g.evaluate('S.suka.length') == 1); g.fill('#ci', 'laksa'); ok('carian', g.locator('#hs article').count() == 1)

def berita(g, en):
    ke(g, 'berita/padi'); klik(g, '[data-a=simpanB]'); isi(g, dict(nama='Aina', teks='<img src=x onerror=alert(1)>')); klik(g, '#uf .bt', 1300); ok('pendapat selamat', g.locator('#u section li img').count() == 0 and g.locator('#u section li').count() == 1); ke(g, 'simpanan'); ok('simpanan', g.locator('.g3 article').count() == 1)
    ke(g, ''); klik(g, '[data-a=undi]'); j = sum(int(x.strip('%')) for x in g.locator('.un button b').all_inner_texts()); ok('undian', 98 <= j <= 102, j); ke(g, 'teka'); w = g.evaluate('TK.j'); ok('huruf berulang', g.evaluate("nilai('SAWAH','HUJAN').join('')") == 'tttbk'); [klik(g, f'[data-a=huruf][data-v="{h}"]', 20) for h in w + '↵']; ok('teka kata menang', g.locator('.tk .b').count() == 5); ke(g, 'langsung'); g.wait_for_timeout(4800); ok('kemas kini langsung', g.locator('.lb article').count() == 6)
    ke(g, 'cari'); g.fill('#cr', 'goats' if en else 'kambing'); ok('carian', g.locator('#hs article').count() >= 1); ke(g, 'bayar/penuh'); isi(g, dict(nama='Aina', emel='a@contoh.my')); kad(g, '#bf'); klik(g, '#bf > .bt', 1400); ok('langganan', 'SU-' in T(g, '#bf'))

def konsert(g, en):
    ke(g, 'jadual'); klik(g, '.jd button.s'); ok('jadual saya', T(g, '#nj') == '1'); ke(g, 'artis/kilat'); klik(g, '#dg', 700); ok('bunyi', g.evaluate("(()=>{const d=new Uint8Array(64);au.an.getByteFrequencyData(d);return d.some(x=>x>20)})()")); klik(g, '#dg')
    ke(g, 'tiket'); klik(g, '[data-a=bil][data-v="3"]'); klik(g, 'button[data-a=zon][data-v=b]'); ok('belum pilih', g.locator('#tr:disabled').count() == 1); klik(g, '[data-a=auto]'); k = g.evaluate('B.k.map(x=>x.split("-").map(Number))'); ok('sebelah-menyebelah', len(k) == 3 and len({x[0] for x in k}) == 1 and k[2][1] - k[0][1] == 2, k); ok('jumlah', '765' in T(g, '#tr'), T(g, '#tr')); klik(g, '#tr'); isi(g, ORANG); kad(g, '#bf'); klik(g, '#bf > .bt', 1500); ok('tiga tiket QR', g.locator('.tk svg').count() == 3 and '#/tiketku/PF-' in g.url, g.url)
    ke(g, 'tiket'); klik(g, 'button[data-a=zon][data-v=pit]'); ok('pemasa', re.match(r'[78]:\d\d', T(g, '.jam')) is not None); g.evaluate('B.t-=9*6e4'); g.wait_for_timeout(900); ok('masa tamat', g.url.endswith('#/tiket') and g.evaluate('B.z') is None, g.url)

def rumah(g, en):
    ke(g, 'cari/beli'); n = g.locator('#ls .kd').count(); g.select_option('#tf [name=b]', '5'); ok('tapis bilik', 0 < g.locator('#ls .kd').count() < n and g.locator('.pn').count() == g.locator('#ls .kd').count()); g.select_option('#tf [name=h]', '600000'); ok('tiada hasil', g.locator('#ls .kosong').count() == 1); klik(g, '[data-a=kosongT]'); g.locator('.pn').first.evaluate('x=>x.click()'); ok('kad peta', g.locator('.kpt').count() == 1)
    klik(g, '[data-a=zum]'); ok('zum', g.evaluate('P.z') == 1.4); [g.locator('#ls .bdg').nth(k).evaluate('x=>x.click()') for k in range(4)]; ok('maksimum tiga', g.evaluate('D.banding.length') == 3); ke(g, 'banding'); ok('banding', g.locator('#u thead th').count() == 3)
    ke(g, 'rumah/senja'); klik(g, '.gl button'); ok('galeri', g.locator('#lb[open]').count() == 1); g.click('#lb [data-a=tutup]'); klik(g, '.pl g', 100); ok('ukuran bilik', '320' in T(g, '#pj'), T(g, '#pj')); ok('ansuran', '12,394' in T(g, '#ao'), T(g, '#ao')); isi(g, dict(nama='Aina', telefon='0123456789')); klik(g, '#lf .bt.p'); ok('masa wajib', T(g, '#lr') != ''); klik(g, '[data-a=lMasa]:not(:disabled)'); klik(g, '#lf .bt.p', 1300); ke(g, 'lawatan'); ok('lawatan', g.locator('#u li').count() == 1); klik(g, '[data-a=batalL]'); ok('batal lawatan', g.evaluate('D.lawat.length') == 0)
    ke(g, 'jual'); isi(g, dict(s='1200', b='3', nama='Aina', telefon='0123456789')); klik(g, '#jf .bt', 1300); ok('anggaran', 'RM' in T(g, '#ng'))

def klinik(g, en):
    ke(g, 'doktor'); g.select_option('#df [name=j]', 'kan'); ok('tapis jabatan', g.locator('#dl article').count() == 2); ke(g, 'janji/wei'); ok('teruskan ditahan', g.locator('#wt:disabled').count() == 1); klik(g, '[data-a=wM]:not(:disabled)'); klik(g, '#wt'); klik(g, '#wf .bt'); ok('borang ditolak', g.locator('#wf [aria-invalid=true]').count() >= 2); isi(g, dict(nama='Aina Contoh', telefon='0123456789')); klik(g, '#wf .bt', 1400); ok('disahkan', '#/urus/KS-' in g.url, g.url)
    with g.expect_download() as d: klik(g, '[data-a=kalendar]')
    s = open(d.value.path()).read(); ok('kalendar', 'DTSTART' in s and 'END:VCALENDAR' in s); j = g.evaluate("Object.values(JT())[0]"); ok('slot diambil', g.evaluate("j=>penuh(dr(j.d),new Date(j.h),MS.indexOf(j.m))", j)); klik(g, '[data-a=batalJ]'); ok('batal', g.evaluate("Object.keys(JT()).length") == 0)
    ke(g, 'giliran'); klik(g, '[data-a=ambilG]', 700); ok('nombor giliran', g.evaluate("simpan('giliran').n>0")); g.evaluate("(()=>{const x=simpan('giliran');x.t-=3e4;simpan('giliran',x)})();segar()"); g.wait_for_timeout(700); ok('giliran sampai', '3' in T(g, '#gk .td')); ke(g, 'pilih'); klik(g, '.gj button >> nth=6'); ok('cadangan jabatan', g.locator('#cd h2').count() == 1)

def kursus(g, en):
    ke(g, 'belajar/html/1'); klik(g, '#sk', 600); ok('jawapan asal ditolak', 'tk' in g.get_attribute('#sm', 'class'))
    J = {1: '<h1>Siti</h1>', 2: '<ul><li>a</li><li>b</li><li>c</li></ul>', 3: '<a href="https://contoh.my">x</a>'}
    for n, k in J.items(): ke(g, f'belajar/html/{n}'); g.wait_for_timeout(200); g.fill('#ek', k); g.wait_for_timeout(350); klik(g, '#sk', 600); ok(f'html {n}', 'ok' in g.get_attribute('#sm', 'class'), T(g, '#sm'))
    ke(g, 'belajar/html/4')
    for j in (1, 0, 2): g.locator('.op button').nth(j).click(); g.wait_for_timeout(1300)
    ok('kuiz lulus', '3 / 3' in T(g, '#kz')); klik(g, '#kz .bt'); g.fill('#ns', '<u>Siti</u>'); ok('sijil selamat', g.locator('#nj u').count() == 0 and 'Siti' in T(g, '#nj'))
    for n, k in ((1, '<style>body{background:gold}</style>'), (2, '<style>.kad{padding:20px}</style><div class="kad">x</div>')): ke(g, f'belajar/css/{n}'); g.wait_for_timeout(200); g.fill('#ek', k); klik(g, '#sk', 600); ok(f'css {n}', 'ok' in g.get_attribute('#sm', 'class'), T(g, '#sm'))
    ke(g, 'belajar/js/1'); ok('perlu langganan', g.locator('.pl article').count() == 3); ke(g, 'bayar/bulan'); isi(g, dict(nama='Aina', emel='a@contoh.my')); kad(g, '#bf'); klik(g, '#bf > .bt', 1400); ke(g, 'belajar/js/1'); g.wait_for_timeout(200); g.fill('#ek', '<button id="b">x</button><p id="mesej">.</p><script>b.onclick=()=>{mesej.textContent="Siap"}</script>'); klik(g, '#sk', 700); ok('js', 'ok' in g.get_attribute('#sm', 'class'), T(g, '#sm'))

def palsu(g, i):  # alamat yang tiada mesti ditolak elok, bukan "undefined"
    for r in g.evaluate("Object.keys(H)"):
        for x in ('', '/tiadaxyz', '/1/tiadaxyz'):
            g.evaluate("h=>location.hash=h", f'#/{r}{x}'); g.wait_for_timeout(70); m = re.search(r".{0,30}\b(undefined|NaN)\b|\[object ", g.inner_text('body') + ' ' + g.title()); ok(f'{i} alamat palsu {r}{x}', not m, m and m.group(0))
    g.evaluate("location.hash='#/'"); g.wait_for_timeout(200)

J = {}
F = {'biz-arked-retro': arked, 'konten-undang-web': undang, 'shop-seramik': seramik, 'shop-daging': daging, 'shop-jam': jamtangan, 'shop-perabot': perabot, 'biz-bank-digital': bank, 'app-filem': filem, 'app-makan': makan, 'konten-berita': berita, 'acara-konsert': konsert, 'hartanah': rumah, 'klinik': klinik, 'kursus': kursus, 'app-muzik': muzik, 'shop-minyak-wangi': wangi, 'korp-jentera': jentera, 'hotel': hotel, 'travel': travel}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for d, w, h, en in (('templates', 390, 844, 0), ('templates', 1280, 800, 0), ('templates-en', 360, 740, 1)):
        for i in IDS:
            c = b.new_context(viewport=dict(width=w, height=h), is_mobile=w < 500, has_touch=w < 500, accept_downloads=True); g = c.new_page(); E = []
            g.on('pageerror', lambda e: E.append(str(e)[:200])); g.on('console', lambda m: E.append(m.text[:160]) if m.type == 'error' else None)
            print(f'== {i} {w}px {"EN" if en else "BM"}', flush=True)
            try:
                g.goto(f'{U}/{d}/{i}.html'); g.wait_for_timeout(500); palsu(g, i) if w > 1000 else 0; J.setdefault(i, g.title().split('—')[-1]); ok(i + ' jenama tak diterjemah', J[i] == g.title().split('—')[-1], g.title()); n = rangkak(g, i, en, w); ok(i + ' banyak halaman', n >= 14, n); F[i](g, en); print('  ', n, 'halaman', flush=True)
            except Exception as e: ok(f'{i} aliran', False, str(e)[:500])
            ok(i + ' tiada ralat', not E, E[:3]); c.close()
    b.close()
print(f'{LULUS} lulus, {GAGAL} gagal'); print('LULUS SEMUA' if not GAGAL else 'ADA GAGAL'); sys.exit(bool(GAGAL))
