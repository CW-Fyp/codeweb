import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sama import *
W,H,SP,OUT=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
M={}
def bahan():
    M.clear(); M.update(k=mat('keluli','#c9ced2',.28,1),kg=mat('keluli2','#8f979d',.35,1),p=mat('putih','#eef1f2',.35,coat=.3),d=mat('gelap','#1c2329',.45,coat=.2),o=mat('oren','#ff5a1f',.38,coat=.4),g=mat('kaca','#eaf4f7',.02,t=1,ior=1.2),h=mat('hitam','#0c0f12',.5),s=mat('skrin','#2f86ff',.3,e=1.4),s2=mat('skrin2','#eaf2ff',.3,e=2.2),sab=mat('tali','#2a3036',.7),hi=mat('hijau','#2be07c',.4,e=5),ka=mat('kotak','#c99a63',.8),pt=mat('pita','#e8c08a',.6),kr=mat('kertas','#fbfbf8',.7),plet=mat('plet','#a9793f',.85))
def kaki(x0,x1,y,z):
    for x in(x0,x1):
        for yy in(-y,y): cyl((x,yy,z/2+.02),.03,z,M['kg'],v=20); cyl((x,yy,.03),.07,.05,M['h'],v=24,bev=.01)
def konveyor(l,z=.9,w=.42,x=0,y=0):
    box((x,y,z-.05),(l,w,.07),M['sab'],bev=.03); 
    for s in(-1,1): box((x,y+s*(w/2+.03),z-.05),(l+.06,.035,.13),M['k'],bev=.008); box((x,y+s*(w/2-.02),z+.17),(l-.1,.018,.03),M['k'],bev=.006); [cyl((x-l/2+.25+i*.6,y+s*(w/2+.02),z+.08),.012,.2,M['kg'],v=12) for i in range(int(l/.6)+1)]
    for s in(-1,1): cyl((x+s*l/2,y,z-.05),.075,w+.02,M['kg'],rot=(math.pi/2,0,0),v=32)
    n=max(2,int(l/1.6)+1)
    for i in range(n):
        xx=x-l/2+.3+i*(l-.6)/(n-1)
        for s in(-1,1): box((xx,y+s*(w/2-.03),(z-.1)/2),(.05,.05,z-.1),M['k'],bev=.006); cyl((xx,y+s*(w/2-.03),.02),.05,.04,M['h'],v=20)
        box((xx,y,.28),(.04,w-.06,.04),M['kg'],bev=.004)
def botol(x,y,z,c,isi=True,tutup=True,lab=False,s=1):
    pr=[(0,0),(.075,0),(.085,.015),(.085,.2),(.07,.25),(.033,.29),(.033,.335)]; putar([(r*s,h*s) for r,h in pr],M['g'],(x,y,z),seg=32)
    if isi: cyl((x,y,z+.105*s),.074*s,.19*s,c,v=28,bev=.008)
    if tutup: cyl((x,y,z+.34*s),.038*s,.05*s,M['o'],v=24,bev=.005)
    if lab: cyl((x,y,z+.115*s),.0868*s,.1*s,M['kr'],v=40); cyl((x,y,z+.115*s),.0872*s,.03*s,M['o'],v=40)
def hmi(x,y,z,rz=0):
    P=bpy.data.objects.new('H',None); bpy.context.collection.objects.link(P); a=[box((0,0,0),(.42,.07,.3),M['d'],bev=.02),box((0,-.037,.01),(.36,.004,.22),M['s'],bev=0)]
    a+=[box((-.11+i*.075,-.041,-.05+h/2),(.045,.002,h),M['s2'],bev=0) for i,h in enumerate((.04,.08,.06,.12))]+[box((0,-.041,.09),(.3,.002,.018),M['s2'],bev=0)]
    for o in a: o.parent=P
    P.location=(x,y,z); P.rotation_euler=(-.18,0,rz)
def menara(x,y,z): 
    cyl((x,y,z+.1),.012,.2,M['kg'],v=12); [cyl((x,y,z+.22+i*.075),.035,.07,m,v=24,bev=.004) for i,m in enumerate((M['hi'],mat('amb','#ffb020',.4),mat('mer','#e02b20',.4)))]
def kabin(x,y,w,d,z0,z1,t=.05):
    for sx in(-1,1):
        for sy in(-1,1): box((x+sx*(w/2-t/2),y+sy*(d/2-t/2),(z0+z1)/2),(t,t,z1-z0),M['k'],bev=.008)
    box((x,y,z1+.06),(w+.04,d+.04,.14),M['p'],bev=.02); box((x,y-d/2-.022,z1+.06),(w*.94,.008,.05),M['o'],bev=0)
    for sy in(-1,1): box((x,y+sy*(d/2-t/2),(z0+z1)/2),(w-2*t,.012,z1-z0-.02),M['g'],bev=0)
    box((x,y-d/2-.012,(z0+z1)/2),(.03,.03,.3),M['d'],bev=.01)
def pengisi(x=0):
    c=mat('sos','#d8361c',.25,t=.3); konveyor(4.2,x=x); box((x,.55,.72),(1.7,.6,1.44),M['p'],bev=.03); box((x,.24,.55),(1.5,.02,.8),M['k'],bev=.01)
    for i in(-1,1): box((x+i*.38,.225,.55),(.03,.02,.2),M['d'],bev=.005)
    kabin(x,0,1.7,.95,1.0,2.05); box((x,.0,1.86),(1.35,.16,.12),M['k'],bev=.02)
    for i in range(6): xx=x-.55+i*.22; cyl((xx,0,1.68),.035,.3,M['k'],v=24); cyl((xx,0,1.5),.014,.12,M['kg'],v=16); cyl((xx,0,1.83),.05,.06,M['o'],v=24,bev=.006); botol(xx,0,.9,c,True,False)
    for i in range(7): botol(x-2.0+i*.2 if i<5 else x+1.05+(i-5)*.3,0,.9,c,i>4,i>4)
    putar([(0,0),(.05,.02),(.06,.12),(.34,.42),(.36,.44),(.36,1.0),(.33,1.03),(0,1.06)],M['k'],(x+.3,.35,2.14),seg=64); cyl((x+.3,.35,3.22),.12,.05,M['kg']); hmi(x+1.12,-.38,1.5,.25); box((x+1.12,-.32,1.15),(.05,.05,.6),M['k'],bev=.01); menara(x-.7,.3,2.18)
def penutup(x=0):
    c=mat('jus','#f0a020',.25,t=.3); konveyor(3.8,x=x); box((x,.5,.7),(1.3,.6,1.4),M['p'],bev=.03); kabin(x,0,1.3,.95,1.0,1.95)
    for i in range(3): xx=x-.36+i*.36; cyl((xx,0,1.62),.07,.42,M['k'],bev=.01); cyl((xx,0,1.38),.055,.1,M['o'],v=6); botol(xx,0,.9,c,True,True)
    putar([(0,0),(.06,0),(.1,.1),(.46,.34),(.48,.4),(.48,.62),(.45,.64),(.45,.42),(0,.2)],M['k'],(x-.15,.4,2.06),seg=72)
    for i in range(40): a=random.uniform(0,6.3); r=random.uniform(0,.38); q=cyl((x-.15+r*math.cos(a),.4+r*math.sin(a),2.62+random.uniform(-.03,.06)),.05,.05,M['o'],rot=(random.uniform(0,3),random.uniform(0,3),0),v=20,bev=.006)
    for i in range(9): xx=x-1.8+i*.24 if i<5 else x+.85+(i-5)*.26; botol(xx,0,.9,c,True,i>4)
    hmi(x+.95,-.36,1.45,.25); box((x+.95,-.3,1.12),(.05,.05,.55),M['k'],bev=.01); menara(x-.5,.3,2.08)
def pelabel(x=0):
    c=mat('sabun','#3aa889',.25,t=.35); konveyor(3.8,x=x); box((x,.62,.75),(1.5,.5,1.5),M['p'],bev=.03); box((x,.36,1.55),(1.6,.05,1.1),M['k'],bev=.02)
    def gul(px,pz,r,m): cyl((px,.24,pz),r,.16,m,rot=(math.pi/2,0,0),v=72); cyl((px,.24,pz),.06,.2,M['o'],rot=(math.pi/2,0,0),v=32); cyl((px,.33,pz),r+.04,.012,M['kg'],rot=(math.pi/2,0,0),v=72)
    gul(x-.45,1.86,.3,M['kr']); gul(x+.5,1.86,.16,M['pt'])
    for px,pz in((x-.05,1.5),(x+.28,1.42),(x-.62,1.38),(x+.55,1.35)): cyl((px,.24,pz),.05,.18,M['kg'],rot=(math.pi/2,0,0),v=32)
    box((x-.33,.24,1.44),(.62,.14,.006),M['kr'],rot=(0,.15,0),bev=0); box((x+.05,.16,1.12),(.3,.05,.2),M['o'],bev=.02); cyl((x+.42,-.22,1.08),.1,.24,M['sab'],v=40); box((x+.9,-.32,1.0),(.05,.05,.6),M['k'],bev=.01); hmi(x+.95,-.36,1.42,.25)
    for i in range(13): xx=x-1.75+i*.29; botol(xx,0,.9,c,True,True,xx>x+.05)
    menara(x-.7,.5,2.1)
def uncang(x=0):
    f=mat('filem','#f4f5f6',.2,.35); box((x,.45,1.1),(1.2,.8,2.2),M['p'],bev=.03); box((x,.03,1.35),(.9,.03,1.3),M['k'],bev=.01); cyl((x,-.22,1.62),.16,.9,f,v=48); putar([(.16,0),(.18,.04),(.42,.3),(.44,.3),(.2,0)],M['k'],(x,-.22,2.05),seg=64); putar([(0,0),(.12,0),(.13,.08),(.5,.55),(.52,.6),(.52,1.0),(.5,1.0),(.48,.6),(.1,.1)],M['k'],(x,-.05,2.35),seg=72)
    for s in(-1,1): box((x+s*.21,-.22,1.5),(.07,.09,.6),M['sab'],bev=.03)
    box((x,-.22,1.1),(.56,.22,.1),M['o'],bev=.02); box((x,-.22,.96),(.5,.1,.06),M['kg'],bev=.01); cyl((x+.0,1.05,1.0),.3,.6,f,rot=(0,math.pi/2,0),v=72)
    def paket(px,py,pz,rz=0,rx=1.45):
        o=box((px,py,pz),(.26,.36,.09),f,rot=(rx-1.57,0,rz),bev=.044,seg=5,smooth=True); box((px,py,pz+.047),(.14,.12,.004),M['o'],rot=(0,0,rz),bev=0)
    paket(x,-.22,.78,0,3.1); konveyor(2.6,z=.52,w=.5,x=x+1.15,y=-.22)
    for i in range(5): paket(x+.35+i*.46,-.22,.57,random.uniform(-.25,.25)+1.57)
    hmi(x-.88,-.12,1.6,-.3); box((x-.72,.1,1.6),(.3,.04,.04),M['k'],bev=.01); menara(x-.45,.4,2.2); kaki(x-.5,x+.5,.1,.1)
def pengedap(x=0):
    konveyor(4.4,z=.72,w=.62,x=x); box((x,.52,.95),(.9,.4,1.9),M['p'],bev=.03); box((x,-.44,.85),(.8,.14,1.0),M['p'],bev=.03); box((x,0,1.62),(.95,.95,.22),M['d'],bev=.03); box((x,-.482,1.62),(.9,.01,.06),M['o'],bev=0)
    cyl((x-.05,0,1.86),.19,.09,M['pt'],rot=(math.pi/2,0,0),v=64); cyl((x-.05,0,1.86),.06,.12,M['d'],rot=(math.pi/2,0,0)); 
    def kot(px,t): box((px,0,.72+.26),(.7,.5,.5),M['ka'],bev=.008); box((px,0,1.232),(.7 if t else .001,.07,.004),M['pt'],bev=0); t and [box((px+s*.352,0,1.16),(.004,.07,.14),M['pt'],bev=0) for s in(-1,1)]; box((px+.0,-.252,.98),(.24,.004,.16),M['kr'],bev=0)
    kot(x-1.7,0); kot(x-.05,1); kot(x+1.0,1); kot(x+1.85,1); hmi(x+.62,-.5,1.62,.25); menara(x-.35,.3,1.73)
def robot(x=0):
    box((x,.7,.2),(.9,.9,.4),M['d'],bev=.03); cyl((x,.7,.55),.3,.34,M['o'],bev=.03); cyl((x,.7,.86),.26,.3,M['o'],bev=.04)
    def lengan(a,b,r,m): 
        d=Vector(b)-Vector(a); o=box((Vector(a)+Vector(b))/2,(r*1.5,r*1.9,d.length),m,bev=r*.5,seg=5,smooth=True); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
    A,B,C=(x,.7,1.05),(x-.45,.55,2.3),(x+.75,.05,2.5); lengan(A,B,.16,M['o']); lengan(B,C,.12,M['o'])
    for p,r in((A,.24),(B,.2),(C,.13)): cyl(p,r,.46 if r>.15 else .3,M['d'],rot=(math.pi/2,0,0),bev=.02)
    cyl((C[0],C[1],2.2),.05,.5,M['kg']); box((C[0],C[1],1.93),(.6,.44,.05),M['k'],bev=.01); [cyl((C[0]+a*.22,C[1]+b*.15,1.88),.04,.08,M['h'],v=20) for a in(-1,0,1) for b in(-1,1)]; box((C[0],C[1],1.6),(.62,.46,.46),M['ka'],bev=.008); box((C[0],C[1],1.832),(.62,.07,.004),M['pt'],bev=0)
    for i in range(5): box((x+1.05,-.75+i*.3,.14),(1.3,.12,.03),M['plet'],bev=.005)
    for yy in(-.72,-.15,.42): box((x+1.05,yy,.06),(1.3,.1,.1),M['plet'],bev=.005)
    for z in range(2):
        for i in range(2):
            for j in range(2): 
                if z==1 and i==0 and j==1: continue
                box((x+.74+i*.63,-.42+j*.48,.4+z*.47),(.61,.46,.46),M['ka'],bev=.008); box((x+.74+i*.63,-.42+j*.48,.633+z*.47),(.61,.07,.004),M['pt'],bev=0)
    konveyor(2.4,z=.7,w=.6,x=x-1.5,y=-.2); [box((x-2.2+i*.85,-.2,.94),(.62,.46,.46),M['ka'],bev=.008) for i in range(2)]; menara(x-.3,1.0,.4); hmi(x-.75,-.75,1.25,-.2); box((x-.75,-.7,.62),(.06,.06,1.24),M['k'],bev=.01)
def studio(c='#dfe4e6',lebar=1):
    m=mat('lantai',c,.62); V=[]; N=20
    for y,z in[(-14,0),(3.4,0)]+[(3.4+2.5*math.sin(i/N*math.pi/2),2.5-2.5*math.cos(i/N*math.pi/2)) for i in range(1,N+1)]+[(5.9,16)]: V+=[(-30,y,z),(30,y,z)]
    d=bpy.data.meshes.new('l'); d.from_pydata(V,[],[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(V)//2-1)]); o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); fin(o,m,smooth=True)
    dunia('#dfe8ee',.5); lampu((-4*lebar,-4,5.5),620*lebar,2.4,(1,.97,.93),(0,0,1)); lampu((4.5*lebar,-2.5,3.5),260*lebar,2.5,(.88,.94,1),(0,0,1)); lampu((0,2.8,5),220*lebar,3,ke=(0,0,1)); lampu((0,-6,2.2),90,4,ke=(0,0,1))
J=dict(pengisi=(pengisi,(0,0,1.62),7.7),penutup=(penutup,(0,0,1.25),6.2),pelabel=(pelabel,(0,0,1.15),6.0),uncang=(uncang,(.5,0,1.55),7.0),pengedap=(pengedap,(0,0,1.0),6.4),robot=(robot,(-.35,0,1.3),7.2))
for k in (list(J)+['baris'] if sys.argv[1]=='semua' else sys.argv[1].split(',')):
    baru(5); bahan()
    if k=='baris':
        studio('#1d3040',2.2); dunia('#5c7486',.3); pengisi(-5.2); penutup(-1.2); pelabel(2.6); pengedap(6.6); kamera((-9.6,-7.2,2.5),(-1.6,0,1.15),36,dof=7.6,fs=1.2)
    else:
        f,t,j=J[k]; studio(); f(); kamera((-j*.52,-j*1.06,j*.36+.6),t,60 if k!='robot' else 56)
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.visible_camera=False
    render(f'{OUT}/{k}.png',W,H,SP,look='AgX - Medium High Contrast')
