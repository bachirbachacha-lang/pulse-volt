"""Dream Bay Airport. Origin: middle of the terminal's front, which looks along -Z. In the world it stands at x 600, z 178.
The runway, the gate of the plane and the helipad fit the routes in bayrides.py."""
from bayprops import *
from offices import restrooms
import bayrides as R
OX,OZ=600,178
def suitcase(b,x,z,c,y=0,h=2.4,use=False):
    with b.group('Suitcase'):
        b.box(x-.7,x+.7,y+.15,y+h,z-.4,z+.4,c,'Case',nc=1,**(dict(use='take',ua=dict(Item='Suitcase')) if use else {})); b.box(x-.3,x+.3,y+h,y+h+.5,z-.08,z+.08,'dark','CaseHandle',nc=1); [b.box(x+q*.5-.12,x+q*.5+.12,y,y+.18,z-.3,z+.3,'dark','CaseWheel',nc=1) for q in(-1,1)]
def checkin(b,n,name):
    """desk with a bag belt. origin: middle of the desk's back edge"""
    with b.group('CheckIn'):
        b.box(-3.6,1.2,0,3.4,-1.6,0,'whiteboard','Desk'); b.box(-3.8,1.4,3.4,3.6,-1.9,.2,'marble','DeskTop'); b.box(-3.6,1.2,.6,1.1,-1.68,-1.6,'aqua','DeskStripe',nc=1); b.box(1.4,3.8,0,1,-2.6,3.4,'steel','BagScale'); b.box(1.6,3.6,1,1.06,-2.5,3.4,'dark','BagBelt',nc=1)
        b.box(-2.2,-.6,3.6,4.9,-.7,-.5,'dark','Monitor',nc=1); b.box(-1.3,-.1,3.6,3.66,-1.7,-1,'aqua','CheckInButton',nc=1,use='checkin',ua=dict(What='Check-in desk '+str(n))); b.box(-3.6,3.6,8.4,10.2,1.2,1.5,'navyp','DeskSign',nc=1); b.sign(0,9.3,1.19,7,1.5,f'{n}   {name}',st='navyp',color='#ffffff',d=.05); [b.box(x-.06,x+.06,10.2,18,1.3,1.4,'steel','Rod',nc=1) for x in(-3,3)]; suitcase(b,2.6,1.6,('coral','teal','mustard','purple')[n%4],1.06)
def seatrow(b,n=5,c='navy'):
    with b.group('AirportSeats'):
        w=n*2.2; b.box(-w/2,w/2,1.1,1.3,-1.3,-1,'steel','SeatBar'); [b.box(x-.12,x+.12,0,1.2,-1.8,-.4,'steel','SeatLeg',nc=1) for x in(-w/2+.6,w/2-.6)]
        for i in range(n): x=-w/2+2.2*i+1.1; b.seat(x-.95,x+.95,1.4,1.7,-2,-.3,c); b.slope(x-.95,x+.95,-.35,1.6,.1,3.9,.25,c,'SeatBack',nc=1)
def scanner(b):
    """walk-through arch that says beep"""
    with b.group('Scanner'):
        for s in(-1,1): b.box(s*1.9,s*2.6,0,8.4,-.8,.8,'whiteboard','ScanSide')
        b.box(-2.6,2.6,8.4,9.4,-.8,.8,'whiteboard','ScanTop'); b.box(-1.6,1.6,8.6,9.1,-.86,-.8,'neon_green','ScanLight',nc=1,use='scanner'); b.box(-2,2,0,.05,-.8,.8,'aqua','ScanFloor',nc=1)
def xray(b):
    """bag scanner with a belt; bags travel through it"""
    with b.group('BagScanner'):
        b.box(-1.5,1.5,0,2.4,-9,9,'grey','BeltBody'); b.box(-1.3,1.3,2.4,2.5,-9,9,'dark','BagBelt',use='conveyor',ua=dict(Speed=3)) ; b.box(-1.9,1.9,2.5,6.6,-2.6,2.6,'navyp','XRay',nc=1); b.box(-1.92,1.92,4.8,5.4,-2.62,2.62,'aqua','XRayStripe',nc=1); [b.box(-1.3+.45*i,-.95+.45*i,2.6,5.2,z-.04,z+.04,'dark','XRayCurtain',nc=1) for i in range(6) for z in(-2.65,2.65)]
        for i,z in enumerate((-7,-4.6,5,7.6)): suitcase(b,0,z,('coral','teal','mustard','purple')[i],2.5,1.7)
def carousel_(b):
    """bag carousel: the scripts move the bags round it"""
    with b.group('BagCarousel'):
        for s in(-1,1): b.box(-10,10,0,1.7,s*2,s*5,'steel','CarouselBody'); b.box(-10,10,1.7,1.8,s*2.1,s*4.9,'dark','CarouselBelt',nc=1)
        for s in(-1,1): b.box(s*10,s*13,0,1.7,-5,5,'steel','CarouselBody'); b.box(s*10,s*12.9,1.7,1.8,-4.9,4.9,'dark','CarouselBelt',nc=1)
        b.box(-10,10,0,4.4,-2,2,'whiteboard','CarouselMiddle'); b.box(-9.9,9.9,3.4,4,-2.05,2.05,'aqua','CarouselStripe',nc=1); b.spot(-.2,.2,1.75,1.85,-.2,.2,'BagCentre',use='bagbelt',ua=dict(HX=11.4,HZ=3.5))
        for i in range(9):
            t=i/9*4; k=int(t); f=t-k; x,z={0:(-11.4+22.8*f,-3.5),1:(11.4,-3.5+7*f),2:(11.4-22.8*f,3.5),3:(-11.4,3.5-7*f)}[k]
            with b.group('Bag'): c=('coral','teal','mustard','purple','navy','lime','petal_pink','oakw','grey')[i]; b.box(x-.9,x+.9,1.8,3.1,z-.6,z+.6,c,'Case',nc=1); b.box(x-.3,x+.3,3.1,3.35,z-.1,z+.1,'dark','CaseHandle',nc=1)
def airstairs(b,h=6.2):
    with b.group('AirStairs'):
        n=6; [b.box(-2.2,2.2,0,1.03*(i+1),1.5*i,1.5*(i+1),'whiteboard','AirStep') for i in range(n)]; b.box(-2.2,2.2,0,h,9,13,'whiteboard','AirLanding',use='airstairs',ua=dict(Trip='DreamPlane')); [b.slope(s*2.3-.08,s*2.3+.08,0,3.2,9,h+3.2,.18,'aqua','AirRail',nc=1) for s in(-1,1)]; [b.box(s*2.3-.08,s*2.3+.08,h+3,h+3.2,9,13,'aqua','AirRail',nc=1) for s in(-1,1)]; [b.box(s*2.3-.08,s*2.3+.08,h if z>8 else 0,(h if z>8 else 0)+3.2,z-.08,z+.08,'aqua','AirPost',nc=1) for s in(-1,1) for z in(.1,9.1,12.9)]; [b.box(s*2.2,s*2.35,h,h+3,9,13,'white','FenceBlock',tr=1,noq=1) for s in(-1,1)]
def airport(b):
    b.start=(-45,-18); b.ceil=18; W=dict(sto='white',sti='wall',fr='steel')
    X=lambda x:x-OX
    Y=lambda z:z-OZ
    with b.group('Ground'):
        x0,x1,z0,z1=X(330),X(890),Y(156),Y(440)
        ap=(X(350),X(870),60.45,Y(308)); rw=(X(340),X(886),Y(334),Y(374)); tx=(X(350),X(812),Y(308),Y(334)); pk=(X(336),X(474),Y(166),Y(236))
        lot(b,*ap,'concrete',name='Apron'); lot(b,*rw,'runway',name='Runway'); lot(b,*tx,'runway',name='Taxiway'); lot(b,*pk,'asphalt',name='CarPark'); lot(b,X(474),X(760),-22,60.45,'paving',[(-100.45,100.45,-.45,60.45)],name='AirportSquare'); lot(b,x0,x1,z0,z1,'grass',[ap,rw,tx,pk,(X(474),X(760),-22,60.45)],name='AirportGrass')
    with b.group('RunwayLines'):
        L=lambda *a:b.box(*a,'line','RunwayLine',nc=1); m=Y(354)
        for i in range(17): L(X(372)+30*i,X(390)+30*i,-.1,-.06,m-.6,m+.6)
        for s in(-1,1): L(X(342),X(884),-.1,-.06,m+s*18.6-.3,m+s*18.6+.3); [L(X(346),X(362),-.1,-.06,m+s*(3+3.4*i)-1,m+s*(3+3.4*i)+1) for i in range(4)]; [L(X(866),X(882),-.1,-.06,m+s*(3+3.4*i)-1,m+s*(3+3.4*i)+1) for i in range(4)]; [b.ball(X(346)+36*i,.1,m+s*20.6,.6,'neon_amber' if i%2 else 'neon_white',name='RunwayLight',nc=1) for i in range(15)]
        Yl=lambda *a:b.box(*a,'yellow','TaxiLine',nc=1); Yl(X(450),X(752),-.1,-.06,Y(270)-.25,Y(270)+.25); Yl(X(640)-6,X(640)-5.6,-.1,-.05,Y(262),Y(278))
        with b.at(X(R.PAD[0]),-.1,Y(R.PAD[2])): b.cyl(0,.25,0,30,.5,'concrete',name='Helipad'); b.cyl(0,.52,0,26,.05,'yellow',name='PadRing',nc=1); b.cyl(0,.55,0,24.6,.05,'concrete',name='PadRing',nc=1); [b.box(q*4-1,q*4+1,.57,.62,-6,6,'whiteboard','PadH',nc=1) for q in(-1,1)]; b.box(-3,3,.57,.615,-1,1,'whiteboard','PadH',nc=1); [b.ball(14.2*math.cos(a*math.pi/4),.6,14.2*math.sin(a*math.pi/4),.6,'neon_green',name='PadLight',nc=1) for a in range(8)]
    with b.group('Terminal'):
        with b.group('Walls'):
            glass=lambda x,w=14:(x,w,14,'win',dict(sill=.6,div=4)); door=lambda x:[(x-3.05,6,10,'glass',dict(hinge=-1)),(x+3.05,6,10,'glass',dict(hinge=1))]
            b.ext('x',0,-100.45,100.45,[glass(x) for x in(-88,-70,-20,0,20,88)]+door(-45)+door(50)+[glass(70,12)],-1,y1=19.9,**W); b.ext('x',60,-100.45,100.45,[glass(x,16) for x in(-86,-64,-20,0)]+door(-42)+door(34)+[glass(x) for x in(64,)]+[(88,5,9,'door',dict(st='steel'))],1,y1=19.9,**W); b.ext('z',-100,.45,59.55,[glass(12,12),glass(42,16)],-1,y1=19.9,**W); b.ext('z',100,.45,59.55,[glass(12,12)],1,y1=19.9,**W)
            b.box(-104,104,20.6,22,-12,-.45,'whiteboard','FrontRoof'); b.slope(-104,104,-12,20.2,-16,18.6,.9,'aqua','FrontRoofEdge'); [b.cyl(x,10.2,-10,1.2,20.6,'whiteboard',name='FrontPost') for x in(-96,-72,-30,-8,14,36,66,96)]; b.box(-40,40,22,29,-9,-8,'whiteboard','NameBoard'); b.sign(0,25.6,-9,76,5.6,'DREAM BAY AIRPORT',st='whiteboard',color='#1f8a99',d=.15)
            [b.box(x-10,x+10,20.4,20.6,-10,-3,'neon_white','FrontLight',nc=1,light=[30,.9]) for x in(-45,50)]; [b.sign(x,12.2,-.5,14,1.7,t,st='aqua',color='#ffffff',d=.1) for x,t in((-45,'DEPARTURES'),(50,'ARRIVALS'))]
        flatroof(b,-100.8,100.8,-.8,60.8,20,'white','concrete',1.6,'aqua'); b.box(-99.5,99.5,18,18.2,.5,59.5,'ceiling','HallCeiling')
        b.room('Check-in hall',-100,26,0,28,'terrazzo'); b.room('Departure lounge',-100,26,28,60,'carpet_teal'); b.room('Arrivals',26,100,0,40,'terrazzo');
        b.wall('z',26,.45,59.55,[(8,8,10)],y1=18); b.wall('x',28,-99.55,25.7,[(-64,4,9.4),(-54,4,9.4)],y1=18,st='wall_warm'); b.wall('x',40,26.3,99.55,[(33,5,9),(88,5,9,'door',dict(st='steel'))],y1=18)
        # check-in hall
        for i,(x,n) in enumerate(((-26,'DREAM CITY'),(-15,'THE MOON'),(-4,'TREASURE ISLAND'),(7,'EVERYWHERE'))): P(b,x,22.4,'F',checkin,i+1,n); npc(b,x-1.4,24.6,'F',('Selma','Adil','June','Marco')[i],'Check-in helper',(['Hello! Press the green button for your boarding pass.','Gate 1 is through the scanner.'],['The plane goes every two minutes.','Window seat? They are all window seats!'],['Any bags today?','Have a dreamy flight!'],['Next, please!','Your seat is the best one.'])[i],'#2c3e5c')
        b.box(-34,18,0,.04,17.6,18,'yellow','WaitLine',nc=1)
        with b.group('FlightBoard'),b.at(-8,0,11): b.box(-9,9,10.4,16.4,-.35,.35,'black','BoardBox',nc=1); b.box(-8.6,8.6,10.8,16,-.42,-.35,'screen','FlightBoard',nc=1,use='screen',ua=dict(Kind='flights',Trip='DreamPlane')); [b.box(x-.1,x+.1,16.4,18,-.1,.1,'steel','Rod',nc=1) for x in(-7,7)]
        P(b,-8,11,'B',lambda k:k.box(-8.6,8.6,10.8,16,-.42,-.35,'screen','FlightBoard',nc=1,use='screen',ua=dict(Kind='flights',Trip='DreamPlane')))
        P(b,-85,27.6,'F',cafecounter,16,'Latte|Hot chocolate|Mint tea|Orange juice','Croissant|Muffin|Cookie','teal','oakw','SKY CAFE',None,('Lulu','Barista',['A coffee before your flight?','Our croissants fly off the shelf!'],'#1f8a99'))
        for x in(-92,-84,-76): P(b,x,11,'F',ctable,2,'coral')
        for x in(-28,-8,12): P(b,x,6,'B',seatrow,5,'navy')
        for x,c in((-33,'coral'),(-31,'teal'),(19,'mustard'),(21.4,'purple')): suitcase(b,x,5,c,0,2.6,True)
        with b.group('Trolleys'): [(b.box(20+.8*i,23+.8*i,.5,.7,12-.0+2.2*i,14.6+2.2*i,'steel','Trolley',nc=1),b.box(20+.8*i,23+.8*i,2.9,3.1,14.4+2.2*i,14.6+2.2*i,'coral','TrolleyBar',nc=1),b.box(20.1+.8*i,20.3+.8*i,.5,3,14.4+2.2*i,14.6+2.2*i,'steel','Trolley',nc=1),b.box(22.7+.8*i,22.9+.8*i,.5,3,14.4+2.2*i,14.6+2.2*i,'steel','Trolley',nc=1)) for i in range(2)]
        # scanners stand in the two openings
        for x in(-64,-54): P(b,x,28,'F',scanner)
        with b.at(-59,0,34): xray(b)
        npc(b,-49.6,33,'L','Officer Bilal','Scanner helper',['One at a time, please.','Beep! It was only your belt.'],'#3f7fc4','#2c3e5c'); b.sign(-59,12.4,27.68,18,1.7,'TO ALL GATES',st='navyp',color='#ffd75e',d=.08)
        # lounge
        for r in range(2):
            for x in(-20,-6,8): P(b,x,42+9*r,'F' if r else 'B',seatrow,5,('coral','navy')[r])
        with b.group('GateDesk'),b.at(-34,0,57.5): b.box(-3,3,0,3.4,-1.6,0,'whiteboard','Desk'); b.box(-3.2,3.2,3.4,3.6,-1.9,.2,'marble','DeskTop'); b.box(-.6,.6,3.6,3.8,-1.3,-.5,'aqua','GateButton',nc=1,use='board',ua=dict(Trip='DreamPlane',Stop=1,What='Gate 1: Dream Air',Do='Get on the plane',Reach=11)); b.box(-3,3,.6,1.1,-1.68,-1.6,'aqua','DeskStripe',nc=1)
        npc(b,-30,56,'F','Nadine','Gate helper',['Now boarding: Dream Air to everywhere!','The plane comes back every two minutes.'],'#59c3cf','#2c3e5c'); b.sign(-42,13,59.4,12,2.2,'GATE 1',st='navyp',color='#ffd75e',d=.1)
        with b.group('FlyShop'),b.at(-86,0,44):
            b.wall('z',13,-14,14,[(0,10,10)],st='wall_sage',y1=13); b.box(-13.6,13.2,13,13.4,-14.2,14.4,'wall_sage','ShopRoof',nc=1)
            with b.at(13.35,0,0,'R'): b.sign(0,11.6,0,16,1.8,'FLY SHOP',st='teal',color='#ffffff',d=.1)
            P(b,-9,-6,'F',gondola,8,2,False,'Toy plane'); P(b,-9,4,'F',gondola,8,5,False,'Snack bar'); P(b,0,-6,'F',gondola,6,4,False,'Neck pillow'); P(b,0,5,'F',gondola,6,3,False,'Teddy bear')
            with b.at(6.6,0,12.6): b.box(-2.6,2.6,0,3.3,-1.6,0,'teal','ShopDesk'); b.box(-2.8,2.8,3.3,3.45,-1.8,.1,'oakw','DeskTop'); P(b,0,-.8,'F',till,'Toy plane|Neck pillow|Chocolate|Teddy bear','Fly Shop')
            npc(b,3.2,11,'F','Sunny','Shop helper',['A toy plane for the real plane?','Neck pillows: very soft!'],'#5aa469'); [b.downlight(x,z,13) for x in(-7,6) for z in(-6,6)]
        P(b,18,30.4,'B',vending); P(b,12.6,30.4,'B',vending,'Lemonade|Snack bar|Chocolate'); P(b,-46,31,'F',plant,6); P(b,24.6,57,'L',plant,6); P(b,-2,29,'B',lambda k:(k.box(-7,7,0,1,-4,-.4,'rubber_blue','PlayMat'),[k.ball(-5+3.2*i,1.6,-2,1.3,('coral','petal_yellow','aqua','lime')[i],name='PlayBall',nc=1) for i in range(4)]))
        # arrivals
        P(b,62,24,'F',lambda k:carousel_(k)); b.sign(62,12.6,39.65,22,2.2,'BAGS FROM DREAM AIR',st='navyp',color='#ffd75e',d=.1); npc(b,40,12,'B','Lina','Waiting friend',['Welcome home! I made a sign and everything.'],'#ee9ab4','#3f7fc4'); npc(b,44,10,'B','Karim','Taxi driver',['Taxi? The yellow cars outside are free to drive!'],'#f4c542'); P(b,82,6,'B',seatrow,5,'coral'); P(b,97,24,'L',vending)
        with b.group('Restrooms'):
            D=restrooms(b,42,78,46,59.55); b.wall('x',46,26.3,99.55,D+[(34,8,10),(83,4,8.5,'door',dict(st='aqua'))],y1=13); b.room('Corridor',26,100,40,46,'terrazzo'); b.room('Gate hall',26,42,46,59.55,'terrazzo'); b.downlight(34,53,12.8,24,.9); b.sign(34,11.4,59.5,12,1.5,'TO THE PLANES',st='aqua',color='#ffffff',d=.1)
        with b.group('CrewRoom'):                                                          # where pilots wait for the next flight
            b.room('Crew room',78,100,46,59.55,'carpet_navy'); P(b,99.3,53,'L',sofa,8,'aqua','coral'); P(b,94.6,53,'L',coffee,3.6,2); P(b,78+E,52,'R',locker,4,'aqua'); P(b,92,46+E,'B',lambda k:(k.box(-3,3,0,3.2,-1.8,0,'white','Counter'),coffeemachine(k,'Coffee|Green tea|Water',3.2))); P(b,79.4,58,'R',plant,4.6); b.downlight(88,53,12.8,24,.9)
            with b.at(83.4,0,59.4,'F'): b.box(-2,2,4.4,7.2,-.2,0,'black','Monitor',nc=1); b.box(-1.85,1.85,4.55,7.05,-.26,-.2,'screen','FlightBoard',nc=1,use='screen',ua=dict(Kind='flights',Trip='DreamPlane'))
            npc(b,95.4,57.4,'L','Pilot Adnan','Pilot',['The door over there goes straight to the plane.','Coffee first, then clouds.'],'#fafafa','#2c3e5c')
            b.wall('z',42,46.3,59.55,y1=13); b.wall('z',78,46.3,59.55,y1=13); b.box(26.3,99.6,13,13.4,40.3,59.5,'ceiling','LowCeiling',nc=1)
        for x in(-86,-58,-30,-2,20): [b.downlight(x,z,18,30,.9) for z in(12,)]
        # colour: floor paths, wall bands, a wall of clouds and a toy plane under the ceiling
        for a in((-49,-41,.6,27.6),(-41,25.6,8.6,13.2),(-41,-36,13.2,17.6)): b.box(a[0],a[1],0,.03,a[2],a[3],'aqua','FloorPath',nc=1)
        for a in((-99.4,25.6,27.5,27.68),(-99.4,25.6,28.32,28.5)): b.box(a[0],a[1],14.6,15.4,a[2],a[3],'aqua','WallBand',nc=1)
        b.box(25.5,25.68,2,16,14,26,'sky','CloudWall',nc=1); [b.ball(25.4,y,z+q*1.7,2.6-.5*abs(q),'whiteboard',name='Cloud',nc=1) for z,y in((17,12),(21,8),(23,13.4)) for q in(-1,0,1)]
        with b.group('HangingPlane'),b.at(-62,12.6,15,turn=62): b.cyl(0,0,0,2.4,11,'coral','z','ToyPlane',nc=1); b.ball(0,0,-5.4,2.4,'whiteboard',name='ToyPlane',nc=1); b.box(-8,8,-.2,.2,-2,.8,'whiteboard','ToyWing',nc=1); b.box(-3,3,.2,.5,4.2,5.6,'whiteboard','ToyWing',nc=1); b.box(-.2,.2,.8,3.6,3.8,5.6,'aqua','ToyFin',nc=1); [b.cyl(s*3.6,-.7,-1.4,1.2,2,'aqua','z','ToyEngine',nc=1) for s in(-1,1)]; [b.box(-.04,.04,1,5.4,z-.04,z+.04,'dark','Wire',nc=1) for z in(-3,3)]
        P(b,-99.4,23,'R',lambda k:(k.box(-4,4,3,12,-.15,0,'navyp','WorldMap',nc=1),k.sign(0,11,-.16,7,1.2,'WHERE NEXT?',st='navyp',color='#ffd75e',d=.04),[k.ball(-3+1.5*i,5+(i*7%4),-.2,.5,('coral','petal_yellow','aqua','lime','petal_pink')[i],name='MapPin',nc=1) for i in range(5)]))
        for x in(-58,-34,-10,14): b.downlight(x,46,18,30,.9)
        for x in(40,62,84): b.downlight(x,20,18,30,.9)
        [b.downlight(x,43,13) for x in(36,60,86)]
    with b.group('Apron'):
        # walkway and stairs to the plane: its door is on the left side, near the front
        dx,dz=X(640)-13.4,Y(270)+5.2
        b.box(-46,-38,-.1,-.04,60.8,70,'aqua','Walkway',nc=1); b.box(-46,dx+2.6,-.1,-.045,70,76,'aqua','Walkway',nc=1); b.box(dx-3.4,dx+2.6,-.1,-.04,76,76.2,'aqua','Walkway',nc=1)
        with b.at(X(640)-13.4,-.1,Y(270)-5.4-13): airstairs(b,6.2)
        with b.group('StairButton'),b.at(X(640)-12.4,-.1,Y(270)-19): b.box(-.5,.5,0,3.4,-.4,.4,'aqua','Post'); b.box(-.7,.7,3.4,4.5,-.5,.5,'whiteboard','GateButton',use='board',ua=dict(Trip='DreamPlane',Stop=1,What='Dream Air',Do='Get on the plane'))
        b.spot(X(640)-21,X(640)-19,0,.4,Y(270)-24,Y(270)-22,'TripExit',tag='DreamExit',ua=dict(Trip='DreamPlane',Stop=1,Name='Dream Bay Airport')); npc(b,X(640)-22,Y(270)-18,'F','Pilot Layla','Pilot',['Clear skies today!','We fly over both cities.'],'#fafafa','#2c3e5c',y=-.1)
        hx,hz=X(R.PAD[0]),Y(R.PAD[2])
        with b.at(hx-18,-.1,hz-9,'L'): b.box(-.5,.5,0,3.4,-.4,.4,'coral','Post'); b.box(-.7,.7,3.4,4.5,-.5,.5,'whiteboard','GateButton',use='board',ua=dict(Trip='SkyTour',Stop=1,What='Sky Tour helicopter',Do='Get in')); b.box(2,2.4,0,8,-.2,.2,'dark','Post'); b.box(-3.6,8,5,9,-.3,-.2,'coral','TourBoard',nc=1); b.sign(2.2,7,-.31,11,3.4,'SKY TOUR\nOver the whole bay',st='coral',color='#ffffff',d=.05)
        b.spot(hx-21,hx-19,0,.4,hz-1,hz+1,'TripExit',tag='DreamExit',ua=dict(Trip='SkyTour',Stop=1,Name='Helipad')); npc(b,hx-19,hz+6,'L','Pilot Zain','Helicopter pilot',['Six seats, six great views.','Hold on to your hat!'],'#f0806a','#2f3237',y=-.1)
        for i,x in enumerate((X(700),X(712),X(724))):                                  # bag wagons
            with b.group('BagWagon'),b.at(x,-.1,Y(250)): b.box(-4,4,1.2,1.6,-2,2,'steel','Wagon'); [b.cyl(q*2.8,.7,z,1.4,.5,'tyre','z','WagonWheel',nc=1) for q in(-1,1) for z in(-1.8,1.8)]; [suitcase(b,-2.8+1.4*k,(-.8,.8)[k%2],('coral','teal','mustard','purple','navy')[(k+i)%5],1.6,1.7) for k in range(5)]
        for i in range(6):                                                              # lamps: on the wall of the building, or on a pole behind the wings
            x=X(440)+80*i; out=abs(x)>98; z=58.6 if out else 60.45
            if out: b.cyl(x,9,z,.5,18,'dark',name='ApronPole',nc=1)
            b.box(x-1.6,x+1.6,17.6,18.2,z-.2 if out else z+.02,z+2.4,'neon_white','ApronLamp',nc=1,light=[44,1.2],tag='DreamNight')
        b.box(dx+2.6,hx-16,-.1,-.045,Y(243),Y(246),'coral','Walkway',nc=1); b.box(hx-19,hx-16,-.1,-.04,Y(246),hz-4,'coral','Walkway',nc=1)      # the way to the helicopter
    with b.group('ParkingLines'):
        for i in range(10): P(b,X(345)+13*i,Y(168.4),'B',car_space); P(b,X(345)+13*i,Y(233.6),'F',car_space)
    with b.group('ControlTower'),b.at(X(790),0,24):
        H=56
        for l in(1,2):
            with b.at(0,(l-1)*H,-4.4): lift(b,l,2,'ControlTower',names=('G','T'),H=(H if l==1 else 13),wall='white')
        b.box(-6,6,-.1,0,-8,6.5,'paving','TowerPad') ; [b.box(s*4.6,s*5.2,0,H-1,-5,5,'aqua','TowerRib') for s in(-1,1)]
        with b.at(0,H,0):
            octafloor(b,16,-1.2,-.02,'white','TowerDeck'); b.room('Control room',-9,9,-14.5,-4.75,'carpet_navy'); b.room('Control room back',-9,9,4.4,14.5,'carpet_navy',rec=False)
            for i in range(8):
                with b.at(turn=45*i): w=2*15.4*math.tan(math.pi/8); b.box(-w/2,w/2,0,2.6,-15.6,-15.1,'white','TowerWall'); b.box(-w/2,w/2,2.6,11,-15.45,-15.25,'glass_ext','TowerGlass'); b.box(-w/2-.25,-w/2+.25,2.6,11,-15.7,-15,'aqua','TowerPost'); b.box(-w/2,w/2,11,12.6,-16.2,-14.6,'aqua','TowerTop')
            octafloor(b,17,12.6,13.8,'white','TowerRoof'); b.cyl(0,19,0,.5,11,'red',name='Mast',nc=1); b.ball(0,25,0,1.2,'neon_red',name='MastLight',nc=1,tag='DreamNight',light=[20,.8]); b.cyl(3,16,3,.4,4.4,'steel',name='RadarPost',nc=1); b.box(-1,7,17.4,19.4,2.8,3.2,'whiteboard','RadarDish',nc=1,use='radar')
            for t in(-45,0,45):
                with b.at(turn=t),b.at(0,0,-14.7,'B'): b.box(-3,3,0,2.6,-2.4,0,'char','TowerDesk'); b.box(-3.1,3.1,2.6,2.75,-2.6,0,'oakw','DeskTop'); b.box(-1.5,1.5,3.1,5,-1.2,-1,'black','Monitor',nc=1); b.box(-1.4,1.4,3.2,4.9,-1.25,-1.2,'screen','Radar',nc=1,use='screen',ua=dict(Kind='radar',Trip='DreamPlane')); b.box(-.2,.2,2.75,3.2,-1.1,-.9,'black','Stand',nc=1); P(b,0,-4,'B',lambda k:(k.box(-1,1,1.6,2,-1,1,'teal','Seat',seat=1),k.box(-1,1,2,4.4,.8,1.1,'teal','SeatBack',nc=1),k.cyl(0,.8,0,.4,1.6,'steel',name='ChairLeg',nc=1)))
            npc(b,-2.6,-5.6,'F','Tower Tom','Air controller',['Dream Air, you may land.','From here I see both cities.'],'#3a9a98'); P(b,11.6,0,'R',telescope,'The runway'); P(b,-11.6,0,'L',telescope,'Dream City'); [b.downlight(x,z,12.5) for x,z in((-6,-9),(6,-9),(0,10))]
