import sys; from sama import *; import numpy as np, cv2
R=random; ID=sys.argv[1:]; W=int(os.environ.get('W',420)); SP=int(os.environ.get('SP',32))
_M={}
def bola(l,r,m,sub=3,s=(1,1,1)):
    k=(sub,m.name)
    if k not in _M or _M[k][0]!=GEN[0]:
        import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1); me=bpy.data.meshes.new('i'); b.to_mesh(me); b.free(); me.materials.append(m)
        for p in me.polygons: p.use_smooth=True
        _M[k]=(GEN[0],me)
    o=bpy.data.objects.new('i',_M[k][1]); bpy.context.collection.objects.link(o); o.location=l; o.scale=[r*x for x in s]; return o
GEN=[0]
_mat=mat; _T={}
def mat(n,c,*a,**k):
    q=(GEN[0],n)
    if q not in _T: _T[q]=_mat(n,c,*a,**k)
    return _T[q]
def grid(fn,nu,nv,m,tebal=.012,sub=1):
    V=[];F=[]
    for i in range(nu+1):
        for j in range(nv+1): V.append(fn(i/nu*2-1,j/nv))
    for i in range(nu):
        for j in range(nv): a=i*(nv+1)+j; F.append((a,a+1,a+nv+2,a+nv+1))
    me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o); fin(o,m,smooth=True)
    q=o.modifiers.new('t','SOLIDIFY'); q.thickness=tebal; q.offset=0
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    return o
def kosong(l=(0,0,0),rot=(0,0,0),s=1,ib=None):
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.location=l;e.rotation_euler=rot;e.scale=(s,)*3; e.parent=ib; return e
def ros(ib,c1,c2,skala=1):
    A=mat('r'+c1,c1,.5,coat=.08); B=mat('r'+c2,c2,.55)
    n=22
    for k in range(n):
        t=k/(n-1); a=k*2.399; r0=.05+.36*t**.8; h=.62-.12*t; buka=.02+.66*t**2.2; lb=.55+.35*t; sd=R.random()*9
        def f(u,v,t=t,a=a,r0=r0,h=h,buka=buka,lb=lb,sd=sd):
            th=a+u*lb*(1.25-.55*t)*(.55+.45*math.sin(min(1,v*1.25)*1.57)); r=r0*(.35+.65*min(1,v*2.2))+buka*.38*v**2.6; z=h*v*(1-.12*u*u)-buka*.16*max(0,v-.72)*4*(.6+.4*u*u)
            r+=.03*math.sin(u*5+sd)*v**3*(.4+t); return (r*math.cos(th),r*math.sin(th),z-.12*t)
        o=grid(f,10,9,A if k%3 else B,.014); o.parent=ib
    hj=mat('hj','#3f7d3a',.5)
    for i in range(5):
        a=i*1.257
        o=grid(lambda u,v:((.12+.42*v)*math.cos(a+u*.32*(1-v)),(.12+.42*v)*math.sin(a+u*.32*(1-v)),-.12-.1*v),4,5,hj,.012); o.parent=ib
def tulip(ib,c,c2):
    A=mat('t'+c,c,.42,coat=.2); B=mat('t'+c2,c2,.42,coat=.2)
    for k in range(6):
        a=k*1.047; lu=k%2
        def f(u,v):
            w=(.78 if lu else .7)*(1-max(0,v-.55)**2*4.4)*(1 if v<.99 else .3); r=.40*math.sin(min(1.0,.06+v*1.1)*1.95)*(1-.12*max(0,v-.6))+(.03 if lu else 0)
            th=a+u*w*1.05; return (r*math.cos(th),r*math.sin(th),.86*v+.05*(1-u*u)*v**4)
        grid(f,8,11,A if lu else B,.018).parent=ib
def matahari(ib):
    A=mat('m1','#ffc21a',.5); B=mat('m2','#f59a0c',.5)
    for ring,(n,L,z) in enumerate([(19,.62,0),(17,.54,.05)]):
        for k in range(n):
            a=k*6.283/n+ring*.17+R.uniform(-.05,.05); lk=R.uniform(-.06,.1); LL=L*R.uniform(.92,1.08)
            grid(lambda u,v:((.3+LL*v)*math.cos(a)-u*.1*math.sin(v*2.9+.15)*math.sin(a),(.3+LL*v)*math.sin(a)+u*.1*math.sin(v*2.9+.15)*math.cos(a),z+.12*math.sin(v*2)+lk*v-.03*u*u),4,7,B if (k+ring)%3==0 else A,.012).parent=ib
    o=bola((0,0,.02),.4,mat('m3','#4a2410',.8),3,(1,1,.3)); o.parent=ib; T=[mat('m4','#7a3d14',.7),mat('m5','#2c1407',.8),mat('m6','#c98a1e',.6)]
    for i in range(340): r=.385*math.sqrt(i/340);a=i*2.39996; o=bola((r*math.cos(a),r*math.sin(a),.05+.1*(1-(r/.4)**2)**.5),.02,T[2 if r>.3 and i%2 else (0 if r>.17 else 1)],1); o.parent=ib
def daisy(ib,c='#ffffff',t='#ffc21a'):
    A=mat('d'+c,c,.5)
    for ring in(0,1):
        for k in range(15):
            a=k*.4189+ring*.2; lk=R.uniform(-.05,.08)
            grid(lambda u,v:((.12+.5*v)*math.cos(a)-u*.095*math.sin(v*2.5+.35)*math.sin(a),(.12+.5*v)*math.sin(a)+u*.095*math.sin(v*2.5+.35)*math.cos(a),ring*.04+.1*math.sin(v*2.2)+lk*v),4,6,A,.012).parent=ib
    o=bola((0,0,.05),.17,mat('dt',t,.7),3,(1,1,.6)); o.parent=ib
    for i in range(70): r=.16*math.sqrt(i/70);a=i*2.4; q=bola((r*math.cos(a),r*math.sin(a),.05+.1*(1-(r/.17)**2)**.5),.018,mat('dt2','#f5a30a',.6),1); q.parent=ib
def carnation(ib,c,c2):
    A=mat('c'+c,c,.6);B=mat('c'+c2,c2,.6)
    for k in range(46):
        t=k/45; a=k*2.399; el=1.5-1.35*t; sd=R.random()*20; L=.5+.05*R.random()
        def f(u,v):
            w=.1+.62*v; th=a+u*w*.75; e=el+.05*math.sin(sd); r=L*v; rr=r*math.cos(e); z=r*math.sin(e)*.85+.045*math.sin(u*13+sd)*v**2; rr+=.045*math.cos(u*17+sd)*v**3
            return (rr*math.cos(th),rr*math.sin(th),z)
        grid(f,14,5,A if k%4 else B,.008).parent=ib
def lili(ib,c='#fffaf2',c2='#ffd6e2'):
    A=mat('l'+c,c,.4,coat=.2);B=mat('l'+c2,c2,.4,coat=.2)
    for k in range(6):
        a=k*1.047; lu=k%2
        def f(u,v):
            w=.2*math.sin(v**.8*2.95+.08)*(1.15 if lu else .85); r=.05+.72*v**1.25+.12*v**4; z=.42*math.sin(v*1.95)-.22*v**4+.05*abs(u)*math.sin(v*3)+(.0 if lu else -.02)
            return (r*math.cos(a)-u*w*math.sin(a),r*math.sin(a)+u*w*math.cos(a),z)
        grid(f,6,11,A if lu else B,.014).parent=ib
    s=mat('ls','#b7d98a',.5);t=mat('la','#b5480f',.7)
    for k in range(6):
        a=k*1.047+.5; d=Vector((.24*math.cos(a),.24*math.sin(a),.62)); o=cyl(d/2,.012,d.length,s,rot=d.to_track_quat('Z','Y').to_euler(),v=8); o.parent=ib; o=bola(d,.04,t,2,(2.1,.8,.8)); o.rotation_euler=(0,0,a+1.57); o.parent=ib
def orkid(ib,c='#a44bd8',c2='#e7b8ff'):
    A=mat('o'+c,c,.45,coat=.1);B=mat('o'+c2,c2,.45);D=mat('ob','#ffd23b',.4)
    for a,L,w,m in[(1.57,.52,.19,B),(3.67,.5,.18,B),(5.76,.5,.18,B),(.12,.56,.4,A),(3.02,.56,.4,A)]:
        grid(lambda u,v:((.05+L*v)*math.cos(a)-u*w*math.sin(v*2.7+.2)*math.sin(a),(.05+L*v)*math.sin(a)+u*w*math.sin(v*2.7+.2)*math.cos(a),.1*math.sin(v*2.4)-.06*u*u+(.04 if m is A else 0)),8,8,m,.012).parent=ib
    grid(lambda u,v:(u*.15*math.sin(v*2.6+.4),-.04-.26*v,.12+.16*math.sin(v*2.6)-.1*u*u),6,6,mat('oc','#6d1fa3',.4),.02).parent=ib; bola((0,.0,.16),.06,D,2).parent=ib
def daun(l,sz,m,rot=(0,0,0),w=.3,ib=None):
    o=grid(lambda u,v:(u*w*math.sin(v**.85*3.0+.05),v-.0,.12*math.sin(v*2.4)+.07*abs(u)),6,9,m,.012); o.location=l;o.rotation_euler=rot;o.scale=(sz,)*3; o.parent=ib; return o
def pisah(l,c,ib=None):
    for i in range(30):
        d=Vector((R.gauss(0,.5),R.gauss(0,.5),R.uniform(.2,1))).normalized()*R.uniform(.35,.7); o=cyl(d/2,.006,d.length,mat('ph','#8fae6a',.6),rot=d.to_track_quat('Z','Y').to_euler(),v=6); o.parent=ib; q=bola(d,R.uniform(.03,.055),mat('pb',c,.6),2); q.parent=ib
J={'mawar':lambda e:ros(e,'#c8102e','#a00a24'),'ros-pastel':lambda e:ros(e,'#ffb3c7','#ff96b3'),'ros-krim':lambda e:ros(e,'#fff0d9','#ffe0bb'),'tulip':lambda e:tulip(e,'#ff6a3d','#ff8c42'),'tulip-ungu':lambda e:tulip(e,'#b04bd0','#9a35bd'),'matahari':matahari,'daisy':daisy,'carnation':lambda e:carnation(e,'#ff7fa5','#ff5c8d'),'lili':lili,'orkid':orkid}
CONDONG={'tulip':1.18,'tulip-ungu':1.18,'mawar':.62,'ros-pastel':.62,'ros-krim':.62,'carnation':.6,'lili':.45,'matahari':.35,'daisy':.42,'orkid':.18}
def cahaya():
    lampu((-3,-3,5),300,2.6,(1,.95,.9),(0,0,.4)); lampu((4,-1,2.6),90,4,(1,.85,.85),(0,0,.4)); lampu((1,4,4),200,2,(1,.97,.92),(0,0,.4)); dunia('#fff2f0',.4)
def satu(n):
    """bunga tunggal menghadap kamera, latar telus"""
    global S; GEN[0]+=1; S=baru(3); cahaya(); 
    if n=='eucalyptus':
        m=mat('eu','#7fa58c',.6);m2=mat('eu2','#9dbda6',.6); e=kosong((0,0,0),(1.25,0,0)); cyl((0,.05,0),.018,1.7,mat('bt','#8a7a55',.6),rot=(1.57,0,0),v=8).parent=e
        for i in range(17):
            y=-.7+i*.095; s=1 if i%2 else -1; daun((0,y,0),.34-.008*i,m if i%3 else m2,(0,0,-s*1.05),.55,e)
        kamera((0,-7,.15),(0,0,.15),130)
    elif n=='nafas':
        e=kosong((0,0,-.35)); [pisah(0,'#ffffff',e) for _ in range(4)]; kamera((0,-7,1.6),(0,0,.1),150)
    else:
        e=kosong(rot=(1.57*(1-CONDONG[n])+.12,0,0)); J[n](e); z={'tulip':.42,'tulip-ungu':.42}.get(n,.12); kamera((0,-7,.9),(0,-.05,z),{'matahari':122,'orkid':175,'lili':135,'tulip':165,'tulip-ungu':165}.get(n,150))
def jambangan(resipi,kertas,riben,latar=None,seed=2,gaya='kertas'):
    global S; GEN[0]+=1; S=baru(seed); cahaya(); bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-2.05)); bpy.context.object.is_shadow_catcher=True
    n=len(resipi); P=[]
    for i in range(n):
        t=(i+.5)/n; r=1.12*math.sqrt(t)*(min(1,.55+n*.04)); a=i*2.39996+.6; P.append((r*math.cos(a),r*math.sin(a)))
    for (x,y),b in zip(P,resipi):
        q=math.hypot(x,y); arah=Vector((x*.85,y*.85-.55,1.2)); e=kosong((x,y-.05,1.0-.4*q*q+R.uniform(-.05,.05)),arah.to_track_quat('Z','Y').to_euler(),.74*SK.get(b,1)); g=kosong(ib=e,rot=(0,0,R.random()*6)); J[b](g)
    hj=[mat('h1','#4f8a4a',.55),mat('h2','#7fa58c',.6),mat('h3','#3b7040',.55)]
    for i in range(26): a=i*.2417*1.0+R.uniform(-.1,.1); r=R.uniform(.85,1.2); daun((r*.8*math.cos(a),r*.8*math.sin(a),.12+R.uniform(-.1,.25)),R.uniform(.6,.85),hj[i%3],(R.uniform(.35,.85),0,a-1.57),R.uniform(.2,.38))
    for i in range(7): a=i*.9+.3; e=kosong((1.0*math.cos(a),1.0*math.sin(a),.35),s=.8); pisah(0,'#ffffff',e)
    if gaya=='kertas':
        K=mat('kt',kertas,.75); K2=mat('kt2',riben,.45,coat=.2)
        for L,(rt,zt,fa) in enumerate([(1.62,.42,0),(1.5,.14,.5)]):
            grid(lambda u,v:((.2+(rt-.2)*v**1.15+.05*math.sin(u*22+L)*v**2)*math.cos(u*3.14159+fa),(.2+(rt-.2)*v**1.15+.05*math.sin(u*22+L)*v**2)*math.sin(u*3.14159+fa),-1.35+(zt+1.35)*v+.16*math.sin(u*7+L*2)*v**4),72,10,K,.012,1)
        grid(lambda u,v:((.2+.62*v**1.1+.03*math.sin(u*26))*math.cos(u*3.14159),(.2+.62*v**1.1+.03*math.sin(u*26))*math.sin(u*3.14159),-1.35-.72*v),60,6,K,.012,1)
        putar([(.21,-1.45),(.245,-1.42),(.245,-1.27),(.21,-1.24)],K2)
        for s in(-1,1):
            grid(lambda u,v:(s*(.04+.52*math.sin(v*3.1416)),-.27-.07*u-.1*math.sin(v*3.14),-1.35+.3*math.sin(v*6.283)*(.5+.5*v)+u*.02),4,18,K2,.012); grid(lambda u,v:(s*(.05+.3*v)+u*.055,-.29-.05*math.sin(v*4),-1.38-.62*v),3,8,K2,.01)
        bola((0,-.3,-1.35),.085,K2,3,(1,.7,1))
        kamera((0,-9.2,4.7),(0,0,-.32),86)
    else:
        putar([(0,-1.6),(.62,-1.6),(.8,-1.35),(.92,-.7),(.86,-.05),(.95,.12),(.9,.13),(.8,-.05),(0,-.1)],mat('ps',kertas,.18,coat=.7)); kamera((0,-9.2,4.4),(0,0,-.2),92)
SK={'matahari':1.25,'daisy':.85,'lili':1.12,'orkid':.95,'carnation':.92,'tulip':1.05,'tulip-ungu':1.05}
def ulang(*p): 
    o=[]
    for b,n in p: o+=[b]*n
    R.seed(5); R.shuffle(o); return o
B={'mawar-merah':lambda:jambangan(ulang(('mawar',12)),'#1d1416','#c8102e'),'ros-lembut':lambda:jambangan(ulang(('ros-pastel',8),('ros-krim',4)),'#fff6f2','#ffa9bd'),
'tulip-ceria':lambda:jambangan(ulang(('tulip',7),('tulip-ungu',5)),'#ffe58a','#ff6a3d'),'matahari-bahagia':lambda:jambangan(ulang(('matahari',5),('daisy',4)),'#c79a63','#4f8a4a'),
'kasih-ibu':lambda:jambangan(ulang(('carnation',7),('lili',4)),'#ffd3df','#ffffff'),'cikgu':lambda:jambangan(ulang(('daisy',6),('ros-krim',2)),'#bfe3f2','#2f7fb0'),
'graduasi':lambda:jambangan(ulang(('ros-krim',4),('matahari',2),('orkid',3),('daisy',2)),'#22305a','#ffc21a'),'orkid':lambda:jambangan(ulang(('orkid',11)),'#f4f1ea','#fff',gaya='pasu'),
'meja':lambda:jambangan(ulang(('lili',3),('ros-pastel',5),('carnation',4)),'#d96c8a','#fff',gaya='pasu'),'sembuh':lambda:jambangan(ulang(('daisy',4),('tulip',3),('ros-pastel',3)),'#c9efc6','#ff7fa5')}
def simpan(p,telap):
    a=cv2.imread(p,-1).astype(np.float32)
    if telap:
        al=a[:,:,3]/255; h,w=al.shape; b=min(.5,float(np.median(np.r_[al[0],al[-1]]))+.04); y,x=np.mgrid[0:h,0:w]; e=np.minimum.reduce([x,y,w-1-x,h-1-y])/(w*.1); g=a[:,:,:3].max(2)<14; g&=al<.96; b=max(b,float(np.percentile(np.r_[al[0],al[:,0],al[:,-1],al[-1]],80))+.05); a[:,:,3]=np.where(g,np.clip((al-b)/(1-b),0,1)*np.clip(e,0,1)*np.clip((y/h-.5)*4,0,1)*.8,al)*255
    cv2.imwrite(p.replace('.png','.webp'),a.clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
os.makedirs('b',exist_ok=True)
for n in ID or ['b-'+k for k in B]+list(J)+['eucalyptus','nafas']:
    try:
        jb=n.startswith('b-'); (B[n[2:]]() if jb else satu(n)); render(f'b/{n}.png',int(W*(1.25 if jb else .7)),int(W*(1.25 if jb else .7)),SP,telus=True,pandang='Standard'); simpan(f'b/{n}.png',jb)
    except Exception: import traceback; traceback.print_exc()
