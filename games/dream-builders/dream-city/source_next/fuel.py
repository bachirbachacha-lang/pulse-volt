"""The gas stations along the highways. Each one has four pumps under a bright roof, a shop, a garage with two bays, a car wash, air and water. Three looks: desert, forest, harbour."""
from bits import *
from vehicles import car,van
from port import hanglamp
LOOK=[dict(n='SUNNY FUEL',c='orange',c2='cream',wall='plaster_sand',trim='sandstone',sign='#ffffff',glow='neon_amber',car=('suv','paint_white'),car2=('saloon','paint_red')),
 dict(n='PINE FUEL',c='green',c2='cream',wall='walnut_floor',trim='charwood',sign='#fff3dc',glow='neon_green',car=('pickup','paint_orange'),car2=('hatch','paint_silver')),
 dict(n='BREEZE FUEL',c='teal',c2='whiteboard',wall='plaster_white',trim='zinc_dark',sign='#ffffff',glow='neon_teal',car=('hatch','paint_blue'),car2=('pickup','paint_yellow'))]
PADS=[('FuelDesert',(-1010,-850,40,160,8),46),('FuelForest',(-1560,-1400,-1990,-1870,16),50),('FuelSouth',(-600,-440,1300,1414,4),52)]
def fuelpump(b,k,no):
    """a petrol pump for cars: a screen, two hoses, the number on top. The same on both sides"""
    L=LOOK[k]
    with b.group('FuelPump'):
        b.box(-1.5,1.5,0,.5,-.95,.95,'concrete','PumpFoot'); b.box(-1.3,1.3,.5,6.2,-.75,.75,'whiteboard','PumpBody'); b.box(-1.42,1.42,6.2,7.3,-.85,.85,L['c'],'PumpHead',nc=1); b.box(-1.33,1.33,.5,1.7,-.78,.78,L['c'],'PumpSkirt',nc=1)
        for s in(-1,1):
            b.box(-1.0,1.0,4.3,5.8,s*.75,s*.85,'dark','PumpFrame',nc=1); b.box(-.85,.85,4.45,5.65,s*.84,s*.9,'neon_blue','Pump',nc=1,use='fuel',ua=dict(What='Pump %d'%no,Do='Fill up the car',Reach=10)); [b.box(-.9+.65*i,-.4+.65*i,3.5,4.0,s*.75,s*.84,c,'PumpKey',**N) for i,c in enumerate(('green','yellow','dark'))]
            for q,c in((-1,'dark'),(1,'green')): b.box(q*1.32,q*1.62,2.6,3.9,s*.1,s*.6,'dark','HoseHolder',nc=1); b.box(q*1.62,q*1.8,2.9,3.6,s*.2,s*.5,c,'HoseHandle',nc=1); p=[(q*1.7,2.9,s*.35),(q*1.95,1.2,s*.45),(q*1.75,.9,s*.75),(q*1.4,2.2,s*.8)]; [b.rod(u,v,.16,'dark','Hose',**N) for u,v in zip(p,p[1:])]
            b.sign(0,6.75,s*.86,2.4,.8,str(no),st=L['c'],color='#ffffff',d=.04) if s<0 else None
        with b.at(0,0,0,'B'): b.sign(0,6.75,-.86,2.4,.8,str(no),st=L['c'],color='#ffffff',d=.04)
def canopy(b,k):
    """the roof over the pumps with lamps and light boxes; origin: the middle of the forecourt, y 0 = the asphalt"""
    L=LOOK[k]
    with b.group('FuelRoof'):
        b.box(-26,26,15,16.6,-18,18,'whiteboard','CanopyRoof'); 
        for f in('F','B'):
            with b.at(0,0,0,f): b.box(-26.3,26.3,14.7,17.1,-18.3,-18,L['c'],'CanopyEdge',nc=1); b.box(-26.3,26.3,14.9,15.15,-18.36,-18.3,L['glow'],'CanopyGlow',nc=1,tag='DreamNight'); b.sign(0,16,-18.36,20,1.8,L['n'],st=L['c'],color=L['sign'],d=.08)
        for f in('L','R'):
            with b.at(0,0,0,f): b.box(-18.3,18.3,14.7,17.1,-26.3,-26,L['c'],'CanopyEdge',nc=1); b.box(-18.3,18.3,14.9,15.15,-26.36,-26.3,L['glow'],'CanopyGlow',nc=1,tag='DreamNight')
        for x in(-16,16):
            for z in(-10,10): b.box(x-.8,x+.8,0,15,z-.8,z+.8,'whiteboard','CanopyPost'); b.box(x-.86,x+.86,0,3.4,z-.86,z+.86,L['c'],'CanopyPostFoot',nc=1)
        for x in(-14,0,14):
            for z in(-12,0,12): b.box(x-1.6,x+1.6,14.86,15,z-1.6,z+1.6,'neon',name='CanopyLamp',nc=1,**(dict(light=[34,.8]) if (x+z)%4==0 or z==0 else {}))
    with b.group('FuelStations'):
        for i,z in enumerate((-10,10)):
            b.box(-21,21,0,.5,z-1.7,z+1.7,'concrete','PumpIsland'); [b.cyl(q*21,.25,z,3.4,.5,'concrete',name='PumpIsland') for q in(-1,1)]; [b.cyl(q*22,2,z,.5,3.2,'yellow',name='Bollard') for q in(-1,1)]; [P(b,x,z,'F',fuelpump,k,1+j+2*i,y=.5) for j,x in enumerate((-8,8))]
            P(b,-1.2,z,'F',bin,y=.5); b.box(1,2.6,.5,2.6,z-.7,z+.7,'blue','WaterBucket',nc=1); b.box(1.1,2.5,2.55,2.6,z-.6,z+.6,'water','BucketWater',**N)
def washtunnel(b,k):
    """a drive-through car wash: arches with round brushes, foam and a button at the way in; 14 wide, 34 long, drive in from the front"""
    L=LOOK[k]
    with b.group('CarWash'):
        [b.box(*sorted((s*7,s*6.4)),0,11,0,34,'whiteboard','WashWall') for s in(-1,1)]; [b.box(*sorted((s*6.36,s*6.42)),2,6,1,33,L['c'],'WashStripe',nc=1) for s in(-1,1)]; b.box(-7.4,7.4,11,12,-.4,34.4,L['c'],'WashRoof'); [b.box(-.6,.6,10.85,11,z-1.6,z+1.6,'neon',name='WashLamp',nc=1,light=[20,.8]) for z in(6,17,28)]
        for f,z in(('F',0),('B',34)):
            with b.at(0,0,z,f): b.sign(0,13.2,-.2,12,2.2,'CAR WASH',st=L['c'],color=L['sign'],d=.3); b.box(-6.4,6.4,9.8,11,-.1,.3,'rubber','WashCurtain',nc=1)
        for z in(11,23):
            for s in(-1,1):
                b.cyl(s*5.2,5.2,z,.4,9.4,'steel',name='BrushPole',nc=1); [b.add([s*5.2,4.9,z],[2.6,7.4,.34],(L['c'],'blue')[i%2],R=turn3(0,45*i,0),name='WashBrush',nc=1,noq=1,mat='Fabric') for i in range(4)]
            b.cyl(0,9.2,z+2.4,.4,12.4,'steel','x','BrushPole',nc=1); [b.box(-4.4,4.4,9.2-1.2,9.2+1.2,z+2.4-.17,z+2.4+.17,(L['c'],'blue')[i%2],'WashRoll',R=turn3(45*i,0,0),nc=1,noq=1,mat='Fabric') if False else b.add([0,9.2,z+2.4],[2.4,8.6,.34],(L['c'],'blue')[i%2],R=mul3(turn3(0,0,90),turn3(0,45*i,0)),name='WashBrush',nc=1,noq=1,mat='Fabric') for i in range(4)]
        [b.ball(s*6.2,y,z,.4,'neon_blue',name='WashNozzle',nc=1) for s in(-1,1) for y in(3,6) for z in(8,17,26)]; [b.box(-6.2,6.2,.0,.06,z-.25,z+.25,'dark','WashDrain',**N) for z in(8,17,26)]; [b.box(*sorted((s*3.6,s*3.9)),0,.28,1,33,'yellow','WashGuide',nc=1) for s in(-1,1)]
        b.spot(-.5,.5,0,.4,16.5,17.5,'WashSpot'); 
        with b.at(7.9,0,-1.2): b.box(-.35,.35,0,3.2,-.3,.3,'steel','WashPost'); b.box(-1.2,1.2,3.2,5.4,-.35,.35,L['c'],'WashPanel',use='carwash',ua=dict(What='Car wash',Do='Wash my car',Reach=24)); b.sign(0,4.3,-.36,2.2,1.9,'WASH\nSTOP IN THE MIDDLE\nTHEN PRESS',st=L['c'],color='#ffffff',d=.04)
def mul3(a,b): return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def airpost(b,c):
    with b.group('AirPost'): b.box(-.8,.8,0,4.6,-.6,.6,'whiteboard','AirBody'); b.box(-.84,.84,3.4,4.2,-.64,.64,c,'AirBand',nc=1); b.cyl(0,2.4,-.64,1,.08,'dark','z','AirDial',nc=1); b.box(-.5,.5,1.2,1.7,-.7,-.6,'neon_green','AirButton',nc=1,use='airpump',ua=dict(What='Air for the tyres',Do='Pump up the tyres',Reach=16)); [b.cyl(.95,2.6,0,1.5-.3*i,.14,'dark','x','AirHose',**N) for i in range(2)]; b.sign(0,3.8,-.65,1.5,.7,'AIR',st=c,color='#ffffff',d=.03)
def pricesign(b,k):
    L=LOOK[k]
    with b.group('FuelSign'):
        [b.box(s*4.4-.4,s*4.4+.4,0,24,-.4,.4,'zinc_dark','SignPost') for s in(-1,1)]; b.box(-5.6,5.6,-.3,1.4,-1.4,1.4,'stone','SignFoot')
        for f in('F','B'):
            with b.at(0,0,0,f): b.sign(0,21,-.45,10.4,4,L['n'],st=L['c'],color=L['sign'],d=.3); [b.sign(0,17.4-2.5*i,-.45,10.4,2.2,t,st='dark',color=c,d=.24) for i,(t,c) in enumerate((('FUEL  FREE','#ffd75e'),('POWER  FREE','#9fe8b0'),('SHOP  OPEN','#ffffff')))]; b.box(-5.2,5.2,23.2,23.6,-.5,-.3,L['glow'],'SignGlow',nc=1,tag='DreamNight')
def charger(b,c):
    with b.group('CarCharger'): b.box(-.7,.7,0,5.4,-.5,.5,'whiteboard','ChargerBody'); b.box(-.72,.72,4.4,5,-.52,.52,c,'ChargerBand',nc=1); b.box(-.45,.45,3.2,4.2,-.54,-.5,'neon_green','Pump',nc=1,use='fuel',ua=dict(What='Charger',Do='Charge the car',Reach=14)); p=[(.7,3,0),(1.2,1.4,-.2),(.9,.5,-.4),(.3,2.4,-.6)]; [b.rod(u,v,.14,'dark','Hose',**N) for u,v in zip(p,p[1:])]
def station(b,k,seed):
    name,pad,dx=PADS[k]; L=LOOK[k]; x0,x1,z0,z1,y=pad; cx=(x0+x1)/2; b.start=(cx+dx,z1-20); T=Town(b,name,pad,seed=seed,walk=0); r=T.r
    [T.street('z',cx+s*dx,30,z1-34,z1,lines=False,walk=0) for s in(-1,1)]; T.yard(cx-75,cx+75,z1-86,z1-30); T.yard(cx+11,cx+41,z1-90,z1-85); T.square(cx-40,cx+46,z1-114,z1-86,'paving','Plaza'); T.lawn(x0,x1,z0,z1)
    T.build(trees=0,lamps=0,signals=False,zebras=False)
    P(b,cx,z1-60,'F',canopy,k,y=-.6); P(b,cx-66,z1-80,'F',washtunnel,k,y=-.6); P(b,cx,z1-12,'F',pricesign,k,y=-.3); P(b,cx+50,z1-39,'L',airpost,L['c'],y=-.6)
    with b.group('Parking'): [P(b,cx+74,z1-78+12*i,'L',car_space,11,18,y=-.58) for i in range(3)]; [P(b,cx+76,z1-72+12*i,'L',charger,L['c'],y=-.3) for i in range(2)]
    with b.group('Cars'):
        with b.at(cx-8,-.6,z1-76.4,'R'): car(b,L['car'][0],L['car'][1],'cream')
        with b.at(cx+64,-.6,z1-66,'R'): car(b,L['car2'][0],L['car2'][1],'cream')
    with b.group('StationThings'): P(b,cx-34,z1-88,'B',vending,y=-.1); P(b,cx-18,z1-87.4,'B',parkbench,y=-.1); [P(b,cx+q,z1-22,'F',flowerbed,16,4,y=-.3) for q in(-14,14)]; [P(b,cx+s*24,z1-18,'F',lampstep,10,y=-.3) for s in(-1,1)]
    P(b,cx-20,z1-66,'R',lambda k_:npc(k_,0,0,'F',*(('Rami','Pump helper',['Fill up? Stop next to a pump and press the blue screen.','A clean window makes the road look new.'],'#e08a3a') if k==0 else ('Birger','Pump helper',['The mountain road is steep. Full tank first!','I saw a fox yesterday. It did not need fuel.'],'#3d7a4a') if k==1 else ('Marina','Pump helper',['Ships over there, cars over here.','Air for the tyres is on the right side.'],'#2f9a98'))),y=-.6)
    kinds=(('Palm1','Cactus1','Cactus2','DryBush1','DesertRock1'),('Pine1','Pine2','Birch1','Fern1','Rock1'),('Palm1','Palm2','Bush1','Flowers1','Bush2'))[k]
    for i in range(26):
        x,z=r.uniform(x0+4,x1-4),r.uniform(z0+4,z1-4)
        if any(q[0]-4<x<q[1]+4 and q[2]-4<z<q[3]+4 for q in((cx-75,cx+75,z1-114,z1-30),(cx-dx-15,cx-dx+15,z1-34,z1),(cx+dx-15,cx+dx+15,z1-34,z1),(cx-26,cx+26,z1-26,z1-6))): continue
        T.plant(kinds[i%5],x,z)
    T.places=[]; T.save()
def fuel1(b): station(b,0,61)
def fuel2(b): station(b,1,62)
def fuel3(b): station(b,2,63)
def carlift(b,c='yellow'):
    """two posts and a plate that lifts a car"""
    with b.group('CarLift'): [b.box(s*5.6-.5,s*5.6+.5,0,10,-.7,.7,c,'LiftPost') for s in(-1,1)]; [b.box(s*5.6-.7,s*5.6+.7,0,.3,-1.4,1.4,'dark','LiftFoot',nc=1) for s in(-1,1)]; b.box(-4.6,4.6,.02,.3,-8,8,'zinc_dark','LiftPlate',hx='#59606a'); b.box(5.9,6.5,3.4,5,-1,-.5,'dark','LiftBox',nc=1); b.box(6.0,6.4,3.9,4.6,-1.1,-1,'neon_green','LiftButton',nc=1,use='carlift',ua=dict(What='Car lift',Do='Up and down',Reach=9))
def shop(b,k):
    """shop (44 wide) and garage (32 wide) under one roof"""
    L=LOOK[k]; b.start=(14,-6); W=dict(sto=L['wall'],sti='wall',fr='dark'); d=22
    with b.group('StationShop'):
        b.shell(-42,36,0,d,[(-34,13,11,'arch'),(-18,13,11,'arch'),(1,11,10,'win',dict(sill=1.2,div=3)),(14,7,9.8,'glass'),(27,11,10,'win',dict(sill=1.2,div=3))],[(-26,8,10,'win',dict(sill=5,div=2)),(4,4.4,9.2,'door',dict(st=L['c']))],[],[(11,8,10,'win',dict(sill=3,div=2))],**W); b.room('Garage',-41.6,-9.3,.4,d-.4,'concrete'); b.room('Station shop',-8.7,35.6,.4,d-.4,'ctile'); b.wall('z',-9,.5,d-.5,[(17,4.4,9.2,'door',dict(st=L['c']))]); b.slab(-41.55,35.55,.45,d-.45,top=14); flatroof(b,-42.4,36.4,-.4,d+.4,14,L['trim'],'concrete',1.8,L['c'])
        b.box(-42.3,36.3,11.6,13.8,-1.1,-.05,L['c'],'Fascia',nc=1); b.sign(14,12.7,-1.1,20,1.7,'SHOP',st=L['c'],color=L['sign'],d=.1); b.sign(-26,12.7,-1.1,20,1.7,'GARAGE',st=L['c'],color=L['sign'],d=.1); [b.slope(x-6.4,x+6.4,-4.2,-.62,.1,.0,.5,'concrete','Ramp') for x in(-34,-18)]
        # the shop
        P(b,29,d-3.4,'F',lambda q:(q.box(-5,5,0,3.4,-1.2,1.2,L['trim'],'ShopCounter'),q.box(-5.2,5.2,3.4,3.7,-1.4,1.4,'marble','CounterTop'),q.box(-5,5,.4,1,-1.26,-1.2,L['c'],'CounterBand',nc=1))); P(b,29,d-3.2,'F',till,'Water|Snack bar|Chocolate|Cap|Comic|Coffee','Station shop',y=3.7); npc(b,28,d-1.4,'F',*(('Salma','Shop keeper',['Water for the desert road? Take two.','The next station is a long way. The snacks are right here.'],'#e08a3a') if k==0 else ('Oskar','Shop keeper',['Hot coffee, cold mountain.','Snow chains? Sold out. Chocolate? Never sold out.'],'#3d7a4a') if k==1 else ('Dina','Shop keeper',['The harbour road is busy today.','A comic for the ferry?'],'#2f9a98')))
        [P(b,x,10,'L',gondola,9,i,item=('Snack bar','Candy')[i]) for i,x in enumerate((-1,6))]; P(b,-3,d-.6,'F',lambda q:coolwall(q,9,L['c'])); P(b,17,d-.6,'F',lambda q:coffeecorner(q,L['c'])); P(b,34.8,8,'L',rack_,L['c']); P(b,22,2,'B',lambda q:[q.box(-1.6+1.1*i,-.6+1.1*i,.0,1.6-.2*(i%2),-.5,.5,('sky','whiteboard','sky')[i],'WaterPack',nc=1) for i in range(3)]); [b.downlight(x,z) for x in(0,14,28) for z in(6,16)]
        # the garage
        with b.group('MechanicGarage'):
            for i,x in enumerate((-34,-18)): b.box(x-6,x+6,.0,.05,2,18,'grey','Bay',nc=1,hx='#8f959b',ua=dict(Number=i+1)); [b.box(x+q*6-.15,x+q*6+.15,.0,.07,2,18,'yellow','BayLine',**N) for q in(-1,1)]; P(b,x,10.4,'F',hanglamp_)
            P(b,-34,10,'F',carlift,'yellow'); P(b,-18,d-.6,'F',toolwall,L['c']); P(b,-28,d-.6,'F',lambda q:[[q.cyl(-1.4+2.8*i,.55+1.0*j,-1.6,2.8,.95,'tyre',name='TyreStack',nc=1),q.cyl(-1.4+2.8*i,.55+1.0*j,-1.6,1.3,1.0,'zinc',name='TyreRim',nc=1)] for i in range(2) for j in range(3+i)]); P(b,-39.8,d-3,'R',lambda q:(q.cyl(0,1.7,0,2.3,3.4,L['c'],name='OilDrum'),q.cyl(0,3.42,0,2.36,.12,'dark',name='DrumLid',**N)))
            npc(b,-12.6,8,'L',*(('Habib','Mechanic',['Sand in the engine? Again?','Put it on the lift, press the button, and we look at its belly.'],'#4a5560') if k==0 else ('Greta','Mechanic',['I fixed a snow scooter with a spoon once.','Good tyres, good mood.'],'#4a5560') if k==1 else ('Paolo','Mechanic',['Salt air makes rust. I make shine.','That sound? It is a squeak, not a mouse. I think.'],'#4a5560')))
def rack_(b,c): b.box(-3,3,0,.4,-1.6,0,'grey','RackFoot'); [b.box(-3,3,1.2+1.5*i,1.3+1.5*i,-1.5+.3*i,-.1,'grey','MagShelf',nc=1) for i in range(4)]; [b.box(-2.7+1.35*(j%4)+.1,-1.6+1.35*(j%4)+.1,1.3+1.5*(j//4),2.5+1.5*(j//4),-1.3+.3*(j//4),-1.2+.3*(j//4),('coral','sky','mustard','sage','purple','teal')[(j*5)%6],'Magazine',nc=1,**(dict(use='take',ua=dict(Item='Comic')) if j==5 else {})) for j in range(16)]; b.box(-3,3,0,7.4,-.12,0,c,'RackBack',nc=1)
def coolwall(b,w,c):
    """a glass wall with cold drinks"""
    with b.group('ColdShelf'):
        b.box(-w/2,w/2,0,8.4,-2.4,0,'dark','CoolBox'); b.box(-w/2+.2,w/2-.2,.8,7.4,-2.46,-2.4,'neon_white','CoolLight',nc=1,hx='#e9f6ff',tr=.35); n=int(w/1.5)
        for j in range(4):
            b.box(-w/2+.2,w/2-.2,.9+1.6*j,1.0+1.6*j,-2.9,-2.4,'lightgrey','CoolShelf',**N)
            for i in range(n*2): b.cyl(-w/2+.6+(w-1.2)*i/(n*2-1),1.5+1.6*j,-2.66,.42,1.0,('orange','lime','sky','coral','petal_yellow','purple')[(i//2+j*2)%6],name='Drink',**N)
        for i in range(3): u=(w-.3)/3; b.box(-w/2+.15+u*i+.05,-w/2+.15+u*(i+1)-.05,.7,7.6,-3.0,-2.94,'glass','CoolDoor',nc=1,**(dict(use='take',ua=dict(Item=('Water','Lemonade','Orange juice')[i],What='Cold drinks')))); b.box(-w/2+.15+u*(i+1)-.3,-w/2+.15+u*(i+1)-.16,3,5,-3.12,-3.0,'steel','CoolHandle',**N)
        b.box(-w/2,w/2,7.6,8.4,-3.0,-2.4,c,'CoolTop',nc=1); b.sign(0,8,-3.0,w-1,.7,'COLD DRINKS',st=c,color='#ffffff',d=.05)
def coffeecorner(b,c): b.box(-3.6,3.6,0,3.3,-2.4,0,'oakw','CoffeeCupboard'); b.box(-3.7,3.7,3.3,3.55,-2.5,0,'marble_dark','CoffeeTop'); b.box(-1.4,1.2,3.55,6,-2.0,-.5,'dark','CoffeeMachine',nc=1); b.box(-1.2,1.0,4.9,5.7,-2.06,-2.0,'neon_amber','CoffeeScreen',nc=1,use='order',ua=dict(Items='Coffee|Hot chocolate|Mint tea',What='Coffee machine')); [b.cyl(-.7+.9*i,4.5,-1.9,.14,.4,'steel',name='CoffeeTap',**N) for i in range(2)]; [b.cyl(2.2+.5*(i%2),3.9+.0*i,-1.7+.55*(i//2),.4,.6,'whiteboard',name='Cup',**N) for i in range(4)]; b.box(-3.4,-1.8,3.55,5.2,-2.0,-.6,'glass','CakeBox',nc=1,use='take',ua=dict(Item='Donut')); [b.cyl(-2.95+.65*i,3.75,-1.3,.55,.24,('pink','choc')[i],name='DonutDeco',**N) for i in range(2)]; b.sign(0,7.6,-.06,6,1.3,'COFFEE',st=c,color='#ffffff',d=.08)
def toolwall(b,c):
    """a workbench and a board with spanners, screwdrivers, a saw"""
    b.box(-5,5,2.9,3.2,-2.6,0,'oakw','WorkBench'); [b.box(x-.2,x+.2,0,2.9,z-.2,z+.2,'dark','BenchLeg',nc=1) for x in(-4.7,4.7) for z in(-2.3,-.3)]; b.box(-4.4,-.6,.2,2.8,-2.3,-.2,c,'ToolBox'); [b.box(-4.2,-.8,.4+.8*i,1.1+.8*i,-2.36,-2.3,'zinc','ToolDrawer',nc=1) for i in range(3)]; b.box(-5,5,4,8.4,-.14,0,'zinc_dark','ToolBoard',nc=1)
    for i in range(7): x=-4.3+1.15*i; h=1.2+.22*(i%4); b.box(x-.09,x+.09,7.8-h,7.8,-.26,-.14,'steel','Spanner',**N); b.cyl(x,7.8,-.2,.42,.12,'steel','z','Spanner',**N); b.cyl(x,7.8-h,-.2,.36,.12,'steel','z','Spanner',**N)
    [b.cyl(3.9+.0*i,7.6-1.1*i,-.24,.9-.1*i,.16,('red','yellow')[i%2],'z','Tape',**N) for i in range(3)]; b.box(1.2,2.4,3.2,3.9,-1.8,-.8,'red','Vice',nc=1); b.cyl(3.6,3.6,-1.4,.6,.8,'green',name='OilCan',**N)
def hanglamp_(b): b.rod((0,14,0),(0,12.2,0),.08,'dark','LampRope',**N); b.cyl(0,12,0,2.4,.5,'dark',name='WorkLamp',nc=1); b.cyl(0,11.72,0,2.0,.1,'neon',name='Shade',nc=1,light=[26,.9],use='lamp')
def fs_1(b): shop(b,0)
def fs_2(b): shop(b,1)
def fs_3(b): shop(b,2)
REGIONS=[]
for k_,(n_,p_,d_) in enumerate(PADS):
    cx=(p_[0]+p_[1])/2; t_=LOOK[k_]['n'].title(); short=('SUN','PINE','BREEZE')[k_]+' FUEL'
    REGIONS.append(Region(n_,t_,p_[:4],p_[4],('#f0a35e','#8fc08a','#7fc9c8')[k_],('#ead7ae','#a9cf8a','#bfd8a0')[k_],[(f'fuel{k_+1}',t_+' Station',0,0,'F',p_[4]),(f'fs_{k_+1}',t_,cx,p_[3]-90,'B',p_[4])],{t_:short},{t_:('#e8904a','#6fae6a','#4fb0ae')[k_]}))
