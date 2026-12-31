# Imej templat: jam. Guna: python3 t_jam.py <senarai,imej> <sampel> <folder hasil> [skala]. Perlu bpy 5.x, sama.py dalam folder sama dan fon /tmp/ys.ttf (Young Serif).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sama import *
SP=int(sys.argv[2]); OUT=sys.argv[3]; SK=float(sys.argv[4]) if len(sys.argv)>4 else 1
F=None
def teks(t,l,s,m,rot=0,ex=.006):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=s; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; c.font=F; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=(0,0,rot); c.materials.append(m); return o
def pusar(o,a): o.rotation_euler=(0,0,a); return o
def muka(c1,c2):
    """muka jam bersinar: warna ikut sudut (sunburst)"""
    x=mat('muka',c1,.32,.85); N=x.node_tree.nodes; L=x.node_tree.links; b=next(q for q in N if q.type=='BSDF_PRINCIPLED'); g=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); a=N.new('ShaderNodeMath'); a.operation='ARCTAN2'; m=N.new('ShaderNodeMath'); m.operation='MULTIPLY'; m.inputs[1].default_value=2; si=N.new('ShaderNodeMath'); si.operation='SINE'; r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-1; q=N.new('ShaderNodeMix'); q.data_type='RGBA'; q.inputs[6].default_value=(*lin(c1),1); q.inputs[7].default_value=(*lin(c2),1)
    L.new(g.outputs['Object'],s.inputs[0]); L.new(s.outputs[1],a.inputs[0]); L.new(s.outputs[0],a.inputs[1]); L.new(a.outputs[0],m.inputs[0]); L.new(m.outputs[0],si.inputs[0]); L.new(si.outputs[0],r.inputs[0]); L.new(r.outputs[0],q.inputs[0]); L.new(q.outputs[2],b.inputs['Base Color'])
    return x
MOD=dict(
 subuh=dict(k='#d3d7dc',m=('#0b2450','#2c63b4'),i='#eef2f6',jenis='licin'),
 senja=dict(k='#d99a72',m=('#4a1020','#a03a45'),i='#f3c9a4',jenis='gerigi'),
 rimba=dict(k='#cfd3d6',m=('#07301f','#1f7a50'),i='#f1f4ee',jenis='selam',bz='#0a2a1d'),
 kelam=dict(k='#25272b',m=('#15171a','#3b3f45'),i='#ff8a3c',jenis='krono'),
 gading=dict(k='#e3b96a',m=('#e9dfc9','#fffaf0'),i='#8a6428',jenis='licin'))
def kepala(n):
    d=MOD[n]; k=mat('kes',d['k'],.17 if n!='kelam' else .3,1); ks=mat('kes2',d['k'],.38,1); mk=muka(*d['m']); i=mat('ind',d['i'],.18,1 if n!='kelam' else .2); hit=mat('hitam','#0b0c0e',.4)
    putar([(0,-.34),(.86,-.34),(.98,-.24),(1.03,-.08),(1.03,.04),(1.0,.1)],ks,seg=160)
    j=d['jenis']
    if j=='selam':
        b=mat('bz',d['bz'],.16,.1,coat=1); putar([(1.0,.1),(1.05,.12),(1.05,.17),(1.02,.2)],k,seg=160); putar([(1.02,.2),(.86,.235),(.84,.22)],b,seg=160)
        for a in range(60):
            t=math.pi/2-a*math.pi/30
            if a%5==0 and a%15: pusar(box((.94*math.cos(t),.94*math.sin(t),.222),(.1,.022,.012),i,bev=0),t)
            elif a%5: a<15 and pusar(box((.965*math.cos(t),.965*math.sin(t),.216),(.05,.009,.01),i,bev=0),t)
            elif a: teks(str(a),(.935*math.cos(t),.935*math.sin(t),.222),.115,i,t-math.pi/2)
        bola((0,.94,.225),.032,mat('lum','#eafff2',.4,e=.6),3,(1,1,.4),smooth=True)
        for a in range(90): t=a*math.pi/45; pusar(box((1.05*math.cos(t),1.05*math.sin(t),.15),(.03,.035,.07),k,bev=.008),t)
        rd=.84
    elif j=='gerigi':
        N=140; V=[];Fc=[]
        for a in range(N*2):
            t=a*math.pi/N; r=.018 if a%2 else 0
            V+=[(1.0*math.cos(t),1.0*math.sin(t),.1),((.99-r)*math.cos(t),(.99-r)*math.sin(t),.17-r*.6),((.89-r*.3)*math.cos(t),(.89-r*.3)*math.sin(t),.235-r),(.875*math.cos(t),.875*math.sin(t),.2)]
        for a in range(N*2):
            for q in range(3): u=a*4+q; v=((a+1)%(N*2))*4+q; Fc.append((u,v,v+1,u+1))
        me=bpy.data.meshes.new('g'); me.from_pydata(V,[],Fc); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o); fin(o,k); rd=.875
    else: putar([(1.0,.1),(1.0,.15),(.96,.215),(.92,.23),(.89,.2)],k,seg=160); rd=.89
    putar([(rd,.2),(rd-.012,.075),(rd-.03,.07)],mat('rehaut',d['m'][0],.3,.7),seg=160)
    cyl((0,0,.03),rd,.06,mk,v=160); z=.066
    for a in range(60):
        t=math.pi/2-a*math.pi/30
        if a%5: pusar(box(((rd-.055)*math.cos(t),(rd-.055)*math.sin(t),z),(.035,.007,.006),i,bev=0),t)
    for a in range(12):
        t=math.pi/2-a*math.pi/6; R=rd-.16
        if j=='krono' and a in(3,6,9): continue
        if j=='selam':
            if a==3: continue
            if a%3: cyl((R*math.cos(t),R*math.sin(t),z+.008),.056,.025,i,v=40,bev=.006); cyl((R*math.cos(t),R*math.sin(t),z+.015),.043,.025,mat('lum2','#eafff2',.5),v=40)
            else: pusar(box((R*math.cos(t),R*math.sin(t),z+.008),(.17,.07,.025),i,bev=.006),t); pusar(box((R*math.cos(t),R*math.sin(t),z+.015),(.145,.046,.025),mat('lum3','#eafff2',.5),bev=0),t)
        else:
            if a==3 and j!='gerigi': continue
            for s in((-.022,.022) if a==0 else (0,)): pusar(box((R*math.cos(t)+s*(1 if a==0 else 0),R*math.sin(t),z+.012),(.2 if a%3==0 else .15,.032,.035),i,bev=.008),t)
    if j in('licin','selam'):
        box((rd-.17,0,z),(.185,.135,.012),k,bev=.004); box((rd-.17,0,z+.005),(.16,.11,.012),mat('tk','#f7f7f4',.6),bev=0); teks('31',(rd-.17,-.002,z+.013),.1,hit)
    if j=='krono':
        for x,y in((.42,0),(-.42,0),(0,-.42)):
            putar([(.235,.0),(.235,.012),(.215,.012),(.21,.0)],i if y else k,(x,y,z-.003),seg=72); cyl((x,y,z-.004),.212,.012,mat('sd','#0c0d0f',.55),v=72)
            for a in range(12): t=a*math.pi/6; pusar(box((x+.185*math.cos(t),y+.185*math.sin(t),z+.004),(.03,.006,.004),mat('pt','#d9dcdf',.5),bev=0),t)
            t=random.uniform(0,6); pusar(box((x+.07*math.cos(t),y+.07*math.sin(t),z+.012),(.17,.012,.008),i,bev=0),t); cyl((x,y,z+.014),.018,.014,i,v=20)
    teks('ZOHRA',(0,.36 if j!='krono' else .4,z),.1,i); teks('AUTOMATIK',(0,.27 if j!='krono' else .32,z),.04,i)
    if j!='krono': teks('KUALA KANGSAR',(0,-.4,z),.036,i)
    for sx in(-1,1):
        for sy in(-1,1):
            P=[(sx*.56,sy*.86,-.05),(sx*.6,sy*1.16,-.12),(sx*.61,sy*1.36,-.24)]
            for q,(a,b) in enumerate(zip(P,P[1:])):
                a,b=Vector(a),Vector(b); dd=b-a; o=box((a+b)/2,(.17,.2-.03*q,dd.length+.1),k,bev=.035,seg=5,smooth=True); o.rotation_euler=dd.to_track_quat('Z','Y').to_euler()
    cyl((1.12,0,-.08),.13,.17,k,rot=(0,math.pi/2,0),v=40,bev=.02)
    for a in range(30): t=a*math.pi/15; box((1.12,.128*math.cos(t),-.08+.128*math.sin(t)),(.13,.014,.014),k,rot=(t,0,0),bev=.003)
    if j=='krono':
        for s in(-1,1): o=cyl((1.02*math.cos(s*.5)+.06,1.02*math.sin(s*.5)+.03*s,-.06),.075,.24,k,rot=(0,math.pi/2,s*.5),v=32,bev=.015)
    return rd
def jarum(h,m,s,c,ak='#e8502a'):
    x=mat('jr',c,.2,1); z=.12
    def j(p,l,e,b,zz,mm,ek=.12): t=math.pi/2-p*2*math.pi; o=box((math.cos(t)*(l-ek)/2,math.sin(t)*(l-ek)/2,zz),(l+ek,b,e),mm,bev=.004); pusar(o,t)
    j((h+m/60)/12,.46,.014,.062,z,x); j(m/60,.7,.014,.045,z+.025,x); j(s/60,.76,.008,.012,z+.045,mat('st',ak,.35),.2); cyl((0,0,z+.03),.045,.09,x,v=40,bev=.01)
TALI=dict(keluli='#c9cdd2',emas='#d99a72',coklat='#6b3a1f',hitam='#16171a',hijau='#23422f',biru='#1b2f55')
def tali(n):
    c=TALI[n]
    if n in('keluli','emas'):
        a=mat('pautan',c,.3,1); b=mat('pautan2',c,.12,1)
        for sy in(-1,1):
            for i in range(9):
                y=sy*(1.17+i*.262); z=-.2-.012*i**1.7; w=.96-.022*i; ro=(-sy*(.02+.022*i),0,0)
                box((0,y,z),(w*.44,.236,.15),b,rot=ro,bev=.045,seg=4); [box((s*w*.36,y,z),(w*.26,.236,.15),a,rot=ro,bev=.045,seg=4) for s in(-1,1)]
    else:
        m=mat('kulit',c,.55,coat=.12); be=mat('benang','#e9dcc4' if n!='hitam' else '#5a5c60',.8)
        for sy in(-1,1):
            V=[];Fc=[];N=34;K=10
            for i in range(N+1):
                y=1.08+i*(2.4/N); w=.5-.07*i/N; z=-.2-.02*(i*9/N)**1.6
                for q in range(K+1): u=q/K*2-1; V.append((u*w,sy*y,z+.1*(1-abs(u)**3)*(1-.35*i/N)))
            for i in range(N):
                for q in range(K): a=i*(K+1)+q; f=(a,a+1,a+K+2,a+K+1); Fc.append(f if sy>0 else f[::-1])
            me=bpy.data.meshes.new('t'); me.from_pydata(V,[],Fc); o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o)
            if n in('coklat','hitam'):
                for v in me.vertices: v.co.z+=.006*noise.noise(v.co*9)
            fin(o,m,smooth=True,sub=1); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.1
            for i in range(1,30):
                y=1.2+i*.078; w=.5-.07*(y-1.08)/2.4-.05; z=-.2-.02*((y-1.08)/2.4*9)**1.6+.032
                for s in(-1,1): box((s*w,sy*y,z+.012),(.012,.045,.012),be,bev=.004)
def cahaya(k=1):
    dunia('#cfd8e2',.55); lampu((-3.2,2.6,5.5),420*k,2.6,(1,.97,.92)); lampu((3.6,-1.5,4),170*k,2,(.86,.92,1)); lampu((0,-4,3),90*k,3)
    p=bpy.data.materials.new('pantul')
def orto(w,h,l,fail):
    d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=max(w,h); o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=l; bpy.context.scene.camera=o; render(fail,int(w*SK),int(h*SK),SP,telus=True,look='AgX - Medium High Contrast') if 0 else None
def r2(w,h,skala,fail):
    d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=skala; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=(0,0,9); bpy.context.scene.camera=o
    for q in bpy.data.objects:
        if q.type=='LIGHT': q.visible_camera=False
    render(fail,int(w*SK),int(h*SK),SP,telus=True,look='AgX - Medium High Contrast')
def mula(): 
    global F; baru(3); F=bpy.data.fonts.load('/tmp/ys.ttf')
def meja(c,r=.35,**k): return box((0,0,-.62),(30,30,.2),mat('meja',c,r,**k),bev=0)
for t in sys.argv[1].split(','):
    mula()
    if t.startswith('k-'): kepala(t[2:]); cahaya(); r2(800,800,2.9,f'{OUT}/{t}.png')      # kepala: 800px = 2.9 unit
    elif t.startswith('t-'): tali(t[2:]); cahaya(); r2(400,1820,2.9*1820/800,f'{OUT}/{t}.png')
    else:
        n,tl,w,h={'hero':('subuh','keluli',1600,1000),'makro':('rimba','keluli',1600,1000),'senja1':('senja','coklat',1200,1400),'kelam1':('kelam','hitam',1200,1400)}[t]
        kepala(n); tali(tl); jarum(10,9,36,MOD[n]['i'] if n!='kelam' else '#e6e8ea'); g=putar([(.0,.27),(.6,.262),(.87,.21)],mat('kristal','#ffffff',0,t=1,ior=1.12),seg=96)
        dunia({'hero':'#5b7ba8','makro':'#4a6a5a','senja1':'#8a5a50','kelam1':'#50545c'}[t],.35)
        if t=='hero': meja('#0b1626',.22,coat=.4); lampu((-4,3,3.4),420,1.2,(.8,.9,1)); lampu((4,1.4,2.4),260,.8,(1,.86,.7)); lampu((0,-4,5),90,3); kamera((-1.9,-4.4,3.3),(.25,.1,-.05),58,dof=5.5,fs=1.4)
        if t=='makro': meja('#0c1713',.3); lampu((-3,2,2.4),260,.7,(1,.95,.85)); lampu((3,2.6,3),200,1.4,(.8,1,.92)); lampu((0,-3,4),50,2); kamera((.75,-1.5,2.3),(.2,.12,.05),62,dof=2.8,fs=.9)
        if t=='senja1': meja('#c98f78',.7); lampu((-4,1,3),420,.5,(1,.74,.5)); lampu((3,-3,4),80,3,(.9,.85,1)); kamera((1.5,-4.6,5.2),(0,.05,-.1),62,dof=7,fs=1.8)
        if t=='kelam1': meja('#4a4d53',.5); lampu((-3,3.4,3),900,.8,(.9,.95,1)); lampu((4,0,1.6),420,.8,(1,.62,.34)); lampu((0,-4,5),190,3); kamera((-1.7,-4.6,5.0),(0,.05,-.1),62,dof=7,fs=1.8)
        for q in bpy.data.objects:
            if q.type=='LIGHT': q.visible_camera=False
        render(f'{OUT}/{t}.png',int(w*SK),int(h*SK),SP,look='AgX - Medium High Contrast')
