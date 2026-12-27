"""Trees, palms, plants and flowers made of many small parts, so that they look grown and not built. Every one is a little different, but always the same in the same place."""
import math, random
from kit import tint, turn3, unit, cross, sub
G1=('#558a45','#61964e','#4a7c3e','#6f9f54'); G2=('#6b9c4d','#7aaa56','#5f8d47','#87b45f'); GD=('#3f6b39','#48753f','#527f43')
BARK=('#6b513c','#5f4735','#75593f')
def luck(b,k=0):
    x,y,z=b.pt(0,0,0); return random.Random(int(round(x*7.3)*73856093)^int(round(z*7.3)*19349663)^int(round(y*3)*83492791)^k)
def leafy(b,r,x,y,z,d,pal,up=0.,**k):
    b.ball(x,y,z,d,'leaf',name='Leaves',nc=1,hx=tint(r.choice(pal),r.uniform(.94,1.08)+up,r.uniform(-.02,.05)),**k)
def pad(b,r,x,y,z,a,e,w,pal,up=0.):
    """a flat bunch of leaves on the outside of a crown. a: direction, e: how far up it looks"""
    R=turn3(0,-math.degrees(a)+90,0); tilt=turn3(r.uniform(8,34)-e*24,0,r.uniform(-20,20)); from kit import mm
    b.add([x,y,z],[w,.34*w**.5,w*r.uniform(.62,.95)],'leaf',R=mm(R,mm(tilt,turn3(0,r.uniform(0,90),0))),name='LeafPad',nc=1,hx=tint(r.choice(pal),r.uniform(.92,1.10)+up,r.uniform(-.02,.05)))
def tree(b,h=14,s=1,pal=None,kind=None):
    """a real-looking tree: roots, a bent trunk, branches and layers of leaves. kinds: round, wide (flat umbrella), tall"""
    r=luck(b); pal=pal or r.choice((G1,G1,G2)); bark=r.choice(BARK); kind=kind or r.choice(('round','round','round','wide','tall'))
    with b.group('Tree'):
        d=1.05*s; lx,lz=r.uniform(-.5,.5)*s,r.uniform(-.5,.5)*s; p1=(lx*.4,h*.24,lz*.4); p2=(lx,h*.46,lz); p3=(lx*1.3,h*.70,lz*1.3)
        b.rod((0,-.3,0),p1,d,'trunk','Trunk',hx=bark); b.rod(p1,p2,d*.82,'trunk','Trunk',nc=1,hx=bark); b.rod(p2,p3,d*.55,'trunk','Trunk',nc=1,hx=bark)
        a0=r.uniform(0,6.28)
        for i in range(3): a=a0+i*2.09+r.uniform(-.3,.3); b.rod((math.cos(a)*d*1.1,-.25,math.sin(a)*d*1.1),(math.cos(a)*d*.2,h*.11,math.sin(a)*d*.2),d*.42,'trunk','Root',nc=1,hx=tint(bark,.94))
        RX,RY,cy={'round':(3.7*s,h*.235,h*.73),'wide':(5.0*s,h*.13,h*.80),'tall':(2.5*s,h*.33,h*.66)}[kind]
        for i in range(4):
            a=a0+.5+i*1.571+r.uniform(-.25,.25); q=RX*.62; b.rod((lx*.9,h*(.40+.04*i),lz*.9),(lx+math.cos(a)*q,cy-RY*.35,lz+math.sin(a)*q),.36*s,'trunk','Branch',nc=1,hx=bark); w=min(RX*.95,RY*1.7)*r.uniform(.92,1.08); leafy(b,r,lx+math.cos(a)*q*.95,cy-RY*.12+r.uniform(-.06,.06)*h,lz+math.sin(a)*q*.95,w,pal,-.20)
        if kind=='tall': [leafy(b,r,lx,cy+RY*t,lz,RX*1.25*(1-abs(t)*.35),pal,.08*t-.1) for t in(-.45,.1,.62)]
        else: leafy(b,r,lx,cy+RY*.30,lz,min(RX*1.35,RY*2.),pal,-.08)
        n={'round':19,'wide':20,'tall':17}[kind]
        for i in range(n):                                           # leaf pads spread evenly over the crown (golden angle)
            v=1-(i+.5)*1.72/n; a=a0+i*2.39996+r.uniform(-.15,.15); q=math.sqrt(max(0,1-v*v)); f=r.uniform(.94,1.12); pad(b,r,lx+math.cos(a)*q*RX*f,cy+v*RY*f,lz+math.sin(a)*q*RX*f,a,v,r.uniform(2.1,3.0)*s*(1.1 if kind=='wide' else .92 if kind=='tall' else 1.),pal,.13*v)
def _frond(b,r,x,y,z,a,L,w,rise,drop,pal,seg=3):
    """one palm leaf: two halves in a V along a bent rib, wide in the middle and pointed at the end"""
    ca,sa=math.cos(a),math.sin(a); side=(-sa,0,ca); T=(0,.24,.62,1.) if seg==3 else (0,.42,1.); W=(0,1.,.86,0) if seg==3 else (0,1.,0); P=[]; c=tint(r.choice(pal),r.uniform(.90,1.12),r.uniform(0,.06))
    for t in T: P.append((x+ca*L*t*(1-.12*t),y+rise*math.sin(t*2.1)-drop*t*t,z+sa*L*t*(1-.12*t)))
    for i in range(seg):
        d=unit(sub(P[i+1],P[i])); n=cross(side,d); n=[-u for u in n] if n[1]>0 else n                                                # n: down, square to the rib
        for q in(-1,1):
            e=[side[k]*q*w*.92+n[k]*w*.40 for k in range(3)]
            if i==0: b.tri(P[1],P[0],[P[1][k]+e[k] for k in range(3)],'leaf',.07,'Frond',hx=c)
            elif i==seg-1: b.tri(P[i],P[i+1],[P[i][k]+e[k]*W[i] for k in range(3)],'leaf',.07,'Frond',hx=tint(c,1.06))
            else: b.quad(P[i],P[i+1],[P[i+1][k]+e[k]*.93 for k in range(3)],[P[i][k]+e[k]*.93 for k in range(3)],'leaf',.07,'Frond',hx=tint(c,1.03))
PG=('#688f45','#76994c','#5c833f','#839f56')
def palm(b,h=16,s=1,n=13,seg=2,dates=2):
    """a date palm: ringed trunk, long bent leaves in a V, hanging dates and a few dry leaves"""
    r=luck(b,1); bark=r.choice(('#7b6249','#6f5841','#86694c'))
    with b.group('Palm'):
        lx,lz=r.uniform(-.7,.7)*s,r.uniform(-.7,.7)*s; m=3; pt=lambda t:(lx*t*t,h*t,lz*t*t); d0=1.28*s
        for i in range(m): b.rod((pt(i/m)[0],pt(i/m)[1]-(.3 if i==0 else .05),pt(i/m)[2]),pt((i+1)/m),d0*(1-.07*i),'trunk','Trunk',hx=bark,**({} if i==0 else dict(nc=1)))
        for i in range(4): t=(i+.7)/4.6; q=pt(t); b.cyl(q[0],q[1],q[2],d0*(1.10-.20*t),.16,'trunk',name='Ring',nc=1,hx=tint(bark,.82))
        x,y,z=pt(1); b.ball(x,y+.1,z,1.5*s,'trunk',name='Crown',nc=1,hx=tint(bark,.85)); a0=r.uniform(0,6.28)
        for i in range(n):                                           # young leaves stand up in the middle, old ones hang down
            k=i%3; _frond(b,r,x,y+.3*s,z,a0+i*2.39996+r.uniform(-.12,.12),(6.6,8.4,8.0)[k]*s*r.uniform(.93,1.07),(.54,.66,.62)[k]*s,(4.9,3.6,1.8)[k]*s,(1.3,3.6,5.6)[k]*s*r.uniform(.88,1.12),PG,seg)
        for i in range(dates): a=a0+.3+i*2.09; b.ball(x+math.cos(a)*.85*s,y-.75*s,z+math.sin(a)*.85*s,.95*s,'bread',name='Dates',nc=1,hx=('#b5702f','#9a5a26','#c98a3c')[i%3])
def palm2(b,h=16,s=1): palm(b,h,s,11,2,0)
def cypress(b,h=12):
    r=luck(b,2)
    with b.group('Cypress'):
        b.cyl(0,.9,0,.6,2.2,'trunk',name='Trunk'); n=8
        for i in range(n):
            t=i/(n-1); w=2.3*(1-t**2.2)*(.72+.28*min(1,t*4))+.32; y=1.6+(h-2.2)*(1-(1-t)**1.5); leafy(b,r,r.uniform(-.14,.14),y,r.uniform(-.14,.14),w*1.25,GD,.12*t)
def pine(b,h=18,s=1):
    """fir tree: many pointed boughs that hang down, longer at the bottom"""
    r=luck(b,3)
    with b.group('Pine'):
        b.rod((0,-.3,0),(0,h*.55,0),.85*s,'trunk','Trunk',hx='#5b4433'); b.rod((0,h*.55,0),(0,h*.9,0),.45*s,'trunk','Trunk',nc=1,hx='#5b4433'); T=7
        for k in range(T):
            t=k/T; y=h*(.17+.74*t); L=(h*.27*(1-t)**.85+.5)*s; n=8-k//2
            for q in range(n):
                a=k*.7+q*6.283/n+r.uniform(-.12,.12); ca,sa=math.cos(a),math.sin(a); w=L*.46; o=(0,y+L*.34,0); e=(ca*L,y-L*.16,sa*L); m=.62; l,u=[(ca*L*m-j*sa*w,y+L*.02-.12,sa*L*m+j*ca*w) for j in(-1,1)]; c=tint(r.choice(GD),r.uniform(.9,1.15)+.12*t)
                b.tri(o,l,u,'leaf',.16,'Bough',hx=c); b.tri(e,l,u,'leaf',.16,'Bough',hx=tint(c,1.1))
        [b.tri((0,h*1.0,0),(u*.55*s,h*.86,v*.55*s),(-u*.55*s,h*.86,-v*.55*s),'leaf',.16,'Bough',hx=GD[1]) for u,v in((1,0),(0,1))]
def bush(b,s=1,f=None):
    r=luck(b,4); pal=r.choice((G1,G2))
    with b.group('Bush'):
        for x,z,d in((0,0,2.1),(.95,.3,1.6),(-.95,-.2,1.7),(.2,-.85,1.5),(-.3,.8,1.4),(.1,.1,1.5)): leafy(b,r,x*s,d*.30*s+(.75*s if d==1.5 and x==.1 else 0),z*s,d*s,pal,.08 if x==.1 else -.04)
        for i in range(4): a=r.uniform(0,6.28); b.add([math.cos(a)*1.45*s,(.5+.9*r.random())*s,math.sin(a)*1.25*s],[.7*s,.08,.5*s],'leaf',R=turn3(r.uniform(-50,50),r.uniform(0,360),r.uniform(-30,30)),name='Twig',nc=1,hx=tint(pal[0],1.15))
        if f: [bloom(b,r,(1.05*math.cos(i*.9))*s,(.95+.45*(i%3))*s,1.0*math.sin(i*.9)*s,.42*s,f) for i in range(6)]
def bloom(b,r,x,y,z,d,c,eye=True,mid=True,**k):
    """one flower: petals crosswise and a small middle, looking up and a bit to one side"""
    from kit import mm
    R=turn3(r.uniform(-32,32),r.uniform(0,360),r.uniform(-32,32)); t=r.uniform(.94,1.06); h=k.pop('hx',None)
    for q in((0,90) if eye else (0,)): b.oval(x,y,z,d*1.15,d*.20,d*.52,c,'Flower',R=mm(R,turn3(0,q,0)),**(dict(hx=tint(h,t)) if h else {}),**k)
    if not eye: b.oval(x,y,z,d*.95,d*.20,d*.60,c,'Flower',R=mm(R,turn3(0,80,0)),**k)
    if mid: b.ball(x+R[0][1]*d*.09,y+R[1][1]*d*.09,z+R[2][1]*d*.09,d*.27,'petal_yellow' if c!='petal_yellow' else 'orange',name='FlowerMiddle',nc=1)
def flowerbed(b,w=8,d=3,f=('petal_red','petal_yellow','petal_pink'),edge='stone'):
    r=luck(b,5)
    with b.group('FlowerBed'):
        for x0,x1,z0,z1 in((-w/2,w/2,-d/2,-d/2+.35),(-w/2,w/2,d/2-.35,d/2),(-w/2,-w/2+.35,-d/2+.35,d/2-.35),(w/2-.35,w/2,-d/2+.35,d/2-.35)): b.box(x0,x1,0,.7,z0,z1,edge,'Edge')
        b.box(-w/2+.35,w/2-.35,0,.5,-d/2+.35,d/2-.35,'soil','Soil'); n=max(2,int(w/1.5)); m=max(1,int(d/1.55)); k=0
        for i in range(n):
            for j in range(m):
                x=-w/2+.95+i*(w-1.9)/max(1,n-1)+r.uniform(-.16,.16); z=(-d/2+.9+j*(d-1.8)/max(1,m-1) if m>1 else 0)+r.uniform(-.14,.14); q=r.uniform(.85,1.12); leafy(b,r,x,.62,z,1.0*q,G2,-.05); k+=1; c=f[(i+j)%len(f)]
                b.add([x+r.uniform(-.3,.3),.95*q,z+r.uniform(-.3,.3)],[1.2,.1,.8],'leaf',R=turn3(r.uniform(-30,30),r.uniform(0,360),r.uniform(-30,30)),name='Twig',nc=1,hx=tint(G2[1],r.uniform(.9,1.1)))
                bloom(b,r,x+r.uniform(-.2,.2),1.34*q,z+r.uniform(-.2,.2),.66,c)
                if k%2: bloom(b,r,x+r.choice((-.42,.42)),1.12*q,z+r.uniform(-.3,.3),.5,c,mid=False)
def hedge(b,x0,x1,h=4,d=1.6,name='Hedge',y0=0):
    """clipped hedge along X: pieces that are not quite the same, and loose leaves on top"""
    r=luck(b,6); L=x1-x0; n=max(1,round(L/3.4)); u=L/n
    for i in range(n):
        g=r.uniform(-.10,.10); j=r.uniform(-.05,.05); b.box(x0+u*i,x0+u*(i+1),y0,h+g,-d/2-j,d/2+j,'leaf',name,hx=tint(G1[0],r.uniform(.9,1.1),r.uniform(-.01,.04)))
        for q in range(2): b.add([x0+u*(i+r.random()),h+g+.05,r.uniform(-.4,.4)*d],[r.uniform(.5,1.),.1,r.uniform(.4,.7)],'leaf',R=turn3(r.uniform(-30,30),r.uniform(0,360),r.uniform(-30,30)),name='HedgeLeaf',nc=1,hx=tint(G2[0],r.uniform(.95,1.12)))
def planter(b,w,d=2,h=1.6,st='stone'):
    with b.group('Planter'):
        b.box(-w/2,w/2,0,h-.2,-d/2,d/2,st); [b.box(x0,x1,h-.2,h,z0,z1,st,'Rim') for x0,x1,z0,z1 in((-w/2-.08,w/2+.08,-d/2-.08,-d/2+.2),(-w/2-.08,w/2+.08,d/2-.2,d/2+.08),(-w/2-.08,-w/2+.2,-d/2+.2,d/2-.2),(w/2-.2,w/2+.08,-d/2+.2,d/2-.2))]
        b.box(-w/2+.2,w/2-.2,h-.2,h-.12,-d/2+.2,d/2-.2,'soil','Soil',nc=1); r=luck(b,7); n=max(1,round((w-.4)/1.25))
        for i in range(n):
            x=-w/2+.2+(w-.4)*(i+.5)/n; leafy(b,r,x,h+.42,r.uniform(-.1,.1),min(1.5,d*.82)*r.uniform(.92,1.1),G1,-.03); leafy(b,r,x+r.uniform(-.3,.3),h+.88,r.uniform(-.2,.2),min(1.0,d*.55)*r.uniform(.9,1.1),G2,.05)
def blade(b,r,x,y,z,a,L,w,rise,drop,c,name='Leaf',st='green'):
    """a long leaf that bends over: wide in the middle, pointed at the end"""
    ca,sa=math.cos(a),math.sin(a); P=[(x+ca*L*t*(1-.15*t),y+rise*math.sin(t*1.9)-drop*t*t,z+sa*L*t*(1-.15*t)) for t in(0,.45,1.)]; l,u=[(P[1][0]-q*sa*w,P[1][1]-.06*w,P[1][2]+q*ca*w) for q in(-1,1)]
    b.tri(P[0],l,u,st,.05,name,hx=c); b.tri(P[2],l,u,st,.05,name,hx=tint(c,1.08))
def leaf(b,p,q,w,c,name='Leaf',st='green',roll=0,t=.07):
    """a rounded leaf from p to q (one part)"""
    v=sub(q,p); L=math.sqrt(sum(u*u for u in v)); Z=[u/L for u in v]; X=unit(cross([0,1,0],Z)) if abs(Z[1])<.97 else [1,0,0]; Y=cross(Z,X); 
    if roll: k,m=math.cos(roll),math.sin(roll); X,Y=[k*u+m*v for u,v in zip(X,Y)],[k*v-m*u for u,v in zip(X,Y)]
    from kit import cols
    b.oval(*[(u+v)/2 for u,v in zip(p,q)],w,t,L,st,name,R=cols(X,Y,Z),hx=c)
def plant(b,h=4.5,pot='marble',kind=None):
    """indoor plant in a pot: big round leaves, a small palm, sword leaves, or a hanging fern"""
    r=luck(b,8); kind=kind if kind is not None else r.choice(('big','big','palm','sword','fern'))
    with b.group('Plant'):
        b.cyl(0,.60,0,1.30,1.20,pot,name='Pot'); b.cyl(0,1.25,0,1.5,.18,pot,name='PotRim',nc=1); b.cyl(0,1.34,0,1.26,.06,'soil',name='Soil',nc=1); y=1.36; H=h-1.36; A=2.39996
        if kind=='sword':
            for i in range(11): a=i*A; q=.08+.03*i; L=H*r.uniform(.66,1.)*(1-.02*i); x,z=math.cos(a)*q,math.sin(a)*q; leaf(b,(x,y-.25,z),(x*2.4,y+L,z*2.4),.36,tint('#4d7d49',r.uniform(.85,1.2)),roll=a)
        elif kind=='palm':
            for i in range(3): a=i*2.1; b.rod((math.cos(a)*.15,y-.05,math.sin(a)*.15),(math.cos(a)*.34,y+H*.42,math.sin(a)*.34),.11,'trunk','Stem',nc=1,hx='#8a9a55')
            for i in range(14):
                a=i*A; k=i%3; L=1.7*r.uniform(.85,1.1); e=(.75,.35,-.1)[k]; m=(math.cos(a)*L*.55,y+H*.42+H*(.42,.33,.2)[k],math.sin(a)*L*.55); o=(math.cos(a)*L,m[1]+(e-.35)*.9,math.sin(a)*L); c=tint('#5a8e49',r.uniform(.85,1.15)); leaf(b,(math.cos(a)*.1,y+H*.36,math.sin(a)*.1),m,.24,c); leaf(b,[u*.96+v*.04 for u,v in zip(m,o)],o,.30,tint(c,1.06))
        elif kind=='fern':
            for i in range(20): a=i*A; k=i%4; L=(1.0,1.25,1.4,1.3)[k]*r.uniform(.9,1.1); m=(math.cos(a)*L*.55,y+H*(.62,.46,.30,.16)[k],math.sin(a)*L*.55); leaf(b,(0,y-.05,0),m,.17,tint('#558c46',r.uniform(.85,1.1))); leaf(b,m,(math.cos(a)*L,m[1]-(.0,.18,.35,.45)[k],math.sin(a)*L),.24,tint('#639a50',r.uniform(.9,1.12)))
        else:
            b.rod((0,y-.05,0),(.08,y+H*.72,.05),.17,'trunk','Stem',nc=1,hx='#7a6146'); n=13
            for i in range(n):
                t=i/(n-1); a=i*A; L=(1.35-.45*t)*r.uniform(.9,1.1); o=(.06*t,y+H*(.10+.62*t),.04*t); e=(o[0]+math.cos(a)*L,o[1]+H*(.10+.12*t),o[2]+math.sin(a)*L); leaf(b,[u*.8+v*.2 for u,v in zip(o,e)],e,.74-.16*t,tint('#457b43',r.uniform(.85,1.2)),roll=r.uniform(-.25,.25))
def pebbles(b,x0,x1,z0,z1,n,y=0,st='rock'):
    r=luck(b,9)
    for i in range(n): d=r.uniform(.3,1.1); b.oval(r.uniform(x0,x1),y+d*.12,r.uniform(z0,z1),d,d*.6,d*r.uniform(.6,1.),st,'Stone',R=turn3(r.uniform(-15,15),r.uniform(0,360),0),hx=tint('#8f887e',r.uniform(.8,1.15)))
def boulder(b,d=6,st='rock',y=0,k=0):
    """a natural rock: a few tilted blocks and lumps sunk into the ground"""
    r=luck(b,10+k)
    with b.group('Boulder'):
        b.ball(0,y+d*.10,0,d*.86,st,name='Rock')
        for i in range(5): a=i*1.257+r.uniform(-.3,.3); q=d*r.uniform(.42,.6); b.add([math.cos(a)*d*.30,y+q*r.uniform(.12,.32),math.sin(a)*d*.30],[q,q*r.uniform(.7,1.),q*r.uniform(.8,1.1)],st,R=turn3(r.uniform(-28,28),r.uniform(0,360),r.uniform(-28,28)),name='Rock',nc=1,hx=tint('#8a8279',r.uniform(.88,1.1)))
def tuft(b,x,y,z,s=1.,c=('#6f9a4a','#7fa858','#8fae5e')):
    """a tuft of tall grass"""
    r=luck(b,int(x*31+z*17)); a0=r.uniform(0,6)
    for i in range(4): blade(b,r,x,y,z,a0+i*1.6,.75*s,.09*s,1.0*s,.25*s,r.choice(c),'Tuft')
def reeds(b,x,y,z,n=5):
    r=luck(b,int(x*13+z*7))
    for i in range(n): u,v=x+r.uniform(-.7,.7),z+r.uniform(-.7,.7); L=r.uniform(2.4,4.2); b.rod((u,y-.4,v),(u+r.uniform(-.3,.3),y+L,v+r.uniform(-.3,.3)),.08,'green','Reed',nc=1,hx='#6f8f4a'); b.rod((u,y+L*.80,v),(u+.02,y+L*.98,v),.24,'brown','ReedHead',nc=1) if i%2==0 else None
