# Imej templat: perabot. Guna: python3 t_perabot.py <senarai,imej> <sampel> <folder hasil> [skala]. Perlu bpy 5.x, sama.py dalam folder sama dan fon /tmp/ys.ttf (Young Serif).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sama import *
SP=int(sys.argv[2]); OUT=sys.argv[3]; SK=float(sys.argv[4]) if len(sys.argv)>4 else 1
def kain(n,c,kasar=.95,sk=260,k=.12):
    m=mat(n,c,kasar); N=m.node_tree.nodes; L=m.node_tree.links; b=next(q for q in N if q.type=='BSDF_PRINCIPLED'); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sk; t.inputs['Detail'].default_value=3; u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=k; g=N.new('ShaderNodeTexCoord'); L.new(g.outputs['Object'],t.inputs['Vector']); L.new(t.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    try: b.inputs['Sheen Weight'].default_value=.35
    except KeyError: pass
    return m
def kayu(n,c1,c2,r=.45,s=(1,14,14)):
    m=mat(n,c1,r,coat=.12); N=m.node_tree.nodes; L=m.node_tree.links; b=next(q for q in N if q.type=='BSDF_PRINCIPLED'); g=N.new('ShaderNodeTexCoord'); p=N.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=s; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.2; t.inputs['Detail'].default_value=6; r_=N.new('ShaderNodeValToRGB'); r_.color_ramp.elements[0].position=.35; r_.color_ramp.elements[1].position=.68; r_.color_ramp.elements[0].color=(*lin(c1),1); r_.color_ramp.elements[1].color=(*lin(c2),1)
    L.new(g.outputs['Object'],p.inputs[0]); L.new(p.outputs[0],t.inputs['Vector']); L.new(t.outputs[0],r_.inputs[0]); L.new(r_.outputs[0],b.inputs['Base Color']); return m
def batu(n,c1,c2):
    m=kayu(n,c1,c2,.5,(1.5,1.5,9)); return m
def kusyen(l,s,m,rot=(0,0,0),g=.12,k=1):
    """kusyen: kotak dibulatkan, menggelembung di tengah, kedut halus"""
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    q=o.modifiers.new('b','BEVEL'); q.width=min(g,min(s)*.46); q.segments=5; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=3; q.subdivision_type='SIMPLE' if 0 else 'CATMULL_CLARK'; bpy.ops.object.modifier_apply(modifier='b'); bpy.ops.object.modifier_apply(modifier='s')
    t=min(range(3),key=lambda i:s[i]); a,b=[i for i in range(3) if i!=t]
    for v in o.data.vertices:
        u,w=v.co[a]/(s[a]/2),v.co[b]/(s[b]/2); f=max(0,1-u*u)*max(0,1-w*w); v.co[t]*=1+.28*k*f; n=noise.noise(v.co*3.1+Vector(l)); v.co+=v.normal*n*.012*k
    return fin(o,m,smooth=True)
def tiang(a,b,r1,r2,m):
    a,b=Vector(a),Vector(b); d=b-a; o=cyl((a+b)/2,r1,d.length,m,r2=r2,v=28); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
C=dict(hijau='#3f5a43',krem='#e3d8c4',karat='#b0532c',biru='#2f4a66')
def sofa(c='hijau',x=0,y=0,rz=0):
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); k=kain('k'+c,C[c]); w=kayu('w','#5b3a22','#8a5c36'); o=[]
    o.append(kusyen((0,0,.3),(2.3,.92,.2),k,g=.07,k=.15)); 
    for s in(-1,1): o.append(kusyen((s*1.14,0,.42),(.2,.94,.46),k,g=.09,k=.3)); o.append(kusyen((s*.52,-.05,.47),(1.03,.8,.2),k,g=.08,k=.55)); o.append(kusyen((s*.52,.33,.72),(1.0,.2,.5),k,rot=(-.2,0,0),g=.09,k=.9))
    o.append(kusyen((0,.42,.52),(2.3,.16,.5),k,g=.07,k=.1)); o.append(kusyen((.86,.12,.72),(.42,.14,.42),kain('bantal','#d8b98a' if c!='krem' else '#a8562f'),rot=(-.32,.12,.25),g=.08,k=1.5)); 
    for sx in(-1,1):
        for sy in(-1,1): o.append(tiang((sx*1.02,sy*.34,.22),(sx*1.08,sy*.38,0),.032,.02,w))
    for q in o: q.parent=P
    P.location=(x,y,0); P.rotation_euler=(0,0,rz); return P
def kerusi(c='karat',x=0,y=0,rz=0):
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); k=kain('kk'+c,C[c]); w=kayu('w2','#5b3a22','#8a5c36',s=(9,9,1)); o=[]
    o.append(kusyen((0,-.02,.42),(.62,.62,.15),k,rot=(.09,0,0),g=.07,k=.7)); o.append(kusyen((0,.33,.76),(.62,.14,.66),k,rot=(-.3,0,0),g=.07,k=.8))
    for s in(-1,1): o+= [tiang((s*.38,-.34,0),(s*.38,-.3,.6),.018,.026,w),tiang((s*.38,.48,0),(s*.38,.28,.58),.018,.026,w),tiang((s*.38,.28,.4),(s*.36,.52,1.02),.024,.017,w),box((s*.38,-.02,.6),(.07,.72,.032),w,bev=.014),tiang((s*.38,-.33,.33),(s*.38,.36,.36),.018,.018,w)]
    o+=[box((0,-.32,.34),(.76,.035,.05),w,bev=.01),box((0,.5,.96),(.74,.03,.05),w,rot=(-.3,0,0),bev=.01)]
    for q in o: q.parent=P
    P.location=(x,y,0); P.rotation_euler=(0,0,rz); return P
def makan(x=0,y=0,rz=0):
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); w=kayu('w3','#2a1c14','#4a3222',s=(9,9,1)); a=kain('anyam','#d9bf92',.9,60,.5); o=[box((0,0,.46),(.46,.44,.035),w,bev=.012),box((0,0,.482),(.38,.36,.02),a,bev=.006)]
    for s in(-1,1): o+=[tiang((s*.2,-.19,.46),(s*.22,-.21,0),.02,.013,w),tiang((s*.19,.2,.46),(s*.21,.25,0),.02,.013,w),tiang((s*.19,.2,.46),(s*.18,.27,.86),.017,.013,w)]
    for i in range(9): t=(i-4)/4; o.append(tiang((t*.18,.268-.05*(1-t*t)*0+.03*(1-t*t),.84),((i-3)/4*.18 if i<8 else .18,.268+.03*(1-((i-3)/4)**2 if i<8 else 0),.84),.017,.017,w))
    o.append(box((0,.255,.7),(.33,.012,.2),a,rot=(-.12,0,0),bev=.004))
    for q in o: q.parent=P
    P.location=(x,y,0); P.rotation_euler=(0,0,rz); return P
def mejakopi(x=0,y=0):
    t=batu('trav','#d9cbb3','#efe6d4'); cyl((x,y,.36),.5,.07,t,v=96,bev=.02); cyl((x-.12,y,.17),.15,.32,t,v=64,bev=.02); cyl((x+.2,y+.12,.17),.1,.32,t,v=64,bev=.02); cyl((x+.12,y-.2,.17),.08,.32,t,v=64,bev=.02)
def mejamakan(x=0,y=0):
    w=kayu('w4','#4a2f1c','#7a5233'); box((x,y,.74),(2.1,.96,.045),w,bev=.02)
    for s in(-1,1): box((x+s*.72,y,.36),(.07,.62,.72),w,bev=.025); box((x+s*.72,y,.02),(.09,.76,.04),w,bev=.015)
    box((x,y,.3),(1.4,.05,.08),w,bev=.012)
def lampul(x=0,y=0,nyala=1,s=1):
    b=mat('loyang','#c79a52',.24,1); cyl((x,y,.015),.17,.03,b,v=64,bev=.008); cyl((x,y,.78),.011,1.52,b,v=20); 
    K=[(x+s*.34*(1-math.cos(t)),y,1.53+.13*math.sin(t)) for t in[i*math.pi/14 for i in range(15)]]
    for a,c in zip(K,K[1:]): tiang(a,c,.011,.011,b)
    X=x+s*.68; putar([(.03,.0),(.06,-.02),(.2,-.2),(.21,-.23),(.195,-.22),(.05,-.03)],mat('teduh','#f1e6d0',.7),(X,y,1.5)); bola((X,y,1.37),.055,mat('mentol','#ffd9a0',.5,e=16*nyala),4,smooth=True)
    if nyala: lampu((X,y,1.33),26*nyala,.12,(1,.74,.46),jenis='POINT')
def rak(x=0,y=0):
    w=kayu('w5','#6b4527','#9a6b42',s=(2,12,12)); b=mat('loyang2','#c79a52',.24,1)
    for i in range(5): box((x,y,.12+i*.42),(1.2,.34,.032),w,bev=.006)
    for sx in(-1,1):
        for sy in(-1,1): cyl((x+sx*.57,y+sy*.14,.95),.012,1.9,b,v=16)
    R=random.Random(4); wn=['#8c3b24','#e4d5b7','#2f4a3a','#c79a52','#20303d','#b9a68a']
    for i,(a,b_) in enumerate(((-.5,.0),(.1,.5),(-.52,-.2),(0,.3))):
        X=a
        while X<b_: h=R.uniform(.2,.3); t=R.uniform(.022,.045); box((x+X,y,.137+i*.42+h/2),(t,.2,h),mat('b',R.choice(wn),.7),bev=.003); X+=t+.003
    k=mat('tembikar','#d8cdb8',.8); k2=mat('tembikar2','#a4502c',.75)
    putar([(0,0),(.07,0),(.11,.08),(.1,.16),(.045,.22),(.05,.26),(.04,.26),(.03,.21)],k,(x+.36,y,.137)); putar([(0,0),(.09,0),(.13,.06),(.12,.1),(.1,.1),(.08,.02)],k2,(x-.33,y,.557)); bola((x+.35,y,1.09),.1,k2,4,(1,1,.9),smooth=True); putar([(0,0),(.05,0),(.08,.12),(.03,.22),(.03,.3),(.02,.3)],k,(x-.4,y,1.397)); putar([(0,0),(.06,0),(.09,.07),(.05,.13),(.04,.13)],k2,(x+.05,y,1.817)); putar([(0,0),(.08,0),(.1,.1),(.05,.2),(.04,.2)],k,(x+.35,y,1.817))
def pokok(x=0,y=0,h=1.0):
    putar([(0,0),(.16,0),(.22,.3),(.2,.32),(.19,.28)],mat('pasu','#b9a68a',.85),(x,y,0)); cyl((x,y,.28),.185,.02,mat('tanah','#2a1d14',.95)); m=mat('daun','#2f5a38',.42,coat=.25); R=random.Random(2)
    for i in range(15):
        a=i*2.4; l=R.uniform(.5,.85)*h; e=R.uniform(.5,1.25); V=[];Fc=[];N=12
        for j in range(N+1): t=j/N; w=.085*math.sin(math.pi*min(1,t*1.03))**.6 if 0<t<1 else 0; r=l*t; z=.3+l*1.15*t*math.sin(e)-.5*l*t*t*math.cos(e); q=r*math.cos(e*.8); V+=[(q*math.cos(a)-w*math.sin(a),q*math.sin(a)+w*math.cos(a),z+.02*h),(q*math.cos(a),q*math.sin(a),z),(q*math.cos(a)+w*math.sin(a),q*math.sin(a)-w*math.cos(a),z+.02*h)]
        for j in range(N): u=j*3; Fc+=[(u,u+1,u+4,u+3),(u+1,u+2,u+5,u+4)]
        me=bpy.data.meshes.new('d'); me.from_pydata(V,[],Fc); o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); o.location=(x,y,0); fin(o,m,smooth=True,sub=1)
def permaidani(x=0,y=0,l=2.8,p=2.0,c='#e6dac3'): box((x,y,.012),(l,p,.024),kain('perm',c,1,90,.6),bev=.01); [box((x,y+i*.3,.026),(l*.9,.018,.004),kain('garis','#a8562f',1),bev=0) for i in(-2,-1,1,2)]
def katil(x=0,y=0,rz=0):
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); w=kayu('w6','#4a2f1c','#7a5233'); l=kain('linen','#efe7d8'); s=kain('selimut','#7d8f78'); o=[box((0,0,.2),(1.9,2.12,.14),w,bev=.03),box((0,1.06,.62),(2.0,.07,.95),w,bev=.03),kusyen((0,-.02,.38),(1.76,2.0,.24),l,g=.1,k=.15),kusyen((0,-.38,.47),(1.9,1.32,.15),s,g=.06,k=.3)]
    for i in(-1,1): o.append(kusyen((i*.43,.72,.6),(.72,.44,.17),l,rot=(.35,0,i*.05),g=.08,k=1)); o.append(kusyen((i*.36,.5,.62),(.48,.32,.13),kain('b2','#b0532c' if i<0 else '#d8b98a'),rot=(.5,0,i*-.08),g=.07,k=1))
    for sx in(-1,1):
        for sy in(-1,1): o.append(box((sx*.85,sy*.95,.07),(.08,.08,.14),w,bev=.012))
    for q in o: q.parent=P
    P.location=(x,y,0); P.rotation_euler=(0,0,rz); return P
def cyc(c):
    m=mat('cyc',c,.85); V=[(-20,-14,0),(20,-14,0),(-20,2.6,0),(20,2.6,0)]; N=20
    for i in range(1,N+1): a=i/N*math.pi/2; V+=[(x,2.6+2*math.sin(a),2-2*math.cos(a)) for x in(-20,20)]
    V+=[(-20,4.6,14),(20,4.6,14)]; d=bpy.data.meshes.new('l'); d.from_pydata(V,[],[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(V)//2-1)]); o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); fin(o,m,smooth=True)
def studio(): dunia('#e8eef5',.55); lampu((-3.4,-2.6,4.2),300,1.8,(1,.95,.88),(0,0,.4)); lampu((3.6,-2,2.6),80,2.4,(.9,.95,1),(0,0,.4)); lampu((0,3,4),70,2,ke=(0,0,.4))
def bilik(din,lant,tingkap=True):
    box((0,2.4,2),(16,.1,4),mat('din',din,.92),bev=0); f=kayu('lantai',*lant,.42,(1,9,9)); 
    for i in range(24): box((0,-4.2+i*.28,-.02),(16,.274,.04),f,bev=.003)
    box((0,2.33,.07),(16,.03,.14),mat('kaki','#f2ece0',.7),bev=.005)
B=dict(
 sofa=lambda c:(sofa(c),(0,-5.6,1.7),(0,0,.42),70),kerusi=lambda c:(kerusi(c,rz=.55),(0,-4.2,1.5),(0,0,.5),100),makan=lambda c:(makan(rz=.6),(0,-4,1.35),(0,0,.43),118),mejakopi=lambda c:(mejakopi(),(0,-4,1.7),(0,0,.2),104),mejamakan=lambda c:(mejamakan(),(1.8,-5,1.9),(0,0,.4),82),lampu=lambda c:(lampul(-.3,0),(0,-6,1.3),(0,0,.83),108),rak=lambda c:(rak(),(1.2,-6.4,1.5),(0,0,.97),98),pokok=lambda c:(pokok(),(0,-4.8,1.3),(0,0,.5),104),katil=lambda c:(katil(rz=.35),(0,-7.2,2.5),(0,0,.45),88))
for t in sys.argv[1].split(','):
    baru(4); n,_,c=t.partition('-')
    if n.startswith('x'):   # keratan telus untuk perancang bilik (pandangan depan)
        r=B[n[1:]](c or 'hijau'); [setattr(o,'rotation_euler',(0,0,0)) for o in bpy.data.objects if o.type=='EMPTY']; studio(); W0,H0,wd,zt={'sofa':(1200,520,2.6,1.13),'kerusi':(560,760,1.0,1.36),'makan':(400,640,.62,.99),'mejakopi':(640,300,1.16,.54),'mejamakan':(1200,460,2.3,.88),'lampu':(640,1000,1.25,1.95),'rak':(700,1140,1.32,2.15),'pokok':(640,800,1.5,1.87),'katil':(1200,680,2.3,1.3)}[n[1:]]
        d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=max(wd,wd*H0/W0); o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); h=wd*H0/W0; o.rotation_euler=(math.pi/2-.12,0,0); o.location=(.12 if n=='xlampu' else 0,-8,h/2+.96-.05); bpy.context.scene.camera=o
        for q in bpy.data.objects:
            if q.type=='LIGHT': q.visible_camera=False
        render(f'{OUT}/{t}.png',int(W0*SK),int(h/wd*W0*SK),SP,telus=True,look='AgX - Medium High Contrast'); continue
    if n in B:
        cyc({'sofa':'#d9cfbd','kerusi':'#cbd2c4','makan':'#dcc3ab','mejakopi':'#c9c2b4','mejamakan':'#d6cfc4','lampu':'#8f7a66','rak':'#cfc4b0','pokok':'#dcd4c4','katil':'#cdd0c6'}[n]); r=B[n](c or 'hijau'); studio(); kamera(r[1],r[2],r[3],dof=(Vector(r[1])-Vector(r[2])).length,fs=4); W0,H0=1100,1100
    elif n=='ruang':
        bilik('#c9b79c',('#8a5f3c','#b98a5c')); permaidani(.1,.1,3.3,2.2); sofa('hijau',-.1,1.05); kerusi('karat',1.95,-.15,-1.05); mejakopi(.0,-.25); lampul(-1.75,1.35,1); rak(2.35,1.95); pokok(-2.6,1.5,1.35); box((-.1,2.33,1.72),(1.1,.03,.8),kayu('bg','#5b3a22','#8a5c36'),bev=.008); box((-.1,2.31,1.72),(1.02,.02,.72),mat('kanvas','#efe3cb',.9),bev=0); cyl((-.28,2.296,1.72),.22,.01,mat('m1','#b0532c',.9),rot=(math.pi/2,0,0),v=64); cyl((.12,2.294,1.62),.16,.01,mat('m2','#3f5a43',.9),rot=(math.pi/2,0,0),v=64)
        dunia('#bfd0e0',.4); lampu((-4.4,-1.6,3.4),420,1.4,(1,.86,.66),(0,.6,.4)); lampu((3,-4,3),70,3,(.85,.92,1),(0,.5,.5)); kamera((.5,-5.4,1.55),(.1,.6,.78),34,dof=6.2,fs=3.5); W0,H0=1800,1100
    elif n=='tidur':
        bilik('#8d9a86',('#6b4a30','#96683f')); permaidani(0,-.3,3.4,2.4,'#ddd2be'); katil(0,1.15); lampul(-1.62,1.6,1.1); pokok(1.95,1.6,1.2); box((1.32,1.75,.26),(.5,.42,.5),kayu('n','#4a2f1c','#7a5233'),bev=.02); putar([(0,0),(.05,0),(.08,.1),(.03,.2),(.025,.2)],mat('p','#efe3cb',.7),(1.3,1.7,.51)); makan(2.2,-.3,-1.0)
        dunia('#b8c8dc',.35); lampu((4.4,-1.2,3),330,1.3,(1,.84,.64),(0,.8,.4)); lampu((-3,-4,3),60,3,(.8,.88,1),(0,.6,.5)); kamera((-.9,-4.7,1.7),(.1,.9,.62),34,dof=5.6,fs=3.5); W0,H0=1800,1100
    elif n=='jamuan':
        bilik('#b98a6a',('#7a5233','#a87848')); mejamakan(0,.4); makan(-.55,-.35,math.pi+.1); makan(.5,-.4,math.pi-.15); makan(-.55,1.15,.05); makan(.55,1.15,-.05); rak(2.1,1.95); pokok(-2.4,1.5,1.3); b=mat('loyang3','#c79a52',.24,1); cyl((0,.4,2.6),.008,.9,b,v=10); putar([(.03,.0),(.3,-.2),(.31,-.22),(.28,-.2),(.02,-.02)],b,(0,.4,2.16)); bola((0,.4,1.99),.06,mat('mt','#ffd9a0',.5,e=14),4,smooth=True); lampu((0,.4,1.92),40,.15,(1,.76,.5),jenis='POINT'); putar([(0,0),(.12,0),(.2,.08),(.19,.09),(.1,.02)],mat('mk','#efe3cb',.6),(.1,.4,.765)); [bola((.1+.07*math.cos(i*1.6),.4+.07*math.sin(i*1.6),.84),.05,mat('ol','#d9812a',.5),3,smooth=True) for i in range(4)]
        dunia('#c0cfe0',.35); lampu((-4.2,-1.8,3.2),330,1.4,(1,.86,.68),(0,.4,.6)); lampu((3,-4,3),60,3,(.85,.92,1),(0,.5,.5)); kamera((1.0,-5.0,1.75),(0,.6,.8),35,dof=5.6,fs=3.5); W0,H0=1800,1100
    for q in bpy.data.objects:
        if q.type=='LIGHT': q.visible_camera=False
    render(f'{OUT}/{t}.png',int(W0*SK),int(H0*SK),SP,look='AgX - Medium High Contrast')
