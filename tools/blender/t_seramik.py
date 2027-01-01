# Seramik glasir biru putih: python3 seramik.py mangkuk,teko,h_kuning 64 /tmp/SR 1
import bpy,sys,math,random,os
from mathutils import Vector
L,SP,OUT,SK=sys.argv[1].split(','),int(sys.argv[2]),sys.argv[3],float(sys.argv[4]); os.makedirs(OUT,exist_ok=True)
BIRU=(.006,.07,.34); PUTIH=(.83,.83,.8); KUNING=(.95,.55,.03)
def mula(w,h,lut=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=SP; s.cycles.use_denoising=True; s.render.film_transparent=lut; s.render.resolution_x=int(w*SK); s.render.resolution_y=int(h*SK); s.view_settings.view_transform='Standard'; s.view_settings.exposure=-.25
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; b=W.node_tree.nodes['Background']; b.inputs[0].default_value=(.93,.96,1,1); b.inputs[1].default_value=.55
    for p,e,z in(((-4,-3,6),620,2.6),((5,-2,3),130,3),((1,5,4),240,3)):
        d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=z; o=bpy.data.objects.new('l',d); o.location=p; o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; s.collection.objects.link(o)
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; return s,o
def kam(o,p,t,l): o.location=p; o.data.lens=l; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def glasir(corak='jalur',a=PUTIH,b=BIRU,**k):
    m=bpy.data.materials.new('g'); m.use_nodes=True; n=m.node_tree.nodes; ln=m.node_tree.links.new; B=n['Principled BSDF']
    def N(t,**q):
        x=n.new('ShaderNode'+t)
        for i,v in q.items(): setattr(x,i,v)
        return x
    def M(op,x,y=0,z=None):
        q=N('Math',operation=op)
        for i,v in enumerate((x,y,z)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: ln(v,q.inputs[i])
        return q.outputs[0]
    tc=N('TexCoord'); w=N('TexNoise'); w.inputs['Scale'].default_value=3.2; ln(tc.outputs['Object'],w.inputs['Vector']); mx=N('MixRGB'); mx.inputs[0].default_value=.035; ln(tc.outputs['Object'],mx.inputs[1]); ln(w.outputs['Color'],mx.inputs[2]); s=N('SeparateXYZ'); ln(mx.outputs[0],s.inputs[0]); X,Y,Z=s.outputs
    sd=M('ARCTAN2',Y,X); r=M('SQRT',M('ADD',M('MULTIPLY',X,X),M('MULTIPLY',Y,Y)))
    u=M('DIVIDE',sd,2*math.pi)
    def lembut(v,t=.5,g=.03): q=N('MapRange',clamp=True); ln(v,q.inputs[0]); q.inputs[1].default_value=t-g; q.inputs[2].default_value=t+g; return q.outputs[0]
    if corak=='jalur': f=lembut(M('PINGPONG',M('MULTIPLY',Z,k.get('n',3.2)),.5),.27,.02)
    elif corak=='tegak': f=lembut(M('PINGPONG',M('MULTIPLY',u,k.get('n',22)),.5),.26,.03)
    elif corak=='titik':
        p=M('PINGPONG',M('MULTIPLY',u,k.get('n',16)),.5); q=M('PINGPONG',M('ADD',M('MULTIPLY',Z,k.get('nz',3)),.15),.5); f=M('SUBTRACT',1,lembut(M('SQRT',M('ADD',M('MULTIPLY',p,p),M('MULTIPLY',q,q))),.25,.02))
    elif corak=='ombak': f=lembut(M('PINGPONG',M('ADD',M('MULTIPLY',Z,k.get('n',3.4)),M('MULTIPLY',M('SINE',M('MULTIPLY',sd,k.get('g',9))),.16)),.5),.27,.02)
    elif corak=='celup': f=lembut(M('ADD',Z,M('MULTIPLY',M('SINE',M('MULTIPLY',sd,3)),.02)),k.get('z',.5),.008)
    elif corak=='bulat': f=lembut(M('PINGPONG',M('MULTIPLY',r,k.get('n',3)),.5),.3,.02)
    else: f=None
    c=N('MixRGB'); c.inputs[1].default_value=(*a,1); c.inputs[2].default_value=(*b,1)
    if f is None: c.inputs[0].default_value=0
    else: ln(f,c.inputs[0])
    t=N('TexNoise'); t.inputs['Scale'].default_value=7; t.inputs['Detail'].default_value=8; ln(tc.outputs['Object'],t.inputs['Vector']); rp=N('MapRange'); ln(t.outputs['Fac'],rp.inputs[0]); rp.inputs[3].default_value=.86; rp.inputs[4].default_value=1.1; g=N('MixRGB',blend_type='MULTIPLY'); g.inputs[0].default_value=1; ln(c.outputs[0],g.inputs[1]); ln(rp.outputs[0],g.inputs[2])
    v=N('TexVoronoi'); v.inputs['Scale'].default_value=34; ln(tc.outputs['Object'],v.inputs['Vector']); bt=M('LESS_THAN',v.outputs['Distance'],.09); bt2=N('MixRGB'); ln(M('MULTIPLY',bt,.35),bt2.inputs[0]); ln(g.outputs[0],bt2.inputs[1]); bt2.inputs[2].default_value=(.25,.16,.09,1); ln(bt2.outputs[0],B.inputs['Base Color'])
    B.inputs['Roughness'].default_value=.2; B.inputs['Coat Weight'].default_value=.6; B.inputs['Coat Roughness'].default_value=.06; B.inputs['Subsurface Weight'].default_value=.05
    bm=N('Bump'); bm.inputs['Strength'].default_value=.14; bm.inputs['Distance'].default_value=.03; bn=N('TexNoise'); bn.inputs['Scale'].default_value=4.5; mp=N('Mapping'); mp.inputs['Scale'].default_value=(.4,.4,3); ln(tc.outputs['Object'],mp.inputs[0]); ln(mp.outputs[0],bn.inputs['Vector']); ln(bn.outputs['Fac'],bm.inputs['Height']); ln(bm.outputs[0],B.inputs['Normal']); ln(bm.outputs[0],B.inputs['Coat Normal']); return m
def larik(P,m,tebal=.05,p=(0,0,0),sub=2):
    """P = profil luar (jejari,tinggi) dari bawah ke atas"""
    me=bpy.data.meshes.new('l'); S=72; V=[];F=[]
    for r,z in P: V+=[(r*math.cos(2*math.pi*i/S),r*math.sin(2*math.pi*i/S),z) for i in range(S)]
    for j in range(len(P)-1): F+=[(j*S+i,j*S+(i+1)%S,(j+1)*S+(i+1)%S,(j+1)*S+i) for i in range(S)]
    V.append((0,0,P[0][1])); F+=[(len(V)-1,(i+1)%S,i) for i in range(S)]; me.from_pydata(V,[],F); o=bpy.data.objects.new('l',me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m); o.location=p
    if tebal: q=o.modifiers.new('s','SOLIDIFY'); q.thickness=tebal; q.offset=-1
    q=o.modifiers.new('b','SUBSURF'); q.levels=q.render_levels=sub
    for f in me.polygons: f.use_smooth=True
    return o
def paip(T,r,m,p=(0,0,0),hujung=None):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=24; c.use_fill_caps=True; s=c.splines.new('BEZIER'); s.bezier_points.add(len(T)-1)
    for b,t in zip(s.bezier_points,T): b.co=t[:3]; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=t[3] if len(t)>3 else 1
    o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=p; c.materials.append(m); return o
def telinga(x,z,t,m,r=.065,l=.38): return [(x-.06,0,z-t/2,1.15),(x+l*.8,0,z-t*.42),(x+l,0,z+t*.1),(x+l*.55,0,z+t*.52),(x-.05,0,z+t*.5,1.15)]
def mangkuk(p=(0,0,0),k=None): m=k or glasir('jalur',n=2.6); larik([(.42,0),(.46,.02),(.47,.1),(.62,.17),(.95,.42),(1.14,.74),(1.2,.98)],m,.06,p)
def mangkukkecil(p=(0,0,0)): larik([(.3,0),(.33,.02),(.33,.08),(.5,.14),(.68,.36),(.74,.6)],glasir('titik',n=14,nz=3.3,a=PUTIH),.05,p)
def cawan(p=(0,0,0),k=None,rot=0):
    m=k or glasir('tegak',n=20); o=larik([(.42,0),(.47,.02),(.5,.1),(.53,.5),(.54,.9),(.56,1.06)],m,.05,p); t=paip(telinga(.53,.56,.58,m),.065,glasir('',a=BIRU),p); t.rotation_euler[2]=rot
def pinggan(p=(0,0,0)): larik([(.75,0),(.8,.02),(.82,.05),(1.0,.09),(1.3,.17),(1.5,.27)],glasir('bulat',n=2.7),.05,p)
def teko(p=(0,0,0),rot=0):
    m=glasir('ombak',n=2.6,g=8); b=glasir('',a=BIRU); larik([(.55,0),(.62,.03),(.86,.25),(.98,.58),(.92,.92),(.66,1.16),(.42,1.24)],m,.05,p); larik([(.47,0),(.45,.05),(.3,.13),(.12,.18),(.09,.22),(.14,.29),(.13,.36),(.04,.4),(.005,.4)],b,0,(p[0],p[1],p[2]+1.22))
    for T,r in(([(.8,0,.42,1.5),(1.18,0,.66,1.05),(1.4,0,1.05,.8),(1.58,0,1.22,.72)],.13),([(-.86,0,.34),(-1.3,0,.42),(-1.5,0,.78),(-1.22,0,1.12),(-.74,0,1.04)],.075)): o=paip(T,r,b if r<.1 else m,p); o.rotation_euler[2]=rot
def jag(p=(0,0,0),rot=0): m=glasir('celup',z=.72,a=BIRU,b=PUTIH); larik([(.5,0),(.56,.03),(.72,.3),(.74,.62),(.58,1.05),(.48,1.35),(.54,1.62)],m,.05,p); o=paip([(-.66,0,.5,1.1),(-1.05,0,.66),(-1.12,0,1.1),(-.82,0,1.46),(-.48,0,1.42,1.1)],.07,glasir('',a=PUTIH),p); o.rotation_euler[2]=rot
def pasu(p=(0,0,0),k=None): larik([(.42,0),(.5,.03),(.78,.4),(.86,.82),(.66,1.28),(.34,1.62),(.27,1.9),(.36,2.14)],k or glasir('titik',n=18,nz=2.3,a=BIRU,b=PUTIH),.05,p)
def bekas(p=(0,0,0)): m=glasir('jalur',n=4.2,a=PUTIH); larik([(.5,0),(.56,.03),(.62,.2),(.64,.6),(.58,.86)],m,.05,p); larik([(.62,0),(.6,.06),(.36,.15),(.11,.19),(.1,.24),(.16,.32),(.1,.4),(.005,.41)],glasir('',a=KUNING),0,(p[0],p[1],p[2]+.86))
def buah(p,r=.34): larik([(.05*r/.34,-r*.98)]+[(r*math.sin(a),-r*math.cos(a)*1.0) for a in[.35,.7,1.05,1.4,1.75,2.1,2.45,2.8]]+[(.04,r*1.18),(.005,r*1.22)],glasir('',a=(.95,.52,.01)),0,p)
J={'mangkuk':(1.0,.45,4.5),'mangkukkecil':(.6,.3,2.9),'cawan':(.9,.5,2.9),'pinggan':(1.2,.1,5),'teko':(1.3,.75,5),'jag':(1.,.8,4.3),'pasu':(1,1.05,5),'bekas':(1,.6,3.2)}
def latar(c,z=0):
    m=bpy.data.materials.new('k'); m.use_nodes=True; B=m.node_tree.nodes['Principled BSDF']; B.inputs['Base Color'].default_value=(*c,1); B.inputs['Roughness'].default_value=.75
    V=[(-14,-9,0),(14,-9,0),(-14,3.2,0),(14,3.2,0)]+[(x,3.2+1.6*math.sin(a),1.6-1.6*math.cos(a)) for a in[i*math.pi/20 for i in range(1,11)] for x in(-14,14)]+[(-14,4.8,12),(14,4.8,12)]; F=[(i,i+1,i+3,i+2) for i in range(0,len(V)-2,2)]; me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); o=bpy.data.objects.new('b',me); o.location.z=z; bpy.context.scene.collection.objects.link(o); me.materials.append(m)
    for f in me.polygons: f.use_smooth=True
def h_kuning(c):
    latar((.93,.55,.035)); teko((-.15,.55,0),-.25); mangkuk((2.15,-.1,0)); buah((1.9,-.15,.72)); buah((2.45,.1,.74),.32); pasu((-2.25,1.0,0)); cawan((-1.7,-1.05,0),None,2.6); mangkukkecil((.55,-1.25,0)); buah((-.62,-1.5,.33)); jag((3.75,1.3,0),.3); kam(c,(0,-11.5,3.6),(.75,0,2.05),50)
def h_biru(c):
    latar((.008,.085,.38)); pinggan((0,-.2,0)); mangkukkecil((0,-.2,.16)); bekas((2.2,.7,0)); cawan((-2.05,.35,0),glasir('jalur',n=3.2),.2); buah((1.5,-1.3,.33)); kam(c,(0,-8.6,5),(.1,0,.4),58)
def h_rak(c):
    latar((.72,.77,.84),-4); w=bpy.data.materials.new('w'); w.use_nodes=True; w.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.9,.9,.9,1)
    for z in(0,2.7): bpy.ops.mesh.primitive_cube_add(size=1,location=(0,.6,z-.08)); o=bpy.context.object; o.scale=(13,2.2,.16); o.data.materials.append(w)
    for f,p in((pasu,(-3.6,.5,0)),(teko,(-1.2,.5,0)),(mangkuk,(1.4,.5,0)),(jag,(3.7,.5,0)),(mangkuk,(-3.2,.5,2.7)),(cawan,(-1.1,.5,2.7)),(cawan,(.3,.5,2.7)),(bekas,(1.9,.5,2.7)),(mangkukkecil,(3.5,.5,2.7)),(mangkukkecil,(3.5,.5,3.16))): f(p)
    kam(c,(0,-13,3),(0,0,2.2),52)
for n in L:
    if n[:2]=='h_': s,c=mula(1700,1150,False); globals()[n](c)
    else:
        s,c=mula(900,900); globals()[n](); a,z,d=J[n]; kam(c,(0,-d*1.25,z+d*(.95 if n=='pinggan' else .42)),(.1 if n in('cawan','teko') else 0,0,z),62)
        if n=='cawan': c.data.lens=56
    s.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True); print('RENDER',n,flush=True)
