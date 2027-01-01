# Potongan daging (latar lutsinar): python3 daging.py kiub,tetel 48 /tmp/DF 1
import bpy,sys,math,random,os
from mathutils import Vector
TX='/tmp/dg'  # folder tekstur: t_a.png (bermarmar) dan t_b.png (kurang lemak), jubin foto daging 1400px
JT=.42
L,SP,OUT,SK=sys.argv[1].split(','),int(sys.argv[2]),sys.argv[3],float(sys.argv[4]); os.makedirs(OUT,exist_ok=True)
def mula():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=SP; s.cycles.use_denoising=True; s.render.film_transparent=True
    s.render.resolution_x=s.render.resolution_y=int(1000*SK); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.25
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,.97,.94,1); w.node_tree.nodes['Background'].inputs[1].default_value=.4
    for p,e,z in(((-3,-2,5),330,2.2),((4,-1,3),90,2.5),((0,4,3),160,3)):
        d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=z; o=bpy.data.objects.new('l',d); o.location=p; o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o)
    c=bpy.data.cameras.new('c'); c.lens=70; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; return s,o
def kam(o,p,t=(0,0,0),l=70): o.location=p; o.data.lens=l; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def daging(nama,serat=(1,1,1),marb=.5,lemak=None,gelap=1,skala=1,benih=0):
    """lemak=(paksi,had,lebar): lapisan lemak pada satu sisi"""
    m=bpy.data.materials.new(nama); m.use_nodes=True; n=m.node_tree.nodes; k=m.node_tree.links.new; B=n['Principled BSDF']
    def N(t,**a):
        x=n.new('ShaderNode'+t)
        for p,v in a.items(): setattr(x,p,v)
        return x
    tc=N('TexCoord'); mp=N('Mapping'); k(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=[x*skala for x in serat]; mp.inputs['Location'].default_value=(benih*3.1+.31,benih*1.7+.23,benih+.37)
    nz=N('TexNoise'); k(mp.outputs[0],nz.inputs['Vector']); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=6
    mx=N('MixRGB'); mx.inputs[0].default_value=.34; k(mp.outputs[0],mx.inputs[1]); k(nz.outputs['Color'],mx.inputs[2])
    def urat(sc,lo,hi):
        v=N('TexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=sc; k(mx.outputs[0],v.inputs['Vector']); r=N('ValToRGB'); r.color_ramp.elements[0].position=lo; r.color_ramp.elements[0].color=(1,1,1,1); r.color_ramp.elements[1].position=hi; r.color_ramp.elements[1].color=(0,0,0,1); k(v.outputs['Distance'],r.inputs[0]); return r
    def topeng(sc,a,b):
        v=N('TexNoise'); v.inputs['Scale'].default_value=sc; v.inputs['Detail'].default_value=3; k(mp.outputs[0],v.inputs['Vector']); r=N('ValToRGB'); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=b; k(v.outputs['Fac'],r.inputs[0]); return r
    def mt(op,a,b):
        x=N('Math',operation=op,use_clamp=True)
        for i,y in((0,a),(1,b)): 
            if isinstance(y,(int,float)): x.inputs[i].default_value=y
            else: k(y,x.inputs[i])
        return x.outputs[0]
    u=mt('MULTIPLY',urat(5,.008,.05).outputs[0],topeng(2.6,.56-.22*marb,.66-.1*marb).outputs[0]); h=mt('MULTIPLY',urat(15,.01,.07).outputs[0],topeng(4.2,.62-.2*marb,.7-.1*marb).outputs[0]); f=mt('MAXIMUM',u,mt('MULTIPLY',h,.75))
    sm=N('Mapping'); k(tc.outputs['Object'],sm.inputs[0]); sm.inputs['Scale'].default_value=(1,1,.22)
    jt=N('Mapping'); k(mx.outputs[0],jt.inputs[0]); mx.inputs[0].default_value=.05; jt.inputs['Scale'].default_value=(JT,JT,JT); im=N('TexImage',projection='BOX',projection_blend=.25); im.image=bpy.data.images.load(TX+'/t_'+('b' if marb<.45 else 'a')+'.png'); k(jt.outputs[0],im.inputs[0])
    wr=N('MixRGB',blend_type='MULTIPLY'); wr.inputs[0].default_value=1; k(im.outputs[0],wr.inputs[1]); wr.inputs[2].default_value=(.5*gelap,.25*gelap,.25*gelap,1); f=mt('MULTIPLY',f,0)
    if lemak:
        ax,had,lb=lemak; sp=N('SeparateXYZ'); k(tc.outputs['Object'],sp.inputs[0]); g=N('TexNoise'); g.inputs['Scale'].default_value=2.4; k(tc.outputs['Object'],g.inputs['Vector']); q=mt('ADD',sp.outputs[ax],0); s=N('Math',operation='MULTIPLY_ADD'); k(g.outputs['Fac'],s.inputs[0]); s.inputs[1].default_value=lb*3; k(sp.outputs[ax],s.inputs[2]); r=N('MapRange'); k(s.outputs[0],r.inputs['Value']); r.inputs['From Min'].default_value=had+lb*1.5; r.inputs['From Max'].default_value=had+lb*1.5+.035; f=mt('MAXIMUM',f,r.outputs[0])
    W=N('MixRGB'); k(f,W.inputs[0]); k(wr.outputs[0],W.inputs[1]); lz=N('ValToRGB'); z9=N('TexNoise'); z9.inputs['Scale'].default_value=5; z9.inputs['Detail'].default_value=9; z9.inputs['Distortion'].default_value=1.2; k(tc.outputs['Object'],z9.inputs['Vector']); k(z9.outputs['Fac'],lz.inputs[0]); lz.color_ramp.elements[0].position=.36; lz.color_ramp.elements[0].color=(.56,.16,.12,1); lz.color_ramp.elements[1].position=.5; lz.color_ramp.elements[1].color=(.66,.42,.3,1); k(lz.outputs[0],W.inputs[2]); k(W.outputs[0],B.inputs['Base Color'])
    B.inputs['Roughness'].default_value=.36; B.inputs['Subsurface Weight'].default_value=.22; B.inputs['Subsurface Radius'].default_value=(.12,.03,.02); B.inputs['Coat Weight'].default_value=.1; B.inputs['Coat Roughness'].default_value=.18
    bm=N('Bump'); bm.inputs['Strength'].default_value=.28; bm.inputs['Distance'].default_value=.03; bb=N('TexNoise'); bb.inputs['Scale'].default_value=26; bb.inputs['Detail'].default_value=7; k(sm.outputs[0],bb.inputs['Vector']); k(bb.outputs['Fac'],bm.inputs['Height']); k(bm.outputs[0],B.inputs['Normal']); return m
def tulang():
    m=bpy.data.materials.new('t'); m.use_nodes=True; B=m.node_tree.nodes['Principled BSDF']; n=m.node_tree.nodes; z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=9; z.inputs['Detail'].default_value=8; r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(.5,.16,.11,1); r.color_ramp.elements[1].position=.6; r.color_ramp.elements[1].color=(.62,.4,.28,1); m.node_tree.links.new(z.outputs['Fac'],r.inputs[0]); m.node_tree.links.new(r.outputs[0],B.inputs['Base Color']); B.inputs['Roughness'].default_value=.45; B.inputs['Subsurface Weight'].default_value=.15; return m
def blok(sz,p,rot,m,bulat=.12,riak=.1,skr=1.6,sub=6):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(scale=True,location=False,rotation=False)
    b=o.modifiers.new('b','BEVEL'); b.width=min(sz)*bulat; b.segments=3; r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=max(sz)/110
    for s,k in((skr,riak),(skr*.3,riak*.32)):
        t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=s*.5; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=k; d.texture_coords='GLOBAL'
    o.data.materials.append(m); o.location=p; o.rotation_euler=rot; bpy.ops.object.shade_smooth(); return o
def jatuh(B,f=70):
    """jatuhkan blok dengan fizik supaya timbunan nampak semula jadi"""
    s=bpy.context.scene; bpy.ops.rigidbody.world_add(); bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,0)); pl=bpy.context.object; bpy.ops.rigidbody.object_add(type='PASSIVE'); pl.rigid_body.friction=1
    for o in B: bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.rigidbody.object_add(); o.rigid_body.collision_shape='CONVEX_HULL'; o.rigid_body.friction=.95; o.rigid_body.mass=1; o.rigid_body.angular_damping=.6
    s.rigidbody_world.point_cache.frame_end=f+5
    for i in range(1,f+1): s.frame_set(i)
    for o in B: M=o.matrix_world.copy(); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.rigidbody.object_remove(); o.matrix_world=M
    bpy.data.objects.remove(pl)
def kiub(c,z=.66,b=3):
    random.seed(b); M=[daging(f'd{i}',(1,1,1),.4 if i%2 else .6,None,random.uniform(.85,1.1),1.5,i) for i in range(4)]; P=[(0,0,0)]+[(math.cos(i*1.047+.3)*.84,math.sin(i*1.047+.3)*.84,0) for i in range(6)]+[(-.36,-.22,1),(.42,-.3,1),(.03,.42,1),(.02,-.02,2)]
    for i,(x,y,l) in enumerate(P): blok([z*random.uniform(.9,1.1) for _ in 'xyz'],(x,y,.33+l*.6),[random.uniform(-.12,.12),random.uniform(-.12,.12),random.uniform(0,3)],M[i%4],.1,.09,.9)
    kam(c,(0,-6.2,4.1),(0,0,.66),84)
def hirisan(c):
    random.seed(5); M=[daging(f'h{i}',(1,1,1),.8,(1,.5,.05),1.05,1.15,i) for i in range(3)]
    for i in range(7): blok((1.25,1.5,.11),(-1.35+i*.43,.05*math.sin(i),.3),(0,-.62-.03*(i%2),random.uniform(-.07,.07)),M[i%3],.3,.12,1.1)
    kam(c,(-.5,-5.2,5),(0,0,.25),62)
def jalur(c):
    random.seed(9); M=[daging(f'j{i}',(1,1,1),.4 if i%2 else .6,None,random.uniform(.85,1.1),1.4,i) for i in range(4)]
    for i in range(34): l=i//12; a=i*2.4; r=(1.05-.3*l)*math.sqrt((i%12)/12); blok((random.uniform(1,1.4),.3,.24),(math.cos(a)*r,math.sin(a)*r*.8,.14+l*.24+random.uniform(0,.1)),(random.uniform(-.3,.3),random.uniform(-.14,.14),random.uniform(0,3.1)),M[i%4],.25,.12,.8)
    kam(c,(0,-6.2,4.4),(0,0,.3),72)
def rusuk(c):
    m=[daging(f'r{i}',(1,1,.45),.75,None,1,1.1,i) for i in range(4)]; t=tulang()
    for i in range(4):
        x=-1.35+i*.9; blok((.74,1.9,.72),(x,0,.72),(0,random.uniform(-.03,.03),0),m[i],.14,.1,1.2); blok((.46,2.06,.3),(x,0,.24),(0,0,0),t,.45,.05,.8)
    kam(c,(-2.6,-5.4,3.9),(0,0,.45),60)
def brisket(c): blok((3.1,1.75,.85),(0,0,.45),(0,0,-.35),daging('b',(1,.5,1),.35,(2,.12,.1),.95,.9,2),.25,.24,1.7); kam(c,(0,-6.2,3.9),(0,0,.4),62)
def sirloin(c): blok((2.5,1.5,.5),(0,0,.25),(0,0,-.2),daging('s',(1,1,1),.62,(1,.5,.06),1,1,7),.35,.3,1.6); kam(c,(0,-4.4,5),(0,0,.2),66)
def ekor(c):
    random.seed(4); t=tulang()
    for i,(x,y,r) in enumerate(((-.95,-.25,.78),(.6,-.55,.68),(.15,.75,.72),(1.5,.4,.55),(-1.35,1,.5))):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=.62); o=bpy.context.object; q=o.modifiers.new('b','BEVEL'); q.width=.08; q.segments=3; R=o.modifiers.new('r','REMESH'); R.mode='VOXEL'; R.voxel_size=.02
        for s,k in((.8,.16),(.25,.05)): T=bpy.data.textures.new('n','CLOUDS'); T.noise_scale=s; d=o.modifiers.new('d','DISPLACE'); d.texture=T; d.strength=k; d.texture_coords='GLOBAL'
        o.location=(x,y,.32); o.rotation_euler=(random.uniform(-.08,.08),random.uniform(-.08,.08),i); o.data.materials.append(daging(f'e{i}',(1,1,1),.8,None,.9,1.5,i)); bpy.ops.object.shade_smooth(); blok((r*.8,r*.62,.3),(x,y,.53),(0,0,i),t,.4,.06,.5)
    kam(c,(0,-5.2,5),(0,.15,.2),60)
def papan():
    def bahan(c,r,bp=.4,sk=3,c2=None):
        m=bpy.data.materials.new('p'); m.use_nodes=True; n=m.node_tree.nodes; k=m.node_tree.links.new; B=n['Principled BSDF']; z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sk; z.inputs['Detail'].default_value=12; q=n.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].color=(*c,1); q.color_ramp.elements[1].color=(*(c2 or [x*2.4 for x in c]),1); k(z.outputs['Fac'],q.inputs[0]); k(q.outputs[0],B.inputs['Base Color']); B.inputs['Roughness'].default_value=r; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bp; b.inputs['Distance'].default_value=.06; k(z.outputs['Fac'],b.inputs['Height']); k(b.outputs[0],B.inputs['Normal']); return m
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-.22)); bpy.context.object.data.materials.append(bahan((.006,.004,.004),.7)); blok((5.4,3.5,.2),(0,0,-.13),(0,0,.05),bahan((.012,.012,.013),.5,.8,2.2),.2,.07,1.4)
    random.seed(7); g=bahan((.75,.73,.7),.3,0,3,(.95,.93,.9)); l=bahan((.02,.014,.01),.5,1,20); h=bahan((.03,.07,.02),.5,.1,9,(.07,.15,.045))
    for i in range(130):
        a=random.gauss(.15,.6); r=random.uniform(1.5,2.5); x,y=math.cos(a-.9)*r*1.0,math.sin(a-.9)*r*.72; lada=i%9==0; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if lada else 1,radius=.045 if lada else random.uniform(.012,.03),location=(x,y,0)); bpy.context.object.data.materials.append(l if lada else g)
    for (ox,oy,ro) in((1.35,-1.05,.5),(1.5,-.8,.95)):
        for j in range(46):
            t=j/46*1.15; w=.1*math.sin(t*3); px,py=ox+math.cos(ro)*t-math.sin(ro)*w,oy+math.sin(ro)*t+math.cos(ro)*w
            for sg in(-1,1): bpy.ops.mesh.primitive_cone_add(vertices=5,radius1=.016,radius2=.004,depth=random.uniform(.17,.26),location=(px,py,.09+random.uniform(0,.07))); o=bpy.context.object; o.rotation_euler=(random.uniform(1.1,1.5),0,ro+sg*random.uniform(.5,1)+ (0 if sg>0 else 3.14)-1.57); o.data.materials.append(h)
for n in L:
    s,c=mula(); random.seed(1); gl=n.startswith('g_'); n_=n; n=n[2:] if gl else n; globals()[n](c)
    if gl:
        papan(); s.render.film_transparent=False; s.render.resolution_x=int(1500*SK); s.render.resolution_y=int(1100*SK); c.data.lens*=.72; s.world.node_tree.nodes['Background'].inputs[1].default_value=.05; s.view_settings.exposure=.1
        for o in s.objects:
            if o.type=='LIGHT': o.data.energy*=.9
    n=n_; s.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True); print('RENDER',n,flush=True)
