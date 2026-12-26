"""Splash Bay, the water park. Origin: middle of its ground (x -50..50, z -86..84). Pools stand on the 4-stud grid, so put the origin on a multiple of 4."""
from bayprops import *
from bayrides import start
import trip
G=-.1
def chute(b,pts,w=4,c=('sky','aqua'),c2='whiteboard',side=1.7,step=5.2,sides=(-1,1)):
    """open water slide along a smooth line: floor pieces and two low walls"""
    T=trip.Trip([(*p,20) for p in pts]); n=max(4,round(T.length/step)); s=T.length/n
    def edge(d,q):
        p=T.at(d); f=T.look(d,1.2); L=math.hypot(f[0],f[2]); return (p[0]+f[2]/L*q,p[1],p[2]-f[0]/L*q)
    with b.group('Chute'):
        for i in range(n):
            A,C=s*i,s*(i+1); p,q=T.at(A),T.at(C); beam(b,p,q,.4,c[i%len(c)],'ChuteFloor',w=w+.012*(i%2))
            for e in sides: u,v=edge(A,e*w/2),edge(C,e*w/2); beam(b,(u[0],u[1]+side/2-.2,u[2]),(v[0],v[1]+side/2-.2,v[2]),side+.01*(i%2),c2,'ChuteSide',w=.34)
    return T
def rideway(T,first,last,step=4,up=1.7):
    """the way of a person down the chute T: always the same distance above its floor, also where it is steep"""
    n=max(2,math.ceil(T.length/step)); out=[(first[0],first[1]+up,first[2])]
    for i in range(1,n+1): d=T.length*i/n; p=T.at(d); f=T.look(d,1.2); L=math.hypot(f[0],f[2]); out.append((p[0]-f[0]*f[1]/L*up,p[1]+L*up,p[2]-f[2]*f[1]/L*up))
    return out+[(p[0],p[1]+up,p[2]) for p in last]
def slidemat(b,x,y,z,pts,what,speed,c='petal_yellow',face='L',**ua):
    """the place where a ride down starts: a mat with the whole way down written in it"""
    with b.group('SlideStart'): b.box(x-1.4,x+1.4,y,y+.12,z-1.4,z+1.4,c,'SlideMat',nc=1,use='slide',ua=dict(Path=trip.text([(round(p[0]-x,2),round(p[1]-y-.06,2),round(p[2]-z,2)) for p in pts]),Speed=speed,What=what,Do='Slide down',Splash=True,Reach=8,**ua))
def tower(b):
    X0,X1,Z0,Z1=20,43,30,55; HO=(30.2,42,38,53.3)
    lanes=((32.4,('coral','petal_pink')),(36.2,('petal_yellow','lime')),(40,('aqua','sky')))
    with b.group('SlideTower'):
        for x in(X0+.5,X1-.5):
            for z in(Z0+.5,Z1-.5): b.box(x-.56,x+.56,G,56,z-.56,z+.56,'coral','TowerPost')
        for x,z in((20.5,44),(30.5,54.5)): b.box(x-.4,x+.4,G,54,z-.4,z+.4,'coral','TowerPost')
        for k,y in enumerate((14,28,42)):
            for r in b.cut([X0,X1,Z0,Z1],[HO]): b.box(r[0],r[1],y-1,y,r[2],r[3],'deck','TowerDeck')
            with b.at(0,y-14,0):                                                   # two flights and a half landing
                with b.at(30.2,0,38): b.stairs(5.6,7,1.4,1,'deck_grey','R')
                b.box(30.2,42,6,7,47.8,53.3,'deck_grey','HalfLanding')
                with b.at(42,7,47.8,'B'): b.stairs(5.6,7,1.4,1,'deck_grey','R')
            if k==2: b.rail('x',38,30.2,36.2,y=y)
            b.rail('z',30.02,38.3,53.4,y=y); R=lambda ax,p,u,v:b.rail(ax,p,u,v,y=y,top='aqua')
            R('x',Z0+.15,X0+1.1,X1-1.1); R('z',X1-.15,Z0+1.1,Z1-1.1); R('x',Z1-.15,31,X1-1.1)
            if k==0: R('z',X0+.15,42,43.5); R('z',X0+.15,44.5,Z1-1.1); R('x',Z1-.15,X0+1.1,30)
            elif k==1: R('z',X0+.15,Z0+1.1,43.5); R('z',X0+.15,44.5,Z1-1.1); R('x',Z1-.15,26.6,30); R('x',Z1-.15,X0+1.1,21.6)
            else: R('z',X0+.15,Z0+1.1,43.5); R('z',X0+.15,49.4,Z1-1.1); R('x',Z1-.15,X0+1.1,30)
            with b.at(29.6,y,37.2,'F'): b.sign(4.5,6.4,.2,7,1.6,('RAINBOW RACER','THE TWISTER','THE BIG DROP')[k],st=('petal_yellow','aqua','coral')[k],color='#2c3e5c' if k==0 else '#ffffff',d=.16); [b.box(4.5+s*3-.12,4.5+s*3+.12,0,7.2,.2,.44,'whiteboard','SignPost') for s in(-1,1)]
        for i,(q,c) in enumerate(((0,'aqua'),(2.6,'whiteboard'),(5.2,'aqua'),(7.8,'whiteboard'))): b.box(X0-1+q,X1+1-q,56+1.3*i,57.3+1.3*i,Z0-1+q,Z1+1-q,c,'TowerRoof',nc=1)
        b.cyl((X0+X1)/2,64,(Z0+Z1)/2,.3,6,'whiteboard',name='FlagPole',nc=1); b.box((X0+X1)/2+.15,(X0+X1)/2+5,64,66.8,(Z0+Z1)/2-.05,(Z0+Z1)/2+.05,'coral','FlagCloth',nc=1)
        [b.box(x-1.2,x+1.2,55.7,56,z-.5,z+.5,'neon_white','RoofLight',nc=1,light=[26,.8],tag='DreamNight') for x,z in((26,36),(36,36),(26,50))]
    # three lanes, wavy
    with b.group('RainbowRacer'):
        for i,(z,c) in enumerate(lanes):
            pts=[(19.6,13.9,z),(15,13.4,z),(8,9.3,z),(2,8.5,z),(-6,3.1,z),(-13,1.3,z)]; T=chute(b,pts,3.6,c,sides=(-1,1) if i==0 else (1,)); slidemat(b,22,14,z,rideway(T,(20.5,14.1,z),[(-20,-1.4,z)]),'Rainbow Racer',34)
        for x,h in((9,9.4),(-3,4.2)): b.box(x-.4,x+.4,-8 if x<-4 else G,h,34,34.7,'whiteboard','ChutePost'); b.box(x-.4,x+.4,-8 if x<-4 else G,h,37.7,38.4,'whiteboard','ChutePost')
    # straight down
    with b.group('BigDrop'):
        z=47; pts=[(19.6,41.9,z),(15,41.4,z),(9,37,z),(1,24,z),(-6,11,z),(-12,4.6,z),(-20,1.9,z),(-27,1.4,z)]; T=chute(b,pts,4.4,('coral','petal_pink')); slidemat(b,22,42,z,rideway(T,(20.5,42.1,z),[(-33,-1.6,z)]),'The Big Drop',72,c='coral')
        for x,h in((9,36.4),(1,23.4),(-7.4,8.4)):
            for q in(-1,1): b.box(x-.4,x+.4,-8 if x<-4 else G,h,z+q*2.9-.4,z+q*2.9+.4,'whiteboard','ChutePost')
            b.box(x-.35,x+.35,h-1.6,h-.9,z-2.6,z+2.6,'whiteboard','ChuteBeam')
    # round and round
    with b.group('Twister'):
        cx,cz,r=10,62,10; N=16; pts=[(24,27.9,55.4),(24,27.5,61),(21,26.5,68.4)]+[(cx+r*math.cos(math.radians(90+45*i)),25.2-21.6*i/N,cz+r*math.sin(math.radians(90+45*i))) for i in range(N+1)]+[(0,2.4,72),(-8,1.3,72)]
        T=chute(b,pts,4.2,('aqua','petal_yellow'),step=5.6); slidemat(b,24,28,53.6,rideway(T,(24,28.1,54.6),[(-15,-1.4,72)]),'The Twister',30,c='aqua')
        b.cyl(cx,14,cz,1.8,28.4,'coral',name='TwisterMast'); b.ball(cx,28.6,cz,3,'petal_yellow',name='TwisterTop',nc=1)
        for i in range(1,N,2): a=math.radians(90+45*i); y=25.2-21.6*i/N-.5; beam(b,(cx+.6*math.cos(a),y,cz+.6*math.sin(a)),(cx+(r-1.6)*math.cos(a),y,cz+(r-1.6)*math.sin(a)),.5,'whiteboard','TwisterArm',nc=1)
        b.box(23.6,24.4,G,26.8,62,62.8,'whiteboard','ChutePost')
def ring(b,c='coral'):
    """a swim ring you sit in; y 0 is the water"""
    with b.group('TripCar'):
        b.cyl(0,.12,0,3.4,.14,'navyp',name='TripBase',nc=1)
        for i in range(8):
            with b.at(turn=45*i): b.box(-1.03,1.03,-.45,.75,1.7,2.75,(c,'whiteboard')[i%2],'SwimRing',nc=1)
        b.box(-.8,.8,.2,.4,-.7,.7,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1)
RIVER=[(0,0,-34,6),(-14,0,-34,6),(-24,0,-36.6,6),(-30,0,-44,6),(-30,0,-54,6),(-30,0,-64,6),(-24,0,-71.4,6),(-14,0,-74,6),(0,0,-74,6),(14,0,-74,6),(24,0,-71.4,6),(30,0,-64,6),(30,0,-54,6),(30,0,-44,6),(24,0,-36.6,6),(14,0,-34,6)]
def river(b):
    """a slow round river with swim rings, and an island in the middle"""
    hole=groundpool(b,-36,36,-80,-28,'sandstone','R')
    with b.group('RiverIsland'):
        for x0,x1,z0,z1 in((-16,16,-68,-40),(-24,-16,-60,-48),(16,24,-60,-48)): b.box(x0,x1,-8,.5,z0,z1,'sandstone','IslandWall'); b.box(x0+(.8 if x0!=16 else 0),x1-(.8 if x1!=-16 else 0),.5,.7,z0+.8,z1-.8,'grass','IslandGrass')
        for x in(-16,16):
            for z in(-60,-48): b.cyl(x,-3.75,z,16,8.48,'sandstone',name='IslandWall'); b.cyl(x,.58,z,14.4,.2,'grass',name='IslandGrass')
        for x,z,h in((-17,-59,15),(-8,-46,13),(18,-50,16),(12,-63,13)): P(b,x,z,'F',palm2,h,1,y=.6)
        with b.group('Waterfall'):
            for x,y,z,d in((-4,1,-56,9),(4,1.4,-57,10),(0,4.4,-57.6,9),(-5,3,-59,8),(5.4,3.6,-60,7),(0,7,-59,6)): b.ball(x,y,z,d,'rock',name='FallRock')
            b.slope(-1.8,1.8,-56,9.6,-52.6,1.2,.3,'water_clear','FallWater',nc=1); b.cyl(0,.75,-50.6,7,.2,'water',name='FountainWater',nc=1); b.ball(0,9.8,-56.6,1.2,'rock',name='FallTop',nc=1,use='jet',ua=dict(Kind='fall'))
        for x,z,c in((-13,-50,'petal_pink'),(9,-48,'petal_yellow'),(-10,-64,'petal_blue')): P(b,x,z,'F',flowerbed,5,3,(c,'petal_white'),y=.6)
    with b.group('WaterArch'):
        for x in(-37.2,-23.2): b.box(x-.6,x+.6,-8 if x>-30 else G,10,-55.2,-52.8,'aqua','ArchPost')
        b.box(-38,-22.4,9.4,11,-55.4,-52.6,'aqua','ArchBeam',nc=1); [b.box(-35.4+2.7*i,-33.6+2.7*i,0,9.4,-54.05-.02*i,-53.95-.02*i,'water_clear','ArchWater',nc=1) for i in range(5)]
    T=trip.Trip(RIVER,loop=True); K=8; S=T.length/K
    with b.group('LazyRiver'):
        start(b,(0,0,-34),RIVER,Loop=True,Title='Lazy River',Names='The dock',Vehicle='rings',Spread=round(S,2),Say='2:Lean back and relax. The river does the work.')
        for i in range(K):
            p=T.at(-S*i); d=T.look(-S*i)
            with b.at(p[0],0,p[2],turn=math.degrees(math.atan2(-d[0],-d[2]))): ring(b,('coral','aqua','petal_yellow','mint')[i%4]); [q for q in b.parts[-14:] if q['n']=='TripBase'][-1]['ua']=dict(Car=i)
    with b.group('RiverDock'):
        b.box(-5,5,G,.6,-28.6,-25.4,'deck','Dock'); P(b,3.6,-26,'F',lambda k:(k.box(-.2,.2,0,3.4,-.2,.2,'whiteboard','BoardPost'),k.box(-.9,.9,3.4,5,-.2,.2,'aqua','BoardButton',nc=1,use='board',ua=dict(Trip='LazyRiver',Stop=1,What='Lazy River',Do='Get in a ring',Reach=10))),y=.6)
        b.spot(-1.5,1.5,.7,1.2,-28,-26,'TripExit',tag='DreamExit',ua=dict(Trip='LazyRiver',Stop=1,Name='The dock'))
        with b.at(-4,0,-26): b.sign(0,6.4,0,5.4,2.2,'LAZY\nRIVER',st='aqua',color='#ffffff',d=.2); b.box(-.2,.2,0,5.5,-.17,.1,'whiteboard','SignPost')
def splashzone(b):
    """dry play floor with water toys: mushrooms, jets, a big bucket that tips over, small slides"""
    with b.group('SplashZone'):
        b.box(6,46,-1.1,-.02,-20,20,'rubber_blue','SplashFloor'); [b.cyl(x,-.03+.004*i,z,d,.06,c,name='SplashDot',nc=1) for i,(x,z,d,c) in enumerate(((14,-12,9,'sky'),(38,-10,11,'aqua'),(26,2,13,'sky'),(12,12,8,'aqua'),(39,13,9,'sky')))]
        for x,z,h,c in((14,-12,9,'coral'),(39,13,11,'petal_yellow')):
            with b.group('Mushroom'),b.at(x,0,z): b.cyl(0,h/2,0,1.3,h,'whiteboard',name='MushroomStem'); b.cyl(0,h+.3,0,8,.8,c,name='MushroomTop',nc=1); b.cyl(0,h+1,0,6,.8,c,name='MushroomTop',nc=1); b.cyl(0,h+1.6,0,3.4,.6,c,name='MushroomTop',nc=1); b.cyl(0,h/2,0,7.4,h-.2,'water_clear',name='MushroomWater',nc=1); [b.cyl(2.2*math.cos(a),h+1.45,2.2*math.sin(a),1,.12,'whiteboard',name='MushroomDot',nc=1) for a in(.5,2.6,4.6)]; b.box(-.5,.5,h+1.9,h+2.1,-.5,.5,c,'MushroomSpring',nc=1,use='jet',ua=dict(Kind='mushroom'))
        for i,(x,z) in enumerate(((24,-13),(29,-15),(33,-3),(20,-2),(27,9))): b.cyl(x,.03,z,1.4,.1,'steel',name='GroundJet',nc=1,use='jet',ua=dict(Kind='jet',Turn=i))
        with b.group('TipBucket'),b.at(27,0,2):
            for s in(-1,1): b.box(s*5.4-.5,s*5.4+.5,0,17,-.5,.5,'aqua','BucketPost'); b.box(s*5.4-.4,s*5.4+.4,0,1,-3,3,'aqua','BucketFoot')
            b.box(-6.2,6.2,17,18,-.6,.6,'aqua','BucketBeam',nc=1); b.cyl(0,15.4,0,.3,10.4,'steel','x','BucketAxle',nc=1); b.cyl(0,14.6,0,5,5,'coral',name='BucketPan',nc=1,use='bucket',ua=dict(Period=18)); b.cyl(0,17,0,5.5,.5,'petal_yellow',name='BucketPan',nc=1); b.cyl(0,17.1,0,4.5,.4,'sky',name='BucketPan',nc=1); b.box(-2,2,.1,14,-4.4,-3,'water_clear','BucketWater',nc=1,tr=1)
            with b.at(0,20,-.5): b.sign(0,0,0,9,2,'STAND HERE!',st='coral',color='#ffffff',d=.2)
        P(b,16,4,'B',slide,6,'petal_yellow'); P(b,38,2,'F',slide,6,'coral')
def waterpark(b):
    b.start=(-66,0); b.box(-84,-50,-1.1,G,-86,84,'paving','TestGround')
    with b.group('SplashBay'):
        rh=(-37,37,-81,-27); ph=groundpool(b,-40,-4,24,80,'sandstone','L')
        lot(b,-50,50,-86,-22,'grass',[rh,(-24,24,-27,-22)],name='ParkGrass'); lot(b,-24,24,-27,-22,'sandstone',name='ParkFloor'); lot(b,-50,50,-22,84,'sandstone',[ph,(6,46,-20,20)],name='ParkFloor')
        river(b); tower(b); splashzone(b)
        with b.group('Hedges'):
            for z in(-85.2,83.2): b.box(-49.8,49.8,G,4,z-.8,z+.8,'leaf','Hedge')
            for x in(-49.2,49.2):
                for u,v in((-84.4,-9),(9,82.4)): b.box(x-.8,x+.8,G,4.02,u,v,'leaf','Hedge')
        with b.group('ParkGate'):
            for x,f in((-49.2,'L'),(49.2,'R')):
                for z in(-9.6,9.6): b.box(x-1.4,x+1.4,G,15,z-1.4,z+1.4,'aqua','GatePost'); b.ball(x,16.2,z,3.4,'coral',name='GateBall',nc=1)
                b.box(x-.6,x+.6,11.4,15.4,-8.2,8.2,'whiteboard','GateBeam',nc=1)
                for q in(-1,1):
                    with b.at(x+q*.6,0,0,'R' if q>0 else 'L'): b.sign(0,13.4,0,15,3.2,'SPLASH BAY',st='aqua',color='#ffffff',d=.16)
                for i in range(5): b.wedge(x-.5,x+.5,15.4,17,-8+3.2*i,-8+3.2*i+1.6,'sky','B','GateWave',nc=1); b.wedge(x-.5,x+.5,15.4,17,-6.4+3.2*i,-6.4+3.2*i+1.6,'sky','F','GateWave',nc=1)
        # by the gate: lockers, cabins, snacks
        with b.at(-34,G,-13,'B'): hut(b,14,8,'SPLASH SNACKS','Slush|Mango ice cream|Hot dog|Fruit cup','Snack hut','aqua',('Pip','Snack seller',['Eat first or slide first? Slide first!','The blue slush turns your tongue blue.'],'#f0806a'))
        P(b,-48.2,15.6,'R',locker,8,'aqua',y=G); P(b,-48,26,'R',vending,'Water|Lemonade|Ice cream',y=G)
        with b.group('SwimCabins'):
            for i,c in enumerate(('coral','petal_yellow','mint')):
                with b.at(-16+7.4*i,G,-19.6,'B'),b.group('BeachCabin'):
                    b.box(-3.4,3.4,0,.3,-5,1,'deck','CabinFloor'); [b.box(s*3.2-.2,s*3.2+.2,.3,8,-4.6,.8,c,'CabinWall') for s in(-1,1)]; b.box(-3,3,.3,8,.4,.8,c,'CabinWall'); b.gable(-3.4,3.4,-4.8,1,8,2.2,'whiteboard',c,.4,.3); P(b,0,.3,'F',lambda k:(k.box(-1.6,1.6,5.4,5.5,-.6,-.1,'oakw','Rail',nc=1,use='wardrobe'),[k.box(-1.3+.65*q,-1.1+.65*q,3,5.4,-.6,-.2,('blue','yellow','coral','mint','petal_pink')[q],'Clothes',nc=1) for q in range(5)]),y=.3)
        for i,x in enumerate((-37,-26.6,-16.2)): P(b,x,11.4,'B',sunset,('coral','petal_yellow','aqua')[i],y=G)
        P(b,-44,34,'F',lambda k:(k.box(-1.6,1.6,0,.3,-.8,.8,'deck','TowelRack'),[k.box(-1.2+1.2*i-.45,-1.2+1.2*i+.45,.3,2.6,-.4,.4,('coral','aqua','petal_yellow')[i],'Towel',nc=1) for i in range(3)]),y=G); P(b,-44,60,'R',lifebuoy,y=G); P(b,-8,-24.6,'F',lifebuoy,y=G)
        for x,z in((-45,44),(-45,74),(4,80),(34,79),(46,60),(46,28),(-44,-32),(-44,-74),(44,-78),(44,-34),(-6,-83.4),(2,16)): P(b,x,z,'F',palm2,14+x%3,1,y=G)
        P(b,14,20.8+3,'F',flowerbed,10,2.6,('petal_red','petal_yellow'),y=G); P(b,47.4,-15.4,'L',parkbench,y=G); P(b,47.4,15.6,'L',parkbench,y=G)
        npc(b,-44.6,-6.4,'L','Wendy','Ticket helper',['Welcome to Splash Bay! Everything is free today.','The Big Drop is the fastest slide.','Stand under the bucket if you dare!'],'#59c3cf','#f0806a',y=G); npc(b,0,20.6,'L','Lifeguard Lou','Lifeguard',['One at a time on the slides, please!','Swim to the steps on the left side.'],'#cf4a3d','#f4c542',y=G); npc(b,6.4,-24.2,'F','Lily','River helper',['Sit in a ring and float all the way round.'],'#59c3cf','#fafafa',y=G); npc(b,30,-11,'L','Timo','Little splasher',['The bucket got me! Again!'],'#f4c542','#3f7fc4','dance',y=0)
