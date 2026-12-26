"""Friendly block animals and Happy Paws Animal Park. An animal stands on y 0 and looks along -Z.
The scripts read: AnimalBody (use 'animal' or 'pet', with Kind, Name, Likes, Neck, Roam), AnimalHead and AnimalTail (they move), LegA and LegB (they walk)."""
from bayprops import *
from bayrides import start
import trip
from houses import beanbag
from beasts import *
G=-.1
# ---------------------------------------------------------------- park
def fence2(b,ax,p,a0,a1,h=3.6,st='oakw'): rail2(b,ax,p,a0,a1,G,h,st,8,st)
def feedbox(b,items,what,c='mint'):
    """box with animal food: help yourself"""
    with b.group('FeedBox'): b.box(-1.8,1.8,0,2.6,-1.2,0,c,'FeedDesk'); b.sign(0,1.6,-1.2,3.2,1,'ANIMAL FOOD',st=c,color='#2c3e5c',d=.06); till(b,items,what,2.6)
def petshop(b):
    """origin: middle of its front; 40 wide, 28 deep"""
    W=dict(sto='plaster_yellow',sti='wall',fr='teal'); g=lambda x,w=10:(x,w,10.6,'win',dict(sill=1.4,div=3))
    with b.group('PetCorner'):
        b.shell(-20,20,0,28,[g(-12.5),(-2.05,4,9.6,'glass',dict(hinge=-1)),(2.05,4,9.6,'glass',dict(hinge=1)),g(12.5)],[(14,4,9,'door',dict(st='teal'))],[(14,10,10.4,'win',dict(sill=4,div=3))],[(14,10,10.4,'win',dict(sill=4,div=3))],**W); b.room('Pet shop',-20,20,0,28,'gymfloor'); flatroof(b,-20.8,20.8,-.8,28.8,14,'plaster_yellow','concrete',1.6,'teal'); b.sign(0,12.3,-.8,22,2.4,'PET CORNER',st='teal',color='#ffffff',d=.2); awn=[P(b,x,-.5,'F',awning,11,y=10.6,d=3,c=('teal','whiteboard')) for x in(-12.5,12.5)]
        L=[(lambda k:puppy(k,'Biscuit')),(lambda k:puppy(k,'Pepper','fur_black','fur_grey')),(lambda k:puppy(k,'Luna','fur_grey','fur_white',kind='Kitten')),(lambda k:puppy(k,'Simsim','orange','fur_white',kind='Kitten')),(lambda k:rabbit(k,'Cookie','fur_brown','pet',0)),(lambda k:penguin(k,'Waddles',.55,0,'pet'))]
        for i,f in enumerate(L):
            with b.group('PetPen'),b.at(-15+6*i,0,27.4): b.box(-2.9,2.9,0,1.4,-4.4,-.2,('mint','petal_pink','sky')[i%3],'PenBox'); b.box(-2.7,2.7,1.4,1.5,-4.2,-.4,'straw','PenFloor'); [b.box(s*2.8-.1,s*2.8+.1,1.4,4,-4.4,-.2,'glass_rail','PenGlass',nc=1) for s in(-1,1)]; b.box(-2.7,2.7,1.4,2,-4.4,-4.3,'glass_rail','PenGlass',nc=1); P(b,0,-2.2,'F',f,y=1.5); b.sign(0,.75,-4.4,4.4,.8,('BISCUIT','PEPPER','LUNA','SIMSIM','COOKIE','WADDLES')[i],st='whiteboard',color='#2c3e5c',d=.05)
        for i,(c,n) in enumerate((('lime','Kiwi'),('aqua','Sky'))):
            with b.at(-18+0*i,0,8+7*i): b.cyl(0,2,0,.2,4,'oakw',name='PerchPost',nc=1); b.cyl(0,.15,0,2,.3,'oakw',name='PerchFoot'); b.cyl(0,4,0,.2,2.4,'oakw','z','Perch',nc=1); P(b,0,0,'R',parrot,n,c,y=3.98)
        with b.at(14,0,12,'L'): b.box(-3.4,3.4,0,3.3,-1.6,.2,'teal','ShopDesk'); b.box(-3.6,3.6,3.3,3.5,-1.8,.4,'oakw','ShopTop'); till(b,'Carrot|Apple|Teddy bear|Balloon','Pet shop',3.5)
        npc(b,16.6,12,'L','Hana','Pet expert',['Take a pet for a walk! It will follow you everywhere.','Press E again to bring it back home.','Every pet here is called something silly.'],'#8465b5'); P(b,3,12,'F',gondola,10,2); P(b,-8,12,'F',gondola,8,1); P(b,-17,2,'B',plant,5); P(b,17,3,'B',plant,5); [b.downlight(x,z) for x in(-11,11) for z in(8,20)]; P(b,-10,19.4,'F',rug,8,5,'teal','cream'); P(b,-10,18,'F',beanbag,'coral'); P(b,4,19,'F',beanbag,'mustard')
def animalpark(b):
    b.start=(90,0); b.box(74,100,-1.1,G,-106,106,'paving','TestGround'); wx,wz=400,44
    with b.group('HappyPaws'):
        pool=groundpool(b,20,60,20,44,'snow','F')
        paths=[(-6,6,-96,96),(-14,-6,-14,14),(6,14,-14,14),(14,74,-6,6)]; areas=[((-66,-10,-102,-18),'turf'),((-66,-10,18,102),'sand_floor'),((14,70,12,52),'snow'),((14,70,60,102),'turf'),((12,70,-102,-52),'turf')]
        lot(b,-70,74,-106,106,'grass',[*paths,*[a for a,_ in areas],pool],name='ParkGrass'); [b.box(r[0],r[1],-1.1,G+.02,r[2],r[3],'paving','ParkPath') for r in paths]
        for a,st in areas: lot(b,*a,st,[pool] if st=='snow' else [],name='PenGround')
        # way in
        with b.group('ParkGate'):
            for z in(-10,10): b.box(70.6,73.4,G,16,z-1.4,z+1.4,'oakw','GatePost'); b.ball(72,17.4,z,3.6,'petal_yellow',name='GateBall',nc=1)
            b.box(71.4,72.6,11,16,-8.6,8.6,'mint','GateBeam',nc=1); [P(b,72+q*.6,0,'R' if q>0 else 'L',lambda k:k.sign(0,13.5,0,16,3.6,'HAPPY PAWS\nANIMAL PARK',st='mint',color='#2c3e5c',d=.12)) for q in(-1,1)]; [b.ball(72,17.6+(i==1)*.5,-3+3*i,(2,2.2,2)[i],'fur_brown',name='PawToe',nc=1) for i in range(3)]; b.ball(72,16.6,0,3.6,'fur_brown',name='Paw',nc=1)
            for u,v in((-105.6,-11.6),(11.6,105.6)): b.box(72.6,73.8,G,4,u,v,'leaf','Hedge')
            for u in(-105.4,105.4): b.box(-70,72.6,G,3.96,u-.6,u+.6,'leaf','Hedge')
            b.box(-70,-68.8,G,4.02,-104.8,104.8,'leaf','Hedge')
        npc(b,68,-8.6,'R','Nina','Park ranger',['Welcome to Happy Paws!','Take food from the green boxes and feed everybody.','The camels start in the desert, on the left at the end.'],'#5aa469','#7a5238',y=G); P(b,64,9,'B',signpost,(('Penguins',0),('Camel ride',90),('Pet Corner',180)),y=G)
        with b.at(0,G,0): P(b,0,0,'F',fountain,12,5)
        # 1: big grass land
        with b.group('Savanna'):
            fence2(b,'z',-10,-102,-18); fence2(b,'x',-18,-66,-10); fence2(b,'x',-102,-66,-10); fence2(b,'z',-66,-102,-18)
            P(b,-24,-34,'R',giraffe,'Zaza'); P(b,-22,-52,'R',giraffe,'Jiji'); P(b,-46,-44,'F',elephant,'Momo'); P(b,-36,-62,'R',elephant,'Baby Bo',.55); P(b,-20,-74,'R',zebra,'Ziggy'); P(b,-30,-88,'R',zebra,'Zoe')
            b.cyl(-50,G+.05,-80,20,.2,'water',name='WaterHole',nc=1); b.cyl(-50,G-.02,-80,23,.12,'sand_floor',name='WaterEdge',nc=1); [P(b,x,z,f,flamingo,n) for x,z,f,n in((-46,-84,'R','Rosa'),(-52,-76,'B','Pinky'),(-55,-83,'F','Coral'),(-47,-75,'L','Flo'))]
            for x,z,h in((-58,-30,16),(-16,-96,14),(-60,-60,15),(-34,-22,12)):
                with b.group('FlatTree'),b.at(x,G,z): b.cyl(0,h*.4,0,1.2,h*.8,'trunk',name='Trunk'); b.cyl(0,h*.85,0,11,1.4,'leaf3',name='Crown',nc=1); b.cyl(1.4,h*.98,.8,7,1.2,'leaf2',name='Crown',nc=1)
            for x,z,d in((-61,-95,6),(-57,-97,4),(-40,-97,5)): b.ball(x,d*.2,z,d,'rock',name='Boulder',nc=1)
            with b.group('GiraffeDeck'):                                             # eye to eye with a giraffe
                b.box(-15.4,-6.4,9,10,-46,-34,'deck','DeckFloor'); [b.box(x-.4,x+.4,G,9,z-.4,z+.4,'oakw','DeckPost') for x in(-15,-6.8) for z in(-45.6,-34.4)]; b.rail('z',-15.2,-45.8,-34.2,y=10,top='oakw'); b.rail('x',-45.8,-15,-6.8,y=10,top='oakw'); b.rail('z',-6.6,-45.7,-34.3,y=10,top='oakw'); b.rail('x',-34.2,-15,-11.3,y=10,top='oakw')
                with b.at(-6.6,0,-19.3,'B'): b.stairs(4.4,10,1.47,1,'deck','LR',top='oakw')
                P(b,-9.4,-44,'B',feedbox,'Leaves|Apple|Carrot|Banana','Animal food',y=10)
        # 2: little farm, you may go in
        with b.group('LittleFarm'):
            fence2(b,'x',-52,12,28); fence2(b,'x',-52,38,70); fence2(b,'x',-102,12,70); fence2(b,'z',12,-102,-52); fence2(b,'z',70,-102,-52)
            for x in(28.6,37.4): b.box(x-.6,x+.6,G,10,-52.6,-51.4,'red','FarmPost')
            b.box(28,38,8.4,11.2,-52.4,-51.6,'red','FarmBeam',nc=1); P(b,33,-51.6,'B',lambda k:k.sign(0,9.8,0,9,2.2,'LITTLE FARM',st='red',color='#ffffff',d=.1))
            with b.group('Barn'),b.at(54,G,-90,'B'):
                for s in(-1,1): b.box(s*13-.4,s*13+.4,0,11,-10,10,'red','BarnWall')
                b.box(-12.6,12.6,0,11,9.2,10,'red','BarnWall'); [b.box(s*9.8-2.8,s*9.8+2.8,0,11,-10,-9.2,'red','BarnWall') for s in(-1,1)]; b.box(-7,7,9.6,11,-10,-9.2,'red','BarnWall'); b.gable(-13.4,13.4,-10,10,11,6,'roof_dark','red',1.2,.5); [b.box(s*7-.3,s*7+.3,0,9.6,-10.1,-10,'whiteboard','BarnTrim',nc=1) for s in(-1,1)]; b.box(-7.3,7.3,9.6,10.2,-10.1,-10,'whiteboard','BarnTrim',nc=1); b.box(-12.6,12.6,0,.06,-9.2,9.2,'straw','BarnFloor',nc=1)
                for i,(x,z) in enumerate(((-10,5),(-10,1),(-6.4,6.6),(9.8,6))): b.box(x-1.8,x+1.8,0,2.2,z-1.4,z+1.4,'straw','HayBale'); 
                b.box(-11.6,-8.6,2.2,4.4,2,4.6,'straw','HayBale'); b.cyl(0,10.4,0,1.4,.3,'neon',name='BarnLamp',nc=1,light=[26,.8]); P(b,6,2,'F',cow,'Daisy'); b.cyl(1.6,1,4,1.6,2,'steel',name='MilkCan',nc=1,use='take',ua=dict(Item='Milk',What='Milk can')); b.cyl(1.6,2.2,4,1,.5,'steel',name='MilkCan',nc=1)
            P(b,20,-62,'R',sheep,'Wooly'); P(b,26,-70,'F',sheep,'Cloudy'); P(b,18,-84,'R',sheep,'Midnight',st='fur_black'); P(b,46,-64,'L',goat,'Billy'); P(b,56,-60,'F',goat,'Nibbles',st='fur_white'); P(b,61.4,-72.6,'L',zebra,'Caramel',2,11,'fur_brown','fur_black','Pony'); [P(b,x,z,f,chicken,n,2,c) for x,z,f,n,c in((38,-74,'F','Kiki','fur_white'),(46,-75.6,'L','Koko','fur_brown'),(34,-80,'R','Nugget','fur_gold'))]
            with b.group('BunnyRun'),b.at(22,G,-95): [b.box(s*7-.1,s*7+.1,0,1.6,-5,5,'oakw','LowFence') for s in(-1,1)]; [b.box(-7,7,0,1.6,s*5-.1,s*5+.1,'oakw','LowFence') for s in(-1,1)]; b.box(2.6,6.4,0,2.4,.6,4.4,'coral','BunnyHouse'); b.gable(2.4,6.6,.4,4.6,2.4,1.4,'roof_brown','coral',.3,.2); [P(b,x,z,f,rabbit,n,c) for x,z,f,n,c in((-3.2,-2,'R','Hoppy','fur_white'),(2.9,-2,'F','Clover','fur_grey'),(-3.4,1.9,'B','Pepper','fur_brown'))]
            P(b,41,-54,'B',feedbox,'Carrot|Apple|Corn','Animal food'); npc(b,45,-54.6,'B','Farmer Joe','Farmer',['The bunnies love carrots.','Daisy gives the best milk. Take a cup!'],'#cf4a3d','#3f7fc4',y=G); P(b,64,-60,'F',tree,14,1.1); P(b,16,-73,'F',tree,13,1)
        with b.at(38,0,-13.6,'B'): petshop(b)
        # 3: penguins
        with b.group('PenguinBay'):
            fence2(b,'z',14,12,52); fence2(b,'x',12,14,70); fence2(b,'x',52,14,70); fence2(b,'z',70,12,52)
            for x,z,d in((64,48,9),(66,40,7),(52.6,49.4,6),(18,48,6)): b.ball(x,d*.18,z,d,'ice',name='IceRock',nc=1)
            b.box(54,68,G,3,45.4,50.6,'ice','IceShelf'); b.box(60,69,3,5.4,46,50.8,'snow','IceShelf'); b.slope(56,60,44.4,.2,50,3,.6,'snow','IceRamp',nc=1)
            [P(b,x,z,f,penguin,n,s,r) for x,z,f,n,s,r in((20,15.6,'F','Pip',1,1.2),(28,15.4,'R','Pop',1,1.2),(38,15.4,'F','Tux',1.15,1.2),(47,15.6,'L','Bibi',.8,1.2),(16.4,30,'L','Snowy',1,.6))]; P(b,57,48,'F',penguin,'King Karl',1.4,0,y=3)
            SW=[(28,-.9,26,9),(40,-1.6,24.6,10),(52,-.8,27,9),(55,-1.7,34,10),(48,-.7,39.4,9),(36,-1.8,38,10),(26,-.8,36,9),(23.6,-1.4,31,9)]; T=trip.Trip(SW,loop=True)
            with b.group('PenguinSwim'):
                start(b,SW[0][:3],SW,sea=True,Loop=True,Vehicle='animal',Bank=20,Spread=round(T.length/3,2))
                for i in range(3):
                    p=T.at(-T.length/3*i); d=T.look(-T.length/3*i)
                    with b.at(*p,turn=math.degrees(math.atan2(-d[0],-d[2]))): swimmer(b,i)
            P(b,10.6,20,'L',feedbox,'Fresh fish','Penguin food','sky',y=G); npc(b,10.4,26,'L','Ingrid','Penguin keeper',['They can hold their breath for ages.','King Karl never swims. He is the boss.'],'#3f7fc4','#2c3e5c',y=G)
        # 4: lions and monkeys
        with b.group('LionRock'):
            P(b,30,58.8,'F',feedbox,'Meatballs','Lion food','coral',y=G)
            b.rail('x',60.2,14.3,41.5,h=6.4,y=0,top='oakw'); b.rail('z',14.1,60.4,101.3,h=6.4,y=0,top='oakw'); b.box(41.6,42.4,G,7,60,102,'rock','RockWall'); b.box(14,42,G,7,101.4,102.2,'rock','RockWall')
            for x,z,d in((33,92,14),(24,95,11),(39,84,8)): b.ball(x,d*.12,z,d,'rock',name='LionRock',nc=1)
            b.box(20,34,G,3.4,84,91,'rock','LionShelf'); P(b,27,87.4,'F',lion,'Leo',y=3.4); P(b,24,74,'R',lion,'Lara',False,1,2); P(b,34,72,'F',lion,'Nala',False,.55,2.4); P(b,31,78,'L',lion,'Kito',False,.55,2.2); P(b,18,98,'F',tree,13,1)
        with b.group('MonkeyIsland'):
            fence2(b,'x',60.2,42.6,70); fence2(b,'z',70,60,102); fence2(b,'x',102,42.6,70)
            for x in(47,65):
                for z in(70,90): b.cyl(x,7,z,.8,14.2,'trunk',name='ClimbPost')
            b.box(46,66,13.6,14.2,69.4,70.6,'oakw','ClimbBeam',nc=1); b.box(46,66,13.6,14.2,89.4,90.6,'oakw','ClimbBeam',nc=1); b.box(50,62,8,8.5,76,86,'deck','MonkeyDeck'); [b.cyl(x,4,z,.6,8,'trunk',name='ClimbPost') for x in(51,61) for z in(77,85)]; b.slope(55,57,70.4,1,76.4,8,.3,'rope','RopeBridge',nc=1); [b.cyl(x,10,70,.2,7,'rope',name='Rope',nc=1) for x in(50,58,63)]
            for x in(50,63):
                for i in range(8):
                    a=math.pi*i/4; b.add([x+1.1*math.cos(a),5.6+1.1*math.sin(a),70],[1,.7,.7],'tyre','Block',[[math.sin(a),math.cos(a),0],[-math.cos(a),math.sin(a),0],[0,0,1]],'TyreSwing',nc=1)
            P(b,53,78.4,'F',monkey,'Coco',reach=22,y=8.5); P(b,59,79,'F',monkey,'Kong Junior',False,'fur_black',reach=22,y=8.5); P(b,48,66,'F',monkey,'Bobo'); P(b,60,65,'F',monkey,'Chichi',True,'fur_gold'); P(b,46,96,'F',tree,14,1.1); P(b,66,96,'F',palm2,13,1)
            P(b,50,58.8,'F',feedbox,'Banana','Monkey food','petal_yellow',y=G); npc(b,55,58,'F','Mimi','Monkey friend',['They steal hats. Watch out!','Bananas are always the answer.'],'#f4c542','#7a5238',y=G); P(b,9.8,66,'R',parkbench,y=G); npc(b,8.4,78,'R','Omar','Lion keeper',['Leo sleeps twenty hours a day. I am jealous.'],'#5aa469','#7a5238',y=G)
        # 5: desert with camels
        with b.group('CamelDesert'):
            fence2(b,'z',-10,18,40); fence2(b,'z',-10,56,102); fence2(b,'x',18,-66,-10); fence2(b,'x',102,-66,-10); fence2(b,'z',-66,18,102)
            WAY=[(-18,G,48,0,12),(-20,G,60,8),(-24,G,78,9),(-34,G,92,9),(-46,G,90,9),(-55,G,76,9),(-57,G,58,9),(-54,G,38,9),(-44,G,27,9),(-30,G,26,9),(-20,G,34,8)]
            with b.group('CamelRide'):
                start(b,WAY[0][:3],WAY,sea=True,Loop=True,Title='Camel ride',Names='Camel station',Vehicle='camel',Say='2:Hold on tight. Camels stand up in two parts!|24:Did you know? A camel can drink a whole bathtub.')
                T=trip.Trip(WAY,loop=True); d=T.look(0)
                for i in range(3):
                    with b.at(-18-d[0]*9.5*(i-1),G,48-d[2]*9.5*(i-1),turn=math.degrees(math.atan2(-d[0],-d[2]))): camel(b,('carpet_red','carpet_teal','navy')[i],i=i)
            for i,(x,z,d) in enumerate(((-38,60,14),(-42,44,9),(-60,96,10),(-62,24,9))): b.ball(x,-d*.32,z,d,'sand_floor',name='Dune',nc=1)
            with b.group('DesertTent'),b.at(-38,G,52):
                for s in(-1,1): b.slope(-7,7,s*6.4,.4,0,9.6,.3,('carpet_red','cream')[s>0],'TentCloth'); 
                [b.cyl(x,4.8,0,.4,9.8,'oakw',name='TentPole') for x in(-6.6,6.6)]; b.box(-6.4,6.4,.02,.14,-5,5,'carpet_red','TentRug',nc=1); [P(b,x,z,'F',lambda k:k.box(-1.2,1.2,.14,1,-1,1,c,'Cushion',seat=1)) for x,z,c in((-4,2.6,'mustard'),(0,3,'navy'),(4,2.6,'mustard'))]; b.cyl(0,.9,-.4,3,1.5,'brass',name='TeaTable',nc=1); b.cyl(0,1.9,-.4,.9,.6,'gold',name='TeaPot',nc=1,use='take',ua=dict(Item='Arabic coffee',What='Coffee pot')); b.box(-1.3,-.5,1.66,1.76,-.9,-.3,'gold','DatePlate',nc=1,use='take',ua=dict(Item='Dates',What='Dates'))
            for x,z in((-46,56),(-31,44),(-62,100),(-14,98),(-13,23)): P(b,x,z,'F',palm2,14+x%3,1)
            P(b,-13.4,41.4,'R',lambda k:(k.box(-.2,.2,0,3.4,-.2,.2,'oakw','BoardPost'),k.box(-1,1,3.4,5,-.2,.2,'carpet_red','BoardButton',nc=1,use='board',ua=dict(Trip='CamelRide',Stop=1,What='Camel ride',Do='Ride a camel',Reach=12))),y=G); b.spot(-13.4,-11.4,.2,.6,46,50,'TripExit',tag='DreamExit',ua=dict(Trip='CamelRide',Stop=1,Name='Camel station')); npc(b,-12,54,'R','Salem','Camel guide',['Three camels: Sahara, Sultan and Snack.','The ride goes all the way round the dunes.'],'#f6ead2','#f6ead2',y=G); P(b,-9.4,40,'R',lambda k:k.sign(0,7,0,8,2,'CAMEL RIDE',st='carpet_red',color='#ffffff',d=.2)); [b.box(-9.86,-9.56,G,7.9,z-.2,z+.2,'oakw','SignPost') for z in(36.6,43.4)]
        # cafe, tortoises, benches, trees
        with b.at(11,G,-30,'L'): hut(b,14,8,'JUNGLE SNACKS','Fruit cup|Lemonade|Popcorn|Ice cream','Jungle snacks','green',('Tariq','Snack seller',['The monkeys ordered ten bananas. Again.'],'#5aa469'))
        P(b,-20,10,'R',tortoise,'Turbo'); P(b,-26,12,'F',tortoise,'Flash',1.2)
        for x,z,f in((-12,-12,'F'),(12,12,'B'),(8,-60,'L'),(-8,-70,'R'),(-8,86,'R')): P(b,x,z,f,parkbench,y=G)
        for x,z in((-30,-10),(-46,-6),(-60,2),(-44,12),(10,-90),(24,56),(48,56),(66,56),(68,-24),(16,-46),(60,-46),(-64,-12),(-64,12)): P(b,x,z,'F',tree if (x+z)%3 else palm2,13+abs(x)%4,1.05,y=G)
        for x,z in((18,8.6),(42,8.6),(18,-8.6)): P(b,x,z,'F',flowerbed,12,2.4,('petal_red','petal_yellow','petal_blue'),y=G)
