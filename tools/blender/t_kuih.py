import re,sys
src=open('t_makan.py').read(); exec(src[:src.index("F={}")]); Z=1
import cv2
exec(src[src.index("MINUM=0"):src.index("ZM={")])
def pai(R0,h,a0,a1,m,z=0,bev=.06):
    import bmesh
    n=64; P=[(0,0)]+[(R0*math.cos(a0+(a1-a0)*i/n),R0*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]; V=[(x,y,z) for x,y in P]+[(x,y,z+h) for x,y in P]; k=len(P); Fz=[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]
    me=bpy.data.meshes.new('p'); me.from_pydata(V,[],Fz); o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); return fin(o,m,bev,seg=4,smooth=False)
def dollop(l,s,m):
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.location=l
    for i in range(5): o=putar([(0,0),(s*(1-.19*i),0),(s*(1.06-.19*i),s*.16),(s*(.9-.19*i),s*.34),(0,s*.34)],m,seg=32); o.location=(0,0,s*.27*i); o.parent=e
def beri(l,s=.17):
    o=putar([(0,-1),(.35,-.85),(.72,-.35),(.86,.15),(.7,.5),(.3,.62),(0,.6)],mat('br','#d8142c',.2,coat=.8),seg=40,sub=1); o.scale=(s,)*3; o.location=l; o.rotation_euler=(R.uniform(-.3,.3)+3.14*0,R.uniform(-.3,.3),0)
    for i in range(26): a=i*2.4;t=-.8+i*.05; r=.88*math.sqrt(max(0,1-((t+.0)/1.05)**2))*(.8 if t<-.3 else 1); b=bola((l[0]+s*r*math.cos(a),l[1]+s*r*math.sin(a),l[2]+s*t),s*.05,mat('bj','#ffe08a',.4),1)
    for i in range(5): daun((l[0]+s*.35*math.cos(i*1.257),l[1]+s*.35*math.sin(i*1.257),l[2]+s*.66),s*1.0,mat('dn','#3f9a3a',.5),(0,0,i*1.257-1.57))
def kek(luar,span,krim,atas):
    putar([(0,0),(1.55,0),(1.62,.05),(1.6,.09),(0,.09)],mat('pn','#ffffff',.15,coat=.6)); a0,a1=-1.05,4.6; pai(1.2,1.05,a0,a1,luar,.1,.08)
    for i in range(5):
        m=span if i%2==0 else krim
        for a in(a0,a1): 
            o=box((0,0,0),(1.13,.03,.235 if i%2==0 else .08),m,bev=.005); o.rotation_euler=(0,0,a); z=.1+.02+[.12,.275,.43,.585,.74][i]*1.25; o.location=(.575*math.cos(a)+(-.012 if a==a0 else .012)*-math.sin(a)*1.4,.575*math.sin(a)+(-.012 if a==a0 else .012)*math.cos(a)*1.4,z)
    for i in range(11): a=a0+.28+(a1-a0-.5)*i/10; dollop((.95*math.cos(a),.95*math.sin(a),1.15),.17,krim); atas(i,(.95*math.cos(a),.95*math.sin(a),1.42))
def rv(): mula(ke=.62,jarak=6.8); c=mat('kr','#fff6ea',.45,coat=.1); kek(c,mat('rv','#9c1526',.8),c,lambda i,l:beri(l,.15) if i%2==0 else None); [box((R.uniform(-.6,.4),R.uniform(-.1,.6),1.16),(.05,.05,.03),mat('rv','#9c1526',.8),rot=(R.random(),R.random(),R.random()),bev=.008) for _ in range(50)]
def coklat():
    mula(ke=.62,jarak=6.8)
    g=mat('gn','#3a1a0e',.18,coat=.8); kek(g,mat('ck','#4a2413',.85),mat('kc','#8a5231',.5),lambda i,l:bola(l,.12,mat('cr','#c2122a',.1,coat=1) if i%2 else g,3))
    for i in range(30): a=-.9+i*.19; cyl((1.2*math.cos(a),1.2*math.sin(a),.95-R.random()*.25),.07,.4,g,v=14,bev=.05) if a<4.4 else 0
def cupcake():
    mula(ke=.6,jarak=6.6)
    for (x,y),k,t in[((-.75,.25),'#ff9dbb',0),((.72,.3),'#8fdcc0',1),((0,-.6),'#fff0c4',2)]:
        putar([(0,0),(.42,0),(.6,.55),(0,.55)],mat('kp%d'%t,['#ffffff','#ffd23b','#e8486f'][t],.6),l=(x,y,0),seg=40)
        for i in range(30): a=i*.2094; box((x+.52*math.cos(a),y+.52*math.sin(a),.28),(.02,.05,.55),mat('kq%d'%t,['#f3c9d6','#ffe27a','#ff7a98'][t],.6),rot=(0,.31,a),bev=0)
        m=mat('kx'+k,k,.42,coat=.2)
        for i in range(4): s=.6-.14*i; P=[(x+s*math.cos(a*.35+i),y+s*math.sin(a*.35+i),.62+.17*i+a*.009) for a in range(19)]; tali(P,.15-.018*i,m); bola((x,y,.6+.17*i),s,m,3,(1,1,.3))
        bola((x,y,1.2),.14,m,3); beri((x,y,1.36),.15) if t!=1 else bola((x,y,1.38),.13,mat('cr','#d3122a',.12,coat=1),3)
        for i in range(26): a=R.random()*6.28;q=R.uniform(.2,.6); box((x+q*math.cos(a),y+q*math.sin(a),1.36-q*1.05+.03),(.08,.025,.025),mat('sp%d'%(i%4),['#ff4f7b','#3aa7ff','#ffffff','#ffb400'][i%4],.3),rot=(R.random()*3,R.random()*3,R.random()*3),bev=.008)
def tart():
    mula(ke=.35,jarak=6.6); pinggan('#e8486f'); m=mat('dg','#edb95c',.5,coat=.2); n=mat('nn','#d8860f',.18,coat=.9)
    P=[(-.75,-.35,.18),(-.05,-.62,.18),(.68,-.38,.18),(-.6,.42,.18),(.1,.12,.18),(.75,.42,.18),(-.3,-.1,.52),(.4,-.12,.52),(.05,.4,.5)]
    for x,y,z in P:
        putar([(0,0),(.32,0),(.39,.06),(.4,.16),(.3,.17),(0,.13)],m,l=(x,y,z),seg=40); bola((x,y,z+.15),.28,n,3,(1,1,.45))
        for i in range(12): a=i*.5236; bola((x+.36*math.cos(a),y+.36*math.sin(a),z+.14),.075,m,2)
        for d in(-1,1): 
            for r in(0,1.5708): o=box((x+d*.1*math.cos(r),y+d*.1*math.sin(r),z+.285),(.05,.46,.03),m,rot=(0,0,r),bev=.012)
W=int(os.environ.get('W',300)); SP=int(os.environ.get('SP',10))
for nm,g in(('red-velvet',rv),('coklat-moist',coklat),('cupcake',cupcake),('tart-nenas',tart)):
    g(); render(f'k/{nm}.png',W,W,SP,telus=True,pandang='Standard'); kemas(f'k/{nm}.png')
