"""Old Town: eight little shops. Every shop looks along -Z, middle of the front wall at 0,0."""
from common import *
from houses import bedroom, floorsofa, beanbag, number
from offices import pod
DK=dict(st='charwood')
def shopshell(b,w,d,wall,trim,door,name,sg,aw,floors=2,floor='oak',cut=None,upwin=3,back=True,top=None,other=()):
    """brick box with a shop front. floors 1 = roof terrace above"""
    h=w/2; ww=(w-9)/2-.6; b.box(-h-8,h+8,-1.1,-.1,-16,d+8,'paving','TestGround')
    with b.group('Front'):
        W=dict(sto=wall,sti='wall_warm',fr=trim)
        b.ext('x',0,-h-.45,h+.45,[(-h+ww/2+1.2,ww,9.4,'win',dict(sill=1.3,div=2)),(0,5,9,'glass',dict(hinge=1)),(h-ww/2-1.2,ww,9.4,'win',dict(sill=1.3,div=2))],-1,**W)
        b.ext('x',d,-h-.45,h+.45,[(h-4,4,8.6,'door',dict(st=door))] if back else [],1,**W); b.ext('z',-h,.45,d-.45,[],-1,**W); b.ext('z',h,.45,d-.45,[],1,**W)
        b.box(-h-.5,h+.5,10.1,12.7,-.78,-.42,sg[0],'Fascia'); b.sign(0,11.4,-.78,w-3,2.1,name,st=sg[0],color=sg[1],d=.08)
        if aw: P(b,0,-.5,'F',awning,w-1.4,9.95,3.6,aw)
        for s in(-1,1): P(b,s*(h-.2),-.5,'F',lantern,7.6,'black',9) if not aw else None
        if floors>1:
            with b.at(0,14,0):
                b.ext('x',0,-h-.45,h+.45,wins(-h+1,h-1,upwin,4.4,2.4,10,div=2),-1,**W); b.ext('x',d,-h-.45,h+.45,wins(-h+1,h-1,2,4.4,2.6,9.6),1,**W); b.ext('z',-h,.45,d-.45,[],-1,**W); b.ext('z',h,.45,d-.45,[],1,**W)
                filler(b,-h,h,0,d,-1,0,wall); b.box(-h-.6,h+.6,-1.05,-.2,-.8,-.45,trim,'Band')
    b.room('Shop',-h,h,0,d,floor,holes=[o[1:5] for o in other]); y=14*floors
    for o in other: b.room(*o)
    with b.at(0,y,0):
        cap=[cut] if (floors==1 and cut) else []
        if top=='gable':
            b.slab(-h+.45,h-.45,.45,d-.45); 
            with b.at(0,0,0,'L'): b.gable(-d,0,-h,h,-1,h*.72,'roof_tile' if wall!='brick' else 'roof_dark',wall,over=.9,ends=.9)
            b.cyl(0,3,-.5,2.4,.2,trim,'z','RoundWindow',nc=1); b.cyl(0,3,-.62,1.9,.2,'glass_ext','z','RoundWindow',nc=1)
        else: flatroof(b,-h-.6,h+.6,-.6,d+.6,0,wall,'concrete' if floors>1 else 'oak',2.2 if floors>1 else 3,trim,holes=cap)
def upstairs(b,w,d,name,st='oak',x0=None):
    """stairs along the right wall and the floor above; returns the hole"""
    h=w/2; x1=h-.5; x0=x1-4.6; z=d-22.4
    with b.at(x0,0,z): b.stairs(4.6,14,1.3,1,st,'L','glass_rail','black')
    hole=(x0-.05,h-.45,z-.2,z+18.2); return hole
def upper(b,w,d,name,st,hole):
    h=w/2; b.slab(-h+.45,h-.45,.45,d-.45,[hole]); b.room(name,-h,h,0,d,st,holes=[hole]); b.rail('z',hole[0]-.16,hole[2],hole[3]); b.rail('x',hole[2]-.16,hole[0]-.1,h-.45)
def coffeeshop(b):
    """Bean & Dream: coffee downstairs, lounge upstairs"""
    w,d=30,40; b.start=(0,-10)
    with b.group('BeanAndDream'):
        shopshell(b,w,d,'brick','charwood','teal','BEAN & DREAM',('charwood','#ffe3b5'),('teal','creamp'),2,'walnut_floor')
        P(b,-14.5,24,'R',cafecounter,20,'Latte|Cappuccino|Hot chocolate','Croissant|Donut|Cupcake','teal','oakw','COFFEE',['COFFEE\nLatte   Mocha\nCappuccino','WARM\nHot chocolate\nMint tea','COLD\nIced latte\nBerry smoothie','SWEET\nCroissant\nDonut  Cupcake'],('Mia','Barista',['Welcome to Bean & Dream!','Our hot chocolate is the best in town.','There are cosy sofas upstairs.'],'#5a3826'))
        for i,(x,z) in enumerate(((-9,5),(9,5),(1,14),(1,22),(1,30))): P(b,x,z,'F',ctable,2 if i<2 else 3,('cognac','sage','mustard')[i%3],'oakw',2.8,'black',i); P(b,x,z,'F',pendant,1,1,3.6) if i>1 else None
        npc(b,1,14+2.75,'F','Reem','Customer',['I come here every morning.','Try the iced latte!'],'#d9485a','#2c3e5c','sit',1.45); P(b,-13,3,'F',plant,5.5); P(b,14.5,9,'L',art,5,4,('teal','mustard','cream')); P(b,-4,39.5,'F',lambda k:(k.box(-4,4,1.6,9.6,-.3,0,'blackboard','ChalkWall'),k.sign(0,5.8,-.3,7.4,6,'GOOD DAYS\nSTART WITH\nGOOD COFFEE',st='blackboard',color='#fff3dc',d=.05))); 
        for x,z in((-8,12),(-8,28),(8,30),(6,8)): b.downlight(x,z)
        hole=upstairs(b,w,d,'Lounge')
        with b.group('Upstairs'),b.at(0,14,0):
            upper(b,w,d,'Coffee lounge','oak',hole); P(b,-14.5,20,'R',fireplace,8,13); P(b,-7.6,20,'L',sofa,8,'cognac','teal'); P(b,-10.4,20,'R',coffee,3,1.8); P(b,-9,20,'F',rug,10,12,'cream','teal'); P(b,-9,27.6,'F',armchair,'sage'); P(b,-9,12.4,'B',armchair,'mustard')
            for z in(5,): P(b,-9,z,'F',booth,'teal',5); P(b,0,z,'F',booth,'teal',5)
            P(b,-14.5,34,'R',books,8,9,'walnut'); P(b,2,31,'R',piano); P(b,2.6,16,'F',ctable,3,'cognac','oakw'); P(b,11,37.4,'F',plant,5)
            npc(b,1.3,1.9,'B','Jad','Customer',['Shh, I am writing a song.','This booth is the best seat.'],'#3f7fc4','#2f3237','sit',1.5)
            for x,z in((-8,8),(-6,24),(4,24),(-4,35)): b.downlight(x,z)
        P(b,-9,-6,'F',ctable,2,'cognac','oakw',2.6); P(b,9,-6,'F',ctable,2,'cognac','oakw',2.6)
def loaf(b,x,y,z,k):
    if k%3==0: b.cyl(x,y+.25,z,.5,1.5,'bread','z','Baguette',nc=1)
    elif k%3==1: b.ball(x,y+.3,z,.95,'bread',name='Bun',nc=1)
    else: b.box(x-.4,x+.4,y,y+.55,z-.6,z+.6,'bread','Loaf',nc=1)
def bakery(b):
    """Golden Crumb bakery with the baker's flat above"""
    w,d=26,36; b.start=(0,-10); h=13
    with b.group('GoldenCrumb'):
        shopshell(b,w,d,'plaster_yellow','white','brown','GOLDEN CRUMB',('brown','#ffe3b5'),('orange','creamp'),2,'ctile_check',other=[('Bakehouse',-13,13,19,36,'ctile')])
        b.wall('x',19,-12.55,7.6,[(5.7,3.4,9.4)])
        with b.group('BreadWall'):
            for y in(3.2,5.2,7.2): 
                b.box(-11,3.7,y-.15,y,17.2,18.7,'oakw','Shelf'); [loaf(b,-10.2+1.2*i,y,17.9,i+int(y)) for i in range(12)]
            b.box(-11,3.7,0,2.2,17,18.7,'oakw','Cupboard'); b.sign(-3.5,9.7,18.7,9,1.4,'FRESH BREAD EVERY DAY',st='brown',color='#ffe3b5')
        P(b,-7.4,12.6,'F',pastrycase,8,'Croissant|Bread|Cupcake'); P(b,.4,12.6,'F',lambda k:(k.box(-3.2,3.2,0,3.3,-1.9,0,'oakw','Counter'),k.box(-3.3,3.3,3.3,3.45,-2,.1,'marble','Top'),till(k,'Baguette|Cinnamon roll|Birthday cake','Bakery',3.45))); npc(b,.4,14.6,'F','Hassan','Baker',['The bread came out five minutes ago!','I start baking at four in the morning.','Smell that? Cinnamon.'],'#fafafa','#8d9196')
        P(b,-12.5,5,'R',lambda k:(k.box(-1.6,1.6,0,2.6,-3,0,'white','CakeStand'),)); 
        with b.at(-11,2.6,5): cake(b,3,'petal_white','petal_red')
        P(b,8,6,'F',ctable,2,'mustard','oakw'); P(b,11.4,14,'F',plant,4.6); b.downlight(-6,8); b.downlight(6,8); b.downlight(-5,28); b.downlight(8,26)
        with b.group('Bakehouse'):
            P(b,-8,35.4,'F',lambda k:(k.box(-4,4,0,8.6,-4,0,'brick','Oven'),k.box(-2.6,2.6,2.6,5,-4.15,-4,'dark','OvenMouth',nc=1),k.box(-2.4,2.4,2.8,3.4,-4.2,-4.1,'neon_amber','OvenFire',nc=1,light=[14,1],use='cook',ua=dict(Dishes='Bread|Cinnamon roll|Pizza',What='Oven'))))
            P(b,-4,25,'F',lambda k:(k.box(-4,4,0,2.8,-1.4,1.4,'oakw','DoughTable'),k.box(-4.1,4.1,2.8,3,-1.5,1.5,'marble','Top'),[k.ball(-2.6+1.3*i,3.15,0,.8,'creamp',name='Dough',nc=1) for i in range(4)],k.cyl(2.8,3.2,.2,.3,2,'oakw','x','RollingPin',nc=1))); P(b,-12.5,25,'R',lambda k:[k.box(-2.4+2.5*i,-.1+2.5*i,0,2,-1.6,-.1,'card','FlourSack') for i in range(2)]); P(b,4.4,35.4,'F',vanity,3.4,1,'white')
        hole=upstairs(b,w,d,'Flat')
        with b.group('Upstairs'),b.at(0,14,0):
            upper(b,w,d,"Baker's flat",'ash',hole); b.wall('x',20,-12.55,hole[0]-.4,[(-1,4,9,'door',DK)])
            P(b,-12.5,10,'R',kitchen,11,'wall_sage','marble','oakw'); P(b,-4,9,'F',ctable,3,'mustard','oakw',3.2); P(b,4.6,1,'B',sofa,8,'sage','mustard'); P(b,4.6,6.4,'F',coffee,3.4,2); P(b,-7,.6,'B',plant,4.6)
            bedroom(b,-12.5,28,'R',dict(bed='blush',acc='mustard',wood='oakw'),5.6); P(b,-2,35.5,'F',wardrobe,7,'oakw'); P(b,3.4,24,'F',lambda k:lamp(k)); b.downlight(-3,8); b.downlight(-3,28)
def pizzeria(b):
    """Slice of the Moon: brick oven, booths, roof terrace"""
    w,d=28,38; b.start=(0,-10); h=14
    with b.group('SliceOfTheMoon'):
        hole=upstairs(b,w,d,'Terrace','oak'); shopshell(b,w,d,'brick_white','red','red','SLICE OF THE MOON',('navyp','#ffd75e'),('red','whiteboard'),1,'ctile_check',(hole[0],hole[1],hole[2],hole[3]))
        with b.group('PizzaOven'):
            b.box(-12.6,-3.4,0,3.2,31,37.4,'brick','OvenBase'); b.cyl(-8,3.3,34.4,7.4,.3,'stone',name='OvenFloor'); b.ball(-8,3.4,34.6,7,'plaster_terra',name='Dome'); b.box(-9.5,-6.5,3.45,5.2,30.9,31.7,'dark','OvenMouth',nc=1); b.box(-9.2,-6.8,3.5,4.2,30.82,30.9,'neon_amber','OvenFire',nc=1,light=[18,1],use='cook',ua=dict(Dishes='Pizza|Garlic bread|Calzone',What='Pizza oven')); b.cyl(-8,9.8,34.6,1.6,7,'brick',name='OvenPipe')
        P(b,-5,27.6,'F',lambda k:(k.box(-7.6,5.6,0,3.1,-2,0,'red','Counter'),k.box(-7.8,5.8,3.1,3.3,-2.2,.2,'marble','Top'),[ (k.cyl(-6.4+2.5*i,3.38,-1,1.7,.14,'bread',name='Pizza',nc=1),k.cyl(-6.4+2.5*i,3.47,-1,1.35,.06,('red','petal_yellow','lime')[i%3],name='Topping',nc=1)) for i in range(4)]))
        with b.at(-1,0,27): till(b,'Pizza Margherita|Veggie pizza|Garlic bread','Pizza',3.3)
        npc(b,-6.6,29.2,'F','Marco','Pizza chef',['One moon pizza coming up!','The oven is as hot as the sun.','Extra cheese? Always.'],'#fafafa','#cf4a3d')
        for i,(x,z) in enumerate(((-9.6,5.5),(-9.6,15.5))): P(b,x,z,'R',booth,'red',4.8)
        for i,(x,z) in enumerate(((1.6,6),(1.6,14),(1.6,22),(9,5.6))): P(b,x,z,'F',ctable,3,'red','whiteboard',3,'black',i)
        P(b,-13.5,22.6,'R',menu,'PIZZA\nMargherita\nVeggie\nMoon special',5,4,5); npc(b,1.6,14+2.85,'F','Salma','Customer',['This slice is bigger than my face!'],'#f4c542','#3f7fc4','sit',1.45)
        for x,z in((-8,10),(3,10),(-6,24),(3,30),(-4,35)): b.downlight(x,z)
        with b.group('RoofTerrace'),b.at(0,14,0):
            b.rail('z',hole[0]-.16,hole[2],hole[3]); b.rail('x',hole[2]-.16,hole[0]-.1,h-.1)
            for i,(x,z) in enumerate(((-9,6),(0,6),(9,6),(-9,15),(0,15),(-9,25),(0,25))): P(b,x,z,'F',ctable,2 if i%2 else 3,'red','oakw',2.8,'black',i)
            for x in(-13,13):
                for z in(1,20,37): b.cyl(x,5,z,.35,10,'black',name='LightPost') if not(x>0 and z==20) else None
            for z in(1,37): [b.ball(-10.4+2.6*i,9.6-.5*math.sin(math.pi*(i+1)/10),z,.42,'neon',name='FairyLight',nc=1,**(dict(light=[13,.6]) if i%4==1 else {})) for i in range(9)]
            [b.ball(-13,9.6-.5*math.sin(math.pi*(i+1)/12),3.7+3*i,.42,'neon',name='FairyLight',nc=1,**(dict(light=[13,.6]) if i%4==1 else {})) for i in range(11)]; P(b,-4,36,'F',planter,12,2,1.6)
def bookshop(b):
    """Story Nook: books on two floors"""
    w,d=26,36; b.start=(0,-10)
    with b.group('StoryNook'):
        shopshell(b,w,d,'brick_sand','wall_navy','navyp','STORY NOOK BOOKS',('wall_navy','#ffe3b5'),None,2,'walnut_floor',top='gable')
        for z in(9,17,25): P(b,-12.5,z,'R',books,7.4,10,'walnut')
        P(b,-3.4,35.5,'F',books,9,10,'walnut')
        for z in(14,24):
            for f in'FB': P(b,-3,z,f,books,8,6,'walnut')
        P(b,7,9,'L',lambda k:(k.box(-3,3,0,3.3,-1.8,0,'walnut','Counter'),k.box(-3.2,3.2,3.3,3.5,-2,.1,'oakw','Top'),till(k,'Adventure book|Comic|Bookmark','Books',3.5),k.box(1.6,2.6,3.5,4.3,-1.2,-.6,'book1','BookPile',nc=1))); npc(b,9,9,'L','Idris','Bookseller',['Looking for an adventure?','Click any shelf and I will read with you.'],'#a9683c'); P(b,-8,4.4,'F',lambda k:(k.box(-2,2,0,2.6,-1.3,1.3,'oakw','NewBooks'),[k.box(-1.6+1.1*i,-.8+1.1*i,2.6,3.7,-.3,.1,('book1','book2','book3')[i],'Book',nc=1) for i in range(3)])); P(b,12.4,14.4,'L',art,3,4,('navy','mustard','cream'))
        for x,z in((-6,6),(-8,20),(2,30),(5,14)): b.downlight(x,z)
        hole=upstairs(b,w,d,'Loft')
        with b.group('Upstairs'),b.at(0,14,0):
            upper(b,w,d,'Reading loft','carpet_green',hole); 
            for z in(10,19,28): P(b,-12.5,z,'R',books,8,9,'oakw')
            P(b,-3,35.5,'F',books,9,9,'oakw'); P(b,-4,12,'F',rug,12,11,'mustard','teal'); P(b,-6,15,'F',beanbag,'orange'); P(b,-1,15.4,'F',beanbag,'teal'); P(b,-3.4,8,'B',beanbag,'purple'); P(b,7.6,2,'B',armchair,'sage'); P(b,2,2,'B',armchair,'clay'); P(b,4.8,2.4,'B',lamp); P(b,-3,26,'F',ctable,4,'sage','oakw',3.4); P(b,-9,2.4,'F',globe,0,3)
            npc(b,-1,5,'B','Maya','Story teller',['Once upon a time, a lift wanted to see the stars...','Sit down, I will start again.'],'#8465b5'); b.downlight(-3,10); b.downlight(-3,26); b.downlight(6,8)
def clothes(b):
    """Thread & Thimble: clothes you can try on"""
    w,d=28,38; b.start=(0,-10)
    with b.group('ThreadAndThimble'):
        shopshell(b,w,d,'plaster_lilac','white','purple','THREAD & THIMBLE',('purple','#ffffff'),('purple','creamp'),2,'ash')
        for i,x in enumerate((-11,-7.4,7.4,11)): P(b,x,3,'F',mannequin,('red','teal','mustard','navyp')[i],('navyp','creamp','brown','lightgrey')[i],(None,'brown','red',None)[i])
        for i,(x,z) in enumerate(((-8.4,10),(-8.4,17),(0,13),(-.6,21))): P(b,x,z,'F',rack,7,i*2)
        P(b,-13.4,24,'R',lambda k:([k.box(-4,4,y,y+.15,-1.6,0,'oakw','Shelf') for y in(1.4,3.4,5.4)],[k.box(-3.6+1.5*i,-2.5+1.5*i,y+.15,y+.6,-1.3,-.3,('red','navyp','mustard','teal','blush')[(i+j)%5],'FoldedClothes',nc=1) for j,y in enumerate((1.4,3.4,5.4)) for i in range(5)]))
        with b.group('ChangingRooms'):
            for i in range(3):
                x=-11+4.8*i; b.box(x+2.3,x+2.5,0,8.6,32.4,37.5,'wall_sage','CubicleWall'); P(b,x,37.5,'F',lambda k:(k.box(-1.4,1.4,1,8,-.12,0,'mirror','Mirror',nc=1),k.box(-1.6,1.6,.8,8.2,-.1,-.01,'gold','MirrorFrame',nc=1))); b.cyl(x-.1,8.2,32.5,.12,4.6,'gold','x','CurtainRail',nc=1); b.box(x-2.2,x-1.2,.2,8.1,32.35,32.65,'purple','Cloth',nc=1); b.box(x+1.7,x+2.2,1,5,36.9,37.3,'oakw','Hook',nc=1,use='wardrobe')
        P(b,3,27.8,'F',lambda k:(k.box(-3.4,3.4,0,3.3,-1.9,0,'white','Counter'),k.box(-3.6,3.6,3.3,3.5,-2.1,.1,'marble','Top'),till(k,'T-shirt|Cap|Scarf','Clothes',3.5))); npc(b,3,29.4,'F','Lamia','Stylist',['Click a clothes rail to try an outfit!','That hat was made for you.'],'#ee9ab4','#2f3237'); P(b,11,8,'F',lambda k:(k.box(-1.8,1.8,0,1.4,-1.8,1.8,'blush','Pouf'),))
        for x,z in((-7,8),(-7,22),(4,8),(4,20),(-6,34)): b.downlight(x,z)
        hole=upstairs(b,w,d,'Workshop')
        with b.group('Upstairs'),b.at(0,14,0):
            upper(b,w,d,"Tailor's workshop",'oak',hole)
            for i,z in enumerate((9,17,25)):
                with b.at(-6,0,z): 
                    b.box(-3.4,3.4,2.4,2.6,-1.4,1.4,'oakw','SewingTable'); [b.box(s*3-.15,s*3+.15,0,2.4,-1.2,1.2,'black','Leg') for s in(-1,1)]; b.box(-.4,1.8,2.6,2.9,-.4,.4,'black','SewingMachine',nc=1); b.box(1.2,1.8,2.9,4,-.4,.4,'black','SewingMachine',nc=1); b.box(-.4,1.8,4,4.4,-.35,.35,'black','SewingMachine',nc=1); b.box(-.3,0,3,4,-.15,.15,'steel','Needle',nc=1); b.box(-3,-.6,2.6,2.7,-1,.9,('red','teal','mustard')[i],'Cloth',nc=1); P(b,0,3.4,'F',chair,'cream','black')
            P(b,-13.4,18,'R',lambda k:[(k.box(-6,6,y,y+.15,-1.6,0,'oakw','Shelf'),[k.cyl(-5.2+1.15*i,y+.65,-.8,.95,1.3,('red','teal','mustard','navyp','pink','lime','purple','orange')[(i+int(y))%8],'z','ClothRoll',nc=1) for i in range(10)]) for y in(1,3.2,5.4,7.6)]); P(b,3,5,'F',mannequin,'creamp','creamp'); P(b,8,5,'F',mannequin,'red','red','red'); npc(b,-6,17+3.4,'F','Ziad','Tailor',['Measure twice, cut once.','This coat is for the mayor.'],'#4b7f62','#2f3237','sit',1.45); P(b,-4,37.4,'F',wardrobe,10,'walnut'); b.downlight(-5,12); b.downlight(-5,26); b.downlight(6,8)
def bear(b,c='bread',s=1):
    with b.group('TeddyBear'):
        b.ball(0,1.1*s,0,2*s,c,name='Body',nc=1); b.ball(0,2.6*s,-.1,1.6*s,c,name='Head',nc=1)
        for q in(-1,1): b.ball(q*.6*s,3.25*s,0,.6*s,c,name='Ear',nc=1); b.ball(q*.95*s,1.4*s,-.4*s,.8*s,c,name='Arm',nc=1); b.ball(q*.6*s,.4*s,-.8*s,.9*s,c,name='Leg',nc=1); b.ball(q*.28*s,2.75*s,-.82*s,.18*s,'dark',name='Eye',nc=1)
        b.ball(0,2.45*s,-.85*s,.5*s,'creamp',name='Nose',nc=1)
def rocket(b,s=1):
    """friendly toy space rocket"""
    with b.group('ToyRocket'):
        b.cyl(0,4*s,0,2.6*s,5*s,'whiteboard',name='Body'); b.ball(0,6.6*s,0,2.6*s,'red',name='Nose',nc=1); b.cyl(0,5*s,-1.2*s,1*s,.3*s,'glass_ext','z','Porthole',nc=1); b.cyl(0,5*s,-1.15*s,1.3*s,.25*s,'yellow','z','PortholeRing',nc=1); b.cyl(0,2*s,0,2.7*s,.4*s,'red',name='Ring',nc=1); b.cyl(0,1.2*s,0,1.6*s,.6*s,'grey',name='Engine',nc=1)
        for a in(0,120,240):
            with b.at(turn=a): b.wedge(-.12*s,.12*s,.2*s,2.8*s,1.2*s,2.6*s,'red','F','Fin',nc=1)
def toyshop(b):
    """Toy Rocket: toys, a train table and a play floor upstairs"""
    w,d=26,36; b.start=(0,-10)
    with b.group('ToyRocketToys'):
        shopshell(b,w,d,'plaster_blue','yellow','red','TOY ROCKET',('red','#ffffff'),('yellow','blue'),2,'ash')
        P(b,-9,4.6,'F',rocket,1.2); P(b,9.4,4,'F',bear,'bread',1.2)
        for i,(x,z) in enumerate(((-6.6,13),(-6.6,20))): P(b,x,z,'F',gondola,9,i+1,False,('Teddy bear','Toy car')[i])
        P(b,-12.5,28,'R',lambda k:([k.box(-5,5,y,y+.15,-1.6,0,'whiteboard','Shelf') for y in(1,3.6,6.2)],[P(k,-4+2*i,-.8,'F',bear,('bread','pink','petal_blue','creamp','lime')[(i+j)%5],.55,y=y+.15) for j,y in enumerate((1,3.6)) for i in range(5)],[k.box(-4.6+1.55*i,-3.4+1.55*i,6.35,7.5,-1.3,-.3,('red','yellow','blue','green','purple','orange')[i],'ToyBox',nc=1) for i in range(6)]))
        with b.group('TrainTable'),b.at(1.6,0,15.6):
            b.box(-3.6,3.6,0,2.2,-2.6,2.6,'green','Table'); b.box(-3.5,3.5,2.2,2.3,-2.5,2.5,'grass','Field',nc=1); 
            for i in range(16):
                with b.at(2.6*math.cos(i*math.pi/8),2.3,1.7*math.sin(i*math.pi/8),turn=-i*22.5): b.box(-.12,.12,0,.06,-.55,.55,'dark','Track',nc=1)
            b.spot(-.1,.1,2.3,2.5,-.1,.1,'TrainCentre',use='train',ua=dict(RX=2.6,RZ=1.7)); [b.box(-.35,.35,0+2.36,2.9,z-.3,z+.3,c,'TrainCar',nc=1) for z,c in((-1.7,'red'),)]; b.box(-1.2,-.4,2.3,3,-.4,.4,'plaster_terra','Station',nc=1); b.ball(.8,2.7,.2,.8,'leaf2',name='Tree',nc=1)
        P(b,1,29,'F',lambda k:(k.box(-3.4,3.4,0,3.3,-1.9,0,'yellow','Counter'),k.box(-3.6,3.6,3.3,3.5,-2.1,.1,'whiteboard','Top'),till(k,'Teddy bear|Toy car|Balloon','Toys',3.5))); npc(b,1,30.6,'F','Basil','Toy maker',['Everything here is made for fun.','The train goes round and round!'],'#f4c542','#3f7fc4')
        for x,z in((-6,8),(4,8),(-6,24),(3,24)): b.downlight(x,z)
        hole=upstairs(b,w,d,'Play floor')
        with b.group('Upstairs'),b.at(0,14,0):
            upper(b,w,d,'Play floor','rubber_blue',hole)
            with b.group('BallPit'):
                for a in((-12.4,-2,1,1.5),(-12.4,-2,11.5,12),(-12.4,-11.9,1.5,11.5),(-2.5,-2,1.5,11.5)): b.box(a[0],a[1],0,1.6,a[2],a[3],'red','PitWall')
                r=random.Random(4); [b.ball(r.uniform(-11.2,-3.2),r.uniform(.3,1.1),r.uniform(2.3,10.7),1.1,('red','yellow','blue','lime','pink','orange')[i%6],name='PitBall',nc=1) for i in range(54)]
            for i in range(3): P(b,-12.5,17.4+4.2*i,'R',arcade,i+1)
            P(b,3,24,'F',lambda k:[k.box(-2.4+1.7*(i%3)+.4*(i//3),-.8+1.7*(i%3)+.4*(i//3),1.6*(i//3),1.6*(i//3)+1.55,-.8,.8,('red','blue','yellow','lime','orange','purple')[i],'GiantBlock') for i in range(6) if i<5]); P(b,-4,31,'F',beanbag,'pink'); P(b,-8,32,'F',beanbag,'lime'); P(b,5.6,3,'F',xylophone,8); b.downlight(-6,8); b.downlight(-3,24); b.downlight(6,8)
def bucket(b,x,z,c,y=0,n=5):
    b.cyl(x,y+.6,z,1.2,1.2,'steel',name='Bucket',nc=1)
    for i in range(n): a=i*2*math.pi/n; b.cyl(x+.3*math.cos(a),y+1.6,z+.3*math.sin(a),.1,1.2,'leaf',name='Stem',nc=1) if i%2==0 else None; b.ball(x+.42*math.cos(a),y+2.2+.15*(i%2),z+.42*math.sin(a),.62,c,name='Flower',nc=1,**(dict(use='take',ua=dict(Item='Flowers')) if i==0 else {}))
def florist(b):
    """Petal Street: flowers downstairs, the florist's green flat upstairs"""
    w,d=26,36; b.start=(0,-10); F=('petal_red','petal_pink','petal_yellow','petal_white','petal_blue','orange','purple','pink')
    with b.group('PetalStreet'):
        shopshell(b,w,d,'plaster_green','white','green','PETAL STREET',('green','#ffffff'),('green','whiteboard'),2,'ctile_mint',top='gable')
        for i in range(6): bucket(b,(-11.4+1.7*i) if i<3 else (3.6+1.7*(i-3)+1.4),-2.4,F[i],-.1)
        with b.group('FlowerStand'),b.at(-12.5,0,12,'R'):
            for j in range(3): b.box(-7,7,0 if j==0 else 1.2*j,1.2*(j+1)-.4 if j else .8,-4.4+1.4*j,-3+1.4*j if j<2 else 0,'oakw','Step'); [bucket(b,-6+2*i,-3.7+1.4*j,F[(i+j*3)%8],.8+1.2*j if j else .8,4) for i in range(7)]
        P(b,3,20,'F',lambda k:(k.box(-4,4,0,3.2,-2,0,'oakw','Counter'),k.box(-4.2,4.2,3.2,3.4,-2.2,.1,'marble','Top'),till(k,'Rose bouquet|Sunflower|Little plant','Flowers',3.4),k.box(1.4,3.4,3.4,3.44,-1.6,-.4,'card','WrapPaper',nc=1),k.ball(2.4,3.8,-1,.9,'petal_pink',name='Bouquet',nc=1))); npc(b,2,21.8,'F','Jasmine','Florist',['Every flower has a story.','Roses for a party? I know just the thing.'],'#5aa469')
        P(b,-12.5,27,'R',lambda k:(k.box(-6,6,0,9,-.4,0,'leaf','GreenWall'),[k.ball(-5+1.45*i,2+2.2*(i%4),-.5,.8,F[i],name='Flower',nc=1) for i in range(8)])); P(b,-4,30,'F',tree,9,.5); P(b,1.6,31,'F',plant,6); P(b,-1,9,'F',lambda k:flowerarch(k,5,8)); P(b,-8,34,'F',plant,5)
        for x,z in((-5,8),(4,10),(-4,22),(2,30)): b.downlight(x,z)
        hole=upstairs(b,w,d,'Flat')
        with b.group('Upstairs'),b.at(0,14,0):
            upper(b,w,d,"Florist's flat",'oak',hole); b.wall('x',20,-12.55,hole[0]-.4,[(-1,4,9,'door',DK)])
            P(b,-12.5,10,'R',tv,8,'oakw','wall_sage'); P(b,-4.4,10,'L',sofa,8,'cream','sage'); P(b,-8.4,10,'R',coffee,3.4,2); P(b,-7.2,10,'F',rug,9.4,11,'cream','sage'); P(b,3,2,'B',console,4,'oakw'); P(b,-11,1.6,'F',plant,5); P(b,5.4,2.2,'F',plant,5.5); P(b,9.6,2.2,'F',plant,4.6); P(b,1.4,14,'F',ctable,2,'sage','oakw')
            bedroom(b,-12.5,28,'R',dict(bed='sage',acc='blush',wood='oakw'),5.6); P(b,-2,35.5,'F',wardrobe,7,'oakw'); P(b,3,25,'F',plant,5); b.downlight(-4,8); b.downlight(-4,28)
def cone(b,s=1):
    """giant ice cream"""
    with b.group('GiantCone'):
        for i in range(6): b.cyl(0,(.5+i*.75)*s,0,(.5+.42*i)*s,.78*s,'bread' if i%2 else 'card',name='Cone',nc=1)
        b.ball(0,5.3*s,0,3.1*s,'petal_pink',name='Scoop',nc=1); b.ball(.1*s,7.2*s,0,2.7*s,'creamp',name='Scoop',nc=1); b.ball(0,8.8*s,0,2.2*s,'choc',name='Scoop',nc=1); b.ball(0,10*s,0,.7*s,'red',name='Cherry',nc=1)
def icecream(b):
    """Scoops ice cream with a roof terrace"""
    w,d=26,36; b.start=(0,-10); h=13
    with b.group('Scoops'):
        hole=upstairs(b,w,d,'Terrace','white'); shopshell(b,w,d,'plaster_pink','white','mint','SCOOPS ICE CREAM',('petal_white','#d9485a'),('pink','whiteboard'),1,'ctile_check',hole)
        with b.at(-9,17,3): cone(b,.9)
        with b.group('IceCreamCounter'),b.at(-4,0,24):
            b.box(-7.6,5.6,0,2.9,-2.2,0,'pink','Counter'); b.box(-7.7,5.7,2.9,3.05,-2.3,.1,'whiteboard','Top'); b.box(-7.6,5.6,3.05,4.7,-2.2,-2.12,'glass','Guard',nc=1); b.box(-7.6,5.6,4.7,4.8,-2.25,-1.2,'glass','Guard',nc=1)
            for i,c in enumerate(('petal_pink','creamp','choc','mint','petal_yellow','petal_blue','orange','purple','lime','red')):
                x=-6.9+1.2*i; b.box(x-.5,x+.5,3.05,3.3,-1.9,-.4,'steel','Tub',nc=1); b.ball(x,3.35,-1.15,.95,c,name='IceCream',nc=1,**(dict(use='order',ua=dict(Items='Strawberry cone|Vanilla cone|Chocolate cone|Mint cone',What='Ice cream')) if i%3==1 else {}))
        P(b,-6,35.4,'F',lambda k:(k.box(-6,6,0,3.2,-1.6,0,'white','BackUnit'),k.box(-6,6,3.2,3.35,-1.7,0,'oakw','Top'),[k.cyl(-5+1.1*i,3.95,-.8,.6,1.2,('red','choc','petal_yellow','lime')[i%4],name='SauceBottle',nc=1) for i in range(5)],menu(k,'SCOOPS\nStrawberry  Vanilla\nChocolate  Mint',10,3.4,6,'#d9485a','whiteboard'),juicer(k,'Strawberry shake|Mango shake|Lemon ice',3.35))); npc(b,-4,26.4,'F','Pia','Ice cream maker',['Ten flavours! Which one?','Two scoops are better than one.'],'#ee9ab4','#fafafa')
        for i,(x,z) in enumerate(((-8.4,5.4),(-8.4,14.6))): P(b,x,z,'R',booth,('pink','mint')[i],4.8)
        for i,(x,z) in enumerate(((2,6),(2,14))): P(b,x,z,'F',ctable,3,('blush','teal')[i],'whiteboard',2.8,'white',i)
        npc(b,2,14+2.75,'F','Lola','Customer',['Brain freeze! Worth it.'],'#7f9fe0','#fafafa','sit',1.45)
        for x,z in((-7,10),(4,10),(-4,20),(-4,31)): b.downlight(x,z)
        with b.group('RoofTerrace'),b.at(0,14,0):
            b.rail('z',hole[0]-.16,hole[2],hole[3]); b.rail('x',hole[2]-.16,hole[0]-.1,h-.1)
            for i,(x,z,c) in enumerate(((-7,14,'petal_pink'),(1,12,'mint'),(-7,24,'mint'),(1,26,'petal_pink'),(6,4,'petal_pink'))): P(b,x,z,'F',ctable,2,'linen','whiteboard',2.6,'white',i); b.cyl(x,4.6,z,.16,4.4,'white',name='ParasolPole',nc=1); b.cyl(x,7,z,6.4,.3,c,name='Parasol',nc=1); b.cyl(x,7.3,z,3.6,.3,c,name='Parasol',nc=1)
            P(b,-6,34,'F',planter,11,2,1.6)
SHOPS=('coffeeshop','bakery','pizzeria','bookshop','clothes','toyshop','florist','icecream')
