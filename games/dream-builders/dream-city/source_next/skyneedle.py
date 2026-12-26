"""The Sky Needle: a slim lookout tower with two lifts, a round cafe in the clouds, an open roof deck and a very long slide back down.
Origin: middle of the tower. The ground is x -44..44, z -41..41; the way in is at the front (-Z)."""
from bayprops import *
from waterpark import chute,rideway
from streets import cart
import trip
from roadside import weatherface
G=-.1; NL=3; BANK='Needle'; CAFE=154; DECK=168; NAMES=('G','1','2')
def octaplate(b,r,y0,y1,st,name,holes=()):
    """eight-sided floor that can have holes; r = distance to each side"""
    q=r*math.tan(math.pi/8)
    for a in((-r,r,-q,q),(-q,q,q,r),(-q,q,-r,-q)):
        for c in b.cut(list(a),list(holes)): b.box(c[0],c[1],y0,y1,c[2],c[3],st,name)
    for i in range(4):
        with b.at(turn=45+90*i): b.box(-q,q,y0+.01,y1-.012,-r,-q*1.4142+.05,st,name)
def octaroom(b,name,s):
    """tells the checks and the light switches where the room is"""
    a,c=b.pt(-s,0,-s),b.pt(s,0,s); b.rooms.append(dict(n='/'.join(b.path+[name]),x=sorted((a[0],c[0])),z=sorted((a[2],c[2])),y=b.t[1],area=4*s*s*.8))
def lifts(b,l,H=14):
    for k,x in enumerate((-4.6,4.6)):
        with b.at(x,0,-4.4): lift(b,l,NL,BANK,NAMES,k+1,H,'navyp')
def legs_(b):
    with b.group('NeedleLegs'):
        for i in range(4):
            with b.at(turn=45+90*i): beam(b,(0,G,-34),(0,60,-12.6),4,'whiteboard','NeedleLeg'); beam(b,(0,59,-12.9),(0,146,-10.4),3.4,'whiteboard','NeedleLeg'); b.box(-3.4,3.4,G,1.4,-37.2,-31.2,'aqua','LegFoot')
        for y,r in((32,19.6),(61,12),(104,11.4)):
            for i in range(8):
                with b.at(turn=45*i): w=2*r*math.tan(math.pi/8)+.5; b.box(-w/2,w/2,y,y+1.6+.02*(i%2),-r-.6,-r+.6,'aqua','LegRing',nc=1)
    with b.group('Shaft'):
        octa(b,8.6,13.9,141,('sky','whiteboard'),name='ShaftWall')
        for i in range(0,8,2):
            with b.at(turn=45*i): [b.box(-2.2,2.2,22+20*k,34+20*k,-9.15,-9,'neon_teal','ShaftGlow',nc=1) for k in range(6)]
def lobby(b):
    R=24; q=R*math.tan(math.pi/8)
    with b.group('NeedleLobby'):
        for i in range(8):
            with b.at(turn=45*i):
                ops=[(-3.05,6,10,'glass',dict(hinge=-1)),(3.05,6,10,'glass',dict(hinge=1))] if i==0 else ([] if i==4 else [(0,14,10.4,'win',dict(sill=1.6,div=4))])
                b.ext('x',-R,-q-.25,q+.25,ops,-1,sto='whiteboard',sti='wall',fr='aqua')
        octaplate(b,R+.4,-1.1,0,'terrazzo','Needle lobby floor'); octaroom(b,'Needle lobby',16.5); octaplate(b,R+1.8,13,14,'whiteboard','LobbyRoof'); octaplate(b,R+2.2,12.2,13,'aqua','LobbyRoofEdge',[(-R-.45,R+.45,-R-.45,R+.45)])
        lifts(b,1); b.box(-13,13,14,18.6,-25.4,-24.6,'aqua','NameWall'); b.sign(0,16.3,-25.4,24,3.6,'SKY NEEDLE',st='aqua',color='#ffffff',d=.16)
        b.box(-3.2,3.2,0,.03,-23.4,-5,'aqua','FloorPath',nc=1); b.sign(0,11.2,-4.75,16,1.4,'UP TO THE CLOUDS',st='navyp',color='#7fe3c4',d=.08)
        P(b,-19,-6,'R',reception,10,'walnut','marble','SKY NEEDLE'); npc(b,-20.4,-6,'R','Celeste','Ticket helper',['Two lifts, one minute, one amazing view.','The slide is 800 studs long. Eight hundred!','The way up is always free.'],'#1f8a99')
        P(b,17,-8,'L',lsofa,10,8,'aqua','coral'); P(b,11.8,-8,'L',coffee); P(b,12.6,-8,'L',rug,10,9,'sand','aqua'); P(b,20,3,'L',plant,6); P(b,-20,4,'R',plant,6); P(b,-8,-20,'B',planter,6); P(b,8,-20,'B',planter,6)
        with b.group('HeightModels'),b.at(0,0,16):                                       # who is taller?
            b.box(-9,9,0,2.2,-2.4,2.4,'whiteboard','ModelTable')
            for x,h,c,n in((-6.6,1,'coral','A GIRAFFE  21'),(-2.2,3.4,'sand','DREAM TOWER 126'),(2.2,2.1,'whiteboard','LIGHTHOUSE 80'),(6.6,6.2,'aqua','SKY NEEDLE 230')):
                b.cyl(x,2.2+h/2,0,.9 if n[0]=='S' else 1.3,h,c,name='Model',nc=1); b.sign(x,1.2,-2.4,4,.8,n,st='navyp',color='#ffffff',d=.05)
            b.cyl(6.6,2.2+4.6,0,2.4,.9,'whiteboard',name='Model',nc=1)
        with b.at(0,0,23.4,'F'): b.box(-8.6,8.6,2.6,11,-.2,0,'navyp','FactBoard',nc=1); b.sign(0,9.6,-.2,16,1.6,'HOW HIGH IS HIGH?',st='navyp',color='#ffd75e',d=.05); b.sign(0,6,-.2,16,4.6,'230 studs to the top of the mast\n154 studs to the cafe\n1 very long slide',st='navyp',color='#ffffff',d=.05)
        for x,z in((-12,-12),(12,-12),(-12,12),(12,12),(0,-15),(0,11)): b.downlight(x,z)
def cafe(b):
    R=27; q=R*math.tan(math.pi/8)
    with b.group('CloudCafe'),b.at(0,CAFE,0):
        for r,a,c,st in((13,-14,-9.6,'aqua'),(18,-9.6,-5.2,'whiteboard'),(23,-5.2,-1.1,'aqua')): octafloor(b,r,a,c,st,'HeadUnder')
        octaplate(b,R+.8,-1.1,0,'oak','Cloud cafe floor'); octaroom(b,'Cloud cafe',18.5)
        for i in range(8):
            with b.at(turn=45*i):
                w=2*R*math.tan(math.pi/8); 
                if i==2: b.box(-w/2-.2,w/2+.2,0,13,-R-.3,-R+.3,'wall','CafeWall'); b.box(-w/2-.2,w/2+.2,0,13,-R-.5,-R-.3,'whiteboard','HeadWall'); continue
                b.box(-w/2,w/2,0,1.6,-R-.3,-R+.3,'whiteboard','HeadWall'); b.box(-w/2,w/2,1.6,11.4,-R-.1,-R+.1,'glass_ext','HeadGlass'); b.box(-w/2,w/2,11.4,13,-R-.3,-R+.3,'whiteboard','HeadWall'); [b.box(x-.2,x+.2,1.6,11.4,-R-.3,-R+.3,'aqua','HeadPost') for x in(-w/2+.05,-w/6,w/6)]
                b.box(-w/2-.1,w/2+.1,-.9,-.3,-R-1.1,-R-.75,'neon_teal','HeadGlow',nc=1)
        with b.at(turn=90): b.box(-11.2,11.2,-.9,-.3,-R-1.1,-R-.75,'neon_teal','HeadGlow',nc=1)
        lifts(b,2)
        b.wall('x',4.6,-9.3,9.3,st='navyp'); 
        P(b,-26.6,0,'R',cafecounter,16,'Cloud latte|Hot chocolate|Lemonade|Mint tea','Cloud cake|Croissant|Cupcake','aqua','oakw','CLOUD CAFE',None,('Nimbus','Barista',['A Cloud latte in the clouds. You have to.','On clear days you can see the Dream Tower.'],'#59c3cf'))
        for i,(a,c) in enumerate(((-75,'coral'),(-52,'aqua'),(-28,'mustard'),(28,'coral'),(52,'aqua'),(75,'mustard'),(100,'coral'),(128,'aqua'))): r=21.4; x,z=r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)); (P(b,x,z,'F' if abs(a)<40 or abs(a)>140 else 'L',ctable,2,c,'oakw',2.8,'steel',i%3) if a>-60 else None)
        for a,n in((0,'The mall'),(180,'The airport')): 
            with b.at(turn=-a): P(b,0,-25,'F',telescope,n)
        npc(b,6,-18,'F','Aria','Visitor',['I can see my house from here!','The boats look like toys.'],'#8465b5')
        with b.at(-10,0,14,'L'): b.stairs(5,14,1.4,1,'oakw','LR',top='aqua')
        b.box(8.8,9.6,0,12.9,8.4,8.8,'navyp','StairPost'); 
        for x,z in((-14,-14),(14,-14),(0,-19),(19,0),(14,16),(-14,17),(-19,-3)): b.downlight(x,z)
        b.sign(0,11.2,-4.75,14,1.4,'CLOUD CAFE',st='navyp',color='#7fe3c4',d=.08)
        for x,y,z,d in((-10,11.4,-10,2.6),(-8,11.6,-11,2),(9,11.3,-12,2.8),(11,11.5,-10.6,2)): b.ball(x,y,z,d,'whiteboard',name='CeilingCloud',nc=1)
HOLE=(-7.6,9.7,8.9,14.1)
def deck(b):
    R=27.8
    with b.group('SkyDeck'),b.at(0,DECK,0):
        octaplate(b,R,-1,0,'deck','DeckFloor',[HOLE]); octaroom(b,'Sky deck',18.5); octaplate(b,R+.6,-1.4,-.5,'whiteboard','DeckEdge',[(-R-.02,R+.02,-R-.02,R+.02)])
        lifts(b,3,10.6)
        b.box(-9.6,9.6,9.6,10.6,-5.2,5.2,'aqua','LiftRoof'); b.box(-9.2,-8.9,0,9.6,-4.1,4.3,'navyp','LiftSide'); b.box(8.9,9.2,0,9.6,-4.1,4.3,'navyp','LiftSide')
        with b.group('SkyWeather'): b.box(-9.32,-9.2,1.9,8.9,-3.9,4.1,'steel','MapPanel',nc=1); P(b,-9.32,.1,'L',weatherface,7.6,2.1,8.7)
        b.rail('x',8.75,-7.7,9.7,y=0,top='aqua'); b.rail('x',14.25,-7.7,9.7,y=0,top='aqua'); b.rail('z',-7.7,8.9,14.1,y=0,top='aqua')
        q=R*math.tan(math.pi/8); p=R-.5; w=p*math.tan(math.pi/8)
        for i in range(8):                                                                  # railing with two openings: the glass step (front) and the slide (right)
            with b.at(turn=45*i):
                for u,v in(((-w,-4.2),(4.2,w)) if i==0 else ((-w,-10.6),(-5.4,w)) if i==6 else ((-w,w),)): b.rail('x',-p,u,v,h=4,y=0,top='aqua') if v-u>.3 else None
        with b.group('GlassStep'):                                                          # a glass floor that sticks out
            b.box(-4,4,-.5,-.02,-36,-R+.02,'glass_rail','GlassFloor'); b.rail('x',-35.9,-4,4,h=4,top='aqua'); [b.rail('z',s*4.1,-36,-R+.4,h=4,top='aqua') for s in(-1,1)]; [b.box(s*4.1-.2,s*4.1+.2,-1.05,-.52,-36.1,-R-.65,'aqua','StepBeam') for s in(-1,1)]; b.box(-4.3,4.3,-1,-.5,-36.3,-35.9,'aqua','StepBeam')
            with b.at(-6.6,0,-24): b.sign(0,4.6,0,4.4,1.6,'GLASS\nFLOOR',st='coral',color='#ffffff',d=.12); b.box(-.2,.2,0,3.8,-.12,.1,'steel','SignPost')
        for a in(-135,-90,45,135): 
            with b.at(turn=-a): P(b,0,-25.4,'F',telescope,{-135:'The stadium',-90:'Dream City',45:'The hotel',135:'The animal park'}[a])
        for x,z,f in((-17,-8,'R'),(-17,8,'R'),(12,-17,'B'),(-12,-17,'B')): P(b,x,z,f,parkbench)
        for x,z in((-18,17),(18,17),(18,-17),(-18,-18)): P(b,x,z,'F',planter,5,2.4); P(b,x,z,'F',palm2,8,.6,y=1.4)
        npc(b,14,-7,'R','Dash','Slide helper',['Sit down, arms in, and wheee!','Eight hundred studs. My record is seventeen seconds.'],'#f0806a'); npc(b,-6,-13,'F','Skye','Guide',['Left is Dream City, right is the sea.','Step on the glass if you are brave.'],'#59c3cf')
        with b.group('Mast'):
            for i,(d,y0,y1) in enumerate(((5,10.6,16),(3.4,16,28),(2.2,28,44),(1.1,44,60))): b.cyl(0,(y0+y1)/2,0,d,y1-y0,('aqua','whiteboard')[i%2],name='Mast',nc=1)
            b.ball(0,61.2,0,3,'neon_red',name='MastLight',nc=1,tag='DreamNight',light=[50,1.4]); [b.cyl(0,y,0,d,.5,'neon_teal',name='MastRing',nc=1) for y,d in((16,6.4),(28,4.6),(44,3.4))]
SR=35.4; DROP=(DECK-1.4,4.2); LOOPS=4
def skyslide(b):
    """four times round the tower and out at the front corner"""
    N=8*LOOPS; pts=[(27.3,DECK-.1,8),(31,DECK-.6,7.4),(34.4,DECK-1.1,3.6)]+[(SR*math.cos(math.radians(-45*i-6*(i==0))),DROP[0]+(DROP[1]-DROP[0])*i/N,SR*math.sin(math.radians(-45*i-6*(i==0)))) for i in range(N+1)]
    pts+=[(SR,2.2,-10),(SR,1,-20),(SR,.8,-27)]
    with b.group('SkySlide'):
        T=chute(b,pts,4.4,('coral','petal_yellow','aqua'),step=9.4,side=2)
        x,y,z=25.2,DECK,8
        with b.group('SlideStart'):
            b.box(x-1.6,x+1.6,y,y+.12,z-1.8,z+1.8,'coral','SlideMat',nc=1,use='slide',ua=dict(Path=trip.text([(round(p[0]-x,2),round(p[1]-y-.06,2),round(p[2]-z,2)) for p in rideway(T,(26.4,DECK+.1,8),[(SR,1.4,-32)],9)]),Speed=52,What='The Sky Slide',Do='Slide all the way down',Reach=8))
            [b.box(27-.3,27+.3,y,y+9,z+s*2.9-.3,z+s*2.9+.3,'coral','ArchPost') for s in(-1,1)]; b.box(26.6,27.4,y+9,y+11.4,z-3.4,z+3.4,'coral','ArchBeam',nc=1)
            with b.at(26.6,y,z,'L'): b.sign(0,10.2,0,6.4,1.8,'SKY SLIDE',st='coral',color='#ffffff',d=.12)
        for i in range(1,N,2):
            a=math.radians(-45*i); yy=DROP[0]+(DROP[1]-DROP[0])*i/N-.5
            if yy<138: r0=9; beam(b,(r0*math.cos(a),yy-3 if yy>18 else yy,r0*math.sin(a)),((SR-1.6)*math.cos(a),yy,(SR-1.6)*math.sin(a)),.7,'whiteboard','SlideArm',nc=1) if yy>18 else b.cyl(SR*math.cos(a),yy/2,SR*math.sin(a),.9,yy,'whiteboard',name='SlidePost')
        for x0,z0 in((SR,-10),): [b.box(x0+s*2.6-.3,x0+s*2.6+.3,G,2.6,z0-.3,z0+.3,'whiteboard','SlidePost') for s in(-1,1)]
        b.box(SR-3.4,SR+3.4,G,.7,-37.4,-27.4,'petal_blue','SoftMat'); b.box(SR-3.6,SR+3.6,G,1.2,-38.2,-37.4,'petal_yellow','SoftMat')
def needle(b):
    b.start=(0,-60); b.bank=BANK; b.ceil=13; b.box(-44,44,-1.1,G,-90,-41,'paving','TestGround'); q=24*math.tan(math.pi/8)
    lot(b,-44,44,-41,41,'paving',[(-24.2,24.2,-9.8,9.8),(-9.8,9.8,-24.2,24.2)],name='NeedleGround')
    with b.group('SkyNeedle'):
        legs_(b); lobby(b); cafe(b); deck(b); skyslide(b)
        for x,z in((-36,-30),(-36,30),(-20,36),(20,36),(36,30),(-38,0)): P(b,x,z,'F',palm2,15,1,y=G)
        for x,z,f in((-14,-34,'F'),(14,-34,'F')): P(b,x,z,f,flowerbed,12,3,('petal_red','petal_yellow'),y=G); P(b,x,z+4,f,parkbench,y=G)
        P(b,-36,-16,'R',cart,'petal_yellow','Balloon|Popcorn|Slush','Balloons','BALLOONS',y=G); npc(b,-38.2,-16,'R','Polly','Balloon seller',['Hold on tight, or you will fly up there!'],'#f4c542',y=G)
