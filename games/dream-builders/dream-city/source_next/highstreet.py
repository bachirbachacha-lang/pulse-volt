"""The insides of the shops in the towns of the big world. Every function fills one room behind a shop front: x from -w/2 to w/2, z from .9 (front) to .9+d (back wall).
The door is on the left (x about -w/2+3.3), so that corner stays free."""
from common import *
from mall import claw,salonchair,tube,lolly
from grand import ringlamp
import random
N=dict(nc=1,noq=1)
def base(b,w,d,name,floor,lamps=((-.25,.25),(.25,.25),(-.25,.7),(.25,.7)),r=22): b.room(name,-w/2,w/2,.9,.9+d,floor); [b.downlight(w*x,.9+d*z,r=r) for x,z in lamps]
def tone(b,w,d,st): b.box(-w/2,w/2,.02,11.6,.9+d-.14,.9+d-.02,st,'BackPaint',nc=1); [b.box(*sorted((s*(w/2-.02),s*(w/2-.14))),.02,11.6,1.0,.9+d-.14,st,'SidePaint',nc=1) for s in(-1,1)]
def gym(b,w,d):
    base(b,w,d,'Gym','rubber'); tone(b,w,d,'wall_dark'); B=.9+d
    for i in range(3): P(b,-w/2+10.5+4.2*i,7.2,'B',treadmill)
    P(b,w/2-.3,14,'L',dumbbells,7); P(b,w/2-8,13,'F',bench); P(b,w/2-13,19,'F',bench); b.box(-w/2+.15,-w/2+.25,2,9,8,B-3,'mirror','GymMirror',nc=1); [b.box(-w/2+3+5*i,-w/2+6+5*i,.0,.08,B-11,B-4,('teal','coral','mustard')[i],'YogaMat',nc=1) for i in range(3)]
    P(b,w/2-5,B-.2,'F',cooler); npc(b,-w/2+16,B-9,'F','Coach Zed','Trainer',['Ten more! You can do it!','Drink some water after every round.'],'#ee8a3c'); b.sign(0,9.2,B-.2,14,1.6,'STRONG EVERY DAY',st='dark',color='#ffd257',d=.06); P(b,w/2-2.4,4,'L',plant,5.4)
def noodles(b,w,d):
    base(b,w,d,'Noodle house','walnut_floor'); tone(b,w,d,'wall_clay'); B=.9+d
    P(b,1,B-.1,'F',cafecounter,min(18,w-6),'Noodle soup|Dumplings|Sushi','Green tea|Iced tea|Water','red','oakw','NOODLES',None,('Mei','Cook',['Slurp it! That is how you say thank you.','The soup cooks for twelve hours.'],'#b03a3a'))
    for x,z in((w/2-5,7),(w/2-13,7),(w/2-5,15),(w/2-13,15),(-w/2+6,17)): P(b,x,z,'F',ctable,2,'red','walnut',2.8,'black',1)
    for i in range(5): x=-w/2+5+(w-10)*i/4; b.cyl(x,9.6,3.4,1.9,2.2,'red',name='PaperLamp',nc=1,mat='Neon',hx='#e8543c',light=[10,.6] if i%2==0 else None) if i%2==0 else b.cyl(x,9.9,3.4,1.5,1.7,'red',name='PaperLamp',nc=1,mat='Neon',hx='#f0884c'); b.cyl(x,11.9,3.4,.08,2.4,'dark',name='LampCord',**N)
    P(b,-w/2+3,B-3,'F',plant,6)
def salon(b,w,d):
    base(b,w,d,'Hair salon','terrazzo'); tone(b,w,d,'plaster_pink'); B=.9+d
    for i in range(3): P(b,w/2-.1,9+7*i,'L',salonchair,('coral','aqua','mustard')[i])
    P(b,-w/2+.1,15,'R',sofa,8,'cream','blush'); P(b,-w/2+6,15,'R',coffee); P(b,-3,B-3,'F',reception,9,'whiteboard','marble','HAIR'); npc(b,-3,B-2.2,'F','Lina','Hairdresser',['Pink, blue or gold today?','Sit down and look into the mirror!'],'#f0806a'); P(b,-w/2+3,B-4,'F',plant,6); P(b,0,B/2,'F',ringlamp)
def pets(b,w,d):
    from beasts import puppy,rabbit,parrot
    base(b,w,d,'Pet shop','gymfloor'); tone(b,w,d,'wall_sage'); B=.9+d; L=[(lambda k:puppy(k,'Cocoa','fur_brown','fur_white')),(lambda k:puppy(k,'Snow','fur_white','fur_grey',kind='Kitten')),(lambda k:rabbit(k,'Button','fur_grey','pet',0)),(lambda k:puppy(k,'Rusty','orange','fur_white'))]
    for i,f in enumerate(L):
        with b.group('PetPen'),b.at(-w/2+6+6.2*i,0,B-.2):
            if 6+6.2*i>w-3: continue
            b.box(-2.9,2.9,0,1.4,-4.4,-.2,('mint','petal_pink','sky','lime')[i],'PenBox'); b.box(-2.7,2.7,1.4,1.5,-4.2,-.4,'straw','PenFloor'); [b.box(s*2.8-.1,s*2.8+.1,1.4,4,-4.4,-.2,'glass_rail','PenGlass',nc=1) for s in(-1,1)]; P(b,0,-2.2,'F',f,y=1.5); b.sign(0,.75,-4.42,4.4,.8,('COCOA','SNOW','BUTTON','RUSTY')[i],st='whiteboard',color='#2f3237',d=.05)
    P(b,w/2-3,12,'L',reception,9,'oakw','whiteboard','PETS'); npc(b,w/2-1.8,12,'L','Tala','Pet friend',['Take one for a walk. It will follow you!'],'#7c9a76'); P(b,-2,13,'F',gondola,8,1); P(b,w/2-3,4,'L',feedstack); [P(b,x,20,'F',beanbag_,c) for x,c in((-6,'teal'),(2,'mustard'))]
def feedstack(b): [b.box(-1.6+.1*i,1.6-.1*i,.9*i,.9*i+.86,-1.2,1.2,('sand','mustard','clay')[i],'FoodSack',mat='Fabric') for i in range(3)]
def beanbag_(b,c): b.oval(0,1.1,0,4,2.2,4,c,'BeanBag'); b.seat(-1.2,1.2,1.0,1.7,-1.2,1.2,c,'Seat')
def gadgets(b,w,d):
    base(b,w,d,'Gadget lab','tile'); tone(b,w,d,'wall'); B=.9+d
    for i,x in enumerate((-w/4+1,w/4)):
        for z in(12,21):
            b.box(x-4,x+4,2.8,3.1,z-1.7,z+1.7,'oakw','ShowTable'); [b.box(x+q*3.6-.2,x+q*3.6+.2,0,2.8,z+p*1.3-.2,z+p*1.3+.2,'oakw','TableLeg',nc=1) for q in(-1,1) for p in(-1,1)]
            for k in range(4): a=x-3+2*k; b.add([a,3.5,z-.3],[1.2,.8,.08],'black',R=turn3(-22,0,0),name='Tablet',nc=1); b.add([a,3.51,z-.35],[1.06,.68,.05],('neon_blue','neon_pink','neon_teal','neon')[k],R=turn3(-22,0,0),name='TabletScreen',**N)
    P(b,0,B-.2,'F',tv,11,'whiteboard','wall_navy'); P(b,w/2-3.4,B-7,'L',reception,8,'whiteboard','whiteboard','HELP'); npc(b,w/2-2.2,B-7,'L','Bit','Gadget helper',['Have you tried turning it off and on again?','This one can count to a million. Slowly.'],'#4f7f9e'); P(b,w/2-5,6,'L',arcade,2); [b.cyl(-w/2+.5,6.4,8+3.4*i,1.6,.5,('neon_blue','neon_pink','neon_teal','neon_purple')[i%4],'x','Speaker',**N) for i in range(5)]
def furnishings(b,w,d):
    base(b,w,d,'Sofa house','oak'); tone(b,w,d,'wall_warm'); B=.9+d
    P(b,w/2-7,8,'L',sofa,8,'cream','sage'); P(b,w/2-12,8,'L',coffee); P(b,w/2-9.5,8,'L',rug,9,9,'sand','sage'); P(b,w/2-.3,B-8,'L',bed,6.4,'sand','clay'); P(b,w/2-.6,B-13,'L',night); P(b,-3,B-.3,'F',books,8,8,'oakw'); P(b,-w/2+4,15,'R',armchair,'clay'); P(b,-w/2+4,20,'R',armchair,'navy'); P(b,-w/2+9.5,17.5,'F',side_table); P(b,-w/2+5,B-4,'F',lamp); npc(b,-2,14,'F','Hugo','Sofa expert',['Sit. Really sit. How does it feel?','Every bed here has been jumped on by professionals.'],'#a9683c')
def music(b,w,d):
    base(b,w,d,'Music shop','walnut_floor'); tone(b,w,d,'wall_navy'); B=.9+d
    P(b,w/2-7,9,'L',piano); P(b,-w/2+8,B-6,'F',drums); P(b,w/2-5,B-5,'F',xylophone); npc(b,-1,14,'F','Rhys','Music teacher',['Every house needs a drum. Ask your neighbours.','The piano is tuned. I think.'],'#8465b5')
    for i in range(6):
        with b.at(-w/2+4+3.4*i,6.6,B-.2): c=('red','mustard','teal','clay','navyp','oakw')[i]; b.cyl(0,-1.1,-.3,1.5,.35,c,'z','GuitarBody',nc=1,mat='Wood'); b.cyl(0,-.1,-.3,1.1,.35,c,'z','GuitarBody',nc=1,mat='Wood'); b.cyl(0,-.6,-.49,.5,.06,'black','z','GuitarHole',**N); b.box(-.13,.13,0,2.7,-.5,-.34,'walnut','GuitarNeck',nc=1); b.box(-.24,.24,2.6,3.2,-.48,-.34,'walnut','GuitarHead',nc=1)
def juice(b,w,d):
    base(b,w,d,'Juice bar','ctile_mint'); tone(b,w,d,'plaster_green'); B=.9+d
    P(b,2,B-.2,'F',juicebar,min(12,w-8),4); npc(b,2,B-3.4,'F','Kiko','Juice maker',['One smoothie a day keeps the yawns away.'],'#59c3cf')
    for x,z in((w/2-5,8),(w/2-13,8),(w/2-5,16),(-w/2+6,18)): P(b,x,z,'F',ctable,2,'aqua','whiteboard',2.8,'steel',2)
    P(b,-w/2+3,B-3,'F',plant,6); P(b,w/2-3,3.6,'F',plant,5)
def sports(b,w,d):
    base(b,w,d,'Sports shop','gymfloor'); tone(b,w,d,'court_blue'); B=.9+d; from roadside import bike
    P(b,2,B-.3,'F',hoop); P(b,-w/2+5,B-4,'R',ballrack); [P(b,w/2-3-1.8*i,B-6,'F',mannequin,c,k) for i,(c,k) in enumerate((('red','navyp'),('mustard','dark')))]; P(b,w/2-7,9,'F',rack,6,0); P(b,w/2-7,15,'F',rack,6,1)
    for i,c in enumerate(('red','blue')): 
        with b.at(-w/2+5+3*i,0,17,turn=20): bike(b,c)
    npc(b,0,11,'F','Tariq','Sports fan',['Three points! Did you see that?','The hoop at the back works. Try it.'],'#2d6aa8')
def candy(b,w,d):
    base(b,w,d,'Candy shop','ctile_check'); tone(b,w,d,'petal_pink'); B=.9+d
    b.box(-w/2+2,w/2-1,0,2.6,B-2.2,B-.3,'petal_white','CandyBase'); [tube(b,-w/2+4+3*i,B-.4,('coral','petal_yellow','aqua','lime','petal_pink','purple')[i%6]) for i in range(int((w-6)/3))]; [P(b,x,z,'F',lolly,h,c) for x,z,h,c in((w/2-3,4,8,('coral','whiteboard')),(w/2-3,18,7,('aqua','whiteboard')))]
    P(b,w/2-6,11,'L',reception,8,'petal_white','whiteboard','SWEETS'); npc(b,w/2-4.8,11,'L','Gigi','Candy maker',['The green ones taste like Monday.','One for you, one for me.'],'#f0806a'); P(b,-4,14,'F',gondola,8,2,False,'Candy')
def arcadehall(b,w,d):
    """warm and dark: wood, amber lamps, a patterned carpet and glowing names on the wall"""
    b.room('Arcade',-w/2,w/2,.9,.9+d,'carpet_navy'); tone(b,w,d,'charwood'); B=.9+d; r=random.Random(3)
    [b.add([r.uniform(-w/2+2,w/2-2),.02,r.uniform(3,B-3)],[r.uniform(.8,1.8),.04,r.uniform(.3,.8)],('coral','mustard','teal')[i%3],R=turn3(0,r.uniform(0,180),0),name='CarpetSpot',**N) for i in range(26)]
    for i in range(4): P(b,w/2-.4,7+4.6*i,'L',arcade,1+i%3)
    for i in range(3): P(b,-w/2+.4,14+4.6*i,'R',arcade,1+(i+1)%3)
    P(b,-5,B-.3,'F',claw,'coral'); P(b,0,B-.3,'F',claw,'purple'); P(b,1,16,'F',pooltable)
    for x in(-w/4,0,w/4):
        for z in(9,B-9): b.cyl(x,10.4,z,.09,2.8,'dark',name='LampCord',**N); b.cyl(x,8.8,z,2.2,1.1,'bronze',name='AmberShade',nc=1); b.cyl(x,8.3,z,1.6,.2,'neon',name='AmberLamp',nc=1,hx='#ffb454',light=[16,.7])
    b.sign(0,10,B-.2,12,1.8,'PLAY  UNTIL  LATE',st='charwood',color='#ff9d3c',d=.05); [b.box(-w/2+.16,-w/2+.24,9.8+.5*i,10.0+.5*i,4,B-2,('neon_pink','neon_amber','neon_teal')[i],'NeonLine',**N) for i in range(3)]; npc(b,-w/2+8,8,'F','Neo','Arcade host',['High score gets the biggest smile.','The claw is moody today.'],'#8465b5')
def grocer(b,w,d):
    base(b,w,d,'Corner shop','ctile_check'); B=.9+d
    for i,x in enumerate((-w/2+8,-w/2+15)): P(b,x,14,'L',gondola,10,i)
    P(b,0,B-.3,'F',vending); P(b,w/2-3,B-.3,'F',cooler); P(b,w/2-4,10,'L',reception,8,'oakw','whiteboard','PAY'); npc(b,w/2-2.8,10,'L','Uncle Basil','Shopkeeper',['Milk is at the back. Milk is always at the back.'],'#5b7fb0'); [crate(b,w/2-10-2.6*i,3.6,c,5,2.4,it) for i,(c,it) in enumerate((('orange','Orange'),('red','Apple')))]
def closed(b,w,d):
    """a flat entrance: post boxes, a bench, stairs with a rope"""
    base(b,w,d,'House hall','terrazzo'); B=.9+d; b.box(w/2-6.4,w/2-.4,3,6.6,B-.9,B-.2,'steel','PostBoxes'); [b.box(w/2-6.2+1.2*i,w/2-5.2+1.2*i,3.2+1.1*j,4.1+1.1*j,B-.96,B-.9,'zinc','PostDoor',**N) for i in range(5) for j in range(3)]; P(b,0,B-1.6,'F',parkbench); P(b,-w/2+3,B-3,'F',plant,6); P(b,w/2-.2,10,'L',art,5,3.4)
