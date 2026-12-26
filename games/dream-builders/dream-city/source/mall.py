"""Bay Mall: two floors round a glass-roofed hall with an ice rink. Origin: middle of the front, which looks along -Z. In the world it stands at x 632, z -162 and looks at the avenue ('B').
Six big places on each floor side by side: ground: Home Dream, Kick and Splash, Wobbly Toys / Hair & Glow, Gadget Reef, Sweet Lab. upstairs: Bay Bowl, Star Arcade / Food Court, Boing Hall."""
from bayprops import *
from offices import restrooms
from town import bear,rocket,cone,bucket
H=16; XE,ZE=108,128; AT=(-24,24,30,96); EZ=40; EL=25.6; LIFTS=[(-40.1,-31.9,119,127.3),(31.9,40.1,119,127.3)]
def front(b,p,z0,z1,out,c,name,ow=12,sc='#ffffff',top=14.7):
    """glass shop front along Z at x=p; the hall is on the side 'out'"""
    m=(z0+z1)/2
    with b.group('ShopFront'):
        for u,v in((z0,m-ow/2),(m+ow/2,z1)):
            b.box(p-.3,p+.3,0,1,u,v,c,'ShopBase'); b.box(p-.08,p+.08,1,10,u+.3,v-.3,'glass_ext','ShopGlass'); [b.box(p-.3,p+.3,1,10,q,q+.3,c,'ShopPost') for q in(u,v-.3)]
        b.box(p-.3,p+.3,10,top,z0,z1,c,'ShopBand')
        with b.at(p+out*.3,0,m,'R' if out>0 else 'L'): b.sign(0,12.4,0,min(z1-z0-4,ow+12),2.8,name,st=c,color=sc,d=.14); b.box(-ow/2,ow/2,9.85,10,.1,.5,'neon_white','ShopGlow',nc=1,light=[16,.6])
def lights(b,x0,x1,z0,z1,y,n=2,m=2,r=26): [b.downlight(x0+(x1-x0)*(i+.5)/n,z0+(z1-z0)*(j+.5)/m,y,r,.8) for i in range(n) for j in range(m)]
def claw(b,c='coral'):
    """claw machine full of toys"""
    with b.group('ClawMachine'):
        b.box(-1.8,1.8,0,3,-3.4,0,c,'ClawBase'); b.box(-1.7,1.7,3,7,-3.3,-.1,'glass','ClawGlass'); b.box(-1.8,1.8,7,8.4,-3.4,0,c,'ClawTop'); b.box(-1.5,1.5,6.86,7,-3.1,-.3,'neon_white','ClawLight',nc=1,light=[8,.6]); b.sign(0,7.7,-3.4,3,1,'GRAB IT',st=c,color='#ffffff',d=.06)
        for i in range(9): b.ball(-1.1+.55*(i%5),3.4+.35*(i//5),-2.6+.9*(i%3),.8,('petal_pink','petal_yellow','aqua','lime','bread')[i%5],name='Toy',nc=1)
        b.cyl(0,6.2,-1.7,.12,1.5,'steel',name='ClawRod',nc=1); b.cyl(0,5.4,-1.7,.8,.3,'steel',name='Claw',nc=1); b.box(-.9,.9,3,3.2,-4.2,-3.4,'dark','ClawPanel',nc=1); b.ball(.4,3.4,-3.8,.45,'red',name='ClawButton',nc=1,use='claw'); b.cyl(-.4,3.5,-3.8,.12,.6,'black',name='Stick',nc=1); b.box(-1.2,-.1,.6,1.8,-3.5,-3.4,'black','ClawDoor',nc=1)
def salonchair(b,c='coral'):
    """hairdresser place. origin: on the wall, looks along -Z"""
    with b.group('SalonPlace'):
        b.box(-2,2,3,9,-.2,0,'gold','MirrorFrame',nc=1); b.box(-1.8,1.8,3.2,8.8,-.28,-.2,'mirror','SalonMirror',nc=1); [b.ball(s*2.1,3.8+1.5*i,-.3,.4,'neon',name='MirrorBulb',nc=1) for s in(-1,1) for i in range(4)]
        b.box(-2,2,2.4,2.6,-1.4,0,'oakw','SalonShelf'); [b.cyl(-1.5+.6*i,2.95,-.6,.3,.7,('petal_pink','aqua','lime')[i],name='HairSpray',nc=1) for i in range(3)]; b.box(.7,1.5,2.6,2.8,-1.1,-.5,c,'HairMenu',nc=1,use='hair')
        with b.at(0,0,-4.6,'B'): b.cyl(0,.1,0,2,.2,'steel',name='ChairFoot',nc=1); b.cyl(0,.9,0,.5,1.5,'steel',name='ChairLeg',nc=1); b.box(-1.1,1.1,1.5,1.9,-1.1,1.1,c,'Seat',seat=1); b.box(-1.1,1.1,1.9,5,.9,1.3,c,'SeatBack',nc=1); [b.box(s*1.1,s*1.4,2.4,2.7,-.8,1.1,'dark','ArmRest',nc=1) for s in(-1,1)]
def tube(b,x,z,c,item='Candy'):
    with b.group('CandyTube'),b.at(x,0,z): b.box(-.8,.8,2.6,3.2,-1.6,0,'whiteboard','TubeFoot',nc=1); b.cyl(0,5.6,-.8,1.4,4.8,'glass',name='Tube',nc=1); [b.ball((i%2)*.3-.15,3.5+.62*i,-.8+.1*(i%3-1),.8,c,name='Sweet',nc=1) for i in range(6)]; b.cyl(0,8.1,-.8,1.6,.3,c,name='TubeLid',nc=1); b.box(-.25,.25,2.75,3.05,-1.9,-1.6,c,'TubeTap',nc=1,use='take',ua=dict(Item=item))
def lolly(b,h=8,c=('coral','whiteboard')):
    with b.group('BigLolly'): b.cyl(0,h/2-1,0,.3,h-2,'whiteboard',name='Stick'); [b.cyl(0,h-1,0,4-1.1*i,.5+.12*i,c[i%2],'z','Lolly',nc=1) for i in range(4)]
def lane(b,n,c):
    """bowling lane. origin: middle of the throwing line, the pins stand at -Z"""
    with b.group('BowlLane'):
        b.box(-2,2,0,.12,-44,0,'ash','LaneFloor'); [b.box(s*2,s*2.8,-.0,.06,-44,0,'dark','Gutter') for s in(-1,1)]; [b.box(s*2.8,s*4.2,0,.5,-44,0,'char','LaneEdge') for s in(-1,1)]; [b.box(s*2.8,s*2.95,.5,.6,-44,0,c,'LaneGlow',nc=1) for s in(-1,1)]
        [b.wedge(-1.2+1.2*i-.16,-1.2+1.2*i+.16,.12,.14,-12.8,-12,'dark','F','LaneArrow',nc=1) for i in range(3)]; b.box(-2,2,.12,.14,-.3,0,'dark','ThrowLine',nc=1)
        with b.group('Pins'):
            for r in range(4):
                for i in range(r+1): x,z=(i-r/2)*.85,-39.4-.8*r; b.cyl(x,.9,z,.5,1.5,'whiteboard',name='Pin',nc=1); b.ball(x,1.75,z,.42,'whiteboard',name='PinHead',nc=1)
        b.box(-4.2,4.2,3.6,8.4,-45,-37.6,'navyp','PinHouse'); b.box(-4.2,4.2,0,3.6,-45,-44,'black','PinBack'); b.sign(0,6,-37.6+.02,7.4,3.6,str(n),st='navyp',color='#ffd75e',d=.1); 
        with b.at(0,0,-37.5,'B'): b.box(-4,4,3.7,8.3,-.12,-.02,'navyp','PinSign',nc=1,text=str(n),tc='#ffd75e')
        with b.group('BallRack'),b.at(3.5,0,4): b.box(-.7,.7,0,1.8,-2,2,'char','RackBody'); [b.ball(0,2.3,-1.3+1.3*i,1.1,('coral','aqua','petal_yellow')[i],name='BowlBall',nc=1,**(dict(use='bowl',ua=dict(Lane=n)) if i==1 else {})) for i in range(3)]
        b.ball(0,-3,-1,1.1,c.replace('neon_','') if c.replace('neon_','') in('red','green','blue','purple','pink') else 'coral',name='RollingBall',nc=1,tr=1,noq=1)
        with b.at(0,0,1,'B'): b.box(-3.4,3.4,10,13,-.25,0,'black','ScoreBox',nc=1); b.box(-3.2,3.2,10.2,12.8,-.32,-.25,'screen','BowlScreen',nc=1,use='screen',ua=dict(Kind='bowl',Lane=n))
def rink(b):
    x0,x1,z0,z1=-18,18,36,90
    with b.group('IceRink'):
        b.box(x0,x1,-.1,.02,z0,z1,'ice','IceFloor',tag='DreamIce')
        for a in((x0-.5,x0,z0-.5,z1+.5),(x1,x1+.5,z0-.5,z1+.5),(x0,x1,z1,z1+.5),(x0,-4,z0-.5,z0),(4,x1,z0-.5,z0)): b.box(a[0],a[1],0,3,a[2],a[3],'whiteboard','RinkBoard'); b.box(a[0]-.05,a[1]+.05,3,3.25,a[2]-.05,a[3]+.05,'aqua','RinkTop'); b.box(a[0]-.03,a[1]+.03,.2,.8,a[2]-.03,a[3]+.03,'coral','RinkStripe',nc=1)
        b.cyl(0,.035,63,16,.03,'aqua',name='IceRing',nc=1); b.cyl(0,.04,63,15.2,.03,'ice',name='IceRing',nc=1); [b.box(x0,x1,.02,.05,z-.2,z+.2,c,'IceLine',nc=1) for z,c in((54,'blue'),(72,'blue'))]
        with b.group('Penguin'):                                                  # helper to hold on to
            for i,(x,z) in enumerate(((-12,42),(12,84))):
                b.ball(x,1.5,z,2.6,'dark',name='PenguinBody',nc=1); b.ball(x,1.45,z-.35,2.2,'whiteboard',name='PenguinTummy',nc=1); b.ball(x,3.2,z,1.5,'dark',name='PenguinHead',nc=1); b.box(x-.2,x+.2,3,3.25,z-1.2,z-.6,'orange','PenguinBeak',nc=1); [b.ball(x+s*.3,3.45,z-.66,.22,'whiteboard',name='PenguinEye',nc=1) for s in(-1,1)]
    with b.group('SkateBar'),b.at(0,0,27):
        b.box(-7,7,0,3.2,-1,.8,'aqua','SkateCounter'); b.box(-7.2,7.2,3.2,3.4,-1.3,1,'whiteboard','SkateTop'); b.box(-3,3,3.4,3.6,-.9,0,'coral','SkateButton',nc=1,use='skate'); [(b.box(-6.4+1.1*i,-5.7+1.1*i,3.4,4,-.6,.5,'whiteboard','Skate',nc=1),b.box(-6.1+1.1*i,-6+1.1*i,3.3,3.42,-.8,.7,'steel','Blade',nc=1)) for i in(0,1,2,9,10,11)]
        [b.box(s*6.8-.15,s*6.8+.15,3.4,8.6,.4,.7,'whiteboard','SignPost',nc=1) for s in(-1,1)]; b.sign(0,7.6,.4,13,2,'ICE SKATES',st='aqua',color='#ffffff',d=.2); 
        with b.at(0,0,.7,'B'): b.sign(0,7.6,0,13,2,'ICE SKATES',st='aqua',color='#ffffff',d=.2)
        npc(b,5,2.6,'F','Pip','Skate helper',['Skates on, then onto the ice!','Falling is part of the fun.'],'#f0806a')
def ground(b):
    """the six places downstairs"""
    U=((22,57),(57,92),(92,ZE-.45)); W=-XE+.45,-44; E=44,XE-.45
    # 1 Home Dream: a show flat
    z0,z1=U[0]; b.room('Home Dream',*W,z0,z1,'oak'); front(b,-44,z0,z1,1,'walnut','HOME DREAM',sc='#ffe3b5')
    with b.group('HomeDream'):
        P(b,-96,z0+.9,'B',bed,6.4,'sand','cognac'); P(b,-101.4,z0+.8,'B',night); P(b,-86,z0+.9,'B',bed,6.4,'blush','petal_white'); P(b,-90.9,z0+.8,'B',night); P(b,-74,z0+4,'B',sofa,9,'sage','mustard'); P(b,-74,z0+10,'F',coffee); P(b,-74,z0+9,'F',rug,14,12,'cream','sage'); P(b,-74,z0+17,'F',tv,8)
        b.box(-79,-69,0,7,z0+17.2,z0+17.6,'wall_sage','ShowWall'); P(b,-90,z1-.4,'F',kitchen,14); P(b,-90,z1-9.4,'F',island,7,3); P(b,-104.6,z0+17,'R',wardrobe,8); P(b,-60,z1-7,'F',dining,3); P(b,-60,z1-7,'F',pendant,3,2.4,5.2,14.7); P(b,-52,z0+5,'R',armchair,'mustard'); P(b,-56,z0+1,'B',lamp); P(b,-64,z0+.6,'B',books,6,8)
        P(b,-47,z1-3,'L',lambda k:(k.box(-1.8,1.8,0,3.3,-1.4,.2,'walnut','ShopDesk'),till(k,'Little plant|Cushion|Teddy bear','Home Dream',3.3))); npc(b,-48.4,z1-9,'R','Hana','Home helper',['Try the beds, really!','That sofa would look great in your penthouse.'],'#6b4a34'); lights(b,-107,-45,z0,z1,14.7)
    # 2 Kick and Splash
    z0,z1=U[1]; b.room('Kick and Splash',*W,z0,z1,'gymfloor'); front(b,-44,z0,z1,1,'navyp','KICK & SPLASH',sc='#7fe3c4')
    with b.group('SportShop'):
        [P(b,-104,z0+7+5.4*i,'R',treadmill) for i in range(3)]; P(b,-94,z0+1,'B',dumbbells,9); P(b,-84,z0+7,'F',bench); P(b,-76,z0+1,'B',ballrack); P(b,-66,z0+.5,'B',hoop); P(b,-88,z0+21,'F',gondola,10,1,False,'Basketball'); P(b,-74,z0+21,'F',gondola,10,2,False,'Cap'); [P(b,-60+4*i,z0+22,'F',mannequin,('coral','aqua')[i],'navyp','red') for i in range(2)]; P(b,-90,z1-3,'F',rack,8,1); P(b,-78,z1-3,'F',rack,8,4)
        with b.group('BoardWall'),b.at(-62,0,z1-.6): b.box(-6,6,2,2.3,-.5,0,'steel','Rack'); [b.box(-5+2*i-.7,-5+2*i+.7,.4,8.4,-1,-.6,c,'Board',nc=1,**(dict(use='take',ua=dict(Item='Surfboard')) if i==3 else {})) for i,c in enumerate(('coral','aqua','petal_yellow','lime','petal_pink','sky'))]
        P(b,-47,z1-3,'L',lambda k:(k.box(-1.8,1.8,0,3.3,-1.4,.2,'navyp','ShopDesk'),till(k,'Basketball|Cap|Water','Kick and Splash',3.3))); npc(b,-48.4,z1-9,'R','Coach Bo','Sport helper',['One more! You can do it!','The hoop is for everyone.'],'#2c3e5c','#7fe3c4'); lights(b,-107,-45,z0,z1,14.7)
    # 3 Wobbly Toys
    z0,z1=U[2]; b.room('Wobbly Toys',*W,z0,z1,'rubber_blue'); front(b,-44,z0,z1,1,'petal_yellow','WOBBLY TOYS',sc='#c0392b')
    with b.group('ToyShop'):
        P(b,-66,(z0+z1)/2,'F',rocket,1.3); [P(b,-94+9*i,z0+6,'F',gondola,7,i,False,('Toy car','Teddy bear','Wooden toy')[i]) for i in range(3)]; [P(b,-94+9*i,z0+15,'F',gondola,7,i+1,False,('Toy star','Toy plane','Comic')[i]) for i in range(3)]; P(b,-101,z1-6,'R',bear,'bread',2.6); P(b,-101,z0+16,'R',bear,'petal_pink',1.8)
        with b.group('BallPit'),b.at(-84,0,z1-7):
            [b.box(*a,'coral','PitWall') for a in((-9,9,0,1.5,-5.6,-5),(-9,9,0,1.5,5,5.6),(-9,-8.4,0,1.5,-5,5),(8.4,9,0,1.5,-5,5))]; r=random.Random(4); [b.ball(-7.8+1.42*(i%12),.7+.25*r.random(),-4.2+1.4*(i//12),1.3,('coral','petal_yellow','aqua','lime','petal_pink')[r.randrange(5)],name='PitBall',nc=1) for i in range(84)]
        P(b,-54,z0+5,'B',xylophone,10); P(b,-52,z1-4,'F',aquarium,6)
        P(b,-47,z0+4,'L',lambda k:(k.box(-1.8,1.8,0,3.3,-1.4,.2,'coral','ShopDesk'),till(k,'Toy car|Teddy bear|Toy star|Balloon','Wobbly Toys',3.3))); npc(b,-50,z0+9,'R','Zuzu','Toy tester',['I play all day. It is my job!','Jump in the ball pit!'],'#f4c542','#cf4a3d'); lights(b,-107,-45,z0,z1,14.7)
    # 4 Hair & Glow
    z0,z1=U[0]; b.room('Hair and Glow',*E,z0,z1,'ctile_check'); front(b,44,z0,z1,-1,'petal_pink','HAIR & GLOW',sc='#a8324f')
    with b.group('HairAndGlow'):
        [P(b,62+9*i,z0+.4,'B',salonchair,('coral','aqua','mustard','purple')[i%4]) for i in range(5)]; [P(b,62+9*i,z1-.4,'F',salonchair,('aqua','mustard','purple','coral')[i%4]) for i in range(5)]
        P(b,52,(z0+z1)/2-3,'L',reception,8,'petal_white','marble','HELLO'); npc(b,53.2,(z0+z1)/2-3,'L','Coco','Hairdresser',['Blue hair? Gold hair? Your choice!','Sit down, look in the mirror.'],'#ee9ab4','#2f3237'); npc(b,78,(z0+z1)/2-4,'F','Milo','Hairdresser',['A little spray... perfect!'],'#59c3cf','#2f3237')
        P(b,107,(z0+z1)/2,'L',sofa,9,'blush','petal_white'); [P(b,x,(z0+z1)/2,'F',lambda k:(k.cyl(0,1.2,0,3,2.4,'petal_white',name='PlantRound'),k.ball(0,4,0,3.6,'leaf',name='Bush',nc=1),k.ball(.9,5,-.6,1.4,'petal_pink',name='Flower',nc=1))) for x in(66,90)]; b.downlight(76,(z0+z1)/2,14.7,30,.8); lights(b,45,107,z0,z1,14.7)
    # 5 Gadget Reef
    z0,z1=U[1]; b.room('Gadget Reef',*E,z0,z1,'tile_dark'); front(b,44,z0,z1,-1,'dark','GADGET REEF',sc='#58f0e0')
    with b.group('GadgetHub'):
        for i in range(4):
            with b.at(58+12*i,0,(z0+z1)/2+(-6 if i%2 else 6)),b.group('TryTable'):
                b.box(-4,4,2.6,2.9,-1.8,1.8,'oakw','TryTop'); [b.box(x-.15,x+.15,0,2.6,z-.15,z+.15,'black','TryLeg') for x in(-3.7,3.7) for z in(-1.5,1.5)]
                for q in(-1,1): 
                    with b.at(q*2,2.9,0): b.box(-1,1,.25,1.6,.1,.2,'screen','Screen',nc=1,use='tv',ua=dict(Kind='pc')); b.box(-1.05,1.05,0,.08,-1.1,.1,'paint_silver','Laptop',nc=1); b.box(-1.05,1.05,.2,1.66,.2,.26,'paint_silver','Laptop',nc=1)
                b.cyl(0,3.1,-.6,.9,.3,'coral',name='Speaker',nc=1)
        [P(b,64+13*i,z0+.4,'B',lambda k:(k.box(-5,5,3,8.8,-.3,0,'black','TvFrame',nc=1),k.box(-4.8,4.8,3.2,8.6,-.36,-.3,'screen','Screen',nc=1,use='tv'))) for i in range(3)]; [P(b,100+0*i,z1-.5-0*i,'F',arcade,1) for i in range(1)]; P(b,95,z1-.5,'F',arcade,2); P(b,106.6,z0+10,'L',lambda k:[(k.box(-5+2.2*i-.6,-5+2.2*i+.6,3+2.2*j,4.8+2.2*j,-.2,-.05,('coral','aqua','petal_yellow','lime','sky')[(i+j)%5],'PhoneBox',nc=1)) for i in range(5) for j in range(3)])
        with b.group('Robot'),b.at(52,0,z0+6,'L'): b.box(-1.2,1.2,1.4,4.4,-.9,.9,'whiteboard','RobotBody'); b.box(-1,1,4.7,6.6,-.9,.9,'whiteboard','RobotHead',nc=1); b.box(-.8,.8,5.1,6.2,-.96,-.9,'black','RobotFace',nc=1); [b.ball(s*.4,5.7,-.98,.34,'neon_teal',name='RobotEye',nc=1) for s in(-1,1)]; [b.cyl(s*.8,.7,0,1.4,.5,'dark','x','RobotWheel',nc=1) for s in(-1,1)]; [b.box(s*1.3,s*1.7,2.2,4.2,-.3,.3,'aqua','RobotArm',nc=1) for s in(-1,1)]; b.box(-.4,.4,2.6,3.4,-1,-.9,'neon_teal','RobotButton',nc=1,use='read',ua=dict(Title='Beep the robot',Text='BEEP. Hello human. I can count to a million. One. Two. Three. This may take a while.')); b.cyl(0,7,0,.1,.9,'steel',name='Antenna',nc=1); b.ball(0,7.5,0,.35,'neon_red',name='Antenna',nc=1)
        P(b,47,z1-3,'R',lambda k:(k.box(-1.8,1.8,0,3.3,-1.4,.2,'dark','ShopDesk'),till(k,'Headphones|Toy car|Water','Gadget Reef',3.3))); npc(b,48.4,z1-9,'L','Dex','Gadget helper',['Touch everything, please!','Beep the robot loves visitors.'],'#2f3237','#59c3cf'); lights(b,45,107,z0,z1,14.7)
    # 6 Sweet Lab
    z0,z1=U[2]; b.room('Sweet Lab',*E,z0,z1,'ctile_mint'); front(b,44,z0,z1,-1,'petal_red','SWEET LAB',sc='#fff3dc')
    with b.group('SweetLab'):
        with b.group('CandyWall'): b.box(60,96,0,2.6,z0+.4,z0+2.4,'petal_white','CandyBase'); [tube(b,62+3*i,z0+2.2,('coral','petal_yellow','aqua','lime','petal_pink','purple')[i%6]) for i in range(12)]
        with b.at(0,0,0): P(b,78,z1-.5,'F',cafecounter,20,'Hot chocolate|Berry smoothie|Slush','Cupcake|Donut|Cookie','petal_pink','marble','SWEET',['CUPS\nHot chocolate\nBerry smoothie','ICE COLD\nSlush','BAKED\nCupcake\nDonut'],('Praline','Sweet maker',['Everything here is sweet, even me.','Mind the chocolate fountain!'],'#cf4a3d'))
        with b.group('ChocolateFountain'),b.at(76,0,z0+13): b.cyl(0,1.3,0,4.4,2.6,'gold',name='FountainFoot'); [b.cyl(0,2.8+1.3*i,0,4-1.1*i,.3,'choc',name='ChocBowl',nc=1) for i in range(3)]; b.cyl(0,4.6,0,.8,4,'choc',name='ChocFlow',nc=1); b.box(-.5,.5,2.65,3.3,-2.3,-1.9,'whiteboard','FountainCard',nc=1,use='take',ua=dict(Item='Chocolate'))
        for x,z in((52,z0+5),(52,z1-5),(103,z0+13)): P(b,x,z,'F',lolly,9,(('coral','whiteboard'),('aqua','whiteboard'),('lime','whiteboard'))[int(x+z)%3])
        [P(b,x,z0+20,'F',ctable,2,'coral') for x in(60,92)]; P(b,102,z1-6,'F',cone,2.4); lights(b,45,107,z0,z1,14.7)
def upstairs(b):
    W=-XE+.45,-44; E=44,XE-.45
    with b.group('BayBowl'):
        b.room('Bay Bowl',*W,22,92,'carpet_navy'); front(b,-44,22,92,1,'purple','BAY BOWL',16,'#ffd75e',15.2)
        for i,c in enumerate(('neon_pink','neon_blue','neon_green','neon_amber','neon_purple','neon_teal')): P(b,-61,28.4+9.4*i,'L',lane,i+1,c)
        for i in range(3): P(b,-52,34+18.8*i,'L',lambda k:k.box(-3.6,3.6,0,3.4,-.2,.2,'purple','BenchBack') or [k.seat(-3.4+2.3*q,-3.4+2.3*q+2,1.3,1.6,-2.2,-.2,'coral') for q in range(3)])
        with b.at(-47,0,88.4,'L'): b.box(-3,3,0,3.3,-1.4,.2,'purple','ShoeDesk'); till(b,'Lemonade|Nachos|Popcorn','Bay Bowl',3.3)
        npc(b,-45.6,88.4,'L','Strike Sam','Bowling helper',['Click a ball: the arrow starts to swing.','Click again to throw. Middle means strike!'],'#8465b5','#2f3237'); b.box(-107.3,-107,4,14,24,90,'navyp','BowlMural',nc=1); [b.ball(-106.9,9+3*math.sin(i),28+7*i,1.6,('neon_pink','neon_teal','neon_amber')[i%3],name='MuralStar',nc=1) for i in range(9)]; [b.downlight(x,z,15.1,28,.7) for x in(-52,-84) for z in(34,57,80)]
    with b.group('StarArcade'):
        b.room('Star Arcade',*W,92,ZE-.45,'carpet_red'); front(b,-44,92,ZE-.45,1,'dark','STAR ARCADE',sc='#ff7ad9',top=15.2)
        [P(b,-104+4.2*i,ZE-.6,'F',arcade,i+1) for i in range(8)]; [P(b,-98+4.2*i,107.9,'F',arcade,i+2) for i in range(6)]; [P(b,-98+4.2*i,108.1,'B',arcade,i+3) for i in range(6)]
        [P(b,-66+5*i,ZE-.6,'F',claw,('coral','aqua','purple')[i]) for i in range(3)]; P(b,-60,105,'F',dancefloor,12,12); P(b,-107,100,'R',vending,'Slush|Lemonade|Candy'); P(b,-86,92.4,'B',lambda k:(k.box(-7,7,3,10,-.3,0,'black','TvFrame',nc=1),k.box(-6.8,6.8,3.2,9.8,-.36,-.3,'screen','Screen',nc=1,use='tv',ua=dict(Kind='tv')))); npc(b,-50,98,'R','Pixel','Arcade helper',['High score or no score!','The claw is a bit cheeky.'],'#8465b5','#2f3237'); lights(b,-107,-45,92,128,15.1)
    with b.group('FoodCourt'):
        b.room('Food Court',*E,22,92,'terrazzo')
        for i,(n,it,c,s) in enumerate((('BURGER BAY','Burger|Fries|Lemonade|Hot dog','red',('Bruno','Burger chef',['One Bay Burger coming up!'],'#cf4a3d')),('NOODLE WAVE','Pasta|Soup|Green tea','teal',('Mei','Noodle chef',['Slurp as loud as you like.'],'#3a9a98')),('SHAWARMA STAR','Kebab|Olives|Mint tea|Salad bowl','mustard',('Omar','Grill chef',['Fresh from the grill!'],'#e0a03a')),('PIZZA PIER','Mini pizza|Garlic bread|Iced tea','green',('Gina','Pizza chef',['Extra cheese? Of course.'],'#5aa469')),('FRUIT WAVE','Fruit cup|Mango juice|Berry smoothie|Coconut juice','purple',('Lola','Juice chef',['Five fruits in one cup!'],'#8465b5')))): P(b,XE-.5,29+14*i,'L',stall,13.4,n,it,c,s)
        for i in range(3):
            for j in range(4): P(b,56+12*i,31+17*j,'F',ctable,4,('coral','teal','mustard','purple')[(i+j)%4],'oakw',4.4,'black',i+j)
        [P(b,50,40+17*j,'F',lambda k:(k.box(-2,2,0,2.4,-2,2,'petal_white','PlantBox'),k.ball(0,4.4,0,4.6,'leaf2',name='Bush',nc=1))) for j in range(3)]; P(b,91,22.5,'B',bin); P(b,91,91.5,'F',bin); lights(b,45,99,22,92,15.1,2,3,30)
    with b.group('TrampolineHall'):
        b.room('Boing Hall',*E,92.3,ZE-.45,'rubber_blue'); b.wall('x',92,44.3,XE-.45,y1=15.2,st='wall_navy'); front(b,44,92.3,ZE-.45,-1,'lime','BOING HALL',sc='#1f5c2e',top=15.2)
        [P(b,60+15*i,102+15.6*j,'F',trampoline,11.4) for i in range(3) for j in range(2)]; P(b,XE-1.8,110,'L',climb)
        r=random.Random(7); [b.box(x,x+2,0,2,z,z+2,('coral','petal_yellow','aqua','purple')[r.randrange(4)],'FoamBlock') for x,z in((48,119),(50.4,121),(48.4,123),(52,124),(48,125.2))]; b.box(48,50,2,4,120,122,'coral','FoamBlock'); npc(b,49,97,'L','Boing','Jump helper',['Boing, boing, boing!','Shoes off, smiles on.'],'#f4c542','#3f7fc4'); lights(b,45,107,92,128,15.1)
def hall(b):
    """front hall, middle hall and galleries"""
    W=XE-.45
    b.room('Front hall',-W,W,.45,22,'terrazzo'); b.room('Mall hall',-44,44,22,ZE-.45,'marble',holes=[(-18,18,36,90)]+LIFTS)
    with b.group('FrontHall'):
        [b.box(s*56-4,s*56+4,0,.03,.6,21,'aqua','FloorPath',nc=1) for s in(-1,1)]; b.box(-52,52,0,.03,9,13,'aqua','FloorPath',nc=1)
        with b.group('InfoDesk'),b.at(0,0,16): P(b,0,2.4,'F',reception,12,'aqua','whiteboard','INFO'); npc(b,-3,3.6,'F','Amira','Mall guide',['Bowling, food and jumping are upstairs.','Ice skates are at the blue counter.','The Sky Train stops at our upper door!'],'#1f8a99')
        for s in(-1,1): P(b,s*20,20.9,'F',lambda k:(k.box(-4,4,2,9,-.4,0,'oakw','MapFrame'),k.box(-3.7,3.7,2.3,8.7,-.46,-.4,'petal_white','CityMap',nc=1,use='map',text='CITY MAP\nClick to travel',tc='#2c3e5c'))); [P(b,s*x,20,'F',palm2,12.6,.8) for x in(30,42)]; P(b,s*84,20.6,'F',vending,('Water|Slush|Snack bar','Lemonade|Chocolate|Juice box')[s>0]); P(b,s*92,20.6,'F',vending,('Orange juice|Snack bar','Water|Candy')[s>0]); P(b,s*74,1.4,'B',parkbench); P(b,s*36,1.4,'B',parkbench); P(b,s*100,2,'B',planter,8)
        with b.group('PhotoSpot'),b.at(-72,0,19.6): b.box(-5,5,0,9.6,.6,1,'sky','PhotoWall'); [b.ball(-3.4+3.4*i,2.2+.8*(i%2),.5,3.2,'whiteboard',name='Cloud',nc=1) for i in range(3)]; b.sign(0,7.8,.6,8,1.8,'I LOVE THE BAY',st='sky',color='#ffffff',d=.05); b.box(-.4,.4,0,.08,-2.4,-1.6,'gold','PhotoSpot',nc=1,use='photo')
        [b.downlight(x,z,14.7,30,.9) for x in(-94,-70,-40,-14,14,40,70,94) for z in(6,16) if (z==6)!=(int(abs(x))%4==2)]
    with b.group('MallHall'):
        rink(b); [P(b,s*21.4,32,'F',palm2,24,1.2) for s in(-1,1)]; [P(b,s*21.4,94,'F',palm2,24,1.2) for s in(-1,1)]
        for s in(-1,1): [P(b,s*40,z,'L' if s>0 else 'R',parkbench) for z in(74,86)]; P(b,s*40,68,'F',planter,3,6); b.downlight(s*40,34,14.7,26,.9); b.downlight(s*40,80,14.7,26,.9); b.downlight(s*30,106,14.7,28,.9)
        with b.group('Stage'),b.at(0,0,112):
            b.box(-20,20,0,1.4,3,15.4,'charwood','StageFloor'); b.box(-20,20,1.1,1.3,2.9,3,'neon_pink','StageGlow',nc=1); b.box(-4,4,0,.7,1.4,3,'charwood','StageStep'); b.box(-13,13,4,13.4,14.9,15.3,'black','BigFrame',nc=1); b.box(-12.6,12.6,4.3,13.1,14.8,14.9,'screen','Screen',nc=1,use='tv',ua=dict(Kind='tv')); P(b,-15.6,9,'R',piano,y=1.4); P(b,14.6,9,'F',drums,y=1.4); b.cyl(2,3.6,6,.12,4.4,'black',name='MicStand',nc=1); b.ball(2,5.9,6,.4,'dark',name='Mic',nc=1); b.cyl(2,1.5,6,1.4,.12,'black',name='MicStand',nc=1); [b.box(s*18.6-1,s*18.6+1,1.4,6,12,14,'dark','Speaker') for s in(-1,1)]
        [b.seat(-9.5+4*i+.0,-9.5+4*i+3,1.2,1.6,103,105,('coral','aqua','mustard')[i%3]) or b.box(-9.3+4*i,-6.7+4*i,0,1.2,103.2,104.8,'whiteboard','BenchFoot') for i in range(5)]
        for s in(-1,1):
            with b.at(0,0,0):
                with b.at(s*27,0,EZ): escalator(b,5,H,s>0,EL)
                with b.at(s*33,0,EZ): escalator(b,5,H,s<0,EL)
        for l in(1,2):
            for i,s in enumerate((-1,1)):
                with b.at(s*36,(l-1)*H,119): lift(b,l,2,'Mall',names=('G','1'),shaft=i+1,H=H if l==1 else 15.2)
    with b.at(0,H,0):
        ho=[AT,(-36,-24,EZ+10,EZ+EL+.1),(24,36,EZ+10,EZ+EL+.1)]; b.room('Upper hall',-W,W,.45,22,'terrazzo'); b.room('Gallery',-44,44,22,ZE-.45,'marble',holes=ho+[(-28,28,110,ZE)]+LIFTS); 
        with b.group('GalleryRails'):
            b.rail('x',AT[2],AT[0],AT[1],top='aqua'); b.rail('x',AT[3],AT[0],AT[1],top='aqua')
            for s in(-1,1): b.rail('z',s*24,AT[2]+.2,EZ+10,top='aqua'); b.rail('z',s*24,EZ+EL+.6,AT[3]-.2,top='aqua'); b.rail('z',s*36,EZ+10,EZ+EL-.4,top='aqua'); b.rail('x',EZ+10,min(s*24.2,s*36),max(s*24.2,s*36),top='aqua')
        with b.group('UpperHall'):
            D=restrooms(b,-28,28,110.3,ZE-.45); b.wall('x',110,-28.3,28.3,D,y1=13); [b.wall('z',s*28,110.3,ZE-.45,y1=13) for s in(-1,1)]; b.box(-28.3,28.3,13,13.3,109.7,ZE-.45,'ceiling','LowCeiling',nc=1); b.sign(0,11.2,109.7,12,1.6,'RESTROOMS',st='navyp',color='#ffffff')
            with b.at(40,0,14): 
                P(b,14,7,'F',cafecounter,18,'Latte|Cloud latte|Mint tea|Hot chocolate','Croissant|Muffin|Cookie','teal','oakw','COFFEE',None,('Nina','Barista',['Cloud latte is my favourite!','Take it to the train.'],'#5a3826')); [P(b,-14+0*i+7*(i-1),-5,'F',ctable,2,'cognac') for i in range(3)]
            for x in(-90,-70,-40): P(b,x,1.6,'B',lambda k:sofa(k,8,'coral','petal_white')); P(b,x,7,'F',coffee)
            for x in(-58,-28): P(b,x,3,'F',plant,7)
            [b.downlight(x,z,15.1,30,.9) for x in(-94,-64,-34,-4,26,56,90) for z in(11,)]; [b.downlight(s*36,z,15.1,24,.8) for s in(-1,1) for z in(36,78,104)]
            npc(b,-11,8,'F','Theo','Door helper',['The Sky Train is right outside.','Mind the gap and have fun!'],'#1f8a99'); [P(b,s*41,z,'L' if s>0 else 'R',parkbench) for s in(-1,1) for z in(48,58)]
            with b.at(-11,0,.5,'B'): b.sign(0,12.6,0,14,1.8,'SKY TRAIN',st='navyp',color='#ffffff',d=.1)
def shell(b):
    W=dict(sto='whiteboard',sti='wall',fr='white'); gl=lambda x,w=14,t=13:(x,w,t,'win',dict(sill=.6,div=4)); dd=lambda x:[(x-3.55,7,10,'glass',dict(hinge=-1)),(x+3.55,7,10,'glass',dict(hinge=1))]
    with b.group('Walls'):
        b.ext('x',0,-XE-.45,XE+.45,[gl(x) for x in(-96,-78,-34,-16,2,20,38,78,96)]+dd(-56)+dd(56),-1,y1=15.4,**W); b.ext('x',ZE,-XE-.45,XE+.45,[],1,y1=15.4,**W); [b.ext('z',s*XE,.45,ZE-.45,[(11,14,13,'win',dict(sill=.6,div=4))],s,y1=15.4,**W) for s in(-1,1)]
        with b.at(0,H,0):
            b.ext('x',0,-XE-.45,XE+.45,[gl(x,16,14) for x in(-94,-74,-54,-34,16,36,56,76,94)]+[(-11,15.6,11)],-1,y0=-.6,y1=16.4,**W); b.ext('x',ZE,-XE-.45,XE+.45,[],1,y0=-.6,y1=16.4,**W); [b.ext('z',s*XE,.45,ZE-.45,[(11,14,14,'win',dict(sill=.6,div=4))],s,y0=-.6,y1=16.4,**W) for s in(-1,1)]
        b.wall('x',22,-XE+.45,-44.3,y1=14.8,st='wall_warm'); b.wall('x',22,44.3,XE-.45,y1=14.8,st='wall_warm')
        for z in(57,92): [b.wall('x',z,min(s*44.3,s*(XE-.45)),max(s*44.3,s*(XE-.45)),y1=14.8,st='wall_sage' if (z==57)==(s<0) else 'wall_warm') for s in(-1,1)]
        with b.at(0,H,0): b.wall('x',22,-XE+.45,-44.3,y1=15.2,st='wall_warm'); b.wall('x',92,-XE+.45,-44.3,y1=15.2)
        # coloured fins outside
        F=('coral','aqua','petal_yellow','mint','whiteboard')
        for i in range(17):
            x=-104+13*i; 
            if abs(x+11)>9 and abs(abs(x)-56)>9: b.box(x-.4,x+.4,15,33.6,-2,-.45,F[i%5],'Fin')
            b.box(x-.4,x+.4,.0,33.6,ZE+.45,ZE+1.6,F[(i+2)%5],'Fin')
        for s in(-1,1): [b.box(s*(XE+.45),s*(XE+1.8),0,33.6,22+12*i-.4,22+12*i+.4,F[(i+(s>0))%5],'Fin') for i in range(9)]
        for s in(-1,1): b.box(s*56-11,s*56+11,11.4,12.2,-9,-.45,'coral','Canopy'); [b.cyl(s*56+q*10,5.6,-8.2,.7,11.4,'whiteboard',name='CanopyPost') for q in(-1,1)]; b.sign(s*56,13.4,-8.6,14,2.2,'BAY MALL',st='coral',color='#ffffff',d=.3); b.box(s*56-8,s*56+8,11.2,11.4,-8,-2,'neon_white','CanopyLight',nc=1,light=[22,.9])
        b.box(-44,44,33.6,47,-1.4,-.6,'aqua','NameBoard'); b.box(-44,44,35.6,47,-.6,-.1,'whiteboard','NameBoardBack'); b.sign(0,40.4,-1.4,80,11,'BAY MALL',st='aqua',color='#ffffff',d=.2); [b.box(s*44,s*46,30,48,-2,.4,'coral','NameFin') for s in(-1,1)]
    b.slab(-XE+.45,XE-.45,.45,ZE-.45,[AT,(-36,-24,EZ+10,EZ+EL+.1),(24,36,EZ+10,EZ+EL+.1),(-40.4,-31.6,119,ZE-.4),(31.6,40.4,119,ZE-.4)],top=H,t=1.1)
    b.slab(-XE+.45,XE-.45,.45,ZE-.45,[AT],top=31.4,t=.2); flatroof(b,-XE-.8,XE+.8,-.8,ZE+.8,33.4,'whiteboard','concrete',1.8,'aqua',[AT])
    with b.group('GlassRoof'):
        for s in(-1,1):
            with b.at(0,0,63,turn=90*s): b.slope(-33.4,33.4,-24.4,33.2,0,41,.3,'glass_ext','RoofGlass'); [b.slope(x-.25,x+.25,-24.4,33.5,0,41.3,.5,'whiteboard','RoofBeam',nc=1) for x in(-33.2,-22,-11,0,11,22,33.2)]
        b.box(-.5,.5,40.8,41.8,29.6,96.4,'whiteboard','RoofRidge',nc=1)
        for z in(29.8,96.2): b.wedge(-24,0,33.4,41,z-.2,z+.2,'glass_ext','R','RoofEnd'); b.wedge(0,24,33.4,41,z-.2,z+.2,'glass_ext','L','RoofEnd')
    with b.group('SkyWhale'),b.at(0,29,63,turn=20):                                 # big friendly whale under the glass roof
        for d,z,L in((5,-8.6,2.4),(7,-6.4,2.4),(8,-3.4,3.8),(8,.4,3.8),(7,3.8,3.2),(5.2,6.8,3),(3.4,9.4,2.6),(2,11.6,2.2)): b.cyl(0,.0,z,d,L,'sky','z','Whale',nc=1)
        b.box(-2.6,2.6,-4.3,-3.2,-8,4,'whiteboard','WhaleBelly',nc=1); b.box(-5,5,-.3,.3,12,15,'sky','WhaleTail',nc=1); [b.box(s*3.6,s*9,-2,-1.4,-3,0,'sky','WhaleFin',nc=1) for s in(-1,1)]; [b.ball(s*3.3,.6,-7.4,.9,'black',name='WhaleEye',nc=1) for s in(-1,1)]; [b.cyl(0,6.5,z,.1,6,'steel',name='Wire',nc=1) for z in(-5,5)]
def outside(b):
    lot(b,-122,122,-46,152,'paving',[(-XE-.45,XE+.45,-.45,ZE+.45)],name='MallSquare')
    with b.group('MallOutside'):
        for s in(-1,1):
            for x in(70,88,106): P(b,s*x,-8,'F',flowerbed,10,4,('petal_pink','petal_yellow','petal_blue'),y=-.1)
            for x in(56,84,112): P(b,s*x,-38,'F',palm2,9.2,.85,y=-.1)
            P(b,s*64,-20,'F',parkbench,y=-.1); P(b,s*76,-20,'F',parkbench,y=-.1); P(b,s*70,-20.6,'F',bin,y=-.1); [P(b,s*115,z,'F',tree,17,1.2,y=-.1) for z in(12,42,72,102,140)]
            [P(b,s*x,144,'F',tree,16,1.1,y=-.1) for x in(20,50,80)]
        with b.group('BikeStand'),b.at(-92,-.1,-18): [b.box(-4+2*i-.06,-4+2*i+.06,0,2.6,-.8,.8,'steel','BikeRail',nc=1) for i in range(5)]
def mall(b):
    b.start=(56,-20); b.ceil=14.8; b.bank='Mall'; outside(b)
    with b.group('BayMall'): shell(b); hall(b); ground(b)
    with b.group('BayMallUp'),b.at(0,H,0): upstairs(b)
