#!/usr/bin/env python3
"""Pameran: bina pameran/<id>.html daripada tools/pameran/<id>.karya, ZIP setiap karya, dan kad dalam pameran.html.
Tambah karya = satu fail .karya + satu entri dalam tools/pameran/senarai.py + teks English dalam tools/pameran/en.json.
Guna: python3 tools/pameran.py   (rakaman video dan poster: tools/pameran/rakam.py)"""
import html, json, os, re, sys, zipfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = R + '/pameran/'; S = R + '/tools/pameran/'
sys.path.insert(0, S)
from senarai import KARYA
ALAMAT = 'https://kataloghtml.unisoc.cc/pameran/'
KEPALA = '''<!DOCTYPE html>
<html lang="ms">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{tajuk} — CodeWeb Pameran</title>
<meta name="description" content="{huraian}">
<meta name="robots" content="index,follow">
<style>
*{{box-sizing:border-box;margin:0}}html,body{{background:{latar};color:{teks};font:400 17px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-tap-highlight-color:transparent}}
canvas#k{{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:{sentuh}}}
.h{{position:fixed;z-index:5;left:max(20px,env(safe-area-inset-left));top:max(18px,env(safe-area-inset-top));display:flex;gap:10px;align-items:center}}
.h a{{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:rgb(0 0 0/.38);color:#fff;text-decoration:none;font-size:22px}}.h a:focus-visible,button:focus-visible{{outline:3px solid #fff;outline-offset:3px}}
.t{{position:fixed;z-index:4;left:max(24px,env(safe-area-inset-left));bottom:max(26px,env(safe-area-inset-bottom));max-width:min(30rem,calc(100% - 48px));pointer-events:none}}
.t h1{{font-size:clamp(34px,6vw,76px);line-height:.98;letter-spacing:-.035em;font-weight:750;text-wrap:balance}}.t p{{margin-top:12px;opacity:.85;max-width:26rem}}
.tiada{{position:fixed;inset:0;display:grid;place-items:center;text-align:center;padding:30px;background:#111 center/cover;color:#fff;z-index:3}}
{gaya}
</style>
</head>
<body>
<!--cw--><nav class="h"><a href="../pameran.html" aria-label="Kembali ke Pameran">←</a></nav><!--/cw-->
{badan}
'''
BANTU = '''/* Pembantu: jam, saiz, henti bila tab disorok, hormat "kurang gerakan" */
const kurang = matchMedia('(prefers-reduced-motion: reduce)').matches, dpr = Math.min(devicePixelRatio || 1, innerWidth < 700 ? 1.5 : 1.75);
let masa = 0;
function gelung(lukis) {
  let lalu = 0, minta = true; const bangun = () => { minta = true; };
  ['pointermove', 'pointerdown', 'scroll', 'resize', 'click'].forEach(e => addEventListener(e, bangun, { passive: true }));
  const langkah = kini => { const dt = Math.min(.05, (kini - lalu) / 1000 || .016); lalu = kini;
    if (!document.hidden && !window.rakam && (!kurang || minta)) { minta = false; if (!kurang) masa += dt; lukis(masa, dt); } requestAnimationFrame(langkah); };
  requestAnimationFrame(langkah); window.bingkai = (t, dt = 1 / 30) => { masa = t; lukis(t, dt); };   // untuk rakaman pratonton
}
function gagal(gambar) { const d = document.createElement('div'); d.className = 'tiada'; d.style.backgroundImage = `linear-gradient(#0008,#0008),url(klip/${gambar.replace('.webp', '.jpg')})`; d.textContent = 'Pelayar ini tidak menyokong WebGL 2. Cuba Chrome, Edge atau Safari terkini.'; document.body.append(d); }
'''
SHADER = '''/* Shader skrin penuh tanpa pustaka */
function layar(frag, uniform = {}) {
  const c = document.getElementById('k'), g = c.getContext('webgl2', { antialias: false, powerPreference: 'high-performance' }); if (!g) return null;
  const buat = (j, s) => { const o = g.createShader(j); g.shaderSource(o, s); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(o)); return o; };
  const p = g.createProgram(); g.attachShader(p, buat(g.VERTEX_SHADER, '#version 300 es\\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
  g.attachShader(p, buat(g.FRAGMENT_SHADER, '#version 300 es\\nprecision highp float;out vec4 O;uniform vec2 R,M;uniform float T;' + frag)); g.linkProgram(p); g.useProgram(p);
  g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(p, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(p, 'a'), 2, g.FLOAT, false, 0, 0);
  const U = n => g.getUniformLocation(p, n); let skala = SKALA;
  /* turunkan resolusi sendiri jika peranti lambat */
  let n = 0, jum = 0; const ukur = () => { const w = Math.round(innerWidth * dpr * skala), h = Math.round(innerHeight * dpr * skala); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; g.viewport(0, 0, w, h); } };
  return { g, U, lukis(t, dt, m, lain) { jum += dt; if (++n === 40) { if (jum / 40 > .026 && skala > .34 && !window.rakam) skala *= .8; n = jum = 0; } ukur(); g.uniform2f(U('R'), c.width, c.height); g.uniform1f(U('T'), t); g.uniform2f(U('M'), m[0], m[1]); lain && lain(g, U); g.drawArrays(g.TRIANGLES, 0, 3); } };
}
'''

EN = json.load(open(S + 'en.json'))
TERJEMAH = '''<!--cw--><script>
/* English bila bahasa CodeWeb ialah EN */
try{if(localStorage.getItem('lang')==='en'){const D=%s,g=()=>{document.documentElement.lang='en';const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){const s=n.data.trim();if(D[s])n.data=D[s]}document.querySelectorAll('[aria-label]').forEach(e=>{const s=D[e.getAttribute('aria-label')];s&&e.setAttribute('aria-label',s)})};g();new MutationObserver(g).observe(document.body,{childList:true,subtree:true,characterData:true})}}catch{}
</script><!--/cw-->
'''


def halaman(id):
    s = open(f'{S}{id}.karya').read(); meta = {k: v.strip() for k, v in (l.split(':', 1) for l in s.split('---')[0].strip().split('\n'))}
    b = lambda n: (re.search(rf'<{n}>\n?(.*?)</{n}>', s, re.S) or ['', ''])[1]
    teks = set(x.strip() for x in re.findall(r'>([^<>]+)<', b('badan'))) | set(re.findall(r'aria-label="([^"]+)"', b('badan')))
    tiada = [x for x in teks if re.search('[a-z]{2}', x) and x not in EN and x != 'Rana 35']
    if tiada: raise SystemExit(f'{id}: tiada English untuk {tiada}')
    seo = f'<link rel="canonical" href="{ALAMAT}{id}.html"><meta property="og:type" content="article"><meta property="og:title" content="{meta["tajuk"]}"><meta property="og:description" content="{meta["huraian"]}"><meta property="og:image" content="{ALAMAT}klip/{id}.jpg"><meta name="twitter:card" content="summary_large_image">'
    o = KEPALA.format(tajuk=meta['tajuk'], huraian=meta['huraian'], latar=meta.get('latar', '#000'), teks=meta.get('teks', '#fff'), sentuh=meta.get('sentuh', 'none'), gaya=b('gaya').strip(), badan=b('badan').strip())
    o = o.replace('<style>', '<!--cw-->' + seo + '<!--/cw-->\n<style>', 1)
    o += TERJEMAH % json.dumps({k: v for k, v in EN.items() if k in s or k == 'Kembali ke Pameran' or 'WebGL 2' in k}, ensure_ascii=False, separators=(',', ':'))
    if meta.get('three'): o += '<script src="aset/three.js"></script>\n'
    return o + '<script>\n' + b('js').replace('%BANTU%', BANTU).replace('%SHADER%', SHADER.replace('SKALA', meta.get('skala', '1'))).strip() + '\n</script>\n</body>\n</html>\n'


def salinan(id):
    """Kod untuk disalin: tanpa bahagian CodeWeb; Three.js dimuat dari CodeWeb supaya terus jalan."""
    return re.sub(r'<!--cw-->.*?<!--/cw-->\n?', '', open(f'{P}{id}.html').read(), flags=re.S).replace(' — CodeWeb Pameran', '').replace('src="aset/three.js"', f'src="{ALAMAT}aset/three.js"')


def aset(id):
    s = open(f'{P}{id}.html').read()
    if id == 'kamera-terurai': return [f'aset/kamera/{i:02}.webp' for i in range(72)]
    F = sorted(f for f in os.listdir(P + 'aset') if os.path.isfile(P + 'aset/' + f) and f != f'{id}.webp' and (f'aset/{f}' in s or f"'{f}'" in s)
               or f.startswith('latar-') and 'aset/latar-' in s and f"'{f[6:-5]}'" in s)
    if id == 'zarah': F += [f for f in ('pulau.glb', 'pulau-siang.webp') if f not in F]
    return ['aset/' + f for f in F] + (['aset/LICENSE-three.txt'] if 'aset/three.js' in s else [])


BACA = '''{nama} (CodeWeb Pameran)

Buka: fail HTML ini membaca aset, jadi ia perlu pelayan. Pilih satu:
1. VS Code: pasang "Live Server", klik kanan index.html, pilih "Open with Live Server".
2. Terminal: python3 -m http.server, kemudian buka http://localhost:8000
3. Terus muat naik folder ini ke hosting anda.

Kod dan model: bebas digunakan, termasuk untuk komersial. Three.js: lesen MIT (aset/LICENSE-three.txt).
'''


def tulis_zip(laluan, fail):
    with zipfile.ZipFile(laluan, 'w') as z:
        for n, d in sorted(fail.items()):
            i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16; z.writestr(i, d)


def kad(k, i):
    e = html.escape; id = k['id']; b = os.path.getsize(f'{P}zip/{id}.zip'); saiz = f'{b / 1048576:.1f} MB' if b > 104857 else f'{round(b / 1024)} KB'
    kod = '' if k['kod'] == 'zip' else f'<button type="button" data-kod="{id}">Salin kod penuh</button>'
    beban = {'g': 'Ringan', 'y': 'Sederhana', 'r': 'Berat: perlukan GPU'}[k['b']]
    return f'''<article class="ky" id="{id}" data-k="{k['k']}"><a class="ky-v" href="pameran/{id}.html" aria-label="{e(k['nama'])}"><video muted loop playsinline preload="none" poster="pameran/klip/{id}.jpg" data-src="pameran/klip/{id}.mp4" width="960" height="600"></video></a>
<div class="ky-t"><h2><a href="pameran/{id}.html">{e(k['nama'])}</a></h2><p>{e(k['baris'])}</p><details><summary>Cara dibuat dan kod</summary><p>{e(k['cara'])}</p><p><b>Sesuai untuk:</b> <span>{e(k['guna'])}</span></p><p><b>Beban:</b> <span>{beban}</span></p><div class="ky-b">{kod}<button type="button" data-prompt="{id}">Salin prompt AI</button><a href="pameran/zip/{id}.zip" download>Muat turun ZIP <span translate="no">{saiz}</span></a></div></details></div></article>'''


def bina():
    for k in KARYA: open(f"{P}{k['id']}.html", 'w').write(halaman(k['id']))
    os.makedirs(P + 'zip', exist_ok=True)
    for k in KARYA:
        s = salinan(k['id']).replace(ALAMAT + 'aset/three.js', 'aset/three.js')
        tulis_zip(f"{P}zip/{k['id']}.zip", {'index.html': s.encode(), 'BACA-SAYA.txt': BACA.format(nama=k['nama']).encode(), **{a: open(P + a, 'rb').read() for a in aset(k['id'])}})
    B = R + '/tools/blender/'; tulis_zip(P + 'zip/sumber-blender.zip', {f: open(B + f, 'rb').read() for f in os.listdir(B) if f.endswith(('.py', '.txt'))})
    open(R + '/js/pameran-data.js', 'w').write('/* DIJANA oleh tools/pameran.py */\nwindow.PAMERAN=' + json.dumps({k['id']: k['prompt'] for k in KARYA}, ensure_ascii=False, separators=(',', ':')) + ';\n')
    h = open(R + '/pameran.html').read(); h = re.sub(r'<!--KARYA-->.*?<!--/KARYA-->', lambda _: '<!--KARYA-->' + '\n'.join(kad(k, i) for i, k in enumerate(KARYA)) + '<!--/KARYA-->', h, flags=re.S)
    open(R + '/pameran.html', 'w').write(h); print(len(KARYA), 'karya siap')


if __name__ == '__main__': bina()
