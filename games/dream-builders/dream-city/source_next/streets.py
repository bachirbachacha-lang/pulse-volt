"""Everything between the buildings: roads, Old Town square, the park, the fairground, the desert around the city. World coordinates, tower at 0,0."""
from common import *
from vehicles import car,van,bus,fireengine
from town import bucket
from nature import boulder,tuft
from props import lantern
import land, roads, roadside
X0,X1,Z0,Z1=-304,312,-592,304
BAY=(330,906,-600,440)                  # the land of the second city, see bay.py
SEA=(956,1760,-760,600)                 # real water in front of it
SLOPE=(930,1030,-.5,-12.6)              # the beach goes down here
ROAD=[(-138,-114,-486,106),(114,138,-486,106),(-114,114,82,106),(-114,114,-110,-74),(-114,114,-358,-334),(-114,114,-486,-470),(138,X1,-110,-74)]
LAY=[(-114,-108,-38,-2),(12,48,76,82)]   # parking bays at the kerb for the two buses
YARD=[(-240,-138,82,106),(-204,-144,-188,-116),(-144,-138,-164,-140),(-218,-138,-226,-214),(-230,-218,-278,-214),(-218,-138,-278,-266),(138,180,-226,-194),(138,162,-180,-124),(138,162,-316,-268)]   # car parks and drives
WALK=[(-144,-108,-492,112),(108,144,-492,112),(-108,108,76,112),(-108,108,-364,-328),(-108,108,-492,-464),(144,X1,-116,-68)]
OWN=[(-108,108,-74,76),(-104,104,112,304),(-240,-144,-56,56),(224.5,308,-48,48),(-108,108,-464,-364),(-108,108,-592,-492),(-244,-144,-448,-376),(144,244,-448,-376)]                      # these buildings bring their own ground
POND=(-256,-192,168,220)
class Ground:
    def __init__(s,b): s.b=b; s.done=[]
    def take(s,*r): s.done+=[tuple(q) for q in r]
    def put(s,r,st,name,top=-.1):
        for q in s.b.cut(list(r),[h for h in s.done if h[0]<r[1] and h[1]>r[0] and h[2]<r[3] and h[3]>r[2]]): s.b.box(q[0],q[1],top-1,top,q[2],q[3],st,name)
        s.done.append(tuple(r))
def ground(b):
    g=Ground(b); g.take(*OWN,(POND[0]-1,POND[1]+1,POND[2]-1,POND[3]+1))
    with b.group('Roads'):
        for r in ROAD: g.put(r,'asphalt','Road',-.6)
        for r in YARD+LAY: g.put(r,'asphalt','CarPark',-.6)
    with b.group('Pavements'):
        for r in WALK: g.put(r,'paving','Pavement')
    with b.group('Squares'):
        g.put((-60,60,-256,-110),'cobble','TownSquare'); g.put((-108,108,-328,-110),'paving','OldTownPaving')
        g.put((144,168,-48,48),'paving','Forecourt'); g.put((162,184,-184,-120),'paving','Forecourt'); g.put((162,176,-318,-266),'paving','Forecourt'); g.put((-214,-204,-188,-116),'paving','Forecourt'); g.put((-180,-144,-264,-228),'paving','Forecourt')
        g.put((-104.2,-104,112,304),'grass','Verge'); g.put((X0,-144,-113,-105),'sandstone','ParkPath')
        for r in((-132,-120,112,292),(-292,-132,140,148),(-292,-132,240,248),(-292,-284,148,240),(-206,-198,106,140)): g.put(r,'sandstone','ParkPath')
        g.put((-184,-134,152,236),'rubber_green','PlayGround'); g.put((-292,-236,252,298),'court','Court'); g.put((-222,-178,252,298),'paving','BandstandSquare')
        g.put((118,134,112,136),'cobble','FairPath'); g.put((118,300,136,150),'cobble','FairPath'); g.put((180,192,150,292),'cobble','FairPath'); g.put((192,300,196,204),'cobble','FairPath')
    with b.group('Grass'):
        for r in((X0,-108,112,Z1),(X0,-144,-160,112),(X0,-144,-376,-160),(X0,-108,Z0,-376),(108,X1,112,Z1),(-108,108,112,Z1),(144,X1,-160,112),(144,X1,-376,-160),(108,X1,Z0,-376)): g.put(r,'grass','Grass')
    with b.group('RoadLines'):
        L=lambda *a:b.box(*a,'line','RoadLine',nc=1)
        busy=[(-116,-68),(-364,-328),(76,112),(-492,-464),(-60,-46),(-190,-176),(-296,-284)]
        for x in(-126,126):
            for i in range(37): 
                z=-462+15*i
                if not any(z+8>u and z<v for u,v in busy): L(x-.25,x+.25,-.6,-.56,z,z+7)
        for zc in(94,-346,-478):
            for i in range(14):
                x=-103+15*i
                if abs(x+3.5)>9: L(x,x+7,-.6,-.56,zc-.25,zc+.25)
        def zebra(ax,p,a0,a1):
            n=int((a1-a0)/3.4); u=(a1-a0-3.4*n+1.7)/2
            for i in range(n):
                q=a0+u+3.4*i
                if ax=='x': L(p-5,p+5,-.6,-.55,q,q+1.7)
                else: L(q,q+1.7,-.6,-.55,p-5,p+5)
        zebra('x',0,-110,-95); zebra('x',0,-89,-74); zebra('x',0,82,106); zebra('x',0,-358,-334); zebra('x',0,-486,-470); zebra('x',152,-110,-95); zebra('x',152,-89,-74)
        for z in(-53,-183,-290): zebra('z',z,-138,-114); zebra('z',z,114,138)
        for x,z,n,f in((-196,82,6,'F'),(-196,106,0,'B'),(144,0,0,'F')):
            for i in range(n): P(b,x+12+11*i,z+20,'F',car_space,11,18,y=-.6)
        for i in range(6): P(b,-204,-182.5+11.8*i,'R',car_space,11.8,18,y=-.6)
        for i in range(5): P(b,162,-174.4+11*i,'L',car_space,11,19,y=-.6)
        for i in range(4): P(b,162,-308.6+11*i,'L',car_space,11,19,y=-.6)
    with b.group('Median'):
        for s in(-1,1): b.box(s*11,s*98,-.6,0,-95,-89,'stone','Kerb'); b.box(s*11.5,s*97.5,0,.08,-94.5,-89.5,'grass','MedianGrass',nc=1); [P(b,s*(18+18*i),-92,'F',palm,15+i%2,.9) for i in range(5)]; [P(b,s*(27+18*i),-92,'F',flowerbed,9,3,('petal_red','petal_yellow','petal_pink')) for i in range(4)]
        b.box(164,X1,-.6,0,-95,-89,'stone','Kerb'); b.box(164.5,X1,0,.08,-94.5,-89.5,'grass','MedianGrass',nc=1); [P(b,176+24*i,-92,'F',palm,15+i%2,.9) for i in range(6)]
def signal(b,phase):
    """traffic light. drivers see the -Z side, the arm hangs over their lane on the right"""
    with b.group('TrafficLight'):
        b.cyl(0,.4,0,1,.8,'dark',name='Foot',nc=1); b.cyl(0,7.5,0,.4,15,'dark',name='Pole',nc=1); b.box(0,9.5,14.4,14.7,-.15,.15,'dark','Arm',nc=1)
        for x,y in((8.6,13.2),(0,8)):
            b.box(x-.75,x+.75,y-1.9,y+1.9,-.45,.3,'dark','Head',nc=1)
            for i,(n,c) in enumerate((('Red','neon_red'),('Amber','neon_amber'),('Green','neon_green'))): b.cyl(x,y+1.15-1.15*i,-.5,.85,.12,c,'z','Signal'+n,nc=1,tag='DreamSignal',ua=dict(Phase=phase))
def furniture_(b):
    with b.group('Lamps'):
        for i in range(12):
            z=-452+50*i
            if any(abs(z-v)<14 for v in(-92,-346,94,-478)): continue
            P(b,-143,z,'R',streetlamp); P(b,-109,z+22,'L',streetlamp); P(b,109,z,'R',streetlamp); P(b,143,z+22,'L',streetlamp)
        for i in range(5): 
            x=-84+42*i
            if x==0: x=12
            P(b,x,77.5,'B',streetlamp); P(b,x,-329.5,'F',streetlamp); P(b,x+(21 if i<4 else 0),-465.5,'F',streetlamp); P(b,x+(0 if abs(x)>20 else 58),-111.5,'B',streetlamp)
        for x in(-228,-168): P(b,x,80.5,'B',streetlamp)
    with b.group('TrafficLights'):
        for zc,hw in((-92,18),(-346,12)):
            P(b,-140,zc-hw-3,'F',signal,0); P(b,-111,zc+hw+3,'B',signal,0); P(b,-106,zc-hw-2,'R',signal,1); P(b,111,zc-hw-3,'F',signal,0); P(b,140,zc+hw+3,'B',signal,0); P(b,106,zc+hw+2,'L',signal,1); (P(b,146,zc-hw-2,'R',signal,1) if zc==-92 else None)
    with b.group('BusStops'): P(b,-147.5,-66,'R',busstop,'CITY BUS'); P(b,147.5,62,'L',busstop,'CITY BUS'); P(b,-60,114.6,'F',busstop,'SCHOOL BUS'); P(b,-147.5,-360,'R',busstop,'CITY BUS')
    with b.group('StreetTrees'):
        for z in(-150,-172,-206,-240,-262,-284,-306): P(b,-104.4,z,'F',tree,13,.85); P(b,104.4,z,'F',tree,13,.85)
        for x,z in((-256,-90),(-226,-78),(-196,-92),(-168,-80),(-262,-64),(-286,-20),(-268,24),(-288,60),(-256,68),(-160,-97),(-240,-300),(-206,-318),(-170,-300),(-186,-344),(-228,-352),(-262,-330),(-284,-240),(-288,-180),(-286,-120),(-160,-352),(-262,-400),(-286,-440),(-264,-500),(-220,-530),(-176,-510),(-200,-476),(-150,-560),(-284,-560),(-124,-530),(-126,-570)): P(b,x,z,'F',tree,15+(x%5),1.15+.1*(z%3))
        for x,z in((232,-60),(286,-60),(180,-62),(238,-172),(286,-168),(160,70),(200,64),(248,72),(292,68),(244,-200),(284,-230),(250,-270),(296,-300),(236,-330),(180,-344),(280,-360),(262,-420),(296,-470),(200,-480),(240,-520),(166,-530),(290,-560),(210,-570),(126,-530),(130,-572)): P(b,x,z,'F',tree,15+(x%5),1.15+.1*(z%3))
        for z in(-40,-24,24,40): P(b,157,z,'F',palm,14,.85)
    with b.group('SignPosts'):
        P(b,-20,-114,'B',signpost,(('Dream Tower',0),('Skyline Offices',90),('Rose Hall',-90))); P(b,20,-114,'B',signpost,(('Old Town',0),('Fresh Basket',90),('Clinic',-90)))
        P(b,-111,73.4,'F',signpost,(('Sunset Park',0),('School',0),('Old Town',180))); P(b,111,73.4,'F',signpost,(('Sunny Fair',0),('School',0),('Rose Hall',180))); P(b,24,-330,'F',signpost,(('Palm Lane homes',0),('Fire Station',-90)))
    with b.group('Edge'):
        for r in((X0-2,X0,Z0-2,-119),(X0-2,X0,-99,Z1+2),(X1,X1+2,Z0-2,-116),(X1,X1+2,-68,Z1+2),(X0,X1,Z0-2,Z0),(X0,X1,Z1,Z1+2)): b.box(r[0],r[1],-1.1,9,r[2],r[3],'leaf','CityHedge')
        [P(b,x,Z0+9,'F',cypress,13) for x in(-280,-240,-196,-150,-116,116,150,190,230,270)]
        for i in range(20): z=Z0+22+45*i; (None if -126<z<-92 else P(b,X0+9,z,'F',cypress,14)); (None if -150<z<-60 else P(b,X1-9,z,'F',cypress,14))
def desert(b):
    with b.group('Desert'):
        for px,pz,pr,_ in land.PONDS: LID=(px-pr-2,px+pr+2,pz-pr-4,pz+pr+4); b.box(LID[0],LID[1],-3,-.3,LID[2],LID[3],'sand_floor','PondLid',tag='DreamGround',ua=dict(Ground='pond'))
        for r in(*b.cut([-1000,X0-2,-1200,900],[LID]),(X0-2,X1+2,-1200,Z0-2),(X0-2,X1+2,Z1+2,900),(X1+2,BAY[0],-1200,-116),(X1+2,BAY[0],-68,900),(BAY[0],BAY[1],-1200,BAY[2]),(BAY[0],BAY[1],BAY[3],900)): b.box(r[0],r[1],-3,-.3,r[2],r[3],'sand_floor','Sand')
        for x,z in((-340,-420),(-344,60),(-120,340),(200,-630),(420,-636),(520,476)): [P(b,x+a,z+c,'F',palm,15+a%4,1,y=float(land.height(x+a,z+c)[0])-.15) for a,c in((0,0),(14,9),(-10,12))]
        r=random.Random(31); n=0                                                                # dry grass and rocks at the edge of the desert, where the dunes are still low (the dunes themselves: land.py)
        while n<74:
            x,z=r.uniform(-420,900),r.uniform(-720,560); d=min(land.outside(land.CITY,x,z),land.outside(land.BAYR,x,z))
            if not 7<d<90 or 300<x<340 or x>880: continue
            h=float(land.height(x,z)[0])
            if h>2.4: continue
            n+=1; k=r.random()
            with b.at(x,h-.1,z,turn=r.uniform(0,360)): boulder(b,r.uniform(1.6,4.6),r.choice(('stone_dark','sandstone','stone')),0,n%5) if k<.42 else tuft(b,0,0,0,r.uniform(1.3,2.1),('#a59a5c','#b8a868','#8f8f55'))
        for r in((-1002,-1000,-1200,900),(SEA[1]+2,SEA[1]+4,SEA[2]-4,SEA[3]+4),(-1000,1030,-1202,-1200),(-1000,1030,900,902),(1030,1032,-1202,SEA[2]-2),(1030,1032,SEA[3]+2,902),(1030,SEA[1]+4,SEA[2]-4,SEA[2]-2),(1030,SEA[1]+4,SEA[3]+2,SEA[3]+4)): b.box(r[0],r[1],-16,170,r[2],r[3],'white','FarWall',tr=1)
def stall(b,c,goods,sign,n='Market'):
    """market stall. origin the middle, front -Z"""
    with b.group('MarketStall'):
        b.box(-4,4,0,2.6,-1.4,1.2,'oakw','Table'); [b.box(x-.15,x+.15,0,8.4 if z<0 else 9.6,z-.15,z+.15,'oakw','Post',nc=1) for x in(-4,4) for z in(-2.2,1.4)]
        for i in range(8): b.slope(-4.4+1.1*i,-3.3+1.1*i,-3,8.2,2,9.8,.14,(c,'whiteboard')[i%2],'Canopy',nc=1)
        b.sign(0,7.5,-2.4,6,1.1,sign,st=c,color='#ffffff',d=.12)
        for i,(k,it) in enumerate(goods): crate(b,-2.6+2.6*i,-.1,k,5,2.6,it,2.2)
def cart(b,c,items,what,text):
    with b.group('FoodCart'):
        b.box(-2.6,2.6,1.4,4,-1.3,1.3,c,'Cart'); b.box(-2.8,2.8,4,4.15,-1.5,1.5,'whiteboard','CartTop'); [b.cyl(s*1.9,1.1,z,2.2,.25,'dark','z','CartWheel',nc=1) for s in(-1,1) for z in(-1.45,1.45)]
        b.cyl(0,7,0,.2,6,'steel',name='Pole',nc=1); [b.cyl(0,9.6+.5*i,0,7-2.3*i,.5,(c,'whiteboard',c)[i],name='Umbrella',nc=1) for i in range(3)]; b.sign(0,2.7,-1.3,4.4,1.3,text,st='whiteboard',color='#c0392b',d=.06); b.box(-.8,.8,4.15,5,-.9,-.5,'dark','CartMenu',nc=1,use='order',ua=dict(Items=items,What=what)); [food(b,-1.9+1.2*i,4.15,.5,i) for i in range(4)]
def walker(b,pts,name,lines,shirt,pants='#2f3237',role='Neighbour'):
    b.spot(pts[0][0]-.5,pts[0][0]+.5,-.1,0,pts[0][1]-.5,pts[0][1]+.5,'PersonSpot',use='npc',ua=dict(Name=name,Role=role,Lines='|'.join(lines),Shirt=shirt,Pants=pants,Pose='walk',Path='|'.join(f'{x},{z}' for x,z in pts)))
def bulbs(b,p,q,n=9,sag=2.4,lit=4):
    """string of lamps between two points"""
    pt=lambda t:[p[i]+(q[i]-p[i])*t-(sag*4*t*(1-t) if i==1 else 0) for i in range(3)]
    for i in range(n):
        t=(i+.5)/n; c=pt(t); b.ball(*c,.55,'neon',name='FairyLight',nc=1,tag='DreamNight',**(dict(light=[20,.7]) if i%lit==lit//2 else {}))
def square(b):
    with b.group('OldTownSquare'):
        P(b,0,-182,'F',fountain,22,8)
        with b.group('Gate'): [b.box(s*17,s*21,-.1,15,-114,-110.6,'brick_sand','GatePost') for s in(-1,1)]; [b.box(s*16.6,s*21.4,15,15.8,-114.4,-110.2,'stone','GateCap') for s in(-1,1)]; b.box(-17,17,12,15,-113.4,-111.2,'brick_sand','GateBeam'); [b.ball(s*19,17,-112.3,2.2,'neon_white',name='GateLamp',nc=1,light=[22,.9],tag='DreamNight') for s in(-1,1)]; P(b,0,-111.2,'B',lambda k:k.sign(0,13.5,0,20,2.4,'OLD TOWN',st='roof_brown',color='#ffe3b5',d=.2)); b.sign(0,13.5,-113.4,20,2.4,'OLD TOWN',st='roof_brown',color='#ffe3b5',d=.2)
        for x,z in((-34,-142),(34,-142),(-34,-222),(34,-222)):
            with b.group('RingBench'),b.at(x,-.1,z):
                b.cyl(0,.8,0,7,1.6,'stone',name='Bed'); b.cyl(0,1.65,0,6.2,.12,'soil',name='Soil',nc=1); [P(b,1.9*math.cos(a),1.9*math.sin(a),'F',bush,.6,('petal_red','petal_yellow','petal_pink')[a%3],y=1.6) for a in range(3)]
                for i in range(8):
                    with b.at(turn=45*i): b.seat(-1.5,1.5,1.5,1.7,-5.1,-3.6,'oakw','Seat'); b.box(-1.4,1.4,-.0,1.5,-4.6,-4.1,'stone','BenchLeg')
            P(b,x,z,'F',tree,16,1.25,y=1.5)
        P(b,-16,-146,'L',stall,'red',(('red','Apple'),('orange','Orange'),('petal_yellow','Banana')),'FRUIT'); P(b,16,-146,'R',stall,'teal',(('petal_pink','Rose'),('petal_yellow','Sunflower'),('petal_white','Daisy')),'FLOWERS'); P(b,-16,-216,'L',stall,'orange',(('choc','Chocolate'),('bread','Cookie'),('pink','Candy')),'SWEETS'); P(b,16,-216,'R',stall,'purple',(('teal','Bracelet'),('gold','Toy star'),('cork','Wooden toy')),'GIFTS')
        for x,z in((-51,-190),(-51,-202),(51,-216),(51,-228)): P(b,x,z,'F',ctable,3,'cognac','oakw',y=-.1); P(b,x,z,'F',lambda k:k.cyl(0,9,0,8,.3,('linen','mustard','red','red','pink','mint')[int(-z)%6],name='Parasol',nc=1)); b.cyl(x,6,z,.2,6.2,'oakw',name='ParasolPole',nc=1)
        with b.group('Lights'):
            for x in(-42,42):
                for z in(-126,-166,-206,-246): b.cyl(x,7.9,z,.45,16,'dark',name='LightPost',nc=1); b.cyl(x,.3,z,1.1,.8,'dark',name='LightFoot',nc=1)
            for z in(-126,-166,-206,-246): bulbs(b,(-42,15.6,z),(42,15.6,z),12,3)
            for x in(-42,42): [bulbs(b,(x,15.6,z),(x,15.6,z-40),6,1.8,6) for z in(-126,-166,-206)]
        with b.group('MapBoard'),b.at(10,-.1,-122): b.box(-3.6,-3.3,0,8,-.2,.2,'dark','Post'); b.box(3.3,3.6,0,8,-.2,.2,'dark','Post'); b.box(-3.3,3.3,2.6,8.2,-.2,.1,'oakw','Board'); b.box(-3.3,3.3,2.9,7.9,-.26,-.2,'petal_white','CityMap',nc=1,use='map',text='CITY MAP\nClick to travel',tc='#2c3e5c')
        P(b,-24,-250,'F',cart,'red','Popcorn|Candy|Lemonade','Cinema snacks','POPCORN',y=-.1); [P(b,x,-251,'F',bin,y=-.1) for x in(-12,12)]
        npc(b,-13.6,-146,'L','Umm Khalid','Fruit seller',['Sweet oranges, fresh today!','Take one, neighbour.'],'#8c3f36','#8c3f36',y=-.1); npc(b,13.6,-146,'R','Jude','Flower seller',['Flowers make every day better.'],'#5aa469',y=-.1); npc(b,-13.6,-216,'L','Baker Ben','Sweet seller',['Warm cookies, straight from the oven!'],'#ee8a3c',y=-.1); npc(b,13.6,-216,'R','Salma','Gift maker',['I made all of these by hand.'],'#8465b5',y=-.1); npc(b,7,-168,'F','Hani','Street musician',['This square has the best echo in the city.','Clap along!'],'#3f7fc4','#2f3237','dance',y=-.1)
        for s in(-1,1): 
            for z in(-146,-211): P(b,s*102.6,z+(1 if s<0 else 0),'F',lambda k:(k.box(-1,1,0,2.4,-1,1,'green','WheelieBin'),k.box(-1.1,1.1,2.4,2.7,-1.1,1.1,'dark','BinLid',nc=1)),y=-.1)
def duck(b,x,z,a=0):
    with b.group('Duck'),b.at(x,0,z,turn=a): b.ball(0,.25,0,1.3,'yellow',name='DuckBody',nc=1,use='duck'); b.ball(0,1,-.55,.8,'yellow',name='DuckHead',nc=1); b.box(-.18,.18,.85,1,-1.2,-.85,'orange','DuckBill',nc=1); b.box(-.35,.35,.4,.55,.5,1,'yellow','DuckTail',nc=1); [b.ball(s*.22,1.15,-.85,.14,'dark',name='DuckEye',nc=1) for s in(-1,1)]
def park(b):
    with b.group('SunsetPark'):
        G=-.1
        with b.group('ParkGate'): [b.box(-126+s*8,-126+s*11,G,13,113,116,'sandstone','GatePost') for s in(-1,1)]; b.box(-137.4,-114.6,13,14,112.6,116.4,'sandstone','GateTop'); b.sign(-126,11.2,113.6,14,2.4,'SUNSET PARK',st='green',color='#ffffff',d=.3); [b.ball(-126+s*9.5,15.2,114.5,2,'neon_white',name='GateLamp',nc=1,light=[22,.9],tag='DreamNight') for s in(-1,1)]
        with b.group('Pond'):
            x0,x1,z0,z1=POND; b.box(x0-1,x1+1,-9,-8,z0-1,z1+1,'sand_floor','PondFloor')
            for a in((x0-1,x1+1,z0-1,z0),(x0-1,x1+1,z1,z1+1),(x0-1,x0,z0,z1),(x1,x1+1,z0,z1)): b.box(a[0],a[1],-8,.15,a[2],a[3],'stone','PondWall')
            b.water(x0,x1,-8,0,z0,z1); r=random.Random(7)
            for i in range(26):
                t=i/26*232; px,pz=(x0+t,z0-1.2) if t<64 else ((x1+1.2,z0+t-64) if t<116 else ((x1-(t-116),z1+1.2) if t<180 else (x0-1.2,z1-(t-180))))
                if abs(px+224)>6: b.ball(px,.1,pz,1.6+1.5*r.random(),('stone_dark','stone','concrete')[i%3],name='Rock',nc=1)
            for x,z in((-248,176),(-238,212),(-204,176),(-200,208),(-212,200)): b.cyl(x,.08,z,3,.1,'leaf2',name='LilyPad',nc=1); b.ball(x+.4,.4,z,.8,'petal_pink',name='LilyFlower',nc=1)
            for x,z,a in((-240,190,30),(-236,196,80),(-206,188,-60),(-212,212,140),(-248,204,200)): duck(b,x,z,a)
            with b.at((x0+x1)/2-22,0,z1): poolsteps(b,8)
            with b.at((x0+x1)/2+22,0,z0,'B'): poolsteps(b,8)
        with b.group('Bridge'):
            n=14; zz=[162+64*i/n for i in range(n+1)]; hh=[G+.1+4*math.sin(math.pi*i/n) for i in range(n+1)]
            for i in range(n):
                b.slope(-228,-220,zz[i]-.12,hh[i]-.3,zz[i+1]+.12,hh[i+1]-.3,.6,'oakw','BridgeDeck')
                for s in(-1,1): b.slope(-224+s*3.9-.15,-224+s*3.9+.15,zz[i],hh[i]+3.1,zz[i+1],hh[i+1]+3.1,.3,'walnut','BridgeRail',nc=1); b.box(-224+s*3.9-.15,-224+s*3.9+.15,hh[i]-.4,hh[i]+3.1,zz[i]-.15,zz[i]+.15,'walnut','BridgePost',nc=1)
        with b.group('Playground'):
            K=dict(y=G); P(b,-160,166,'F',swings,4,**K); P(b,-160,198,'F',climb,**K); P(b,-174,220,'F',roundabout,9,**K); P(b,-144,222,'R',seesaw,**K); P(b,-174,184,'F',slide,6,'yellow',**K); P(b,-146,180,'F',sandpit,12,10,**K); P(b,-160,224,'F',trampoline,9,**K)
        with b.group('BasketballCourt'):
            P(b,-290.4,275,'R',hoop,9.4,False,y=G); P(b,-237.6,275,'L',hoop,9.4,False,y=G); L=lambda *a:b.box(a[0],a[1],G,G+.03,a[2],a[3],'line','CourtLine',nc=1)
            L(-288,-240,256,256.3); L(-288,-240,293.7,294); L(-288,-287.7,256,294); L(-240.3,-240,256,294); L(-264.15,-263.85,256,294); [L(-264+s*24-(16 if s>0 else 0),-264+s*24+(16 if s<0 else 0),z,z+.3) for s in(-1,1) for z in(268,281.7)]; [L(-264+s*8-.15,-264+s*8+.15,268,282) for s in(-1,1)]
            P(b,-264,300.4,'F',ballrack,y=G); [P(b,x,250.2,'B',parkbench,y=G) for x in(-276,-252)]
        with b.group('Bandstand'),b.at(-200,G,276):
            b.cyl(0,.8,0,22,1.6,'oakw',name='StageFloor'); b.box(-4,4,0,.8,-13,-10,'stone','StageStep')
            for i in range(8): a=math.pi/8+i*math.pi/4; b.cyl(9.6*math.sin(a),6.6,9.6*math.cos(a),.5,10,'whiteboard',name='Column',nc=1)
            for i in range(5): b.cyl(0,11.9+1.3*i,0,23-4.6*i,1.3,('teal','whiteboard')[i%2],name='BandstandRoof',nc=1)
            b.ball(0,18.8,0,1.2,'gold',name='Finial',nc=1); P(b,0,5.4,'F',drums,y=1.6); P(b,-5,1,'F',xylophone,8,y=1.6); P(b,6,3.4,'F',lambda k:(k.box(-1.4,1.4,0,3,-1,0,'dark','Speaker'),k.cyl(0,2,-1.02,1.5,.1,'steel','z','SpeakerCone',nc=1),k.box(-.5,.5,3,3.5,-.8,-.2,'neon_blue','MusicButton',nc=1,use='music')),y=1.6); b.ball(0,11,0,1,'neon_white',name='StreetLight',nc=1,light=[26,1],tag='DreamNight')
        with b.group('Picnic'):
            for x,z in((-164,262),(-150,274),(-166,288)):
                with b.group('PicnicTable'),b.at(x,G,z): b.box(-3,3,2.6,2.85,-1.3,1.3,'oakw','Table'); [b.box(q*2.4-.15,q*2.4+.15,0,2.6,-1,1,'oakw','Leg',nc=1) for q in(-1,1)]; [b.seat(q*1.4-1.3,q*1.4+1.3,1.35,1.55,s*2.4-.6,s*2.4+.6,'oakw') for s in(-1,1) for q in(-1,1)]; [b.box(q*2.4-.15,q*2.4+.15,0,1.35,-2.8,2.8,'oakw','Leg',nc=1) for q in(-1,1)]; food(b,-1,2.85,0,2); food(b,1,2.85,.2,4)
            P(b,-146,292,'F',bbq,y=G)
        P(b,-140,134,'F',cart,'pink','Mango ice cream|Strawberry ice cream|Water','Ice cream','ICE CREAM',y=G); npc(b,-140,136.4,'F','Lulwa','Ice cream seller',['Two scoops or three?','The ducks love this park.'],'#ee9ab4',y=G)
        for x,z,f in((-250,150.6,'B'),(-214,150.6,'B'),(-196,150.6,'B'),(-250,237.6,'F'),(-208,237.6,'F'),(-281.4,176,'R'),(-281.4,212,'R'),(-118,170,'L'),(-118,220,'L')): P(b,x,z,f,parkbench,y=G)
        for x,z,f in((-262,151,'B'),(-186,151,'B'),(-262,237,'F'),(-190,237,'F'),(-282.6,194,'R'),(-133.4,200,'L'),(-133.4,256,'L'),(-118.6,140,'R')): P(b,x,z,f,streetlamp,11,1.6,y=G)
        for x,z in((-298,126),(-276,124),(-252,130),(-226,122),(-180,126),(-160,122),(-296,160),(-270,156),(-272,182),(-268,206),(-270,230),(-296,220),(-186,160),(-188,196),(-186,228),(-230,268),(-228,292),(-112,150),(-112,190),(-112,236),(-114,276),(-140,250),(-176,300)): P(b,x,z,'F',tree,15+x%4,1.1+.12*(z%3),y=G)
        for x,z in((-286,136),(-240,136),(-170,136),(-142,150)): P(b,x,z,'F',flowerbed,10,3,('petal_red','petal_yellow','petal_blue','petal_pink'),y=G)
        npc(b,-270,262,'R','Zain','Player',['Shoot! Nothing but net.'],'#ee8a3c','#2f3237','cheer',y=G)
def ferris(b,R=30,y=36,n=10):
    """big wheel; the scripts turn Rim and carry the cabins round"""
    with b.group('BigWheel'):
        b.spot(-.2,.2,y-.2,y+.2,-.2,.2,'WheelCentre',use='wheel',ua=dict(Radius=R,Period=90))
        for s in(-1,1):
            for q in(-1,1): 
                L=math.hypot(15,y); a=math.atan2(q*15,y); b.add([q*7.5,y/2,s*5.4],[1.3,L,1.3],'whiteboard','Block',[[math.cos(a),math.sin(-a),0],[math.sin(a),math.cos(a),0],[0,0,1]],'WheelLeg')
            b.box(-17,17,-.1,.9,s*5.4-1.4,s*5.4+1.4,'stone','WheelBase')
        b.cyl(0,y,0,3.4,12.4,'gold','z','Axle',nc=1)
        with b.group('Rim'):
            m=20
            for s in(-1,1):
                for i in range(m): a=2*math.pi*(i+.5)/m; w=2*R*math.tan(math.pi/m)+.5; b.add([R*math.cos(a),y+R*math.sin(a),s*3.2],[.8,w,.8],('red','whiteboard')[i%2],'Block',[[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]],'RimPart',nc=1)
                for i in range(n): a=2*math.pi*i/n; b.add([R/2*math.cos(a),y+R/2*math.sin(a),s*3.2],[R,.45,.45],'whiteboard','Block',[[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]],'Spoke',nc=1)
            for i in range(n): a=2*math.pi*i/n; b.cyl(R*math.cos(a),y+R*math.sin(a),0,.5,7,'gold','z','RimBar',nc=1); b.ball(R*math.cos(a+math.pi/n),y+R*math.sin(a+math.pi/n),-3.7,1,('neon_amber','neon_pink','neon_blue')[i%3],name='RimLamp',nc=1,tag='DreamNight',**(dict(light=[16,.7]) if i%2 else {}))
        for i in range(n):
            a=2*math.pi*i/n-math.pi/2; c=('red','orange','yellow','green','teal','blue','purple','pink','mint','orange')[i%10]
            with b.group('Cabin'),b.at(R*math.cos(a),y+R*math.sin(a),0):
                b.box(-2.6,2.6,-4.6,-4.3,-2.2,2.2,c,'CabinFloor',nc=1); b.box(-2.6,2.6,-4.3,-2.4,2,2.2,c,'CabinSide',nc=1); b.box(-2.6,2.6,-4.3,-2.4,-2.2,-2,c,'CabinSide',nc=1); b.cyl(0,-.2,0,5.8,.5,c,name='CabinRoof',nc=1); [b.box(q*2.45-.12,q*2.45+.12,-4.3,-.4,-.12,.12,'whiteboard','CabinPost',nc=1) for q in(-1,1)]; b.box(-.12,.12,-.4,0,-.12,.12,'gold','Hanger',nc=1)
                for q in(-1,1): b.seat(q*1.1-.95,q*1.1+.95,-3.4,-3.1,.5,1.9,'cream','CabinSeat',nc=1)
        b.box(-4.6,4.6,-.1,.55,-9,-2.4,'stone','Platform'); b.box(-6.5,-5.9,-.1,4,-7,-6.4,'dark','WheelPost'); b.box(-7,-5.4,4,5.4,-7.2,-6.2,'neon_green','WheelButton',nc=1,use='ride',text='RIDE',tc='#1d3b24')
def horse(b,c,m):
    b.box(-.7,.7,0,1.5,-1.7,1.7,c,'HorseBody',nc=1); b.slope(-.4,.4,-2.6,2.7,-1.2,.8,1.1,c,'HorseNeck',nc=1); b.box(-.42,.42,2.1,3,-3.6,-2,c,'HorseHead',nc=1); b.slope(-.15,.15,-2.1,3.2,-.9,1.5,.5,m,'HorseMane',nc=1); b.slope(-.2,.2,1.6,1.2,2.5,-.2,.4,m,'HorseTail',nc=1); [b.box(s*.45-.2,s*.45+.2,-1.5,0,z-.25,z+.25,c,'HorseLeg',nc=1) for s in(-1,1) for z in(-1.3,1.3)]; b.seat(-.65,.65,1.5,1.75,-.7,.8,'red','HorseSaddle',nc=1); b.cyl(0,3.6,-.9,.18,11,'gold',name='HorsePole',nc=1)
def carousel(b):
    with b.group('Carousel'):
        b.cyl(0,.2,0,30,.6,'stone',name='CarouselBase'); b.spot(-.2,.2,1,1.4,-.2,.2,'CarouselCentre',use='carousel',ua=dict(Period=26))
        with b.group('Turn'):
            b.cyl(0,.65,0,28,.3,'oak',name='CarouselFloor'); b.cyl(0,6.6,0,5,11.6,'petal_white',name='CarouselCore',nc=1)
            for i in range(8):
                with b.at(turn=45*i): b.box(-.9,.9,2,10,-2.62,-2.5,('mirror','gold')[i%2],'CorePanel',nc=1); b.box(-5.75,5.75,12,13.6,-14,-13.7,('red','petal_white')[i%2],'CarouselTrim',nc=1); b.ball(0,12.8,-14.1,.8,'neon_amber',name='CarouselLamp',nc=1,tag='DreamNight',**(dict(light=[14,.7]) if i%2 else {}))
            for i in range(5): b.cyl(0,13.9+1.1*i,0,28-5.6*i,1.1,('red','petal_white')[i%2],name='CarouselRoof',nc=1)
            b.ball(0,20,0,1.8,'gold',name='CarouselTop',nc=1)
            for i in range(10):
                q=11 if i%2 else 7.6
                with b.group('Horse'),b.at(turn=36*i):
                    with b.at(q,2.7+.5*(i%3),0): horse(b,('petal_white','brown','petal_white','choc','bread')[i%5],('gold','black','petal_pink','cream','whiteboard')[i%5])
        b.box(-3,3,-.1,.3,-17,-14.8,'stone','CarouselStep')
def fairtrain(b,RX,RZ):
    with b.group('FairTrain'):
        b.spot(-.2,.2,0,.4,-.2,.2,'TrainCentre',use='train',ua=dict(RX=RX,RZ=RZ,Period=44)); n=56; pt=lambda r,t:(r[0]*math.sin(t),-r[1]*math.cos(t))
        for i in range(n):
            t=2*math.pi*i/n; u=2*math.pi*(i+1)/n
            for k in(-1.1,1.1):
                a=pt((RX+k,RZ+k),t); c=pt((RX+k,RZ+k),u); L=math.hypot(c[0]-a[0],c[1]-a[1]); g=math.degrees(math.atan2(c[0]-a[0],c[1]-a[1]))
                with b.at((a[0]+c[0])/2,0,(a[1]+c[1])/2,turn=g): b.box(-.12,.12,-.1,.12,-L/2-.03,L/2+.03,'steel','TrackRail',nc=1)
            x,z=pt((RX,RZ),t); 
            if i%2==0:
                with b.at(x,0,z,turn=math.degrees(math.atan2(RX*math.cos(t),RZ*math.sin(t)))): b.box(-1.7,1.7,-.1,.02,-.35,.35,'walnut','Sleeper',nc=1)
        for i,c in enumerate(('red','yellow','blue','green')):                    # parked at the station; the scripts drive it round
            with b.group('TrainCar'),b.at(-6.4*i,0,-RZ,'R'):
                b.box(-1.6,1.6,.5,1.1,-2.7,2.7,'dark','TrainCarBase',nc=1); [b.cyl(s*1.2,.55,z,.95,.3,'dark','x','TrainWheel',nc=1) for s in(-1,1) for z in(-1.7,1.7)]
                if i==0: b.box(-1.5,1.5,1.1,5,.6,2.6,c,'Cab',nc=1); b.cyl(0,2.3,-1,2.3,3.3,c,'z','Boiler',nc=1); b.cyl(0,4.2,-1.9,.8,1.8,'gold',name='Chimney',nc=1); b.box(-1.8,1.8,5,5.3,.2,3,'gold','CabRoof',nc=1); b.ball(0,2.3,-2.75,.8,'neon_white',name='TrainLamp',nc=1)
                else: b.box(-1.6,1.6,1.1,2.9,2.5,2.7,c,'CarEnd',nc=1); b.box(-1.6,1.6,1.1,2.9,-2.7,-2.5,c,'CarEnd',nc=1); [b.box(s*1.45,s*1.6,1.1,2.5,-2.5,2.5,c,'CarSide',nc=1) for s in(-1,1)]; [b.seat(-1.3,1.3,1.5,1.75,z-.7,z+.7,'cream','TrainSeat',nc=1) for z in(-1.1,1.3)]
def campgate(b):
    """the way to the desert camp: a gate in the west hedge, and lamps along the track"""
    with b.group('CampGate'),b.at(X0-1,-.1,-109,'R'):
        for s in(-1,1): b.box(s*7.2,s*10.2,0,11.4,-1.5,1.5,'plaster_sand','GateTower'); b.box(s*7.0,s*10.4,0,.9,-1.7,1.7,'sandstone','GateFoot',nc=1); b.box(s*6.9,s*10.5,11.4,12.0,-1.8,1.8,'sandstone','GateCap',nc=1); [b.box(s*(7.1+1.2*i),s*(7.8+1.2*i),12.0,12.8,-1.6,1.6,'plaster_sand','GateTooth',nc=1) for i in range(3)]; [b.box(s*8.7-.35,s*8.7+.35,5+2*j,6+2*j,f*1.5-.04,f*1.5+.04,'dark','GateHole',nc=1) for j in range(2) for f in(-1,1)]; [P(b,s*8.7,f*1.5,'F' if f<0 else 'B',lantern,2.6,'brass',12) for f in(-1,1)]
        b.rod((-7.6,10.6,0),(7.6,10.6,0),.7,'trunk','GateBeam',nc=1); b.rod((-7.6,9.4,0),(7.6,9.4,0),.4,'trunk','GateBeam',nc=1); [b.box(x-.1,x+.1,9.4,10.6,-.1,.1,'rope','GateRope',nc=1) for x in(-4.6,4.6)]
        for f in(-1,1): P(b,0,.0,'F' if f<0 else 'B',lambda k:k.sign(0,8.1,-.2,9,1.7,'DESERT CAMP',st='oakw',color='#4a2f1a',d=.2))
        [b.rod((x,9.4,0),(x,8.9,0),.08,'rope','GateRope',nc=1) for x in(-4,4)]
    with b.group('TrackLamps'):
        x0,z0,x1,z1,w=land.TRACKS[0]
        for i in range(1,8):
            t=i/8; x,z=x0+(x1-x0)*t,z0+(z1-z0)*t+(7 if i%2 else -7); h=float(land.height(x,z)[0])
            with b.at(x,h,z,'F' if i%2 else 'B'): b.rod((0,-.6,0),(0,5.6,0),.42,'trunk','TrackPost',nc=1); b.rod((0,5.2,0),(0,5.2,-1.0),.2,'trunk','TrackArm',nc=1); b.box(-.28,.28,4.1,4.9,-1.2,-.64,'neon',name='Shade',nc=1,light=[16,.7],tag='DreamNight'); b.box(-.36,.36,4.9,5.05,-1.28,-.56,'brass','LanternTop',nc=1); b.box(-.36,.36,3.98,4.1,-1.28,-.56,'brass','LanternFoot',nc=1); b.rod((0,5.05,-.92),(0,5.2,-.92),.06,'rope','GateRope',nc=1)
def fair(b):
    G=-.1
    with b.group('SunnyFair'):
        with b.group('FairGate'): [b.box(126+s*8,126+s*10.4,G,14,113,115.4,('red','yellow')[s>0],'GatePost') for s in(-1,1)]; b.sign(126,12.4,113.8,15,3,'SUNNY FAIR',st='petal_white',color='#cf4a3d',d=.4); [b.ball(126-9+2*i,14.6,113.9,.7,('neon_amber','neon_pink')[i%2],name='FairyLight',nc=1,tag='DreamNight') for i in range(10)]
        P(b,250,264,'F',ferris); P(b,154,186,'F',carousel,y=G); P(b,246,176,'F',fairtrain,46,17,y=G)
        with b.group('Station'): b.box(222,270,G,.5,152.6,156.4,'stone','StationPlatform'); [b.box(x-.25,x+.25,.5,8.4,153,153.5,'red','StationPost',nc=1) for x in(226,246,266)]; b.box(222,270,8.4,8.8,151.6,157,'red','StationRoof',nc=1); b.sign(246,7.4,152.9,14,1.3,'FAIR TRAIN',st='petal_white',color='#cf4a3d',d=.1); P(b,252,153.6,'B',lambda k:k.box(-.8,.8,3,4.4,-.2,.2,'neon_green','TrainButton',nc=1,use='ride',text='RIDE',tc='#1d3b24'),y=.6)
        P(b,246,176,'F',lambda k:(P(k,0,0,'F',tree,15,1.3),[P(k,a,c,'F',bush,1.2,'petal_pink') for a,c in((8,3),(-9,-2),(16,-4),(-18,4))],P(k,24,0,'F',flowerbed,12,4),P(k,-26,0,'F',flowerbed,12,4)),y=G)
        with b.group('GameTent'),b.at(150,G,232,'R'):
            b.box(-15,15,0,.2,-12,6,'rubber_blue','TentFloor'); [b.box(x-.25,x+.25,0,11,z-.25,z+.25,'whiteboard','TentPost',nc=1) for x in(-14.6,14.6) for z in(-11.6,5.6)]
            for i in range(10): b.slope(-15+3*i,-12+3*i,-13,10.6,-3,15,.16,('red','petal_white')[i%2],'Tent',nc=1); b.slope(-15+3*i,-12+3*i,-3,15,7,10.6,.16,('red','petal_white')[i%2],'Tent',nc=1)
            for i in range(6): P(b,-11+4.4*i,5.2,'F',arcade,i%3+1,y=.2)
            b.sign(0,10.2,-11.9,14,1.8,'GAME TENT',st='navyp',color='#ffd75e',d=.2); [b.ball(x,10.4,-3,1.1,'neon_white',name='PendantBulb',nc=1,light=[26,.9]) for x in(-8,8)]
        with b.group('HoopGame'),b.at(214,G,232,'L'): [P(b,x,6,'F',hoop,8.6,False) for x in(-7,7)]; b.box(-12,12,0,.15,-10,8,'court_blue','GameFloor'); P(b,-12.4,-3,'R',ballrack); P(b,12.4,-3,'L',ballrack); b.sign(0,14.6,6.2,12,2,'HOOP SHOT',st='orange',color='#ffffff',d=.2); b.box(-.2,.2,0,13.6,6.1,6.4,'dark','SignPole',nc=1)
        P(b,166,280,'F',trampoline,13,y=G); P(b,146,280,'F',trampoline,13,y=G)
        P(b,206,146,'F',cart,'red','Popcorn|Candy|Lemonade','Fair food','POPCORN',y=G); P(b,168,146,'F',cart,'teal','Slush|Donut|Hot dog','Fair food','SNACKS',y=G); P(b,216,209,'F',cart,'yellow','Burger|Fries|Orange juice','Fair food','BURGERS',y=G)
        npc(b,206,148.4,'F','Popcorn Pete','Fair cook',['Hot popcorn!','The big wheel looks best at sunset.'],'#cf4a3d',y=G); npc(b,243,254.4,'F','Wheel Wanda','Ride helper',['Press the green button to ride!','You can see the whole city from the top.'],'#f4c542','#2c3e5c',y=G); npc(b,134,154,'R','Mimi','Visitor',['I went on the horses three times!'],'#ee9ab4','#3f7fc4','cheer',y=G)
        for x,z in((178,170),(194,170),(178,214),(194,214),(178,262),(194,262)): b.cyl(x,7.9,z,.45,16,('red','yellow')[int(z/2)%2],name='LightPost',nc=1)
        for z in(170,214,262): bulbs(b,(178,15.6,z),(194,15.6,z),4,1.2)
        for x in(178,194): bulbs(b,(x,15.6,170),(x,15.6,214),7,2.5,6); bulbs(b,(x,15.6,214),(x,15.6,262),7,2.5,6)
        for x,z in((112,170),(112,214),(112,262),(128,160),(136,204),(304,140),(304,190),(304,236),(302,290),(214,184),(206,262),(212,290),(284,214),(170,216),(130,292)): P(b,x,z,'F',tree,15+x%4,1.1+.12*(z%3),y=G)
        for x,z,f in((186,176,'F'),(186,240,'F'),(150,134,'F'),(236,134.6,'F'),(280,206,'F')): P(b,x,z,f,parkbench,y=G)
        for x,z in((132,138),(200,206),(290,152)): P(b,x,z,'F',bin,y=G)
def yards(b):
    with b.group('Terraces'):
        for x,z in((-166,-238),(-166,-252),(-154,-245)): P(b,x,z,'F',ctable,3,'blue','oakw',y=-.1); b.cyl(x,6,z,.2,6.2,'oakw',name='ParasolPole',nc=1); b.cyl(x,9,z,8,.3,'whiteboard',name='Parasol',nc=1)
        for z in(-262.6,-229.4): P(b,-162,z,'F',planter,22,1.8,1.4,y=-.1)
        for z in(-181,-123): P(b,171,z,'F',planter,14,1.8,1.4,y=-.1)
        P(b,-198,-190.6,'F',planter,12,2,y=-.1); P(b,-210,-113.8,'F',planter,8,2,y=-.1); P(b,-207,-118,'R',parkbench,y=-.1)
        for z in(-40,40): P(b,150,z,'R',parkbench,y=-.1)
        [P(b,150,s*13,'F',flowerbed,6,9,('petal_pink','petal_white','petal_red'),y=-.1) for s in(-1,1)]
        with b.group('FlagPoles'): 
            for z,c in((-275,'blue'),(-308,'green')): b.cyl(168,10,z,.35,20,'steel',name='FlagPole',nc=1); b.box(168.2,174,16,19.4,z-.05,z+.05,c,'Flag',nc=1)
CARS=[ # kind or maker, x, z, way, y, args
 (car,34,-73.0,'R',-.6,('sports','paint_red','char')),(car,-34,-73.0,'R',-.6,('saloon','paint_yellow','char','taxi')),(car,-72+22,-464+13,'F',-.1,('saloon','paint_white','cognac')),(car,72+29,-464+14,'F',-.1,('suv','paint_blue','char')),
 (car,-72-26,-492-17,'B',-.1,('hatch','paint_red','char')),(car,-22,-492-13,'B',-.1,('sports','paint_black','cognac')),(car,72-25.5,-492-14,'B',-.1,('pickup','paint_green','char')),(car,144+14,-412-29,'L',-.1,('saloon','paint_silver','char')),
 (car,-195,-170.7,'R',-.6,('suv','paint_red','char')),(car,-195,-147.1,'R',-.6,('hatch','paint_blue','char')),(van,-232,-192,'R',-.1,('paint_white','green')),(car,-224,-247,'B',-.6,('saloon','paint_blue','cognac')),
 (car,152.4,-163.4,'L',-.6,('hatch','paint_white','char','doctor')),(car,152.4,-141.4,'L',-.6,('saloon','paint_green','cognac')),(car,152.4,-308.6,'L',-.6,('suv','paint_white','char','patrol')),(car,152.4,-286.6,'L',-.6,('saloon','paint_white','char','patrol')),
 (bus,30,80.6,'L',-.6,('orange','School Bus')),(bus,-112.6,-20,'F',-.6,('teal','City Bus')),(car,-172.5,92,'F',-.6,('pickup','paint_blue','cognac')),(car,-150.5,92,'F',-.6,('hatch','paint_yellow','char')),(fireengine,180+16,-224+22,'L',0,())]
def cars(b):
    with b.group('Cars'):
        for f,x,z,w,y,a in CARS: P(b,x,z,w,f,*a,y=y)
def people(b):
    with b.group('Walkers'):
        W=lambda *a,**k:walker(b,*a,**k)
        W([(-111,-60),(-111,60),(-60,79),(-111,60)],'Omar',['Lovely day for a walk.','The tower lift is really fast.'],'#3f7fc4'); W([(111,60),(111,-60),(60,-70),(111,-60)],'Layla',['Have you been to Rose Hall?','There is a party every day!'],'#d9485a')
        W([(-43.6,-118),(-43.6,-243),(43.6,-243),(43.6,-118)],'Yousef',['The coffee shop has a lounge upstairs.','I love this square at night.'],'#5aa469'); W([(24,-160),(24,-206),(-24,-206),(-24,-160)],'Dana',['Fresh cookies at the red bakery!'],'#8465b5')
        W([(-60,-331),(60,-331),(100,-331),(60,-331)],'Fahad',['The film was so good.'],'#2f3237','#3f7fc4'); W([(-100,-467),(100,-467)],'Grandpa Saleh',['I have lived on Palm Lane for forty years.','My roses won first prize.'],'#c39a80'); W([(100,-489),(-100,-489)],'Hessa',['Which house is yours?'],'#ee9ab4')
        W([(-126,120),(-126,144),(-200,144),(-280,144),(-200,144)],'Runner Ali',['Five more laps!'],'#ee8a3c','#2f3237',role='Runner'); W([(-280,244),(-200,244),(-140,244)],'Noura',['The ducks are called Bill and Quackie.'],'#3a9a98'); W([(130,142),(220,142),(290,142)],'Sami',['Let us try the fair train!'],'#f4c542'); W([(186,160),(186,280)],'Reem',['I won at the hoop game!'],'#b9714f'); W([(-141,-300),(-141,-190),(-141,-120)],'Majid',['Fresh Basket has the best mangoes.'],'#77543f'); W([(141,-120),(141,-186),(141,-300)],'Nurse Amal',['Off to the clinic. Stay healthy!'],'#fafafa','#3a9a98')
def details(b):
    r=random.Random(77); A=ROAD+YARD+LAY; S=roadside
    with b.group('Kerbs'): S.kerbs(b,A+[(X1,X1+20,-110,-74)],skip=[('x',X1+20,-110,-74)])
    with b.group('RoadDetail'):
        S.patches(b,ROAD,r); [S.manhole(b,x,z) for x,z in((-120.5,-20),(-131,-150),(-121,-230),(-131,-310),(-121,-420),(120.5,30),(131,-40),(120.5,-160),(131,-240),(121,-300),(131,-420),(-60,88.5),(40,99.5),(-70,-82),(60,-102),(-50,-340.5),(66,-351.5),(-40,-474),(56,-482),(190,-83),(250,-102),(-215,94),(-172,-160))]
        for x in(-138,-114,114,138):
            for i in range(11): z=-466+55*i; (S.drain(b,x+(.55 if x in(-138,114) else -.55),z,'x') if not any(abs(z-v)<20 for v in(94,-92,-346,-478)) else None)
        for z,s in((82,1),(106,-1),(-110,1),(-74,-1),(-358,1),(-334,-1),(-486,1),(-470,-1)):
            for x in(-88,-34,22,82): S.drain(b,x,z+.55*s,'z')
        for x,z,w,ph in roads.STOPS:
            if x<330: S.stopline(b,x,z,w)
        for x,z,t in((-120.6,-22,0),(-131.4,-136,180),(120.6,-22,0),(131.4,-136,180),(-120.6,-306,0),(120.6,-306,0),(84,-101.5,-90),(84,-83,90),(84,-340.5,90),(-84,-351.5,-90)): S.arrow(b,x,z,t)
    with b.group('Puddles'):
        for x0,x1,z0,z1 in ROAD[:-1]:
            for i in range(max(3,int(((x1-x0)*(z1-z0))/1500))): S.puddle(b,r,r.uniform(x0+3,x1-3),r.uniform(z0+3,z1-3),R0_,r.uniform(3.5,8))
        for x0,x1,z0,z1,n in((-60,60,-256,-110,12),(-144,-138,-480,100,8),(108,114,-480,60,6),(-106,-62,-320,-116,6),(62,106,-320,-116,6),(118,300,136,150,6),(-292,-140,140,148,4)):
            for i in range(n): S.puddle(b,r,r.uniform(x0+2,x1-2),r.uniform(z0+2,z1-2),-.1,r.uniform(2.6,5.5))
    with b.group('Kerbsides'):
        S.sides(b,[('x',-139.3,-470,70,'R'),('x',-112.7,-460,60,'L'),('x',112.7,-460,60,'R'),('x',139.3,-460,60,'L'),('z',80.7,-90,90,'B'),('z',107.3,-90,90,'F'),('z',-111.3,-90,90,'B'),('z',-359.3,-90,90,'B'),('z',-332.7,-90,90,'F'),('z',-468.7,-90,90,'F'),('z',-487.3,-90,90,'B'),('z',-111.3,160,306,'B'),('z',-72.7,160,306,'F')],('Streets',),r,ROAD)
        for x,z,f in((-47,109,'F'),(47,109,'F'),(-139.2,72,'R'),(139.2,72,'L')): P(b,x,z,f,S.roadsign,'children',y=-.1)
        for x,z,f,a in((-149,-338,'R','splash'),(153,-70,'F','air'),(-149,-470,'R','mall'),(154,-114,'B','needle')): P(b,x,z,f,S.poster,a,y=-.1)
        P(b,46,-119,'B',S.weatherboard,y=-.1)
R0_=-.6
def streets(b):
    b.start=(0,-60); ground(b); furniture_(b); desert(b); square(b); park(b); fair(b); yards(b); cars(b); people(b); campgate(b); details(b)
