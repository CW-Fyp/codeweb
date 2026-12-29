"""Uji tools/mcp-katalog/index.php (MCP awam, baca sahaja): protokol, carian, setiap item, cubaan serangan, had permintaan, data terkini."""
import glob, json, os, re, shutil, socket, subprocess, sys, tempfile, time, urllib.error, urllib.request
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); bad = []; n = 0
def ok(c, m):
    global n; n += 1
    if not c: bad.append(m)
T = os.path.realpath(tempfile.mkdtemp()); os.makedirs(T + '/mcp'); shutil.copy(R + '/tools/mcp-katalog/index.php', T + '/mcp/')
for d in ('js', 'templates'): os.symlink(f'{R}/{d}', f'{T}/{d}')
open(T + '/rahsia.html', 'w').write('RAHSIA')
s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
srv = subprocess.Popen(['php', '-d', f'sys_temp_dir={T}', '-S', f'127.0.0.1:{port}', T + '/mcp/index.php'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
kaunter = lambda: [os.remove(f) for f in glob.glob(T + '/mcp-katalog-*')]
class Tak(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None
buka = urllib.request.build_opener(Tak)
def minta(badan=None, laluan='/mcp/api', kaedah='POST'):
    q = urllib.request.Request(f'http://127.0.0.1:{port}{laluan}', data=badan, method=kaedah)
    try: r = buka.open(q)
    except urllib.error.HTTPError as e: r = e
    t = r.read().decode(); return r.status, r.headers, json.loads(t) if t.startswith('{') else t
def rpc(m, p=None): return minta(json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p or {}}).encode())[2]
def alat(nama, **a):
    r = rpc('tools/call', {'name': nama, 'arguments': a})['result']; return r['content'][0]['text'], r.get('isError', False)
try:
    # protokol
    r = rpc('initialize', {'protocolVersion': '2025-06-18'})['result']; ok(r['protocolVersion'] == '2025-06-18' and r['serverInfo']['name'] == 'codeweb', 'initialize')
    L = rpc('tools/list')['result']['tools']; ok(len(L) == 7 and all(a['annotations']['readOnlyHint'] for a in L), 'senarai alat')
    ok(minta(b'{"jsonrpc":"2.0","method":"notifications/initialized"}')[0] == 202, 'pemberitahuan'); ok(minta(kaedah='GET')[0] == 405, 'GET')
    ok('error' in rpc('resources/list'), 'kaedah tidak disokong'); ok(minta(b'bukan json')[0] == 400, 'json rosak'); ok(minta(b'[1]')[0] == 400, 'senarai')
    h = minta(kaedah='GET', laluan='/mcp/'); ok(h[0] == 302 and h[1]['Location'].endswith('/sambung-claude.html'), 'browser ke panduan')
    ok(not h[1].get('Set-Cookie') and not minta(b'{}')[1].get('Set-Cookie'), 'ada kuki'); ok(minta(kaedah='GET', laluan='/mcp/lain')[0] == 404, '404')
    S = json.load(open(R + '/server.json')); ok(S['version'] == r['serverInfo']['version'] and len(S['description']) <= 100 and S['remotes'][0]['url'].endswith('/mcp/api'), 'server.json (direktori MCP) tidak sepadan') if (r := rpc('initialize')['result']) else 0
    # carian
    for kata, a, jangka in [('loader', {'jenis': 'animasi'}, '| animasi, Loader'), ('kedai makan', {'jenis': 'templat'}, 'templat-'), ('suis', {'jenis': 'komponen'}, 'Suis'),
                            ('hover kad', {'beban': 'ringan'}, 'ringan'), ('restoran', {'jenis': 'templat'}, 'estoran'), ('fadeInUp', {}, 'fadeInUp'), ('dashboard', {'jenis': 'templat'}, 'ashboard')]:
        t, e = alat('cari', kata=kata, **a); ok(not e and jangka in t, f'cari {kata}: {t[:120]}')
    for kata, jangka in [('beli domain', 'omain'), ('hosting cPanel', 'osting'), ('borang PHP', 'php'), ('flexbox', 'lex'), ('SEO google', 'seo')]:
        t, e = alat('cari_pelajaran', kata=kata); ok(not e and jangka in t.lower() + t, f'pelajaran {kata}: {t[:120]}')
    ok('Tiada padanan' in alat('cari', kata='zzqxw')[0], 'carian kosong'); t = alat('senarai_kategori')[0]; ok(all(x in t for x in ('efek (', 'animasi (', 'komponen (', 'templat (')), 'kategori')
    # rancangan, sumber luar, ralat
    J = L[[a['name'] for a in L].index('rancang_laman')]['inputSchema']['properties']['jenis_laman']['enum']; bina = open(R + '/js/bina-laman.js').read()
    for j in J:
        t, e = alat('rancang_laman', jenis_laman=j); ok(not e and t.count('| templat-') + t.count('- templat-') >= 2 and 'komponen' in t and '4. PELAJARAN' in t and 'Tiada p' not in t, f'rancang {j}: {t[:200]}')
        m = re.search(r'set=(\w+)', t); ok(not m or re.search(rf"\b{m[1]}\s*:", bina), f'set {j}')
        for u in re.findall(r'https://kataloghtml\.unisoc\.cc/([\w./-]+\.html)', t): ok(os.path.exists(f'{R}/{u}'), 'pautan ' + u)
    for kata, a, jangka in [('cuaca', {}, 'Open-Meteo'), ('waktu solat', {}, 'olat'), ('ikon', {'percuma_sahaja': True}, 'percuma'), ('carta', {}, 'art')]:
        t, e = alat('cari_sumber', kata=kata, **a); ok(not e and jangka in t and 'https://' in t, f'sumber {kata}: {t[:150]}')
    t = alat('cari_sumber', kata='ikon', percuma_sahaja=True)[0]; ok('berbayar)' not in t and 'sebahagian' not in t, 'percuma sahaja')
    for m, jangka in [('Uncaught TypeError: Cannot read properties of undefined (reading "map")', 'undefined'), ('PHP Parse error: syntax error, unexpected token', 'arse'), ('ModuleNotFoundError: No module named requests', 'ModuleNotFoundError'), ('SQLSTATE[HY000] [1045] Access denied for user', 'enied')]:
        t, e = alat('jelaskan_ralat', mesej=m); ok(not e and jangka in t.split('\n\n')[0], f'ralat {m[:30]}: {t[:200]}')
    ok('tiada dalam kamus' in alat('jelaskan_ralat', mesej='zzqxw')[0] and 'Tiada sumber' in alat('cari_sumber', kata='zzqxw')[0], 'kosong baharu')
    for nm, k in (('rancang_laman', 'jenis_laman'), ('cari_sumber', 'kata'), ('jelaskan_ralat', 'mesej')):
        for v in ('../../rahsia.html', ['x'], {'a': 1}, 'x' * 5000, '', None):
            t, e = alat(nm, **{k: v}); ok('RAHSIA' not in t and T not in t and R not in t and (e or isinstance(v, str)), f'serangan {nm} {str(v)[:20]}')
    kaunter()
    # setiap item mesti boleh diambil
    data = json.load(open(R + '/js/mcp-data.json')); ids = [x['id'] for x in data]; ok(len(ids) == len(set(ids)) > 900, 'id berulang')
    for x in data[::25]:
        kaunter(); t, e = alat('ambil_kod', id=x['id']); ok(not e and next(iter(x['kod'].values()))[:40] in t, 'kod ' + x['id'])
    ok(all(os.path.exists(R + '/' + x['laman'].split('#')[0]) for x in data), 'pautan demo putus')
    for f in [x['fail'] for x in json.load(open(R + '/templates/index.json'))['templat']]:
        kaunter(); t, e = alat('ambil_kod', id='templat-' + f); ok(not e and '[baris 1-' in t and 'TPL-INFO' not in t and 'id="tcp-' not in t and len(t.encode()) < 70_000, 'templat ' + f)
    asal = open(R + '/templates/penuh-kedai.html').read(); o, d = '', 1
    while d:
        t = alat('ambil_kod', id='templat-penuh-kedai', dari_baris=d)[0]; k, b = t.split(']\n\n', 1); o += b; d = int(k.rsplit('dari_baris ', 1)[1]) if 'sambung' in k else 0
    ok(o.rstrip('\n') == re.sub(r'<!--TPL-INFO-->.*?<!--/TPL-INFO-->|<!--AI-GUNA .*?-->\n?|<(style|script) id="?tcp-(?:css|js)"?>.*?</\1>', '', asal, flags=re.S).rstrip('\n'), 'templat bercantum tidak sama dengan asal')
    # serangan
    kaunter()
    for i in ['../rahsia.html', 'templat-../rahsia', 'templat-../../rahsia', '/etc/passwd', 'templat-kafe/../../rahsia', 'php://filter/resource=index.php', 'templat-ka\0fe', "' OR 1=1 --", 'efek-1 ', 'EFEK-1']:
        t, e = alat('ambil_kod', id=i); ok((e and 'RAHSIA' not in t and T not in t and R not in t) or i == 'efek-1 ', f'serangan {i!r}: {t[:80]}')
    for a in [{'kata': ['x']}, {'kata': ''}, {'kata': 'x' * 201}, {'kata': {'a': 1}}, {}, {'kata': '((((', 'kategori': '.*'}]:
        t, e = alat('cari', **a); ok(e or 'Tiada padanan' in t, f'input pelik {str(a)[:40]}')
    ok(alat('simpan_fail', laluan='x')[1] and alat('system')[1], 'alat palsu'); ok(minta(b'{"a":"' + b'x' * 70000 + b'"}')[0] == 413, 'badan besar')
    ok(minta(b'[' * 5000)[0] == 400, 'json bersarang')
    t = open(R + '/tools/mcp-katalog/index.php').read(); ok(not re.search(r'\b(eval|exec|shell_exec|system|passthru|popen|proc_open|include|require|unserialize|file_put_contents|unlink|rename|curl_\w+|mail)\s*\(', t), 'fungsi berbahaya dalam kod')
    kaunter(); kod = [minta(b'{"jsonrpc":"2.0","id":1,"method":"ping"}')[0] for _ in range(302)]; ok(429 in kod[-3:] or kod[-1] == 200 and time.localtime().tm_sec < 10, 'had permintaan'); ok(kod[0] == 200, 'had terlalu awal')
finally: srv.kill(); shutil.rmtree(T)
s = subprocess.run([sys.executable, R + '/tools/mcp_data.py', '--semak'], capture_output=True, text=True); ok(s.returncode == 0, s.stderr[-200:])
print('GAGAL ' + str(bad[:12]) if bad else f'mcp katalog OK ({n} semakan)'); sys.exit(bool(bad))
