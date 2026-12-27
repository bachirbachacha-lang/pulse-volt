"""Sunset Park: the pond with sloping banks, real ducks, water lilies, a wooden jetty, the bandstand and the gate."""
import math, random, land
from common import *
from kit import tint,turn3,mm
from nature import boulder,reeds,tuft,bloom,luck
LV=land.LAKE[4]; N=dict(nc=1); NQ=dict(nc=1,noq=1)
def mallard(b,x,z,a=0,s=1.,she=False,kids=0):
    """a real duck. he: green head and a white ring; she: brown. The scripts move the whole group in a circle"""
    with b.group('Duck'),b.at(x,LV,z,turn=a):
        def one(u,w,q,body,wing,head,bill,first=False,chest=None):
            o=lambda px,py,pz,sx,sy,sz,c,n,R=None,**k:b.oval(u+px*q,py*q,w+pz*q,sx*q,sy*q,sz*q,'fur_brown',n,**(dict(R=R) if R else {}),hx=c,**k)
            o(0,.30,.05,1.02,.86,2.1,body,'DuckBody' if first else 'DuckChild',**(dict(use='duck') if first else {}))
            o(0,.36,-.58,.90,.80,.96,chest or body,'DuckChest'); o(0,.52,1.06,.50,.24,.86,tint(body,1.12),'DuckTail',turn3(22,0,0))
            [o(t*.46,.44,.22,.20,.56,1.42,wing,'DuckWing',turn3(4,0,t*-8)) for t in(-1,1)]
            b.rod((u,.52*q,w-.72*q),(u,1.08*q,w-.95*q),.42*q,'fur_brown','DuckNeck',hx=head,**N); o(0,1.20,-1.02,.56,.56,.66,head,'DuckHead'); o(0,1.12,-1.42,.27,.12,.50,bill,'DuckBill')
            [b.ball(u+t*.235*q,1.30*q,w-1.17*q,.10*q,'black',name='DuckEye',**NQ) for t in(-1,1)]
        if she: one(0,0,s,'#8a6a48','#74573a','#9c7c55','#c98a3a',True)
        else:
            one(0,0,s,'#b9b1a4','#9d9284','#2c6a46','#e3b43a',True,'#63402b'); b.cyl(0,.66*s,-.78*s,.47*s,.09*s,'whiteboard',name='DuckRing',**NQ); [b.box(t*.565*s-.02,t*.565*s+.02,.36*s,.52*s,.18*s,.62*s,'blue','DuckWing',**NQ) for t in(-1,1)]; b.oval(0,.72*s,1.18*s,.16*s,.3*s,.3*s,'black','DuckTail')
        for i in range(kids): one((-.55,.5,-.1)[i%3],1.9+.75*i,.44,'#d9b45a','#8a6a3a','#dcb95e','#b9803a')
def waterlily(b,r,x,z,flower=None):
    """a few round leaves on the water, one of them with a flower"""
    with b.group('WaterLily'):
        for i in range(3): a=i*2.2+r.uniform(0,1); d=r.uniform(1.4,2.3); u,w=x+1.35*math.cos(a),z+1.35*math.sin(a); b.cyl(u,LV+.05+.012*i,w,d,.06,'leaf2',name='LilyPad',hx=tint('#4f7f43',r.uniform(.88,1.16)),**N); b.cyl(u,LV+.085+.012*i,w,d*.86,.02,'leaf2',name='LilyPad',hx=tint('#639553',r.uniform(.94,1.08)),**NQ)
        if flower:
            for n,q,up,w in((8,.44,28,.62),(6,.26,56,.5)):
                for i in range(n): a=360/n*i+n; b.oval(x+q*math.sin(math.radians(a)),LV+.30+.1*(up>40),z+q*math.cos(math.radians(a)),.26,.10,w,flower,'LilyFlower',R=mm(turn3(0,a,0),turn3(-up,0,0)))
            b.ball(x,LV+.42,z,.26,'petal_yellow',name='LilyFlower',**N)
def pond(b):
    x0,x1,z0,z1=land.LAKE[:4]; r=random.Random(7); cx,cz=(x0+x1)/2,(z0+z1)/2
    with b.group('Pond'):
        b.box(x0-1,x1+1,-9,-8,z0-1,z1+1,'sand_floor','PondFloor')
        for a in((x0-1,x1+1,z0-1,z0),(x0-1,x1+1,z1,z1+1),(x0-1,x0,z0,z1),(x1,x1+1,z0,z1)): b.box(a[0],a[1],-8,-.45,a[2],a[3],'stone','PondWall')      # hidden under the real ground
        w=b.water(x0,x1,-8,0,z0,z1); w['ua']=dict(w.get('ua') or {},Level=LV)
        busy=[(-232,-216),(-206,-190)]                                                          # the bridge (north and south) and the jetty (east)
        free=lambda x,z,m=0:not(-232-m<x<-216+m or (x>-216 and 190-m<z<210+m))
        for i in range(74):                                                                     # round stones along the water
            a=r.uniform(0,2*math.pi); x,z=land.shore(a,-.95+r.uniform(-.55,.5)); d=r.uniform(.35,1.15)
            if free(x,z): b.oval(x,float(land.lake(x,z)[0])+d*.12,z,d,d*.5,d*r.uniform(.65,1.),'rock','ShoreStone',R=turn3(r.uniform(-9,9),r.uniform(0,180),0),hx=tint(r.choice(('#8f887d','#a39a8b','#7c776f')),r.uniform(.9,1.1)))
        for i,(a,d) in enumerate(((20,2.6),(58,3.2),(128,2.4),(150,3.6),(196,2.8),(232,3.4),(300,2.6),(326,3.8))):
            x,z=land.shore(math.radians(a),-.8)
            with b.at(x,float(land.lake(x,z)[0])-.1,z): boulder(b,d,'rock',0,i)
            u,w_=land.shore(math.radians(a+7),-.7); 
            with b.at(u,float(land.lake(u,w_)[0])-.05,w_): boulder(b,d*.55,'rock',0,i+20)
        for a in(36,48,112,138,146,170,206,214,246,310,318):
            for q in range(2):
                x,z=land.shore(math.radians(a+q*4),-1.35-.5*q)
                if free(x,z,1): reeds(b,x,-1.1,z,5+q)
        for i in range(34):
            x,z=land.shore(r.uniform(0,2*math.pi),-.5+r.uniform(-.1,.1))
            if free(x,z): tuft(b,x,-.4,z,1.5+r.random())
        for i,(x,z,f) in enumerate(((-246,190,'petal_pink'),(-241,206,'petal_white'),(-211,181,'petal_pink'),(-214,208.5,'petal_white'),(-243,182,None),(-236,209.5,'petal_pink'),(-208,186.5,None))): waterlily(b,r,x,z,f)
        mallard(b,-240,194,30); mallard(b,-236,203,80,she=True,kids=3); mallard(b,-214,188,-60); mallard(b,-216,202,140,.95,she=True); mallard(b,-235,184,200,1.03)
    jetty(b)
def jetty(b):
    """a wooden deck over the water on the side of the playground: two benches, a rope rail, oats for the ducks"""
    r=random.Random(3); T=.42
    def planks(x0,x1,z0,z1):
        n=round((x1-x0)/.92); u=(x1-x0)/n
        for i in range(n): b.box(x0+u*i+.03,x0+u*(i+1)-.03,T-.17,T,z0,z1,'oakw','JettyPlank',hx=tint('#9a7a55',r.uniform(.86,1.12)),**N)
        b.box(x0,x1,T-.32,T-.02,z0+.1,z1-.1,'walnut','JettyFrame',tr=0)
    with b.group('Jetty'):
        planks(-204,-190,197.6,202.4); planks(-212,-204,191.6,208.4)
        P=[(-211.6,192),(-211.6,197.4),(-211.6,202.6),(-211.6,208),(-204.4,192),(-204.4,208),(-204.4,197.8),(-204.4,202.2),(-197.4,197.8),(-197.4,202.2),(-190.6,197.8),(-190.6,202.2)]
        for x,z in P: b.cyl(x,-2.1,z,.52,9.6,'trunk',name='JettyPost',**N); b.cyl(x,2.74,z,.56,.1,'straw',name='PostEnd',**N); b.cyl(x,2.2,z,.62,.2,'rope',name='RopeRing',**NQ)
        for i,j in((0,1),(1,2),(2,3),(0,4),(3,5),(6,8),(8,10),(7,9),(9,11)):                      # ropes hang a little
            p,q=P[i],P[j]; m=((p[0]+q[0])/2,1.75,(p[1]+q[1])/2); b.rod((p[0],2.2,p[1]),m,.15,'rope','JettyRope',**NQ); b.rod(m,(q[0],2.2,q[1]),.15,'rope','JettyRope',**NQ)
        P_=lambda x,z,f,fn,*a:P2(b,x,z,f,fn,*a,y=T)
        P_(-204.7,194.6,'L',parkbench); P_(-204.7,205.4,'L',parkbench)
        with b.at(-190.2,-.1,204.6,'R'),b.group('DuckFood'):                                       # the box with oats stands on the grass next to the way in
            b.box(-.1,.1,0,2.6,-.1,.1,'walnut','BoxPost'); b.box(-.75,.75,2.5,3.7,-.55,.55,'oakw','OatBox',use='take',ua=dict(Item='Oats')); b.slope(-.9,.9,-.75,3.62,.65,4.06,.12,'green','BoxRoof',nc=1); b.box(-.5,.5,2.75,3.3,-.6,-.54,'cream','BoxLabel',**NQ); b.sign(0,3.03,-.6,.95,.5,'OATS',st='cream',color='#4a3a28',d=.02)
            b.sign(0,1.75,-.12,1.9,.8,'DUCKS LOVE OATS\nno bread, please',st='green',color='#ffffff',d=.08)
def P2(b,x,z,f,fn,*a,y=0):
    with b.at(x,y,z,f): fn(b,*a)
def bandstand(b):
    """an eight-sided pavilion: stone foot, wooden floor, turned columns, a low rail, a green roof with a little lantern on top"""
    k8=lambda R,i,off=.5:(R*math.sin(math.pi/4*(i+off)),R*math.cos(math.pi/4*(i+off)))
    b.cyl(0,.55,0,22.8,1.1,'stone',name='StandFoot'); b.cyl(0,1.2,0,22.3,.2,'whiteboard',name='FootEdge',**N); b.cyl(0,1.4,0,22,.4,'oakw',name='StageFloor'); b.cyl(0,1.61,0,19,.03,'walnut',name='FloorRing',**NQ); b.cyl(0,1.62,0,18.2,.03,'oakw',name='FloorRing',**NQ)
    for i,(y,z) in enumerate(((.55,-12.6),(1.1,-11.6))): b.box(-4.2,4.2,0,y,z-.02*i,-9.6,'stone','StageStep')
    C=[k8(9.7,i) for i in range(8)]
    for i,(x,z) in enumerate(C):
        b.box(x-.48,x+.48,1.6,2.3,z-.48,z+.48,'whiteboard','ColumnFoot',**N); b.cyl(x,6.6,z,.52,8.6,'whiteboard',name='Column',**N); [b.cyl(x,y,z,d,.16,c,name='ColumnRing',**NQ) for y,d,c in((2.42,.82,'whiteboard'),(4.7,.72,'teal'),(9.6,.72,'teal'),(10.8,.86,'whiteboard'))]
        for j in(i-1,(i+1)%8):                                                                    # curved brackets under the beam
            u=unit((C[j][0]-x,0,C[j][1]-z)); q=[(x+u[0]*d,y,z+u[2]*d) for d,y in((.2,9.7),(.55,10.5),(1.4,11.1))]; [b.beam(g,h,.16,.2,'whiteboard','Bracket',**NQ) for g,h in zip(q,q[1:])]
    for i in range(8):
        p,q=C[i],C[(i+1)%8]; m=((p[0]+q[0])/2,(p[1]+q[1])/2); at_=lambda t,y:(p[0]+(q[0]-p[0])*t,y,p[1]+(q[1]-p[1])*t)
        b.beam(at_(0,11.35),at_(1,11.35),.5,.5,'whiteboard','StandBeam',**N)
        if m[1]>-8.5:                                                                             # the front stays open
            b.beam(at_(.06,4.5),at_(.94,4.5),.24,.2,'whiteboard','StandRail'); b.beam(at_(.06,2.2),at_(.94,2.2),.16,.16,'whiteboard','StandRail',**N)
            [b.rod(at_(t/9,2.2),at_(t/9,4.45),.14,'whiteboard','Baluster',**NQ) for t in range(1,9)]
        a,c=k8(12.3,i),k8(12.3,i+1); d,e=k8(2.1,i),k8(2.1,i+1); mid0,mid1=k8(7.6,i),k8(7.6,i+1); col=('teal','mint')[i%2]
        b.quad((a[0],11.7,a[1]),(c[0],11.7,c[1]),(mid1[0],14.0,mid1[1]),(mid0[0],14.0,mid0[1]),col,.14,'BandstandRoof'); b.quad((mid0[0],14.0,mid0[1]),(mid1[0],14.0,mid1[1]),(e[0],17.4,e[1]),(d[0],17.4,d[1]),col,.14,'BandstandRoof')
        b.rod((a[0],11.76,a[1]),(mid0[0],14.06,mid0[1]),.22,'whiteboard','RoofRib',**NQ); b.rod((mid0[0],14.06,mid0[1]),(d[0],17.46,d[1]),.22,'whiteboard','RoofRib',**NQ); b.ball(a[0],11.72,a[1],.42,'brass',name='RibKnob',**NQ)
        b.beam((a[0],11.5,a[1]),(c[0],11.5,c[1]),.16,.62,'whiteboard','RoofEdge',**N)
        for t in range(6):                                                                        # little rounded teeth under the edge, and warm bulbs
            f=(t+.5)/6; x,z=a[0]+(c[0]-a[0])*f,a[1]+(c[1]-a[1])*f; b.cyl(x,11.2,z,1.15,.09,'whiteboard','z' if abs(c[0]-a[0])>abs(c[1]-a[1])*3 else 'x','RoofTooth',**NQ) if i%2==1 else b.ball(x,11.12,z,.36,'whiteboard',name='RoofTooth',**NQ)
            if t%2==0: b.ball(x*.965,11.02,z*.965,.26,'neon_amber',name='FairyLight',tag='DreamNight',**NQ)
        g,h=k8(1.7,i),k8(1.7,i+1); b.rod((g[0],17.4,g[1]),(g[0],18.9,g[1]),.18,'whiteboard','CupolaPost',**NQ); u,v=k8(2.5,i),k8(2.5,i+1); b.tri((u[0],18.9,u[1]),(v[0],18.9,v[1]),(0,20.9,0),col,.1,'CupolaRoof',nc=1)
    b.cyl(0,17.44,0,4.1,.16,'whiteboard',name='CupolaFloor',**N); b.cyl(0,18.92,0,4.3,.14,'whiteboard',name='CupolaRing',**N); b.cyl(0,18.1,0,1.3,1.2,'lamp_amber',name='CupolaLamp',tag='DreamNight',**N)
    b.cyl(0,11.62,0,21.5,.1,'oakw',name='StandCeiling',**N); [b.cyl(0,11.55-.03*i,0,d,.05,c,name='CeilingRing',**NQ) for i,(d,c) in enumerate(((16,'walnut'),(15.2,'oakw'),(6,'walnut'),(5.2,'oakw')))]
    b.rod((0,20.8,0),(0,22.6,0),.16,'brass','Finial',**N); b.ball(0,21.3,0,.62,'gold',name='Finial',**N); b.ball(0,22.6,0,.3,'gold',name='Finial',**N)
    b.rod((0,11.5,0),(0,10.7,0),.1,'dark','LampRod',**N); b.cyl(0,10.6,0,1.5,.2,'dark',name='LampShade',**N); b.ball(0,10.35,0,.95,'neon_white',name='StreetLight',light=[26,1],tag='DreamNight',**N)
def parkgate(b,w=19.4,h=12.4,text='SUNSET PARK'):
    """two stone pillars with lanterns, an iron arch and a golden evening sun over the name"""
    from gates import both,board
    for s in(-1,1):
        x=s*w/2; b.box(x-1.75,x+1.75,0,1.1,-1.75,1.75,'stone','GateFoot'); b.box(x-1.4,x+1.4,1.1,h,-1.4,1.4,'sandstone','GatePost'); b.box(x-1.56,x+1.56,1.1,1.36,-1.56,1.56,'stone','FootTrim',**N); r=random.Random(int(x))
        for i in range(5): y=1.36+(h-1.9)*(i+1)/6; b.box(x-1.43,x+1.43,y-.05,y+.05,-1.43,1.43,'stone_dark','StoneJoint',**NQ)
        for i in range(14):                                                                       # single stones that stand out a little
            q=r.choice((-1,1)); j=r.randrange(6); y0=1.42+(h-1.9)*j/6; u=r.uniform(-.7,.7); t=r.uniform(.35,.62); b.box(x+u-t,x+u+t,y0,y0+(h-1.9)/6-.14,q*1.4,q*1.47,'sandstone','GateStone',hx=tint(STY['sandstone']['hex'],r.uniform(.86,1.1)),**NQ)
        b.box(x-1.65,x+1.65,h-.55,h-.3,-1.65,1.65,'stone','PostTrim',**N); b.box(x-1.85,x+1.85,h,h+.4,-1.85,1.85,'stone','PostCap',**N); b.box(x-1.3,x+1.3,h+.4,h+.66,-1.3,1.3,'stone','PostCap',**N)
        b.box(x-.62,x+.62,h+.8,h+2.5,-.62,.62,'lamp_amber','GateLamp',light=[22,.9],tag='DreamNight',**N); b.box(x-.85,x+.85,h+.66,h+.82,-.85,.85,'dark','LampFoot',**N); [b.box(x+i*.7-.08,x+i*.7+.08,h+.8,h+2.5,j*.7-.08,j*.7+.08,'dark','LampBar',**NQ) for i in(-1,1) for j in(-1,1)]
        b.box(x-.95,x+.95,h+2.5,h+2.68,-.95,.95,'dark','LampTop',**N); b.box(x-.6,x+.6,h+2.68,h+2.92,-.6,.6,'dark','LampTop',**N); b.ball(x,h+3.1,0,.42,'gold',name='LampKnob',**N)
    n=14; rx=w/2-1.4; cy=h-.5; pt=lambda t,f=1:(-f*rx*math.cos(math.pi*t),cy+f*5.4*math.sin(math.pi*t),0)
    for f,d in((1,.3),(.9,.2)): [b.rod(pt(i/n,f),pt((i+1)/n,f),d,'dark','GateArch',**N) for i in range(n)]
    [b.rod(pt((i+.5)/n,.9),pt((i+.5)/n,1),.13,'dark','ArchBar',**NQ) for i in range(n)]
    b.rod((-rx,h-.5,0),(rx,h-.5,0),.34,'dark','GateBeam',**N); b.rod((-rx,h-3.9,0),(rx,h-3.9,0),.34,'dark','GateBeam',**N)
    b.cyl(0,cy+.1,0,4.6,.34,'gold','z','GateSun',**N); b.cyl(0,cy+.1,0,3.9,.4,'petal_yellow','z','GateSun',**N)
    for i in range(11): a=math.pi*(i+.5)/11; L=.9 if i%2 else .72; p=(2.6*math.cos(a),cy+.1+2.6*math.sin(a),0); q=(L*rx*.88*math.cos(a),cy+.1+L*5.4*.88*math.sin(a),0); b.beam(p,q,.3,.2,'gold','SunRay',up=(0,0,1),**NQ)
    both(b,.16,lambda k:board(k,w-3.4,2.9,h-2.2,text,'green','#ffffff','gold',lamps=4))
