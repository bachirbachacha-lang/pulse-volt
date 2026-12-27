"""Rose Hall, Starlight Cinema, supermarket, drive-through coffee, clinic, fire station, city patrol. Fronts look along -Z, middle of the front at 0,0."""
from common import *
from town import bucket,bear
from offices import restrooms
from houses import beanbag
DK=dict(st='charwood')
def ground(b,x0,x1,z0,z1): b.box(x0,x1,-1.1,-.1,z0,z1,'paving','TestGround')
def bow(b,c='petal_pink',s=1):
    with b.group('Bow'): b.ball(0,0,0,.5*s,c,name='Knot',nc=1); [b.ball(q*.6*s,.1*s,0,.9*s,c,name='Loop',nc=1) for q in(-1,1)]; [b.box(q*.25*s-.12*s,q*.25*s+.12*s,-1.4*s,0,-.05,.05,c,'Ribbon',nc=1) for q in(-1,1)]
def balloon(b,c,h=6,n=5):
    with b.group('Balloons'):
        b.box(-.3,.3,0,.4,-.3,.3,'gold','Weight',nc=1)
        for i in range(n): a=i*2*math.pi/n; x,z=.85*math.cos(a),.85*math.sin(a); y=h+.6*(i%3); b.ball(x,y,z,1.5,c[i%len(c)],name='Balloon',nc=1); b.slope(-.03,.03,0,.4,.02,y-.7,.04,'whiteboard','String',nc=1)
def rosehall(b):
    """Rose Hall: a party and celebration hall with a garden. 72 wide, 56 deep, garden behind"""
    b.start=(0,-30); b.ceil=18; ps='plaster_white'
    with b.group('RoseHall'):
        ground(b,-60,60,-40,56.4)
        W=dict(sto=ps,sti='wall',fr='gold')
        with b.group('Walls'):
            tall=lambda x,w=6:(x,w,15,'win',dict(sill=1.6,div=2))
            b.ext('x',0,-36.45,36.45,[tall(-30),tall(-21),tall(-12.4,5),(-3.05,6,11,'glass',dict(hinge=-1)),(3.05,6,11,'glass',dict(hinge=1)),tall(12.4,5),tall(21),tall(30)],-1,y1=19.9,**W)
            b.ext('x',56,-36.45,36.45,[tall(-29),tall(-19),(-3.05,6,11,'glass',dict(hinge=-1)),(3.05,6,11,'glass',dict(hinge=1)),tall(19),tall(29)],1,y1=19.9,**W)
            b.ext('z',-36,.45,55.55,[tall(24),tall(34),tall(44)],-1,y1=19.9,**W); b.ext('z',36,.45,55.55,[tall(24),tall(34),tall(44)],1,y1=19.9,**W)
            for x in(-34.6,-25.6,-16.6,-8.2,8.2,16.6,25.6,34.6): b.box(x-.6,x+.6,0,20,-1.2,-.45,'stone','Pilaster')
            b.box(-37,37,18.4,20,-1.3,-.45,'stone','Cornice'); b.box(-13,13,20,24.6,-1.6,-.5,'stone','NameBoard'); b.sign(0,22.4,-1.6,24,3.8,'ROSE HALL',st='stone',color='#b0803a',d=.1); b.sign(0,15.2,-10.42,8.4,1.5,'WELCOME',st='stone',color='#b0803a',d=.1)
            with b.group('Portico'):
                for x in(-9,-3.2,3.2,9): b.cyl(x,6.5,-9,1.3,13,'stone',name='Column'); b.box(x-1,x+1,0,.6,-10,-8,'stone','ColumnBase'); b.box(x-1,x+1,12.6,13.2,-10,-8,'stone','ColumnTop')
                b.box(-11,11,13.2,14.4,-10.6,-.45,'stone','PorticoRoof'); b.box(-10.6,10.6,13.05,13.2,-10.2,-1,'neon_white','PorticoLight',nc=1,light=[24,.8]); [b.wedge(q,0,14.4,17.6,-10.4,-9.6,'stone','R' if q<0 else 'L','Pediment') for q in(-11,11)]; b.box(-12,12,-.3,0,-14,-.45,'marble','Steps'); b.box(-4,4,0,.06,-13.8,-.6,'carpet_red','RedCarpet',nc=1)
        flatroof(b,-36.8,36.8,-.8,56.8,20,'stone','concrete',1.6,'stone'); b.box(-35.5,35.5,18,18.2,.5,55.5,'ceiling','HallCeiling')
        b.room('Foyer',-36,36,0,14,'marble'); b.room('Ballroom',-36,36,14,56,'oak')
        b.wall('x',14,-35.55,35.55,[(-3.05,6,11,'glass',dict(hinge=-1)),(3.05,6,11,'glass',dict(hinge=1)),(-26,5,10),(26,5,10)],y1=18)
        # foyer
        P(b,-14,11.4,'F',reception,9,'white','marble','WELCOME'); npc(b,-15,12.65,'F','Aisha','Party planner',['Welcome to Rose Hall!','Birthdays, weddings, graduations: we do them all.','Change the party style on the golden board.'],'#d9485a'); P(b,-28,1,'B',sofa,9,'cream','blush'); P(b,-28,6.6,'F',coffee)
        with b.group('StyleBoard'),b.at(14,0,13.7): b.box(-3.4,3.4,2.4,8.4,-.3,0,'gold','Frame'); b.box(-3.1,3.1,2.7,8.1,-.4,-.3,'whiteboard','StyleBoard',nc=1,use='style',text="TODAY'S PARTY\nGarden Party\n\nClick to change",tc='#8a5a2c')
        with b.group('PhotoCorner'),b.at(30,0,1.2,'B'): flowerarch(b,7,9.4,('petal_pink','petal_white','petal_red')); b.box(-3.2,3.2,0,.2,-3.4,.2,'carpet_red','PhotoCarpet'); b.box(-.3,.3,.2,.26,-1.8,-1.2,'gold','PhotoSpot',nc=1,use='photo')
        P(b,35.4,11,'L',plant,6); P(b,-35.4,11,'R',plant,6); P(b,0,7,'F',rug,8,12,'carpet_red','mustard'); [b.downlight(x,7,18,26,.9) for x in(-24,0,24)]
        # ballroom
        with b.group('Stage'):
            b.box(-14,14,0,1.2,46,55.5,'charwood','StageFloor'); b.box(-5.4,5.4,0,.6,44.6,46,'charwood','StageStep'); [b.box(-14+i*2,-14+i*2+1.7,1.2,16.6,54.5,55.1,('petal_white','petal_pink')[i%2],'Drape',nc=1) for i in range(14) if not 3<=i<=10]
            P(b,-10,51.6,'F',dj,6,y=1.2); P(b,10.4,51,'F',lambda k:(k.box(-.4,.4,0,3.4,-.4,.4,'oakw','Lectern'),k.box(-.9,.9,3.4,3.6,-.7,.7,'oakw','LecternTop'),k.cyl(0,4.1,-.3,.12,1,'black',name='Mic',nc=1),k.ball(0,4.65,-.3,.32,'dark',name='Mic',nc=1)),y=1.2); P(b,-17,50,'R',plant,6); P(b,17,50,'L',plant,6)
        P(b,0,33,'F',dancefloor,20,16); P(b,0,33,'F',lambda k:(k.cyl(0,17,0,.1,2,'black',name='Rod',nc=1),k.ball(0,15,0,2.6,'mirror',name='MirrorBall',nc=1,use='disco')))
        for i,(x,z) in enumerate(((-26,22),(-26,34),(-26,46),(26,22),(26,34),(26,46),(-14.6,20.6),(14.6,20.6))): P(b,x,z,'F',roundtable,6 if abs(x)>20 else 5,'petal_white','gold',('petal_pink','petal_red','petal_yellow')[i%3],5)
        P(b,0,20.6,'F',cake,5,'petal_white','petal_pink'); P(b,-35.5,28,'R',lambda k:(k.box(-7,7,0,3,-2.4,0,'petal_white','Buffet'),k.box(-7.2,7.2,3,3.15,-2.6,0,'gold','BuffetTop'),[food(k,-6+1.5*i,3.15,-1.2,i) for i in range(9)],k.box(-.6,.6,3.15,3.8,-.6,-.3,'gold','MenuCard',nc=1,use='order',ua=dict(Items='Party cake|Fruit juice|Mini pizza',What='Party food')))); P(b,35.5,28,'L',juicebar,10,4)
        with b.group('Chandeliers'):
            for x in(-20,20):
                for z in(26,42): b.cyl(x,16.6,z,.12,2.8,'gold',name='Rod',nc=1); b.cyl(x,15,z,5,.25,'gold',name='Ring',nc=1); [b.ball(x+2.3*math.cos(a*math.pi/4),15.5,z+2.3*math.sin(a*math.pi/4),.55,'neon',name='PendantLamp',nc=1,**(dict(light=[24,.7]) if a%4==0 else {})) for a in range(8)]; b.ball(x,14.4,z,1,'glass',name='Crystal',nc=1)
        for x in(-34,34): P(b,x,17,'F',balloon,('petal_pink','petal_white','gold'),7,5)
        npc(b,-26,22-3.8,'B','Uncle Samir','Guest',['What a lovely party!','Have you tried the cake?'],'#2f3237','#2f3237','sit',1.45); npc(b,6,31,'F','Tala','Guest',['Come and dance!','I love this song.'],'#8465b5','#2c3e5c','dance'); npc(b,-5,35,'B','Rayan','Guest',['Watch my moves!'],'#3f7fc4','#2f3237','dance')
        # garden
        with b.group('HallGarden'):
            lot(b,-48,48,56.5,140,'grass',[(-4,4,56.5,124),(-14,14,112,130)]); lot(b,-4,4,56.5,112,'paving'); lot(b,-14,14,112,130,'paving'); b.box(-3,3,-.1,.04,62,120,'petal_white','AisleCarpet',nc=1); P(b,0,121,'F',lambda k:(k.box(-8,8,-.1,1,-3,7,'oakw','Platform'),k.box(-5,5,-.1,.5,-4.4,-3,'oakw','Step'))); P(b,0,124,'F',flowerarch,10,12,y=1)
            for i in range(5):
                for s in(-1,1):
                    for k in range(3): 
                        with b.at(s*(5.6+2.6*k),0,82+5.6*i,'B'): schair(b,'whiteboard')
                    bucket(b,s*3.7,80+5.6*i,('petal_pink','petal_white','petal_red')[i%3],-.1,4)
            for s in(-1,1):
                P(b,s*22,72,'F',fountain,9,4); P(b,s*30,100,'F',tree,17,1.3); P(b,s*40,72,'F',tree,16,1.2); P(b,s*40,124,'F',tree,17,1.3); P(b,s*24,122,'F',flowerbed,12,4,('petal_pink','petal_white','petal_red')); P(b,s*20,90,'L' if s>0 else 'R',flowerbed,16,3,('petal_red','petal_pink')); P(b,s*9,66,'F',balloon,('petal_pink','petal_white'),6,4); b.box(s*47,s*48,-.1,5,56.5,139,'leaf','Hedge')
                for i in range(7): b.ball(s*(5.6),8.6-.6*math.sin(math.pi*((i*2)%6)/6),64+8*i,.45,'neon',name='FairyLight',nc=1,**(dict(light=[14,.6]) if i%2 else {})); b.cyl(s*5.6,4.2,64+16*(i//2),.3,8.6,'white',name='LightPost') if i%2==0 else None
            b.box(-48,48,-.1,5,139,140,'leaf','Hedge')
def cinema(b):
    """Starlight Cinema: lobby with popcorn, two screens. 72 wide, 64 deep"""
    b.start=(0,-16); 
    with b.group('StarlightCinema'):
        ground(b,-50,50,-30,76)
        W=dict(sto='wall_navy',sti='wall_dark',fr='gold')
        with b.group('Walls'):
            b.ext('x',0,-36.45,36.45,[(-26,14,10,'win',dict(sill=.6,div=4)),(-3.05,6,9.6,'glass',dict(hinge=-1)),(3.05,6,9.6,'glass',dict(hinge=1)),(26,14,10,'win',dict(sill=.6,div=4))],-1,y1=25.9,**W); b.ext('x',64,-36.45,36.45,[(-32,4.4,9,'door',dict(st='red')),(32,4.4,9,'door',dict(st='red'))],1,y1=25.9,**W); b.ext('z',-36,.45,63.55,[],-1,y1=25.9,**W); b.ext('z',36,.45,63.55,[],1,y1=25.9,**W)
            b.box(-20,20,11.4,16,-7,-.45,'red','Marquee'); b.box(-19.6,19.6,11.25,11.4,-6.8,-.6,'neon_white','MarqueeLight',nc=1,light=[26,1]); b.sign(0,13.7,-7,36,3.6,'NOW SHOWING:  THE LAST LIFT  *  CAT IN SPACE',st='whiteboard',color='#b0322e',d=.1)
            for i in range(20): b.ball(-19+2*i,16.2,-7,.5,'neon_amber',name='Bulb',nc=1)
            b.box(-14,14,17.4,24,-1.4,-.45,'navyp','SignPlate'); b.sign(0,20.7,-1.4,26,5,'STARLIGHT',st='navyp',color='#ffd75e',d=.1)
            for s in(-1,1): b.box(s*15,s*18,0,30,-1.6,-.45,'gold','Tower'); [b.box(s*15.3,s*17.7,y,y+.4,-1.75,-1.6,'neon_amber','TowerLight',nc=1) for y in range(2,30,4)]
            b.cyl(0,27.5,-1,3.4,.4,'gold','z','Star',nc=1)
        flatroof(b,-36.8,36.8,-.8,64.8,26,'wall_navy','concrete',1.4,'gold')
        b.room('Cinema lobby',-36,36,0,22,'carpet_red'); b.slab(-35.55,35.55,.45,22,top=14,st='wall_navy'); b.room('Screen one',-36,0,22,64,'carpet_navy'); b.room('Screen two',0,36,22,64,'carpet_red')
        b.wall('x',22,-35.55,35.55,[(-26,6,10),(26,6,10)],st='wall_navy',y1=25); b.wall('z',0,22.3,63.55,st='wall_dark',y1=25,t=1)
        # lobby
        with b.group('SnackBar'),b.at(0,0,21.7):
            b.box(-11,11,0,3.2,-7,-5.2,'red','Counter'); b.box(-11.2,11.2,3.2,3.4,-7.3,-5,'marble','Top'); b.box(-11,11,0,3.2,-1.6,0,'red','BackUnit'); b.box(-11,11,3.2,3.35,-1.7,0,'marble','Top')
            with b.group('PopcornMachine'): b.box(-9,-5.6,3.35,4,-1.5,-.1,'red','Base'); b.box(-8.9,-5.7,4,6.6,-1.4,-.2,'glass','Glass',nc=1); b.box(-9,-5.6,6.6,7.4,-1.5,-.1,'red','Top',nc=1); [b.ball(-8.4+.42*(i%7),4.2+.3*(i//7),-.8+.2*(i%3-1),.5,('creamp','petal_yellow')[i%2],name='Popcorn',nc=1) for i in range(20)]
            [b.cyl(2+1.1*i,3.95,-.8,.6,1.2,('red','whiteboard')[i%2],name='Cup',nc=1) for i in range(7)]
            for x,t in((-7.4,'POPCORN\nSweet   Salty'),(0,'DRINKS\nLemonade  Slush'),(7.4,'SNACKS\nNachos  Hot dog')):
                with b.at(x,0,0): menu(b,t,6.4,3,7.6,'#ffd75e','navyp')
            with b.at(-4,0,-5.6): till(b,'Popcorn|Lemonade|Nachos|Hot dog','Cinema snacks',3.4)
            with b.at(5,0,-5.6): till(b,'Popcorn|Slush|Candy','Cinema snacks',3.4)
            npc(b,-4,-3.4,'F','Nabil','Popcorn chef',['Sweet or salty?','The film starts in a minute!','Screen one is on your left.'],'#cf4a3d')
        for i,(x,t,c) in enumerate(((-32,'THE LAST\nLIFT','teal'),(-20,'CAT IN\nSPACE','purple'),(20,'DESERT\nRACE','orange'),(32,'THE BIG\nPANCAKE','green'))): 
            with b.at(x,0,21.7): b.box(-2.4,2.4,2.6,9.2,-.2,0,'gold','PosterFrame',nc=1); b.box(-2.2,2.2,2.8,9,-.25,-.2,c,'Poster',nc=1,text=t,tc='#ffffff'); b.box(-2.2,2.2,9.3,9.45,-.4,-.1,'neon','PosterLight',nc=1)
        P(b,-30,7,'R',sofa,8,'red','mustard'); P(b,30,7,'L',sofa,8,'red','mustard'); [P(b,-35.4,4+4.4*i,'R',arcade,i+1) for i in range(3)]; P(b,35.4,14,'L',vending,'Water|Slush|Chocolate'); [b.downlight(x,z,13) for x in(-24,0,24) for z in(6,)]; [b.sign(x,11.4,21.65,6,1.2,t,st='navyp',color='#ffd75e') for x,t in((-26,'SCREEN 1'),(26,'SCREEN 2'))]
        # two auditoriums, screen on the far wall, rows step down towards it
        for m,c,kind in((-1,'red','cinema'),(1,'blue','cinema')):
            with b.group('Screen1' if m<0 else 'Screen2'),b.at(m*18,0,0):
                b.box(-14,14,3.6,16.4,63.1,63.4,'screen','Screen',use='tv',ua=dict(Kind=kind,Film=1 if m<0 else 2)); b.box(-14.6,14.6,3,3.6,62.9,63.5,'black','ScreenFrame',nc=1); b.box(-14.6,14.6,16.4,17,62.9,63.5,'black','ScreenFrame',nc=1)
                for s in(-1,1): b.box(s*14.2,s*16.6,0,18,62.6,63.4,c,'Curtain',nc=1)
                for r in range(6):
                    y=4.8-.96*r; z0=30+4.6*r
                    b.box(-12,12,0,y,z0,z0+4.6,'carpet_grey','Riser') if y>.1 else None
                    for i in range(8): x=-10.5+3*i; b.seat(x-1.1,x+1.1,y+1.1,y+1.45,z0+1.2,z0+3,c); b.box(x-1.2,x+1.2,y,y+1.1,z0+1.2,z0+2.9,'dark','SeatBase',nc=1); b.box(x-1.1,x+1.1,y+1.4,y+3.8,z0+.7,z0+1.2,c,'SeatBack',nc=1); b.box(x+1.2,x+1.6,y+1,y+2.4,z0+1,z0+2.9,'dark','ArmRest',nc=1) if i<7 else None
                for s in(-1,1):                                    # side steps down
                    for k in range(5): b.box(s*12,s*16.6,0,4.8-.96*k,30+4.6*k,34.6+4.6*k,'carpet_grey','AisleStep'); b.box(s*12.05,s*12.2,4.8-.96*k,5-.96*k,30+4.6*k,34.6+4.6*k,'neon_amber','AisleLight',nc=1)
                b.box(-12,12,0,4.8,27.6,30,'carpet_grey','BackRow'); 
                for s in(-1,1): 
                    for k in range(4): b.box(s*12,s*16.6,0,1.2*(4-k),27.6-1.3*k,30-1.3*k-(0 if k==0 else 1.1),'carpet_grey','BackStep')
                b.cyl(0,20,44,1.3,.12,'neon_white',name='HouseLight',nc=1,light=[30,.35],use='houselight'); [b.box(s*17-.1,s*17+.1,7,11,z-1.6,z+1.6,('navy','clay')[m>0],'WallPanel',nc=1) for s in(-1,1) for z in(36,46,56)]
        for x in(-26,26): b.downlight(x,25,24.6,18,.5)
def supermarket(b):
    """Fresh Basket supermarket. 60 wide, 52 deep, car park in front is made by the city"""
    b.start=(0,-14); b.ceil=15
    with b.group('FreshBasket'):
        ground(b,-44,44,-24,64); W=dict(sto='brick_white',sti='wall',fr='green')
        with b.group('Walls'):
            b.ext('x',0,-30.45,30.45,[(-21,14,11,'win',dict(sill=.6,div=4)),(-3.05,6,9.6,'glass',dict(hinge=-1)),(3.05,6,9.6,'glass',dict(hinge=1)),(21,14,11,'win',dict(sill=.6,div=4))],-1,**W); b.ext('x',52,-30.45,30.45,[(24,5,9,'door',dict(st='green'))],1,**W); b.ext('z',-30,.45,51.55,[],-1,**W); b.ext('z',30,.45,51.55,[],1,**W)
            b.box(-31.1,31.1,12.4,17.6,-1.6,-.45,'green','Fascia'); b.sign(0,15,-1.6,30,4,'FRESH BASKET',st='green',color='#ffffff',d=.1); b.ball(-20,15,-1.8,3,'orange',name='LogoFruit',nc=1); b.box(-20.2,-19.8,16.2,17.2,-1.9,-1.7,'leaf','LogoLeaf',nc=1); b.box(-9,9,10.6,11.2,-7,-.45,'green','Canopy'); [b.cyl(s*8.4,5.3,-6.4,.6,10.6,'white',name='Post') for s in(-1,1)]
        flatroof(b,-30.8,30.8,-.8,52.8,16,'brick_white','concrete',1.4,'white'); b.room('Supermarket',-30,30,0,40,'ctile'); b.room('Store room',-30,30,40,52,'concrete'); b.wall('x',40,-29.55,29.55,[(24,5,9,'door',dict(st='steel'))])
        with b.group('Checkouts'):
            for i in range(3):
                with b.at(-20+7.4*i,0,9): 
                    b.box(-1.5,1.5,0,3,-3.6,3.6,'grey','CheckoutDesk'); b.box(-1.3,1.3,3,3.06,-1,3.5,'dark','Belt',nc=1); b.box(-.7,.7,3,4.6,-2.2,-1.9,'dark','Till',nc=1,use='order',ua=dict(Items='Apple|Bread|Milk|Chocolate',What='Checkout')); b.box(-1.5,1.5,9,10.2,-.1,.1,'green','LaneSign',nc=1,text=str(i+1),tc='#ffffff'); b.box(-.06,.06,4.6,9,-.06,.06,'steel','Rod',nc=1); [b.box(-.9+.9*k,-.3+.9*k,3.06,3.7,1+.7*k,1.6+.7*k,('red','yellow','blue')[k],'Shopping',nc=1) for k in range(3)]
            npc(b,-17.4,9,'L','Farah','Cashier',['Did you find everything?','The mangoes are very sweet today.'],'#5aa469'); npc(b,-10,9,'L','Dan','Cashier',['Next, please!','Bag for that?'],'#5aa469')
        for i,x in enumerate((-20,-9,2)): P(b,x,24,'L',gondola,18,i,False,('Snack','Cereal','Juice box')[i])
        with b.group('FruitStand'):
            for i,(c,n) in enumerate((('red','Apple'),('orange','Orange'),('petal_yellow','Banana'),('lime','Green apple'),('purple','Plum'),('green','Watermelon'))): crate(b,12+2.8*(i%3),8+3.4*(i//3),c,6,2.6,n,2.5)
            b.box(10.4,19.2,0,2.1,6.4,13,'oakw','StandTable'); [b.box(x-.1,x+.1,0,9.6,13,13.2,'oakw','StandPost',nc=1) for x in(10.6,19)]; b.sign(14.8,9,13,8.6,1.6,'FRESH FRUIT',st='green',color='#ffffff')
        with b.group('FridgeWall'),b.at(29.5,0,24,'L'):
            for i in range(6): 
                with b.at(-12.5+5*i,0,0): (b.box(-2.45,2.45,0,1,-2.4,0,'white','FridgeBase'),b.box(-2.45,2.45,8.8,9.6,-2.4,0,'white','FridgeTop'),b.box(-2.45,2.45,1,8.8,-.2,0,'neon_white','FridgeBack',nc=1),b.box(-2.4,2.4,1,8.8,-2.4,-2.3,'glass','FridgeDoor',use='take',ua=dict(Item=('Milk','Orange juice','Yogurt','Cheese','Water','Ice cream')[i])),[b.box(-2.3,2.3,y,y+.1,-2,-.2,'glass','Shelf',nc=1) for y in(3.4,6)],[b.cyl(-1.6+1.07*j,y+.6,-1.2,.7,1.1,('whiteboard','orange','petal_pink','petal_yellow','blue','mint')[(i+q)%6],name='Bottle',nc=1) for q,y in enumerate((1.05,3.5,6.1)) for j in range(4)])
        P(b,-10,39.7,'F',servery,16,'Fresh fish|Cheese|Olives','Deli counter'); npc(b,-10,36.8,'F','Musa','Deli chef',['Try the olives!','Fresh this morning.'],'#fafafa'); P(b,12,33,'F',lambda k:gondola(k,12,3,False,'Bread'))
        for i in range(4): 
            with b.at(24+1.4*(i%2),0,2.4+2.6*i,'F'),b.group('Trolley'): b.box(-1,1,1.6,3,-1.3,1.1,'glass_rail','Basket',nc=1); b.box(-1.05,1.05,3,3.12,-1.35,1.15,'steel','Rim',nc=1); b.box(-1,1,3.4,3.55,1.4,1.55,'green','Handle',nc=1); [b.cyl(s*.8,.3,z,.5,.2,'tyre','x','Wheel',nc=1) for s in(-1,1) for z in(-1,1)]; [b.box(s*.9-.05,s*.9+.05,.4,3.4,1.1,1.25,'steel','Frame',nc=1) for s in(-1,1)]
        for x in(-20,0,20):
            for z in(10,28): b.box(x-3,x+3,14.6,14.8,z-.5,z+.5,'neon_white','ShopLight',nc=1,light=[32,.9])
        b.downlight(0,46); [P(b,-24+7*i,51.4,'F',lambda k:[k.box(-2.4,.2,0,2.4,-2.4,-.1,'card','Box'),k.box(.3,2.4,0,1.8,-2.2,-.1,'card','Box'),k.box(-2,0,2.4,4.2,-2.2,-.2,'card','Box')]) for i in range(5)]
def drivethrough(b):
    """Cloud Cup: small coffee shop with a car window on the right side (+X)"""
    b.start=(0,-12)
    with b.group('CloudCup'):
        ground(b,-28,34,-20,52); W=dict(sto='plaster_white',sti='wall',fr='blue')
        with b.group('Walls'):
            b.ext('x',0,-16.45,16.45,[(-9.6,9,9.6,'win',dict(sill=1,div=3)),(0,5,9,'glass'),(9.6,9,9.6,'win',dict(sill=1,div=3))],-1,**W); b.ext('x',34,-16.45,16.45,[(-11,4.4,9,'door',dict(st='blue'))],1,**W); b.ext('z',-16,.45,33.55,wins(3,22,2,7,1,9.6),-1,**W); b.ext('z',16,.45,33.55,[(24,6,8.4,'win',dict(sill=3.4,div=2))],1,**W)
            b.box(-17,17,10.6,13.6,-1.4,-.45,'blue','Fascia'); b.sign(0,12.1,-1.4,16,2.4,'CLOUD CUP',st='blue',color='#ffffff',d=.1); P(b,16.5,24,'R',lambda k:awning(k,10,10,5,('blue','whiteboard')))
        flatroof(b,-16.8,16.8,-.8,34.8,14,'plaster_white','concrete',1.4,'blue')
        with b.group('GiantCup'),b.at(-8,15,6): b.cyl(0,3.4,0,5.4,6.8,'whiteboard',name='Cup',nc=1); b.cyl(0,3.4,0,5.6,2.6,'blue',name='Sleeve',nc=1); b.cyl(0,7,0,5.8,.6,'choc',name='Lid',nc=1); b.ball(-1.2,9,0,2.6,'petal_white',name='Cloud',nc=1); b.ball(1,9.4,0,3.2,'petal_white',name='Cloud',nc=1); b.ball(2.6,8.9,0,2,'petal_white',name='Cloud',nc=1)
        b.room('Coffee shop',-16,16,0,34,'ctile_blue'); P(b,3,33.5,'F',cafecounter,17,'Cloud latte|Iced tea|Hot chocolate','Muffin|Cookie|Croissant','blue','whiteboard','MENU',None,('Kim','Barista',['Welcome to Cloud Cup!','You can also order from your car.'],'#3f7fc4'))
        npc(b,13,24,'R','Zed','Window server',['Order at the window!','Drive safely!'],'#3f7fc4'); b.box(14.6,15.5,0,3.3,20,28,'blue','WindowCounter')
        P(b,-10.6,5.2,'F',booth,'blue',5); P(b,-10.6,15,'F',booth,'teal',5); P(b,9,7,'F',ctable,3,'sage','oakw'); P(b,0,13,'F',ctable,3,'mustard','oakw'); P(b,-13,24.6,'F',beanbag,'blue'); P(b,-9.6,26,'F',beanbag,'mint'); [b.downlight(x,z) for x in(-8,8) for z in(8,22)]
        with b.group('OrderPoint'),b.at(-6,-.1,36.6,'B'): b.box(-1.6,1.6,0,8,-.4,.4,'dark','OrderBoard'); b.sign(0,5.4,-.4,2.9,4.6,'ORDER\nHERE',st='blue',color='#ffffff'); b.box(-.6,.6,2,2.8,-.5,-.4,'neon_green','OrderButton',nc=1,use='order',ua=dict(Items='Cloud latte|Iced tea|Donut',What='Drive-through'))
def clinic(b):
    """Sunny Clinic: reception, doctor, dentist, ward, eye test. 60 wide, 44 deep"""
    b.start=(0,-14)
    with b.group('SunnyClinic'):
        ground(b,-44,44,-24,56); W=dict(sto='plaster_white',sti='wall',fr='teal'); D=dict(st='teal')
        with b.group('Walls'):
            b.ext('x',0,-30.45,30.45,[*wins(-29,-9,2,7),(-3.05,6,9.6,'glass',dict(hinge=-1)),(3.05,6,9.6,'glass',dict(hinge=1)),*wins(9,29,2,7)],-1,**W); b.ext('x',44,-30.45,30.45,[*wins(-29,-5,2,7,4),(0,4.4,9,'door',D),*wins(5,29,2,7,4)],1,**W); b.ext('z',-30,.45,43.55,wins(4,40,3,6),-1,**W); b.ext('z',30,.45,43.55,wins(4,40,3,6),1,**W)
            b.box(-31,31,10.9,13.6,-1.2,-.45,'teal','Fascia'); b.sign(4,12.2,-1.2,24,2.2,'SUNNY CLINIC',st='teal',color='#ffffff',d=.1); b.box(-13,-10.4,11.9,12.5,-1.4,-1.2,'whiteboard','Plus',nc=1); b.box(-12,-11.4,11,13.4,-1.42,-1.2,'whiteboard','Plus',nc=1); b.box(-10,10,10,10.6,-9,-.45,'teal','Canopy'); [b.cyl(s*9.4,5,-8.4,.6,10,'white',name='Post') for s in(-1,1)]
        flatroof(b,-30.8,30.8,-.8,44.8,14,'plaster_white','concrete',1.4,'teal')
        b.room('Waiting room',-30,30,0,16,'ctile_mint'); b.room('Hall',-30,30,16,22,'ctile_mint'); b.room('Doctor',-30,-14,22,44,'ctile'); b.room('Dentist',-14,2,22,44,'ctile_blue'); b.room('Ward',2,30,22,44,'ctile')
        b.wall('x',16,-29.55,29.55,[(-20,8,10),(0,8,10),(20,8,10)]); b.wall('x',22,-29.55,29.55,[(-22,4.4,9,'door',D),(-6,4.4,9,'door',D),(12,6,9.4)]); b.wall('z',-14,22.3,43.55); b.wall('z',2,22.3,43.55)
        P(b,-10,13.4,'F',reception,9,'teal','white','RECEPTION'); npc(b,-11,14.65,'F','Hala','Receptionist',['Hello! Are you feeling well today?','The doctor is free now.'],'#3a9a98')
        for x in(12,15,18,21,24): P(b,x,1.2,'B',schair,'teal')
        for x in(-26,-23,-20): P(b,x,1.2,'B',schair,'teal')
        P(b,29.6,10,'L',aquarium,8); P(b,-29.6,10,'R',noticeboard,7); P(b,18,9,'F',lambda k:(k.box(-2,2,0,1.2,-1.4,1.4,'oakw','ToyTable'),[k.box(-1.4+.9*i,-.7+.9*i,1.2,1.9,-.4,.3,c,'ToyBlock',nc=1) for i,c in enumerate(('red','blue','yellow'))])); [b.downlight(x,8) for x in(-20,0,20)]; [b.downlight(x,19) for x in(-20,0,20)]
        def hbed(k,c='petal_blue'): k.box(-1.7,1.7,1.6,2.4,-7,0,'whiteboard','BedFrame'); k.box(-1.6,1.6,2.4,2.9,-6.9,-.2,'linen','Mattress',**lie(k,3.4)); k.box(-1.6,1.6,2.9,3.05,-6.9,-2.6,c,'Blanket',nc=1); k.box(-1.1,1.1,2.9,3.25,-1.7,-.4,'whiteboard','Pillow',nc=1); k.box(-1.8,1.8,0.4,4.4,-.2,.05,'lightgrey','HeadBoard'); [k.cyl(s*1.4,.4,z,.6,.3,'dark','x','Wheel',nc=1) for s in(-1,1) for z in(-6.4,-.8)]
        P(b,-29.5,33,'R',hbed); P(b,-18,43.5,'F',desk,6,'oakw'); npc(b,-24,28,'B','Dr. Samir','Doctor',['Say aaah!','Drink water and sleep early.','You are as fit as a fiddle.'],'#fafafa','#3a9a98'); P(b,-14-E,30,'L',lambda k:(k.box(-1.6,1.6,3,8.6,-.1,0,'whiteboard','EyeChart',nc=1),[k.box(-.2-.16*(4-i),.2+.16*(4-i),7.6-1.05*i,8.2-1.05*i,-.14,-.1,'dark','EyeLetters',nc=1) for i in range(5)])); P(b,-26,43.5,'F',wardrobe,5,'white','white'); b.downlight(-22,33)
        with b.group('DentistChair'),b.at(-6,0,33): b.box(-1.5,1.5,1.6,2,-3.6,1.6,'teal','Chair',**lie(b,3)); b.box(-.6,.6,0,1.6,-1.4,0,'white','ChairBase'); b.slope(-1.5,1.5,1.5,2,3.4,3.8,.4,'teal','ChairBack',nc=1); b.cyl(3,4.6,1,.3,9.2,'white',name='LampPole'); b.box(-.1,3.1,9,9.2,.9,1.1,'white','LampArm',nc=1); b.cyl(0,8.8,1,1.6,.3,'neon_white',name='DentistLamp',nc=1,light=[14,.8],use='lamp')
        npc(b,-9.4,32,'R','Dr. Lina','Dentist',['Brush twice a day!','No sweets after ten.'],'#fafafa','#3f7fc4'); P(b,-4.85,43.5,'F',vanity,4.8,1,'white'); P(b,2-E,38,'L',lambda k:(k.box(-3,3,2.6,8.4,-.1,0,'petal_blue','ToothPoster',nc=1),k.ball(0,6,-.2,2.2,'whiteboard',name='Tooth',nc=1),k.ball(-.6,4.8,-.2,1.1,'whiteboard',name='Tooth',nc=1),k.ball(.6,4.8,-.2,1.1,'whiteboard',name='Tooth',nc=1))); b.downlight(-6,38)
        for i,x in enumerate((6.4,13.4,20.4,26.8)): P(b,x,43.5,'F',hbed,('petal_blue','mint','petal_pink','petal_yellow')[i]); b.box(x+2.6,x+2.7,1,9,35.6,43.4,'mint','Screen_Cloth',nc=1) if i<3 else None
        npc(b,16,31,'B','Nurse Noor','Nurse',['Rest is the best medicine.','You can lie down on any bed.'],'#3f7fc4','#fafafa'); P(b,29.5,27,'L',vanity,5,1,'white'); [b.downlight(x,33) for x in(9,23)]
def firestation(b):
    """Fire Station One: two bays, pole, bunk room. 60 wide, 44 deep"""
    b.start=(0,-20)
    with b.group('FireStation'):
        ground(b,-44,44,-36,56); W=dict(sto='brick',sti='wall',fr='white')
        with b.group('Walls'):
            b.ext('x',0,-30.45,30.45,[(-22,12.6,12.4,'arch'),(-7,12.6,12.4,'arch'),(6,4.6,9,'door',dict(st='red')),*wins(10,29,2,6)],-1,y1=14,**W); [P(b,x,0,'F',roller,12.5,12.35,'red') for x in(-22,-7)]; b.ext('x',44,-30.45,30.45,[(-14.5,5,9,'door',dict(st='red')),*wins(2,29,3,5,4)],1,y1=14,**W); b.ext('z',-30,.45,43.55,wins(3,41,3,6,6,11),-1,y1=14,**W); b.ext('z',30,.45,43.55,wins(3,41,3,6),1,y1=14,**W)
            with b.at(0,14,0): b.ext('x',0,-.45,30.45,wins(1,29,3,6),-1,**W); b.ext('x',44,-.45,30.45,wins(1,29,3,6),1,**W); b.ext('z',0,.45,43.55,wins(3,41,3,5),-1,**W); b.ext('z',30,.45,43.55,wins(3,41,3,5),1,**W)
            b.box(-30.9,30.9,13.9,14.5,-.9,-.45,'white','Band'); b.box(-28,-1,15,18.6,-1.5,-.8,'red','SignBoard'); b.sign(-14.5,16.8,-1.5,26,3,'FIRE STATION ONE',st='red',color='#ffffff',d=.1)
        flatroof(b,-30.8,-.2,-.8,44.8,15,'brick','concrete',2,'white'); flatroof(b,-.8,30.8,-.8,44.8,28,'brick','concrete',1.6,'white')
        b.room('Engine hall',-30,0,0,44,'concrete'); b.room('Ready room',0,30,0,22,'ctile_check'); b.room('Gear room',0,30,22,44,'ctile'); b.wall('z',0,.45,43.55,[(12,6,10),(33,6,10)]); b.wall('x',22,.3,29.55,[(8,6,10)])
        [b.box(x-.2,x+.2,0,.03,2,42,'yellow','BayLine',nc=1) for x in(-29,-14.5,-1.4)]; P(b,-7,43.4,'F',lambda k:[k.box(-5,5,y,y+.2,-1.8,0,'steel','Shelf') for y in(1,4,7)]+[k.cyl(-4+1.9*i,1.9+3*(i%3),-.9,1.4,1.2,('red','yellow')[i%2],'z','HoseRoll',nc=1) for i in range(5)])
        P(b,-29.5,28,'R',locker,9,'red',1.6); 
        for i in range(5): 
            with b.at(29.5,0,26+3.4*i,'L'): (b.box(-1.5,-1.4,0,8,-1.8,0,'red','GearSide'),b.box(1.4,1.5,0,8,-1.8,0,'red','GearSide'),b.box(-1.5,1.5,7.9,8,-1.8,0,'red','GearTop'),b.box(-.9,.9,3,6,-1.2,-.5,'orange','FireCoat',nc=1,use='wardrobe',ua=dict(Outfit='Firefighter')),b.ball(0,7,-.9,1.3,'yellow',name='Helmet',nc=1),b.box(-.7,.7,0,1.2,-1.4,-.4,'dark','Boots',nc=1))
        with b.group('FirePole'): b.cyl(4,14,38,.45,28,'brass',name='Pole',nc=1); b.cyl(4,.2,38,4.4,.4,'red',name='PoleMat'); b.box(3.6,4.4,17,18.4,37.6,38.4,'brass','PoleGrip',nc=1,tr=1,use='pole')
        P(b,29.5,8,'L',kitchen,12,'red','marble','oakw'); P(b,12,8,'F',dining,3,'mustard','oakw','black'); P(b,20,21.7,'F',tv,8,'oakw','wall_dark'); npc(b,8,30,'F','Captain Omar','Fire captain',['Ready when the bell rings!','Slide down the pole, it is the fastest way.','Put on a fire coat from the lockers.'],'#cf4a3d','#2f3237'); npc(b,-11,8,'F','Lulu','Firefighter',['I polish the engine every morning.'],'#ee8a3c','#2f3237')
        [b.downlight(x,z) for x,z in((8,6),(22,6),(8,34),(22,34),(-15,34),(-24,20),(-8,8))]
        with b.at(17.4,0,40.8,'B'): b.stairs(5,14,1.3,1,'terrazzo','LR','glass_rail','red')
        with b.group('Upstairs'),b.at(0,14,0):
            hole=(12.3,17.5,22.6,41); b.slab(.45,29.55,.45,43.55,[hole,(2,6,36,40)]); b.room('Bunk room',0,30,0,18,'carpet_navy'); b.room('Gym landing',0,30,18,44,'rubber',holes=[hole,(2,6,36,40)]); b.wall('x',18,.45,29.55,[(6,6,10)]); b.rail('z',12.14,22.8,41); b.rail('z',17.66,22.8,41); b.rail('x',41.16,12.1,17.7); b.rail('x',35.84,1.9,6.1); b.rail('z',1.84,36,40)
            for x in(4.2,11,17.8,24.6): P(b,x,.7,'B',bed,4.6,'navy','mustard','oakw'); P(b,x+2.9,.7,'B',night,'oakw')
            P(b,.6,13.4,'R',locker,5,'blue'); P(b,29.4,13,'L',books,7,7,'oakw'); P(b,22,30,'F',bench); P(b,25,43.3,'F',treadmill); P(b,29.4,36,'L',dumbbells,6); [b.downlight(x,z) for x,z in((8,10),(22,10),(8,30),(24,34))]
def patrol(b):
    """City Patrol: a friendly help desk. No weapons and no cells, on purpose"""
    b.start=(0,-14)
    with b.group('CityPatrol'):
        ground(b,-36,36,-24,50); W=dict(sto='stone',sti='wall',fr='navyp')
        with b.group('Walls'):
            b.shell(-24,24,0,38,F=[*wins(-23,-6,2,6),(0,6,9.6,'glass'),*wins(6,23,2,6)],B=[*wins(-23,-6,2,6,4),(0,4.6,9,'door',dict(st='navyp')),*wins(6,23,2,6,4)],L=wins(3,35,3,6),R=wins(3,35,3,6),**W)
            b.box(-25,25,10.9,13.6,-1.2,-.45,'navyp','Fascia'); b.sign(0,12.2,-1.2,22,2.2,'CITY PATROL',st='navyp',color='#ffffff',d=.1); [b.ball(s*14,12.2,-1.3,1.4,'neon_blue',name='BlueLamp',nc=1) for s in(-1,1)]
        flatroof(b,-24.8,24.8,-.8,38.8,14,'stone','concrete',1.4,'navyp')
        b.room('Help desk',-24,24,0,18,'ctile'); b.room('Control room',-24,0,18,38,'carpet_navy'); b.room('Lost and found',0,24,18,38,'ctile_blue'); b.wall('x',18,-23.55,23.55,[(-14,5,9.4,'door',DK),(14,6,9.4)]); b.wall('z',0,18.3,37.55)
        P(b,0,15,'F',reception,12,'navyp','marble','CAN WE HELP?'); npc(b,-2,16.3,'F','Officer Hadi','City patrol',['How can I help you?','Lost something? Look in the back room.','Always look both ways before you cross.'],'#2c3e5c'); [P(b,x,1.2,'B',schair,'blue') for x in(-20,-17,-14,14,17,20)]; P(b,-23.5,10,'R',noticeboard,7); P(b,23.5,10,'L',plant,5); P(b,8,1.4,'B',plant,5)
        P(b,-12,37.4,'F',lambda k:(k.box(-7,7,3,11,-.4,0,'dark','ScreenWall'),[k.box(-6.6+4.5*i,-2.3+4.5*i,3.4+3.8*j,6.8+3.8*j,-.5,-.4,'screen','Screen',nc=1,**(dict(use='tv',ua=dict(Kind='tv')) if (i+j)%2==0 else {})) for i in range(3) for j in range(2)])); [P(b,x,27,'B',workdesk,'white','navy') for x in(-17,-10)]; b.downlight(-12,28)
        P(b,23.5,28,'L',lambda k:([k.box(-6,6,y,y+.2,-2,0,'oakw','Shelf') for y in(1,4,7)],P(k,-4,-1,'F',bear,'bread',.7,y=1.2),P(k,2,-1,'F',bear,'pink',.6,y=4.2),[k.box(-5+2.4*i,-3.6+2.4*i,7.2,8.4,-1.6,-.4,('red','blue','yellow','teal')[i],'LostBag',nc=1) for i in range(4)],k.ball(4,2.1,-1,1.6,'orange',name='LostBall',nc=1),k.cyl(-1,1.6,-1,1.3,.9,'purple',name='LostHat',nc=1))); npc(b,14,27,'R','Officer Rima','Lost and found',['Someone lost this teddy bear.','Is this your umbrella?'],'#2c3e5c'); P(b,7,37.4,'F',locker,6,'blue'); b.downlight(12,28); [b.downlight(x,8) for x in(-14,0,14)]
