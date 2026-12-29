/* belajar-blender.html: banding cahaya, pilih cara, penulis skrip Blender, kuiz */
(function () {
  const $ = s => document.querySelector(s), kurang = matchMedia('(prefers-reduced-motion: reduce)').matches;
  $('#bb input').oninput = e => $('#bb').style.setProperty('--x', e.target.value + '%');

  /* permainan: 0 = model hidup, 1 = jujukan imej, 2 = video */
  const P = ['Model hidup', 'Jujukan imej', 'Video pendek'], G = [
    ['Pembeli mahu memusing kasut dan menukar warnanya', 0, 'Dia perlu mengawal sudut dan warna, jadi modelnya mesti hidup.'],
    ['Jam tangan mewah terbuka perlahan bila skrol', 1, 'Rupa mesti sempurna, dan gerakannya sentiasa sama. Imej sudah cukup.'],
    ['Latar awan bergerak di belakang tajuk', 2, 'Tiada siapa menyentuhnya. Video pendek paling ringan.'],
    ['Pelan rumah yang boleh diketik setiap bilik', 0, 'Setiap bilik perlu bertindak balas pada ketikan.']];
  $('#gm').innerHTML = G.map((g, i) => `<div class="it" data-i="${i}"><h4>${g[0]}</h4><div class="chips">${P.map((p, j) => `<button type="button" data-j="${j}">${p}</button>`).join('')}</div><p class="gm-j" role="status"></p></div>`).join('');
  let betul = 0, jawab = 0;
  $('#gm').onclick = e => {
    const b = e.target.closest('[data-j]'); if (!b) return; const k = b.closest('[data-i]'); if (k.dataset.s) return; k.dataset.s = 1;
    const g = G[+k.dataset.i], ok = +b.dataset.j === g[1]; b.classList.add('on'); jawab++; betul += ok; BL.beep(ok);
    k.querySelector('.gm-j').innerHTML = `<b>${ok ? 'Betul.' : 'Lebih sesuai:'}</b> <span>${ok ? '' : P[g[1]] + '.'}</span> <span>${g[2]}</span>`;
    if (jawab === G.length) { $('#gm-m').hidden = false; $('#gm-m b').textContent = betul + ' / ' + G.length; }
  };

  /* penulis skrip */
  const O = { bentuk: ['Kubus', 'Silinder', 'Sfera', 'Donat', 'Permata'], bahan: ['Plastik', 'Logam', 'Kaca', 'Bercahaya'], bilangan: ['1', '3', '9'], cahaya: ['Studio', 'Senja', 'Neon'] };
  const TAJUK = { bentuk: 'Bentuk', bahan: 'Bahan', bilangan: 'Bilangan', cahaya: 'Cahaya' }, WARNA = ['#e8432e', '#ffd257', '#1f6b3c', '#2f7de1', '#ef8fb0', '#f4efe2'], NW = ['Merah', 'Kuning', 'Hijau', 'Biru', 'Merah jambu', 'Putih gading'];
  const d = { bentuk: 3, bahan: 0, bilangan: 1, cahaya: 0, warna: 0 };
  $('#sb-k').innerHTML = Object.keys(O).map(k => `<fieldset><legend>${TAJUK[k]}</legend><div class="chips">${O[k].map((x, i) => `<button type="button" class="chip" data-g="${k}" data-n="${i}">${x}</button>`).join('')}</div></fieldset>`).join('')
    + `<fieldset><legend>Warna</legend><div class="chips">${WARNA.map((w, i) => `<button type="button" class="sb-w" data-g="warna" data-n="${i}" style="background-color:${w}" aria-label="${NW[i]}"></button>`).join('')}</div></fieldset>`;
  const linear = h => [1, 3, 5].map(i => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return +(c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4).toFixed(3); });
  const LAMPU = [[['#ffffff', 700, [-4, -4, 6]], ['#ffe8cc', 250, [5, -2, 3]]], [['#ff8a3c', 900, [-6, -3, 2.5]], ['#5a6cff', 220, [5, 2, 5]]], [['#ff2f92', 700, [-5, -2, 3]], ['#23c8ff', 700, [5, -2, 3]]]];
  const susun = n => n === 1 ? [[0, 0]] : n === 3 ? [-1, 0, 1].map(x => [x * 2.4, 0]) : [-1, 0, 1].flatMap(x => [-1, 0, 1].map(y => [x * 2.4, y * 2.4]));
  function skrip() {
    const n = +O.bilangan[d.bilangan], w = linear(WARNA[d.warna]).join(', ');
    const buat = ['bpy.ops.mesh.primitive_cube_add(size=1.6, location=(x, y, 0.8))\n    tepi = bpy.context.object.modifiers.new("Tepi bulat", "BEVEL")\n    tepi.width, tepi.segments = 0.18, 6', 'bpy.ops.mesh.primitive_cylinder_add(radius=0.8, depth=1.6, vertices=96, location=(x, y, 0.8))\n    tepi = bpy.context.object.modifiers.new("Tepi bulat", "BEVEL")\n    tepi.width, tepi.segments = 0.08, 5', 'bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, segments=96, ring_count=48, location=(x, y, 0.9))', 'bpy.ops.mesh.primitive_torus_add(major_radius=0.72, minor_radius=0.34, major_segments=96, minor_segments=48, location=(x, y, 0.34))', 'bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(x, y, 0.95))'][d.bentuk];
    const bahan = ['atur("Roughness", 0.35)', 'atur("Metallic", 1.0)\natur("Roughness", 0.18)', 'atur("Transmission Weight", 1.0)\natur("Roughness", 0.02)\natur("IOR", 1.45)', `atur("Emission Color", (${w}, 1))\natur("Emission Strength", 4.0)`][d.bahan];
    return `import bpy, math, os
from mathutils import Vector

# 1. Kosongkan babak. Jalankan dalam fail BAHARU: objek sedia ada dipadam
babak = bpy.context.scene
for o in list(babak.objects): bpy.data.objects.remove(o)

# 2. Bahan
bahan = bpy.data.materials.new("Bahan saya")
bahan.use_nodes = True
def atur(nama, nilai): bahan.node_tree.nodes["Principled BSDF"].inputs[nama].default_value = nilai
atur("Base Color", (${w}, 1))
${bahan}

# 3. Objek
for x, y in ${JSON.stringify(susun(n)).replace(/\[(-?[\d.]+),(-?[\d.]+)\]/g, '($1, $2)').replace(/\),\(/g, '), (')}:
    ${buat}
    o = bpy.context.object
    o.data.materials.append(bahan)${d.bentuk === 4 ? '' : '\n    bpy.ops.object.shade_smooth()'}
objek = list(babak.objects)

# 4. Lantai, lampu dan kamera
bpy.ops.mesh.primitive_plane_add(size=60)
def lampu(warna, kuasa, tempat):
    data = bpy.data.lights.new("Lampu", "AREA")
    data.color, data.energy, data.size = warna, kuasa, 4
    l = bpy.data.objects.new("Lampu", data)
    l.location = tempat
    l.rotation_euler = (Vector((0, 0, 0.6)) - l.location).to_track_quat("-Z", "Y").to_euler()
    babak.collection.objects.link(l)
${LAMPU[d.cahaya].map(l => `lampu((${linear(l[0]).join(', ')}), ${l[1]}, (${l[2].join(', ')}))`).join('\n')}
babak.world = bpy.data.worlds.new("Dunia")
kamera = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))
kamera.data.lens = 50
kamera.location = (${n === 1 ? '3.6, -5.2, 3.4' : n === 3 ? '4.5, -9.5, 5' : '8, -11, 8'})
kamera.rotation_euler = (Vector((0, 0, 0.6)) - kamera.location).to_track_quat("-Z", "Y").to_euler()
babak.collection.objects.link(kamera)
babak.camera = kamera

# 5. Simpan gambar dan model untuk web
folder = os.path.expanduser("~")
babak.render.engine = "CYCLES"
babak.cycles.samples = 64
babak.render.resolution_x, babak.render.resolution_y = 1280, 800
babak.render.filepath = os.path.join(folder, "gambar-saya.png")
bpy.ops.render.render(write_still=True)
for o in babak.objects: o.select_set(o in objek)
bpy.ops.export_scene.gltf(filepath=os.path.join(folder, "model-saya.glb"), use_selection=True, export_apply=True)
print("Siap:", folder)
`;
  }
  let gambar = () => {};
  function segar() {
    document.querySelectorAll('#sb-k [data-g]').forEach(b => { const on = d[b.dataset.g] === +b.dataset.n; b.setAttribute('aria-pressed', on); b.classList.toggle('on', on && !b.classList.contains('sb-w')); });
    $('#sb-p').textContent = skrip(); gambar();
  }
  $('#sb-k').onclick = e => { const b = e.target.closest('[data-g]'); if (b) { d[b.dataset.g] = +b.dataset.n; segar(); } };
  window.skripBlender = (o) => { Object.assign(d, o); return skrip(); };   // untuk ujian

  /* pratonton: Three.js dimuat hanya bila bahagian ini hampir kelihatan */
  function mulaPratonton() {
    const c = $('#sb-c'); let R; try { R = new THREE.WebGLRenderer({ canvas: c, antialias: true }); } catch { return; }
    R.setPixelRatio(Math.min(devicePixelRatio || 1, 1.75)); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05; R.shadowMap.enabled = true;
    const S = new THREE.Scene(), K = new THREE.PerspectiveCamera(32, 1, .1, 100), pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new THREE.RoomEnvironment(), .04).texture;
    const lantai = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ color: 0xcfd6cb, roughness: .8 })); lantai.rotation.x = -Math.PI / 2; lantai.receiveShadow = true; S.add(lantai);
    const L = [0, 1].map(i => { const l = new THREE.DirectionalLight(); l.castShadow = !i; l.shadow.mapSize.set(1024, 1024); Object.assign(l.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6 }); l.shadow.radius = 6; S.add(l); return l; });
    const bulat = (() => { const g = new THREE.BoxGeometry(1.6, 1.6, 1.6, 14, 14, 14), p = g.attributes.position, n = g.attributes.normal, v = new THREE.Vector3(), q = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); q.copy(v).clampScalar(-.62, .62); v.sub(q).normalize(); n.setXYZ(i, v.x, v.y, v.z); p.setXYZ(i, q.x + v.x * .18, q.y + v.y * .18, q.z + v.z * .18); } return g; })();
    const donat = new THREE.TorusGeometry(.72, .34, 48, 96); donat.rotateX(Math.PI / 2); const GEO = [[bulat, .8], [new THREE.CylinderGeometry(.8, .8, 1.6, 96), .8], [new THREE.SphereGeometry(.9, 96, 48), .9], [donat, .34], [new THREE.IcosahedronGeometry(1, 0), .95]];
    let K2 = new THREE.Group(), jauh = 9; S.add(K2);
    gambar = () => {
      S.remove(K2); K2 = new THREE.Group(); const w = new THREE.Color(WARNA[d.warna]), m = [() => new THREE.MeshStandardMaterial({ color: w, roughness: .35 }), () => new THREE.MeshStandardMaterial({ color: w, metalness: 1, roughness: .18 }), () => new THREE.MeshPhysicalMaterial({ color: w, transmission: 1, thickness: 1.2, roughness: .02, ior: 1.45 }), () => new THREE.MeshStandardMaterial({ color: 0, emissive: w, emissiveIntensity: 2.2 })][d.bahan](); m.flatShading = d.bentuk === 4;
      const n = +O.bilangan[d.bilangan]; susun(n).forEach(([x, z]) => { const o = new THREE.Mesh(GEO[d.bentuk][0], m); o.position.set(x, GEO[d.bentuk][1], -z); o.castShadow = o.receiveShadow = true; K2.add(o); }); S.add(K2);
      const A = LAMPU[d.cahaya]; L.forEach((l, i) => { l.color.set(A[i][0]); l.intensity = A[i][1] / 190; l.position.set(A[i][2][0], A[i][2][2], -A[i][2][1]); }); S.environmentIntensity = d.cahaya ? .18 : .32; jauh = n === 1 ? 5.4 : n === 3 ? 11 : 14; const t = [0xdfe5da, 0x5b3440, 0x1a1030][d.cahaya]; S.background = new THREE.Color(t); lantai.material.color.set(t); lukis(0);
    };
    let sudut = .55, nampak = true, lalu = 0; new IntersectionObserver(e => { nampak = e[0].isIntersecting; }).observe(c); let x0 = null; c.onpointerdown = e => { x0 = e.clientX; }; addEventListener('pointerup', () => x0 = null); c.onpointermove = e => { if (x0 != null) { sudut -= (e.clientX - x0) * .01; x0 = e.clientX; if (kurang) lukis(0); } };
    function lukis() { const w = c.parentNode.clientWidth, h = c.parentNode.clientHeight; if (c.width !== Math.round(w * R.getPixelRatio()) || c.height !== Math.round(h * R.getPixelRatio())) { R.setSize(w, h, false); K.aspect = w / h; K.updateProjectionMatrix(); } const j = jauh * Math.max(1, 1.15 / K.aspect); K.position.set(Math.sin(sudut) * j * .86, j * .5, Math.cos(sudut) * j * .86); K.lookAt(0, .6, 0); R.render(S, K); }
    gambar(); if (!kurang) (function ulang(t) { if (nampak && !document.hidden) { if (x0 == null) sudut += Math.min(.05, (t - lalu) / 1000 || 0) * .25; lukis(); } lalu = t; requestAnimationFrame(ulang); })(0);
  }
  const io = new IntersectionObserver(e => { if (!e[0].isIntersecting) return; io.disconnect(); const s = document.createElement('script'); s.src = 'pameran/aset/three.js' + (window.VF || ''); s.onload = mulaPratonton; document.head.append(s); }, { rootMargin: '600px' }); io.observe($('#sb-c')); segar();

  $('#pr').textContent = 'Buat sebuah gerai kopi kecil gaya poligon rendah dalam fail Blender yang terbuka.\n- Kaunter kayu, bumbung kanvas berjalur, papan menu, dua bangku dan tiga pokok.\n- Satu lampu matahari senja dan satu lampu kuning dalam gerai.\n- Beri nama yang jelas kepada setiap objek.\n- Tunjukkan gambar dari kamera sebelum anda teruskan ke langkah seterusnya.\nBila saya setuju, bakar cahaya ke tekstur 2048 piksel dan eksport sebagai GLB.';

  BL.quiz($('#qz'), [
    ['Apa maksud membakar cahaya?', ['Menyimpan cahaya dan bayang ke dalam tekstur', 'Menambah lebih banyak lampu di pelayar', 'Memadam semua warna'], 0, 'Pelayar hanya memaparkan gambar yang sudah siap, jadi telefon tidak perlu mengira cahaya.'],
    ['Fail apa yang paling biasa untuk model 3D di web?', ['PSD', 'GLB', 'DOCX'], 1, 'GLB ialah glTF dalam satu fail. Three.js boleh terus membacanya.'],
    ['Bila jujukan imej lebih baik daripada model hidup?', ['Bila pelawat perlu memusing objek', 'Bila gerakan sentiasa sama dan rupa mesti seperti filem', 'Bila laman tiada gambar'], 1, 'Imej membawa mutu render penuh, tetapi sudutnya tidak boleh diubah.'],
    ['Model anda 40 MB. Apa langkah pertama?', ['Terus terbitkan', 'Cantum objek, kecilkan tekstur dan mampatkan GLB', 'Tukar kepada PDF'], 1, 'Kebanyakan berat datang daripada tekstur dan butiran yang pelawat tidak nampak.']
  ], 'blender');
})();
