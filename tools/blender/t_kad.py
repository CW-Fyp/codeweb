# Imej templat: kad. Guna: python3 t_kad.py <senarai,imej> <sampel> <folder hasil> [skala]. Perlu bpy 5.x, sama.py dalam folder sama dan fon /tmp/ys.ttf (Young Serif).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sama import *
SP=int(sys.argv[2]); OUT=sys.argv[3]; SK=float(sys.argv[4]) if len(sys.argv)>4 else 1; F=None
W={'asas':('#ff5a2c','#3a1206','#2b0d04'),'emas':('#cfa552','#4a3512','#33230a'),'hitam':('#17181c','#b9bcc4','#b9bcc4'),'hijau':('#0f5b46','#c9f27a','#c9f27a')}
def teks(t,l,s,m,al='LEFT',P=None):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=s; c.extrude=.0025; c.align_x=al; c.font=F; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); o.location=l; c.materials.append(m); o.parent=P; return o
def kad(n,l,r):
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P); c,i,t=W[n]; m=mat('k'+n,c,.32,.75 if n!='asas' else .25,coat=.35); k=mat('i'+n,t,.3,.9 if n in('hitam','hijau') else .1)
    V=[]; R=.13
    for cx,cy,a0 in((1.71-R,1.08-R,0),(-1.71+R,1.08-R,90),(-1.71+R,-1.08+R,180),(1.71-R,-1.08+R,270)):
        for a in range(0,91,9): t_=math.radians(a0+a); V.append((cx+R*math.cos(t_),cy+R*math.sin(t_)))
    N=len(V); me=bpy.data.meshes.new('k'); me.from_pydata([(x,y,-.02) for x,y in V]+[(x,y,.02) for x,y in V],[],[tuple(range(N))[::-1],tuple(range(N,2*N))]+[(q,(q+1)%N,(q+1)%N+N,q+N) for q in range(N)]); o=bpy.data.objects.new('k',me); bpy.context.collection.objects.link(o); fin(o,m,.008); o.parent=P
    e=mat('cip','#d8bd7c',.28,1)
    for x in range(3):
        for y in range(3): q=box((-1.24+x*.125,.16+y*.1,.022),(.115 if x!=1 else .115,.09,.006),e,bev=.012); q.parent=P
    for q in range(4):
        r0=.1+q*.075; pts=[(-.72+r0*math.cos(a),.26+r0*math.sin(a),.022) for a in[-.75+j*.15 for j in range(11)]]
        for a,b in zip(pts,pts[1:]):
            a,b=Vector(a),Vector(b); d=b-a; w=cyl((a+b)/2,.009,d.length+.008,k,v=10); w.rotation_euler=d.to_track_quat('Z','Y').to_euler(); w.parent=P
    teks('laras',(-1.48,.7,.021),.27,k,P=P); teks({'asas':'','emas':'Emas','hitam':'Hitam','hijau':'Muda'}[n],(1.46,.72,.021),.16,k,'RIGHT',P); teks('NUR AISYAH',(-1.48,-.84,.021),.14,k,P=P)
    for q in range(3): teks('CONTOH',(1.46,-.84,.021),.12,k,'RIGHT',P) if q==0 else 0
    for a in range(5):   # cincin terukir: tanda laras (tuner)
        x=.95; y=-.16; r0=.14+a*.085
        for j in range(60):
            t0,t1=j*math.pi/30,(j+1)*math.pi/30
            if (j+a*7)%60<46: q=box((x+r0*math.cos(t0),y+r0*math.sin(t0),.0205),(.006,r0*.112,.003),k,bev=0); q.rotation_euler=(0,0,t0); q.parent=P
    P.location=l; P.rotation_euler=r; return P
def senja(): lampu((-3.5,3,4.5),420,1.6,(1,.93,.85),(0,0,0)); lampu((4,-1,3),220,1.4,(.8,.88,1),(0,0,0)); lampu((0,-5,4),120,3,ke=(0,0,0)); lampu((2,5,2),160,1,ke=(0,0,0))
for t in sys.argv[1].split(','):
    baru(3); F=bpy.data.fonts.load('/tmp/ys.ttf'); telus=True; w,h=1200,900
    if t=='tindan':
        for i,n in enumerate(('hijau','emas','asas','hitam')): kad(n,(-.5+i*.32,.75-i*.5,1.15-i*.5),(.62,.12,.38-i*.04))
        dunia('#e8ecf2',.6); senja(); kamera((0,-7.6,3.1),(.05,0,.28),58); w,h=1400,1100
    elif t=='genggam':
        for i,n in enumerate(('asas','hitam')): kad(n,(-.5+i*.85,.7-i*1.5,1.0-i*.5),(1.0-i*.1,-.2+i*.3,.42-i*.62))
        dunia('#e8ecf2',.6); senja(); kamera((0,-7.6,1.4),(.1,0,.65),58); w,h=1200,1200
    else:
        kad(t,(0,0,0),(-.0,0,0)); dunia('#e8ecf2',.6); senja(); d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=3.5; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=(0,0,6); bpy.context.scene.camera=o; w,h=900,568
    for q in bpy.data.objects:
        if q.type=='LIGHT': q.visible_camera=False; q.visible_glossy=q.data.size>1.5  # lampu kecil memantul sebagai petak keras
    render(f'{OUT}/{t}.png',int(w*SK),int(h*SK),SP,telus=telus,look='AgX - Medium High Contrast')
