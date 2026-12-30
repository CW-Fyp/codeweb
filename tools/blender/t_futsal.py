import sys; from sama import *
MODE=sys.argv[1]; W=int(os.environ.get('W',640)); SP=int(os.environ.get('SP',24)); N=MODE=='malam'
S=baru(4); R=random
G=[mat('g0','#1f8f4e',.55),mat('g1','#1c62c9',.55),mat('g2','#d2572a',.55)]; G2=[mat('h0','#27a85d',.55),mat('h1','#2c78e6',.55),mat('h2','#e56a38',.55)]
P=mat('p','#ffffff',.5); KON=mat('kon','#8b9099',.8); GL=mat('gel','#22262e',.6); TI=mat('ti','#e9edf2',.4,.3); J=mat('jr','#dfe6ee',.5)
LMP=mat('lmp','#fff4d8',.3,e=30 if N else .6); K=[mat('k0','#ffd21f',.5),mat('k1','#f02f3a',.5),mat('k2','#ffffff',.5),mat('k3','#111827',.5),mat('k4','#7cf2ff',.5),mat('k5','#ff8ad0',.5)]; KUL=[mat('s0','#8a5a3a',.6),mat('s1','#c68d62',.6),mat('s2','#5b3a26',.6)]; SL=mat('sl','#14171c',.6)
def garis(P0,w=.08,z=.06,m=P):
    for k,((a,b),(c,d)) in enumerate(zip(P0,P0[1:])):
        L=math.hypot(c-a,d-b); box(((a+c)/2,(b+d)/2,z+(k%2)*.0015),(L+w,w,.006),m,rot=(0,0,math.atan2(d-b,c-a)),bev=0)
def lengkung(cx,cy,r,a0,a1,n=20): return [(cx+r*math.cos(a0+(a1-a0)*i/n),cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def orang(x,y,rz,k,kaki=.35):
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.location=(x,y,.05); e.rotation_euler=(0,0,rz); q=[]; ku=R.choice(KUL)
    q+=[cyl((0,-.1,.42),.075,.72,ku,rot=(0,kaki,0),r2=.09,v=14),cyl((0,.1,.42),.075,.72,ku,rot=(0,-kaki,0),r2=.09,v=14)]; q+=[box((-.14*kaki*3,-.1,.06),(.26,.12,.1),SL,bev=.04),box((.14*kaki*3,.1,.06),(.26,.12,.1),SL,bev=.04)]
    q+=[cyl((0,0,.84),.19,.28,SL,v=20,bev=.04),cyl((.03,0,1.16),.17,.52,k,rot=(0,.12,0),r2=.24,v=20,bev=.06),bola((.08,0,1.6),.16,ku,3),bola((.05,0,1.65),.165,mat('rb','#120d0a',.8),3,(1,1,.85))]
    for s in(-1,1): q+=[cyl((.02,s*.29,1.18),.055,.5,ku,rot=(s*-.45,R.uniform(-.6,.6),0),v=12),cyl((.03,s*.25,1.33),.085,.2,k,rot=(s*-.5,0,0),v=14)]
    for o in q: o.parent=e
L,B=11.4,6.2; box((0,0,-.1),(90,90,.1),mat('luar','#5e646e' if not N else '#3a4048',.85),bev=0); box((0,0,-.03),(L+5,3*B+6,.1),KON,bev=.03)
for c in range(3):
    y0=(c-1)*(B+1.0); box((0,y0,.02),(L+1.2,B+.7,.04),G2[c],bev=.01); box((0,y0,.03),(L,B,.036),G[c],bev=0)
    for i in range(6): box((-L/2+L/12+i*L/6,y0,.0482),(L/6*.5,B,.002),G2[c],bev=0) if i%1==0 else 0
    a,b=L/2-.05,B/2-.05; garis([(-a,y0-b),(a,y0-b),(a,y0+b),(-a,y0+b),(-a,y0-b)]); garis([(0,y0-b),(0,y0+b)]); garis(lengkung(0,y0,1.15,0,6.2832,40)); cyl((0,y0,.052),.1,.006,P,v=20)
    for s in(-1,1):
        x=s*a; garis([(x,y0-2.1)]+[(x-s*2.1*math.sin(t*1.5708/10),y0-2.1+0+.0-(-1)*0+ (0 if 0 else 0)+ (2.1-2.1*math.cos(t*1.5708/10))*1.0) for t in range(0,11)]+[(x-s*2.1,y0)]+[(x-s*2.1*math.cos(t*1.5708/10),y0+2.1*math.sin(t*1.5708/10)) for t in range(1,11)]) if 0 else garis(lengkung(x,y0-.5,1.7,1.5708*(1 if s<0 else -1)*-1 if 0 else (3.1416 if s>0 else 0),(4.7124 if s>0 else -1.5708),12)); garis(lengkung(x,y0+.5,1.7,(3.1416 if s>0 else 0),(1.5708),12)); garis([(x-s*1.7,y0-.5),(x-s*1.7,y0+.5)]); cyl((x-s*2.4,y0,.052),.07,.006,P,v=16)
        # gawang
        for yy in(-.95,.95): cyl((x,y0+yy,.65),.05,1.25,K[1] if c!=2 else P,v=16)
        cyl((x,y0,1.27),.05,1.98,K[1] if c!=2 else P,rot=(1.5708,0,0),v=16)
        for i in range(12): cyl((x+s*.38,y0-.95+i*.1727,.62),.009,1.32,J,rot=(0,-s*.5,0),v=6)
        for i in range(8): box((x+s*(.07+.09*i),y0,1.22-.165*i),(.014,1.9,.014),J,bev=0)
    if c in(0,2):
        T=(0,1) if c==0 else (4,3)
        for (px,py) in [(-4.9,0),(-2.6,1.7),(-2.2,-1.5),(-.9,.3),(1.0,-1.9)]: orang(px+R.uniform(-.2,.2),y0+py,R.uniform(-.5,.5),K[T[0]],R.uniform(.2,.5))
        for (px,py) in [(4.9,.1),(2.5,1.4),(2.7,-1.2),(.6,.9),(-1.4,2.0)]: orang(px+R.uniform(-.2,.2),y0+py,3.14+R.uniform(-.5,.5),K[T[1]],R.uniform(.2,.5))
        bola((-.35 if c==0 else 1.7,y0+(.42 if c==0 else -1.8),.2),.15,P,3)
# pagar jaring
for c in range(4):
    y=(c-1.5)*(B+1.0)
    for i in range(8): cyl((-L/2-.8+i*(L+1.6)/7,y,1.0),.03,2.0,TI,v=10)
    for z in(.08,1.0,2.0): cyl((0,y,z),.02,L+1.6,TI,rot=(0,1.5708,0),v=8)
    for i in range(44): cyl((-L/2-.8+i*(L+1.6)/43,y,1.0),.0055,2.0,J,v=5,smooth=False)
    for i in range(7): cyl((0,y,.25+i*.25),.0055,L+1.6,J,rot=(0,1.5708,0),v=5,smooth=False)
# tribun
for i in range(4): box((0,(B+1)*1.5+1.0+i*.75,.25+i*.42),(L+1.4,.78,.5+i*.0),KON,bev=.02); [box((-L/2-.2+j*(L+.4)/19,(B+1)*1.5+.95+i*.75,.56+i*.42),(.42,.36,.09),[G[1],K[0]][(i+j//5)%2],bev=.03) for j in range(20)]
# lampu limpah
for sx in(-1,1):
    for y in((B+1)*1.5+.4,-(B+1)*1.5-.4,0):
        if (y==0 and sx==1) or (y<0 and sx==-1): continue
        x=sx*(L/2+1.5); cyl((x,y,3.4),.09,6.8,GL,r2=.06,v=14); box((x-sx*.15,y,6.8),(.2,1.7,.75),GL,rot=(0,sx*.6,0),bev=.03)
        for i in range(4):
            for k in range(2): box((x-sx*.29,y-.6+i*.4,6.58+k*.33),(.05,.3,.24),LMP,rot=(0,sx*.6,0),bev=.03)
        if N: lampu((x-sx*.5,y,6.6),780,1.2,(1,.95,.84),(0,y*.5,0))
for x,y in[(-L/2-3.4,-9),(-L/2-4.2,-3),(-L/2-3.8,4),(L/2+4,6),(L/2+4.3,-1.5)]:
    cyl((x,y,.6),.12,1.2,mat('bt','#5a3d28',.8),v=10); [bola((x+R.uniform(-.5,.5),y+R.uniform(-.5,.5),1.6+R.random()*1.1),R.uniform(.6,.95),mat('dn','#2f6b3b',.8),2) for _ in range(6)]
if N: dunia('#141c38',.5); lampu((-20,-10,30),.25,.1,(.6,.7,1),(0,0,0),'SUN')
else: dunia('#ffc9a0',.75); lampu((-16,-12,8.5),4.4,.04,(1,.72,.45),(0,0,0),'SUN')
kamera((-9.6,-17.5,14.2),(.35,.35,-.2),35)
render(f'futsal-{MODE}.png',W,int(W*.62),SP,pandang='AgX',look='AgX - Medium High Contrast')
