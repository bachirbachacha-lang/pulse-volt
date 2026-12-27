"""Trees, rocks, flowers and crops of the open land. Every thing has a close-up shape, a simple one for further away (_m) and one for far away (_f).
They are only shapes to copy: every device puts them around its own player (client module Wild), at the places the shared module Growth works out.
python3 wildthings.py : writes out/wild.json, and the test scene out/wildyard.json"""
import math, json, random, sys
import kit
from kit import Kit, tint, turn3
from nature import luck, leafy, pad, _frond, PG, G1, G2, GD, BARK, blade, leaf, pebbles, reeds, bloom
N=dict(nc=1)
PINE=('#44723a','#4d7d42','#578a49'); SNOW=('#dfe8ea','#cfdcdc','#eef4f5')
def pine(b,h,snow=0):
    """fir: seven rings of hanging boughs around a slim dark middle"""
    r=luck(b,3); L0=h*.25; b.rod((0,-1,0),(0,h*.6,0),.034*h,'trunk','Trunk',hx='#5b4433'); b.oval(0,h*.40,0,L0*.62,h*.52,L0*.62,'leaf','Core',hx='#2f5229'); b.oval(0,h*.68,0,L0*.34,h*.42,L0*.34,'leaf','Core',hx='#365c2e')
    T=7
    for k in range(T):
        t=k/T; y=h*(.17+.76*t); L=L0*(1-t)**.9+.025*h; n=(7,7,6,6,5,5,4)[k]
        for q in range(n):
            a=k*.8+q*6.283/n+r.uniform(-.14,.14); ca,sa=math.cos(a),math.sin(a); w=L*.46; hi=L*.50; l,u=[(ca*L*.12-j*sa*w,y+hi,sa*L*.12+j*ca*w) for j in(-1,1)]; LL=L*r.uniform(.9,1.1); e=(ca*LL,y-L*.16,sa*LL); c=tint(r.choice(PINE),r.uniform(.88,1.14)+.12*t); st='leaf'
            if snow and (k+q)%3<snow: c=tint(r.choice(SNOW),r.uniform(.94,1.03)); st='snow'
            b.tri(e,l,u,st,.18,'Bough',hx=c)
    [b.tri((0,h*1.02,0),(u*.032*h,h*.86,v*.032*h),(-u*.032*h,h*.86,-v*.032*h),'leaf' if not snow else 'snow',.16,'Bough',hx=PINE[2] if not snow else SNOW[0]) for u,v in((1,0),(0,1))]
def pine_m(b,h,snow=0):
    L=h*.24; b.rod((0,-1,0),(0,h*.3,0),.034*h,'trunk','Trunk',hx='#5b4433'); b.oval(0,h*.40,0,L*.8,h*.56,L*.8,'leaf','Core',hx='#2f5229')
    for i in range(3):
        a=i*math.pi/3; ca,sa=math.cos(a),math.sin(a); c=tint(PINE[i],.92); b.tri((0,h,0),(ca*L,h*.12,sa*L),(-ca*L,h*.12,-sa*L),'leaf',.4,'Bough',hx=c)
        if snow: b.tri((0,h*1.01,0),(ca*L*.62,h*.46,sa*L*.62),(-ca*L*.62,h*.46,-sa*L*.62),'snow',.6,'Snow',hx=SNOW[i])
def pine_f(b,h,snow=0): b.oval(0,h*.47,0,h*.27,h*1.04,h*.27,'leaf','Far',hx='#406b36' if not snow else '#7d958a')
def oak(b,h,s,pal,kind='round',bark=None):
    r=luck(b); bark=bark or r.choice(BARK); d=1.15*s; lx,lz=r.uniform(-.6,.6)*s,r.uniform(-.6,.6)*s; p1=(lx*.6,h*.36,lz*.6); p2=(lx*1.2,h*.66,lz*1.2)
    b.rod((0,-1,0),p1,d,'trunk','Trunk',hx=bark); b.rod(p1,p2,d*.66,'trunk','Trunk',hx=bark,**N); a0=r.uniform(0,6.28); RX,RY,cy={'round':(3.9*s,h*.25,h*.72),'wide':(5.6*s,h*.13,h*.82),'tall':(2.6*s,h*.33,h*.65)}[kind]
    for i in range(3): a=a0+i*2.09; b.rod((math.cos(a)*d*1.1,-.6,math.sin(a)*d*1.1),(math.cos(a)*d*.2,h*.10,math.sin(a)*d*.2),d*.42,'trunk','Root',hx=tint(bark,.94),**N)
    for i in range(4):
        a=a0+.5+i*1.571+r.uniform(-.25,.25); q=RX*.60; b.rod((lx*.7,h*(.38+.04*i),lz*.7),(lx+math.cos(a)*q,cy-RY*.3,lz+math.sin(a)*q),.38*s,'trunk','Branch',hx=bark,**N); leafy(b,r,lx+math.cos(a)*q*.95,cy-RY*.10,lz+math.sin(a)*q*.95,min(RX*1.0,RY*1.75)*r.uniform(.92,1.08),pal,-.16)
    leafy(b,r,lx,cy+RY*.34,lz,min(RX*1.35,RY*2.),pal,-.05)
    if kind=='tall': leafy(b,r,lx,cy-RY*.35,lz,RX*1.3,pal,-.1)
    n=22
    for i in range(n):                                                   # small bunches of leaves all over the crown
        v=1-(i+.5)*1.75/n; a=a0+i*2.39996; q=math.sqrt(max(0,1-v*v)); f=r.uniform(.86,1.04); w=r.uniform(1.5,2.3)*s*(1.1 if kind=='wide' else 1)
        if i%2: b.ball(lx+math.cos(a)*q*RX*f*.92,cy+v*RY*f*.92,lz+math.sin(a)*q*RX*f*.92,w*1.1,'leaf',name='Leaves',hx=tint(r.choice(pal),r.uniform(.92,1.10)+.12*v,r.uniform(-.02,.05)),**N)
        else: pad(b,r,lx+math.cos(a)*q*RX*f,cy+v*RY*f,lz+math.sin(a)*q*RX*f,a,v,w,pal,.12*v)
def oak_m(b,h,s,pal,kind='round',bark=None):
    r=luck(b); bark=bark or BARK[0]; RX,RY,cy={'round':(3.9*s,h*.25,h*.72),'wide':(5.6*s,h*.13,h*.82),'tall':(2.6*s,h*.33,h*.65)}[kind]; b.rod((0,-1,0),(0,cy-RY*.3,0),1.1*s,'trunk','Trunk',hx=bark)
    b.oval(0,cy,0,RX*2.0,RY*2.05,RX*1.9,'leaf','Leaves',hx=pal[0]); [b.oval(math.cos(a)*RX*.45,cy+RY*e,math.sin(a)*RX*.45,RX*1.25,RY*1.3,RX*1.25,'leaf','Leaves',hx=tint(pal[i%len(pal)],1.06)) for i,(a,e) in enumerate(((.4,.35),(2.5,.2),(4.6,-.15)))]
def oak_f(b,h,s,pal,kind='round',bark=None): RX,RY,cy={'round':(3.9*s,h*.25,h*.72),'wide':(5.6*s,h*.13,h*.82),'tall':(2.6*s,h*.33,h*.65)}[kind]; b.oval(0,cy,0,RX*2.1,RY*2.2,RX*2.1,'leaf','Far',hx=tint(pal[0],.97)); b.rod((0,-1,0),(0,cy-RY*.6,0),1.1*s,'trunk','Trunk',hx=bark or BARK[0],**N)
def palm(b,h,s):
    r=luck(b,1); bark=r.choice(('#7b6249','#6f5841','#86694c')); lx,lz=.9*s,.5*s; pt=lambda t:(lx*t*t,h*t,lz*t*t); d0=1.28*s
    for i in range(3): p,q=pt(i/3),pt((i+1)/3); b.rod((p[0],p[1]-(1 if i==0 else .05),p[2]),q,d0*(1-.07*i),'trunk','Trunk',hx=bark,**({} if i==0 else N))
    for i in range(4): t=(i+.7)/4.6; q=pt(t); b.cyl(q[0],q[1],q[2],d0*(1.10-.20*t),.16,'trunk',name='Ring',hx=tint(bark,.82),**N)
    x,y,z=pt(1); b.ball(x,y+.1,z,1.5*s,'trunk',name='Crown',hx=tint(bark,.85),**N); a0=r.uniform(0,6.28)
    for i in range(11): k=i%3; _frond(b,r,x,y+.3*s,z,a0+i*2.39996,(6.6,8.4,8.0)[k]*s,(.60,.74,.68)[k]*s,(4.9,3.6,1.8)[k]*s,(1.3,3.6,5.6)[k]*s,PG,2)
    for i in range(3): a=a0+.3+i*2.09; b.ball(x+math.cos(a)*.85*s,y-.75*s,z+math.sin(a)*.85*s,.95*s,'bread',name='Dates',hx=('#b5702f','#9a5a26','#c98a3c')[i],**N)
def palm_m(b,h,s):
    x,z=.9*s,.5*s; b.rod((0,-1,0),(x,h,z),1.2*s,'trunk','Trunk',hx='#7b6249')
    for i in range(8): a=i*2.39996; L=7.6*s; k=i%2; b.beam((x,h+.4*s,z),(x+math.cos(a)*L,h+(1.4 if k else -3.0)*s,z+math.sin(a)*L),1.5*s,.16,'leaf','Frond',hx=PG[i%4],**N)
def palm_f(b,h,s): x,z=.9*s,.5*s; b.rod((0,-1,0),(x,h,z),1.2*s,'trunk','Trunk',hx='#7b6249',**N); b.oval(x,h-.4*s,z,13*s,4.6*s,13*s,'leaf','Far',hx='#6d9247')
def cactus(b,h,s):
    c='#5f8a55'; n=8; b.cyl(0,h/2-.5,0,1.7*s,h+1,'green',name='Cactus',hx=c); b.ball(0,h,0,1.7*s,'green',name='Cactus',hx=c,**N)
    for i in range(n): a=i*6.283/n; b.box(math.cos(a)*.85*s-.07,math.cos(a)*.85*s+.07,0,h,math.sin(a)*.85*s-.07,math.sin(a)*.85*s+.07,'green','Rib',hx=tint(c,1.18),**N)
    for sd,y,u in((1,h*.42,h*.30),(-1,h*.55,h*.24)): b.cyl(sd*1.4*s,y,0,1.05*s,2.4*s,'green','x','Cactus',hx=c,**N); b.ball(sd*2.4*s,y,0,1.05*s,'green',name='Cactus',hx=c,**N); b.cyl(sd*2.4*s,y+u/2,0,1.05*s,u,'green',name='Cactus',hx=c,**N); b.ball(sd*2.4*s,y+u,0,1.05*s,'green',name='Cactus',hx=c,**N)
    b.ball(.3*s,h+.8*s,.1,.5*s,'petal_pink',name='Flower',**N)
def cactus_m(b,h,s): c='#5f8a55'; b.cyl(0,h/2-.5,0,1.7*s,h+1.6,'green',name='Cactus',hx=c); [(b.cyl(sd*1.5*s,y,0,1.05*s,2.8*s,'green','x','Cactus',hx=c,**N),b.cyl(sd*2.4*s,y+u/2,0,1.05*s,u+.8,'green',name='Cactus',hx=c,**N)) for sd,y,u in((1,h*.42,h*.30),(-1,h*.55,h*.24))]
def bush(b,s,pal,f=None):
    r=luck(b,4)
    for x,z,d in((0,0,2.3),(1.0,.3,1.7),(-1.0,-.2,1.8),(.2,-.9,1.6),(-.3,.9,1.5)): leafy(b,r,x*s,d*.28*s,z*s,d*s,pal,-.02)
    for i in range(5): a=i*1.25; pad(b,r,math.cos(a)*1.2*s,(.7+.25*(i%3))*s,math.sin(a)*1.1*s,a,.3,1.1*s,pal,.08)
    if f: [bloom(b,r,math.cos(i*1.1)*1.15*s,(.95+.3*(i%3))*s,math.sin(i*1.1)*1.1*s,.5*s,f,eye=False,mid=False) for i in range(6)]
def bush_m(b,s,pal,f=None): b.oval(0,.55*s,0,3.4*s,1.9*s,3.2*s,'leaf','Leaves',hx=pal[0])
def drybush(b,s):
    r=luck(b,6)
    for i in range(10): a=i*2.39996; e=r.uniform(.5,1.1); L=r.uniform(1.3,2.1)*s; q=(math.cos(a)*L*math.cos(e),L*math.sin(e),math.sin(a)*L*math.cos(e)); b.rod((0,-.2,0),q,.10*s,'trunk','Twig',hx=tint('#a58f62',r.uniform(.8,1.12)),**N)
    for i in range(6): a=i*1.05+.3; b.oval(math.cos(a)*1.1*s,(.7+.3*(i%3))*s,math.sin(a)*1.1*s,.9*s,.28*s,.6*s,'leaf','Leaves',hx=tint('#93955a',r.uniform(.88,1.12)))
def fern(b,s):
    r=luck(b,5)
    for i in range(9): a=i*2.39996; k=i%3; L=(1.5,2.0,2.2)[k]*s; m=(math.cos(a)*L*.5,(1.5,1.1,.7)[k]*s,math.sin(a)*L*.5); leaf(b,(0,.05,0),m,.42*s,tint('#4f8840',r.uniform(.88,1.1))); leaf(b,m,(math.cos(a)*L,m[1]*.55,math.sin(a)*L),.5*s,tint('#5c9649',r.uniform(.9,1.12)))
def rock(b,d,c,st='rock',cap=None):
    r=luck(b,10); b.ball(0,d*.06,0,d*.9,st,name='Rock',hx=c)
    for i in range(6): a=i*1.047+r.uniform(-.3,.3); q=d*r.uniform(.42,.64); b.add([math.cos(a)*d*.30,q*r.uniform(.12,.40),math.sin(a)*d*.30],[q,q*r.uniform(.7,1.),q*r.uniform(.8,1.1)],st,R=turn3(r.uniform(-28,28),r.uniform(0,360),r.uniform(-28,28)),name='Rock',hx=tint(c,r.uniform(.88,1.1)),**N)
    if cap: b.oval(0,d*.40,0,d*.86,d*.30,d*.8,cap,'RockTop',hx='#f3f7f9'); b.oval(d*.28,d*.28,d*.2,d*.5,d*.2,d*.44,cap,'RockTop',hx='#eef3f6')
def rock_m(b,d,c,st='rock',cap=None): r=luck(b,10); b.ball(0,d*.06,0,d*.92,st,name='Rock',hx=c); b.add([d*.16,d*.18,-d*.1],[d*.62,d*.5,d*.58],st,R=turn3(18,40,12),name='Rock',hx=tint(c,1.07),**N); (b.oval(0,d*.40,0,d*.86,d*.30,d*.8,cap,'RockTop',hx='#f3f7f9') if cap else None)
def rock_f(b,d,c,st='rock',cap=None): b.add([0,d*.10,0],[d*.86,d*.7,d*.8],st,R=turn3(16,30,12),name='Far',hx=c if not cap else '#dfe6ea',**N)
def flowers(b,cs,k=0):
    r=luck(b,12+k)
    for i in range(11):
        a=i*2.39996; q=.55+.62*math.sqrt(i); x,z=math.cos(a)*q,math.sin(a)*q; h=r.uniform(.9,1.5); c=cs[i%len(cs)]; b.rod((x*.92,-.1,z*.92),(x,h,z),.07,'green','Stem',hx='#6f9a4a',**N); bloom(b,r,x,h+.05,z,.62,c,eye=False,mid=False); b.ball(x,h+.13,z,.2,'petal_yellow' if c!='petal_yellow' else 'orange',name='FlowerMiddle',**N)
        if i%2: leaf(b,(x*.92,.1,z*.92),(x*.92+math.cos(a+1)*.6,.55,z*.92+math.sin(a+1)*.6),.2,'#6f9a4a')
def riverstones(b,s): pebbles(b,-3.4*s,3.4*s,-3*s,3*s,10,0); b.oval(.5,.35*s,0,2.4*s,1.5*s,2*s,'rock','Stone',hx='#857f76')
def shells(b,k=0):
    r=luck(b,20+k)
    for i in range(6): x,z=r.uniform(-3,3),r.uniform(-3,3); b.oval(x,.06,z,.5,.22,.42,'sandstone','Shell',R=turn3(0,r.uniform(0,360),12),hx=('#f3e3d3','#f0cdb9','#e7d6e6')[i%3])
    if k==0: x,z=1.2,-.8; b.oval(x,.10,z,.5,.2,.5,'coral','Starfish'); [b.oval(x+math.cos(a)*.42,.08,z+math.sin(a)*.42,.72,.14,.26,'coral','Starfish',R=turn3(0,-math.degrees(a),0)) for a in[i*1.2566 for i in range(5)]]
    else: b.oval(-1,.12,1,1.5,.24,.4,'green','Seaweed',R=turn3(0,40,0),hx='#5e7a3f'); b.oval(-.4,.1,1.5,1.2,.2,.32,'green','Seaweed',R=turn3(0,-20,0),hx='#6b8548')
def driftwood(b): b.rod((-3.6,.35,0),(1.2,.6,.3),.8,'trunk','Wood',hx='#a89c8a'); b.rod((1.2,.6,.3),(4.2,1.7,-.6),.6,'trunk','Wood',hx='#a1937f',**N); b.rod((-.6,.5,.1),(-1.4,1.9,1.3),.34,'trunk','Wood',hx='#b1a593',**N); b.rod((2.2,.9,0),(3.0,2.1,1.0),.26,'trunk','Wood',hx='#a89c8a',**N)
def log(b): b.rod((-4.5,.75,0),(4.5,.85,.4),1.7,'trunk','Log',hx='#6b513c'); [b.cyl(s*4.52+0,.8,.2 if s>0 else 0,1.5,.12,'bread','x','LogEnd',hx='#c7a67c',**N) for s in(-1,1)]; b.oval(-1,1.5,.1,3.6,.5,1.5,'leaf','Moss',hx='#6f8f45'); b.oval(2,1.45,.2,2.2,.5,1.4,'leaf','Moss',hx='#7a9a4e'); b.rod((1,1.4,.2),(1.8,2.8,.9),.42,'trunk','Stub',hx='#5f4735',**N); [(b.cyl(x,1.9,.3,.18,.7,'cream',name='Stem',**N),b.oval(x,2.25,.3,.8,.34,.8,'bread','Cap',hx='#a9713f')) for x in(-2.2,-2.8)]
def mushrooms(b): r=luck(b,22); [(b.cyl(x,h/2,z,.26*h**.5,h,'cream',name='Stem',**N),b.oval(x,h+.05,z,1.05*h**.6,.55*h**.6,1.05*h**.6,'bread','Cap',hx=('#a9713f','#8f5a30','#b98550')[i%3])) for i,(x,z,h) in enumerate(((0,0,1.1),(.9,.3,.7),(-.7,.5,.8),(.3,-.9,.55),(-.4,-.8,.45)))]
# crops: rows of 16 studs along X
def wheat(b): r=luck(b,30); b.box(-8,8,-.8,2.3,-1.5,1.5,'straw','Wheat',hx='#c8a553',**N); [b.add([-7.3+1.62*i,2.5+r.uniform(-.1,.25),r.uniform(-.8,.8)],[1.5,.9,2.2],'straw',R=turn3(r.uniform(-22,22),r.uniform(-20,20),r.uniform(-16,16)),name='Ears',hx=tint('#e0bf6c',r.uniform(.9,1.08)),**N) for i in range(10)]
def wheat_m(b): b.box(-8.2,8.2,-.8,2.7,-1.7,1.7,'straw','Wheat',hx='#d4b25e',**N)
def sunflower(b):
    r=luck(b,31)
    for i in range(5): x=-6.4+3.2*i+r.uniform(-.3,.3); h=r.uniform(4.6,5.6); b.rod((x,-.4,0),(x+.1,h,.1),.2,'green','Stem',hx='#6c8f3f',**N); [leaf(b,(x,h*e,0),(x+math.cos(a)*1.3,h*e+.2,math.sin(a)*1.3),.8,tint('#6f9a45',r.uniform(.9,1.1))) for a,e in((r.uniform(0,3),.45),(r.uniform(3,6),.65))]; R=turn3(-24,r.uniform(-14,14),0); b.oval(x+.1,h+.2,-.15,1.9,1.9,.3,'petal_yellow','Petals',R=R,hx='#f4bd2e'); b.oval(x+.1,h+.24,-.30,.95,.95,.3,'brown','Seeds',R=R,hx='#5a3b22')
def sunflower_m(b): b.box(-8.2,8.2,-.8,4.0,-.9,.9,'leaf','Green',hx='#6d9444',**N); b.box(-8.2,8.2,4.0,5.6,-.8,.6,'straw','Petals',hx='#eab931',**N)
def lavender(b): r=luck(b,32); b.box(-8,8,-.6,.7,-.9,.9,'leaf','Green',hx='#7f9a72',**N); [b.oval(-6.7+2.24*i,1.05,r.uniform(-.1,.1),2.5,1.9,2.2,'petal_pink','Lavender',hx=tint('#8d79c4',r.uniform(.9,1.1))) for i in range(7)]; [b.rod((-7+1.4*i,1.2,r.uniform(-.6,.6)),(-7+1.4*i+r.uniform(-.3,.3),2.5+r.uniform(0,.3),r.uniform(-.9,.9)),.22,'petal_pink','Spike',hx=tint('#9f8ad4',r.uniform(.9,1.1)),**N) for i in range(11)]
def lavender_m(b): b.box(-8.2,8.2,-.6,1.9,-1.1,1.1,'straw','Lavender',hx='#8f7cc6',**N)
def greens(b): r=luck(b,33); [(b.ball(x,.7,0,1.7,'leaf',name='Cabbage',hx='#8fbf6a',**N),[leaf(b,(x,.2,0),(x+math.cos(a)*1.5,.9,math.sin(a)*1.5),1.2,tint('#6fa854',r.uniform(.9,1.1))) for a in(i*1.26 for i in range(5))]) for x in(-6.4,-3.2,0,3.2,6.4)]
def greens_m(b): [b.oval(x,.5,0,3.0,1.7,2.4,'leaf','Cabbage',hx='#7db35c') for x in(-6.4,-3.2,0,3.2,6.4)]
def vines(b):
    r=luck(b,34); b.box(-8.2,-7.8,-1,5.6,-.2,.2,'oakw','Post',hx='#8a6c4a'); [b.box(-8,8,y-.04,y+.04,-.04,.04,'zinc','Wire',**N) for y in(2.6,4.4)]
    for i in range(6): x=-6.7+2.68*i; b.rod((x,-.5,0),(x+.2,2.4,0),.26,'trunk','Vine',hx='#6b513c',**N); leafy(b,r,x,3.6+r.uniform(-.2,.3),0,2.3,G1,-.05); pad(b,r,x+1.2,3.0,-.8,-1.5,0,1.6,G2,.04); pad(b,r,x+.6,4.6,.7,1.5,.5,1.7,G2,.08); b.oval(x+.5,2.35,-.75,.7,1.1,.6,'purple','Grapes',hx='#5d3f7d')
def vines_m(b): b.box(-8.2,8.2,1.9,5.0,-1.0,1.0,'leaf','Vines',hx='#5f8f48',**N); b.box(-8.2,-7.8,-1,5.4,-.2,.2,'oakw','Post',hx='#8a6c4a',**N)
def slab(c,h,st='straw'): return lambda b:b.box(-16.2,16.2,-3,h,-16.2,16.2,st,'Field',hx=c,**N)
def post(b): b.box(-.28,.28,-1,3.0,-.14,.14,'whiteboard','Post',**N); b.box(-.29,.29,2.2,2.7,-.15,.15,'dark','Band',**N); b.box(-.1,.1,2.28,2.62,-.18,.18,'red','Reflector',**N)
OLIVE=('#7f8f4a','#8b9a55','#748544'); BIR=('#86ad55','#93b963','#7aa24c'); GOLD=('#d0a53c','#c4922f','#dcb850'); FRUIT=('#5f9447','#6ea152','#558a40')
SHAPES={}
def three(n,near,mid=None,far=None,*a,**k):
    SHAPES[n]=lambda b:near(b,*a,**k)
    if mid: SHAPES[n+'_m']=lambda b:mid(b,*a,**k)
    if far: SHAPES[n+'_f']=lambda b:far(b,*a,**k)
for i,h in enumerate((24,31,39)): three(f'Pine{i+1}',pine,pine_m,pine_f,h)
for i,h in enumerate((22,30)): three(f'SnowPine{i+1}',pine,pine_m,pine_f,h,i+1)
for i,(h,s,p,k) in enumerate(((19,1.35,G1,'round'),(24,1.7,G2,'round'),(21,1.5,G1,'wide'))): three(f'Oak{i+1}',oak,oak_m,oak_f,h,s,p,k)
for i,(h,s,p) in enumerate(((22,1.15,BIR),(20,1.05,GOLD))): three(f'Birch{i+1}',oak,oak_m,oak_f,h,s,p,'tall','#d8d4c8')
for i,(h,s) in enumerate(((14,1.35),(17,1.7))): three(f'Acacia{i+1}',oak,oak_m,oak_f,h,s,OLIVE,'wide')
for i,(h,s) in enumerate(((17,1.05),(22,1.2))): three(f'Palm{i+1}',palm,palm_m,palm_f,h,s)
def apple(b,*a): oak(b,*a); r=luck(b,40); [b.ball(math.cos(q*2.4)*4.6,9.2+1.1*math.sin(q*1.7)*1.6,math.sin(q*2.4)*4.6,.62,'red',name='Apple',**N) for q in range(11)]
three('AppleTree1',apple,oak_m,oak_f,13.5,1.15,FRUIT,'round')
for i,(h,s) in enumerate(((9,1.),(13,1.25))): three(f'Cactus{i+1}',cactus,cactus_m,None,h,s)
three('Bush1',bush,bush_m,None,1.5,G1); three('Bush2',bush,bush_m,None,1.9,G2,'petal_pink')
three('DryBush1',drybush,None,None,1.3); three('DryBush2',drybush,None,None,1.9); three('Fern1',fern,None,None,1.); three('Fern2',fern,None,None,1.35)
for i,d in enumerate((4,8,15)): three(f'Rock{i+1}',rock,rock_m if i else None,rock_f if i==2 else None,d,'#8a8279')
for i,d in enumerate((6,17)): three(f'RedRock{i+1}',rock,rock_m,rock_f if i else None,d,'#b8674a','sandstone')
for i,d in enumerate((5,13)): three(f'DesertRock{i+1}',rock,rock_m,rock_f if i else None,d,'#bd9a76','sandstone')
for i,d in enumerate((6,14)): three(f'SnowRock{i+1}',rock,rock_m,rock_f if i else None,d,'#86868a','rock','snow')
for i,c in enumerate((('petal_red','petal_red','petal_yellow'),('petal_white','petal_yellow','petal_white'),('petal_blue','petal_pink','purple'))): three(f'Flowers{i+1}',flowers,None,None,c,i)
three('Reeds1',lambda b:reeds(b,0,0,0,9)); three('Reeds2',lambda b:reeds(b,.1,0,.2,14)); three('RiverStones1',riverstones,None,None,1.); three('RiverStones2',riverstones,None,None,1.5)
three('Shells1',shells,None,None,0); three('Shells2',shells,None,None,1); three('Driftwood1',driftwood); three('Log1',log); three('Mushrooms1',mushrooms)
three('Wheat',wheat,wheat_m,slab('#d0ae5a',2.2)); three('Sunflower',sunflower,sunflower_m,slab('#c9b03c',4.8)); three('Lavender',lavender,lavender_m,slab('#8a78bd',1.5)); three('Greens',greens,greens_m,slab('#7aa85a',.9)); three('Vine',vines,vines_m,slab('#688f4c',2.8))
three('RoadPost',post,post)
def main():
    P=[]; info={}; st=set()
    for n,f in SHAPES.items():
        b=Kit(); f(b); xs=[]
        for p in b.parts:
            q={k:v for k,v in p.items() if k not in('use','ua','tag','light','room')}; q['path']='WildThings/'+n; q['noq']=1; P.append(q); st.add(q['st']); xs.append(max(p['s']))
        info[n]=len(b.parts)
    json.dump(dict(parts=P,styles=sorted(st)),open('out/wild.json','w')); print(len(P),'parts in',len(info),'shapes'); print(info)
    y=Kit(); L=[n for n in SHAPES if not n.endswith(('_m','_f'))]
    for i,n in enumerate(L):
        for j,e in enumerate(('','_m','_f')):
            if n+e in SHAPES:
                with y.at((i%10)*34-150,0,(i//10)*130+j*36): SHAPES[n+e](y)
    y.box(-190,190,-1,0,-30,700,'grass','Ground'); y.start=(0,-20); y.dump('out/wildyard.json')
if __name__=='__main__': main()
