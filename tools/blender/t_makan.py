import sys; from sama import *; import numpy as np
R=random; ID=sys.argv[1:]; W=int(os.environ.get('W',560)); SP=int(os.environ.get('SP',40))
def mula(z=.55,jarak=6.4,tinggi=.62,f=72,ke=.45):
    global S; S=baru(7); 
    bpy.ops.mesh.primitive_plane_add(size=30); p=bpy.context.object; p.is_shadow_catcher=True
    lampu((-3.6,-2.2,5.2),300,2.2,(1,.93,.84),(0,0,.4)); lampu((4.5,-1.5,3),60,4,(1,.86,.72),(0,0,.4)); lampu((1,4.5,3.4),210,1.6,(1,.96,.9),(0,0,.5)); dunia('#fff1e0',.34)
    kamera((0,-jarak*math.cos(tinggi),jarak*math.sin(tinggi)+ke),(0,0,ke),f*Z)
def lut(n,c,a,r=.04):
    x=mat(n,c,r,coat=.6); next(q for q in x.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Alpha'].default_value=a; return x
def nz(o,k,s,arah=None):
    for v in o.data.vertices: v.co+=v.co.normalized()*noise.noise(Vector(v.co)*s+Vector((k*9,k*31,k*7)))*k
    return o
def tali(P,r,m,siklik=False,rata=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.resolution_u=4; c.use_fill_caps=True; s=c.splines.new('BEZIER'); s.bezier_points.add(len(P)-1)
    for b,p in zip(s.bezier_points,P): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    s.use_cyclic_u=siklik
    if rata: c.extrude=rata; c.bevel_depth=r; c.bevel_resolution=2
    else: c.bevel_depth=r; c.bevel_resolution=3
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def mi(n,r,R0,z,m,tinggi=.18,rata=None,pj=9):
    for i in range(n):
        a=R.uniform(0,6.28); q=R.uniform(.05,R0*.75); P=[]
        for j in range(pj):
            a+=R.uniform(.35,.95); q=max(.05,min(R0,q+R.uniform(-.28,.28))); h=z+tinggi*(1-(q/R0)**2)*R.uniform(.55,1.05); P.append((q*math.cos(a),q*math.sin(a),h))
        tali(P,r,m,rata=rata)
def mangkuk(c1,c2,r=1.25,h=.78):
    putar([(0,.0),(.5,0),(.52,.08),(.8,.18),(1.08*r/1.25,.44),(r,h),(r+.045,h+.01),(r+.03,h-.05),(1.1*r/1.25,.4),(.8,.1),(.5,.04)],mat('mk',c1,.16,coat=.6)); 
    if c2: putar([(r*.93,h*.78),(r*.985,h*.93),(r*.99,h*.93),(r*.94,h*.78)],mat('mk2',c2,.2))
def pinggan(c='#fbf7f0',r=1.55,jalur=None):
    putar([(0,.03),(.9,.03),(1.02,.06),(r-.08,.2),(r,.23),(r+.01,.26),(r-.1,.245),(1.0,.12),(.9,.09),(0,.09)],mat('pg',c,.14,coat=.6))
    if jalur: putar([(r-.2,.215),(r-.12,.236),(r-.12,.244),(r-.2,.222)],mat('pj',jalur,.2))
def kuah(r,z,m): cyl((0,0,z),r,.04,m,v=96,bev=.01)
def telur(l,rot=(0,0,0),s=.34):
    p=mat('tl','#fffaf0',.3,coat=.3); k=mat('tk','#ff9d1c',.35,coat=.3); o=putar([(0,-.62),(.3,-.56),(.62,-.36),(.86,-.08),(.97,.05),(.96,.1),(.92,.11),(0,.11)],p,seg=48,sub=1); o.scale=(s,s*.78,s); o.location=l;o.rotation_euler=rot
    q=bola((0,0,0),.52,k,4,(1,1.12,.42)); q.parent=o; q.location=(0,0,.08)
def daun(l,sz,m,rot=(0,0,0)):
    V=[];F=[];n=10
    for i in range(n+1):
        t=i/n; w=math.sin(t*math.pi)**.75*.32; V+=[(-w,t-.5,.06*math.sin(t*3)+.06),(0,t-.5,.06*math.sin(t*3)),(w,t-.5,.06*math.sin(t*3)+.06)]
    for i in range(n): a=i*3; F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); o.location=l;o.rotation_euler=rot;o.scale=(sz,sz,sz); fin(o,m,smooth=True,sub=1); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.03; return o
def udang(l,rz,s=.3,rx=0):
    m=mat('ud','#ff7a3c',.3,coat=.5); e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e)
    for i in range(9):
        a=i*.42; q=s*(.36-.024*i); o=bola((s*math.cos(a),s*math.sin(a),0),q,m,2,(1,1,1)); o.parent=e
        if i%2: o2=bola((s*math.cos(a+.2),s*math.sin(a+.2),0),q*.99,mat('ud2','#ffc09a',.3),2); o2.parent=e
    for d in(-.2,.2): o=bola((s*math.cos(3.75),s*math.sin(3.75)-d*.3,0),s*.2,mat('ud3','#e84a1c',.3),2,(1.4,.5,.25)); o.parent=e; o.rotation_euler=(0,0,d*2)
    e.location=l; e.rotation_euler=(rx,0,rz)
def timun(l,rot=(0,0,0),r=.27): 
    o=cyl((0,0,0),r,.06,mat('tm','#2f7d32',.4),v=40); q=cyl((0,0,.012),r*.9,.06,mat('tm2','#cdeea6',.35),v=40); q.parent=o
    for i in range(7): b=bola((r*.45*math.cos(i*.9),r*.45*math.sin(i*.9),.045),.026,mat('tm3','#f3fbd8',.4),1,(1.5,.7,.4)); b.parent=o; b.rotation_euler=(0,0,i*.9)
    o.location=l;o.rotation_euler=rot
def paha(l,rot,s=1):
    m=mat('ay','#c4671c',.42,coat=.35); o=putar([(0,-.62),(.2,-.6),(.4,-.42),(.46,-.15),(.38,.15),(.2,.42),(.11,.62),(.09,.72),(0,.73)],m,seg=48,sub=2); bpy.context.view_layer.objects.active=o
    for q in list(o.modifiers): bpy.ops.object.modifier_apply({'object':o} if False else {},modifier=q.name) if False else None
    q=o.modifiers.new('d','DISPLACE'); t=bpy.data.textures.new('dt','CLOUDS'); t.noise_scale=.09; q.texture=t; q.strength=.11
    b=cyl((0,0,.86),.065,.34,mat('tg','#fff3dd',.5),v=16); b.parent=o; c=bola((0,0,1.04),.1,mat('tg','#fff3dd',.5),2,(1.25,.8,.9)); c.parent=o
    o.location=l;o.rotation_euler=rot;o.scale=(s,)*3
def ais(n,r,z0,z1):
    m=lut('ai','#f3fbff',.62)
    for i in range(n): box((R.uniform(-r,r),R.uniform(-r,r),R.uniform(z0,z1)),(.3,.3,.3),m,rot=(R.random()*3,R.random()*3,R.random()*3),bev=.05)
def gelas(cair,h=1.9,r=.62,r0=.48,isi=.86,rough=.12):
    S.cycles.film_transparent_glass=True
    kc=lut('gl','#ffffff',.16); q=putar([(r0+.02,.0),(r0+.05,.03),(r+.03,h-.03),(r+.035,h+.01),(r+.01,h)],kc)
    zi=.1+(h-.1)*isi; ri=r0+(r-r0)*isi-.02; putar([(0,.09),(r0-.03,.09),(ri,zi),(ri-.03,zi+.02),(0,zi+.02)],mat('cr',cair,rough,coat=.4)); return zi,ri
def straw(c,l=(.2,.1,1.5),rot=(.18,.2,0),h=2.3): cyl(l,.055,h,mat('st',c,.3),rot=rot,v=20)
F={}
Z=1
def f(n):
    def d(g): F[n]=g; return g
    return d
@f('mi-kuah')
def _():
    mula(); mangkuk('#c9281f','#ffe3a0'); kuah(1.13,.58,mat('ku','#d9791f',.08,coat=1)); mi(70,.032,.98,.6,mat('mi','#ffd873',.35,coat=.3),.2)
    telur((.42,-.38,.84),(.25,.2,.4)); telur((.05,-.62,.8),(.35,0,-.5)); g=mat('sy','#3c9a35',.45)
    for i in range(6): daun((-.55+R.uniform(-.16,.16),.1+R.uniform(-.2,.2),.84+i*.02),.62,g,(R.uniform(-.3,.3),R.uniform(-.3,.3),R.random()*6))
    dg=mat('dg','#8a4a2c',.4,coat=.3)
    for i in range(4): nz(cyl((.28+i*.16,.5-i*.13,.84+i*.03),.3,.07,dg,rot=(.3,.25,i*.5),v=40,bev=.02),.03,4)
    for i in range(26): a=R.random()*6.28;q=R.uniform(.1,.95); cyl((q*math.cos(a),q*math.sin(a),.84+R.uniform(0,.05)),.045,.05,mat('db','#7ed957',.4),rot=(R.random(),R.random(),0),v=14)
@f('nasi-lemak')
def _():
    mula(ke=.35); dp=mat('dp','#2f8f3a',.35,coat=.3); o=cyl((0,0,.05),1.75,.05,dp,v=64,smooth=False); o.scale=(1,.8,1); o.rotation_euler=(0,0,.25)
    for i in range(-7,8): box((i*.22,0,.082),(.018,2.3*(1-(i*.22/1.75)**2)**.5,.012),mat('dp2','#58b552',.4),rot=(0,0,.25),bev=0) if abs(i)<6 else None
    ns=mat('ns','#fffdf5',.5); nz(bola((-.1,.18,.1),.86,ns,4,(1,1,.72)),.05,3); 
    base=cyl((0,0,0),.028,.13,ns,v=8,bev=.0); base.hide_render=True; me=base.data
    for i in range(1500):
        a=R.random()*6.28;c=R.random()**.7; q=.87*math.sin(c*1.52); z=.1+.72*.87*math.cos(c*1.52); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o); o.location=(-.1+q*math.cos(a),.18+q*math.sin(a),z+.012); o.rotation_euler=(R.random()*3,R.random()*3,R.random()*3)
    nz(bola((.62,-.5,.16),.42,mat('sb','#a3160c',.18,coat=1),4,(1.2,.95,.55)),.12,4); 
    for i in range(9): bola((.62+R.uniform(-.3,.3),-.5+R.uniform(-.25,.25),.36+R.uniform(-.03,.03)),.045,mat('sb2','#d8361c',.2,coat=1),2)
    telur((-.35,-.72,.3),(.5,0,.3),.36); timun((-.98,-.42,.2),(.5,-.3,0)); timun((-1.16,-.2,.24),(.5,-.4,0)); timun((-.82,-.62,.16),(.4,-.2,0)); paha((.98,.36,.42),(1.25,.3,-.9),.78)
    for i in range(16): bola((.05+R.uniform(-.24,.24),-.95+R.uniform(-.1,.16),.13+R.random()*.08),.075,mat('kc','#b8622e',.35,coat=.4),2,(1.35,.9,.9))
    for i in range(12): tali([(1.05+R.uniform(-.2,.25),-.35+R.uniform(-.2,.2),.14+R.random()*.1),(1.2+R.uniform(-.2,.2),-.2+R.uniform(-.25,.2),.18+R.random()*.1)],.035,mat('ib','#9c7a4a',.35,coat=.4))
@f('roti-canai')
def _():
    mula(ke=.3); pinggan(jalur='#d23a2a'); m=mat('rc','#e8b25c',.45,coat=.15); m2=mat('rc2','#b8701f',.5)
    for k,(x,y,z) in enumerate([(-.28,.12,.16),(-.12,-.1,.42)]):
        for j in range(5):
            r=.92-j*.15; o=putar([(max(0,r-.17),0),(r-.09,.1),(r,.02),(r-.09,-.05)],m if (j+k)%2 else mat('rc3','#f3cb80',.45),seg=60); nz(o,.09,2.2); o.location=(x,y,z+j*.045)
        nz(bola((x,y,z+.24),.2,m,3,(1,1,.4)),.05,4)
        for i in range(26): a=R.random()*6.28;q=R.uniform(.15,.85); o=bola((x+q*math.cos(a),y+q*math.sin(a),z+.25-.2*q),.075,m2,2,(1.5,.9,.28))
    putar([(0,0),(.26,0),(.44,.3),(.47,.31),(.45,.27),(.28,.05),(0,.05)],mat('mk','#fff',.15,coat=.6),l=(.98,-.55,.2)); cyl((.98,-.55,.44),.41,.03,mat('dl','#e0901c',.12,coat=1))
    for i in range(12): a=R.random()*6.28;q=R.random()*.32; bola((.98+q*math.cos(a),-.55+q*math.sin(a),.46),.05,mat('dl2','#f4b940',.35,coat=.6),2)
    daun((.98,-.55,.5),.26,mat('dk','#2f8f3a',.4),(0,0,.8))
@f('laksa')
def _():
    mula(); mangkuk('#1f6f8b','#ffffff'); kuah(1.13,.58,mat('ku','#c8541c',.08,coat=1)); mi(34,.062,.95,.6,mat('mi','#fff6e6',.3,coat=.4),.2,pj=8); g=mat('pd','#2c8a3a',.4)
    for i in range(9): daun((R.uniform(-.35,.25),R.uniform(-.1,.45),.9+R.random()*.08),.42,g,(R.uniform(-.4,.4),R.uniform(-.4,.4),R.random()*6))
    for i in range(12): box((R.uniform(.25,.75),R.uniform(-.55,.1),.84+R.random()*.08),(.2,.2,.1),mat('nn','#ffd23b',.35,coat=.3),rot=(R.random(),R.random(),R.random()),bev=.03)
    for i in range(9): putar([(.15,0),(.17,.02),(.19,0),(.17,-.02)],mat('bw','#c0397f',.3,coat=.3),l=(R.uniform(-.7,-.2),R.uniform(-.65,-.2),.84+R.random()*.08),rot=(R.uniform(-.5,.5),R.uniform(-.5,.5),0),seg=30)
    timun((.1,-.72,.82),(.5,.1,0),.22); timun((-.12,-.78,.8),(.6,.1,0),.22)
    for i in range(5): tali([(R.uniform(-.2,.4),-.35+i*.05,.88),(R.uniform(.1,.5),-.3+i*.05,.95),(R.uniform(.3,.7),-.2,.86)],.03,mat('cl','#e01e1e',.25,coat=.6))
def goreng(c,rata,telurnya):
    mula(ke=.35); pinggan('#fff',jalur='#1f6f3c'); mi(95 if not rata else 46,.036 if not rata else .012,1.02,.14,mat('mg',c,.32,coat=.4),.62,rata=.085 if rata else None,pj=8)
@f('kuey-teow')
def _():
    goreng('#c98a4a',True,0)
    for x,y,z,a in[(-.35,-.42,.68,.4),(.3,-.35,.74,2.2),(.02,.1,.86,4.2),(.62,.05,.6,1)]: udang((x,y,z),a,.27,.5)
    for i in range(24): tali([(q:=R.uniform(-.8,.8),w:=R.uniform(-.8,.6),h:=.8-.5*(q*q+w*w)),(q+R.uniform(-.25,.25),w+R.uniform(-.2,.2),h+.08),(q+R.uniform(-.3,.3),w+R.uniform(-.3,.3),h)],.028,mat('tg','#fffbe8',.3,coat=.4))
    for i in range(16): tali([(q:=R.uniform(-.8,.8),w:=R.uniform(-.8,.6),h:=.82-.5*(q*q+w*w)),(q+R.uniform(-.25,.25),w+R.uniform(-.25,.25),h+.03)],.03,mat('kc','#3fa23a',.4))
@f('mee-goreng')
def _():
    goreng('#e8a02c',False,1); telur((-.1,.02,.84),(.1,0,.3),.42); timun((.95,-.6,.36),(.6,.2,0)); timun((.78,-.8,.32),(.6,.1,0)); 
    o=bola((-.92,-.6,.4),.26,mat('lm','#57b52f',.35,coat=.5),4,(1,1,.55)); q=cyl((-.92,-.6,.44),.235,.03,mat('lm2','#dff59a',.3,coat=.4)); q.rotation_euler=(.25,0,0)
    for i in range(20): tali([(q:=R.uniform(-.8,.8),w:=R.uniform(-.8,.6),h:=.84-.5*(q*q+w*w)),(q+R.uniform(-.25,.25),w+R.uniform(-.25,.25),h+.03)],.03,mat('cl','#e0351e' if i%2 else '#3fa23a',.35))
@f('ayam-goreng')
def _():
    mula(ke=.45); pinggan('#ffd64f'); 
    for l,r,s in[((-.5,-.1,.42),(1.45,.1,.5),.95),((.5,-.05,.42),(1.45,-.1,-.6),.95),((0,.35,.5),(1.3,.2,2.6),.9),((.02,-.15,.92),(1.35,0,.1),.92)]: paha(l,r,s)
    for i in range(3): daun((.95-i*.1,-.75-i*.05,.3),.5,mat('sl','#6cc24a',.4),(.4,0,i*.9))
@f('burger')
def _():
    mula(ke=.75,jarak=6.6); r=mat('rt','#d98a34',.34,coat=.35); putar([(0,0),(.95,0),(1.05,.08),(1.04,.24),(.95,.32),(0,.32)],r); 
    m=mat('sl','#79c843',.4); 
    def hiasan(z,m,R0,amp,n):
        V=[];Fz=[];N=120
        for i in range(N): a=i/N*6.283; V+=[(0.4*math.cos(a),.4*math.sin(a),z),((R0+.05*math.sin(a*n))*math.cos(a),(R0+.05*math.sin(a*n))*math.sin(a),z+amp*math.sin(a*n*1.7))]
        for i in range(N): j=(i+1)%N; Fz.append((i*2,i*2+1,j*2+1,j*2))
        me=bpy.data.meshes.new('h'); me.from_pydata(V,[],Fz); o=bpy.data.objects.new('h',me); bpy.context.collection.objects.link(o); fin(o,m,smooth=True); o.modifiers.new('s','SOLIDIFY').thickness=.04
    nz(putar([(0,.4),(1.02,.4),(1.12,.5),(1.12,.62),(1.02,.72),(0,.72)],mat('dg','#5a2c18',.5,coat=.3),sub=1),.05,5); k=mat('kj','#ffb81f',.3,coat=.3); o=box((0,0,.76),(1.75,1.75,.05),k,rot=(0,0,.6),bev=.02)
    for a in range(4): b=box((1.12*math.cos(.6+.785+a*1.57),1.12*math.sin(.6+.785+a*1.57),.66),(.34,.34,.045),k,rot=(0,0,.6),bev=.02); b.rotation_euler=(.0,0,.6)
    for a in(0,2.1,4.2): cyl((.45*math.cos(a),.45*math.sin(a),.84),.52,.1,mat('to','#e2311d',.25,coat=.6),bev=.03)
    hiasan(.95,m,1.16,.07,9); hiasan(1.0,mat('sl2','#a4dd5e',.4),1.1,.06,11); 
    putar([(0,1.04),(.95,1.04),(1.07,1.12),(1.08,1.26),(.98,1.5),(.75,1.7),(.4,1.82),(0,1.86)],r)
    for i in range(70): a=R.random()*6.28;t=R.random()**.6*1.05; q=1.0*math.sin(t); z=1.17+.7*math.cos(t); o=bola((q*math.cos(a),q*math.sin(a),z),.04,mat('bj','#fff2cf',.4),2,(1,.65,.5)); o.rotation_euler=(t,0,a+1.57)
@f('teh-tarik')
def _():
    mula(ke=.85,jarak=6); z,r=gelas('#c98246',1.7,.72,.66,.8); 
    for i in range(330): a=R.random()*6.28;q=R.random()**.5*(r-.05); bola((q*math.cos(a),q*math.sin(a),z+.05+.1*(1-(q/r)**2)),R.uniform(.03,.085),mat('bh','#f7dfbd',.35,coat=.3),2)
    kc=lut('gt','#ffffff',.42); putar([(r-.0,1.69),(r+.03,1.72),(r+.05,1.69),(r+.03,1.67)],mat('bb','#ffffff',.1)); tali([(.7,0,1.35),(1.12,0,1.3),(1.18,0,.85),(1.05,0,.5),(.68,0,.42)],.075,kc)
@f('kopi-o')
def _():
    mula(ke=.5,jarak=6); putar([(0,.02),(.7,.02),(1.35,.2),(1.38,.23),(1.3,.22),(.7,.07),(0,.07)],mat('pr','#fffdf6',.12,coat=.7)); putar([(1.12,.165),(1.24,.196),(1.24,.206),(1.12,.175)],mat('hj','#1f7a4d',.2))
    putar([(0,.1),(.42,.1),(.46,.16),(.72,.5),(.84,.98),(.875,.99),(.85,.94),(.7,.45),(0,.2)],mat('pr','#fffdf6',.12,coat=.7)); putar([(.755,.6),(.815,.84),(.825,.84),(.765,.6)],mat('hj','#1f7a4d',.2)); cyl((0,0,.86),.79,.03,mat('kp','#1d0b05',.05,coat=1)); tali([(.8,0,.82),(1.16,0,.8),(1.12,0,.45),(.66,0,.4)],.06,mat('pr','#fffdf6',.12,coat=.7))
    for i in range(24): a=R.random()*6.28; bola((.72*math.cos(a),.72*math.sin(a),.88),R.uniform(.02,.045),mat('bb','#7a4a26',.2),2)
    cyl((-.95,-.55,.27),.045,1.1,mat('sd','#d8dde0',.15,1),rot=(1.5,.0,-.9),v=16)
def sejuk(c,w,ekstra=None,ice=9):
    mula(ke=1.12,jarak=8.6); z,r=gelas(c,2.05,.68,.5,.86); ais(ice,.3,z-.0,z+.2); putar([(r-.02+.09,2.04),(r+.12,2.07),(r+.14,2.04),(r+.12,2.02)],mat('bb','#ffffff',.1)); straw(w,(.22,.14,1.75),(.12,.2,0),2.4); return z,r
@f('bandung')
def _():
    z,r=sejuk('#ff6f9f','#ffffff'); bola((-.62,-.3,2.02),.01,mat('x','#fff'),1)
@f('milo-ais')
def _():
    z,r=sejuk('#7a4524','#1f8a4c',ice=5); nz(bola((-.12,-.08,z+.06),.4,mat('sk','#4a2412',.9),4,(1.1,1.1,.5)),.08,7)
@f('jus-oren')
def _():
    z,r=sejuk('#ff9a1c','#2f9e55'); o=cyl((-.62,-.08,2.05),.42,.08,mat('or','#ff8a00',.4),rot=(1.45,0,.25),v=48,bev=.02); q=cyl((0,0,.0),.36,.1,mat('or2','#ffc04a',.3,coat=.5),v=48); q.parent=o
    for i in range(8): b=box((0,0,.052),(.7,.02,.004),mat('or3','#fff0c8',.4),bev=0); b.parent=o; b.rotation_euler=(0,0,i*.3927)
@f('air-mineral')
def _():
    mula(ke=1.05,jarak=7.6); S.cycles.film_transparent_glass=True; g=lut('bt','#a9defa',.62)
    putar([(0,0),(.5,0),(.56,.08),(.56,.5),(.52,.56),(.56,.62),(.52,.68),(.56,.74),(.56,1.4),(.42,1.72),(.22,1.9),(.2,2.02),(0,2.02)],g); putar([(.567,.8),(.567,1.35),(.572,1.35),(.572,.8)],mat('lb','#1673d6',.3)); putar([(.574,.98),(.574,1.12),(.578,1.12),(.578,.98)],mat('lb2','#fff',.3)); cyl((0,0,2.1),.23,.2,mat('pn','#1673d6',.35),bev=.03)
@f('cendol')
def _():
    mula(ke=.6); mangkuk('#fff','#2f9e55',1.2,.72); kuah(1.06,.52,mat('sn','#fff6e8',.15,coat=.6)); nz(bola((0,.05,.5),.86,mat('as','#f7fdff',.55),5,(1,1,.85)),.09,7)
    for i in range(46): a=R.random()*6.28;t=R.uniform(.25,1.35);q=.9*math.sin(t);z=.5+.76*math.cos(t); tali([(q*math.cos(a),q*math.sin(a),z+.03),(q*math.cos(a+.2),q*math.sin(a+.2),z+.05),((q+.1)*math.cos(a+.38),(q+.1)*math.sin(a+.38),z-.08)],.045,mat('cn','#47c24a',.2,coat=.7))
    gm=mat('gm','#5a2408',.06,coat=1)
    for i in range(9): a=i*.7; tali([(0,.05,1.27),(.35*math.cos(a),.05+.35*math.sin(a),1.17),(.7*math.cos(a+.12),.05+.7*math.sin(a+.12),.9),(.9*math.cos(a+.1),.05+.9*math.sin(a+.1),.6)],.07,gm)
    bola((0,.05,1.22),.3,gm,3,(1,1,.35))
    for i in range(14): a=R.uniform(3.6,5.6); q=R.uniform(.7,1.0); bola((q*math.cos(a),q*math.sin(a),.62+R.random()*.1),.09,mat('kg','#7a1f24',.2,coat=.8),2,(1.4,.9,.9))
@f('pisang-goreng')
def _():
    mula(ke=.4); pinggan('#2f6f8f'); m=mat('ps','#e09a2c',.5,coat=.15); t=bpy.data.textures.new('dt','CLOUDS'); t.noise_scale=.07
    for l,r in[((-.1,-.62,.3),.3),((.05,-.12,.3),-.2),((-.05,.42,.3),.2),((0,-.36,.62),-.35),((.05,.16,.64),.3)]:
        c=tali([(-.62,0,0),(-.2,.12,.05),(.25,.12,.05),(.66,0,0)],.2,m); c.location=l;c.rotation_euler=(0,0,r*.6); c.data.resolution_u=20; c.data.bevel_resolution=10; c.data.use_fill_caps=False
        for x in(-.62,.66): b=bola((x,0,0),.2,m,4); b.parent=c; q=b.modifiers.new('d','DISPLACE');q.texture=t;q.strength=.14
        bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active=c; bpy.ops.object.convert(target='MESH'); q=c.modifiers.new('d','DISPLACE');q.texture=t;q.strength=.14
        for i in range(16): b=bola((R.uniform(-.7,.7),R.uniform(-.12,.28),R.uniform(-.05,.2)),R.uniform(.03,.07),mat('rm','#f6c25a',.5),2); b.parent=c
@f('kuih')
def _():
    mula(ke=.35); dp=mat('dp','#2f8f3a',.35,coat=.3); o=cyl((0,0,.05),1.6,.05,dp,v=64); o.scale=(1,.78,1)
    def lapis(l,rz,C):
        for i,c in enumerate(C): box((l[0],l[1],.12+i*.095),(.72,.72,.1),mat('k'+c,c,.3,coat=.5),rot=(0,0,rz),bev=.015)
    lapis((-.72,.22,0),.3,['#e5457a','#fff3e6']*3+['#e5457a']); lapis((.62,.38,0),-.25,['#fffaf0','#fffaf0','#2f9e55','#2f9e55','#2f9e55']); lapis((.05,-.55,0),.1,['#f4c542','#fff','#f4c542','#fff','#f4c542'])
    for l in[(.98,-.42),(1.22,-.02)]:
        nz(bola((*l,.28),.24,mat('od','#5cb84a',.45),4),.01,3)
        for i in range(90): a=R.random()*6.28;t=R.random()*1.8; b=box((l[0]+.25*math.sin(t)*math.cos(a),l[1]+.25*math.sin(t)*math.sin(a),.28+.25*math.cos(t)),(.09,.02,.02),mat('kl','#fffdf6',.6),rot=(R.random()*3,R.random()*3,R.random()*3),bev=0)
@f('aiskrim')
def _():
    mula(ke=.75,jarak=6.4); mangkuk('#ffd64f',None,.95,.7); t=bpy.data.textures.new('dt','CLOUDS'); t.noise_scale=.16
    for l,c in[((-.36,-.22,.86),'#ff8fb3'),((.4,-.2,.86),'#7a4326'),((.02,.32,.92),'#fff2d2'),((.02,-.08,1.36),'#9be0b4')]:
        o=bola(l,.46,mat('i'+c,c,.45,coat=.2),5); q=o.modifiers.new('d','DISPLACE');q.texture=t;q.strength=.09; putar([(.3,-.3),(.46,-.28),(.52,-.34),(.44,-.4),(.3,-.4)],mat('i'+c,c,.45),l=l,seg=40)
    bola((.02,-.08,1.9),.15,mat('cr','#d3122a',.12,coat=1),4); tali([(.02,-.08,2.02),(.08,-.05,2.2),(.2,0,2.3)],.018,mat('tk','#4a7a2c',.4))
    for i in range(34): a=R.random()*6.28;h=R.random()*1.1; box((.02+.47*math.sin(h)*math.cos(a),-.08+.47*math.sin(h)*math.sin(a),1.36+.47*math.cos(h)),(.09,.028,.028),mat('sp'+str(i%4),['#ff4f7b','#ffd23b','#3aa7ff','#fff'][i%4],.3),rot=(R.random()*3,R.random()*3,R.random()*3),bev=.01)
    for s in(-.12,.12): cyl((.62+s,.42,1.25),.05,1.1,mat('wf','#d8943a',.6),rot=(-.35,.4,0),v=16)
import cv2
MINUM=0
def kemas(p):
    a=cv2.imread(p,-1)
    if MINUM: a[:,:,3]=cv2.bilateralFilter(cv2.medianBlur(a[:,:,3],5),7,40,4)
    a=a.astype(np.float32); al=a[:,:,3]/255; h,w=al.shape; b=min(.5,float(np.median(np.r_[al[0],al[:,0],al[:,-1],al[-1]]))+.04); gelap=a[:,:,:3].max(2)<14
    y,x=np.mgrid[0:h,0:w]; e=np.minimum.reduce([x,y,w-1-x,h-1-y])/(w*.12); al2=np.clip((al-b)/(1-b),0,1)*np.clip(e,0,1); al=np.where(gelap,al2*.8,al); a[:,:,3]=al*255; a=a.clip(0,255).astype(np.uint8)
    cv2.imwrite(p.replace('.png','.webp'),a,[cv2.IMWRITE_WEBP_QUALITY,86])
ZM={'nasi-lemak':.88,'roti-canai':.9,'kopi-o':.86,'pisang-goreng':.92,'kuey-teow':.93,'mee-goreng':.93,'kuih':.93,'ayam-goreng':.93}
if __name__=='__main__':
    for n in ID or F:
        try: globals()['Z']=ZM.get(n,1); F[n](); MINUM=n in('teh-tarik','bandung','milo-ais','jus-oren','air-mineral'); render(f'{n}.png',W,W,SP*(4 if MINUM else 1),telus=True,pandang='Standard'); kemas(f'{n}.png')
        except Exception as e: import traceback; traceback.print_exc()
