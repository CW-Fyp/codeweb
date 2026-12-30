import sys; from sama import *
from bpy_extras.object_utils import world_to_camera_view as wc
MODE=sys.argv[1]; W=int(os.environ.get('W',640)); SP=int(os.environ.get('SP',24)); X=MODE=='dalam'
S=baru(1)
def ip(x,P):
    for (a,b),(c,d) in zip(P,P[1:]):
        if a<=x<=c: t=(x-a)/(c-a); t=t*t*(3-2*t); return b+(d-b)*t
    return P[0][1] if x<P[0][0] else P[-1][1]
# x+ = depan
TOP=[(-2.15,.86),(-1.95,.98),(-1.2,1.0),(.8,.96),(1.35,.9),(1.9,.78),(2.15,.66)]
BOT=[(-2.15,.42),(-1.9,.28),(1.9,.24),(2.15,.32)]
WD=[(-2.15,.72),(-1.8,.87),(-.9,.9),(.9,.9),(1.7,.87),(2.0,.78),(2.15,.64)]
def loft(xs,sec,m,tutup=True,sub=2):
    n=len(sec(xs[0])); V=[];F=[]
    for x in xs: V+=sec(x)
    for i in range(len(xs)-1):
        for j in range(n): a=i*n+j;b=i*n+(j+1)%n; F.append((a,b,b+n,a+n))
    if tutup: F+=[tuple(range(n))[::-1],tuple((len(xs)-1)*n+j for j in range(n))]
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.validate(); o=bpy.data.objects.new('l',me); bpy.context.collection.objects.link(o); fin(o,m,smooth=True,sub=sub); return o
def holo(n,c,kuat,al):
    x=bpy.data.materials.new(n); x.use_nodes=True; t=x.node_tree; N=t.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); mx=N.new('ShaderNodeMixShader'); e=N.new('ShaderNodeEmission'); tr=N.new('ShaderNodeBsdfTransparent'); lw=N.new('ShaderNodeLayerWeight'); r=N.new('ShaderNodeMath'); r.operation='POWER'; r.inputs[1].default_value=2.8; q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=kuat; q.inputs[2].default_value=al
    lw.inputs[0].default_value=.5; e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=1.15; L=t.links; L.new(lw.outputs['Facing'],r.inputs[0]); L.new(r.outputs[0],q.inputs[0]); L.new(q.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); return x
CAT=holo('cat','#ff8a1e',.5,.012) if X else mat('cat','#f08a00',.28,.35,coat=1)
KACA=holo('kaca','#6fc3ff',.35,.01) if X else mat('kaca','#0a0d12',.04,.1,coat=1)
HIT=holo('hit','#ff8a1e',.25,.01) if X else mat('hit','#111316',.45)
TAY=mat('tay','#0c0d0f',.75); RIM=mat('rim','#c9ced6',.22,1); CKR=mat('ckr','#8d949e',.3,1); KAL=mat('kal','#e01f1f',.3,coat=.6)
def sec(x):
    t,b,w=ip(x,TOP),ip(x,BOT),ip(x,WD); P=[]
    for i in range(20):
        a=i/20*6.28318; c,s=math.cos(a),math.sin(a); y=w*math.copysign(abs(c)**.42,c); z=(t+b)/2+(t-b)/2*math.copysign(abs(s)**.5,s)
        if s>0: y*=1-.1*s**2.5
        P.append((x,y,z))
    return P
xs=[-2.15,-2.1,-1.95,-1.72,-1.5,-1.25,-1,-.7,-.35,0,.35,.7,1,1.25,1.5,1.72,1.92,2.08,2.15]
bd=loft(xs,sec,CAT); bd.data.materials.append(HIT)
WX=(-1.3,1.32); potong=[]
for wx in WX:
    for sy in(-1,1):
        c=cyl((wx,sy*.8,.36),.43,.62,HIT,rot=(1.5708,0,0),v=64); potong.append(c); c.hide_render=True; c.display_type='WIRE'
        q=bd.modifiers.new('b','BOOLEAN'); q.operation='DIFFERENCE'; q.object=c; q.solver='EXACT'
# kabin: kaca + bumbung + tiang
RF=[(-1.72,1.0),(-1.35,1.24),(-.85,1.4),(-.2,1.45),(.3,1.38),(.72,1.2),(1.1,.96)]
def kab(k,dz=0):
    def f(x):
        t=ip(x,RF)+dz; w0=.8*k; w1=(.8-.42*max(0,t-.93)/.5)*k; return [(x,-w0,.9),(x,-(w0+w1)/2-.012,(.9+t)/2),(x,-w1,t-.05),(x,-w1*.82,t),(x,0,t+.015),(x,w1*.82,t),(x,w1,t-.05),(x,(w0+w1)/2+.012,(.9+t)/2),(x,w0,.9)]
    return f
loft([-1.72,-1.6,-1.35,-1.1,-.85,-.5,-.2,.05,.3,.55,.72,.9,1.1],kab(1),KACA)
loft([-1.0,-.9,-.6,-.2,.1,.26],lambda x:[p for p in [(x,-.5,ip(x,RF)-.028),(x,-.44,ip(x,RF)+.012),(x,0,ip(x,RF)+.03),(x,.44,ip(x,RF)+.012),(x,.5,ip(x,RF)-.028),(x,0,ip(x,RF)-.05)]],CAT)
def tiub(P,r,m):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; s=c.splines.new('BEZIER'); s.bezier_points.add(len(P)-1); c.use_fill_caps=True
    for b,p in zip(s.bezier_points,P): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    c.bevel_depth=r; c.bevel_resolution=4; c.resolution_u=16; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
for sy in(-1,1):
    f=lambda x,z:(x,sy*(.8-.42*max(0,z-.93)/.5+.006),z)
    tiub([f(1.02,.95),f(.72,1.17),f(.3,1.35),f(-.2,1.42),f(-.85,1.37),f(-1.35,1.2),f(-1.66,1.0)],.032,CAT); tiub([f(-.32,.93),f(-.34,1.18),f(-.36,1.4)],.036,HIT)
    tiub([(-1.6,sy*.842,.955),(-.4,sy*.857,.95),(.95,sy*.845,.93)],.014,RIM if not X else HIT)
    for x in(-.34,.88,-1.14): tiub([(x,sy*.905,.36 if x!=-1.14 else .72),(x,sy*.911,.62 if x!=-1.14 else .8),(x,sy*.865,.93)],.0045,mat('gr','#1a0d00',.8))
    for x in(-.2,-1.0): box((x+.02,sy*.905,.8),(.19,.035,.03),RIM if not X else HIT,bev=.012)
    q=bola((.86,sy*.97,1.0),.1,CAT,3,(.75,1,.72)); cyl((.86,sy*.87,.96),.02,.16,HIT,rot=(1.57,0,0),v=10); box((0,sy*.9,.3),(2.0,.06,.07),HIT,bev=.03)
    # lampu
    L=box((1.98,sy*.56,.68),(.2,.34,.12),mat('lp','#0b0c0e',.05,coat=1),rot=(0,.25,sy*.5),bev=.05); box((2.07,sy*.53,.69),(.03,.3,.028),mat('ld','#fff6e0',.3,e=26),rot=(0,.1,sy*.5),bev=.01); bola((2.0,sy*.63,.66),.045,mat('ld2','#fff6e0',.3,e=16),3)
    box((-2.1,sy*.55,.8),(.06,.42,.07),mat('bl','#ff2010',.3,e=8),rot=(0,0,-sy*.32),bev=.02)
box((2.13,0,.52),(.08,.86,.2),mat('gl','#08090b',.35),bev=.05); [box((2.175,0,.45+i*.05),(.012,.8,.012),RIM,bev=.004) for i in range(4)]; box((2.1,0,.32),(.12,.98,.06),HIT,bev=.03); bola((2.175,0,.66),.055,RIM,3,(.3,1,1))
# roda
for wx in WX:
    for sy in(-1,1):
        o=putar([(.24,-.12),(.33,-.125),(.365,-.1),(.375,-.04),(.375,.04),(.365,.1),(.33,.125),(.24,.12)],TAY,l=(wx,sy*.79,.375),rot=(1.5708,0,0),seg=72)
        putar([(.2,-.09),(.25,-.115),(.262,-.11),(.25,-.06),(.24,.1),(.23,.1),(.235,-.06),(.2,-.09)],RIM,l=(wx,sy*.79,.375),rot=(1.5708*(1 if sy<0 else -1),0,0) if 0 else (1.5708,0,0),seg=72)
        ys=sy*.885
        for k in range(5):
            a=k*1.2566+.3
            for d in(-.13,.13): box((wx+.13*math.cos(a+d),ys,.375+.13*math.sin(a+d)),(.24,.026,.03),RIM,rot=(0,-a-d*.3,0),bev=.008)
        cyl((wx,ys,.375),.045,.04,CKR,rot=(1.5708,0,0),bev=.008); cyl((wx,sy*.79,.375),.185,.025,CKR,rot=(1.5708,0,0),v=64); box((wx-.13,sy*.8,.44),(.11,.09,.17),KAL,rot=(0,.4,0),bev=.02)
if X:
    AL=mat('al','#c3c9d1',.32,.9); AL2=mat('al2','#7f8792',.38,.9); HT=mat('ht','#1b1e23',.5); KU=mat('ku','#ffc400',.4,e=.25); BI=mat('bi','#2f9bff',.35,e=.5); ME=mat('me','#ff4a2e',.4,e=.4); HJ=mat('hj','#39d98a',.4,e=.35)
    box((1.42,.02,.56),(.5,.52,.34),AL2,bev=.03); box((1.42,.02,.77),(.42,.4,.12),AL,bev=.03); box((1.42,.02,.85),(.34,.24,.05),ME,bev=.015)
    for i in range(4): cyl((1.27+i*.1,-.2,.74),.028,.2,AL,rot=(.9,0,0),v=16); tiub([(1.27+i*.1,-.24,.68),(1.27+i*.1,-.36,.6),(1.3+i*.03,-.36,.44)],.026,AL2)
    for z,x in((.5,1.7),(.68,1.7)): cyl((x,.0,z),.085,.04,HT,rot=(0,1.57,0)); cyl((x,.18,z-.05),.055,.04,AL,rot=(0,1.57,0))
    cyl((1.5,-.36,.4),.055,.13,KU,bev=.01); box((1.38,-.02,.4),(.4,.4,.1),AL2,bev=.03)
    box((1.18,.5,.72),(.24,.2,.2),HT,bev=.015); box((1.18,.5,.83),(.24,.2,.02),BI,bev=.005); [cyl((1.1+i*.16,.5,.86),.02,.04,ME if i else AL,v=14) for i in range(2)]
    box((1.12,-.5,.72),(.26,.22,.14),HT,bev=.02); box((1.12,-.5,.8),(.24,.2,.02),HJ,bev=.006); tiub([(1.24,-.45,.72),(1.38,-.3,.86),(1.42,-.12,.85)],.045,HT)
    box((1.93,0,.52),(.05,.9,.3),AL2,bev=.01); [box((1.96,0,.39+i*.024),(.008,.88,.006),AL,bev=0) for i in range(12)]; putar([(.0,0),(.15,0),(.15,.02),(0,.02)],HT,l=(1.88,.2,.52),rot=(0,1.57,0)); 
    cyl((1.68,.3,.42),.075,.16,BI,rot=(0,1.57,0),bev=.01); tiub([(1.68,.34,.46),(1.4,.62,.62),(1.0,.6,.86),(.86,.3,.88)],.017,BI); tiub([(1.9,.4,.6),(1.75,.42,.5),(1.68,.3,.46)],.017,BI); box((.86,.05,.86),(.2,1.1,.14),HT,bev=.05); [cyl((.76,y,.88),.05,.02,BI,rot=(0,1.57,0),v=24) for y in(-.45,-.08,.08,.45)]
    cyl((1.0,.02,.46),.17,.4,AL2,rot=(0,1.57,0),r2=.1,bev=.02); cyl((-.1,.02,.38),.03,1.9,AL,rot=(0,1.57,0)); bola((-1.3,.02,.38),.14,AL2,3); cyl((-1.3,0,.375),.03,1.4,AL,rot=(1.57,0,0)); cyl((1.32,0,.375),.03,1.4,AL,rot=(1.57,0,0))
    tiub([(1.3,-.36,.44),(1.0,-.36,.3),(.2,-.3,.27),(-.8,-.3,.27),(-1.5,-.42,.3),(-1.75,-.45,.32)],.034,AL); cyl((.4,-.3,.27),.075,.34,AL,rot=(0,1.57,0),bev=.03); cyl((-1.8,-.4,.32),.1,.42,AL,rot=(1.57,0,0),bev=.03); cyl((-2.1,-.5,.32),.04,.2,AL,rot=(0,1.57,0))
    box((-1.0,.2,.36),(.5,.6,.16),mat('tk','#3a4048',.5),bev=.05)
    for wx in WX:
        for sy in(-1,1):
            P=[(wx-.02+.07*math.cos(i*.7),sy*.6+.07*math.sin(i*.7)-sy*.0,.45+i*.0075) for i in range(52)]; tiub(P,.013,KU); cyl((wx-.02,sy*.6,.62),.03,.42,AL,v=16)
    J=mat('jk','#2a2f37',.7)
    for x,y in((.12,-.38),(.12,.38)): box((x,y,.55),(.5,.46,.16),J,bev=.06); box((x-.27,y,.86),(.14,.44,.58),J,rot=(0,-.2,0),bev=.06); box((x-.36,y,1.2),(.09,.24,.15),J,rot=(0,-.2,0),bev=.04)
    box((-.85,0,.55),(.5,1.1,.16),J,bev=.06); box((-1.14,0,.86),(.14,1.1,.56),J,rot=(0,-.25,0),bev=.06); putar([(.16,-.014),(.176,0),(.16,.014),(.146,0)],HT,l=(.6,.38,.92),rot=(0,-1.1,0),seg=40)
# studio
lt=mat('lt','#0d0f13',.22,.0,coat=.3); box((0,0,-.02),(60,60,.04),lt,bev=0); 
if not X:
    for l,e,s,c in[((.5,-4.5,3.6),420,3.4,(1,.93,.85)),((3.6,2.8,3.2),260,2.6,(.75,.86,1)),((-3.4,-1,3.8),240,2.4,(1,.8,.6)),((0,0,4.6),300,3.2,(1,1,1))]: lampu(l,e,s,c,(0,0,.5))
else:
    for l,e,s,c in[((2.5,-4,3.6),520,3,(1,.93,.85)),((3.6,2.8,3.2),260,2.6,(.6,.8,1)),((1,0,4.6),420,3.2,(1,1,1))]: lampu(l,e,s,c,(0,0,.5))
dunia('#1b2029',.6)
cam=kamera((6.3,-5.9,2.35),(.1,0,.52),69); cam.data.clip_end=100
S.render.resolution_x=W; S.render.resolution_y=int(W*.6); bpy.context.view_layer.update()
for n,p in dict(minyak=(1.5,-.36,.42),enjin=(1.42,-.1,.9),angin=(1.12,-.5,.84),tayar=(1.32,-.92,.2),bateri=(1.18,.5,.9),aircond=(.76,-.3,.95),brek=(1.2,-.9,.46),lampu=(2.07,-.5,.7),cuci=(1.6,.1,.88)).items():
    q=wc(S,cam,Vector(p)); print('TITIK',n,round(q.x*100,1),round(100-q.y*100,1))
S.cycles.transparent_max_bounces=24
render(f'kereta-{MODE}.png',W,int(W*.6),SP,pandang='AgX',look='AgX - Medium High Contrast')
