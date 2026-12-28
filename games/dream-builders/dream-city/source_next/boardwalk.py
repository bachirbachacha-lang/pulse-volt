"""The wooden boardwalk of Dream Bay: from the pier along the water to the sunset deck, with a bait shop, a fish market and places to fish.
World coordinates. The deck is level with the street, the water of the sea stands at y -4."""
from bayprops import *
from kit import sty,tint,STY,turn3
from nature import palm2
from props import aquarium,till,signpost,noticeboard,clock
from pier import rod
from hills import barrel,canoe
from peak import bulbs_
from bits import crate_,flowerbox
from craft import gull
import random, math
G=-.1; A,C=952,974; N0,S0=-80,304; SUN=(963,320,23)                     # the two long edges, north and south end, the round deck
BRIDGE=((6,18),(176,188),(284,296)); PON=-2.6; N=dict(nc=1,noq=1)
def planks(b,x0,x1,z0,z1,along='z',step=8,seed=1,top=G,thick=1.,st='deck'):
    """a floor of planks: pieces with a slightly different brown, a darker board along both edges"""
    r=random.Random(seed); n=max(1,round(((z1-z0) if along=='z' else (x1-x0))/step))
    for i in range(n):
        hx=tint(STY[st]['hex'],r.uniform(.9,1.1)); u=lambda a,c:(a+(c-a)*i/n,a+(c-a)*(i+1)/n)
        b.box(x0,x1,top-thick,top,*u(z0,z1),st,'BoardwalkDeck',hx=hx) if along=='z' else b.box(*u(x0,x1),top-thick,top,z0,z1,st,'BoardwalkDeck',hx=hx)
def rope(b,ax,p,a0,a1,step=8,block=True,h=3.5):
    """a railing of thick posts with two ropes. ax: the way it runs; p: where it stands"""
    n=max(1,round((a1-a0)/step)); Q=lambda a,y:(a,y,p) if ax=='x' else (p,y,a)
    with b.group('RopeRail'):
        for i in range(n+1):
            a=a0+(a1-a0)*i/n; x,_,z=Q(a,0); b.box(x-.3,x+.3,G,G+h,z-.3,z+.3,'oakw','RopePost',hx='#8a6742',nc=1); b.box(x-.4,x+.4,G+h,G+h+.2,z-.4,z+.4,'oakw','RopePostCap',hx='#6e5133',**N); b.cyl(x,G+h-.75,z,.72,.3,'rope',name='RopeRing',**N)
            if i<n:
                c=a0+(a1-a0)*(i+1)/n; m=(a+c)/2
                for y in(h-.75,h-2.1): b.rod(Q(a,G+y),Q(m,G+y-.42),.17,'rope','Rope',**N); b.rod(Q(m,G+y-.42),Q(c,G+y),.17,'rope','Rope',**N)
        if block: b.box(a0,a1,G,G+h,p-.1,p+.1,'white','FenceBlock',tr=1,noq=1) if ax=='x' else b.box(p-.1,p+.1,G,G+h,a0,a1,'white','FenceBlock',tr=1,noq=1)
def lantern(b,h=10.4,lit=True):
    """a harbour lamp: a wooden post, an iron arm, a big lantern on a hook. The arm reaches to -Z"""
    with b.group('HarbourLantern'):
        b.box(-.75,.75,0,.5,-.75,.75,'stone_dark','LampStone',nc=1); b.box(-.36,.36,.5,h,-.36,.36,'oakw','LampPost',hx='#7b5a38'); b.box(-.5,.5,h,h+.3,-.5,.5,'dark','LampCap',**N); [b.box(-.42,.42,y,y+.2,-.42,.42,'dark','LampBand',**N) for y in(1.2,h-1.6)]
        b.rod((0,h-.5,0),(0,h-.2,-2.1),.2,'dark','LampArm',**N); b.rod((0,h-1.9,-.3),(0,h-.4,-1.4),.14,'dark','LampArm',**N); b.rod((0,h-.2,-2.1),(0,h-.75,-2.1),.09,'dark','LampHook',**N)
        with b.at(0,h-2.5,-2.1): b.box(-.62,.62,1.5,1.72,-.62,.62,'dark','LanternTop',**N); b.box(-.35,.35,1.72,1.95,-.35,.35,'dark','LanternTop',**N); b.box(-.62,.62,-.1,.1,-.62,.62,'dark','LanternFoot',**N); [b.box(x-.06,x+.06,.1,1.5,z-.06,z+.06,'dark','LanternBar',**N) for x in(-.55,.55) for z in(-.55,.55)]; b.box(-.5,.5,.1,1.5,-.5,.5,'glass','LanternGlass',**N); b.cyl(0,.75,0,.6,1.1,'neon_amber',name='LanternLight',tag='DreamNight',**(dict(light=[30,1.2],nc=1) if lit else N))
def swingbench(b,c='aqua'):
    """a hanging bench for two under a wooden frame. You look to -Z"""
    with b.group('SwingBench'):
        for s in(-1,1):
            for z in(-2.6,2.6): b.beam((s*4.2,0,z),(s*4.2,8.6,0),.4,.4,'oakw','SwingFrame',up=(1,0,0),hx='#8a6742',nc=1)
            b.box(s*4.2-.2,s*4.2+.2,2.4,2.8,-1.9,1.9,'oakw','SwingFrame',hx='#8a6742',nc=1)
        b.box(-4.8,4.8,8.4,8.9,-.3,.3,'oakw','SwingBeam',hx='#7b5a38',nc=1); [b.slope(-4.9,4.9,q*2.7,8.5,0,9.9,.16,('whiteboard',c)[k],'SwingRoof',nc=1,mat='Fabric') for k,q in enumerate((-1,1))]
        with b.group('Swing'):
            b.seat(-2.6,-.1,1.7,1.95,-1,.9,'oakw','SwingSeat',nc=1,use='swing',ua=dict(PivotY=6.6)); b.seat(.1,2.6,1.7,1.95,-1,.9,'oakw','Seat',nc=1)
            [b.box(-2.7,2.7,1.96,2.12,-1.05+.5*i,-.65+.5*i,'oakw','SwingSlat',**N) for i in range(4)]; [b.box(-2.7,2.7,2.5+.62*i,2.98+.62*i,.86,1.02,'oakw','SwingBack',**N) for i in range(3)]; [b.box(s*2.6-.12,s*2.6+.12,1.7,4.4,.8,1.05,'oakw','SwingBackPost',**N) for s in(-1,1)]; [b.box(s*2.6-.14,s*2.6+.14,3.0,3.2,-1,.9,'oakw','SwingArm',**N) for s in(-1,1)]
            [b.box(x-.85,x+.85,2.12,3.5,.42,.82,cc,'SwingCushion',**N) for x,cc in((-1.35,c),(1.35,'cream'))]
            [b.rod((s*2.62,3.1,z),(s*3.0,8.5,0),.1,'rope','SwingRope',**N) for s in(-1,1) for z in(-.9,.8)]
def fishing(b,i):
    """one place to fish: a rod in a holder, a stool, a bucket, a number. The water is along -Z"""
    with b.group('FishingPlace'):
        rod(b); b.spot(-1.5,1.5,0,.2,1,4,'FishingSpot',ua=dict(Number=i)); b.cyl(-.2,.75,2.6,1.7,1.5,'oakw',name='Stool',nc=1); b.cyl(-.2,1.56,2.6,1.8,.14,('coral','aqua','mustard','petal_pink')[i%4],name='StoolTop',seat=1,nc=1)
        b.box(3.05,3.35,0,4.2,-.25,.05,'oakw','NumberPost',hx='#8a6742',nc=1); b.cyl(3.2,4.7,-.12,1.7,.2,'navy','z','NumberSign',nc=1); b.sign(3.2,4.7,-.24,1.2,1.1,str(i),st='navy',color='#ffffff',d=.04)
def worm(b,x,y,z,s=1.,t=0):
    """the happy worm of the bait shop, with a little hat"""
    with b.at(x,y,z,turn=t):
        for i in range(7): b.oval((-2.6+.86*i)*s,(.6+.55*math.sin(i*1.05)+(1.5 if i==6 else .7 if i==5 else 0))*s,0,1.25*s,1.2*s,1.1*s,'petal_pink','Worm',hx=('#e58fa0','#d97f92')[i%2],noq=1)
        q=(2.56*s,(.6+.55*math.sin(6.3)+1.5)*s); [b.ball(q[0]+u*.26*s,q[1]+.2*s,-.5*s,.34*s,'whiteboard',name='WormEye',**N) for u in(-1,1)]; [b.ball(q[0]+u*.26*s,q[1]+.2*s,-.64*s,.16*s,'black',name='WormEye',**N) for u in(-1,1)]; b.oval(q[0],q[1]-.22*s,-.52*s,.5*s,.14*s,.2*s,'red','WormSmile',noq=1)
        b.cyl(q[0],q[1]+.62*s,0,1.5*s,.14*s,'straw',name='WormHat',**N); b.cyl(q[0],q[1]+.95*s,0,.85*s,.6*s,'straw',name='WormHat',**N); b.cyl(q[0],q[1]+.76*s,0,.9*s,.16*s,'red',name='WormHatBand',**N)
def rodrack(b,w=8,n=7):
    """fishing rods in a rack against the wall; the middle one can be taken"""
    with b.group('RodRack'):
        b.box(-w/2,w/2,0,.5,-1.2,0,'oakw','RackFoot',nc=1); b.box(-w/2,w/2,4.6,4.9,-.5,0,'oakw','RackBar',nc=1)
        for i in range(n):
            x=-w/2+w*(i+.5)/n; c=('coral','teal','navyp','mustard','lime','purple','orange')[i%7]; k=dict(use='take',ua=dict(Item='Fishing rod')) if i==n//2 else {}
            b.rod((x,.5,-.8),(x+.1,8.6,-.25),.14,'charwood','ShopRod',**(dict(nc=1,**k) if k else N)); b.cyl(x+.01,1.5,-.73,.3,1.5,'cork',name='RodGrip',**N); b.cyl(x+.16,2.6,-.9,.62,.3,c,'x','Reel',**N)
def baitshop(b):
    """The Happy Worm: rods, lures on a wall, a hotel for worms, a tank with little fish. Front to -Z, 28 wide, 20 deep"""
    w,d=28,20; r=random.Random(5)
    with b.group('BaitShop'):
        b.ceil=11; b.shell(-w/2,w/2,0,d,[(-8,8,8.6,'win',dict(sill=2.6,div=3)),(1.6,6,9,'door',dict(st='teal')),(9.6,6,8.6,'win',dict(sill=2.6,div=2))],[(-6,6,8.4,'win',dict(sill=4,div=2)),(8,6,8.4,'win',dict(sill=4,div=2))],[(d/2,6,8.4,'win',dict(sill=3.4,div=2))],[(d/2,6,8.4,'win',dict(sill=3.4,div=2))],sto='oakw',sti='oakw',fr='whiteboard')
        b.room('Bait shop',-w/2+.4,w/2-.4,.4,d-.4,'walnut_floor')
        for f,z,s in((-1,0,0),(1,d,0)):                                       # boards on the outside
            [b.box(-w/2-.06,w/2+.06,1.1*i+.98,1.1*i+1.08,z+f*.02-.05,z+f*.02+.05,'charwood','BoardLine',hx='#7a5a3a',**N) for i in range(0)]
        b.gable(-w/2-.4,w/2+.4,-.4,d+.4,11.2,6,'roof_blue','oakw',1.8,.6)
        # the sign with the worm
        b.box(-11,11,11.6,15.4,-1.0,-.6,'navy','ShopBoard',nc=1); [b.box(-11.2,11.2,y-.12,y+.12,-1.12,-.6,'whiteboard','ShopBoardEdge',**N) for y in(11.6,15.4)]; b.sign(-1.8,14.0,-1.02,17,1.7,'THE HAPPY WORM',st='navy',color='#ffe7a8',d=.06); b.sign(-1.8,12.4,-1.02,15,1.0,'BAIT  -  RODS  -  GOOD ADVICE',st='navy',color='#ffffff',d=.06); worm(b,9.4,12.0,-1.4,.62)
        [b.rod((x,15.4,-1.0),(x,16.2,-2.4),.12,'dark','SignLampArm',**N) for x in(-7,0,7)]; [b.box(x-.7,x+.7,16.0,16.3,-2.9,-2.1,'dark','SignLamp',**N) for x in(-7,0,7)]; [b.box(x-.6,x+.6,15.94,16.0,-2.8,-2.2,'neon_amber','SignLampGlow',tag='DreamNight',**(dict(nc=1,light=[16,1]) if x==0 else N)) for x in(-7,0,7)]
        # inside: the counter
        with b.group('Counter'),b.at(-5.5,0,d-6.6,'F'):
            b.box(-6,6,0,3.2,-.9,.9,'oakw','ShopCounter',hx='#8a6742'); b.box(-6.3,6.3,3.2,3.45,-1.2,1.1,'walnut','CounterTop'); [b.box(-5.9+1.98*i,-4.1+1.98*i,.5,2.9,-1.0,-.9,('aqua','cream')[i%2],'CounterPanel',**N) for i in range(6)]
            till(b,'Bait box|Fishing hat|Snack bar|Water','Bait and snacks'); b.box(3.0,5.4,3.45,4.7,-.6,.6,'glass','LureBox',**N); [b.oval(3.4+.5*i,3.62,(-.2,.25)[i%2],.36,.2,.7,('red','yellow','lime','sky')[i%4],'Lure',noq=1) for i in range(4)]
            b.cyl(-4.4,3.95,0,1.,1.,'navy',name='Mug',**N); [b.rod((-4.4+.12*q,4.2,0),(-4.4+.4*q,5.4,.1*q),.07,('coral','yellow','teal')[q+1],'Pencil',**N) for q in(-1,0,1)]
        npc(b,-7.6,d-4.6,'F','Barnaby','Bait seller',['Worms? They live better than I do!','Best time to fish? When you feel like it.','Wait for the float to dip, then pull. Not before!'],'#3a9a98','#6b4d36')
        # the wall with lures, behind the counter
        with b.group('LureWall'),b.at(-5.5,0,d-.6):
            b.box(-5.6,5.6,6.6 if 0 else 5.0,9.6,-.16,0,'cork','PegBoard',nc=1) if False else None
        with b.group('LureWall'),b.at(13.4,0,4.6,'L'):
            b.box(-3,3,3.0,9.0,-.2,0,'cork','PegBoard',nc=1)
            for i in range(24): x=-2.5+(i%6)*1.0; y=8.3-(i//6)*1.4; b.rod((x,y+.45,-.26),(x,y+.2,-.3),.05,'steel','LureHook',**N); b.oval(x,y-.1,-.34,.3,.72,.2,r.choice(('red','yellow','lime','sky','orange','petal_pink')),'Lure',noq=1)
            b.sign(0,9.7,-.2,5.4,.9,'LUCKY LURES',st='red',color='#ffffff',d=.1)
        with b.at(13.4,0,15.2,'L'): rodrack(b,7.4,7)
        with b.at(-13.4,0,15.2,'R'): aquarium(b,6,3.2,2.6); b.sign(0,7.0,-.2,5.6,.9,'LITTLE FISH, NOT FOR SALE',st='teal',color='#ffffff',d=.1)
        with b.group('WormHotel'),b.at(4.4,0,d-.6):                             # a glass house for worms with floors, doors and names
            b.box(-3.4,3.4,0,2.6,-2.2,0,'walnut','HotelTable'); b.box(-3.2,3.2,2.6,6.6,-1.9,-.1,'glass','HotelGlass',nc=1); [b.box(-3.1,3.1,2.62+1.3*k,3.3+1.3*k,-1.8,-.2,'soil','HotelSoil',hx=('#5b4030','#6d4d38','#7d5a42')[k],**N) for k in range(3)]
            for k in range(9): x=-2.6+.65*k; y=3.36+1.3*(k%3); b.rod((x-.3,y,-1.86),(x+.1,y+.16,-1.88),.16,'petal_pink','HotelWorm',hx='#e58fa0',**N); b.rod((x+.1,y+.16,-1.88),(x+.42,y,-1.86),.16,'petal_pink','HotelWorm',hx='#d97f92',**N)
            b.box(-3.3,3.3,6.6,6.9,-2,0,'red','HotelRoof',**N); b.sign(0,7.6,-1.2,5.4,1.1,'WORM HOTEL ***',st='navy',color='#ffe7a8',d=.12); b.sign(0,1.5,-2.21,4.6,1.0,'Please do not knock on the glass',st='walnut',color='#fff3dc',d=.05)
        with b.group('BigFish'),b.at(-5.5,8.4,d-.7):                            # the one that got away
            b.box(-3.8,3.8,-1.3,1.3,-.2,0,'walnut','FishBoard',nc=1); b.oval(0,0,-.6,5.6,1.7,.9,'teal','WoodenFish',nc=1); b.tri((2.4,0,-.6),(4.0,1.2,-.6),(4.0,-1.2,-.6),'teal',.3,'WoodenFish',nc=1); b.ball(-1.9,.25,-1.0,.42,'whiteboard',name='FishEye',**N); b.ball(-1.95,.25,-1.18,.2,'black',name='FishEye',**N); b.sign(0,-1.8,-.1,6.6,.8,'THE ONE THAT GOT AWAY',st='walnut',color='#ffe7a8',d=.1)
        with b.at(9.6,0,2.4): barrel(b,0,0,0,0,False,.8); [b.rod((q*.3,1.6,.1*q),(q*.75,7.4,.5*q),.13,('coral','teal','mustard')[q+1],'BarrelRod',**N) for q in(-1,0,1)]
        with b.group('Nets'):                                                  # a net with corks under the ceiling
            for i in range(9): b.rod((-13,10.6-.1*abs(i-4),2+1.6*i),(-2,9.4+.12*abs(i-4),2+1.6*i),.06,'rope','Net',**N)
            for i in range(7): b.rod((-13+1.8*i,10.6-.2*i,2),(-13+1.8*i,10.6-.2*i,14.8),.06,'rope','Net',**N)
            [b.ball(-12+2.6*i,10.1-.28*i,3+2.2*(i%5),.6,('red','orange','whiteboard')[i%3],name='NetFloat',**N) for i in range(5)]
        for x,z in((-6,6),(6,8),(-6,13)): b.rod((x,11,z),(x,9.4,z),.08,'dark','LampRope',**N); b.cyl(x,9.1,z,1.7,.7,'brass',name='LampShade',**N); b.cyl(x,8.75,z,1.2,.12,'neon_amber',name='LampGlow',nc=1,light=[24,1.1])
        with b.at(-13.4,0,5,'R'): b.box(-2.6,2.6,0,1.4,-1.9,0,'oakw','WaitBench',hx='#8a6742'); b.seat(-2.4,2.4,1.4,1.7,-1.9,-.1,'navy')
        # outside: barrels, crates, a bench with a rope, buoys on the wall
        with b.at(-12.2,0,-2): barrel(b,0,0,0,10,False,.85); [b.rod((q*.3,1.8,.1*q),(q*.8,8.0,.4*q),.13,('coral','teal','mustard')[q+1],'BarrelRod',**N) for q in(-1,0,1)]
        with b.at(-9.0,0,-1.8): crate_(b,1.9)
        [b.ball(6.0+1.5*i,8.9-.1*(i%2),-.7,1.0,('red','orange','yellow','aqua')[i%4],name='WallBuoy',**N) for i in range(5)]; [b.rod((6.0+1.5*i,10.4,-.5),(6.0+1.5*i,9.3,-.7),.07,'rope','BuoyRope',**N) for i in range(5)]
        flowerbox(b,-8,2.5,-.1,7,random.Random(2))
def market(b):
    """an open fish market under a striped roof: fish on ice, a scale, a soup pot. Front to -Z, 28 wide, 18 deep"""
    w,d=28,18; r=random.Random(9)
    with b.group('FishStand'):
        b.spot(-3,3,0,.2,-4,-1,'FishMarket')                                  # the fishing job looks for this name
        for x in(-w/2+.7,-4.6,4.6,w/2-.7):
            for z in(.8,d-.8): b.box(x-.4,x+.4,0,10.4 if z<5 else 11.6,z-.4,z+.4,'whiteboard','MarketPost',nc=1)
        for k in range(14): b.slope(-w/2-1+2.143*k,-w/2-1+2.143*(k+1),-2.6,9.6,d+1,12.0,.22,('coral','whiteboard')[k%2],'MarketRoof',nc=1,mat='Fabric')
        [b.tri((-w/2-1+2.143*k,9.6,-2.6),(-w/2-1+2.143*(k+1),9.6,-2.6),(-w/2-1+2.143*(k+.5),8.5,-2.7),('coral','whiteboard')[k%2],.06,'RoofPoint',**N) for k in range(14)]
        b.box(-w/2+.4,w/2-.4,0,9,d-.7,d-.4,'oakw','MarketBack',hx='#8a6742'); [b.box(s*(w/2-.55)-.15,s*(w/2-.55)+.15,0,4.6,6,d-.4,'oakw','MarketSide',hx='#8a6742') for s in(-1,1)]
        b.sign(0,11.9,-2.4,15,2.2,'FISH MARKET',st='navy',color='#ffffff',d=.24); [b.rod((x,10.9,-2.4),(x,11.9,-1.0),.12,'dark','SignRod',**N) for x in(-6,6)]
        # tables with ice
        F=(('paint_silver','sky','SILVER FISH'),('petal_pink','coral','PINK FISH'),('lightgrey','navyp','BLUE FISH'),('orange','red','SHRIMPS'))
        for i,(c1,c2,t) in enumerate(F):
            x=-10.2+6.8*i; b.box(x-3.1,x+3.1,0,2.7,.8,5.0,'whiteboard','FishTable'); [b.box(x-3.0+1.24*k,x-1.9+1.24*k,.3,2.5,.7,.8,('teal','whiteboard')[k%2],'TablePanel',**N) for k in range(5)]; b.slope(x-3.1,x+3.1,.7,2.8,5.0,4.0,.5,'ice','IceBed')
            for k in range(10):
                xx=x-2.5+1.24*(k%5)+.2*(k//5); zz=1.7+(k//5)*1.9; yy=3.25+(zz-.7)*.28
                b.oval(xx,yy,zz,.62,.46,1.7,c1 if (k+i)%3 else c2,'Fish',R=turn3(-15,r.uniform(-16,16),0),**(dict(use='take',ua=dict(Item='Shrimps' if i==3 else 'Fresh fish'),nc=1) if k==2 else dict(noq=1)))
            b.sign(x,5.4,4.7,4.6,.9,t,st='charwood',color='#fff3dc',d=.12); b.rod((x,4.0,4.8),(x,5.0,4.8),.1,'steel','SignRod',**N); [b.ball(x-2.6+.7*q,3.2,.95,.36,'leaf',name='Lemon',hx='#ffe04d' if q%2 else '#7fb050',**N) for q in range(8)]
        # behind: a counter with the scale and the soup
        with b.group('Counter'),b.at(0,0,d-5.4):
            b.box(-7,7,0,3.2,-.9,.9,'oakw','ShopCounter',hx='#8a6742'); b.box(-7.3,7.3,3.2,3.45,-1.2,1.1,'marble','CounterTop'); till(b,'Grilled fish|Fish soup|Shrimps|Lemonade','Hot from the pan'); b.cyl(4.2,4.2,0,1.9,1.5,'steel',name='SoupPot',**N); b.cyl(4.2,4.98,0,1.7,.06,'orange',name='Soup',**N)
            b.box(-5.4,-3.4,3.45,4.0,-.6,.6,'zinc','Scale',**N); b.cyl(-4.4,5.3,.2,1.7,.3,'whiteboard','z','ScaleFace',**N); b.rod((-4.4,5.3,.0),(-4.0,5.8,.0),.08,'red','ScaleHand',**N); b.box(-5.6,-3.2,4.0,4.15,-.8,.8,'steel','ScalePlate',**N); b.box(-4.5,-4.3,4.1,4.6,.1,.3,'zinc','Scale',**N)
        npc(b,-2.4,d-3.6,'F','Nadia','Fish seller',['Fresh this morning, still winking at you!','Fishing over there? Good luck, they are clever today.','Try the soup, the gulls are jealous.'],'#cf6a5d','#fafafa')
        with b.group('CrabCage'),b.at(11.4,0,9): b.box(-1.6,1.6,0,.2,-1.2,1.2,'oakw','Cage',**N); [b.box(-1.6+.8*i-.06,-1.6+.8*i+.06,.2,1.8,-1.2,1.2,'oakw','Cage',**N) for i in range(5)]; b.box(-1.7,1.7,1.8,1.95,-1.3,1.3,'oakw','Cage',nc=1); b.oval(-.4,.5,-.2,1.0,.5,.8,'red','Crab',noq=1); [b.ball(-.4+.24*s,.85,-.55,.16,'black',name='Crab',**N) for s in(-1,1)]
        for x,z,s in((-11.6,9,2.2),(-11.4,11.6,2.6)):
            with b.at(x,0,z): crate_(b,s)
        with b.at(-11.6,2.2,9): crate_(b,1.8)
        for x in(-9,0,9): b.rod((x,10.4,6),(x,8.9,6),.08,'dark','LampRope',**N); b.cyl(x,8.6,6,1.9,.7,'zinc_dark',name='LampShade',**N); b.cyl(x,8.25,6,1.3,.12,'neon_amber',name='LampGlow',tag='DreamNight',nc=1,light=[26,1.1])
def sunset_deck(b):
    """the round deck at the south end: a fire bowl, cushions, loungers, lights all around"""
    x,z,R=SUN; q0=math.degrees(math.asin(11/R))
    with b.group('SunsetDeck'),b.at(x,0,z):
        b.cyl(0,G-.53,0,2*R,1.,'deck',name='RoundDeck'); b.cyl(0,G-.01,0,2*R-9,.03,'deck',name='DeckRing',hx=tint(STY['deck']['hex'],.86),**N); b.cyl(0,G+.004,0,2*R-10,.03,'deck',name='DeckRing',**N)
        for i in range(12): a=2*math.pi*(i+.5)/12; b.cyl((R-2)*math.cos(a),-6.6,(R-2)*math.sin(a),1.3,12,'trunk',name='PierPost',nc=1)
        L=[math.radians(-90+q0+3+(360-2*q0-6)*i/18) for i in range(19)]; r_=R-.8
        with b.group('RopeRail'):
            for i,a in enumerate(L):
                u,v=r_*math.cos(a),r_*math.sin(a); b.box(u-.3,u+.3,G,G+3.5,v-.3,v+.3,'oakw','RopePost',hx='#8a6742',nc=1); b.box(u-.4,u+.4,G+3.5,G+3.7,v-.4,v+.4,'oakw','RopePostCap',hx='#6e5133',**N); b.cyl(u,G+2.75,v,.72,.3,'rope',name='RopeRing',**N)
                if i<18:
                    c=L[i+1]; p=(r_*math.cos(c),r_*math.sin(c)); m=((u+p[0])/2,(v+p[1])/2)
                    for y in(2.75,1.4): b.rod((u,G+y,v),(m[0],G+y-.4,m[1]),.17,'rope','Rope',**N); b.rod((m[0],G+y-.4,m[1]),(p[0],G+y,p[1]),.17,'rope','Rope',**N)
                    b.beam((u,G+1.75,v),(p[0],G+1.75,p[1]),.2,3.5,'white','FenceBlock',tr=1,noq=1)
        # lamps around the edge with a string of lights
        Q=[L[i] for i in(0,4,7,11,14,18)]; T=[]
        for a in Q:
            u,v=(r_-1.2)*math.cos(a),(r_-1.2)*math.sin(a)
            with b.at(u,G,v,turn=math.degrees(math.atan2(math.cos(a),math.sin(a)))): lantern(b,9.6)
            T.append((u,G+9.4,v))
        [bulbs_(b,p,q,9,1.6) for p,q in zip(T,T[1:])]
        # the fire bowl
        b.cyl(0,.35,0,6.4,.7,'stone_dark',name='FireStone'); b.cyl(0,1.2,0,4.6,1.2,'dark',name='FireBowl'); b.cyl(0,1.82,0,4.2,.08,'char',name='Coal',**N); [b.rod((1.2*math.cos(a),1.9,1.2*math.sin(a)),(-.3*math.cos(a),2.9,-.3*math.sin(a)),.4,'trunk','FireLog',nc=1) for a in(0,1.26,2.5,3.8,5.0)]; b.box(-.9,.9,1.9,4.1,-.9,.9,'neon_amber','Flame',nc=1,tr=.6,use='fire',light=[36,1.4])
        for i in range(8):
            a=math.radians(22.5+45*i)
            with b.at(7.4*math.cos(a),G,7.4*math.sin(a),turn=math.degrees(math.atan2(math.cos(a),math.sin(a)))): c=('coral','aqua','mustard','petal_pink','teal','cream','orange','sage')[i]; b.cyl(0,.6,0,2.7,1.1,c,name='FloorCushion',seat=1,nc=1); b.oval(0,1.5,1.0,2.6,1.7,.7,c,'CushionBack',noq=1)
        for a,t in((35,'The sea'),(145,'The city')): u,v=(R-3.2)*math.cos(math.radians(a)),(R-3.2)*math.sin(math.radians(a)); P(b,u,v,'F',lambda k,t=t:telescope(k,t),y=G) if t=='The sea' else P(b,u,v,'B',lambda k,t=t:telescope(k,t),y=G)
        from furniture import lounger
        for u,c in((-9,'coral'),(-3,'cream'),(3,'aqua'),(9,'mustard')): P(b,u,16.6,'B',lounger,c,y=G)
        b.sign(0,0,0,.1,.1,'',st='deck',d=.01) if False else None
    npc(b,x-8,z+9,'F','Suri','Storyteller',['Sit down, the best stories need a fire.','Watch the planes: they wave with their wings!','At sunset the whole sea turns gold.'],'#d98a3d','#4a3a5c',y=G)
def landing(b):
    """a small landing on the water with two rowing boats"""
    z=240
    with b.group('BoatLanding'):
        b.box(C+4.4,C+26,PON-1.4,PON,z-5,z+5,'deck','Pontoon'); [b.cyl(x,-6.4,zz,1.0,10.4,'trunk',name='Mooring',nc=1) for x in(C+8,C+25) for zz in(z-5.4,z+5.4)]; [b.cyl(x,-1.2,zz,1.12,.2,'whiteboard',name='MooringRing',**N) for x in(C+8,C+25) for zz in(z-5.4,z+5.4)]
        for i in range(3): b.box(C+1.5*i,C+1.5*(i+1)+.1,-1.6-.62*(i+1),G-.62*(i+1)+.0,z-3.4,z+3.4,'deck','LandingStep')
        for s in(-1,1): b.rod((C,3.2,z+s*3.6),(C+4.6,1.2,z+s*3.6),.2,'rope','RopeHand',**N); b.box(C+4.3,C+4.8,PON,1.4,z+s*3.6-.25,z+s*3.6+.25,'oakw','RopePost',hx='#8a6742',nc=1)
        b.cyl(C+23,PON+.6,z,.9,1.2,'dark',name='Bollard',nc=1)
    with b.group('Boats'):
        for zz,c in((z-9,'coral'),(z+9,'aqua')):
            with b.at(C+16,SEAY,zz,'R'): canoe(b,c,'Rowing Boat')
SEAY=-4
def boardwalk(b):
    b.start=(898,12)
    with b.group('Ground'): b.box(886,906,-1,G,-60,310,'paving','TestGround')
    with b.group('Deck'):
        planks(b,A,C,N0,S0,seed=3); b.box(A-.1,A+.7,G,G+.16,N0,S0-2,'oakw','EdgeBoard',hx='#6e5133',**N); b.box(C-.7,C+.1,G,G+.16,N0,S0-2,'oakw','EdgeBoard',hx='#6e5133',**N)
        [b.box(x-.45,x+.45,-2.3,-1.1,N0,S0,'trunk','LongBeam',nc=1) for x in(A+1.4,C-1.4)]
        for i in range(24):
            z=N0+8+16*i; [b.cyl(x,-6.4,z,1.2,10.6,'trunk',name='PierPost',nc=1) for x in(A+1.4,C-1.4)]; b.box(A+.4,C-.4,-3.0,-2.3,z-.4,z+.4,'trunk','CrossBeam',nc=1); b.cyl(C-1.4,-3.7,z,1.34,1.1,'leaf',name='SeaWeed',hx='#4e6a45',**N)
        for i,(z0,z1) in enumerate(BRIDGE):                                   # three ways over from the promenade
            planks(b,906,A,z0,z1,'x',7,20+i); [b.cyl(x,-4.4,z,1.0,6.6,'trunk',name='PierPost',nc=1) for x in(920,938) for z in(z0+1.4,z1-1.4)]
            for z in(z0+.4,z1-.4): rope(b,'x',z,907,A-.6,7.4)
    with b.group('SeaRail'):
        for u,v in((N0+2,234.6),(245.4,S0-4.6)): rope(b,'z',C-.5,u,v)
    with b.group('LandRail'):
        for u,v in((N0+2,-46),(-30,4),(20,36),(72,86),(120,174),(190,194),(216,282)): rope(b,'z',A+.5,u,v,8,False)
    with b.group('Platforms'):
        planks(b,922,A,37,71,'z',8.5,31); planks(b,926,A,87,119,'z',8,32); planks(b,936,A,195,215,'z',10,33)
        [b.cyl(x,-4.4,z,1.0,6.6,'trunk',name='PierPost',nc=1) for x,Z in((924,(38.4,54,69.6)),(936,(38.4,54,69.6)),(928,(88.4,103,117.6)),(940,(88.4,103,117.6)),(938,(196.4,213.6))) for z in Z]
    with b.group('Gate'),b.at(963,G,-37):                                     # the arch at the start, to be read from both sides
        for s in(-1,1): b.box(s*11.4-.6,s*11.4+.6,0,12.6,-.6,.6,'oakw','GatePost',hx='#7b5a38'); b.box(s*11.4-.9,s*11.4+.9,0,1.2,-.9,.9,'stone_dark','GateFoot',nc=1); b.box(s*11.4-.8,s*11.4+.8,12.6,13.1,-.8,.8,'dark','GateCap',**N); b.beam((s*11,8.4,0),(s*8.2,11.2,0),.5,.5,'oakw','GateBrace',up=(0,0,1),hx='#7b5a38',**N); [b.cyl(s*11.4,y,0,1.75,.3,'rope',name='GateRope',**N) for y in(3,3.34,3.68)]
        b.box(-12.4,12.4,11.0,14.2,-.35,.35,'navy','GateBoard',nc=1); [b.box(-12.6,12.6,y-.14,y+.14,-.45,.45,'whiteboard','GateEdge',**N) for y in(11.0,14.2)]
        b.sign(0,12.6,-.37,22,2.1,'DREAM BAY BOARDWALK',st='navy',color='#ffe7a8',d=.06)
        with b.at(0,0,0,'B'): b.sign(0,12.6,-.37,22,2.1,'DREAM BAY BOARDWALK',st='navy',color='#ffe7a8',d=.06)
        with b.at(9.4,14.3,0): b.box(-.1,.1,0,1.0,-.1,.1,'dark','GatePole',**N)
    with b.group('Lamps'):                                                    # lanterns on the sea side with a string of lights. None under the zip line
        Z=[-30+30*i for i in range(12) if not 230<-30+30*i<250]
        for z in Z: P(b,C-1.5,z,'L',lantern,y=G)
        for p,q in zip(Z,Z[1:]):
            if q-p<40: bulbs_(b,(C-1.5,G+10.2,p),(C-1.5,G+10.2,q),12,1.7)
    with b.group('Seats'):
        for z in(-22,24,84,110,166,256): P(b,A+2.6,z,'R',parkbench,y=G)
        for z,c in((131,'aqua'),(145,'coral'),(159,'mustard'),(226,'petal_pink')): P(b,A+4.2,z,'R',swingbench,c,y=G)
        for z in(-14,78,172,268): P(b,A+1.8,z,'R',bin,y=G)
        for z in(-6,99,214): P(b,C-1.6,z+4,'R',lifebuoy,y=G)
    P(b,948,54,'R',baitshop,y=0); P(b,948,103,'R',market,y=G); P(b,944.6,205,'R',hut,13,8,'TIDE POOL','Lemonade|Iced tea|Pretzel|Fries','Juice and snacks','aqua',('Marlo','Snack seller',['Pretzels with real sea wind!','Careful, the gulls can read the menu.'],'#59c3cf'),y=G)
    with b.group('FishingPlaces'):
        for i,z in enumerate((14,36,50,64,126,138,196,212)): P(b,C-.7,z,'R',fishing,i+1,y=G)
    npc(b,C-4,57,'R','Grandpa Tide','Fisher',['Shhh ... the big one lives right here.','Sixty years I fish. Caught him twice. Let him go twice.'],'#4b6f8f','#5b4a36',y=G); npc(b,C-4.4,131,'R','Pia','Fisher',['I named the fish Kevin. He never bites.','Number 5 is the lucky place!'],'#f0b04a','#3d5f8f',y=G)
    walker_(b)
    with b.group('PhotoFrame'),b.at(C-3.6,G,272,'L'):                          # a big frame: you stand in it with the sea behind you
        for s in(-1,1): b.box(s*4.6-.35,s*4.6+.35,0,9.4,-.35,.35,'gold','FramePost',nc=1)
        b.box(-4.95,4.95,8.7,9.4,-.35,.35,'gold','FrameTop',nc=1); b.box(-4.95,4.95,0,.9,-.35,.35,'gold','FrameFoot',nc=1); b.sign(0,10.1,0,9,1.2,'GREETINGS FROM DREAM BAY',st='navy',color='#ffffff',d=.2); b.box(-.4,.4,0,.08,1.0,1.8,'gold','PhotoSpot',nc=1,use='photo')
    P(b,957,-26,'F',signpost,(('THE PIER',90),('BAIT SHOP',-90),('SUNSET DECK',-90)),y=G); P(b,C-2,-10,'R',telescope,'The lighthouse',y=G)
    with b.at(A+1.6,G,122,'R'): noticeboard(b,6,3.4)
    with b.group('Barrels'):
        for x,z in((954,33),(954.2,75.4),(954,121),(954,192),(954,250),(954,-42)):
            with b.at(x,G,z): b.cyl(0,.8,0,2.2,1.6,'oakw',name='FlowerBarrel',nc=1); [b.cyl(0,y,0,2.3,.16,'dark',name='BarrelRing',**N) for y in(.35,1.25)]; b.cyl(0,1.62,0,1.9,.1,'soil',name='BarrelSoil',**N); r=random.Random(int(z)); [b.oval(.6*math.cos(q*.9),1.95+.2*(q%3),.6*math.sin(q*.9),.7,.6,.7,'petal_red','BarrelFlower',hx=r.choice(('#d9534a','#f0c24a','#e88aa8','#fff1ec','#8a6fc0')),noq=1) for q in range(8)]
    with b.group('Ropes'): [(b.cyl(C-1.7,G+.18+.3*k,z,2.0-.3*k,.3,'rope',name='RopeCoil',**N)) for z in(-20,88,178) for k in range(3)]
    sunset_deck(b); landing(b)
    with b.group('Palms'):
        from bits import wh
        for i,(x,z,h) in enumerate(((944,-20,17),(946,28,15),(930,78,18),(940,132,16),(944,150,19),(928,168,15),(942,224,17),(946,258,15),(938,276,18))): P(b,x,z,'F',palm2,h,1,y=float(wh(x,z))-.4)
def walker_(b):
    from streets import walker
    for pts,n,l,s in(([(960,-24),(960,270)],'Theo',['I walk here every evening.','Count the lamps with me!'],'#6aa27f'),([(966,262),(966,-20)],'Noor',['The planks sing when you run.','I am looking for the best sunset.'],'#c47fa8')): walker(b,pts,n,l,s)
