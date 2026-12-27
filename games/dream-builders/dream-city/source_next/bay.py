"""Dream Bay, the second city: roads, sea, beach, promenade, street things and people. World coordinates; the tower of the first city stands at 0,0."""
from bayprops import *
from vehicles import car,van,bus
import random, land, roads, roadside
from streets import Ground,walker,bulbs,cart,signal,X1,BAY,SEA,SLOPE
W0,E0,N0,S0=BAY
ROAD=[(X1,760,-110,-74),(480,504,-564,150),(760,784,-564,150),(504,760,-344,-320),(504,760,-564,-540),(504,760,126,150)]
LAY=[(528,552,-74,-69),(688,712,-115,-110),(784,789,-71,-49),(755,760,-211,-189),(475,480,-262,-238),(550,570,-320,-315),(629,651,-540,-535),(504,510,3,37),(579,601,150,155),(649,671,150,155)]   # parking bays at the kerb
WALK=[(X1,790,-116,-68),(474,510,-570,156),(754,790,-570,156),(510,754,-350,-314),(510,754,-570,-534),(510,754,120,156)]
# ground that belongs to a building: mall, stadium, karts, animals, hotel, water park, sky tower, car house, houses, beach houses, airport
OWN=[(510,754,-314,-116),(510,754,-534,-350),(330,474,-330,-150),(330,474,-62,150),(790,890,-330,-180),(790,890,-50,120),(516,604,-66,16),(660,752,-66,16),(516,588,20,120),(596,668,20,120),(677,749,20,120),(790,890,-536,-464),(790,890,-456,-384),(330,890,156,440)]
def ground(b):
    g=Ground(b); g.take(*OWN)
    with b.group('Roads'):
        for r in ROAD: g.put(r,'asphalt','Road',-.6)
        for r in LAY: g.put(r,'asphalt','CarPark',-.6)
    with b.group('Pavements'):
        for r in WALK: g.put(r,'paving','Pavement')
    with b.group('Squares'):
        g.put((E0-16,E0,N0,S0),'sandstone','Promenade'); g.put((790,890,-180,-50),'paving','PierSquare'); g.put((604,660,-68,20),'paving','CitySquare'); g.put((790,890,-360,-330),'paving','BeachPath'); g.put((474,480,-68,-62),'paving','Pavement')
    with b.group('Grass'): g.put((W0,E0,N0,S0),'grass','Grass')
    with b.group('RoadLines'):
        L=lambda *a:b.box(*a,'line','RoadLine',nc=1)
        busy=[(-126,-58),(-352,-312),(-572,-532),(118,158)]
        for x in(492,772):
            for i in range(47):
                z=-560+15*i
                if not any(z+8>u and z<v for u,v in busy): L(x-.25,x+.25,-.6,-.56,z,z+7)
        for zc in(-332,-552,138): [L(518+15*i,525+15*i,-.6,-.56,zc-.25,zc+.25) for i in range(16)]
        def zebra(ax,p,a0,a1):
            n=int((a1-a0)/3.4); u=(a1-a0-3.4*n+1.7)/2
            for i in range(n):
                q=a0+u+3.4*i
                if ax=='x': L(p-5,p+5,-.6,-.55,q,q+1.7)
                else: L(q,q+1.7,-.6,-.55,p-5,p+5)
        for x in(466,518,632,746): zebra('x',x,-110,-95); zebra('x',x,-89,-74)
        for x in(492,772):
            for z in(-124,-60,-306,-358,112): zebra('z',z,x-12,x+12)
        for z in(-332,-552,138): zebra('x',518,z-12,z+12); zebra('x',746,z-12,z+12)
        zebra('z',-224,760,784); zebra('z',34,760,784); zebra('z',-440,760,784); zebra('x',632,126,150)
    with b.group('Median'):
        for a,c in((X1,466),(518,626),(638,746)):
            a,c=max(a,X1),c-6 if c!=466 else 458
            b.box(a,c,-.6,0,-95,-89,'stone','Kerb'); b.box(a+(.5 if a>X1 else 0),c-.5,0,.08,-94.5,-89.5,'grass','MedianGrass',nc=1)
            n=int((c-a)/24); [P(b,a+12+24*i,-92,'F',palm2,15+i%2,.95) for i in range(n)]
def furniture_(b):
    with b.group('Lamps'):
        for i in range(12):
            z=-524+60*i
            if any(abs(z-v)<18 for v in(-92,-332,-552,138)): continue
            P(b,475.5,z,'R',streetlamp); P(b,508.5,z+30,'L',streetlamp) if not any(abs(z+30-v)<18 for v in(-92,-332,-552,138)) and abs(z+162)>8 else None; P(b,755.5,z,'R',streetlamp); P(b,788.5,z+30,'L',streetlamp) if not any(abs(z+30-v)<18 for v in(-92,-332,-552,138)) and abs(z+162)>8 else None
        for x in range(180,740,56):
            if abs(x-492)>24: P(b,x,-115,'B',streetlamp); P(b,x+28,-69,'F',streetlamp) if abs(x+28-492)>24 and x+28<745 else None
        for x in(552,612,672,732):
            for z in(-349,-569,121): P(b,x,z,'B',streetlamp)
        for i in range(16): P(b,893,-570+60*i,'R',streetlamp,12,2.6) if abs(-570+60*i+92)>16 else None
        for x in(812,868):
            for z in(-166,-62): P(b,x,z,'F' if z>-100 else 'B',streetlamp)
    with b.group('TrafficLights'):
        P(b,476,-113,'F',signal,0); P(b,508,-71,'B',signal,0); P(b,513,-112,'R',signal,1); P(b,471,-72,'L',signal,1)
        P(b,756,-113,'F',signal,0); P(b,788,-71,'B',signal,0); P(b,751,-72,'L',signal,1)
    with b.group('BusStops'): P(b,474.2,-34,'R',busstop,'ANIMAL PARK'); P(b,793.5,-150,'L',busstop,'PIER'); P(b,592,120.6,'B',busstop,'AIRPORT BUS')
    with b.group('Arch'):
        for s in(-1,1):
            b.box(346-3,346+3,-.3,30,-92+s*29-3,-92+s*29+3,'sandstone','ArchPost'); b.box(346-3.6,346+3.6,30,31.4,-92+s*29-3.6,-92+s*29+3.6,'stone','ArchCap'); b.ball(346,33.6,-92+s*29,4.4,'neon_teal',name='ArchLamp',nc=1,light=[34,1.1],tag='DreamNight')
            for i in range(4): b.box(346-3.2,346+3.2,4+6*i,5+6*i,-92+s*29-3.2,-92+s*29+3.2,'aqua','ArchBand',nc=1)
        b.box(344.6,347.4,22,29,-118,-66,'aqua','ArchBeam',nc=1); [P(b,346+s*1.4,-92,'L' if s<0 else 'R',lambda k:k.sign(0,25.5,0,44,5,'DREAM  BAY',st='aqua',color='#ffffff',d=.2)) for s in(-1,1)]
        for i in range(9): b.wedge(345,347,29,31+2.2*math.sin(math.pi*(i+.5)/9),-118+52*i/9,-118+52*(i+.5)/9,'whiteboard','B','Wave',nc=1); b.wedge(345,347,29,31+2.2*math.sin(math.pi*(i+.5)/9),-118+52*(i+.5)/9,-118+52*(i+1)/9,'whiteboard','F','Wave',nc=1)
    with b.group('SignPosts'):
        P(b,470,-119,'F',signpost,(('Bay Mall',90),('Kart Track',0),('Animal Park',180))); P(b,514,-119,'F',signpost,(('Dream City',-90),('Stadium',0),('Airport',180))); P(b,793,-64,'F',signpost,(('The Pier',90),('Water Park',180),('Hotel',0)))
        P(b,888,-112,'B',signpost,(('Lighthouse',180),('Marina',0),('The Pier',-90)))
    with b.group('BayTrees'):
        for i in range(17): z=-540+60*i; (P(b,898,z+30,'F',palm2,15+i%3,1) if abs(z+30+92)>24 and abs(z+30-20)>26 else None)
        for x,z in((350,-590),(396,-570),(440,-588),(352,-500),(404,-470),(452,-516),(344,-420),(392,-390),(450,-410),(424,-350),(350,-350),(520,-588),(580,-590),(650,-588),(720,-590),(800,-586),(850,-590),(800,-556),(862,-552)): P(b,x,z,'F',tree,15+x%4,1.1+.1*(z%3))
        for x,z,c in((362,-138,'petal_pink'),(440,-140,'petal_yellow'),(400,-124,'petal_blue')): P(b,x,z,'F',bush,1.6,c)
        for x,z in((612,-60),(652,-60),(612,12),(652,12),(800,-172),(880,-172),(800,-58),(880,-58),(800,-344),(850,-344)): P(b,x,z,'F',palm2,16,1.05)
        for x,z in((632,-62),(632,14)): P(b,x,z,'F',flowerbed,14,3,('petal_red','petal_yellow','petal_blue'),y=-.1)
def sea(b):
    x0,x1,z0,z1=SEA; a,c,h0,h1=SLOPE; t=3; ang=math.atan2(h0-h1,c-a); k=t/2/math.cos(ang)
    with b.group('Beach'):
        b.box(E0,a,-4,h0,-1200,900,'beach_sand','BeachSand')
        with b.at(a,0,-150,'R'): b.slope(-1050,1050,0,h0-k,-(c-a),h1-k,t,'beach_sand','BeachSlope')
        with b.at(c,0,0): b.box(-.5,SEA[1]+8-c,h1-3,h1,-1200,900,'sea_floor','SeaFloor')
    with b.group('Sea'):
        b.water(x0,x1,-16,-4,z0,z1)
        for r in((x1+6,3200,-2100,1800),(c,x1+6,-2100,z0-3),(c,x1+6,z1+3,1800)): b.box(r[0],r[1],-6,-4.05,r[2],r[3],'sea','FarSea')
        b.box(E0,c,-6,-4.05,-2100,-1200,'sea','FarSea'); b.box(E0,c,-6,-4.05,900,1800,'sea','FarSea')
        for i in range(12):
            z=z0+20+(z1-z0-40)*i/11; b.ball(x1-14,-3.6,z,3,'red' if i%2 else 'yellow',name='Buoy',nc=1); b.cyl(x1-14,-1.4,z,.5,2.6,'whiteboard',name='BuoyTop',nc=1)
        for s,z in((-1,z0+14),(1,z1-14)): [b.ball(1090+110*i,-3.6,z,3,'red' if i%2 else 'yellow',name='Buoy',nc=1) for i in range(6)]
    with b.group('SeaRocks'):
        r=random.Random(12)
        for q in land.ISLES:                                                      # the rocks themselves are real ground (Land.luau), here only what grows on them
            for i,(u,v) in enumerate(((0,0),(9,6),(-8,9),(4,-11))): k=q[2]/86; P(b,q[0]+u*k,q[1]+v*k,'F',palm2,13+i,1,y=float(land.isle(q,q[0]+u*k,q[1]+v*k))-.4)
def beach(b):
    G=-.5
    with b.group('BeachThings'):
        for i in range(13):
            z=-318+15*i
            if i in(6,): continue
            P(b,910,z,'R',sunset,('coral','aqua','mustard','petal_pink')[i%4],y=G)
        with b.group('Lifeguard'),b.at(921,G,-228,'R'):
            for x in(-2,2):
                for z in(-2,2): b.box(x-.2,x+.2,0,7.6,z-.2,z+.2,'whiteboard','TowerPost')
            b.box(-2.6,2.6,7.4,7.8,-2.6,2.6,'deck','TowerFloor'); b.truss(3.7,0,0,7.8); b.box(-2.6,2.6,7.8,9.6,2.4,2.6,'red','TowerSide'); b.box(-2.6,-2.4,7.8,9.6,-2.6,2.4,'red','TowerSide'); b.seat(-1,1,8.8,9.1,-.4,1.4,'whiteboard'); b.box(-1,1,7.8,8.8,-.2,1.2,'whiteboard','SeatBase'); b.box(-3,3,13,13.4,-3,3,'red','TowerRoof',nc=1); [b.box(x-.12,x+.12,7.8,13,z-.12,z+.12,'whiteboard','TowerPost',nc=1) for x in(-2.4,2.4) for z in(-2.4,2.4)]; b.box(-.9,.9,10,11.6,2.62,2.7,'whiteboard','Flag',nc=1)
        npc(b,926,-219,'R','Coach Sami','Lifeguard',['Stay between the red buoys.','The water is lovely today!','Wave if you need help.'],'#cf4a3d','#f4c542',y=G)
        with b.group('Volleyball'),b.at(918,G,-109-45):
            L=lambda x0,x1,z0,z1:b.box(x0,x1,0,.03,z0,z1,'blue','CourtLine',nc=1)
            for s in(-1,1): L(-9,9,s*18-.15,s*18+.15); L(s*9-.15,s*9+.15,-18,18); b.cyl(s*9.8,4.2,0,.4,8.4,'yellow',name='NetPost')
            b.box(-9.6,9.6,4.4,7.6,-.05,.05,'glass_rail','VolleyNet',nc=1); [b.box(-9.6,9.6,y-.1,y+.1,-.08,.08,'whiteboard','NetTape',nc=1) for y in(4.4,7.6)]
            b.ball(0,1.2,-9,2.2,'petal_yellow',name='BeachBall',use='football')
        P(b,921,-337,'L',hut,12,8,'COCO HUT','Coconut juice|Mango juice|Mango ice cream|Fruit cup','Coco Hut','teal',('Kiki','Juice maker',['Fresh coconut, straight from the palm!','Beach days are the best days.'],'#59c3cf'),y=G)
        with b.group('SandCastle'),b.at(923,G,-268):
            b.box(-3,3,0,1,-3,3,'sand_floor','Castle'); [b.cyl(x,1.6,z,1.6,3.2,'sand_floor',name='Castle') for x in(-2.6,2.6) for z in(-2.6,2.6)]; b.cyl(0,2.4,0,2.4,2.8,'sand_floor',name='Castle'); b.box(-.05,.05,3.8,5.6,-.05,.05,'oakw','Stick',nc=1); b.box(.05,1,4.8,5.5,-.03,.03,'coral','Flag',nc=1); b.cyl(4.4,.5,1,1,1,'blue',name='Bucket',nc=1)
        with b.group('BeachShowers'),b.at(907.5,G,-123.6,'R'):
            b.box(-5,5,0,.2,-3.4,.05,'deck','ShowerDeck')
            for x in(-3,0,3): b.box(x-.15,x+.15,0,8.4,-.3,0,'steel','ShowerPost',nc=1); b.box(x-.1,x+.1,8.1,8.3,-1.4,-.1,'steel','ShowerArm',nc=1); b.cyl(x,8,-1.4,1,.14,'steel',name='ShowerHead',nc=1,use='shower')
        with b.group('ChangingHuts'):
            for i,c in enumerate(('coral','aqua','petal_yellow','mint')):
                with b.at(908,G,30+9*i+44,'R'),b.group('BeachCabin'):
                    b.box(-3.4,3.4,0,.3,-5,1,'deck','CabinFloor'); [b.box(s*3.2-.2,s*3.2+.2,.3,8,-4.6,.8,c,'CabinWall') for s in(-1,1)]; b.box(-3,3,.3,8,.4,.8,c,'CabinWall'); b.gable(-3.4,3.4,-4.8,1,8,2.2,'whiteboard',c,.5,.3); P(b,0,.3,'F',lambda k:(k.box(-1.6,1.6,5.4,5.5,-.6,-.1,'oakw','Rail',nc=1,use='wardrobe'),[k.box(-1.3+.65*q,-1.1+.65*q,3,5.4,-.6,-.2,('blue','yellow','coral','mint','petal_pink')[q],'Clothes',nc=1) for q in range(5)]),y=.3)
        with b.group('SurfBoards'),b.at(908,G,-138,'R'):
            b.box(-6,6,2.4,2.6,-.3,.1,'oakw','Rack'); [b.box(x-.15,x+.15,0,3,-.3,.1,'oakw','RackPost',nc=1) for x in(-5.6,5.6)]
            for i,c in enumerate(('coral','aqua','petal_yellow','lime','petal_pink')): b.box(-4.6+2.2*i-.75,-4.6+2.2*i+.75,.2,8,-.7,-.4,c,'Board',nc=1,**(dict(use='take',ua=dict(Item='Surfboard')) if i==2 else {})); b.box(-4.6+2.2*i-.1,-4.6+2.2*i+.1,.4,7.8,-.75,-.7,'whiteboard','BoardLine',nc=1)
    with b.group('FloatPark'):
        for x,z,w,d in((1010,-252,24,24),(1040,-252,14,8),(1066,-252,26,26)):
            b.box(x-w/2,x+w/2,-4.6,-3,z-d/2,z+d/2,'yellow','Float'); b.box(x-w/2-.8,x+w/2+.8,-4.4,-2.8,z-d/2-.8,z-d/2+.4,'aqua','FloatEdge'); b.box(x-w/2-.8,x+w/2+.8,-4.4,-2.8,z+d/2-.4,z+d/2+.8,'aqua','FloatEdge')
        P(b,1010,-252,'F',trampoline,12,y=-3); P(b,1066,-252,'F',trampoline,13,y=-3)
        for x in(1010,1066): [b.box(x-2,x+2,-9-0,-4.2-1.3*i,-252+13+1.6*i,-252+14.6+1.6*i,'aqua','FloatStep') for i in range(3)]
def promenade(b):
    G=-.1
    with b.group('Promenade'):
        rail=[(-600,-352),(-300,-292),(-244,-222),(-196,-166),(-60,-22),(62,70),(112,440)]
        for u,v in rail: rail2(b,'z',905.6,u,v,G,3,'whiteboard',8)
        for z in(-580,-520,-460,-400,-300,-270,-210,-190,100,130,180,240,300,360,420): P(b,892.4,z+8,'R',parkbench,y=G); P(b,892.8,z+14,'F',bin,y=G) if z%60==20 or z%60==0 else None
        for z in(-356,-270,-150,-60): P(b,904.4,z,'R',lifebuoy,y=G)
        for z in(-480,-240,160,320): P(b,903,z,'R',telescope,'The sea',y=G)
        P(b,897,-196,'R',cart,'aqua','Coconut juice|Slush|Popcorn','Beach snacks','SEA SNACKS',y=G); npc(b,894.8,-196,'R','Tia','Snack seller',['Ice cold slush!','Try the coconut.'],'#59c3cf',y=G); P(b,897,132,'R',cart,'coral','Mango ice cream|Strawberry ice cream|Lemonade','Ice cream','ICE CREAM',y=G); npc(b,894.8,132,'R','Bobo','Ice cream seller',['One scoop or two?'],'#f0806a',y=G)
    with b.group('PierSquareThings'):
        P(b,848,-92,'F',fountain,24,9); [P(b,x,z,f,parkbench,y=G) for x,z,f in((830,-92,'L'),(866,-92,'R'),(848,-74,'B'),(848,-110,'F'))]
        for x,z in((820,-66),(876,-66)): P(b,x,z,'F',flowerbed,8,8,('petal_pink','petal_white','petal_blue'),y=G)
        with b.group('MapBoard'),b.at(806,G,-92,'L'): b.box(-3.6,-3.3,0,8,-.2,.2,'dark','Post'); b.box(3.3,3.6,0,8,-.2,.2,'dark','Post'); b.box(-3.3,3.3,2.6,8.2,-.2,.1,'oakw','Board'); b.box(-3.3,3.3,2.9,7.9,-.26,-.2,'petal_white','CityMap',nc=1,use='map',text='CITY MAP\nClick to travel',tc='#2c3e5c')
        npc(b,824,-122,'F','Zara','Tour guide',['Welcome to Dream Bay!','Take the train on the high rail, it goes back to Dream City.','The lighthouse has the best view.'],'#59c3cf','#fafafa',y=G); npc(b,838,-104,'R','Finn','Juggler',['Look, no hands! Well, two hands.'],'#f4c542','#8465b5','dance',y=G)
    with b.group('CitySquareThings'):
        P(b,632,-24,'F',fountain,18,7); [P(b,632+s*13,-24,'R' if s<0 else 'L',lambda k:P(k,0,0,'B',parkbench),y=G) for s in(-1,1)]
        with b.group('Letters'):                                                 # big letters to take a photo with
            for i,(t,c) in enumerate(zip('BAY',('coral','petal_yellow','aqua'))): b.sign(622+10*i,4.4,-46,8,8.6,t,st=c,color='#ffffff',d=1.6); b.box(617.9+10*i,626.1+10*i,G,.2,-48,-45.6,'stone','LetterFoot'); b.box(618+10*i,626+10*i,.1,8.7,-46,-45.2,c,'LetterBack')
        npc(b,642,-8,'L','Ravi','Photographer',['Stand by the letters and smile!'],'#33445e',y=G)
CARS=[(car,540,-73.0,'R',-.6,('saloon','paint_yellow','char','taxi')),(car,700,-111.0,'L',-.6,('suv','paint_silver','char')),(car,785.0,-60,'B',-.6,('hatch','paint_blue','char')),(car,759.0,-200,'F',-.6,('sports','paint_yellow','char')),(car,479.0,-250,'F',-.6,('pickup','paint_red','char')),(car,560,-319.0,'L',-.6,('hatch','paint_green','cognac')),(car,640,-539.0,'L',-.6,('suv','paint_black','cognac')),(bus,505.4,20,'B',-.6,('paint_blue','Bay Bus')),(car,590,151.0,'R',-.6,('saloon','paint_yellow','char','taxi')),(car,660,151.0,'R',-.6,('saloon','paint_yellow','char','taxi'))]
def cars(b):
    with b.group('Cars'):
        for f,x,z,w,y,a in CARS: P(b,x,z,w,f,*a,y=y)
def people(b):
    with b.group('Walkers'):
        W=lambda *a,**k:walker(b,*a,**k)
        W([(900,-580),(900,-120),(900,-300)],'Runner Lena',['The sea air keeps me fast!'],'#f0806a','#2f3237',role='Runner'); W([(901,-60),(901,430)],'Jad',['I walk to the end every day.'],'#3f7fc4'); W([(514,-66),(740,-66)],'Noor',['The sky tower is so high my ears popped!'],'#8465b5')
        W([(507,-300),(507,-140),(507,-300)],'Adam',['Did you see the football match?'],'#5aa469'); W([(753,-300),(753,-140)],'Lea',['The mall has an ice rink. Inside!'],'#ee9ab4','#3f7fc4'); W([(620,123),(740,123),(520,123)],'Captain Omar',['My plane leaves in a moment.'],'#fafafa','#2c3e5c',role='Pilot')
        W([(808,-120),(880,-120),(880,-64),(808,-64)],'Yasmin',['I love the smell of the sea.'],'#f4c542'); W([(787,-520),(787,-380)],'Hugo',['These beach houses are my dream.'],'#3a9a98'); W([(473,-300),(473,-130),(473,-300)],'Malik',['The karts are so loud!'],'#cf4a3d','#2f3237')
def details(b):
    r=random.Random(78); S=roadside
    with b.group('Kerbs'): S.kerbs(b,ROAD+LAY+[(X1-20,X1,-110,-74)],skip=[('x',X1-20,-110,-74)]+[('z',v,X1-20,X1) for v in(-110,-74)])
    with b.group('RoadDetail'):
        S.patches(b,ROAD,r); [S.manhole(b,x,z) for x,z in((487,-20),(497,60),(487,-180),(497,-260),(487,-420),(497,-500),(767,30),(777,-40),(767,-160),(777,-250),(767,-430),(777,-500),(350,-83),(410,-102),(560,-83),(650,-102),(560,-327),(690,-337),(560,-547),(690,-557),(560,133),(690,143))]
        for x in(480,504,760,784):
            for i in range(13): z=-540+55*i; (S.drain(b,x+(.55 if x in(480,760) else -.55),z,'x') if not any(abs(z-v)<20 for v in(-92,-332,-552,138)) and not any(l[0]-1<x<l[1]+1 and l[2]-2<z<l[3]+2 for l in LAY) else None)
        for z,s in((-344,1),(-320,-1),(-564,1),(-540,-1),(126,1),(150,-1)):
            for x in(536,612,700): S.drain(b,x,z+.55*s,'z')
        for x,z,w,ph in roads.STOPS:
            if x>330: S.stopline(b,x,z,w)
        for x,z,t in((497.4,-28,0),(486.6,-156,180),(777.4,-28,0),(766.6,-156,180),(434,-83,90),(550,-101.5,-90),(714,-83,90)): S.arrow(b,x,z,t)
    with b.group('Puddles'):
        for x0,x1,z0,z1 in ROAD:
            for i in range(max(3,int(((x1-x0)*(z1-z0))/1700))): S.puddle(b,r,r.uniform(x0+3,x1-3),r.uniform(z0+3,z1-3),-.6,r.uniform(3.5,8))
        for x0,x1,z0,z1,n in((790,890,-180,-50,10),(890,906,-590,430,14),(604,660,-68,20,4)):
            for i in range(n): S.puddle(b,r,r.uniform(x0+2,x1-2),r.uniform(z0+2,z1-2),-.1,r.uniform(2.6,5.5))
    with b.group('Kerbsides'):
        S.sides(b,[('x',478.7,-560,146,'R'),('x',505.3,-530,120,'L'),('x',758.7,-530,120,'R'),('x',785.3,-560,146,'L'),('z',-111.3,340,466,'B'),('z',-72.7,340,466,'F'),('z',-111.3,530,736,'B'),('z',-72.7,530,736,'F'),('z',-345.3,530,736,'B'),('z',-318.7,530,736,'F'),('z',-565.3,530,736,'B'),('z',-538.7,530,736,'F'),('z',124.7,530,736,'B'),('z',151.3,530,736,'F')],('DreamBay',),r,ROAD)
        for x,z,f,a in((372,-114,'B','drive'),(467,-520,'R','paws'),(796,-540,'L','splash')): P(b,x,z,f,S.poster,a,y=-.1)
def bay(b):
    b.start=(320,-70); ground(b); furniture_(b); sea(b); beach(b); promenade(b); cars(b); people(b); details(b)
