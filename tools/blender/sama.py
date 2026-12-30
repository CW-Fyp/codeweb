import bpy, math, random, os, sys, time
from mathutils import Vector, noise
def baru(seed=1):
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(seed); return bpy.context.scene
def lin(h): 
    h=h.lstrip('#'); h=h if len(h)==6 else ''.join(x*2 for x in h); return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
def mat(n,c,r=.6,m=0,e=0,t=0,ior=1.45,coat=0,**k):
    x=bpy.data.materials.new(n); x.use_nodes=True; b=next(q for q in x.node_tree.nodes if q.type=='BSDF_PRINCIPLED')
    c=lin(c) if isinstance(c,str) else c
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    b.inputs['Transmission Weight'].default_value=t; b.inputs['IOR'].default_value=ior; b.inputs['Coat Weight'].default_value=coat
    if e: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e
    return x
def fin(o,m=None,bev=0,seg=3,smooth=False,sub=0):
    if m: o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=seg; q.limit_method='ANGLE'
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o
def box(l,s,m,rot=(0,0,0),bev=.02,**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev,**k)
def cyl(l,r,h,m,rot=(0,0,0),v=48,bev=0,r2=None,**k):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=l,rotation=rot); return fin(bpy.context.object,m,bev,**{'smooth':v>12,**k})
def bola(l,r,m,sub=3,s=(1,1,1),**k):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=l); o=bpy.context.object; o.scale=s; return fin(o,m,**k)
def putar(profil,m,l=(0,0,0),seg=96,rot=(0,0,0),sub=0):
    me=bpy.data.meshes.new('p'); V=[];F=[];n=len(profil)
    for i in range(seg):
        a=2*math.pi*i/seg; V+=[(r*math.cos(a),r*math.sin(a),z) for r,z in profil]
    for i in range(seg):
        for j in range(n-1): a=i*n+j;b=((i+1)%seg)*n+j; F.append((a,b,b+1,a+1))
    me.from_pydata(V,[],F); me.validate(); o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=rot; fin(o,m,smooth=True,sub=sub); return o
def lampu(l,e,saiz,c=(1,1,1),ke=(0,0,0),jenis='AREA'):
    d=bpy.data.lights.new('l',jenis); d.energy=e; d.color=c
    if jenis=='AREA': d.size=saiz
    if jenis=='SUN': d.angle=saiz
    o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(ke)-Vector(l)).to_track_quat('-Z','Y').to_euler(); return o
def kamera(l,ke,f=50,dof=None,fs=2.8):
    d=bpy.data.cameras.new('c'); d.lens=f; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(ke)-Vector(l)).to_track_quat('-Z','Y').to_euler()
    if dof: d.dof.use_dof=True; d.dof.focus_distance=dof; d.dof.aperture_fstop=fs
    bpy.context.scene.camera=o; return o
def dunia(c,s=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=next(q for q in w.node_tree.nodes if q.type=='BACKGROUND'); b.inputs[0].default_value=(*(lin(c) if isinstance(c,str) else c),1); b.inputs[1].default_value=s; return w
def render(fail,w,h,sampel=48,jenis='PNG',telus=False,pandang='AgX',look=None):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=sampel; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=8; c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.film_transparent=telus; s.view_settings.view_transform=pandang
    if look: s.view_settings.look=look
    s.render.use_persistent_data=True; s.render.image_settings.file_format=jenis; s.render.filepath=fail; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',fail,round(time.time()-t,1),'s',flush=True)

def gabung_bakar(nama,kesan,SZ=2048,SP=64,sudut=1.15,m=.0015):
    """Gabung semua mesh, atlas UV, bakar beberapa pencahayaan, eksport GLB. kesan = [(nama, fungsi sediakan cahaya)]"""
    import numpy as np; S=bpy.context.scene
    bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o.type=='MESH']; bpy.ops.object.select_all(action='DESELECT')
    for o in O: o.select_set(True)
    bpy.context.view_layer.objects.active=O[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.join(); o=bpy.context.object; o.name=nama
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode='OBJECT'); print('SEGITIGA',len(o.data.polygons),flush=True)
    if not o.data.uv_layers: o.data.uv_layers.new(name='UV')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=sudut,island_margin=m,area_weight=.2); bpy.ops.object.mode_set(mode='OBJECT')
    S.render.engine='CYCLES'; S.view_settings.view_transform='Standard'; S.cycles.samples=SP; S.cycles.caustics_reflective=S.cycles.caustics_refractive=False; S.cycles.sample_clamp_indirect=4
    for n,f in kesan:
        f(); im=bpy.data.images.new(n,SZ,SZ,float_buffer=True)
        for x in o.data.materials:
            q=x.node_tree.nodes.get('BK') or x.node_tree.nodes.new('ShaderNodeTexImage'); q.name='BK'; q.image=im; x.node_tree.nodes.active=q
        t=time.time(); bpy.ops.object.bake(type='COMBINED',margin=8,use_clear=True); print('BAKAR',nama,n,round(time.time()-t),'s',flush=True)
        np.save(f'{nama}_{n}.npy',np.array(im.pixels[:],dtype=np.float32).reshape(SZ,SZ,4)[::-1][:,:,:3])
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(nama+'.blend'),compress=True)
    o.data.materials.clear(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=nama+'.glb',use_selection=True,export_materials='NONE',export_normals=False); print('GLB',os.path.getsize(nama+'.glb')//1024,'KB',flush=True)
def pancar(m,c,s):
    b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value=(*(lin(c) if isinstance(c,str) else c),1); b.inputs['Emission Strength'].default_value=s
def buang_lampu():
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
