"""Dream Port: a working harbour. Quay with two big cranes, a cargo ship you can walk on, container yard, warehouse, harbour office with a look-out, fish market, sailors' cafe, ferry house and a landing for boats.
World coordinates for the ground set, floor height 0, the water stands at -4."""
from bits import *
from vehicles import wheel,carseat,wheelhand,chassis,lights,van
from craft import boat,rails,hull,crewman
from bayprops import rail2,lifebuoy
from offices import restrooms
from flags_ import flagpole
import roadside as S
PAD=(520,1100,1270,1890,0); QX=1018
SHIPC=('#b5523b','#2f6f8f','#d9a441','#5f8a5a','#c8c4ba','#8a4f7d','#3f5f9f','#d9773f')
def cont(b,x,y,z,t,c,L=20,open_=False,ribs=4):
    with b.at(x,y,z,turn=t): container(b,c,L,open_,ribs)
def forklift(b,paint='paint_yellow'):
    """a small lift truck with two forks and a pallet; you can drive it"""
    with b.group('Car'):
        chassis(b,5,8,1.0,3,'Forklift',34,5.2); b.box(-2,2,1.2,3.4,-1.2,3.6,paint,'BodyLow',nc=1); b.box(-1.9,1.9,3.4,4.4,1.6,3.7,paint,'BodyMid',nc=1); b.box(-2,2,1,1.5,-3,-1.2,'dark','CarFloor',nc=1); [b.rod((s*1.9,3.2,3.2),(s*1.8,9,2.4),.22,'dark','CabPost',nc=1) for s in(-1,1)]; [b.rod((s*1.9,1.4,-2.8),(s*1.8,9,-2.0),.22,'dark','CabPost',nc=1) for s in(-1,1)]; b.box(-2.1,2.1,9,9.25,-2.3,2.8,paint,'Roof',nc=1)
        for s in(-1,1): b.box(s*1.2-.18,s*1.2+.18,.4,10.4,-3.7,-3.4,'steel','Mast',nc=1); b.box(s*1.1-.3,s*1.1+.3,.5,.7,-7.2,-3.7,'steel','Fork',nc=1); b.cyl(s*1.5,8.6,-2.3,.7,.3,'neon_white','z','HeadLight',nc=1); b.box(s*1.9-.12,s*1.9+.12,2,3,3.6,3.72,'neon_red','TailLight',nc=1)
        [b.box(-1.5,1.5,y,y+.3,-3.8,-3.5,'steel','MastBar',nc=1) for y in(1.2,5.4,10.1)]; b.cyl(0,9.8,0,.6,.7,'neon_amber',name='Beacon',nc=1)
        with b.at(0,.75,-5.6): [b.box(-2.2,2.2,.5,.65,q-.3,q+.3,'oakw','Pallet',**N) for q in(-1.4,-.7,0,.7,1.4)]; [b.box(q-.2,q+.2,0,.5,-1.7,1.7,'oakw','Pallet',**N) for q in(-2,0,2)]; b.box(-1.9,1.9,.65,3.2,-1.5,1.5,'cork','CardBox',nc=1)
        carseat(b,0,.8,3.6,'char',True,True); wheelhand(b,0,5.4,-1.2)
        for k,x,z in(('FL',-2.1,-2.4),('FR',2.1,-2.4),('RL',-2,2.8),('RR',2,2.8)): wheel(b,k,x,z,1.05 if k[0]=='F' else .9,.9,paint,2)
def bigtruck(b,paint='paint_red',c='#2f6f8f',name='Container Truck'):
    """a long truck with a sea box on its back"""
    with b.group('Car'):
        L=38; chassis(b,8.2,L-1,1.2,3.6,name,62,24); b.box(-1.5,1.5,1.6,2.6,-15,18.6,'dark','Under',nc=1); b.box(-4,4,2.6,3.2,-6.2,18.8,'dark','TruckBed',nc=1)
        with b.at(0,3.2,6.6): container(b,c,24)
        zf,zb=-18.6,-8.2; [b.box(*sorted((s*4,s*3.86)),2.2,6.2,zf+.6,zb,paint,'BodyLow',nc=1) for s in(-1,1)]; b.box(-4,4,3.2,6.2,zf,zf+.6,paint,'Nose',nc=1); b.box(-4,4,1.2,3.2,zf-.2,zf+.5,'dark','Bumper2',nc=1); b.box(-2.6,2.6,3.5,5.7,zf-.06,zf,'paint_black','Grille',nc=1); [b.box(-2.5,2.5,3.7+.4*i,3.8+.4*i,zf-.12,zf-.05,'steel','GrilleBar',**N) for i in range(5)]
        b.quad((-3.8,6.2,zf+.1),(3.8,6.2,zf+.1),(3.6,10.2,zf+.9),(-3.6,10.2,zf+.9),'carglass',.1,'WindScreen'); b.box(-4,4,10.2,10.8,zf+.6,zb,paint,'Roof',nc=1); b.quad((-3.6,10.8,zf+1.4),(3.6,10.8,zf+1.4),(3.6,13,zb-.6),(-3.6,13,zb-.6),paint,.14,'WindGuard'); b.box(-4,4,2.6,10.4,zb-.3,zb,paint,'CabBack',nc=1)
        for s in(-1,1):
            b.quad((s*3.98,6.2,zf+.2),(s*3.98,6.2,zb-3),(s*3.98,10.1,zb-3),(s*3.98,10.1,zf+1),'carglass',.08,'SideGlass'); b.box(*sorted((s*4,s*3.86)),6.2,10.4,zb-3,zb,paint,'BodyMid',nc=1); b.rod((s*3.9,6.2,zf+.1),(s*3.7,10.3,zf+.95),.3,paint,'Pillar',nc=1); b.box(*sorted((s*4.02,s*4.06)),2.6,9.8,zf+3.4,zf+3.46,'black','DoorGap',**N); b.box(*sorted((s*4.1,s*4.9)),7,9.2,zf-.2,zf+.1,'dark','Mirror',nc=1); b.cyl(s*3.5,8,zb+.6,.6,9,'steel',name='ExhaustPipe',nc=1); b.box(*sorted((s*2.6,s*3.9)),1.3,3.0,-6,2,'steel','FuelTank',nc=1); b.box(*sorted((s*3.2,s*4)),3.6,4.6,zf-.08,zf+.02,'neon_white','HeadLight',nc=1); b.box(*sorted((s*3,s*3.9)),2.2,2.9,18.7,18.85,'neon_red','TailLight',nc=1); carseat(b,s*2,zf+5.4,5.0,'char',s<0,True)
        b.box(-3.8,3.8,2.2,2.5,zf+.8,zb-.4,'dark','CarFloor',nc=1); b.box(-3.8,3.8,4.8,6.2,zf+.6,zf+2,'dark','Dash',nc=1); wheelhand(b,-2,6.9,zf+3); [b.cyl(-2.8+1.4*i,11.1,zf+1.1,.5,.4,'neon_amber',name='RoofLamp',nc=1) for i in range(5)]
        for k,x,z in(('FL',-3.6,-14),('FR',3.6,-14),('RL',-3.6,10),('RR',3.6,10)): wheel(b,k,x,z,1.7,1.2,'paint_silver',2)
        for z in(-3.4,14):
            for s in(-1,1): b.cyl(s*3.6,1.7,z,3.4,1.2,'tyre','x','Tyre',nc=1); b.cyl(s*4.0,1.7,z,2.0,.5,'paint_silver','x','TyreRim',**N)
def crane(b,n):
    """a big harbour crane on rails. Climb the ladder to the cabin and look down through its glass floor. The arm looks to +X, over the ship"""
    c='orange' if n==1 else 'aqua'
    with b.group('HarbourCrane'):
        for x in(-40,0):
            for z in(-11,11): b.box(x-1.5,x+1.5,2.4,62,z-1.5,z+1.5,c,'CraneLeg'); b.box(x-2.4,x+2.4,.3,2.4,z-4,z+4,'dark','CraneFoot'); [b.cyl(x,1,z+q,2,1.6,'steel','x','CraneWheel',nc=1) for q in(-2.6,0,2.6)]
            b.box(x-1.2,x+1.2,14,16.6,-11,11,c,'CraneBar'); b.box(x-1.2,x+1.2,58,61,-11,11,c,'CraneBar'); [b.beam((x,17,q*10.6),(x,57,-q*10.6),1,1,c,'CraneCross',nc=1) for q in(-1,1)]
        for z in(-11,11): b.box(-40,0,58,61,z-1.2,z+1.2,c,'CraneBar'); b.beam((-40,17,z),(0,57,z),1,1,c,'CraneCross',nc=1); b.box(-40,0,14,16,z-.9,z+.9,c,'CraneBar',nc=1)
        for z in(-4,4): b.box(-52,66,62,65.4,z-1,z+1,c,'CraneArm'); [b.beam((-50+12*i,62.4,z),(-44+12*i,65.2,z),.5,.5,'whiteboard','ArmCross',**N) for i in range(9)]
        [b.box(x-.5,x+.5,62.6,63.6,-4,4,c,'ArmBar',nc=1) for x in range(-52,67,13)]; [b.box(x-1,x+1,61,84,z-1,z+1,c,'CraneTop') for x in(0,) for z in(-4,4)]; b.box(-1,1,82,84,-4,4,c,'CraneTop'); [b.rod((0,83.4,z),(q,65.4,z),.5,'steel','CraneCable',nc=1) for z in(-4,4) for q in(60,30,-48)]; b.box(-50,-38,65.4,73,-6,6,c,'EngineHouse'); b.box(-50.1,-37.9,68,70,-6.1,6.1,'whiteboard','EngineStripe',nc=1); b.box(-52,-36,62,65.4,-7,-5,'stone_dark','CounterWeight')
        with b.at(-44,69,-6.1): b.sign(0,2.7,0,10,2.4,'PORT %d'%n,st=c,color='#ffffff',d=.1)
        b.ball(0,85,0,1.6,'neon_red',name='CraneLight',nc=1,tag='DreamNight',light=[40,.8]); [b.box(x-2,x+2,61.4,62,-1,1,'neon_white','CraneLamp',nc=1,tag='DreamNight',light=[60,1.2]) for x in(-20,24,50)]
        # the cabin: a glass room under the arm, ladder and walkway
        with b.at(12,48,0): b.box(-5,5,0,.6,-5,5,'glass_rail','CabinFloor',nc=0); b.box(-5,5,10,10.8,-5,5,c,'CabinRoof'); [b.box(x-.4,x+.4,.6,10,z-.4,z+.4,c,'CabinPost') for x in(-4.6,4.6) for z in(-4.6,4.6)]; b.box(4.7,4.95,.6,10,-4.2,4.2,'glass','CabinGlass'); [b.box(-4.2,4.2,.6,10,s*4.8-.12,s*4.8+.12,'glass','CabinGlass') for s in(1,)]; b.box(-4.2,4.2,.6,3.8,-4.92,-4.68,'glass','CabinGlass'); b.box(2,4.4,.6,3.4,-2.4,2.4,'dark','CraneDesk'); [b.box(2.4+.6*(i%3),2.7+.6*(i%3),3.4,3.6,-1.8+1.1*(i//3),-1.4+1.1*(i//3),('neon_red','neon_green','neon_amber')[i%3],'DeskButton',**N) for i in range(9)]; [b.cyl(2.8,4.2,s*2,.2,1.6,'steel',name='Lever',nc=1) for s in(-1,1)]; b.seat(-1.8,.4,1.9,2.3,-1.1,1.1,'char'); b.box(-2.1,-1.7,2.3,5.4,-1.1,1.1,'char','ChairBack',nc=1); b.cyl(-.7,1.25,0,.6,1.4,'steel',name='ChairFoot'); b.box(-1.5,1.5,10.8,14,-3.4,3.4,'steel','CabinHanger',nc=1)
        b.truss(2.6,-15,0,49.6); b.box(-1.4,12,47.6,48.2,-17,-12.5,'steel','CraneWalk'); b.box(7,12,47.6,48.2,-12.5,-5,'steel','CraneWalk'); [b.box(*q,'yellow','WalkRail',nc=0) for q in((4,12,48.2,51.4,-17.1,-16.9),(11.9,12.1,48.2,51.4,-17,-5),(-1.5,-1.3,48.2,51.4,-17,-12.6),(-1.4,7,48.2,51.4,-12.6,-12.4),(6.9,7.1,48.2,51.4,-12.5,-5))]
def ground(b):
    b.start=(560,1583); T=Town(b,'DreamPort',PAD,seed=41,pave='paving',walk=9); r=T.r
    T.street('x',1560,36,520,880); T.street('z',880,30,1296,1872,lines=True)
    T.square(904.01,QX,1284,1880,'concrete','QuayFloor'); T.square(640,855.99,1596,1862,'concrete','QuayFloor'); T.yard(700,780,1470,1528); T.yard(536,560,1596,1660)
    T.lawn(520,1010,1270,1890); T.keep+=[(860,904,1300,1870),(1010,1100,1270,1890)]; T.holes.append((1020,1100,1270,1890,-16,11))      # deep water right at the quay
    T.build(trees=48,lamps=48,signals=False,tree=('Oak1','Oak3','Pine1'),puddles=True)
    with b.group('Quay'):
        b.box(QX,QX+2,-15,.3,1284,1880,'stone_dark','QuayWall'); b.box(QX-1.2,QX+2.2,.0,.35,1284,1880,'concrete','QuayEdge',hx='#d9b23a'); [b.box(x-.3,x+.3,-.12,-.02,1290,1874,'steel','CraneRail',**N) for x in(964,1004)]
        for i in range(19):
            z=1300+31*i; b.cyl(QX-4,1,z,2,2.2,'dark',name='Bollard'); b.cyl(QX-4,2.2,z,2.8,.5,'dark',name='BollardTop',nc=1); b.cyl(QX+2.6,-2.4,z+12,4.2,1.6,'tyre','x','Fender',nc=1)
        [b.box(938,939,-.12,-.05,1300+20*i,1310+20*i,'line','QuayLine',hx='#e8c13a',**N) for i in range(28)]
        for z in(1640,1712,1790,1860): P(b,QX-3,z,'L',lifebuoy,3.4,y=-.1)
        for z in(1296,1420,1560,1700,1840): P(b,944,z,'R',floodlight,y=-.1)
    with b.group('BoatLanding'):                                      # a low wooden landing for the ferry and small boats
        b.box(1021,1033,-3.4,-2.7,1650,1846,'deck','Pontoon'); [b.box(1033,1063,-3.4,-2.72,z-3,z+3,'deck','PontoonArm') for z in(1660,1690,1720)]; [b.cyl(x,-5,z,1,9,'trunk',name='PontoonPost') for x in(1022.4,1032.4) for z in range(1652,1850,28)]; [b.cyl(x,-5,z,1,9,'trunk',name='PontoonPost') for x in(1048,1062) for z in(1656.4,1686.4,1716.4)]
        for z in(1700,1780):
            for i in range(3): b.box(QX+2-.0+1.0*i,QX+3+1.0*i+.2,-3.0,-.55-.72*i,z-4,z+4,'concrete','LandingStep')
        b.box(1032.6,1036.4,-2.7,-2.5,1793.6,1798.4,'oakw','GangPlank',nc=0); [b.rod((1033,.6,z),(1036,.3,z),.16,'rope','PlankRope',**N) for z in(1793.7,1798.3)]; [b.cyl(x,-1.2 if x<1035 else -1.4,z,.3,3.4,'whiteboard',name='PlankPost',nc=1) for x in(1033,1036) for z in(1793.7,1798.3)]
        [P(b,1027,z,'L',parkbench,y=-2.7) for z in(1740,1812)]; P(b,1031,1794,'L',ticket,'PortFerry',1,'Palm Island Ferry','Get on','teal',16,y=-2.7); getoff(b,'PortFerry',1,'Dream Port',1025.6,1786,-2.7)
        for (x,z,k,c,c2) in((1048,1675,'fish','paint_white','teal'),(1048,1705,'speed','paint_red','cream'),(1048,1735,'jet','paint_yellow','navy')): P(b,x,z,'R',boat,k,c,c2,y=-4)
    with b.group('ContainerYard'):
        k=0
        for i in range(5):
            for j in range(5):
                x,z=664+37*i,1636+46*j; h=(3,2,1,2,3,1,2)[(i*2+j*3)%7]
                if (i,j) in((4,0),(2,2)): continue                 # room to turn a truck
                for l in range(h):
                    for q in(-1,1): cont(b,x+q*4.3,-.1+8.5*l,z+r.uniform(-.6,.6),0,SHIPC[(k*3+l+j)%8],open_=(l==0 and k in(8,19))); k+=1
        cont(b,846,-.1,1700,90,SHIPC[2],20,True)
        for x,z in((682,1606),(756,1606),(830,1606),(682,1856),(830,1856)): P(b,x,z,'F',floodlight,y=-.1)
        for i in range(9): x=650+25*i; b.box(x,x+22,-.1,6,1864,1864.4,'zinc','YardFence',tr=.35)
    with b.group('PortVehicles'):
        for x,z,f,p,c in((742,1500,0,'paint_red','#2f6f8f'),(726,1500,0,'paint_blue','#d9a441')):
            with b.at(x,-.6,z,turn=f): bigtruck(b,p,c)
        for x,z,f in((790,1620,90),(950,1530,0)):
            with b.at(x,-.1,z,turn=f): forklift(b)
        with b.at(764,-.6,1500,turn=180): van(b,'paint_white','teal','FRESH FISH','Fish Van')
        with b.at(548,-.6,1626,turn=0): car(b,'hatch','paint_yellow','cream')
    with b.group('QuayThings'):
        for i,(x,z,t) in enumerate(((952,1330,10),(955,1380,80),(950,1470,0),(956,1610,30))):
            with b.at(x,-.1,z,turn=t): [crateb(b,3.0*(i2%3)-3,0 if i2<3 else 2.6,0,2.6) for i2 in range(4+i%2)]
        for x,z in((948,1356),(950,1500),(948,1590)): P(b,x,z,'F',ropecoil,y=-.1)
        for x,z in((960,1660),(960,1690),(958,1726)): P(b,x,z,'F',netpile,y=-.1)
        [P(b,912,z,'R',parkbench,y=-.1) for z in(1330,1420,1690,1730)]; P(b,914,1600,'R',signpost,(('Palm Island ferry',0),('Fish market',180),('Amber Souq',-90)),y=-.1); P(b,532,1534,'F',welcome,'DREAM PORT','the whole world comes by',28,y=-.32); P(b,600,1583,'F',busstop,'HARBOUR BUS',y=-.1); [P(b,920,1300+10*i,'R',flagpole,c,22,y=-.1) for i,c in enumerate(('teal','mustard','coral','navyp'))]
        with b.at(1008,-.1,1872): [b.cyl(0,3+6*k,0,6-.7*k,6,('red','whiteboard')[k%2],name='BeaconTower') for k in range(4)]; b.cyl(0,24.6,0,4.6,.8,'dark',name='BeaconDeck'); b.cyl(0,26.6,0,2.6,3.4,'neon_green',name='BeaconLight',nc=1,tag='DreamNight',light=[60,1.4]); b.cyl(0,28.8,0,3.6,1,'red',name='BeaconTop',nc=1)
        # stones that keep the waves out
        for i in range(26): b.oval(1022+4.6*i+r.uniform(-1,1),-5.4+r.uniform(-.8,1.6),1880+r.uniform(-6,6),r.uniform(8,12),r.uniform(6,9),r.uniform(8,12),'rock','WaveStone',R=turn3(r.uniform(-20,20),r.uniform(0,180),0),nc=0)
    with b.group('People'):
        for x,z,f,n,ro,l,c in((938,1400,'R','Big Bruno','Dock worker',['Left a bit! Right a bit! Stop!','That box is full of rubber ducks.'],'#ee8a3c'),(948,1540,'L','Mika','Forklift driver',['Beep beep! Coming through!'],'#f4c542'),(1026,1800,'L','Captain Noor','Ferry captain',['Palm Island? Ten songs and we are there.'],'#2c3e5c'),(962,1700,'F','Grandpa Sam','Net mender',['One hole after the other. The fish make them bigger.'],'#77543f'),(700,1612,'F','Rania','Yard boss',['Two hundred boxes and I know every one by name.'],'#cf4a3d'),(600,1536,'B','Theo','Postman',['A parcel from the other side of the sea!'],'#f4c542')): npc(b,x,z,f,n,ro,l,c,y=-2.7 if x>1020 else -.1)
    for i in range(26):
        x,z=r.uniform(530,850),r.choice((r.uniform(1280,1440),r.uniform(1870,1884)))
        if 690<x<790 and z>1460: continue
        T.plant(('Oak1','Pine1','Bush1','Pine2')[i%4],x,z)
    T.places=[('Big Quay','QUAY',926,1450,(904,1018,1284,1640),'#cfd3d8'),('Container Yard','YARD',655,1604,(640,856,1596,1862),'#b9bcc0'),('Ferry Landing','FERRY',1012,1780,(1018,1064,1650,1846),'#9fd0f0')]; T.save()
def crateb(b,x,y,z,s): 
    with b.at(x,y,z): crate_(b,s)
def ropecoil(b): [b.cyl(0,.25+.4*i,0,4-.3*i,.42,'rope',name='RopeCoil',nc=i>0) for i in range(4)]
def netpile(b): b.oval(0,.6,0,7,2.4,5,'green','NetPile',nc=0); [b.oval(-2+1.3*i,1.5+.3*(i%2),-1.6+.8*(i%3),1.1,1.1,1.1,'orange','NetFloat') for i in range(4)]
def floodlight(b):
    """a tall mast with four strong lamps"""
    b.box(-1.4,1.4,0,1.6,-1.4,1.4,'concrete','MastFoot'); b.cyl(0,16,0,.8,30,'zinc',name='MastPole'); b.box(-3.4,3.4,30.4,31,-.3,.3,'zinc','MastBar',nc=1); [b.box(x-1,x+1,31,32.6,-.9,.1,'zinc_dark','MastLamp',nc=1) for x in(-2.2,0,2.2)]; [b.box(x-.85,x+.85,31.1,32.5,-1,-.9,'neon_white','MastGlow',nc=1,tag='DreamNight',**(dict(light=[60,1.3]) if x==0 else {})) for x in(-2.2,0,2.2)]
def cranes(b):
    b.start=(20,-30)
    with b.at(0,0,-90): crane(b,1)
    with b.at(0,0,60): crane(b,2)
def ship(b):
    """the Dream Star, 212 long: a deck full of boxes, a kitchen, a bridge with the wheel. y 0 is the water"""
    b.start=(-30,20); T=[(-104,.4,21,.3,5,-1),(-94,8,19.6,3,1.4,-8),(-78,16.4,17.4,11,0,-10.4),(-56,21.6,14.4,18.4,0,-10.8),(84,21.6,14.4,19.6,0,-10.8),(102,18.6,14.4,14,.6,-8)]
    with b.group('CargoShip'):
        hull(b,T,'navyp','whiteboard','lamp_red','whiteboard',.6,.9,.7,.8,.9); [b.box(-w,w,13.2,14,z0,z1,'court','ShipDeck',hx='#5d7a68') for w,z0,z1 in((21.2,-56,84),(18.4,84,101),(16,-78,-56))]; b.box(-9,9,13.2,14,-90,-78,'court','ShipDeck',hx='#5d7a68')
        b.box(-21,21,-10.4,13.2,-56,84,'dark','ShipHold') ; b.box(-12,12,-8,13.2,-80,-56,'dark','ShipHold'); b.box(-14,14,-6,13.2,84,99,'dark','ShipHold')
        for s in(-1,1):
            for a,c in(((-56,84),) if s>0 else ((-56,14),(26,84))): rail2(b,'z',s*21.2,a,c,14,3.4,'whiteboard',10)
            for p,q in(((s*21.2,-56),(s*15.8,-78)),((s*15.8,-78),(s*8,-93)),((s*21.2,84),(s*18.2,101))): b.beam((p[0],17.4,p[1]),(q[0],17.4,q[1]),.24,.24,'whiteboard','RailBar',nc=1); b.beam((p[0],15.8,p[1]),(q[0],15.8,q[1]),.1,.1,'steel','RailBar',**N); b.beam((p[0],15.7,p[1]),(q[0],15.7,q[1]),.3,3.4,'white','FenceBlock',tr=1,noq=1)
            with b.at(s*19.4,10.4,-68,turn=(-90 if s>0 else 90)+s*16): b.sign(0,0,-.4,24,3.6,'DREAM STAR',st='navyp',color='#ffffff',d=.1)
            b.cyl(s*14.2,8,-84,2.4,.8,'steel','x','AnchorHole',**N); b.box(s*13.6-.4,s*13.6+.4,3.4,8,-84.6,-83.4,'dark','Anchor',nc=1); b.box(s*13.6-.5,s*13.6+.5,3,3.8,-86.4,-81.6,'dark','Anchor',nc=1)
        rail2(b,'x',100.6,-18,18,14,3.4,'whiteboard',9)
        k=0
        for i,z in enumerate((-44,-22,0,22)):
            for j,x in enumerate((-12.9,-4.3,4.3,12.9)):
                for l in range((3,2,3,1,2,3,2,2)[(i*3+j)%8]): cont(b,x,14+8.5*l,z,0,SHIPC[(k*5+l)%8]); k+=1
        # the house: living room, then the bridge on top
        with b.at(0,14,0):
            b.shell(-17,17,46,76,[(-10,7,9.4,'win',dict(sill=3,div=2)),(10,7,9.4,'win',dict(sill=3,div=2))],[(0,5,9,'door',dict(st='steel'))],[(54,5,9,'door',dict(st='steel')),(68,5,9.4,'win',dict(sill=3))],[(54,5,9.4,'win',dict(sill=3)),(68,5,9.4,'win',dict(sill=3))],sto='whiteboard',sti='wall',fr='steel'); b.room('Crew room',-16.6,16.6,46.4,75.6,'rubber_blue'); b.slab(-17.4,17.4,45.6,76.4,top=14,st='ceiling'); P(b,-6,75,'F',cafecounter,14,'Hot chocolate|Mint tea|Orange juice','Soup|Bread|Cookie','navy','oakw','SHIP KITCHEN',None,('Cook Pietro','Ship cook',['Soup today. Soup tomorrow. The sea likes soup.'],'#f6ead2')); [P(b,x,58,'F',ctable,4,'navy','oakw',3.4,'steel',1) for x in(-8,6)]; P(b,16.2,62,'L',sofa,8,'navy','coral'); [b.downlight(x,z) for x in(-9,9) for z in(53,68)]
            with b.at(17.6,0,48): b.stairs(3.4,14,1.6,1,'steel','R','white','whiteboard')
            b.box(17.4,21,13.2,14,70.4,76.4,'steel','BridgeDeck'); rail2(b,'z',20.9,70.4,76.4,14,3.4,'whiteboard',6); rail2(b,'x',76.3,-17,21,14,3.4,'whiteboard',8); rail2(b,'z',-17.2,46,76.3,14,3.4,'whiteboard',8)
            with b.at(0,14,0):
                b.shell(-14,14,46.4,68,[(x,8.4,10,'win',dict(sill=3)) for x in(-9.2,0,9.2)],[(8,5,9,'door',dict(st='steel'))],[(57,14,10,'win',dict(sill=3,div=2))],[(57,14,10,'win',dict(sill=3,div=2))],sto='whiteboard',sti='wall',fr='steel'); b.room('Bridge',-13.6,13.6,46.8,67.6,'rubber_blue'); b.slab(-15.4,15.4,44.8,69.4,top=14,st='ceiling'); b.box(-11,11,0,3,48.2,50.4,'navyp','BridgeDesk'); [b.box(-10+4*i,-7+4*i,3.0,4.6,48.4,48.7,'screen' if i==2 else 'neon_blue','RadarScreen',nc=1,**(dict(use='screen',ua=dict(Kind='radar')) if i==2 else dict(hx=('#1d4f5a','#24506e')[i%2]))) for i in range(6)]
                b.cyl(0,4.2,53,3.4,.24,'walnut','z','ShipWheel',nc=1); [b.add([0,4.2,53],[4.4,.22,.2],'walnut',R=turn3(0,0,45*i),name='WheelSpoke',**N) for i in range(4)]; b.box(-.6,.6,0,4.2,52.2,52.8,'walnut','WheelPost'); [b.seat(x-1.1,x+1.1,2.2,2.6,53.4,55.6,'char') for x in(-7,7)]; [b.box(x-1.1,x+1.1,2.6,5.6,55.6,56,'char','ChairBack',nc=1) for x in(-7,7)]; [b.cyl(x,1.1,54.5,.6,2.2,'steel',name='ChairFoot') for x in(-7,7)]; npc(b,4,56,'F','Captain Stella','Captain',['Welcome on the Dream Star! 212 studs from nose to tail.','Turn the wheel if you like. We are tied up. I hope.'],'#ffffff'); P(b,-13.4,62,'R',noticeboard,6,3.4); b.downlight(-7,58); b.downlight(7,58)
                b.box(-5,5,14,24,60,67,'lamp_red','Funnel'); b.box(-5.1,5.1,18,20.4,59.9,67.1,'whiteboard','FunnelStripe',nc=1); [b.cyl(x,24.8,63.5,1.6,1.8,'dark',name='FunnelPipe',nc=1) for x in(-2,2)]; b.cyl(0,20,51,.6,12,'whiteboard',name='ShipMast',nc=1); b.box(-4,4,21,21.6,50.6,51.4,'whiteboard','RadarBar',nc=1); b.box(-3,3,23,24,50.4,51.6,'whiteboard','RadarBar',nc=1); b.ball(0,26.6,51,1,'neon_white',name='MastLamp',nc=1,tag='DreamNight',light=[50,1])
        for s in(-1,1):
            with b.at(s*19,22,88): b.oval(0,0,0,5,4.6,17,'orange','LifeBoat',nc=0); b.oval(0,1.8,0,4,2.6,11,'whiteboard','LifeBoatTop'); [b.rod((0,2,q),(-s*1.6,5.6,q),.5,'steel','BoatHanger',nc=1) for q in(-6,6)]; [b.box(-s*1.6-.4,-s*1.6+.4,-8,6,q-.4,q+.4,'steel','BoatHanger') for q in(-6,6)]
        [b.cyl(x,14.9,z,1.4,1.8,'dark',name='ShipBollard') for x in(-10,10) for z in(-70,96)]; [b.rod((s*10,15.4,z),(-23,4,z+q),.4,'rope','ShipRope',**N) for s,z,q in((-1,-70,-26),(-1,96,20))]; b.cyl(0,17,-84,.5,6,'whiteboard',name='BowPole',nc=1)
        # the way up from the quay: steps along the ship, then a little bridge. The quay lies 3.9 over the water
        with b.at(-33,3.9,3,'F'): b.stairs(5,10,1.5,1,'steel','LR','white','yellow')
        b.box(-33.2,-20.6,13.3,13.95,18,26,'steel','GangBridge'); rail2(b,'x',26,-33,-21.2,13.9,3.4,'yellow',6); rail2(b,'z',-33.1,18,26,13.9,3.4,'yellow',8); rail2(b,'x',18,-27.8,-21.2,13.9,3.4,'yellow',6); [b.box(x-.5,x+.5,3.9,13.3,z-.5,z+.5,'yellow','GangPost') for x in(-32.6,-27) for z in(18.8,25.4)]
def warehouse(b):
    """a big hall with high racks, a loading door, a moving belt and an upstairs office"""
    b.start=(0,-9); w,d,H=96,62,24
    with b.group('Warehouse'):
        b.ceil=H; b.shell(-w/2,w/2,0,d,[(-30,16,15,'arch'),(-4,16,15,'arch'),(26,5,9,'door',dict(st='steel'))],[(0,14,20,'win',dict(sill=14,div=4)),(-30,14,20,'win',dict(sill=14,div=4)),(30,14,20,'win',dict(sill=14,div=4))],[(30,14,20,'win',dict(sill=14,div=4))],[(30,14,20,'win',dict(sill=14,div=4))],sto='zinc',sti='lightgrey',fr='steel'); b.room('Warehouse',-w/2+.4,w/2-.4,.4,d-.4,'concrete'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,H-.2,9,'zinc_dark','zinc',2); b.sign(0,20,-.6,52,4,'DREAM PORT  STORE 1',st='navyp',color='#ffffff',d=.2)
        for i in range(4):                                             # racks with boxes
            x=-34+16*i; [b.box(x-1.9,x+1.9,y,y+.3,18,54,'orange','RackShelf') for y in(5.6,11.2,16.8)]; [b.box(x+q*1.8-.2,x+q*1.8+.2,0,17.4,z-.2,z+.2,'steel','RackPost',nc=q>0 and z not in(18.2,53.8)) for q in(-1,1) for z in(18.2,30,42,53.8)]
            r=random.Random(i); [b.box(x-1.6,x+1.6,y,y+r.uniform(2.4,4.2),z,z+r.uniform(3,4.6),('cork','cream','teal','cork')[r.randrange(4)],'StoreBox',nc=y>3) for y in(0,5.9,11.5) for z in range(19,52,6)]
        with b.group('Belt'): b.box(24,30,2.6,3.2,16,54,'steel','BeltFrame'); b.box(24.4,29.6,3.2,3.35,16,54,'rubber','BeltTop',nc=1); [b.box(x-.2,x+.2,0,2.6,z-.2,z+.2,'steel','BeltLeg',nc=1) for x in(24.4,29.6) for z in(17,29,41,53)]; [b.box(25.4,28.4,3.35,5.6,20+9*i,23+9*i,('cork','teal','mustard','cork')[i],'BeltBox',nc=1) for i in range(4)]
        # the office upstairs, stairs along the wall
        with b.at(w/2-5.4,0,16.8): b.stairs(4.8,12,1.5,1,'steel','L','white','yellow')
        b.box(30,w/2-.5,11.4,12,35,d-.5,'steel','OfficeFloor'); rail2(b,'x',35.1,30,42.4,12,3.4,'yellow',6); rail2(b,'z',30.1,35,d-.6,12,3.4,'yellow',9)
        with b.at(0,12,0): P(b,39,d-.6,'F',workdesk,'white','teal'); P(b,46.6,50,'L',noticeboard,6,3.4); npc(b,36,50,'F','Mister Ledger','Store keeper',['Row four, shelf two, box nine. Rubber ducks.','I have counted everything. Twice.'],'#8465b5'); P(b,33,d-1.4,'F',plant,5)
        with b.at(-42,0,9,turn=20): forklift(b,'paint_orange')
        [P(b,x,z,'F',hanglamp,y=H-1) for x in(-30,0,30) for z in(16,44)]; P(b,14,d-.6,'F',vending); P(b,4,3,'F',lambda k:crate_(k,4)); P(b,9,3.4,'F',lambda k:crate_(k,3))
def hanglamp(b): b.rod((0,0,0),(0,-3.4,0),.12,'dark','LampRope',**N); b.cyl(0,-4,0,3.6,1.4,'zinc_dark',name='LampShade',nc=1); b.cyl(0,-4.7,0,2.8,.2,'neon_white',name='LampGlow',nc=1,light=[50,1.1])
def office(b):
    """the harbour office: a desk where ships sign in, stairs, and a glass look-out on top"""
    b.start=(0,-8); w,d=44,34; W=dict(sto='plaster_blue',sti='wall',fr='whiteboard')
    with b.group('HarbourOffice'):
        F1=[(-14,8,10,'win',dict(sill=2.6,div=2)),(0,6,10,'glass'),(14,8,10,'win',dict(sill=2.6,div=2))]; hole=(12.4,17.8,8.6,28.6)
        b.shell(-w/2,w/2,0,d,F1,[(-10,8,10,'win',dict(sill=2.6,div=2))],[(16,8,10,'win',dict(sill=2.6,div=2))],[(16,8,10,'win',dict(sill=5))],**W); b.room('Harbour office',-w/2+.4,w/2-.4,.4,d-.4,'oak'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,[hole],top=14); b.sign(0,12.2,-.6,28,1.9,'HARBOUR OFFICE',st='navyp',color='#ffffff',d=.14)
        P(b,-6,22,'F',reception,12,'navy','oakw','SHIPS SIGN IN HERE'); npc(b,-6,23.8,'F','Officer Dana','Harbour master',['Name of the ship? Where from? How many ducks?','The look-out is up the stairs.'],'#2c3e5c'); P(b,-21,8,'R',noticeboard,6,3.4); P(b,-20,29,'F',globe); P(b,-w/2+.5,18,'R',art,8,5,('navy','teal','cream')); [b.downlight(x,z) for x in(-14,0) for z in(8,24)]; P(b,4,d-.6,'F',seatrow_,3)
        with b.at(12.6,0,8.8): b.stairs(5,14,1.4,1,'oakw','L')
        with b.at(0,14,0):
            b.shell(-w/2,w/2,0,d,[(-14,8,10,'win',dict(sill=2.6,div=2)),(0,8,10,'win',dict(sill=2.6,div=2)),(14,8,10,'win',dict(sill=2.6,div=2))],[(-10,8,10,'win',dict(sill=2.6,div=2)),(10,8,10,'win',dict(sill=2.6,div=2))],[(16,8,10,'win',dict(sill=2.6,div=2))],[(16,8,10,'win',dict(sill=2.6,div=2))],**W); hole2=(-8.6,-3.2,10.6,30.6); b.room('Look-out',-w/2+.4,w/2-.4,.4,d-.4,'carpet_navy',holes=[hole]); b.slab(-w/2+.45,w/2-.45,.45,d-.45,[hole2],top=14); b.rail('z',12.2,8.8,28.4); b.rail('z',18.0,8.8,25); b.rail('x',8.5,12.4,17.8)
            [P(b,-18,z,'R',workdesk,'white','navy') for z in(10,)]; P(b,2,d-.6,'F',books,8,8,'oakw'); P(b,3,6,'B',sofa,9,'navy','coral'); [b.downlight(x,z) for x in(-14,4) for z in(8,24)]
            with b.at(-8.4,0,10.8): b.stairs(5,14,1.4,1,'oakw','LR')
            with b.at(0,14,0):                                          # the glass room on the roof
                b.shell(-14,10,4,33,[(-8,9,10.4,'win',dict(sill=1.4,div=2)),(4,9,10.4,'win',dict(sill=1.4,div=2))],[(-8,9,10.4,'win',dict(sill=1.4,div=2)),(4,9,10.4,'win',dict(sill=1.4,div=2))],[(12,12,10.4,'win',dict(sill=1.4,div=2)),(26,10,10.4,'win',dict(sill=1.4,div=2))],[(12,12,10.4,'win',dict(sill=1.4,div=2)),(26,10,10.4,'win',dict(sill=1.4,div=2))],**W); b.room('Glass room',-13.6,9.6,4.4,32.6,'oak',holes=[hole2]); b.rail('z',-2.9,10.8,30.4); b.rail('z',-8.8,10.8,30.4); b.rail('x',10.4,-8.6,-3.2); flatroof(b,-14.8,10.8,3.2,33.8,14,'whiteboard','concrete',1.2,'navyp'); b.downlight(4,12); b.downlight(4,26)
                from bayprops import telescope as tel
                P(b,5,7.4,'F',tel,'The ships'); P(b,6,28,'B',tel,'The sea'); b.cyl(-2,20,18,.5,10,'whiteboard',name='SignalMast',nc=1); b.box(-6,2,22,22.4,17.8,18.2,'whiteboard','SignalBar',nc=1); [b.box(-5.6+2.6*i,-3.8+2.6*i,20.4,21.8,17.95,18.05,('red','yellow','blue')[i],'SignalFlag',nc=1) for i in range(3)]
        for q in((-w/2-.4,w/2+.4,-.4,3.2),(-w/2-.4,w/2+.4,33.8,34.4),(-w/2-.4,-14.8,3.2,33.8),(10.8,w/2+.4,3.2,33.8)): b.box(q[0],q[1],27.9,28.6,q[2],q[3],'concrete','RoofDeck')
def seatrow_(b,n): [(b.seat(-n*1.3+2.6*i+.2,-n*1.3+2.6*i+2.4,1.7,2.1,-3,-.9,'teal'),b.box(-n*1.3+2.6*i+.2,-n*1.3+2.6*i+2.4,2.1,4.6,-.9,-.5,'teal','SeatBack',nc=1)) for i in range(n)]; b.box(-n*1.3,n*1.3,1.2,1.7,-2.6,-1,'steel','SeatFrame')
def fishmarket(b):
    """an open hall with fish on ice, big tanks, a soup kitchen"""
    b.start=(0,-10); w,d=64,42; H=16
    with b.group('FishMarket'):
        b.ceil=H; b.room('Fish market',-w/2,w/2,0,d,'ctile_mint'); [b.box(x-.9,x+.9,0,H,z-.9,z+.9,'whiteboard','HallPost') for x in(-w/2+1,-w/6,w/6,w/2-1) for z in(1,d/2)]; b.ext('x',d,-w/2,w/2,[(-20,8,10,'win',dict(sill=4)),(0,8,10,'win',dict(sill=4)),(20,8,10,'win',dict(sill=4))],1,sto='brick_white',sti='ctile_blue',fr='teal'); [b.ext('z',s*w/2,d/2,d-.45,[(d*.75,8,10,'win',dict(sill=4))],s,sto='brick_white',sti='ctile_blue',fr='teal') for s in(-1,1)]; b.gable(-w/2-1,w/2+1,-1,d+.6,H-.2,9,'roof_blue','whiteboard',2.4); b.sign(0,H-2.6,-1.2,34,2.6,'FISH MARKET',st='teal',color='#ffffff',d=.2); b.box(-w/2,w/2,H-1,H,-1,0,'whiteboard','HallBeam',nc=1)
        F=(('petal_pink','coral','Fresh fish'),('paint_silver','sky','Fresh fish'),('orange','red','Shrimps'),('lightgrey','navyp','Fresh fish'))
        for i,(x,z) in enumerate(((-20,10),(0,10),(20,10),(-20,24),(20,24))):
            c1,c2,it=F[i%4]; b.box(x-7,x+7,0,2.8,z-2.4,z+2.4,'whiteboard','FishTable'); b.slope(x-7,x+7,z-2.6,2.9,z+2.6,4.0,.5,'ice','IceBed'); r=random.Random(i)
            for k in range(12): xx=x-6+1.1*k; zz=z-1.4+(k%2)*2.4; yy=3.35+(zz-z+2.6)*.21; b.oval(xx,yy,zz,.7,.5,2.0,c1 if k%3 else c2,'Fish',R=turn3(-12,r.uniform(-14,14),0),**(dict(use='take',ua=dict(Item=it),nc=1) if k==5 else dict(noq=1)))
            b.sign(x,H-5.6,z,9,1.6,('CATCH OF THE DAY','SILVER FISH','SHRIMPS','BLUE FISH','LUCKY FISH')[i],st='charwood',color='#fff3dc',d=.2); [b.rod((x+q*4,H-4.8,z),(x+q*4,H-.2,z),.1,'steel','SignRod',**N) for q in(-1,1)]
        for i,x in enumerate((-22,-11)): b.box(x-5,x+5,0,3,d-7,d-1.4,'teal','TankFoot'); b.box(x-5,x+5,3,9,d-7,d-1.4,'glass','Tank',nc=0,tr=.7); b.box(x-4.8,x+4.8,3.1,8.3,d-6.8,d-1.6,'water_clear','TankWater',**N); [b.oval(x-3+1.6*k,4.4+(k*1.7)%3,d-4+(k%3)-1,1.6,.9,.5,('orange','yellow','blue','red')[k%4],'TankFish',noq=1) for k in range(5)]
        P(b,14,d-.9,'F',cafecounter,16,'Lemonade|Water|Mint tea','Fish soup|Fresh fish|Shrimps','teal','oakw','SOUP KITCHEN',None,('Marina','Soup cook',['Fish soup! Fresh from this morning.','Careful, hot!'],'#59c3cf')); [P(b,x,19,'F',ctable,2,'teal','oakw',2.8,'steel') for x in(-6,6)]
        npc(b,-20,14.4,'F','Loud Louis','Fish seller',['FRESH FISH! FRESH FIIISH!','I am not shouting. This is my normal voice!'],'#ffffff'); npc(b,20,14.4,'F','Quiet Queenie','Fish seller',['psst. The blue one is the best.'],'#5b7fb0'); [P(b,x,z,'F',hanglamp,y=H-.4) for x in(-16,16) for z in(12,30)]
        with b.at(-w/2-3,0,8): crate_(b,2.8)
        with b.at(-w/2-3,2.8,8): crate_(b,2.4)
def ferryhouse(b):
    """the ferry house: a waiting room with a clock and a timetable"""
    b.start=(0,-8); w,d=50,36
    with b.group('FerryHouse'):
        b.shell(-w/2,w/2,0,d,[(-16,9,10,'win',dict(sill=1.4,div=2)),(0,10,10,'arch'),(16,9,10,'win',dict(sill=1.4,div=2))],[(-16,9,10,'win',dict(sill=1.4,div=2)),(0,10,10,'arch'),(16,9,10,'win',dict(sill=1.4,div=2))],[(18,12,10,'win',dict(sill=1.4,div=3))],[(18,12,10,'win',dict(sill=1.4,div=3))],sto='plaster_white',sti='wall',fr='teal'); b.room('Ferry hall',-w/2+.4,w/2-.4,.4,d-.4,'terrazzo'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,13.8,11,'roof_blue','plaster_white',2.2); b.sign(0,12,-.6,26,1.9,'PALM ISLAND FERRY',st='teal',color='#ffffff',d=.14)
        with b.at(0,0,d+.6,'B'): b.sign(0,12,0,20,1.8,'TO THE BOAT',st='teal',color='#ffffff',d=.14)
        P(b,-19,d-.6,'F',cafecounter,10,'Orange juice|Water|Hot chocolate','Cookie|Croissant','teal','oakw','FERRY BAR',None,('Pim','Ferry helper',['The boat goes all day. It never gets tired.'],'#1f8a99')); [P(b,x,14,'B',lambda k:seatrow_(k,4)) for x in(-14,14)]; [P(b,x,20,'F',lambda k:seatrow_(k,4)) for x in(14,)]; P(b,24.4,28,'L',clock,8,3); P(b,20,d-.7,'F',vending); P(b,13,d-.6,'F',noticeboard,6,3.4)
        [b.downlight(x,z) for x in(-14,0,14) for z in(9,27)]
def cafe(b):
    """The Rusty Anchor: pancakes, sea songs, a ship in a bottle"""
    b.start=(0,-8); w,d=46,36
    with b.group('AnchorCafe'):
        b.shell(-w/2,w/2,0,d,[(-13,12,10,'win',dict(sill=2.4,div=3)),(0,6,9.6,'door',dict(st='red')),(13,12,10,'win',dict(sill=2.4,div=3))],[(14,5,9,'door',dict(st='red'))],[(12,8,10,'win',dict(sill=2.6,div=2))],[(12,8,10,'win',dict(sill=2.6,div=2))],sto='brick',sti='wall_navy',fr='whiteboard'); b.room('Anchor cafe',-w/2+.4,w/2-.4,.4,d-.4,'oak'); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'brick','concrete',2,'whiteboard'); b.sign(0,12,-.6,26,1.9,'THE RUSTY ANCHOR',st='navyp',color='#ffd79a',d=.14)
        P(b,-6,d-.6,'F',cafecounter,20,'Hot chocolate|Mint tea|Lemonade|Orange juice','Pancakes|Fish soup|Cookie','navy','oakw','ANCHOR MENU',None,('Olga','Cook',['Pancakes as big as a ship wheel!','Sing a sea song and you get jam.'],'#cf4a3d')); [P(b,x,z,'F',ctable,4,'cognac','walnut',3.4,'black',1) for x,z in((-15,8),(-5,13),(8,8),(16,16))]
        with b.at(18,0,29): b.box(-3,3,0,3,-1.4,1.4,'walnut','BottleTable'); b.cyl(0,4.2,0,2.2,4.4,'glass','x','BigBottle',nc=1,tr=.6); b.cyl(2.8,4.2,0,.9,1.4,'glass','x','BigBottle',nc=1,tr=.6); b.box(-1.2,1.2,3.6,4,-.3,.3,'oakw','SmallShip',**N); [b.tri((q,4,0),(q+.8,4,0),(q,5,0),'cream',.04,'SmallSail',**N) for q in(-.9,0)]
        [b.downlight(x,z,r=24) for x in(-13,0,13) for z in(8,20)]; [P(b,-w/2+.5,z,'R',art,5,4,('navy','teal','cream')) for z in(26,)]; b.cyl(0,18.4,2,.4,4,'dark',name='AnchorSign',nc=1); b.box(-1.6,1.6,19.6,20,1.8,2.2,'dark','AnchorSign',nc=1); [b.rod((0,16.4,2),(s*2,17.8,2),.4,'dark','AnchorSign',nc=1) for s in(-1,1)]
A=[('port','Port Streets',0,0,'F',0),('po_ship','Cargo Ship Dream Star',1043,1420,'F',-4),('po_cranes','Harbour Cranes',1004,1430,'F',0),('po_ware','Big Warehouse',618,1532,'B',0),('po_office','Harbour Office',826,1532,'B',0),('po_fish','Fish Market',855,1452,'R',0),('po_cafe','Rusty Anchor Cafe',855,1376,'R',0),('po_ferry','Ferry House',936,1780,'L',0)]
PORT=Region('DreamPort','Dream Port',(520,1070,1270,1890),0,'#8fb8de','#cfd3c4',A,{'Cargo Ship Dream Star':'SHIP','Harbour Cranes':'CRANES','Big Warehouse':'STORE','Harbour Office':'OFFICE','Fish Market':'FISH','Rusty Anchor Cafe':'CAFE','Ferry House':'FERRY'},{'Cargo Ship Dream Star':'#ff8a75','Harbour Cranes':'#ffb454','Fish Market':'#8fe0ea','Ferry House':'#9fd0f0'},{'Harbour Cranes':(950,1016,1326,1504),'Cargo Ship Dream Star':(1020,1066,1316,1524)},{'Harbour Cranes':(990,1410),'Cargo Ship Dream Star':(1010,1448)})
PORT.WATER=[(1018,1070,1270,1890)]
REGIONS=[PORT]
