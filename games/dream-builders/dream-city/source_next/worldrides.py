"""The rides of the big world: two cable cars up the snowy mountain, the ferry to Palm Island, a hot-air balloon over the red canyon, the flying carpet of Amber Souq,
the roller coaster and the drop tower of Wonder Park. Everything here moves; the way of each ride is written in its TripCentre part."""
from bits import *
from bayrides import start
from craft import tourboat
import trip,souk,wonder,peak
# --- cable cars ----------------------------------------------------------------------------------------------------------
ROPE=12.35; LIFT=.6                                             # the rope over the cabin floor; the cabin floor over the floor of the station
BASE,TOPS=(-2590,20,-1973),(-2832,576,-2753); SUPPORT=(.30,)
def cableway(side):
    """the way of one cabin from the village (side -1 or 1) to the summit, as a list of (x,y,z), and where its supports stand"""
    xb,xt=BASE[0],TOPS[0]; A=(xb,BASE[1]+LIFT,BASE[2]-20.5); E=(xb,BASE[1]+LIFT,BASE[2]-40); F=(xt,TOPS[1]+LIFT,TOPS[2]+40); Z=(xt,TOPS[1]+LIFT,TOPS[2]+20.5)
    at=lambda s:(E[0]+(F[0]-E[0])*s,E[2]+(F[2]-E[2])*s); L=math.dist(at(0),at(1))
    cx=lambda s:(BASE[0]+(TOPS[0]-BASE[0])*s,at(s)[1]); need=[(i/80,max(wh(at(i/80)[0]+q,at(i/80)[1]) for q in(-11,-7,-3,3,7,11))+22) for i in range(3,78)]
    # the upper hull: where the rope has to lie on a support
    H=[(0,E[1])]; pts=need+[(1,F[1])]
    for p in pts:
        while len(H)>1 and (H[-1][1]-H[-2][1])*(p[0]-H[-1][0])<=(p[1]-H[-1][1])*(H[-1][0]-H[-2][0]): H.pop()
        H.append(p)
    keep=[H[0]]
    for q in H[1:-1]:
        if q[0]-keep[-1][0]>.045: keep.append(q)
    H=keep+[H[-1]]; line=lambda s:next(a[1]+(c[1]-a[1])*(s-a[0])/(c[0]-a[0]) for a,c in zip(H,H[1:]) if a[0]<=s<=c[0]+1e-9)
    H=sorted(H+[(s,line(s)) for s in SUPPORT]); P=[A,(xb,A[1],BASE[2]-36.5),E]   # level until the cabin has left the station
    for a,c in zip(H,H[1:]):
        span=(c[0]-a[0])*L; sag=min(26,span*.055); m=max(1,round(span/60))
        for i in range(1,m+1): t=i/m; s=a[0]+(c[0]-a[0])*t; P.append((at(s)[0],a[1]+(c[1]-a[1])*t-4*sag*t*(1-t),at(s)[1]))
    P[-1]=F; return [(p[0]+7*side,*p[1:]) for p in P+[(xt,Z[1],TOPS[2]+36.5),Z]],[(cx(s)[0],y,cx(s)[1]) for s,y in H[1:-1]]
def cablepath(side,down):
    P,_=cableway(side); P=P[::-1] if down else P; n=len(P); V=[0,9,12,20]+[30]*(n-8)+[20,12,9,0]
    return [(*[round(c,2) for c in p],v)+((10,) if i in(0,n-1) else ()) for i,(p,v) in enumerate(zip(P,V))]
def cabin(b,c,c2='cream',no=1):
    """a cable-car cabin for ten: big windows all round, two benches, a hanger with rollers"""
    with b.group('TripCar'):
        b.box(-3.7,3.7,-.3,0,-6.4,6.4,'grey','TripBase',nc=1,ua=dict(Car=0)); b.box(-3.6,3.6,.0,.06,-6.3,6.3,'rubber','CabinMat',**N)
        for s in(-1,1):
            b.box(*sorted((s*3.7,s*3.5)),0,2.6,-6.4,6.4,c,'CabinSide',nc=1); b.box(*sorted((s*3.66,s*3.56)),2.6,6.9,-6.0,6.0,'glass_ext','CabinGlass',nc=1,noq=1); b.box(*sorted((s*3.72,s*3.5)),6.9,7.4,-6.4,6.4,c,'CabinSide',nc=1); [b.box(*sorted((s*3.74,s*3.5)),2.6,6.9,z-.16,z+.16,c,'CabinPost',nc=1) for z in(-6.2,-2,2,6.2)]; b.box(*sorted((s*3.76,s*3.7)),1.3,1.9,-6.4,6.4,c2,'CabinStripe',**N)
            b.box(-3.7,3.7,0,2.6,s*6.4 if s<0 else s*6.2,s*6.2 if s<0 else s*6.4,c,'CabinEnd',nc=1); b.box(-3.5,3.5,2.6,6.9,min(s*6.36,s*6.26),max(s*6.36,s*6.26),'glass_ext','CabinGlass',nc=1,noq=1); b.box(-3.7,3.7,6.9,7.4,min(s*6.4,s*6.2),max(s*6.4,s*6.2),c,'CabinEnd',nc=1)
            b.box(*sorted((s*3.4,s*1.9)),.9,1.4,-5.4,5.4,'oakw','CabinBench',nc=1); b.box(*sorted((s*3.45,s*3.2)),1.4,2.6,-5.4,5.4,'oakw','CabinBench',nc=1)
            for i in range(4):
                with b.at(s*2.6,0,-4+2.7*i,'R' if s<0 else 'L'): b.box(-.9,.9,1.4,1.56,-.7,.7,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1)
        b.box(-3.8,3.8,7.4,7.8,-6.5,6.5,'whiteboard','CabinRoof',nc=1); [b.rod((-.0,7.0,z),(0,2.0,z),.18,'steel','CabinPole',nc=1) for z in(-2.4,2.4)]; b.box(-.5,.5,7.25,7.4,-3,3,'neon','CabinLight',nc=1,light=[12,.6]); b.sign(0,.0,0,1,1,'',st=c) if False else None
        with b.at(0,0,0,'L'): b.sign(0,1.6,-3.8,3.4,1.1,'%d'%no,st=c2,color='#2b2d31',d=.04)
        with b.at(0,0,0,'R'): b.sign(0,1.6,-3.8,3.4,1.1,'%d'%no,st=c2,color='#2b2d31',d=.04)
        b.box(-.35,.35,7.8,12.2,-.5,.5,'zinc_dark','Hanger',nc=1); [b.beam((0,7.9,s*2.6),(0,10.6,0),.4,.5,'zinc_dark','HangerArm',up=(1,0,0),nc=1) for s in(-1,1)]; b.box(-.3,.3,12.0,12.5,-1.3,1.3,'zinc_dark','HangerBeam',nc=1); [b.cyl(0,12.75,z,.9,.5,'yellow','x','RopeRoller',nc=1) for z in(-.85,.85)]
def pylon(b,x,y,z,g):
    """a steel tower with four legs and a wide arm; the ropes hang in it at both ends. y = height of the rope, g = the ground.
    The legs meet below the cabins, so a cabin passes a thin mast. The arm lies along x, because both ways are 7 studs beside it in x"""
    h=y-g; w=4+h*.05; m=max(6,h-21); way=math.degrees(math.atan2(BASE[0]-TOPS[0],BASE[2]-TOPS[2]))
    with b.group('CablePylon'),b.at(x,g,z):
        n=max(3,round(h/16)); W=lambda t:max(1.3,w+(1.3-w)*t*h/m)
        for sx in(-1,1):
            for sz in(-1,1): b.rod((sx*w,-3,sz*w),(sx*1.3,m,sz*1.3),.9,'steel','PylonLeg'); b.box(sx*1.3-.42,sx*1.3+.42,m-.4,h+3.3,sz*1.3-.42,sz*1.3+.42,'steel','PylonMast'); b.box(sx*w-1.6,sx*w+1.6,-4,.6,sz*w-1.6,sz*w+1.6,'concrete','PylonFoot')
        for i in range(n):
            t,u=i/n,(i+1)/n; a,c=W(t),W(u); y0,y1=h*t,h*u-1
            for f in('F','B','L','R'):
                with b.at(0,0,0,f): b.rod((-a,y0,-a),(c,y1,-c),.35,'steel','PylonCross',**N) if i%2 else b.rod((a,y0,-a),(-c,y1,-c),.35,'steel','PylonCross',**N); b.rod((-c,y1,-c),(c,y1,-c),.35,'steel','PylonCross',**N)
        b.box(-9,9,h+3.2,h+3.9,-1.2,1.2,'steel','PylonArm',nc=1)
        for s in(-1,1):
            with b.at(s*7,0,0,turn=way): b.box(-.8,.8,h+2.5,h+3.2,-.5,.5,'yellow','RopeSaddle',nc=1); b.rod((0,h+2.5,0),(0,h+.1,0),.24,'yellow','RopeHook',**N); b.box(-1.8,1.8,h+5.0,h+5.3,-3,3,'steel','PylonRoof',nc=1); [b.rod((q*1.5,h+3.8,0),(q*1.5,h+5.1,0),.25,'steel','PylonPost',**N) for q in(-1,1)]
        b.ball(0,h+4.3,0,.9,'neon_red',name='Beacon',nc=1,tag='DreamNight',light=[24,.8])
def cablecars(b):
    for side,name,down,c in((-1,'CableCar',False,'red'),(1,'CableCar2',True,'teal')):
        P=cablepath(side,down); T=trip.Trip([p[:4] for p in P],back=True)
        with b.group(name):
            start(b,P[0][:3],P,sea=True,Back=True,Title='Cable Car',Names='Dream Peak summit|Dream Peak village' if down else 'Dream Peak village|Dream Peak summit',Vehicle='cable',Flat=True)
            d=T.soft(0)
            with b.at(*P[0][:3],turn=math.degrees(math.atan2(-d[0],-d[2]))): cabin(b,c,'cream',2 if down else 1)
    with b.group('CableRopes'):
        for side in(-1,1):
            P,_=cableway(side); T=trip.Trip([(*p,20) for p in P]); q=[T.at(u+(v-u)*i/k) for u,v in zip(T.mark,T.mark[1:]) for k in(max(1,math.ceil((v-u)/30)),) for i in range(k)]+[T.at(T.length)]; [b.rod((u[0],u[1]+ROPE,u[2]),(v[0],v[1]+ROPE,v[2]),.42,'dark','CableRope',**N) for u,v in zip(q,q[1:])]
        for x,y,z in cableway(0)[1]: pylon(b,x,y+ROPE,z,min(wh(x+dx,z+dz) for dx in(-8,0,8) for dz in(-8,0,8)))
# --- the ferry ---------------------------------------------------------------------------------------------------------------
FERRY=[(1046.2,-4,1796,0,16),(1047,-4,1810,8),(1055,-4,1832,13),(1084,-4,1848,20),(1150,-4,1850,28),(1260,-4,1842,34),(1420,-4,1806,36),(1620,-4,1716,36),(1776,-4,1632,34),(1868,-4,1582,26),(1903,-4,1552,16),(1917,-4,1526,9),(1920.4,-4,1500,0,16),(1918.4,-4,1476,8),(1906,-4,1440,14),(1866,-4,1402,24),(1780,-4,1390,34),(1600,-4,1438,36),(1400,-4,1540,36),(1240,-4,1638,34),(1150,-4,1698,26),(1100,-4,1738,18),(1067,-4,1762,11),(1050,-4,1780,6)]
FSAY='4:Welcome on board! Next stop: Palm Island.|30:Look back at the cranes of Dream Port.|52:There it is. White sand and palms!'
# --- the balloon ----------------------------------------------------------------------------------------------------------------
BALLOON=[(-2176,152.5,-206,0,16),(-2176,176,-206,6),(-2181,214,-209,10),(-2226,242,-216,15),(-2304,236,-232,17),(-2350,206,-276,17),(-2336,186,-352,17),(-2334,182,-436,17),(-2350,190,-532,18),(-2380,212,-618,18),(-2352,244,-688,18),(-2272,260,-660,18),(-2212,256,-560,18),(-2192,248,-440,18),(-2186,238,-330,16),(-2179,220,-250,11),(-2176,198,-212,7),(-2176,172,-206,5)]
BSAY2='4:Welcome to the balloon! Hold on to the basket.|20:Look down: the rope bridge.|40:The river made this canyon. It took a very long time.|75:We turn back now. Wave to the diner!'
def balloon(b):
    """a hot-air balloon: striped envelope of twelve strips, ropes, a wicker basket for six, a burner"""
    C=('red','petal_yellow','whiteboard'); Q=[(-19,3.4),(-14,9.6),(-7,15.2),(1,18.2),(9,17.6),(16,13.4),(20.4,7.0),(22.2,1.0)]; n=12; cy=36
    with b.group('TripCar'):
        b.box(-3.4,3.4,-.3,0,-3.4,3.4,'walnut_floor','TripBase',nc=1,ua=dict(Car=0))
        for f in('F','B','L','R'):
            with b.at(0,0,0,f): b.box(-3.4,3.4,0,2.9,-3.6,-3.2,'straw','Basket',nc=1,hx='#b98d52'); [b.box(-3.42,3.42,.5+.8*i,.62+.8*i,-3.66,-3.6,'rope','BasketBand',**N) for i in range(3)]; b.cyl(0,3.0,-3.4,.7,7.3,'cognac','x','BasketRim',nc=1); b.box(-1.0,1.0,1.0,1.14,-2.9,-1.6,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1); b.box(-3,3,.0,1.0,-3.2,-2.0,'walnut_floor','BasketBench',nc=1)
        for a in(45,135,225,315): u=math.radians(a); p=(4.4*math.cos(u),4.4*math.sin(u)); b.rod((p[0]*.76,2.9,p[1]*.76),(p[0]*.62,8.4,p[1]*.62),.3,'steel','BurnerPost',nc=1); [b.rod((p[0]*.62,8.4,p[1]*.62),(3.2*math.cos(u+q),cy-19.4,3.2*math.sin(u+q)),.12,'rope','BalloonRope',**N) for q in(-.3,.3)]
        b.box(-1.4,1.4,8.1,8.5,-1.4,1.4,'steel','Burner',nc=1); [b.cyl(s*.6,9.1,0,.8,1.2,'steel',name='Burner',nc=1) for s in(-1,1)]; [b.oval(s*.6,10.9,0,.9,2.6,.9,'neon_amber','BurnerFlame',light=[30,1.1]) for s in(-1,1)]
        for i in range(n):
            a,c=2*math.pi*i/n,2*math.pi*(i+1)/n
            for (y0,r0),(y1,r1) in zip(Q,Q[1:]): b.quad((r0*math.cos(a),cy+y0,r0*math.sin(a)),(r0*math.cos(c),cy+y0,r0*math.sin(c)),(r1*math.cos(c),cy+y1,r1*math.sin(c)),(r1*math.cos(a),cy+y1,r1*math.sin(a)),C[i%3],.3,'BalloonSilk',nc=1,mat='Fabric')
def rides(b):
    b.start=(1041,1768); Yp=wonder.Y
    cablecars(b)
    with b.group('PortFerry'):
        start(b,FERRY[0][:3],FERRY,sea=True,Loop=True,Title='Palm Island Ferry',Names='Dream Port|Palm Island',Say=FSAY,Bank=-5,Vehicle='boat')
        with b.at(*FERRY[0][:3],'B'): tourboat(b,'paint_white','teal')
    with b.group('BalloonRide'):
        start(b,BALLOON[0][:3],BALLOON,sea=True,Loop=True,Title='Balloon Ride',Names='Red Canyon View',Say=BSAY2,Flat=True,Vehicle='balloon')
        d=trip.Trip(BALLOON,loop=True).soft(0)
        with b.at(*BALLOON[0][:3],turn=math.degrees(math.atan2(-d[0],-d[2]))): balloon(b)
    with b.group('FlyingCarpet'):
        P=souk.CARPET; start(b,P[0][:3],P,sea=True,Loop=True,Title='Flying Carpet',Names='Amber Souq',Say='3:Hold on to the fringe! It tickles the carpet.|22:Under us: the roofs of the old market.|44:Hello, Dream Tower, over there in the north!',Bank=40,Vehicle='carpet')
        with b.at(*P[0][:3],'B'): souk.flyingcarpet(b)
        getoff(b,'FlyingCarpet',1,'Amber Souq',-266,866,4.1)
    with b.group('Comet'):
        P=[(p[0],p[1]+Yp,*p[2:]) for p in wonder.COMET]; start(b,P[0][:3],P,sea=True,Loop=True,Title='Comet',Names='Comet station',Say='3:Bars down! Here we go.|24:Click, click, click ... do not look down.|34:Hands up!',Bank=wonder.BANK,Spread=11,Vehicle='coaster'); wonder.cometcars(b)
    with b.group('SkyDrop'):
        P=[(p[0],p[1]+Yp,*p[2:]) for p in wonder.DROP]; start(b,P[0][:3],P,sea=True,Loop=True,Title='Sky Drop',Names='Sky Drop',Say='3:Up we go. Enjoy the view!|18:Three ... two ...',Flat=True,Vehicle='drop'); wonder.dropcar(b)
SETS=[('rides','World Rides',0,0,'F',0)]
if __name__=='__main__':
    for side in(-1,1):
        P,S=cableway(side); print('cable',side,len(P),[tuple(round(c) for c in p) for p in P]); print('supports',[(round(x),round(y),round(z),'ground',round(wh(x,z))) for x,y,z in S])
        T=trip.Trip([(*p,20) for p in P]); L=[T.at(T.length*i/200) for i in range(201)]; m=min((p[1]-max(wh(p[0]+q,p[2]) for q in(-4,0,4)),round(p[0]),round(p[2])) for p in L[8:-8]); print('length',round(T.length),'lowest over the ground',m)
    for n,P,k in(('ferry',FERRY,dict(loop=True)),('balloon',BALLOON,dict(loop=True)),('carpet',souk.CARPET,dict(loop=True)),('cable',cablepath(-1,False),dict(back=True)),('cable2',cablepath(1,True),dict(back=True))):
        T=trip.Trip(P,**k); L=[T.at(T.length*i/300) for i in range(301)]; print(n,'length',round(T.length),'seconds',round(T.period),'lowest over the ground',round(min(p[1]-wh(p[0],p[2]) for p in L),1),'stops',[tuple(round(q,1) for q in s) for s in T.stops],'text',len(trip.text(P)))
