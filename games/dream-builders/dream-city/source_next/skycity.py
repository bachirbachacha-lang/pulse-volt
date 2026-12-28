"""Skyline City: boulevard, avenue, side streets, squares, a park with a lake, rows of houses with shops, parked cars and people. The ten towers are sets of their own (skyline.py)."""
from towns import *
from highstreet import *
from vehicles import car,van,bus
from bayprops import telescope,parasol,sunset
from streets import cart
import skyline as K
Y=4
PAD=(-440,720,-2090,-1150,4)
TOWERS=[('sk_crystal','Crystal Tower',-22,-1722,'B'),('sk_spiral','Spiral Tower',-22,-1520,'F'),('sk_garden','Garden Tower',-306,-1516,'F'),('sk_gate','Sunrise Gate',278,-1712,'B'),('sk_pearl','Pearl Tower',576,-1716,'B'),('sk_net','Net Tower',278,-1516,'F'),('sk_gold','Golden Hour Tower',-306,-1720,'B'),('sk_blocks','Stack Tower',278,-1924,'B'),('sk_wave','Wave House',-306,-1920,'B'),('sk_sail','Sail Tower',576,-1516,'F')]
W=lambda w,n,wall,trim,k,shop,name,c,seed,**q:dict(w=w,n=n,wall=wall,trim=trim,k=k,shop=shop,name=name,c=c,seed=seed,**q)
# rows of houses with real shops on the ground: x and z of the middle of the front line, the way they look, the houses
ROWS=[
 (-265,-1383,'F',[W(28,5,'brick','stone',0,noodles,'NOODLE HOUSE','red',1),W(30,6,'plaster_yellow','whiteboard',1,juice,'VITAMIN','teal',2),W(28,5,'stone','whiteboard',2,closed,'NUMBER 12','dark',3),W(30,7,'brick_sand','stone',3,music,'LOUD AND CLEAR','navyp',4),W(28,5,'plaster_blue','whiteboard',1,candy,'SUGAR RUSH','coral',5)]),
 (-22,-1383,'F',[W(32,6,'brick_grey','whiteboard',2,gym,'IRON CLOUD','dark',6,sc='#ffd257'),W(30,5,'plaster_white','oakw',1,salon,'CURLS','coral',7),W(30,7,'sandstone','stone',3,gadgets,'GADGET LAB','navyp',8),W(32,5,'brick','stone',0,pets,'PAWS UP','teal',9),W(30,6,'plaster_terra','whiteboard',1,grocer,'CORNER SHOP','leaf',10)]),
 (278,-1383,'F',[W(30,6,'plaster_green','whiteboard',1,furnishings,'SOFA SO GOOD','oakw',11),W(34,7,'brick_white','stone',0,arcadehall,'NEON NIGHTS','charwood',12,sc='#ff9d3c'),W(30,5,'stone','whiteboard',2,sports,'GAME ON','court_blue',13),W(28,6,'plaster_pink','whiteboard',3,juice,'PEACH BAR','coral',14),W(30,5,'brick_sand','stone',0,closed,'NUMBER 40','dark',15)]),
 (556,-1383,'F',[W(30,7,'brick_grey','stone',3,noodles,'RED LANTERN','red',16),W(30,5,'plaster_sand','whiteboard',1,closed,'NUMBER 52','dark',17),W(30,6,'plaster_lilac','whiteboard',1,candy,'LOLLY LANE','purple',18),W(30,5,'brick','stone',0,gadgets,'BYTE SIZE','dark',19)]),
 (-22,-1876,'B',[W(30,6,'sandstone','stone',0,sports,'SKY SPORTS','court_blue',20),W(30,8,'brick_white','whiteboard',1,closed,'NUMBER 7','dark',21),W(34,6,'plaster_blue','whiteboard',3,arcadehall,'PIXEL LOFT','charwood',22,sc='#ff9d3c'),W(30,7,'brick','stone',0,salon,'SHEAR JOY','aqua',23),W(28,5,'plaster_yellow','whiteboard',1,grocer,'NIGHT SHOP','leaf',24)]),
 (556,-1876,'B',[W(30,5,'plaster_terra','whiteboard',1,pets,'FLUFFY','teal',25),W(30,7,'stone','whiteboard',2,closed,'NUMBER 60','dark',26),W(32,6,'brick_sand','stone',3,gym,'FIT FACTORY','dark',27),W(30,8,'plaster_white','oakw',1,furnishings,'NAP TIME','oakw',28)]),
]
ROWNAME=[('Music Row','MUSIC'),('Gadget Row','GADGETS'),('Neon Row','NEON'),('Lantern Row','LANTERN'),('Pixel Row','PIXEL'),('Cosy Row','COSY')]
TOWN='SkylineCity'
REGION=dict(name='Skyline City',edge=PAD[:4],y=4,colour='#8fb8de',ground='#9fc98a')
SETS=[('skycity','Skyline Streets',0,0,'F',4)]+[(f,n,x,z,w,4) for f,n,x,z,w in TOWERS]+[('sk_row%d'%(i+1),ROWNAME[i][0],x,z,w,4) for i,(x,z,w,_) in enumerate(ROWS)]
SHORT={'Crystal Tower':'CRYSTAL','Spiral Tower':'SPIRAL','Garden Tower':'GARDEN','Sunrise Gate':'GATE','Pearl Tower':'PEARL','Net Tower':'NET','Golden Hour Tower':'GOLDEN','Stack Tower':'STACK','Wave House':'WAVE','Sail Tower':'SAIL',**dict(ROWNAME)}
COLOUR={'Crystal Tower':'#a9cdf0','Garden Tower':'#a6d98c','Sunrise Gate':'#f0c060','Golden Hour Tower':'#e6c07a','Pearl Tower':'#f1eef8','Neon Row':'#c9a3e6','Pixel Row':'#c9a3e6'}
def rowset(b,i):
    b.start=(0,-9); row(b,0,0,'F',ROWS[i][3])
def row1(b): rowset(b,0)
def row2(b): rowset(b,1)
def row3(b): rowset(b,2)
def row4(b): rowset(b,3)
def row5(b): rowset(b,4)
def row6(b): rowset(b,5)
def cityfountain(b,d=44):
    """a round fountain with three rings"""
    b.cyl(0,.5,0,d+4,1.2,'stone',name='FountainStep'); b.cyl(0,1.2,0,d,1.4,'stone_dark',name='FountainWall'); b.cyl(0,1.75,0,d-2,.4,'water',name='FountainWater',nc=1,use='fountain'); b.cyl(0,2.6,0,14,3,'stone',name='FountainBowl'); b.cyl(0,4.2,0,17,.6,'stone',name='FountainBowl'); b.cyl(0,4.55,0,15.4,.2,'water',name='FountainRing',**N); b.cyl(0,6.5,0,2.4,4,'stone',name='FountainPost',nc=1); b.cyl(0,8.6,0,7,.5,'stone',name='FountainBowl',nc=1); b.cyl(0,8.9,0,6,.2,'water',name='FountainRing',**N)
    for i in range(12): a=i*math.pi/6; b.rod((8.2*math.cos(a),4.4,8.2*math.sin(a)),(12.5*math.cos(a),1.9,12.5*math.sin(a)),.35,'water_clear','Jet',**N)
    for i in range(8): a=i*math.pi/4; b.box(-.1,.1,0,.01,-.1,.1,'neon_blue','FountainGlow',**N) if False else b.cyl(17*math.cos(a),1.99,17*math.sin(a),1.1,.12,'neon_blue',name='FountainGlow',tag='DreamNight',**N)
def city(b):
    b.start=(126,-1165); T=Town(b,'SkylineCity',PAD,seed=21); r=T.r
    T.street('x',-1620,44,-440,720,main=True); T.street('z',126,44,-1990,-1150,main=True)
    for x in(-160,420): T.street('z',x,26,-1990,-1262)
    for z in(-1400,-1850): T.street('x',z,26,-382,662)
    T.street('x',-1275,26,-382,662); T.street('z',-382-13,26,-1850-13,-1275+13); T.street('z',662+13,26,-1850-13,-1275+13)
    # plazas in front of the towers and between them
    T.square(-135,92,-1824,-1654,'paving','CitySquare'); T.square(-135,92,-1586,-1425,'cobble','CitySquare'); T.square(160,395,-1824,-1654,'paving','CitySquare'); T.square(160,395,-1586,-1425,'paving','CitySquare')
    T.square(-356,-256,-1824,-1654,'paving','CitySquare'); T.square(-356,-256,-1586,-1480,'paving','CitySquare'); T.square(526,626,-1824,-1654,'paving','CitySquare'); T.square(526,626,-1586,-1480,'paving','CitySquare')
    T.square(-356,-256,-1990,-1874,'paving','CitySquare'); T.square(228,328,-1990,-1874,'paving','CitySquare')
    T.yard(445,520,-1825,-1760); T.yard(436,445,-1800,-1782)                                             # car park next to the Pearl Tower
    T.lawn(-440,720,-2090,-1150)
    # Skyline Park: between the avenue and the street x 420, south of the houses
    PK=(172,392,-1246,-1166); T.keep+=[(100,152,-1172,-1150)]
    for q in((160,395,-1248,-1240),(160,395,-1172,-1164),(160,168,-1248,-1164),(387,395,-1248,-1164),(272,280,-1240,-1172)): T.square(*q,'sandstone','ParkPath2')
    for q in((-135,92,-1212,-1204),(-26,-18,-1248,-1160)): T.square(*q,'sandstone','ParkPath2')
    # lookout in the north: the end of the avenue with a view on the snow mountain
    T.square(86,166,-2084,-1990,'cobble','ViewSquare')
    T.build(trees=48,lamps=96,lampfn=modernlamp)
    with b.group('ParkThings'):
        for x,z in((190,-1230),(214,-1186),(240,-1226),(296,-1226),(330,-1190),(370,-1228),(360,-1184),(252,-1196)): T.plant('Oak%d'%(1+int(x)%3),x,z)
        for x,z in((200,-1206),(320,-1222),(350,-1206),(232,-1180)): T.plant('Bush%d'%(1+int(x)%2),x,z); T.plant('Flowers%d'%(1+int(z)%3),x+9,z+4)
        for x in(200,240,310,350): P(b,x,-1237.6,'B',parkbench,y=-.1); P(b,x+16,-1174.4,'F',parkbench,y=-.1)
        P(b,226,-1207,'F',slide,6,'yellow',y=-.3); P(b,306,-1206,'F',swings,3,y=-.3); P(b,338,-1220,'F',roundabout,8,y=-.3); P(b,372,-1206,'F',climb,y=-.3); P(b,276,-1206,'F',cart,'coral','Hot dog|Pretzel|Lemonade','Food cart','SNACKS',y=-.1)
        npc(b,281,-1210,'F','Paco','Snack seller',['Pretzels! Warm pretzels!'],'#f0806a',y=-.1)
    with b.group('MuseumPark'):
        for x,z in((-120,-1230),(-90,-1190),(-52,-1228),(10,-1186),(44,-1230),(76,-1190),(-70,-1172),(30,-1168)): T.plant('Birch%d'%(1+int(x)%2),x,z)
        for i,(x,z,f) in enumerate(((-100,-1216,'F'),(-60,-1216,'F'),(20,-1216,'F'),(60,-1216,'F'),(-80,-1200,'B'),(40,-1200,'B'))): P(b,x,z,f,parkbench,y=-.1)
        for i,x in enumerate((-110,-46,4,72)):
            with b.at(x,-.3,-1184): [k.__call__(b) for k in((bigball,bigarch,bigstack,bigwave)[i],)]
    with b.group('Squares2'):
        P(b,56,-1694,'F',cityfountain,26,y=-.1); [P(b,x,-1668,'B',parkbench,y=-.1) for x in(44,68)]; [P(b,x,z,'F',planter,12,4,2,y=-.1) for x in(-110,-88) for z in(-1690,-1676)]; [P(b,-99,z,'F',parkbench,y=-.1) for z in(-1690,-1676)]
        for x,z in((-120,-1810),(-120,-1770),(-120,-1730),(76,-1810),(76,-1770),(76,-1736),(-120,-1470),(-120,-1510),(76,-1470),(76,-1510),(174,-1470),(382,-1470),(174,-1790),(382,-1790),(174,-1750),(382,-1750)): T.plant('Oak%d'%(1+abs(int(z))//10%3),x,z,y=-.1); pit(b,x,z)
        for x,z in((-90,-1574),(-76,-1560),(-104,-1558),(46,-1574),(60,-1560),(74,-1574)): P(b,x,z,'F',sunset,('coral','aqua','mustard')[abs(int(x))%3],y=-.1)
        P(b,-96,-1540,'F',cart,'teal','Mango shake|Slush|Water','Food cart','COOL DRINKS',y=-.1); P(b,70,-1540,'F',cart,'mustard','Popcorn|Candy|Donut','Food cart','SWEET CART',y=-.1); npc(b,-91,-1541,'F','Zuzu','Drinks',['Cold, colder, slush!'],'#59c3cf',y=-.1); npc(b,75,-1541,'F','Popo','Sweets',['Pop pop pop!'],'#c99a3f',y=-.1)
        P(b,340,-1570,'F',P_piano_square,y=-.1); [P(b,x,-1576,'F',parkbench,y=-.1) for x in(180,206)]
        P(b,126,-2036,'F',cityfountain,26,y=-.1)
        for x,w in((96,'The snow mountain'),(126,'Dream Peak'),(156,'The deep forest')): P(b,x,-2081,'F',telescope,w,y=-.1)
        b.rail('x',-2083.4,86.6,165.4,3.4,-.1,top='steel'); [b.rail('z',x,-2083,-1994,3.4,-.1,top='steel') for x in(86.6,165.4)]; [P(b,x,z,'F',planter,8,3,2,y=-.1) for x in(94,158) for z in(-2004,-2060)]
    with b.group('Signs'):
        P(b,96,-1158,'B',welcome,'SKYLINE CITY','Look up!',26,y=-.3); P(b,-432,-1584,'L',welcome,'SKYLINE CITY','Look up!',22,y=-.3); P(b,712,-1656,'R',welcome,'SKYLINE CITY','Look up!',22,y=-.3)
        P(b,98,-1648,'B',signpost,(('Crystal Tower',90),('Dream City',180),('The view',0)),y=-.1); P(b,154,-1592,'F',signpost,(('Net Tower',90),('Dream City',0),('The view',180)),y=-.1)
        for x,z,f in((-60,-1594.6,'F'),(300,-1645.4,'B')): P(b,x,z,f,busstop,'SKY BUS',y=-.1)
    with b.group('Courts'):
        for x in(-22,278):                                                                               # green yards behind the rows
            for i in range(5): T.plant('Oak%d'%(1+i%3),x-60+30*i,-1320+4*(i%2)); 
            P(b,x-40,-1332,'B',parkbench,y=-.3); P(b,x+10,-1332,'B',parkbench,y=-.3); P(b,x+44,-1322,'F',swings,2,y=-.3)
        for x in(-300,540):
            for i in range(4): T.plant('Birch%d'%(1+i%2),x-40+32*i,-1322+5*(i%2))
        for x in(-22,560):
            for i in range(5): T.plant('Oak%d'%(1+i%3),x-60+30*i,-1938-5*(i%2))
            P(b,x,-1930,'B',parkbench,y=-.3)
        for i in range(26): x=-420+44*i; T.plant('Pine%d'%(1+i%3),x,-2074+r.uniform(-6,6)) if not 60<x<190 else None; T.plant('Oak%d'%(1+i%3),x+18,-2030+r.uniform(-12,12)) if not 50<x+18<200 else None
        for z in range(-1990,-1180,46): T.plant('Oak%d'%(1+abs(z)%3),-426,z) if not -1660<z<-1570 else None; T.plant('Birch%d'%(1+abs(z)%2),706,z) if not -1660<z<-1570 else None
        for i in range(11): T.plant('Oak%d'%(1+i%3),-380+22*i,-1200+14*(i%3)); T.plant('Bush%d'%(1+i%2),-372+22*i,-1222+8*(i%2)); T.plant('Oak%d'%(1+i%3),450+22*i,-1200+14*(i%3))
    with b.group('Cars'):
        for i,(x,z,t,k,p,s) in enumerate(((456,-1792,0,'saloon','paint_red','cream'),(470,-1792,0,'suv','paint_white','char'),(498,-1792,0,'sport','paint_yellow','black'),(456,-1772,180,'hatch','paint_blue','cognac'),(484,-1772,180,'pickup','paint_black','cognac'))):
            with b.at(x,-.6,z,turn=t): car(b,k if k!='sport' else 'saloon',p,s)
        [P(b,452+11*i-1,-1762.5,'F',car_space,11,18,y=-.6) for i in range(6)]; [P(b,452+11*i-1,-1822.5,'B',car_space,11,18,y=-.6) for i in range(6)]
    with b.group('People'):
        for i,(x,z,f,n,ro,l,c) in enumerate(((-60,-1660,'R','Amira','Tourist',['My neck hurts from looking up!'],'#f0806a'),(20,-1664,'L','Yusuf','Photographer',['The best picture is from the plaza at sunset.'],'#3a5a8a'),(262,-1418,'L','Mrs. Bell','Neighbour',['Forty shops and I still forget the milk.'],'#8465b5'),(240,-1418,'B','Dario','Musician',['Drop by Neon Nights. I play there on Fridays.'],'#c99a3f'),(-240,-1418,'B','Lea','Student',['Noodles again? Yes. Noodles again.'],'#7c9a76'),(520,-1418,'B','Hassan','Courier',['Floor 27 has no doorbell. Just shout.'],'#ee8a3c'),(-30,-1868,'B','Nora','Dog walker',['Have you seen a small brown dog?'],'#59c3cf'),(126,-2010,'F','Old Matteo','Star watcher',['On clear nights you can count the stars from here.'],'#5b7fb0'),(300,-1244,'F','Kim','Mum',['Five more minutes on the slide!'],'#f4c542'),(-90,-1208,'R','Elif','Art lover',['The blue one looks like my cat.'],'#a9683c'))): npc(b,x,z,f,n,ro,l,c,y=-.1)
    # the ways of the cars that drive by themselves (corner points x, z, radius)
    R8,T15=8,12
    T.routes=[('Boulevard west',[(-156,-1846,R8),(116,-1846,R8),(116,-1628,R8),(-156,-1628,R8)]),('Boulevard east',[(136,-1846,R8),(416,-1846,R8),(416,-1628,R8),(136,-1628,R8)]),('Shops west',[(-156,-1612,R8),(116,-1612,R8),(116,-1404,R8),(-156,-1404,R8)]),('Shops east',[(136,-1612,R8),(416,-1612,R8),(416,-1404,R8),(136,-1404,R8)]),('Big round',[(-391,-1854,T15),(671,-1854,T15),(671,-1271,T15),(-391,-1271,T15)])]
    T.places=[('Skyline Gate','GATE STONE',148,-1175,(86,166,-1172,-1152),'#dcd2c0'),('Skyline Park','PARK',276,-1184,(170,388,-1238,-1174),'#8fce7a'),('City Fountain','FOUNTAIN',56,-1672,(41,71,-1709,-1679),'#8fe0ea'),('The View','VIEW',126,-2062,(88,164,-2082,-1996),'#c9a3e6')]
    T.save()
def P_piano_square(b): b.cyl(0,.2,0,16,.6,'stone',name='MusicStage'); P(b,0,1,'F',piano,y=.5); [P(b,x,z,f,parkbench,y=0) for x,z,f in((-14,-6,'R'),(14,-6,'L'))]
def bigball(b): b.box(-4,4,0,1.4,-4,4,'stone_dark','ArtFoot'); b.ball(0,7,0,12,'coral',name='BigArt'); b.cyl(0,7,0,12.6,1.2,'whiteboard',name='BigArt',nc=1)
def bigarch(b): 
    b.box(-9,9,0,1.2,-3,3,'stone_dark','ArtFoot'); a=[math.pi*i/10 for i in range(11)]
    for p,q in zip(a,a[1:]): b.beam((7*math.cos(p),1.2+11*math.sin(p),0),(7*math.cos(q),1.2+11*math.sin(q),0),2,2,'mustard','BigArt')
def bigstack(b): b.box(-4,4,0,1.2,-4,4,'stone_dark','ArtFoot'); [b.add([.5*(i%2)-.2,3.2+3.9*i,0],[5.4-.5*i,3.8,5.4-.5*i],('teal','whiteboard','coral','navyp')[i],R=turn3(0,18*i,0),name='BigArt') for i in range(4)]
def bigwave(b):
    b.box(-9,9,0,1.2,-2.4,2.4,'stone_dark','ArtFoot'); f=lambda t:(-8+16*t,4+3*math.sin(t*9),0)
    for i in range(12): b.beam(f(i/12),f((i+1)/12+.01),1.6,2.4,'sky','BigArt',up=(0,0,1))
