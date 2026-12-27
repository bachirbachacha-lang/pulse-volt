"""Green Valley: a village with timber houses, a town hall with a clock tower you can climb, an inn, a mill at the pond, a playground, a football field. And Sunny Farm next to it: barn, animals, tractor, hay maze, green houses."""
from bits import *
from houses import FP,family
from beasts import cow,goat,sheep,chicken,rabbit,zebra,puppy
from vehicles import wheel,carseat,wheelhand,chassis
from parkthings import mallard,waterlily,jetty,bandstand
from grand import chandelier
from bayprops import telescope
import roadside as S
Y=12; PAD=(-2060,-1560,1900,2420,12)
def ground(b):
    b.start=(-1800,1912); T=Town(b,'GreenValley',PAD,seed=21,pave='cobble',walk=9); r=T.r
    T.street('z',-1800,30,1900,2384); T.street('x',2160,30,-2060,-1596)
    T.square(-1908,-1824.01,2046,2135.99,'cobble','Plaza')
    T.yard(-1770,-1716,2092,2132)
    T.lawn(-2060,-1560,1900,2420)
    pond=(-1704,-1600,1952,2052); T.holes.append((*pond,Y-7,11)); T.keep+=[(-1908,-1824,2046,2136),(-1712,-1592,1944,2060)]
    path(T,[(-1716,2060),(-1712,2000),(-1700,1944),(-1650,1938),(-1590,1950),(-1586,2010),(-1600,2062),(-1650,2068),(-1716,2060)],7,'sandstone')
    path(T,[(-1960,2176),(-1962,2210),(-1966,2250),(-1960,2290)],7,'sandstone')
    T.build(trees=48,lamps=48,signals=False,tree=('Birch1','Birch2','Oak1'),lampfn=lampstep)
    with b.group('VillageSquare'):
        P(b,-1866,2091,'F',villagefountain,y=-.1)
        for i,(x,z,f,c,g,n) in enumerate(((-1896,2062,'F',('red','whiteboard'),'Apple|Carrot|Tomato','FROM THE FARM'),(-1876,2062,'F',('green','whiteboard'),'Cheese|Bread|Milk','CHEESE'),(-1856,2062,'F',('mustard','whiteboard'),'Sunflower|Daisy|Little plant','FLOWERS'),(-1836,2062,'F',('teal','whiteboard'),'Cookie|Muffin|Hot chocolate','GRANDMA BAKES'))): P(b,x,z,f,marketstand,c,g,n,i,y=-.1)
        for x,z,f in((-1894,2098,'R'),(-1838,2098,'L'),(-1880,2122,'B'),(-1852,2122,'B')): P(b,x,z,f,parkbench,y=-.1)
        for x,z in((-1900,2128),(-1832,2128),(-1900,2052),(-1832,2052)): T.plant('Oak2',x,z,y=-.1); b.cyl(x,.2,z,7,.7,'stone',name='TreeRing'); b.cyl(x,.52,z,6,.1,'soil',name='RingSoil',**N)
    with b.group('PondThings'):
        x0,x1,z0,z1=pond; b.box(x0+2,x1-2,-1.9,-1.6,z0+2,z1-2,'water','PondWater',nc=1,use='water'); [mallard(b,x,z,a,1.,s,k) for x,z,a,s,k in ()]
        for i in range(34):
            a=2*math.pi*i/34; x=(x0+x1)/2+(x1-x0)/2*max(-1,min(1,1.25*math.cos(a))); z=(z0+z1)/2+(z1-z0)/2*max(-1,min(1,1.25*math.sin(a))); b.oval(x+r.uniform(-1,1),-.9+r.uniform(-.3,.3),z+r.uniform(-1,1),r.uniform(4,7.4),r.uniform(2.4,3.6),r.uniform(4,7),'rock','PondStone',R=turn3(0,r.uniform(0,90),0),nc=0)
        with b.at(0,-1.6,0): [waterlily(b,r,r.uniform(x0+12,x1-12),r.uniform(z0+12,z1-12),('petal_pink','petal_white',None)[i%3]) for i in range(9)]
        for x,z in((-1650,2010),(-1636,1992),(-1668,1986)):
            with b.at(0,-1.55,0): mallard(b,x,z,r.uniform(0,360),1.,x<-1640)
        P(b,-1652,2060,'F',fishjetty,y=-.1)
    with b.group('Playground'):
        for q in((-2036,-1976,2196,2290),): b.box(q[0],q[1],-.6,-.1,q[2],q[3],'rubber_green','PlayFloor')
        P(b,-2024,2212,'R',swings,3,y=-.1); P(b,-1994,2214,'F',slide,7,'red',y=-.1); P(b,-2022,2244,'F',roundabout,9,y=-.1); P(b,-1994,2250,'F',seesaw,y=-.1); P(b,-2020,2272,'F',sandpit,12,10,y=-.1); P(b,-1992,2276,'F',trampoline,12,y=-.1); [P(b,-1972,z,'L',parkbench,y=-.1) for z in(2214,2240,2266)]
    with b.group('FootballField'):
        fx0,fx1,fz0,fz1=-1944,-1840,2310,2380; L=lambda a,c,d,e:b.box(a,c,-.34,-.26,d,e,'line','FieldLine',**N); L(fx0,fx1,fz0-.3,fz0+.3); L(fx0,fx1,fz1-.3,fz1+.3); [L(x-.3,x+.3,fz0,fz1) for x in(fx0,(fx0+fx1)/2,fx1)]
        with b.at(fx0,-.3,(fz0+fz1)/2,'R'): goal(b,16,7)
        with b.at(fx1,-.3,(fz0+fz1)/2,'L'): goal(b,16,7)
        b.ball((fx0+fx1)/2,.9,(fz0+fz1)/2,2.3,'whiteboard',name='Football',use='football'); [P(b,x,2304,'F',parkbench,y=-.32) for x in(-1920,-1900,-1880,-1860)]
    with b.group('Cars'):
        for i,(k,p) in enumerate((('suv','paint_green'),('pickup','paint_red'),('hatch','paint_white'))):
            with b.at(-1764+18*i,-.6,2112,turn=180*(i%2)): car(b,k,p,'cream')
    with b.group('People'):
        for x,z,f,n,ro,l,c in((-1896,2068,'F','Farmer Jonas','Farmer',['Straight from the field. The carrots still have earth on them!'],'#d9534a'),(-1876,2068,'F','Heidi','Cheese maker',['The holes are free. You only pay for the cheese.'],'#f4c542'),(-1856,2068,'F','Flora','Flower seller',['Smell this one. No, not that one!'],'#7c9a76'),(-1836,2068,'F','Grandma Greta','Baker',['One cookie. All right, two. You are too thin!'],'#8465b5'),(-1812,2010,'R','Anton','Postman',['Three letters and a very heavy parcel.'],'#2d6aa8'),(-1660,2056,'B','Old Peter','Fisherman',['Shhh! He is nearly biting.'],'#5c8a4c'),(-1980,2230,'L','Mila','Pupil',['I can swing over the moon!'],'#ee8a3c')): npc(b,x,z,f,n,ro,l,c,y=-.1)
    with b.group('Signs'): P(b,-1778,1930,'R',signpost,(('Skyline City',180),('Village square',0),('Sunny Farm',90)),y=-.1); P(b,-1744,1916,'F',welcome,'GREEN VALLEY','fresh air and warm bread',30,y=-.32); P(b,-1822,2196,'R',busstop,'VALLEY BUS',y=-.1)
    for i in range(46):
        x,z=r.uniform(-2050,-1570),r.uniform(1910,2412)
        if any(q[0]-6<x<q[1]+6 and q[2]-6<z<q[3]+6 for q in T.keep) or abs(x+1800)<76 or abs(z-2160)<66 or -2040<x<-1970 and 2190<z<2296 or -1950<x<-1836 and 2300<z<2386: continue
        T.plant(('Oak1','Birch1','Oak3','AppleTree1','Bush1','Flowers2')[i%6],x,z)
    T.places=[('Village Square','SQUARE',-1866,2112,(-1908,-1824,2046,2136),'#dcd2c0'),('Village Pond','POND',-1652,2070,pond,'#8fe0ea'),('Village Playground','PLAY',-1968,2196,(-2036,-1976,2196,2290),'#8fce7a'),('Valley Football','FOOTBALL',-1890,2300,(-1944,-1840,2310,2380),'#9fd98a')]
    T.routes=[('Village round',[(-1807.5,1904,4),(-1807.5,2152.5,14),(-2056,2152.5,4)]),('Village out',[(-2056,2167.5,4),(-1792.5,2167.5,14),(-1792.5,1904,4)])] if False else []
    T.save()
def marketstand(b,c,items,sign,i):
    """a wooden market stall with a striped roof"""
    with b.group('MarketStand'):
        b.box(-5,5,0,3,-2.4,.4,'oakw','StandTable'); [b.box(x-.2,x+.2,0,9,z-.2,z+.2,'oakw','StandPost') for x in(-5,5) for z in(-2.4,3)]; [b.slope(-5.6+1.4*k,-4.2+1.4*k,-3.6,8.2,.4,10,.12,c[k%2],'StandRoof',nc=1,mat='Fabric') for k in range(8)]; [b.slope(-5.6+1.4*k,-4.2+1.4*k,.4,10,4.2,8.6,.12,c[k%2],'StandRoof',nc=1,mat='Fabric') for k in range(8)]
        L=items.split('|'); C=dict(Apple='red',Carrot='orange',Tomato='red',Cheese='mustard',Bread='bread',Milk='whiteboard',Sunflower='petal_yellow',Daisy='petal_white',Cookie='bread',Muffin='choc'); C['Little plant']='leaf'; C['Hot chocolate']='choc'; r=random.Random(i)
        for k,it in enumerate(L):
            a=-3.3+3.3*k; b.box(a-1.4,a+1.4,3,3.5,-2.2,.1,'oakw','StandCrate'); [b.ball(a-1+.65*(j%4),3.8,-1.8+.6*(j//4),.62,C[it],name='Goods',nc=1,**(dict(use='take',ua=dict(Item=it)) if j==5 else dict(noq=1))) for j in range(12)]
        b.sign(0,8.0,-3.66,8,1.3,sign,st='charwood',color='#fff3dc',d=.1)
def villagefountain(b):
    b.cyl(0,.4,0,20,.8,'stone',name='FountainStep'); [b.box(-3.6,3.6,.8,2.6,-9+.0,-8.2,'stone','FountainWall') if False else None]; b.cyl(0,1.5,0,17,1.6,'stone',name='FountainWall'); b.cyl(0,2.32,0,15.4,.1,'water',name='FountainWater',nc=1,use='fountain'); b.cyl(0,4,0,2.4,5,'stone_dark',name='FountainPost'); b.cyl(0,6.8,0,6,.6,'stone',name='FountainBowl'); b.cyl(0,7.15,0,5.2,.12,'water',name='FountainRing',**N); [b.rod((2.6*math.cos(a),7.1,2.6*math.sin(a)),(5.6*math.cos(a),2.3,5.6*math.sin(a)),.28,'water_clear','Jet',**N) for a in[i*math.pi/3 for i in range(6)]]; b.cyl(0,8.4,0,1.2,2.6,'stone_dark',name='FountainPost',nc=1); b.oval(0,10.6,0,2.2,2.6,2.2,'bronze','FountainTip')
    for i in range(8):
        a=math.pi*i/4+.39; b.oval(9*math.cos(a),2.6,9*math.sin(a),1.6,1.2,1.6,('petal_red','petal_yellow','petal_pink')[i%3],'FountainFlowers',noq=1)
def fishjetty(b):
    """a wooden landing with two fishing rods"""
    b.box(-4,4,-.3,.1,-26,0,'deck','JettyDeck'); [b.cyl(s*3.6,-2,z,.7,6,'trunk',name='JettyPost') for s in(-1,1) for z in(-25,-13,-1)]; [b.box(s*3.9-.12,s*3.9+.12,3,3.2,-26,0,'oakw','JettyRail',nc=1) for s in(-1,1)]
    for s in(-1,1): b.rod((s*2.6,.2,-24.6),(s*4.6,5.8,-31),.18,'oakw','FishingRod',nc=1,use='fishing'); b.rod((s*4.6,5.8,-31),(s*5,-1.5,-34),.05,'white','FishingLine',**N); b.ball(s*5,-1.5,-34,.7,'red',name='Float',nc=1); b.box(s*1.2-.8,s*1.2+.8,.1,1.5,-23.6,-22,'teal','BaitBox',nc=1)
def hall(b):
    """the town hall: a hall with a stage of history, stairs up the clock tower to the bells and the view"""
    b.start=(0,-8); w,d=58,42; tw=18
    with b.group('TownHall'):
        b.shell(-w/2,w/2,0,d,[(-20,6,10,'win',dict(sill=2.6,div=2)),(-10,6,10,'win',dict(sill=2.6,div=2)),(18,8,10,'door',dict(st='charwood'))],[(-16,6,10,'win',dict(sill=2.6,div=2)),(0,6,10,'win',dict(sill=2.6,div=2)),(16,6,10,'win',dict(sill=2.6,div=2))],[(14,6,10,'win',dict(sill=2.6,div=2)),(28,6,10,'win',dict(sill=2.6,div=2))],[(14,6,10,'win',dict(sill=2.6,div=2))],sto='plaster_yellow',sti='wall_warm',fr='charwood'); b.room('Town hall',-w/2+.4,w/2-.4,.4,d-.4,'walnut_floor',holes=[(-6,-6+tw*0,0,0)] if False else ()); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14,st='ceiling')
        b.gable(-w/2-.4,w/2+.4,-.4,d+.4,13.8,15,'roof_tile','plaster_yellow',1.8); [b.box(x-.5,x+.5,0,13.8,-.75,-.4,'stone','CornerStone',nc=1) for x in(-w/2,w/2,-5,8)]; b.box(-w/2-.6,w/2+.6,0,1.6,-.8,-.45,'stone','Foot',nc=1); b.sign(18,11.8,-.6,18,1.6,'TOWN HALL',st='charwood',color='#fff3dc',d=.12)
        P(b,-14,d-.5,'F',tv,11,'walnut','wall_dark'); P(b,-14,30,'B',lambda k:[ (k.seat(x-1.2,x+1.2,1.6,1.9,z-1,z+1,'carpet_red'),k.box(x-1.2,x+1.2,1.9,4,z-1.1,z-.8,'walnut','ChairBack',nc=1),k.box(x-1,x+1,0,1.6,z-.8,z+.8,'walnut','ChairLeg')) for x in(-9,-6,-3,3,6,9) for z in(0,5,10)]); P(b,18,30,'F',reception,9,'walnut','marble','WELCOME'); npc(b,18,31.6,'F','Mayor Rosa','Mayor',['Welcome to Green Valley! Population: 214 and one goose.','Climb the tower. Count the steps. I always lose count.'],'#8465b5'); P(b,-27.5,20,'R',noticeboard,7,4); P(b,26,4,'F',plant,6); chandelier(b,13.6,2.6,7)
        # the clock tower stands in front of the middle; its stairs start outside at the back
        with b.at(1.5,0,-tw/2-.5):
            q=tw/2; H=64
            for s in(-1,1): b.box(*sorted((s*q,s*(q-1.2))),0,H,-q,q,'plaster_yellow','TowerWall')
            b.box(-q+1.2,q-1.2,0,H,q-1.2,q,'plaster_yellow','TowerWall'); b.box(-q+1.2,-2.6,0,H,-q,-q+1.2,'plaster_yellow','TowerWall'); b.box(2.6,q-1.2,0,H,-q,-q+1.2,'plaster_yellow','TowerWall'); b.box(-2.6,2.6,9.6,H,-q,-q+1.2,'plaster_yellow','TowerWall'); [b.box(-2.3,2.3,y,y+5,-q-.12,-q+.02,'glass_ext','TowerGlass',nc=1) for y in(16,30)]; [b.box(s*q-.5,s*q+.5,0,H,-q-.3,-q+.4,'stone','CornerStone',nc=1) for s in(-1,1)]; [b.box(-q-.5,q+.5,y,y+1,-q-.5,q+.5 if y>16 else -q+.3,'stone','TowerBand',nc=1) for y in(12,26,40,H-1)]
            b.room('Clock tower',-q+1.2,q-1.2,-q+1.2,q-1.2,'stone')
            # square spiral: 4 flights a round, 14 a flight? every flight climbs 7 in 7 steps
            f=q-1.2; R=4.4; y=0; k=0
            while y<H-.5:
                with b.at(0,0,0,turn=-90*(k%4)):
                    for i in range(8): b.box(-f+R+(2*f-2*R)*i/8,-f+R+(2*f-2*R)*(i+1)/8+.1,max(0,y+i-.6) if y+i>.6 else 0,y+i+1,f-R,f,'oakw','TowerStep')
                    b.box(f-R,f,y+7.4,y+8,f-R,f,'oakw','TowerLanding'); b.box(-f+R,f-R,y+8,y+11.2,f-R-.2,f-R,'white','TowerGuard',tr=1,noq=1); b.beam((-f+R,y+4,f-R),(f-R,y+11,f-R),.2,.3,'charwood','TowerRail',nc=1)
                y+=8; k+=1
            # up there: a platform with open arches, the bells, four telescopes, the clocks
            b.box(-q,q,H-.6,H,-q,-f+R+.0,'oakw','BellFloor') if False else None; hole=((-f+R,f,f-R,f) if k%4==1 else (f-R,f,-f,f-R) if k%4==2 else (-f,f-R,-f,-f+R) if k%4==3 else (-f,-f+R,-f+R,f)); [b.box(r_[0],r_[1],H-.8,H,r_[2],r_[3],'oakw','BellFloor') for r_ in b.cut([-f,f,-f,f],[hole])]; [b.box(sx*(q-1)-1,sx*(q-1)+1,H,H+13,sz*(q-1)-1,sz*(q-1)+1,'plaster_yellow','BellPost') for sx in(-1,1) for sz in(-1,1)]; b.box(-q-.4,q+.4,H+13,H+14,-q-.4,q+.4,'stone','BellRoof')
            for t in range(4):
                with b.at(0,H,0,turn=90*t): b.box(-q+2,q-2,0,3.4,-q,-q+.5,'plaster_yellow','BellWall'); b.box(-q+2,q-2,3.4,3.8,-q-.2,-q+.7,'stone','BellSill',nc=1); b.cyl(0,-7,-q-.2,10,.5,'charwood','z','ClockRim',nc=1); b.cyl(0,-7,-q-.42,8.8,.2,'whiteboard','z','ClockFace',nc=1,use='clock' if False else None) if False else b.cyl(0,-7,-q-.42,8.8,.2,'whiteboard','z','ClockFace',nc=1); [b.add([3.7*math.sin(a),-7+3.7*math.cos(a),-q-.55],[.35,1.,.1],'dark',R=turn3(0,0,-math.degrees(a)),name='ClockMark',**N) for a in[i*math.pi/6 for i in range(12)]]; b.add([.9,-6.1,-q-.6],[.45,2.8,.1],'dark',R=turn3(0,0,-45),name='ClockHand',**N); b.add([-.4,-5.4,-q-.64],[.32,3.8,.1],'dark',R=turn3(0,0,14),name='ClockHand',**N)
            b.cyl(0,H+9.4,0,4.6,4.4,'bronze',name='Bell',nc=1,use='bell'); b.cyl(0,H+7,0,5.4,.6,'bronze',name='BellRim',nc=1); b.box(-q+1,q-1,H+11.8,H+12.4,-.4,.4,'charwood','BellBeam',nc=1); P(b,-5,-4.6,'F',telescope,'Green Valley',y=H)
            for t in range(4):
                with b.at(0,H+14,0,turn=90*t): b.tri((-q-1,0,-q-1),(q+1,0,-q-1),(0,18,0),'roof_blue',.4,'Spire')
            b.rod((0,H+31,0),(0,H+38,0),.4,'gold','SpireRod',nc=1); b.ball(0,H+35,0,1.6,'gold',name='SpireBall',nc=1)
def inn(b):
    """The Sleeping Fox: a dining room with a fireplace, a kitchen window, three guest rooms upstairs"""
    b.start=(0,-8); w,d=54,38
    with b.group('ValleyInn'):
        S_=dict(sto='stone',sti='wall_warm',fr='charwood'); b.shell(-w/2,w/2,0,d,[(-16,9,9.6,'win',dict(sill=2.6,div=3)),(0,6,9.4,'door',dict(st='green')),(16,9,9.6,'win',dict(sill=2.6,div=3))],[(-14,6,9.6,'win',dict(sill=2.6,div=2)),(18,5,9.6,'win',dict(sill=5))],[(12,6,9.6,'win',dict(sill=2.6,div=2))],[(12,6,9.6,'win',dict(sill=2.6,div=2))],**S_)
        b.room('Dining room',-w/2+.4,w/2-.4,.4,24,'walnut_floor'); b.room('Fireside',-w/2+.4,8,24,d-.4,'walnut_floor'); b.room('Stair hall',8,w/2-.4,24,d-.4,'walnut_floor'); b.wall('x',24,8,w/2-.5,[(12.4,5,9.4)]); b.wall('z',8,24,d-.5)
        with b.at(18.6,0,24.6): b.stairs(5.6,14,.9,1,'oakw','L')
        hole=(18.4,24.4,24.6,37.4); b.slab(-w/2+.45,w/2-.45,.45,d-.45,[hole],top=14)
        P(b,-14,d-.5,'F',fireplace,10,13); P(b,-22,31,'R',sofa,7,'cognac','sage'); P(b,-6,31,'L',sofa,7,'cognac','sage'); P(b,-14,31,'F',rug,9,9,'sage','cognac'); P(b,-14,30.4,'R',coffee); [P(b,x,z,'F',ctable,4,'sage','walnut',3.4,'black',1) for x,z in((-18,8),(-18,17),(-6,17),(16,8),(16,17))]; P(b,4,23.4,'F',cafecounter,12,'Hot chocolate|Mint tea|Milk','Pancakes|Soup|Bread','green','oakw','THE FOX MENU',None,('Hanna','Inn keeper',['Soup of the day: potato. Yesterday: potato.','The fox sleeps in room two. Do not wake it.'],'#7c9a76'))
        with b.at(0,14,0):
            b.shell(-w/2,w/2,0,d,wins(-w/2+2,w/2-2,5,5,3,9.4,div=2),wins(-w/2+2,w/2-2,4,5,3,9.4,div=2),[(12,5,9.4,'win',dict(sill=3))],[(12,5,9.4,'win',dict(sill=3))],sto='plaster_white',sti='wall_warm',fr='charwood'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14)
            b.wall('x',22,-w/2+.5,w/2-.5,[(-21,4.2,8.6,'door',dict(st='green')),(-3,4.2,8.6,'door',dict(st='green')),(13,4.2,8.6,'door',dict(st='green'))]); b.wall('z',-9,.5,22); b.wall('z',9,.5,22)
            for k,(x0,x1) in enumerate(((-w/2+.4,-9.3),(-8.7,8.7),(9.3,w/2-.4)),1): m=(x0+x1)/2; b.room('Guest room %d'%k,x0,x1,.4,21.7,'carpet_green' if k%2 else 'carpet_cream'); P(b,x1-.4 if k<3 else x1-.2,9,'L',bed,5.8,'cream',('sage','cognac','navy')[k-1],'oakw'); P(b,x1-.4,15,'L',night,'oakw'); P(b,x0+.3,8,'R',wardrobe,6,'oakw','oakw'); b.downlight(m,12); P(b,m-1,9,'F',rug,6,8,('sage','cognac','navy')[k-1],'cream')
            b.room('Landing',-w/2+.4,w/2-.4,22.3,d-.4,'walnut_floor',holes=[hole]); b.rail('z',18.2,24.6,37.2); P(b,-10,d-.6,'F',books,8,8,'oakw'); P(b,-22,31,'R',armchair,'sage'); P(b,-2,d-3.4,'F',parkbench); b.downlight(-10,30); b.downlight(4,30); b.box(-3,3,5,8,.55,.75,'orange','FoxPicture',nc=1) if False else None
            [b.box(x-.35,x+.35,0,13.4,-.72,-.42,'charwood','Beam',nc=1) for x in[-w/2+w*i/8 for i in range(9)]]; [b.box(-w/2-.4,w/2+.4,y,y+.6,-.74,-.42,'charwood','Beam',nc=1) for y in(0,2.2,12.8)]
            b.gable(-w/2-.4,w/2+.4,-.4,d+.4,14,16,'roof_brown','plaster_white',2.2)
        b.beam((-26,11.6,-.4),(-26,11.6,-4.6),.3,.3,'dark','SignArm',nc=1); b.box(-26.2,-25.8,7.4,11.2,-4.5,-.9,'charwood','HangSign',nc=1); b.sign(0,12.2,-.6,24,1.8,'THE SLEEPING FOX',st='charwood',color='#fff3dc',d=.14); [P(b,x,-7,'F',picnic) for x in(-18,18)]; [P(b,x,-1.6,'F',planter,7,2,1.6,'oakw') for x in(-9,9)]
def mill(b):
    """the water mill: a big wheel in the pond, mill stones, flour sacks, a baker"""
    b.start=(0,-8); w,d=34,34
    with b.group('WaterMill'):
        b.shell(-w/2,w/2,0,d,[(-6,5.6,9.4,'door',dict(st='charwood')),(8,6,9.6,'win',dict(sill=3,div=2))],[(0,6,9.6,'win',dict(sill=3,div=2))],[(10,5,9.6,'win',dict(sill=3,div=2)),(24,5,9.6,'win',dict(sill=3,div=2))],[(8,5,9.6,'win',dict(sill=3,div=2))],sto='stone',sti='wall_warm',fr='charwood'); b.room('Mill',-w/2+.4,w/2-.4,.4,d-.4,'oak'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14,st='oak'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,13.8,15,'roof_brown','oakw',1.8)
        b.cyl(8,1.2,22,9,2.4,'stone',name='MillStone'); b.cyl(8,3.1,22,8,1.3,'rock',name='MillStone'); b.cyl(8,7,22,.7,7,'oakw',name='MillPost',nc=1); b.cyl(8,8.4,22,7,.6,'oakw',name='MillGear',nc=1); [b.rod((8+3.5*math.cos(a),8.4,22+3.5*math.sin(a)),(8+4.1*math.cos(a),8.4,22+4.1*math.sin(a)),.4,'oakw','GearTooth',**N) for a in[i*math.pi/6 for i in range(12)]]
        [b.oval(-13+2.6*(i%3),1.3+1.9*(i//3),30-.6*(i%2),2.8,2.6,2.4,'cream','FlourSack',mat='Fabric',nc=0) for i in range(6)]; P(b,-w/2+.5,14,'R',lambda k:(k.box(-5,5,0,3,-3,0,'oakw','Bakery table'),k.box(-1,1,3,4,-2.6,-2.3,'dark','Menu',nc=1,use='order',ua=dict(Items='Bread|Cookie|Oats',What='Mill bakery')),[k.oval(-4+1.6*i,3.4,-1.2,1.4,.9,1,'bread','Loaf',noq=1) for i in range(6)])); npc(b,-9.4,15,'R','Miller Tom','Miller',['The wheel turns, the stone grinds, I sneeze.','Best flour in the valley. Also on my nose.'],'#f6ead2'); b.downlight(-6,10); b.downlight(6,12); b.downlight(-4,26)
        with b.at(w/2+3.2,3.4,17):                                       # the wheel, on the right side, in the water
            b.cyl(-1.6,0,0,1.2,6,'oakw','x','Axle',nc=1); b.spot(-.2,.2,-.2,.2,-.2,.2,'WheelCentre')
            for s in(-1,1): [b.add([s*1.7,8*math.sin(a),8*math.cos(a)],[.5,4.4,.9],'oakw',R=turn3(-math.degrees(a),0,0),name='WheelRim',nc=1) for a in[i*math.pi/6 for i in range(12)]]; [b.rod((s*1.7,0,0),(s*1.7,8*math.sin(a),8*math.cos(a)),.5,'oakw','WheelSpoke',nc=1) for a in[i*math.pi/4 for i in range(8)]]
            [b.add([0,8.6*math.sin(a),8.6*math.cos(a)],[3.6,.3,2.4],'oakw',R=turn3(-math.degrees(a),0,0),name='WheelPaddle',nc=1) for a in[i*math.pi/8 for i in range(16)]]
A=lambda *q:q
ROW1=[A(26,2,'plaster_white','charwood','roof_tile',hs.candy,'SUGAR HUT','pink'),A(24,1,'plaster_yellow','charwood','roof_brown',hs.closed,'','clay'),A(28,2,'plaster_blue','oakw','roof_tile',hs.furnishings,'WOOD AND WOOL','teal'),A(24,1,'plaster_white','walnut','roof_dark',hs.closed,'','clay'),A(26,2,'plaster_terra','charwood','roof_brown',hs.salon,'SNIP SNIP','clay')]
ROW2=[A(26,1,'plaster_green','charwood','roof_tile',hs.grocer,'VILLAGE STORE','green'),A(24,2,'plaster_white','charwood','roof_brown',hs.closed,'','clay'),A(28,1,'plaster_pink','walnut','roof_dark',hs.sports,'UP THE HILL','coral'),A(24,2,'plaster_yellow','charwood','roof_tile',hs.closed,'','clay')]
ROW3=[A(28,2,'plaster_white','charwood','roof_brown',hs.music,'THE FIDDLE','mustard'),A(24,1,'plaster_blue','charwood','roof_tile',hs.closed,'','clay'),A(26,1,'plaster_yellow','oakw','roof_dark',hs.pets,'PAWS AND CLAWS','teal'),A(24,2,'plaster_white','charwood','roof_tile',hs.closed,'','clay')]
def r1(b): b.start=(0,-8); timberrow(b,0,0,'F',ROW1)
def r2(b): b.start=(0,-8); timberrow(b,0,0,'F',ROW2)
def r3(b): b.start=(0,-8); timberrow(b,0,0,'F',ROW3)
def cottageG(b): family(b,dict(FP[0],out='plaster_white') if isinstance(FP[0],dict) else FP[0],41)
# ---------------------------------------------------------------- the farm
FPAD=(-1420,-860,1290,1650,8)
def tractor(b,paint='paint_red',name='Farm Tractor'):
    """a tractor you can drive: two big wheels behind, a seat with a roof"""
    with b.group('Car'):
        chassis(b,6,12,1.2,3.4,name,46,8.4); b.box(-1.5,1.5,2.4,5.2,-6,-.6,paint,'BodyLow',nc=1); b.box(-1.3,1.3,5.2,5.5,-5.8,-.6,paint,'Bonnet',nc=1); b.box(-1.2,1.2,2.6,4.9,-6.2,-6,'dark','Grille',nc=1); [b.box(-1.52,1.52,3+.6*i,3.15+.6*i,-5.4,-1.4,'dark','BodyLine',**N) for i in range(3)]; [b.cyl(s*.8,4.2,-6.25,.7,.12,'neon_white','z','HeadLight',nc=1) for s in(-1,1)]
        b.box(-2,2,1.6,2.2,-1,4.6,'dark','CarFloor',nc=1); [b.add([s*2.75,6.0+.0,3.4],[1.9,.3,5.2],paint,name='MudGuard',nc=1) for s in(-1,1)]; [b.box(s*1.85-.1,s*1.85+.1,2.4,6,1.2,5.6,paint,'BodyMid',nc=1) for s in(-1,1)]; [b.rod((s*1.9,6,5.4),(s*1.8,10.6,4.6),.24,'dark','CabPost',nc=1) for s in(-1,1)]; [b.rod((s*1.9,4,-.8),(s*1.8,10.6,.4),.24,'dark','CabPost',nc=1) for s in(-1,1)]; b.box(-2.4,2.4,10.6,10.9,-.4,5.4,paint,'Roof',nc=1)
        carseat(b,0,2.6,4.2,'char',True); wheelhand(b,0,5.4,.3); b.cyl(1.1,7,-3.6,.4,4,'dark',name='ExhaustPipe',nc=1); b.box(-1.2,1.2,2,2.8,5.6,6.4,'steel','TowBar',nc=1); [b.cyl(s*1.7,5.2,5.8,.5,.14,'neon_red','z','TailLight',nc=1) for s in(-1,1)]
        for k,x,z,r_,w_ in(('FL',-2.4,-4.2,1.75,1.1),('FR',2.4,-4.2,1.75,1.1),('RL',-2.9,4.2,2.9,1.7),('RR',2.9,4.2,2.9,1.7)): wheel(b,k,x,z,r_,w_,'paint_yellow',0); [b.add([x+(.3 if i%2 else -.3),r_+(r_-.02)*math.cos(a),z+(r_-.02)*math.sin(a)],[w_*.5,.14,.5],'tyre',R=turn3(math.degrees(a),0,0),name='Hub_'+k,**N) for i in range(14) for a in[i*2*math.pi/14]]
def farm(b):
    b.start=(-1160,1300); T=Town(b,'SunnyFarm',FPAD,seed=31); r=T.r
    T.lawn(-1420,-860,1290,1650); T.square(-1186,-1134,1290,1352,'track' if 'track' in STY else 'sandstone','FarmYard'); T.square(-1230,-1050,1352,1444,'sandstone','FarmYard'); T.deep+=[(-1186,-1134,1290,1352)]
    fields=[((-1410,-1250,1300,1420),9),((-1040,-870,1520,1640),9),((-1040,-870,1300,1330),9)]; [T.holes.append((*q,FPAD[4]-.5,9)) for q,_ in fields]
    T.keep+=[(-1230,-1050,1290,1444)]
    T.build(trees=0,lamps=0,signals=False,zebras=False,kerb=False,puddles=False)
    with b.group('FarmFences'):
        ranch(b,[(-1040,1452),(-920,1452),(-920,1512),(-1040,1512),(-1040,1452)]); ranch(b,[(-1250,1460),(-1340,1460),(-1340,1530),(-1250,1530),(-1250,1496)]); ranch(b,[(-1250,1478),(-1250,1460)])
        ranch(b,[(-1420,1292),(-1188,1292)]); ranch(b,[(-1132,1292),(-862,1292)])
    with b.group('FarmAnimals'):
        for i,(x,z,n) in enumerate(((-1010,1476,'Daisy'),(-980,1490,'Bella'),(-950,1470,'Molly'))): P(b,x,z,('F','L','R')[i],cow,n,y=-.32)
        for i,(x,z,n) in enumerate(((-1280,1480,'Wooly'),(-1300,1500,'Cloud'),(-1320,1476,'Pillow'),(-1270,1510,'Snowball'))): P(b,x,z,'F',sheep,n,2.4,('fur_white','fur_black')[i==2],y=-.32)
        P(b,-1210,1430,'F',chicken,'Henrietta',y=-.1); P(b,-1196,1436,'F',chicken,'Nugget',2,'fur_brown',y=-.1); P(b,-1204,1420,'F',chicken,'Omelette',y=-.1); P(b,-1120,1432,'F',puppy,'Bruno','fur_black','fur_white',y=-.1)
        P(b,-930,1500,'F',lambda k:(k.box(-4,4,0,1.8,-1.2,1.2,'oakw','Trough'),k.box(-3.7,3.7,1.5,1.7,-.9,.9,'water','Water',nc=1)),y=-.32)
    with b.group('FieldRows'):
        for (x0,x1,z0,z1),_ in fields[:1]:
            for i in range(9):
                z=z0+10+12*i; b.box(x0+6,x1-6,-.5,.35,z-2,z+2,'soil','FieldRow',nc=1,mat='Ground')
                for j in range(13): x=x0+12+11.4*j; (b.oval(x,1.1,z,2.6,1.9,2.6,'orange','Pumpkin',nc=0,hx=r.choice(('#e07b1f','#d96a18','#e8902a'))),b.cyl(x,2.2,z,.3,.6,'green',name='PumpkinStem',**N)) if i%3==0 and j%2==0 else b.oval(x,1.2,z,2.2,1.7,2.2,'leaf','Cabbage',hx=r.choice(('#7fae62','#8fbf6a','#6f9f58')),noq=1)
    with b.group('HayMaze'):
        M=["##########.#","#....#.....#","#.##.#.###.#","#.#..#...#.#","#.#.####.#.#","#.#....#.#.#","#.####.#.#.#","#......#.#.#","########.#.#","#........#.#","#.########.#","#..........#","############"]; X0,Z0=-1236,1560
        for j,l in enumerate(M):
            for i,c in enumerate(l):
                if c=='#': b.box(X0-60+5*i*2,X0-50+5*i*2,-.4,6.4+.01*((i+j)%3),Z0-40+7*j-3.5,Z0-40+7*j+3.5,'straw','HayWall',hx=('#d9b45c','#cfa94f','#e0bd68')[(i*7+j*3)%3]) if False else b.box(X0-48+8*i,X0-40+8*i,-.4,6.4+.01*((i+j)%3),Z0-52+8*j,Z0-44+8*j,'straw','HayWall',hx=('#d9b45c','#cfa94f','#e0bd68')[(i*7+j*3)%3])
        with b.at(X0-48+8*10+4,-.3,Z0-60): b.sign(0,9.4,0,13,2,'HAY MAZE',st='charwood',color='#fff3dc',d=.2); [b.box(s*6-.3,s*6+.3,0,10.6,-.3,.3,'oakw','SignPost') for s in(-1,1)]
        b.box(X0-48+8*4,X0-48+8*4+3,0,3,Z0-52+8*3+1,Z0-52+8*3+4,'gold','MazeChest',nc=0) if False else None; P(b,X0-48+8*4+4,Z0-52+8*3+4,'F',lambda k:(k.box(-1.6,1.6,0,2,-1,1,'oakw','Chest'),k.box(-.8,.8,2,2.6,-.5,.5,'gold','GoldApple',nc=1,use='take',ua=dict(Item='Gold coin',What='Maze treasure'))))
    with b.group('Tractors'):
        with b.at(-1216,-.1,1380,turn=180): tractor(b)
        with b.at(-1216,-.1,1404,turn=180): tractor(b,'paint_green','Old Tractor')
        with b.at(-1080,-.1,1424,turn=90): car(b,'pickup','paint_blue','cream')
    with b.group('FarmThings'):
        [P(b,x,z,('F','R')[i%2],roundbale,y=-.32) for i,(x,z) in enumerate(((-1360,1452),(-1378,1470),(-1352,1478),(-1006,1540),(-980,1552),(-1100,1620),(-1080,1606)))]; P(b,-1064,1366,'L',signpost,(('Hay maze',90),('Green houses',-90),('Pony field',0)),y=-.1); P(b,-1130,1300,'F',welcome,'SUNNY FARM','please feed the goats',26,y=-.32); P(b,-1060,1438,'F',marketstand,('red','whiteboard'),'Apple|Carrot|Milk','FARM SHOP',7,y=-.1)
        npc(b,-1060,1444,'F','Farmer Jill','Farmer',['Up at five, asleep at eight.','The big barn has a hay slide. Do not tell anybody. Tell everybody.'],'#d9534a',y=-.1); npc(b,-1200,1384,'R','Uncle Bert','Tractor driver',['First gear. Second gear. That is all the gears.'],'#5b7fb0',y=-.1)
        with b.at(-1384,-.3,1600): windmill(b)
    for i in range(30):
        x,z=r.uniform(-1410,-870),r.uniform(1300,1645)
        if -1300<x<-1010 and z<1660 or -1410<x<-1250 and z<1425 or -1350<x<-1240 and z<1535 or x>-1045 and(1445<z<1645 or z<1335) or x<-1350 and z>1560: continue
        T.plant(('AppleTree1','Oak1','Bush2')[i%3],x,z)
    T.places=[('Farm Yard','YARD',-1140,1360,(-1230,-1050,1352,1444),'#e6d2a4'),('Hay Maze','MAZE',-1200,1500,(-1284,-1188,1508,1612),'#e8c45a'),('Pumpkin Field','PUMPKINS',-1330,1424,(-1410,-1250,1300,1420),'#e89a3a')]; T.save()
def windmill(b):
    """an old windmill with four big sails"""
    with b.group('WindMill'):
        n=8
        for k in range(4):
            y=9*k; R=11-1.5*k
            for i in range(n): a=math.pi*2*(i+.5)/n; b.add([(R-.6)*math.cos(a),y+4.5,(R-.6)*math.sin(a)],[2*R*math.tan(math.pi/n)+.4,9,1.2],'plaster_white',R=turn3(0,90-math.degrees(a),0),name='MillWall')
        b.cyl(0,36.4,0,16,1,'charwood',name='MillRing',nc=1); [b.tri((8.4*math.cos(i*math.pi/4),36.8,8.4*math.sin(i*math.pi/4)),(8.4*math.cos((i+1)*math.pi/4),36.8,8.4*math.sin((i+1)*math.pi/4)),(0,46,0),'roof_brown',.4,'MillRoof') for i in range(8)]; b.box(-2,2,0,8,-11.4,-10.2,'green','MillDoor',nc=1); [b.box(-1.4,1.4,y,y+3.4,-R_-.1,-R_+.4,'glass_ext','MillWindow',nc=1) for y,R_ in((14,9.6),(24,8))]
        with b.group('Sails'),b.at(0,35,-10.4):
            b.cyl(0,0,1.6,1.4,5,'charwood','z','Axle',nc=1)
            for t in range(4):
                a=math.radians(45+90*t); c,s=math.cos(a),math.sin(a); b.rod((0,0,0),(24*c,24*s,0),.6,'charwood','SailArm',nc=1); [b.rod((u*c,u*s,-.1),(u*c-4.4*s,u*s+4.4*c,-.1),.2,'oakw','SailBar',**N) for u in range(6,25,3)]; b.quad((6*c,6*s,-.2),(24*c,24*s,-.2),(24*c-4.2*s,24*s+4.2*c,-.2),(6*c-4.2*s,6*s+4.2*c,-.2),'cream',.08,'SailCloth',mat='Fabric',**N)
def barn(b):
    """the big red barn: stalls with animals, hay up in the loft, a slide down into the straw"""
    b.start=(0,-8); w,d=60,72; H=17
    with b.group('Barn'):
        b.ceil=H; b.shell(-w/2,w/2,0,d,[(0,18,14,'arch'),(-20,5,10,'win',dict(sill=4,div=2)),(20,5,10,'win',dict(sill=4,div=2))],[(0,14,13,'arch')],[(z,4,10,'win',dict(sill=5)) for z in(14,34,56)],[(z,4,10,'win',dict(sill=5)) for z in(14,34,56)],sto='plaster_terra' if False else 'red',sti='oakw',fr='whiteboard'); b.room('Barn',-w/2+.4,w/2-.4,.4,d-.4,'oak')
        steep(b,-w/2-.4,w/2+.4,-.4,d+.4,H,22,'roof_dark','red',2,.8,'whiteboard'); [b.beam((-s*9,.2,-.6),(s*9*0+s*0,13.8,-.6),.1,.1,'whiteboard','X',**N) for s in()]
        for s in(-1,1): b.beam((s*9.4,0,-.55),(s*9.4,14.4,-.55),.8,.3,'whiteboard','DoorFrame',up=(1,0,0),**N); b.box(*sorted((s*9.8,s*18.8)),.1,13.8,-1.3,-.8,'red','BarnDoor',nc=1); b.beam((s*10,.4,-1.4),(s*18.6,13.6,-1.4),.2,.8,'whiteboard','DoorCross',up=(0,0,1),**N); b.beam((s*10,13.6,-1.4),(s*18.6,.4,-1.4),.2,.8,'whiteboard','DoorCross',up=(0,0,1),**N)
        b.box(-9.8,9.8,14,14.8,-.7,-.4,'whiteboard','DoorFrame',nc=1); b.cyl(0,27,-.7,6,.4,'whiteboard','z','RoundWindow',nc=1); b.cyl(0,27,-.8,5,.3,'glass_ext','z','RoundWindow',nc=1); b.sign(0,20,-.7,26,3,'SUNNY FARM',st='red',color='#ffffff',d=.1)
        [b.box(x-.6,x+.6,0,H,z-.6,z+.6,'oakw','BarnPost') for x in(-13,13) for z in(18,36,54)]; [b.beam((-w/2+.6,H-.6,z),(w/2-.6,H-.6,z),1,1,'oakw','BarnBeam',nc=1) for z in(18,54)]
        for s,L in((-1,(('Clover',cow),('Billy',goat),('Hops',rabbit))),(1,(('Star',lambda k,n:zebra(k,n,0,16,'fur_brown','fur_brown','Pony')),('Meg',sheep),('Peep',chicken)))):
            for i,(nm,fn) in enumerate(L): z=9+18*i; [b.box(*sorted((s*13.2,s*(w/2-.5))),0,4,q-.25,q+.25,'oakw','StallWall') for q in(z-8.6,z+8.6)]; b.box(*sorted((s*13.2,s*13.7)),0,4,z-8.4,z-3,'oakw','StallGate'); b.box(*sorted((s*13.7,s*(w/2-.5))),.0,.12,z-8.3,z+8.3,'straw','StallStraw',nc=1); P(b,s*21,z,'R' if s<0 else 'L',fn,nm)
        # the loft at the back with hay, a ladder stair and a slide
        b.box(-w/2+.5,w/2-.5,H-5,H-4.4,54,d-.5,'oakw','LoftFloor') if False else None; L0=12; b.box(-w/2+.5,-7,L0-.6,L0,55,d-.5,'oakw','LoftFloor'); b.box(7,w/2-.5,L0-.6,L0,55,d-.5,'oakw','LoftFloor'); b.box(-7,7,14,14.6,60,d-.5,'oakw','LoftBridge') if False else b.box(-7,7,L0-.6,L0,55,59,'oakw','LoftBridge')
        with b.at(-w/2+.6,0,38,'F'): b.stairs(4.6,12,1.42,1,'oakw','R')
        b.rail('x',55.2,-w/2+5.6,-9.4,3.4,L0,'glass_rail' if False else 'white','oakw'); b.rail('x',55.2,-3,3,3.4,L0,'white','oakw'); b.rail('x',55.2,12,w/2-.6,3.4,L0,'white','oakw')
        [hay(b,x,L0+2*k,z,0) for x in(16,20.4,24.8) for z in(62,65,68) for k in range(1+(x>20)+(z>66))]; [hay(b,x,L0,z,90) for x in(-24,-20) for z in(64,69)]
        b.slope(8.4,11.4,55,L0,37,.9,.3,'steel','HaySlide'); [b.slope(x-.15,x+.15,55,L0+.9,37,1.8,1.6,'red','SlideSide',nc=0) for x in(8.3,11.5)]; b.box(5.6,14.2,0,1.2,30,37,'straw','HayPile'); b.box(-6,6,0,.1,20,50,'straw','FloorStraw',nc=1)
        npc(b,-6,30,'R','Old Emil','Stable hand',['Ponies bite. Goats eat hats. Rabbits plan things.'],'#77543f'); [b.downlight(x,z,r=30) if False else None for x in(0,) for z in(20,)]; [P(b,0,z,'F',barnlamp,y=H) for z in(18,54)]
def barnlamp(b): b.rod((0,0,0),(0,-3,0),.1,'dark','LampRope',**N); b.cyl(0,-3.6,0,3,1.2,'green',name='LampShade',nc=1); b.cyl(0,-4.2,0,2,.2,'neon',name='LampGlow',nc=1,light=[40,1.1])
def farmhouse(b): b.start=(0,4); family(b,FP[0],7)
def greenhouse(b):
    """three glass houses in a row with tomatoes, strawberries, flowers"""
    b.start=(0,-6); W=22; d=56
    for k in(-1,0,1):
        with b.group('GreenHouse'),b.at(k*28,0,0):
            b.room('Green house',-W/2,W/2,0,d,'soil'); b.box(-2,2,0,.06,0,d,'paving','GreenPath',nc=1)
            for s in(-1,1): b.box(s*W/2-.1,s*W/2+.1,0,8,0,d,'glass_ext','GreenGlass',tr=.62); b.slope(0,d,0,0,1,1,.1,'glass','x') if False else None; b.quad((s*(W/2+.2),7.9,-.2),(s*(W/2+.2),7.9,d+.2),(0,14,d+.2),(0,14,-.2),'glass_ext',.12,'GreenRoof',tr=.62); [b.box(s*W/2-.2,s*W/2+.2,0,8,z-.15,z+.15,'whiteboard','GreenPost',nc=1) for z in range(0,d+1,8)]; [b.beam((s*W/2,8,z),(0,14.1,z),.3,.3,'whiteboard','GreenBar',**N) for z in range(0,d+1,8)]
            b.box(-.2,.2,14,14.4,0,d,'whiteboard','GreenBar',nc=1)
            for z,s in((0,-1),(d,1)): [b.box(*sorted((q*3,q*W/2)),0,8,z-.1,z+.1,'glass_ext','GreenGlass',tr=.62) for q in(-1,1)]; b.tri((-W/2,8,z),(W/2,8,z),(0,14,z),'glass_ext',.1,'GreenGlass',tr=.62); b.box(-3,3,8,8.4,z-.2,z+.2,'whiteboard','GreenBar',nc=1); [b.box(q*3-.2,q*3+.2,0,8,z-.2,z+.2,'whiteboard','GreenPost') for q in(-1,1)]
            r=random.Random(k+5); it,c=(('Tomato','red'),('Fruit cup','petal_red'),('Sunflower','petal_yellow'))[k+1]
            for s in(-1,1):
                b.box(*sorted((s*4,s*10)),0,1.8,3,d-3,'oakw','GrowBox'); b.box(*sorted((s*4.2,s*9.8)),1.8,1.95,3.2,d-3.2,'soil','GrowSoil',nc=1)
                for j in range(12): z=5+4.1*j; b.oval(s*7,3.6,z,4,3.6,3,'leaf','GrowLeaves',hx=r.choice(('#5f9a4a','#6faa52','#558f45')),noq=1); [b.ball(s*7+r.uniform(-1.8,1.8),r.uniform(2.8,5),z+r.uniform(-1.4,1.4),.6 if it!='Sunflower' else 1.2,c,name='Fruit',**(dict(nc=1,use='take',ua=dict(Item=it)) if q==0 and j%5==2 else N)) for q in range(3)]
VILLAGE=Region('GreenValley','Green Valley',PAD[:4],12,'#a8d98a','#b4d98f',[('village','Valley Streets',0,0,'F',12),('vi_hall','Valley Town Hall',-1912,2093,'R',12),('vi_inn','Sleeping Fox Inn',-1990,2134,'B',12),('vi_mill','Water Mill',-1722,2012,'L',12) if False else ('vi_mill','Water Mill',-1722,2030,'B',12),('vi_r1','Timber Row',-1774,1990,'L',12) if False else ('vi_r1','Timber Row',-1774,1982,'L',12),('vi_r2','Market Row',-1774,2242,'L',12),('vi_r3','Fiddler Row',-1884,2186,'F',12)],{'Valley Town Hall':'TOWN HALL','Sleeping Fox Inn':'INN','Water Mill':'MILL','Timber Row':'SHOPS','Market Row':'SHOPS','Fiddler Row':'SHOPS'},{'Valley Town Hall':'#f0c060','Sleeping Fox Inn':'#e08a75'})
FARM=Region('SunnyFarm','Sunny Farm',FPAD[:4],8,'#f0c85a','#c9dc8c',[('farm','Farm Land',0,0,'F',8),('fa_barn','Red Barn',-1160,1446,'F',8),('fa_house','Farm House',-1048,1352,'L',8) if False else ('fa_house','Farm House',-960,1338,'F',8),('fa_green','Green Houses',-1110,1540,'F',8)],{'Red Barn':'BARN','Farm House':'HOUSE','Green Houses':'GREEN HOUSES'},{'Red Barn':'#e0665a'})
REGIONS=[VILLAGE,FARM]
