# Karya 1: kamera produk, terurai ikut skrol. Reka bentuk asal.
from sama import *
S=baru(3)
hit=mat('hitam','#17181b',.42,.3,coat=.3); kulit=mat('kulit','#b4532a',.62); perak=mat('perak','#c9ccd1',.22,1); gelap=mat('gelap','#08090a',.5); emas=mat('emas','#e0a34a',.25,1); kaca=mat('kaca',(.92,.97,1),.02,0,t=1,ior=1.5); salut=mat('salut','#5a3fd6',.05,.9); pcb=mat('pcb','#0c5a3c',.45); cip=mat('cip','#111214',.35); sensor=mat('sensor','#2f6df0',.12,.85); merah=mat('merah','#ff4a1c',.35,e=.6); getah=mat('getah','#0e0f10',.8)
# tekstur kulit
nt=kulit.node_tree; vo=nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=70; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.02
nt.links.new(vo.outputs['Distance'],bu.inputs['Height']); nt.links.new(bu.outputs['Normal'],next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED').inputs['Normal'])
G=[]  # (objek, anjakan y bila terurai)
def g(o,d): G.append((o,o.location.copy(),d)); return o
Y=(math.pi/2,0,0)
# badan (paksi lensa = -Y)
B=1.9
g(box((0,.35,0),(3.4,.62,2.0),kulit,bev=.16,seg=6),.55)
g(box((0,.35,.93),(3.42,.64,.3),perak,bev=.1,seg=5),.55); g(box((0,.35,-.96),(3.42,.64,.2),perak,bev=.08,seg=5),.55)
g(box((0,.3,1.22),(1.15,.6,.42),perak,bev=.12,seg=5),.55); g(box((0,-.02,1.24),(.62,.06,.22),gelap,bev=.03),.55); g(box((0,-.06,1.24),(.54,.03,.16),kaca,bev=.02),.55)
g(cyl((-1.2,.35,1.16),.3,.2,perak,bev=.03),.55); g(cyl((-1.2,.35,1.27),.27,.06,gelap,bev=.01),.55)
for i in range(28):
    a=i/28*2*math.pi; g(box((-1.2+.3*math.cos(a),.35+.3*math.sin(a),1.16),(.02,.03,.16),gelap,rot=(0,0,a),bev=0),.55)
g(cyl((1.15,.3,1.13),.22,.14,perak,bev=.03),.55); g(cyl((1.15,.3,1.22),.13,.1,merah,bev=.03),.55); g(cyl((.72,.4,1.13),.13,.12,gelap,bev=.02),.55)
g(cyl((1.28,.0,.62),.09,.06,merah,rot=Y,bev=.02),.55)
# lekap
g(cyl((0,.0,-.02),.86,.1,perak,rot=Y,bev=.02),.55)
# sensor & papan litar (di belakang badan)
g(box((0,.5,0),(2.5,.05,1.55),pcb,bev=.02),2.1)
for i in range(26):
    x,z=random.uniform(-1.12,1.12),random.uniform(-.68,.68)
    if abs(x)<.62 and abs(z)<.45: continue
    g(box((x,.46,z),(random.uniform(.08,.26),.06,random.uniform(.08,.22)),random.choice([cip,cip,emas]),bev=.01),2.1)
g(box((0,.44,0),(1.16,.07,.8),emas,bev=.02),1.75); g(box((0,.4,0),(1.02,.04,.68),sensor,bev=.01),1.6)
g(box((0,.68,0),(3.3,.1,1.86),hit,bev=.05,seg=4),2.75); g(box((.25,.735,0),(2.1,.05,1.4),gelap,bev=.03),2.75)
# laras lensa
def laras(y,r,h,m,d,bev=.03): return g(cyl((0,y,-.02),r,h,m,rot=Y,v=96,bev=bev),d)
def cincin(y,r,ri,h,m,d): return g(putar([(ri,-h/2),(r,-h/2),(r,h/2),(ri,h/2),(ri,-h/2)],m,(0,y,-.02),rot=Y),d)
cincin(-.2,.8,.66,.3,hit,-.35); cincin(-.5,.86,.68,.3,getah,-.95)
for i in range(60):
    a=i/60*2*math.pi; g(box((.87*math.cos(a),-.5,-.02+.87*math.sin(a)),(.035,.24,.035),getah,rot=(0,-a,0),bev=0),-.95)
cincin(-.78,.82,.66,.22,perak,-1.6); cincin(-.92,.83,.68,.04,merah,-1.6); cincin(-1.12,.88,.7,.34,hit,-2.7); cincin(-1.33,.9,.74,.09,perak,-3.05)
def kanta(y,r,t,d,s=1):
    P=[(r*i/14,(-t*(1-(i/14)**2))) for i in range(15)]+[(r*i/14,t*.55*(1-(i/14)**2)*s+.03) for i in range(14,-1,-1)]
    return g(putar(P,kaca,(0,y,-.02),rot=(-math.pi/2,0,0)),d)
kanta(-1.12,.7,.2,-3.6); kanta(-.82,.64,.12,-2.15); kanta(-.45,.6,.1,-1.28); kanta(-.15,.52,.13,-.62)
# bilah apertur
for i in range(9):
    a=i/9*2*math.pi; o=box((.36*math.cos(a),-.3,-.02+.36*math.sin(a)),(.55,.012,.34),gelap,rot=(0,-a+.9,0),bev=0); g(o,-.05-.0)
for o,_,d in G[-9:]: pass
G[-9:]=[(o,l,-.72) for o,l,_ in G[-9:]]
g(cyl((0,.25,-.02),.6,.02,gelap,rot=Y),.55)
# cahaya studio
dunia('#0a0b0e',.6)
lampu((-4.5,-4,4.5),650,3.2,(1,.93,.85)); lampu((5,-2.5,2),420,2.5,(.55,.7,1)); lampu((0,5,4),500,3,(1,.55,.3)); lampu((0,-6,-2.5),90,4,(.8,.85,1))
N=int(os.environ.get('N','72')); K=S and kamera((0,-9,1.2),(0,0,0),58)
def e(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def bingkai(f):
    p=f/(N-1); u=e((p-.18)/.42)*(1-e((p-.8)/.2)*1); a=-.55+p*2.35-.9*e((p-.75)/.25)
    for o,l,d in G: o.location=l+Vector((0,d*u,0))
    R=8.4+7.4*u; pusat=Vector((0,-.62*u-.2,.12)); K.location=pusat+Vector((R*math.sin(a),-R*math.cos(a),1.5+1.1*u-.6*p)); K.rotation_euler=(pusat-K.location).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    L=[int(x) for x in sys.argv[sys.argv.index('--')+1:]] if '--' in sys.argv else range(N)
    W,H=int(os.environ.get('W','640')),int(os.environ.get('H','400')); D=os.environ.get('D','uji')
    os.makedirs(D,exist_ok=True)
    for f in L:
        q=f'{D}/{f:03d}.png'
        if os.path.exists(q) and not os.environ.get('U'): continue
        bingkai(f); render(os.path.abspath(q),W,H,int(os.environ.get('SP','40')),look='AgX - Medium High Contrast')
