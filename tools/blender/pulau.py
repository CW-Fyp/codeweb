# Karya 2: pulau terapung kampung. Cahaya Cycles dibakar ke warna bucu (siang + malam) → GLB kecil.
from sama import *
S=baru(11)
P=dict(rumput='#5f9e3a',rumput2='#7dbb45',tanah='#8a5a34',batu='#6b5648',batu2='#4d4038',kayu='#9a6236',kayu2='#5e3a20',atap='#b9442a',atap2='#d9643a',dinding='#f1dfb8',daun='#3f8a3a',daun2='#62ad45',batang='#a97c50',air='#3fb7c9',pasir='#ecd7a0',putih='#fff6e6',kuning='#ffc64a',merah='#e2432f',biru='#2f6fb5')
M={k:mat(k,v,.85) for k,v in P.items()}; lamp=mat('lampu','#ffb347',.5,e=0); tingkap=mat('tingkap','#ffd98a',.5,e=0)
def tanah(x,y): r=math.hypot(x,y); return .28*noise.noise(Vector((x*.45,y*.45,3)))+.35*max(0,1-math.hypot(x+1.4,y-1.6)/2.2)-(.5*max(0,(r-3.3)))**2
# permukaan rumput + bawah batu
def pulau():
    R=4.1; V=[];F=[];ri=22;se=72
    V.append((0,0,tanah(0,0)))
    for i in range(1,ri+1):
        for j in range(se):
            a=2*math.pi*j/se; rr=R*i/ri*(1+.12*noise.noise(Vector((math.cos(a)*1.3,math.sin(a)*1.3,7)))*(i/ri)); V.append((rr*math.cos(a),rr*math.sin(a),tanah(rr*math.cos(a),rr*math.sin(a))))
    f=lambda i,j:1+(i-1)*se+j%se
    F+=[(0,f(1,j),f(1,j+1)) for j in range(se)]; F+=[(f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)) for i in range(1,ri) for j in range(se)]
    me=bpy.data.meshes.new('rumput'); me.from_pydata(V,[],F); o=bpy.data.objects.new('rumput',me); bpy.context.collection.objects.link(o); fin(o,M['rumput'],smooth=True)
    V2=[];F2=[];L=14
    for k in range(L+1):
        t=k/L
        for j in range(se):
            b=Vector(V[f(ri,j)]); s=(1-t)**.62*(1+.0*t); n=noise.noise(Vector((math.cos(2*math.pi*j/se)*2.2,math.sin(2*math.pi*j/se)*2.2,t*3)))
            s*=1+.28*n*min(1,t*3); V2.append((b.x*s,b.y*s,b.z-t*3.9-.5*max(0,n)*t))
    F2+=[((k+1)*se+j,(k+1)*se+(j+1)%se,k*se+(j+1)%se,k*se+j) for k in range(L) for j in range(se)]
    me=bpy.data.meshes.new('batu'); me.from_pydata(V2,[],F2); o=bpy.data.objects.new('batu',me); bpy.context.collection.objects.link(o)
    for m in('tanah','batu','batu2'): me.materials.append(M[m])
    for i,p in enumerate(me.polygons): k=i//se; p.material_index=0 if k<2 else 1 if k<8 or random.random()<.3 else 2
pulau()
z=lambda x,y:tanah(x,y)
# rumah kampung bertiang
def rumah(x,y,r=0,s=1,atap='atap'):
    h=z(x,y); E=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(E); O=[]
    A=lambda o:O.append(o)
    for i in(-1,0,1):
        for j in(-1,1): A(cyl((i*.72,j*.5,.05),.055,.75,M['kayu2'],v=8))
    A(box((0,0,.45),(1.75,1.3,.09),M['kayu'])); A(box((0,.02,.93),(1.55,1.08,.9),M['dinding'],bev=.015))
    for i in range(9): A(box((-.74+i*.185,-.53,.93),(.02,.02,.88),M['kayu'],bev=0))
    A(box((-.42,-.545,1.0),(.36,.03,.42),tingkap,bev=.01)); A(box((.42,-.545,1.0),(.36,.03,.42),tingkap,bev=.01)); A(box((0,-.55,.86),(.32,.04,.74),M['kayu2'],bev=.01))
    for q in(-.42,.42): A(box((q,-.57,1.0),(.02,.02,.42),M['putih'],bev=0)); A(box((q,-.57,1.0),(.36,.02,.02),M['putih'],bev=0))
    for sgn in(-1,1): A(box((0,sgn*.42,1.72),(2.05,1.06,.07),M[atap],rot=(-sgn*.72,0,0),bev=.02))
    for k in range(7):
        for sgn in(-1,1): A(box((-.9+k*.3,sgn*.43,1.76),(.035,1.04,.05),M['atap2'],rot=(-sgn*.72,0,0),bev=0))
    A(box((0,0,2.07),(2.1,.12,.09),M['kayu2'])); 
    me=bpy.data.meshes.new('g'); me.from_pydata([(-.76,-.52,1.36),(-.76,.54,1.36),(-.76,0,1.98),(.76,-.52,1.36),(.76,.54,1.36),(.76,0,1.98)],[],[(0,2,1),(3,4,5)]); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o); fin(o,M['kayu']); A(o)
    for k in range(4): A(box((0,-.76-k*.13,.38-k*.1),(.5,.13,.05),M['kayu'],bev=.01))
    A(box((-.6,-.9,.9),(.04,.04,.9),M['kayu2'],bev=0)); A(bola((-.6,-.9,1.38),.085,lamp,2))
    for o in O: o.parent=E
    E.location=(x,y,h); E.rotation_euler=(0,0,r); E.scale=(s,)*3
rumah(-1.35,1.15,.25,1.05); rumah(1.55,1.55,-.55,.82,'biru')
# kelapa
def kelapa(x,y,t=2.4,c=.5,a=0):
    h=z(x,y); P0=[]
    for i in range(12): u=i/11; P0.append(Vector((x+math.cos(a)*c*u*u,y+math.sin(a)*c*u*u,h-.1+t*u)))
    for i in range(11): d=P0[i+1]-P0[i]; o=cyl((P0[i]+P0[i+1])/2,.085-.004*i,d.length*1.05,M['batang'],rot=d.to_track_quat('Z','Y').to_euler(),v=9,r2=.07-.004*i)
    T=P0[-1]
    for k in range(9):
        b=k/9*2*math.pi+random.random()*.3; V=[];F=[];n=9; L=random.uniform(1.0,1.3)
        for i in range(n+1):
            u=i/n; w=.19*math.sin(math.pi*min(1,u*1.0+.06))*(1-u*.3); q=Vector((math.cos(b)*L*u,math.sin(b)*L*u,.28*math.sin(u*2.2)-.85*u*u)); sd=Vector((-math.sin(b),math.cos(b),0))
            V+=[T+q-sd*w-Vector((0,0,.07*w*5)),T+q,T+q+sd*w-Vector((0,0,.07*w*5))]
        for i in range(n): a0=i*3; F+=[(a0,a0+1,a0+4,a0+3),(a0+1,a0+2,a0+5,a0+4)]
        me=bpy.data.meshes.new('d'); me.from_pydata([tuple(v) for v in V],[],F); o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); fin(o,M['daun' if k%2 else 'daun2'])
    for k in range(4): bola(T+Vector((.12*math.cos(k*1.6),.12*math.sin(k*1.6),-.1)),.085,M['kayu2'],2,smooth=True)
for a in((-2.9,-.3,2.6,.7,3.6),(-2.4,-1.3,2.1,.5,4.1),(2.95,.2,2.7,.8,-.2),(.25,2.9,2.3,.5,1.4),(2.6,-1.5,1.9,.5,-.7)): kelapa(*a)
# pokok rimbun
for x,y,s in((-.1,2.1,1),(-2.8,1.9,.85),(2.9,1.6,.7),(-3.1,.9,.6)):
    h=z(x,y); cyl((x,y,h+.35*s),.09*s,.8*s,M['kayu2'],v=8)
    for k in range(5): bola((x+random.uniform(-.3,.3)*s,y+random.uniform(-.3,.3)*s,h+(1+random.uniform(-.15,.4))*s),random.uniform(.32,.5)*s,M[random.choice(['daun','daun2'])],2)
# kolam, jambatan, jeti
me=bpy.data.meshes.new('air'); n=40; me.from_pydata([(.55+1.15*(1+.12*math.sin(3*a))*math.cos(a),-1.25+.8*(1+.1*math.cos(2*a))*math.sin(a),.2) for a in[2*math.pi*i/n for i in range(n)]],[],[tuple(range(n))]); o=bpy.data.objects.new('air',me); bpy.context.collection.objects.link(o); fin(o,M['air'])
for i in range(30):
    a=2*math.pi*i/30; x,y=.55+1.2*(1+.12*math.sin(3*a))*math.cos(a),-1.25+.85*(1+.1*math.cos(2*a))*math.sin(a); bola((x,y,.17),random.uniform(.08,.17),M[random.choice(['batu','putih','batu'])],1,(1,1,.7))
for i in range(11): u=i/10*2-1; box((.55+u*.0,-1.25+u*1.05,.5-.22*u*u),(.62,.19,.05),M['kayu'],rot=(-.42*u,0,0),bev=.01)
for sx in(-.3,.3):
    for u in(-1,-.5,0,.5,1): box((.55+sx,-1.25+u*1.05,.68-.22*u*u),(.05,.05,.4),M['kayu2'],bev=0)
    for u in(-.75,-.25,.25,.75): box((.55+sx,-1.25+u*1.05,.86-.22*u*u-.0),(.04,.55,.04),M['kayu2'],rot=(-.42*u,0,0),bev=0)
# laluan batu, pagar, bunga, batu
for i in range(13):
    t=i/12; x=-1.1+1.6*t+.25*math.sin(t*5); y=.1-2.9*t*.12+.0-.25*t; bola((x,y,z(x,y)+.0),.15,M['pasir'],1,(1.2,.9,.28))
for i in range(12):
    a=math.pi*1.12+i*.085; x,y=3.55*math.cos(a),3.55*math.sin(a); h=z(x,y); box((x,y,h+.2),(.07,.07,.5),M['putih'],rot=(0,0,a),bev=.01)
    if i<11:
        b=a+.0425; box((3.55*math.cos(b),3.55*math.sin(b),z(3.55*math.cos(b),3.55*math.sin(b))+.3),(.05,.32,.06),M['putih'],rot=(0,0,b),bev=0)
for i in range(130):
    a,r=random.random()*6.28,3.6*math.sqrt(random.random()); x,y=r*math.cos(a),r*math.sin(a)
    if math.hypot((x-.55)/1.4,(y+1.25)/1.05)<1 or abs(x+1.35)<1.1 and abs(y-1.1)<1.0 or abs(x-1.55)<.9 and abs(y-1.5)<.9: continue
    h=z(x,y)
    if i%3: 
        for k in range(3): q=random.random()*6; cyl((x+.05*math.cos(q),y+.05*math.sin(q),h+.09),.022,.24,M[random.choice(['daun2','rumput2'])],v=4,r2=0,rot=(.25*math.cos(q),.25*math.sin(q),0),smooth=False)
    else: cyl((x,y,h+.09),.012,.2,M['daun'],v=5); bola((x,y,h+.21),.055,M[random.choice(['merah','kuning','putih'])],1)
# sampan & ayam
box((1.05,-1.35,.26),(.75,.26,.1),M['merah'],rot=(0,0,.7),bev=.05); box((1.05,-1.35,.33),(.5,.16,.02),M['kayu2'],rot=(0,0,.7),bev=0)
for x,y in((-1.9,-.6),(-1.55,-.95),(-.7,-.25)):
    h=z(x,y); bola((x,y,h+.14),.12,M['putih'],2,(1.25,.9,1)); bola((x+.13,y,h+.27),.065,M['putih'],2); bola((x+.13,y,h+.345),.03,M['merah'],1); cyl((x+.21,y,h+.265),.02,.06,M['kuning'],rot=(0,1.57,0),v=5,r2=0)
def siang(): buang_lampu(); dunia('#9fd0ff',.85); lampu((6,-5,8),4.2,.03,(1,.9,.74),jenis='SUN')
def malam(): buang_lampu(); dunia('#16245c',.42); lampu((-5,-4,8),.45,.05,(.55,.68,1),jenis='SUN'); pancar(lamp,(1,.5,.14),26); pancar(tingkap,(1,.5,.14),7)
gabung_bakar('pulau',[('siang',siang),('malam',malam)],int(os.environ.get('SZ','2048')),int(os.environ.get('SP','64')))
