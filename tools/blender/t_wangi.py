import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sama import *
W,H,SP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); OUT=sys.argv[5]
F=None
def teks(t,l,s,m,rot=(math.pi/2,0,0),ex=.004):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=s; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; c.font=F; c.space_character=1.12
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=rot; c.materials.append(m); return o
def rkotak(l,s,m,r,seg=8,**k): return box(l,s,m,bev=r,seg=seg,smooth=True,**k)
def botol(l,nama,cecair,tutup,rz=0,paras=.74):
    g=mat('kaca','#ffffff',.0,t=1,ior=1.47); q=mat('cecair',cecair,.0,t=1,ior=1.34); t=mat('tutup',**tutup); em=mat('emas','#d9b166',.22,1); lb=mat('label','#f4efe4',.7)
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); o=[]
    o.append(rkotak((0,0,.62),(1.0,.52,1.24),g,.09)); o.append(rkotak((0,0,.12+1.0*paras/2),(.8,.34,1.0*paras),q,.05))
    o.append(cyl((0,0,1.27),.17,.08,em,bev=.012)); o.append(cyl((0,0,1.56),.25,.5,t,bev=.03,v=72)); o.append(cyl((0,0,1.32),.255,.03,em,v=72,bev=.006))
    o.append(box((0,-.264,.58),(.52,.006,.4),lb,bev=.002)); tn=mat('tinta','#1b1714',.6)
    o.append(teks(nama,(0,-.27,.63),.105 if len(nama)<9 else .082,tn)); o.append(teks('SENJAKALA',(0,-.27,.49),.036,tn))
    for x in o: x.parent=P
    P.location=l; P.rotation_euler=(0,0,rz); return P
def latar(c,c2=None,r=.9):
    m=mat('latar',c,r); me=[]; 
    p=[(-14,-9,0)]; N=24; V=[(x,-9,0) for x in(-14,14)]+[(x,2.2,0) for x in(-14,14)]
    for i in range(1,N+1): a=i/N*math.pi/2; V+=[(x,2.2+2*math.sin(a),2-2*math.cos(a)) for x in(-14,14)]
    V+=[(x,4.2,14) for x in(-14,14)]; F_=[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(V)//2-1)]
    d=bpy.data.meshes.new('l'); d.from_pydata(V,[],F_); o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); return fin(o,m,smooth=True)
def kasar(o,k=.05,sk=1.5,sd=0):
    for v in o.data.vertices:
        n=noise.noise(v.co*sk+Vector((sd,sd*2,0)))+.5*noise.noise(v.co*sk*2.7+Vector((sd,0,3))); v.co+=v.normal*n*k
def daun(l,p,lb,rot,m,lengkung=.5):
    N=18; V=[];Fc=[]
    for i in range(N+1):
        t=i/N; w=lb*(math.sin(math.pi*min(1,t*1.02+.0))**.55 if 0<t<1 else .0)*(1-t*.35); z=t*p; y=-lengkung*t*t*p
        V+=[(-w,y+.12*w,z),(0,y,z),(w,y+.12*w,z)]
    for i in range(N): a=i*3; Fc+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    d=bpy.data.meshes.new('d'); d.from_pydata(V,[],Fc); o=bpy.data.objects.new('d',d); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=rot; fin(o,m,smooth=True,sub=1); return o
def titis(n,muka=-.262):
    g=mat('air','#ffffff',0,t=1,ior=1.33)
    for i in range(n):
        x,z=random.uniform(-.44,.44),random.uniform(.12,1.16)
        if abs(x)<.28 and .36<z<.8: continue
        r=random.choice([.008,.011,.014,.02,.028]); bola((x,muka,z),r,g,2,(1,.55,1.15),smooth=True)
def bunga(l,s,m,k,rot):
    P=bpy.data.objects.new('b',None); bpy.context.collection.objects.link(P)
    for i in range(6):
        a=i*math.pi/3; o=bola((math.cos(a)*.6*s,math.sin(a)*.6*s,.1*s),s*.5,m,2,(1,.55,.16),smooth=True); o.rotation_euler=(0,-.35,a); o.parent=P
    for i in range(5):
        a=i*2*math.pi/5+.3; o=bola((math.cos(a)*.26*s,math.sin(a)*.26*s,.24*s),s*.3,m,2,(1,.6,.2),smooth=True); o.rotation_euler=(0,-.7,a); o.parent=P
    o=bola((0,0,.24*s),s*.12,k,1,smooth=True); o.parent=P; P.location=l; P.rotation_euler=rot
JOB={}
def kerja(f): JOB[f.__name__]=f; return f
@kerja
def embun():
    latar('#9fb79a'); m=mat('daun','#2f6b3a',.38,coat=.3); m2=mat('daun2','#5b9148',.4,coat=.2); botol((0,0,0),'Embun','#cfe8b0',dict(c='#23402b',r=.35,coat=.4),.14); titis(150)
    for i in range(26): x=random.uniform(-2.4,2.4); daun((x,random.uniform(.55,1.9),-.1),random.uniform(1.8,3.4),random.uniform(.07,.13),(random.uniform(-.25,.1),random.uniform(-.35,.35)+x*.08,random.uniform(-.8,.8)),random.choice([m,m2]),random.uniform(.05,.35))
    for x,y,r in((-1.15,-.35,.9),(1.2,-.5,-1)): daun((x,y,.03),1.7,.12,(1.45,0,r),m,.1)
    lampu((-3.5,-2.5,4),420,1.6,(1,.97,.86)); lampu((3.5,-1,2),70,3,(.8,.95,1)); lampu((0,3.4,3),120,2)
@kerja
def pasar():
    latar('#e9b48a'); botol((0,0,0),'Pasar Pagi','#ffd87a',dict(c='#d9572b',r=.4,coat=.5),-.16)
    k=mat('limau','#7da63a',.42,coat=.35); o_=mat('oren','#ee8a26',.45,coat=.3); isi=mat('isi','#f6d25a',.3,t=.25); put=mat('putih','#fbf3da',.6)
    for l,r,mm in(((-1.05,.35,.36),.36,o_),((-1.55,-.35,.27),.27,k),((1.12,.45,.4),.4,o_),((1.62,-.25,.25),.25,k),((.62,1.15,.27),.27,k),((-.75,1.0,.3),.3,k)):
        q=bola(l,r,mm,5,(1,1,.93),smooth=True); kasar(q,.012,14,r)
    for l,r,rot in(((1.0,-.62,.28),.28,(1.25,0,.35)),((-.86,-.62,.03),.25,(0,0,.2))):
        P=bpy.data.objects.new('p',None); bpy.context.collection.objects.link(P); a=[cyl((0,0,0),r,.05,o_,v=64,bev=.01),cyl((0,0,.004),r*.93,.05,put,v=64)]
        for i in range(10): t=i*math.pi/5; s=bola((math.cos(t)*r*.5,math.sin(t)*r*.5,.026),r*.36,isi,3,(1,.38,.08),smooth=True); s.rotation_euler=(0,0,t); a.append(s)
        for x in a: x.parent=P
        P.location=l; P.rotation_euler=rot
    m=mat('serai','#b9c77b',.5)
    for i in range(7): cyl((-1.9+i*.1,1.5+i*.05,1.2),.05,3,m,rot=(random.uniform(-.1,.1),random.uniform(-.2,.2),0),r2=.02,v=16)
    lampu((-4,-2.2,3.2),520,.8,(1,.86,.66)); lampu((3,-3,3),60,3); lampu((0,3.2,4),100,2,(1,.9,.8))
@kerja
def terik():
    latar('#e8cf9e'); bpy.ops.mesh.primitive_grid_add(size=9,x_subdivisions=260,y_subdivisions=260,location=(0,0,0)); o=bpy.context.object
    for v in o.data.vertices:
        x,y=v.co.x,v.co.y; v.co.z=.035*math.sin(9*(y+.35*math.sin(x*1.3)+.2*noise.noise(Vector((x,y,0)))))+.16*noise.noise(Vector((x*.6,y*.6,2)))+.10; d=math.hypot(x,y*1.3); v.co.z=v.co.z*min(1,max(.25,d-.25))
    fin(o,mat('pasir','#ecd3a0',.95),smooth=True); botol((0,0,.02),'Terik','#fff0c4',dict(c='#f3ead6',r=.75),.24)
    b=mat('kulit','#f7ece0',.35,coat=.4)
    for l,s in(((-1.05,-.45,.1),.2),((1.15,-.6,.1),.15)):
        N=[(0.02+.16*math.exp(-t*.9)*(1 if t<4 else .3),t*.12) for t in[i*.25 for i in range(17)]]
        for i in range(26): a=i*.55; r=s*(1-i/27); bola((l[0]+math.cos(a)*r*.35,l[1]-i*s*.05,l[2]+math.sin(a)*r*.35),r*.62,b,3,smooth=True)
    k=mat('kayu','#b48a5e',.8)
    for x,y,z,l_,r in((-1.6,.9,.14,2.2,.5),(1.75,.8,.1,1.6,-.7)): q=cyl((x,y,z),.09,l_,k,rot=(1.57,0,r),r2=.04,v=20); kasar(q,.03,3)
    lampu((5,-3,6),5.2,.012,(1,.9,.72),jenis='SUN'); dunia('#a9c4d8',.45)
@kerja
def hujan():
    latar('#4a5b68',r=.5); a=mat('airlantai','#22303a',.04,t=.35,ior=1.33); bpy.ops.mesh.primitive_grid_add(size=12,x_subdivisions=420,y_subdivisions=420,location=(0,-1,.03)); o=bpy.context.object
    C=[(-1.2,.55,.5),(1.35,.2,.42),(-.35,-1.2,.4),(1.0,-.9,.3),(0,1,.55),(-1.9,-.6,.3)]
    for v in o.data.vertices:
        z=0
        for cx,cy,s in C: d=math.hypot(v.co.x-cx,v.co.y-cy-0); z+=.022*math.sin(d*34)*math.exp(-abs(d-.0)*2.6)*s*1.6
        v.co.z=z
    fin(o,a,smooth=True); st=mat('batu','#39434a',.32,coat=.6)
    for l,s in(((0,.05,-.02),(.95,.7,.16)),((-1.35,.7,.02),(.5,.38,.24)),((1.5,.75,0),(.62,.45,.3)),((1.05,-.55,-.02),(.24,.2,.1))): q=bola(l,1,st,5,smooth=True); kasar(q,.09,1.4,l[0]); q.scale=s
    botol((0,0,.13),'Hujan','#9fc0cf',dict(c='#20282d',r=.3,coat=.8),-.12); titis(260); 
    for x in[o for o in bpy.data.objects if o.name.startswith('Icosphere') and o.data.materials and o.data.materials[0].name=='air']: x.location.z+=.13
    m=mat('pisang','#3f6e52',.3,coat=.7); daun((-2.2,1.6,0),4,.55,(-.1,.42,.3),m,.12); daun((2.5,1.9,0),4.2,.5,(-.05,-.42,-.4),m,.12)
    lampu((-3,1.8,4.5),420,1.4,(.82,.92,1)); lampu((3.4,-2.6,2.6),110,2,(1,.93,.85)); lampu((0,-4,1.2),26,3)
@kerja
def melur():
    latar('#b77a83'); botol((0,0,0),'Melur','#ffd9d0',dict(c='#f7f1ec',r=.32,coat=.6),.12); p=mat('kelopak','#fffaf0',.55); k=mat('teras','#e7d08a',.5); m=mat('daunm','#3c5a3c',.4,coat=.3)
    for i in range(46):
        x,y=random.uniform(-2.1,2.1),random.uniform(-.95,1.5)
        if abs(x)<.68 and -.45<y<.45: continue
        bunga((x,y,.05+random.uniform(0,.03)),random.uniform(.13,.21),p,k,(random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,6)))
    for i in range(12): x=random.choice([-1,1])*random.uniform(.8,2); daun((x,random.uniform(-.7,1.2),.04),random.uniform(.4,.7),.13,(1.5,0,random.uniform(0,6)),m,.08)
    for x,y,z,s in((-.3,-.18,1.86,.17),(.16,-.42,.07,.18)): bunga((x if z<1 else 0,y if z<1 else 0,z),s,p,k,(.2 if z<1 else 0,.1,1))
    lampu((3.6,-2,3),420,1.2,(1,.78,.66)); lampu((-3.5,-1.5,2.4),110,2.4,(.74,.7,1)); lampu((0,3.4,3),120,2,(1,.7,.75))
@kerja
def gaharu():
    latar('#2a1a13'); botol((0,0,.0),'Gaharu','#a4501c',dict(c='#17100c',r=.45,coat=.3),-.18); k=mat('gaharu','#3b2415',.8); k2=mat('gaharu2','#6d4425',.75)
    for l,s,r,mm in(((-1.15,.35,.3),(.55,.32,.32),(.1,.2,.4),k),((-1.35,.3,.78),(.42,.22,.2),(.2,-.25,-.3),k2),((1.2,.4,.34),(.5,.34,.36),(0,.1,-.5),k),((1.05,-.55,.12),(.3,.13,.11),(.1,0,.6),k2),((-.86,-.6,.1),(.22,.12,.09),(.2,.1,-.6),k),((1.35,.55,.92),(.3,.24,.22),(.3,.4,.2),k2),((-.1,1.3,.4),(1.2,.4,.4),(0,0,.1),k)):
        q=bola(l,1,mm,5,rot=None) if False else bola(l,1,mm,5)
        for v in q.data.vertices: n=noise.noise(Vector((v.co.x*1.2,v.co.y*5,v.co.z*5)))+.6*noise.noise(Vector((v.co.x*2.5,v.co.y*14,v.co.z*14))); v.co*=1+.32*n
        q.scale=s; q.rotation_euler=r
    b=mat('bara','#ff4a0c',.5,e=2.6)
    for i in range(16): bola((random.uniform(-1.3,-.75),random.uniform(-.4,-.1),random.uniform(.03,.07)),random.uniform(.012,.035),b,1)
    lampu((-3,-2.4,2.6),330,.9,(1,.7,.42)); lampu((3.2,1.6,3.2),420,1,(1,.8,.58)); lampu((0,2.4,1.1),60,1,(1,.55,.25)); lampu((0,-4,1),40,3,(1,.8,.6))
@kerja
def set_():
    latar('#d8cfc0'); kt=mat('kotak','#26302a',.55,coat=.15); d=mat('dalam','#efe6d6',.8); em=mat('emas','#d9b166',.22,1); g=mat('kaca','#ffffff',0,t=1,ior=1.47); tn=mat('tinta','#e6cf9a',.35,1)
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); o=[box((0,0,.16),(2.5,1.5,.32),kt,bev=.02),box((0,0,.325),(2.32,1.32,.012),d,bev=.0)]
    for i,c in enumerate(['#cfe8b0','#ffcf5f','#fff0c4','#8fb6c9','#f7b9b0','#a4501c']):
        x=-.92+i*.368; o+=[cyl((x,-.03,.42),.095,.86,g,rot=(math.pi/2,0,0),bev=.02),cyl((x,-.07,.42),.074,.66,mat('c'+str(i),c,0,t=1,ior=1.34),rot=(math.pi/2,0,0)),cyl((x,.5,.42),.085,.2,em,rot=(math.pi/2,0,0),bev=.01)]
    L=bpy.data.objects.new('L',None); bpy.context.collection.objects.link(L); 
    for x in[box((0,.0,.75),(2.5,.06,1.5),kt,bev=.02),teks('Senjakala',(0,-.034,.8),.26,tn),teks('ENAM WAKTU',(0,-.034,.56),.07,tn)]: x.parent=L
    L.location=(0,.78,.3); L.rotation_euler=(-.28,0,0); o.append(L)
    for x in o: x.parent=P
    P.rotation_euler=(0,0,-.2); lampu((-3.4,-2.4,4.2),430,1.2,(1,.93,.82)); lampu((3.4,-1.6,2.6),90,2.6); lampu((0,-3,5),70,3)
@kerja
def lilin():
    latar('#7d4a35'); g=mat('kacas','#2c1a12',.12,t=.55,ior=1.45); w=mat('lilin','#f3e2c3',.5); api=mat('api','#ffb14a',.5,e=22); lb=mat('label','#f4efe4',.7); tn=mat('tinta','#1b1714',.6); s=mat('sumbu','#1a1210',.9)
    putar([(0,.0),(.5,.0),(.54,.04),(.54,1.05),(.5,1.05),(.5,.1),(0,.1)],g); cyl((0,0,.44),.49,.7,w,v=72); cyl((0,0,.84),.012,.14,s,v=8); q=bola((0,0,1.0),.05,api,4,(1,1,2.3),smooth=True); lampu((0,0,1.05),16,.1,(1,.6,.25),jenis='POINT')
    o=box((0,-.548,.5),(.5,.006,.34),lb,bev=.002); teks('Bara',(0,-.554,.54),.12,tn); teks('SENJAKALA',(0,-.554,.42),.034,tn)
    k=mat('kayum','#4a2c1a',.6); b=cyl((0,0,.0),1.25,.12,k,bev=.03,v=96)
    for x in list(bpy.data.objects):
        if x.name!='latar' and x.type!='CAMERA' and x!=b and not x.name.startswith('l.') and x.name!='l': x.location.z+=.06
    b.location.z=.06
    
    for i,(x,y) in enumerate(((.95,-.35),(1.05,-.1),(-1,.2))): cyl((x,y,.18),.06,.7,mat('km'+str(i),'#8a4f28',.7),rot=(math.pi/2,0,.6+i),v=20)
    lampu((-3,-2.4,3),230,1,(1,.76,.52)); lampu((3,2,3),160,1.2,(1,.7,.5))
@kerja
def kumpulan():
    latar('#c9b9a2'); st=mat('batu','#b7a68d',.85); D=[('Embun','#cfe8b0','#23402b'),('Pasar Pagi','#ffcf5f','#d9572b'),('Terik','#fff0c4','#f3ead6'),('Hujan','#8fb6c9','#20282d'),('Melur','#f7b9b0','#f7f1ec'),('Gaharu','#a4501c','#17100c')]; T=[.0,.42,.9,.62,.24,.0]
    for i,(n,c,t) in enumerate(D):
        x=-3.05+i*1.22
        if T[i]: q=box((x,.1,T[i]/2),(1.18,1.2,T[i]),st,bev=.015)
        botol((x,0,T[i]),n,c,dict(c=t,r=.4,coat=.4),random.uniform(-.16,.16))
    lampu((-5.5,-3,4.4),900,.9,(1,.88,.7)); lampu((5,-2,3),90,3,(.86,.92,1)); lampu((0,3.3,5),160,3)
n=sys.argv[1]
for k in (JOB if n=='semua' else n.split(',')):
    baru(7); F=bpy.data.fonts.load(os.environ.get('FON','young-serif.ttf')); dunia('#cfd6dc' if k!='gaharu' else '#3a2a22',.35); JOB[k]()
    kamera((0,-6.2,1.55 if k!='set_' else 4.1),(0,0,.98 if k!='set_' else .5) if k!='lilin' else (0,0,.62),62 if k!='set_' else 52,dof=6.1,fs=.9)
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.visible_camera=o.visible_transmission=False
    if k=='kumpulan': kamera((0,-11.2,2.1),(0,0,1.2),50,dof=11.2,fs=1.4)
    render(f'{OUT}/{k}.png',W,H,SP,look='AgX - Medium High Contrast')
