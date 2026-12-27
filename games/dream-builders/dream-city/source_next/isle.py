"""Palm Island, far out in the sea: a village of straw bungalows, an open beach house with juice and grilled fish, a lagoon pool, torches, a volleyball field, kayaks and the ferry landing."""
from bits import *
from bayprops import hut,parasol,sunset,lifebuoy,telescope
from hills import hammock_,canoe
from houses import bedroom
from craft import boat
from peak import bulbs_
PAD=(2120,2380,1370,1630,4); Y=PAD[4]
def tiki(b,h=7):
    """a bamboo torch with a small warm flame"""
    b.cyl(0,h/2-.6,0,.36,h+1.2,'bread',name='TorchPole',nc=1); [b.cyl(0,y,0,.44,.12,'rope',name='TorchRope',**N) for y in(2,4)]; b.cyl(0,h+.2,0,1.0,1.0,'walnut',name='TorchBowl',nc=1); b.oval(0,h+1.4,0,.7,1.6,.7,'neon_amber','Flame',light=[18,.8],tag='DreamNight')
def straw(b,x0,x1,z0,z1,y,h,seed=1,over=2.6):
    """a thick straw roof with a ridge and a rough lower edge"""
    r=random.Random(seed); zc=(z0+z1)/2
    for q in(-1,1):
        ze=(z0-over) if q<0 else (z1+over); L=abs(ze-zc); yb=y-over*h/(L-over) if L>over else y
        a=(ze,yb,zc,y+h) if q<0 else (zc,y+h,ze,yb); b.slope(x0-over,x1+over,a[0],a[1],a[2],a[3],.7,'straw','StrawRoof')
        for k in range(3):
            t=.04+.32*k; z_=ze+(zc-ze)*t; y_=yb+(y+h-yb)*t+.34; n=round((x1-x0+2*over)/2.4)
            for i in range(n): u=(x1-x0+2*over)/n; x=x0-over+u*i; dz=(zc-ze)*.30; b.slope(x+.05,x+u-.05,*((z_-.4*q*-1*0+r.uniform(-.3,.1)*-q,y_,z_+dz,y_+(y+h-yb)*.30) if q<0 else (z_+dz,y_+(y+h-yb)*.30,z_+r.uniform(-.1,.3),y_)),.24,'straw','StrawLayer',nc=1,noq=1,hx=tint(STY['straw']['hex'],r.uniform(.84,1.08)))
    b.cyl((x0+x1)/2,y+h+.3,zc,1.5,x1-x0+2*over+.6,'straw','x','StrawRidge',nc=1); [b.cyl(x0-over+3+(x1-x0+2*over-6)*i/5,y+h+.3,zc,1.62,.3,'rope','x','RidgeRope',**N) for i in range(6)]
def isle(b):
    b.start=(2180,1500); T=Town(b,'PalmIsland',PAD,seed=81,pave='sandstone',walk=0); r=T.r; G=-.1; Yh=lambda x,z:wh(x,z)-Y
    T.square(2196,2300,1488,1512,'sandstone','Plaza'); T.square(2236,2262,1512,1580,'sandstone','Plaza'); T.square(2160,2330,1572,1584,'sandstone','Plaza'); T.square(2196,2304,1430,1488,'deck','Plaza') if False else None
    pool=(2216,2280,1440,1480); T.holes.append((*pool,-4,10)); T.holes.append((2196,2300,1424,1440,Y-.36,10)); T.holes.append((2196,2216,1440,1488,Y-.36,10)); T.holes.append((2280,2300,1440,1488,Y-.36,10)); T.lawn(2120,2380,1370,1630)
    T.build(trees=0,lamps=0,signals=False,zebras=False,kerb=False,puddles=False)
    with b.group('Lagoon'):
        w=b.water(pool[0],pool[1],-8,0,pool[2],pool[3]); w['ua']=dict(Level=Y-.9); rr=random.Random(4)
        for i in range(44):
            t=i/44; L=2*(64+40); d=t*L; x,z=(pool[0]+d,pool[2]) if d<64 else (pool[1],pool[2]+d-64) if d<104 else (pool[1]-(d-104),pool[3]) if d<168 else (pool[0],pool[3]-(d-168)); s=rr.uniform(2.4,4.4)
            if abs(z-pool[3])<.1 and 2240<x<2256: continue
            b.oval(x,-.6,z,s*1.2,s*.7,s,'rock','LagoonRock',nc=0,hx=rr.choice(('#a59a86','#93897a','#b3a68f')))
        b.box(2241,2255,-1.0,-.06,1474,1488,'deck','PoolDeck'); b.box(2243,2253,-2.2,-1.6,1470,1474,'deck','PoolStep'); b.box(2243,2253,-3.4,-2.8,1466,1470,'deck','PoolStep'); P(b,2262,1486,'F',parasol,'coral'); [P(b,x,1485,'B',lounger,c,y=-.3) for x,c in((2224,'coral'),(2230,'aqua'),(2266,'coral'),(2272,'aqua'))]; P(b,2227,1486,'F',parasol,'teal')
        # a rock with a waterfall at the far side
        for i,(x,y,z,s) in enumerate(((2248,0,1436,13),(2240,-.6,1437,9),(2257,-.4,1436,10),(2248,5,1434,8),(2243,3,1433,7),(2254,3.4,1433,7))): b.oval(x,y+1,z,s,s*.8,s*.7,'rock','FallRock',nc=0,hx=('#a59a86','#93897a','#b3a68f')[i%3])
        b.quad((2245.6,8.2,1437.6),(2250.4,8.2,1437.6),(2251,-1,1441.4),(2245,-1,1441.4),'water_clear',.2,'FallWater',nc=1); b.box(2245,2251,-1.0,-.7,1440.6,1443.4,'whiteboard','FallFoam',nc=1,tr=.5)
    with b.group('Torches'): [P(b,x,z,'F',tiki,y=-.3) for x,z in((2196,1486),(2196,1514),(2230,1516),(2268,1516),(2300,1486),(2300,1514),(2232,1568),(2266,1568),(2164,1568),(2326,1568),(2212,1436),(2284,1436))]
    with b.group('IslandSquare'):
        P(b,2288,1544,'F',campfire,8,7,y=-.3); [bulbs_(b,(x,7.6,1516),(u,7.6,1516),9,1.6) for x,u in((2196,2230),(2268,2300))]; P(b,2206,1500,'R',signpost,(('Ferry',270),('Beach house',90),('Bungalows',180),('Lagoon',0)),y=G); P(b,2186,1520,'F',welcome,'PALM ISLAND','barefoot is best',26,y=-.32)
        P(b,2212,1526,'F',hut,12,8,'ISLAND ICE','Coconut juice|Mango ice cream|Lemon ice','Ice hut','coral',('Moana','Ice maker',['Lemon ice wakes you up. Coconut makes you nap.','Shoes? What are shoes?'],'#e8694a'),y=-.3); [P(b,x,z,'F',hammock_,y=-.3) for x,z in((2304,1590),(2330,1600),(2150,1532))]
    with b.group('Volleyball'),b.at(2170,-.3,1424):                       # a net on sand
        b.box(-20,20,-.3,.02,-12,12,'sand','SandField'); [b.cyl(0,4,z,.4,8,'oakw',name='NetPost') for z in(-12,12)]; b.box(-.06,.06,4.4,7.4,-12,12,'whiteboard','Net',nc=1,tr=.55,mat='Fabric'); [b.box(-.1,.1,y,y+.2,-12,12,c,'NetBand',**N) for y,c in((7.3,'coral'),(4.4,'coral'))]; [b.box(*q,.02,.06,*z,'coral','FieldLine',**N) for q,z in(((-20,20),(-12,-11.7)),((-20,20),(11.7,12)),((-20,-19.7),(-12,12)),((19.7,20),(-12,12)))]; b.ball(6,1.1,3,1.5,'petal_yellow',name='BeachBall',nc=1,use='take',ua=dict(Item='Football'))
    # the west beach: the walk from the square to the ferry landing
    with b.group('BeachWalk'):
        X=[2120-10*i for i in range(16)]
        for u,v in zip(X,X[1:]): b.beam((u,Yh(u,1500)+.35,1500),(v,Yh(v,1500)+.35,1500),9,.5,'deck','BeachWalk')
        for i,x in enumerate(X[1::3]): [P(b,x,1500+q*6.6,'F',tiki,6,y=Yh(x,1500+q*6.6)) for q in((-1,1) if i%2 else (1,-1))[:1]]
    with b.group('FerryLanding'):
        L=-2.7-Y; b.box(1946,1972,-4.4,-4.0,1494,1506,'deck','LandingDeck'); [b.box(1946-1.3*(i+1),1946-1.3*i,-4.4-.9*(i+1),-4.0-.9*(i+1)+.0,1495,1505,'deck','LandingStep') for i in range(3)]; b.box(1930,1944,L-.6,L,1470,1530,'deck','Pontoon'); [b.cyl(x,-9,z,1.1,13,'trunk',name='PontoonPost') for x in(1931,1943) for z in(1471,1490,1510,1529)]; [b.cyl(1929.6,L-.6,z,1.6,3,'tyre','z','Fender',nc=1) for z in(1476,1488,1512,1524)]; P(b,1932.4,1506,'R',ticket,'PortFerry',2,'Dream Port Ferry','Get on','teal',16,y=L); getoff(b,'PortFerry',2,'Palm Island',1938,1496,L); P(b,1941,1480,'L',parkbench,y=L); P(b,1941,1520,'L',parkbench,y=L); P(b,1935,1474,'F',lifebuoy,y=L); [b.rail('z',1943.8,a,c,3.4,L) for a,c in((1470,1494),(1506,1530))]; P(b,1936,1527,'B',telescope,'Dream Port',y=L)
        for i,(z,c) in enumerate(((1540,'coral'),(1552,'petal_yellow'))):
            with b.at(1934,-2*Y,z,'R'): canoe(b,c,'Kayak')
        with b.at(1934,-2*Y,1454,'R'): boat(b,'speed','paint_white','teal')
    with b.group('BeachBeds'):
        for i in range(7):
            x,z=2032,1418+22*i
            if 1488<z<1512: continue
            y=Yh(x,z); P(b,x-4,z-3,'L',lounger,('coral','aqua','petal_yellow')[i%3],y=y); P(b,x-4,z+3,'L',lounger,('coral','aqua','petal_yellow')[i%3],y=y); P(b,x+1,z,'F',parasol,('coral','teal','mustard')[i%3],y=y-.2)
    with b.group('SurfPlace'):
        x,z=2050,1590; y=Yh(x,z); [b.box(x+q*5-.2,x+q*5+.2,y-1,y+4.4,z-.2,z+.2,'oakw','SurfRack') for q in(-1,1)]; b.rod((x-5,y+3.6,z),(x+5,y+3.6,z),.3,'oakw','SurfRack',nc=1); [b.oval(x-4+1.6*i,y+3.6,z-.7,1.4,7.4,.3,('coral','teal','petal_yellow','navy','petal_pink','mint')[i],'Surfboard',**(dict(use='take',ua=dict(Item='Surfboard')) if i==2 else {})) for i in range(6)]
    with b.group('People'): [npc(b,x,z,f,n,ro,l,c,y=y) for x,z,f,n,ro,l,c,y in((2192,1494,'L','Kai','Island host',['Aloha and hello! Take off your watch, the sun knows the time.','The ferry comes every two minutes. Island minutes.'],'#e8694a',G),(2276,1552,'L','Noa','Musician',['La la la ... I forgot the second verse. Here is the first one again.'],'#5a9fd4',-.3),(1938,1510,'L','Captain Joe','Ferry captain',['The ferry to Dream Port stops right here.','I counted the waves. Many.'],'#2c3e5c',-2.7-Y))]
    kinds=('Palm1','Palm2','Bush1','Palm1','Flowers1','Fern1')
    busy=[(2192,2304,1420,1520),(2230,2268,1510,1584),(2136,2360,1560,1612),(2146,2194,1408,1440),(2200,2226,1518,1536),(2276,2300,1532,1556),(2140,2160,1526,1540),(2296,2342,1584,1606),(2170,2204,1510,1530),(2300,2350,1470,1524),(2120,2196,1492,1508)]
    for i in range(110):
        x,z=r.uniform(2124,2376),r.uniform(1374,1626)
        if any(q[0]-2<x<q[1]+2 and q[2]-2<z<q[3]+2 for q in busy): continue
        T.plant(kinds[i%6],x,z)
    for i in range(46):                                                  # palms and shells down on the beach
        a=r.uniform(0,6.28); R=r.uniform(176,250); x,z=2250+R*math.cos(a),1500+R*math.sin(a)*.95
        if wh(x,z)<.4 or abs(z-1500)<14 or(2020<x<2060 and 1400<z<1600): continue
        T.plant(('Palm1','Palm2','Shells1','Driftwood1','Shells2')[i%5],x,z,y=Yh(x,z)-.1)
    T.places=[('Ferry Landing','FERRY',1950,1500,(1928,1946,1468,1532),'#8fd0e8'),('Lagoon','LAGOON',2248,1492,(2216,2280,1440,1480),'#7fd8e0')]
    T.save()
def bungalow(b,c,num):
    """a wooden bungalow on short posts with a straw roof, a porch with a swing bed, one room and a bathroom"""
    b.start=(0,-14); w,d=24,22; W=dict(sto='bread',sti='walnut_floor',fr='charwood'); r=random.Random(num)
    with b.group('Bungalow'):
        b.ceil=11; b.box(-w/2-.4,w/2+.4,-.9,-.02,-9,d+.4,'deck','Porch'); [b.cyl(x,-1.2,z,1,1.6,'trunk',name='ShortPost') for x in(-w/2,0,w/2) for z in(-8.4,6,d)]
        b.shell(-w/2,w/2,0,d,[(-6.4,7,9,'win',dict(sill=2.2,div=2)),(2.4,6,9,'slide'),(9,3,9,'win',dict(sill=2.2,div=1))],[(-7,6,8.6,'win',dict(sill=3,div=2)),(8,4,8.6,'win',dict(sill=5.4,div=1))],[(8,7,8.6,'win',dict(sill=3,div=2))],[(6,6,8.6,'win',dict(sill=3,div=2))],**W)
        b.room('Room',-w/2+.4,w/2-.4,.4,d-8.4,'walnut_floor',rec=True) if False else None
        b.room('Bedroom',-w/2+.4,3.8,.4,d-.4,'walnut_floor'); b.room('Living corner',3.8,w/2-.4,.4,12.8,'walnut_floor'); b.room('Bathroom',4.3,w/2-.4,13.3,d-.4,'ctile_mint'); b.wall('x',13,4,w/2-.5,[(7.4,4,8.6,'door',dict(st='teal'))],st='walnut_floor'); b.wall('z',4,13.2,d-.5,st='walnut_floor'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=11.4,st='oak'); straw(b,-w/2,w/2,-7,d,11.6,8,num)
        [b.cyl(x,5.4,-8.2,.7,12.4,'bread',name='PorchPost') for x in(-w/2+.4,-3,w/2-.4)]; b.rail('x',-8.7,-w/2,-3.4,3,-.02) if False else None; b.box(-w/2,w/2,11.2,11.8,-8.5,-7.9,'bread','PorchBeam',nc=1)
        bedroom(b,-4.6,d-.6,'F',dict(bed=c,acc='cream',wood='oakw'),6.4); P(b,-w/2+.6,9,'R',desk,5,'oakw'); P(b,9.4,9.8,'L',sofa,6,'linen',c); P(b,-1.6,1.0,'B',lambda q:curtain(q,4,'linen')) if False else None; P(b,-3.6,10,'F',rug,10,7,'cream',c); b.rod((-4,11.2,8),(-4,9.8,8),.08,'rope','LampRope',**N); b.ball(-4,9.2,8,1.6,'neon',name='Shade',nc=1,light=[24,.8],use='lamp'); b.rod((8,11.2,6),(8,9.8,6),.08,'rope','LampRope',**N); b.ball(8,9.3,6,1.3,'neon',name='Shade',nc=1,light=[18,.6],use='lamp')
        P(b,11.2,17.4,'L',vanity,4,1,'oakw'); P(b,5.0+1.0,d-.7,'F',toilet); P(b,9.4,d-.6,'F',shower,3.4,3.4); b.downlight(8,17.4,10.8,14,.7)
        with b.group('SwingBed'),b.at(-7.4,0,-4.4): [b.rod((sx*2.7,11.2,sz*1.3),(sx*2.7,1.8,sz*1.3),.12,'rope','SwingRope',**N) for sx in(-1,1) for sz in(-1,1)]; b.box(-3,3,1.4,1.8,-1.6,1.6,'oakw','SwingBedFrame',nc=1); b.box(-2.8,2.8,1.8,2.4,-1.5,1.5,'linen','SwingCushion',nc=1,mat='Fabric'); [b.oval(s*2.2,2.8,.6,1.1,1.0,1.6,c,'Pillow') for s in(-1,1)]; [b.box(-.4+s*1.2-.6,-.4+s*1.2+1.4,2.4,2.52,-1.2,.6,'linen','Seat',seat=1,nc=1,tr=1) for s in(-1,1)]
        P(b,10.6,-1.4,'F',plant,4.2); b.sign(6.6,9.9,-.12,3,1.5,str(num),st='oakw',color='#4a2f1a',d=.1); b.box(-1,6,-1.6,-.5,-11,-9,'deck','PorchStep'); b.box(-1,6,-1.6,-1.0,-12.6,-11,'deck','PorchStep')
def is_b1(b): bungalow(b,'coral',1)
def is_b2(b): bungalow(b,'teal',2)
def is_b3(b): bungalow(b,'mustard',3)
def is_b4(b): bungalow(b,'sage',4)
def is_bar(b):
    """Coconut House: an open house with a straw roof, a long bamboo counter, tables, a small stage"""
    b.start=(0,-10); w,d=48,34
    with b.group('CoconutHouse'):
        b.box(-w/2,w/2,-.6,0,0,d,'deck','HouseFloor'); b.rooms.append(dict(n='/'.join(b.path+['Beach house']),x=sorted((b.pt(-w/2+1,0,0)[0],b.pt(w/2-1,0,0)[0])),z=sorted((b.pt(0,0,1)[2],b.pt(0,0,d-1)[2])),y=b.pt(0,0,0)[1],area=(w-2)*(d-2)))
        for x in(-w/2+1,-8,8,w/2-1):
            for z in(1.2,d/2,d-1.2):
                if z==d/2 and abs(x)<w/2-2: continue
                b.cyl(x,6,z,1.1,12,'bread',name='BambooPost'); [b.cyl(x,y,z,1.2,.2,'rope',name='PostRope',**N) for y in(2,5,8)]
        [b.cyl(0,12,z,.8,w,'bread','x','BambooBeam',nc=1) for z in(1.2,d-1.2)]; [b.cyl(x,12,d/2,.8,d,'bread','z','BambooBeam',nc=1) for x in(-w/2+1,-8,8,w/2-1)]; straw(b,-w/2,w/2,0,d,12.6,11,5,3)
        P(b,-7,d-1.6,'F',cafecounter,22,'Coconut juice|Mango juice|Berry smoothie|Lemonade','Fruit cup|Watermelon|Cake','bread','oakw','JUICE',None,('Lani','Juice maker',['Shake, shake, pour. Coconut, please do not roll away!','The blue one is berry. It turns your tongue blue too.'],'#3aa8b0')); P(b,14,d-2,'F',lambda q:grill(q)); npc(b,14,d-3.2 if False else d-1.0,'F','Big Tom','Grill cook',['Fresh from the sea, straight on the grill.','Shrimps hop if you do not watch them.'],'#cf4a3d')
        for x,z in((-17,8),(-5,8),(7,8),(-17,19),(18,10)): P(b,x,z,'F',ctable,4,('coral','aqua','mustard','sage','teal')[(int(x)+17)%5],'oakw',3.4,'black',1)
        [(b.rod((x,17,z),(x,10.6,z),.08,'rope','LampRope',**N),b.oval(x,9.8,z,2.6,1.8,2.6,'bread','BasketLamp'),b.ball(x,9.6,z,1,'neon',name='Shade',nc=1,light=[26,.8],use='lamp')) for x in(-14,0,14) for z in(9,20)]; b.sign(0,12.6,-.9,22,2.4,'COCONUT HOUSE',st='oakw',color='#4a2f1a',d=.3)
        with b.group('SmallStage'): b.box(12,22,0,1,15.4,22,'walnut_floor','StageFloor'); P(b,17,19.6,'F',drums,y=1)
def grill(b):
    b.box(-5,5,0,3,-1.4,1.4,'stone','GrillBase'); b.box(-4.6,4.6,3,3.15,-1.2,1.2,'dark','GrillBox',nc=1); b.box(-4.4,4.4,3.1,3.2,-1.0,1.0,'neon_amber','Embers',nc=1,light=[14,.6],hx='#ff7a30'); [b.box(-4.5+.45*i,-4.4+.45*i,3.4,3.46,-1.2,1.2,'steel','GrillBar',**N) for i in range(21)]; [b.oval(-3.6+1.2*i,3.62,(-.5,.4)[i%2],.9,.26,.5,('orange','coral','mustard')[i%3],'GrillFood') for i in range(7)]; b.box(3.2,4.8,3.4,4.4,-1.3,.4,'neon_amber','GrillPlate',nc=1,tr=1,use='order',ua=dict(Items='Grilled fish|Shrimps|Grilled corn|Kebab',What='Beach grill')); b.box(-5.2,5.2,2.9,3.1,-1.7,-1.4,'oakw','GrillShelf',nc=1)
ISLE=Region('PalmIsland','Palm Island',PAD[:4],Y,'#6fc7d9','#a8d68a',[('isle','Palm Island',0,0,'F',Y),('is_bar','Coconut House',2326,1498,'L',Y),('is_b1','Bungalow 1',2176,1592,'F',Y),('is_b2','Bungalow 2',2214,1592,'F',Y),('is_b3','Bungalow 3',2288,1592 if False else 1590,'F',Y),('is_b4','Bungalow 4',2322,1592,'F',Y)],{'Coconut House':'JUICE','Bungalow 1':'HUT 1','Bungalow 2':'HUT 2','Bungalow 3':'HUT 3','Bungalow 4':'HUT 4'},{'Coconut House':'#f0b070'})
REGIONS=[ISLE]
