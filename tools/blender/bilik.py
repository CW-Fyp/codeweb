# Karya 3: bilik kerja isometrik, siang dan malam dibakar.
from sama import *
S=baru(5)
P=dict(lantai='#c08a5a',lantai2='#b37c4d',dinding='#e9c7a8',dinding2='#d98f73',kayu='#8a5636',kayu2='#5b3722',putih='#f7efe4',hitam='#1d1b22',kelabu='#5b5a66',hijau='#4f8f55',hijau2='#7ab765',teal='#2b7f86',kuning='#f2b84b',merah='#d9503f',krim='#f4dcb8',biru='#35508f',ungu='#6a4a9c')
M={k:mat(k,v,.8) for k,v in P.items()}; skrin=mat('skrin','#2a3550',.4); led=mat('led','#ff5fa8',.5); lampM=mat('lampM','#ffe2ac',.5); langit=mat('langit','#a9dcff',.6); neon=mat('neon','#7af0ff',.5)
# cangkerang
box((0,0,-.15),(6.2,6.2,.3),M['kayu2'],bev=.05)
for i in range(12): box((-2.75+i*.5,0,.02),(.485,6,.05),M['lantai' if i%2 else 'lantai2'],bev=.008)
box((0,3.05,2),(6.2,.14,4.2),M['dinding'],bev=.02); box((-3.05,0,2),(.14,6.2,4.2),M['dinding2'],bev=.02)
box((0,2.96,.12),(6,.05,.2),M['putih'],bev=.01); box((-2.96,0,.12),(.05,6,.2),M['putih'],bev=.01)
# tingkap di dinding kiri
box((-2.97,.9,2.35),(.06,2.1,1.6),langit,bev=0)
for y in(-.12,.9,1.92): box((-2.93,y,2.35),(.1,.08,1.7),M['putih'],bev=.01)
for q in(1.53,2.35,3.17): box((-2.93,.9,q),(.1,2.1,.08),M['putih'],bev=.01)
box((-2.85,.9,1.48),(.3,2.4,.07),M['putih'],bev=.015)
for k in range(12):
    for sg in(0,1): box((-2.86+.03*(k%2),(-.62 if not sg else 2.0)+k*.045*1.0,2.3),(.05,.05,2.0),M['krim'],bev=.02)
cyl((-2.84,.9,3.35),.03,3.3,M['kayu2'],rot=(math.pi/2,0,0),v=10)
# meja, monitor, papan kekunci
box((.7,2.35,1.12),(3.2,1.15,.1),M['kayu'],bev=.03)
for x in(-.8,2.2):
    for y in(1.9,2.8): box((x,y,.56),(.09,.09,1.1),M['hitam'],bev=.01)
box((1.75,2.4,.72),(.8,1,.7),M['putih'],bev=.03)
for z in(.55,.88): box((1.75,1.89,z),(.7,.03,.28),M['krim'],bev=.01); box((1.75,1.86,z),(.2,.03,.03),M['kayu2'],bev=0)
box((.45,2.62,1.95),(1.75,.08,1.0),M['hitam'],bev=.03); box((.45,2.575,1.95),(1.65,.02,.9),skrin,bev=0); box((.45,2.65,1.35),(.12,.08,.4),M['kelabu'],bev=.01); box((.45,2.6,1.18),(.6,.35,.03),M['kelabu'],bev=.01)
random.seed(8)
for r in range(8):
    x=-.3; 
    for _ in range(random.randint(2,4)):
        w=random.uniform(.12,.4)
        if x+w>1.15: break
        box((x+w/2,2.56,2.3-r*.1),(w,.01,.045),random.choice([neon,led,lampM,M['hijau2']]),bev=0); x+=w+.05
box((1.75,2.55,1.72),(.62,.06,.95),M['hitam'],rot=(0,0,-.4),bev=.02); box((1.735,2.515,1.72),(.54,.02,.85),skrin,rot=(0,0,-.4),bev=0); box((1.8,2.6,1.2),(.3,.2,.03),M['kelabu'],bev=.01)
box((.3,2.05,1.2),(1.0,.34,.05),M['putih'],bev=.02)
for r in range(4):
    for c in range(12): box((-.14+c*.08,1.94+r*.075,1.24),(.062,.058,.03),M['teal' if (r+c)%7==0 else 'krim'],bev=.006,seg=1)
box((.3,2.05,1.178),(1.25,.55,.012),M['biru'],bev=.01); bola((1.05,2.02,1.21),.075,M['hitam'],3,(.8,1.2,.5),smooth=True)
cyl((-.55,2.1,1.28),.09,.2,M['merah'],bev=.01); cyl((-.55,2.1,1.36),.075,.03,M['kayu2']); 
# lampu meja
cyl((-.65,2.65,1.19),.16,.04,M['hitam'],bev=.01); box((-.65,2.65,1.55),(.035,.035,.7),M['hitam'],rot=(0,.25,0),bev=0); box((-.42,2.62,2.02),(.035,.035,.5),M['hitam'],rot=(0,1.0,0),bev=0); cyl((-.2,2.58,2.1),.2,.2,M['kuning'],r2=.08); bola((-.2,2.58,2.0),.09,lampM,2,smooth=True)
# kerusi
cyl((.45,.95,.62),.48,.14,M['teal'],bev=.05); box((.45,.52,1.2),(.82,.14,.95),M['teal'],rot=(.12,0,0),bev=.07,seg=5); cyl((.45,.95,.36),.05,.42,M['kelabu'],v=16)
for k in range(5): a=k*1.2566; box((.45+.22*math.cos(a),.95+.22*math.sin(a),.14),(.46,.07,.05),M['hitam'],rot=(0,0,a),bev=.01); bola((.45+.44*math.cos(a),.95+.44*math.sin(a),.09),.055,M['hitam'],2)
# rak dinding + buku + pokok + poster
for z,x,w in((3.0,1.3,2.4),(3.0,-1.7,1.2)): box((x,2.8,z),(w,.36,.06),M['kayu'],bev=.012)
x=.25
for k in range(17):
    w,h=random.uniform(.06,.12),random.uniform(.36,.56); box((x+w/2,2.8,3.03+h/2),(w*.94,.27,h),M[random.choice(['merah','teal','kuning','biru','ungu','krim','hijau','putih'])],rot=(0,.22 if k in(8,16) else 0,0),bev=.006,seg=1); x+=w+(.09 if k in(8,) else .004)
def pokok(x,y,z,s,n=11,pasu='putih'):
    cyl((x,y,z+.17*s),.13*s,.34*s,M[pasu],r2=.19*s,bev=.01)
    for k in range(n):
        a=k/n*6.28+random.random()*.4; L=random.uniform(.5,.85)*s; V=[];F=[]
        for i in range(8):
            u=i/7; w=.11*s*math.sin(math.pi*min(1,u+.05)); q=Vector((math.cos(a)*L*u*.8,math.sin(a)*L*u*.8,L*(1.25*u-.95*u*u))); sd=Vector((-math.sin(a),math.cos(a),0)); b=Vector((x,y,z+.32*s)); V+=[tuple(b+q-sd*w),tuple(b+q-Vector((0,0,.025*s))),tuple(b+q+sd*w)]
        for i in range(7): c=i*3; F+=[(c,c+1,c+4,c+3),(c+1,c+2,c+5,c+4)]
        me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); fin(o,M['hijau' if k%2 else 'hijau2'])
pokok(-1.7,2.78,3.03,.62); pokok(2.15,2.6,1.17,.55,9,'merah'); pokok(-2.45,2.45,.05,1.9,16,'krim'); pokok(-2.82,.4,1.52,.5,8,'teal')
box((-1.65,2.95,2.05),(.85,.04,1.15),M['kayu2'],bev=.01); box((-1.65,2.92,2.05),(.75,.03,1.05),M['krim'],bev=0); cyl((-1.65,2.9,2.2),.24,.02,M['merah'],rot=(math.pi/2,0,0)); box((-1.65,2.9,1.78),(.75,.02,.4),M['teal'],bev=0); 
for k in range(3): cyl((-1.85+k*.22,2.885,1.92),.16,.02,M['biru' if k%2 else 'teal'],rot=(math.pi/2,0,0),v=3)
# katil siang/sofa + bantal
box((-1.95,-1.45,.35),(1.9,2.7,.4),M['kayu'],bev=.04); box((-1.95,-1.45,.66),(1.8,2.6,.34),M['putih'],bev=.12,seg=6); box((-1.93,-1.85,.8),(1.86,1.85,.2),M['teal'],bev=.09,seg=6); box((-1.93,-1.0,.92),(1.86,.42,.07),M['krim'],bev=.03,seg=4)
for x,c in((-2.35,'krim'),(-1.55,'merah')): box((x,-.42,.98),(.72,.42,.24),M[c],rot=(.35,0,.08),bev=.11,seg=6)
# permaidani, gitar, konsol, buku lantai, kucing
cyl((1.05,-1.25,.055),1.45,.03,M['krim'],v=72,bev=.01); cyl((1.05,-1.25,.075),1.15,.02,M['merah'],v=72); cyl((1.05,-1.25,.09),.8,.02,M['krim'],v=72)
box((1.05,-1.25,.42),(1.1,.75,.07),M['kayu'],bev=.03)
for a,b in((-.45,-.28),(.45,-.28),(-.45,.28),(.45,.28)): box((1.05+a,-1.25+b,.22),(.06,.06,.36),M['kayu2'],bev=.01)
for k,c in enumerate(['biru','kuning','merah']): box((.8,-1.2,.485+k*.055),(.42-.03*k,.3-.02*k,.05),M[c],rot=(0,0,.2*k),bev=.008)
cyl((1.35,-1.35,.51),.07,.12,M['putih'],bev=.01)
kx,ky=1.75,-.35; bola((kx,ky,.24),.2,M['kuning'],3,(1.5,.95,.85),smooth=True); bola((kx-.28,ky-.05,.33),.13,M['kuning'],3,smooth=True)
for s in(-1,1): cyl((kx-.3,ky-.05+s*.075,.46),.045,.1,M['kuning'],v=4,r2=0,smooth=False)
for i in range(9): a=i*.25; bola((kx+.25+.2*math.sin(a),ky-.2*math.cos(a)+.05,.12),.045,M['kuning' if i%2 else 'putih'],2)
# gitar bersandar
gx,gy=2.55,2.5
o=box((2.62,1.35,.55),(.12,.5,.62),M['kayu'],bev=.06,seg=5); box((2.62,1.35,1.0),(.115,.38,.42),M['kayu'],bev=.06,seg=5); cyl((2.55,1.35,.82),.09,.02,M['hitam'],rot=(0,1.57,0)); box((2.6,1.35,1.65),(.06,.075,1.0),M['kayu2'],bev=.01); box((2.6,1.35,2.22),(.06,.12,.22),M['hitam'],bev=.01)
# jalur LED + tali lampu
box((.7,2.96,1.05),(3.2,.02,.05),led,bev=0); box((-2.96,-1.45,.95),(.02,2.6,.05),led,bev=0)
for i in range(17):
    t=i/16; bola((-2.88,-2.8+2.1*t,3.55-.5*math.sin(math.pi*((t*2)%1))),.045,lampM,2); 
box((-2.93,-1.9,2.5),(.05,1.1,.75),M['hitam'],bev=.02); box((-2.9,-1.9,2.5),(.02,1.0,.65),M['ungu'],bev=0); cyl((-2.885,-1.9,2.5),.2,.02,M['kuning'],rot=(0,1.57,0))
def siang(): buang_lampu(); dunia('#cfe4ff',.9); lampu((-7,-3.2,8.5),3.6,.04,(1,.86,.68),(0,.6,1),jenis='SUN'); lampu((5,-6,6),260,5,(1,.95,.9)); pancar(langit,'#bfe6ff',1.6); pancar(skrin,'#39508a',.6); [pancar(m,c,1.2) for m,c in((neon,'#7af0ff'),(led,'#ff5fa8'),(lampM,'#ffe2ac'))]
def malam(): buang_lampu(); dunia('#141a3c',.35); lampu((5,-6,6),16,5,(.5,.6,1)); pancar(langit,'#1b2b6b',.5); pancar(skrin,'#3a62c8',1.6); pancar(neon,'#4fd8ff',7); pancar(led,'#ff2f8a',11); pancar(lampM,(1,.55,.18),32)
gabung_bakar('bilik',[('siang',siang),('malam',malam)],int(os.environ.get('SZ','2048')),int(os.environ.get('SP','64')))
