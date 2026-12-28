"""Dream Peak. At the foot of the big mountain: a village in the snow with a log lodge, small log houses, an outdoor ice rink with a skate hut, a cable-car station, a snow house, a giant fir with lights and
snow scooters to drive. On the top, 576 studs high: a cafe over the clouds, a view deck, and the start of the sledge run (1,184 studs long, world.py RUNS) back down to the village."""
from bits import *
from beasts import puppy
from bayprops import telescope,rail2
from vehicles import carseat,chassis,wheelhand,car
from grand import chandelier
import trip
Y=20; PAD=(-2760,-2420,-2010,-1790,Y); YT=576; TPAD=(-2888,-2776,-2816,-2720,YT)
LOG=dict(sto='walnut_floor',sti='oak',fr='charwood')
def heap(b,r,x,z,w=5,h=1.6,d=4): b.oval(x,-.25,z,w,h*2,d,'snow','SnowHeap',R=turn3(0,r.uniform(0,90),0),noq=1)
def cap(b,x0,x1,z0,z1,y,h,over=1.6,t=.7,k=.55):
    """snow on a roof made by b.gable with the same numbers, and icicles along the front"""
    m=(z0+z1)/2; g=h/(m-z0)
    with b.group('RoofSnow'):
        for q in(-1,1): e=m+q*(m-z0+over-.5); b.slope(x0-over+.4,x1+over-.4,e,y-(over-.5)*g+t*.55+k*.9+t*.3,m,y+h+t*.55+k*.9+t*.3,k,'snow','RoofSnow',nc=1)
        b.cyl((x0+x1)/2,y+h+t*.86+k*1.1,m,1.5,x1-x0+2*over-.6,'snow','x','RoofSnow',nc=1)
        n=max(4,int((x1-x0)/4)); [b.rod((x0+(x1-x0)*(i+.5)/n,y-over*g+.05,z0-over-.1),(x0+(x1-x0)*(i+.5)/n,y-over*g-.6-.5*((i*7)%5)/2,z0-over-.1),.2,'ice','Icicle',**N) for i in range(n)]
def logs(b,x,z,h,sx,sz,n=None):
    """the ends of the round logs where two walls of a log house meet"""
    n=n or round(h/1.5)
    for i in range(n): y=.75+(h-.9)*i/(n-1); (b.cyl(x-sx*.6,y,z,1.05,3,'trunk','x','LogEnd',nc=1) if i%2 else b.cyl(x,y,z-sz*.6,1.05,3,'trunk','z','LogEnd',nc=1))
def skirack(b,n=5):
    """skis against a wooden rack"""
    with b.group('SkiRack'):
        [b.box(s*(n*.75+.4)-.15,s*(n*.75+.4)+.15,0,4.6,-.2,.2,'oakw','RackPost') for s in(-1,1)]; b.box(-n*.75-.5,n*.75+.5,4.0,4.3,-.2,.2,'oakw','RackBar',nc=1); b.box(-n*.75-.5,n*.75+.5,.2,.5,-.7,.4,'oakw','RackFoot',nc=1)
        for i in range(n):
            x=-n*.75+.75+1.5*i; c=('red','aqua','petal_yellow','lime','coral','navyp')[i%6]
            for q in(-.24,.24): b.beam((x+q,.3,-.75),(x+q,6.6,.05),.36,.09,c,'Ski',**N); b.beam((x+q,6.55,.04),(x+q,7.0,-.3),.34,.09,c,'Ski',**N)
            b.rod((x+.52,.4,-.6),(x+.52,4.8,-.1),.09,'dark','SkiPole',**N)
def snowman(b,c='red',s=1.):
    """three balls of snow, a carrot, a scarf, a hat"""
    with b.group('Snowman'):
        b.oval(0,1.35*s,0,3.4*s,2.9*s,3.4*s,'snow','SnowBall',nc=0); b.oval(0,3.4*s,0,2.5*s,2.2*s,2.5*s,'snow','SnowBall'); b.oval(0,5.0*s,0,1.8*s,1.7*s,1.8*s,'snow','SnowBall'); b.rod((0,5.0*s,-.8*s),(0,4.92*s,-1.75*s),.26*s,'orange','Carrot',nc=1)
        [b.ball(q*.32*s,5.35*s,-.8*s,.2*s,'black',name='Coal',**N) for q in(-1,1)]; [b.ball(.13*q*s,4.55*s-.05*abs(q)*-1*s,-.84*s,.12*s,'black',name='Coal',**N) for q in(-2,-1,0,1,2)]; [b.ball(0,(3.9-.55*i)*s,(-1.12-.05*(i==1))*s,.24*s,'black',name='Coal',**N) for i in range(3)]
        b.cyl(0,4.3*s,0,2.0*s,.4*s,c,name='ScarfRing',nc=1,mat='Fabric'); b.box(.35*s,.85*s,2.7*s,4.2*s,-1.35*s,-1.15*s,c,'ScarfEnd',nc=1,mat='Fabric'); [b.rod((q*1.1*s,3.7*s,0),(q*2.6*s,4.6*s,-.2*s),.14*s,'trunk','Stick',nc=1) for q in(-1,1)]; [b.rod((q*2.2*s,4.36*s,-.15*s),(q*2.6*s,4.2*s,-.5*s),.1*s,'trunk','Stick',**N) for q in(-1,1)]
        b.cyl(0,5.75*s,0,2.1*s,.14*s,'dark',name='HatRim',nc=1); b.cyl(0,6.4*s,0,1.4*s,1.3*s,'dark',name='Hat',nc=1); b.cyl(0,5.98*s,0,1.46*s,.3*s,c,name='HatBand',nc=1)
def scooter(b,paint='paint_red',name='Snow Scooter'):
    """a snow scooter: two skis in front, a wide rubber belt behind, a long seat for two, a handle bar and a small screen"""
    with b.group('Car'):
        chassis(b,3.6,9.4,.9,2.5,name,62,6.4)
        for s in(-1,1):
            b.box(s*1.55-.34,s*1.55+.34,.10,.24,-5.2,-1.6,'dark','Ski',nc=1); b.slope(s*1.55-.34,s*1.55+.34,-6.1,.85,-5.15,.17,.14,'dark','Ski',nc=1); b.rod((s*1.55,.8,-6.05),(s*1.55,.9,-5.0),.12,'steel','SkiLoop',**N); [b.rod((s*1.55,.22,z),(s*.75,1.7,-3.2+.4*(z+3.4)),.18,'steel','SkiArm',**N) for z in(-4.2,-2.6)]; b.rod((s*1.5,.5,-3.4),(s*.9,2.2,-3.0),.36,'yellow','Spring',**N)
            b.quad((s*.35,2.5,-5.0),(s*1.35,2.0,-3.6),(s*1.5,1.0,-.6),(s*1.0,1.0,-4.6),paint,.1,'BodyLow'); b.quad((s*.35,2.5,-5.0),(s*1.35,2.0,-3.6),(s*1.15,3.6,-1.5),(s*.35,3.4,-2.6),paint,.1,'BodyMid'); b.quad((s*1.35,2.0,-3.6),(s*1.5,1.0,-.6),(s*1.2,2.6,-.4),(s*1.15,3.6,-1.5),paint,.1,'BodyMid'); b.tri((s*1.36,1.95,-3.5),(s*1.5,1.1,-.9),(s*1.26,2.5,-.9),'whiteboard',.12,'BodyStripe'); b.box(s*1.0,s*1.55,.9,1.1,-1.0,3.4,'dark','FootBoard',nc=1); b.quad((s*1.0,1.1,-.5),(s*.98,1.1,4.6),(s*.7,2.4,4.4),(s*.75,2.5,-.3),paint,.1,'BodySide')
        b.quad((-.35,2.5,-5.0),(.35,2.5,-5.0),(.35,3.4,-2.6),(-.35,3.4,-2.6),paint,.1,'Bonnet'); b.quad((-.35,2.45,-5.02),(.35,2.45,-5.02),(1.0,1.0,-4.6),(-1.0,1.0,-4.6),'dark',.1,'Grille'); [b.box(q*.42-.26,q*.42+.26,2.02,2.36,-5.0,-4.86,'neon_white','HeadLight',nc=1) for q in(-1,1)]
        b.quad((-1.0,3.6,-1.7),(1.0,3.6,-1.7),(.75,4.9,-1.0),(-.75,4.9,-1.0),'carglass',.08,'WindScreen')
        b.box(-.95,.95,.12,1.0,-.2,4.6,'tyre','Belt',nc=1); [b.cyl(0,.56,z,.9,1.9,'tyre','x','Belt',nc=1) for z in(-.2,4.6)]; [b.box(-.98,.98,.04,.14,z,z+.16,'tyre','BeltRib',**N) for z in(.2,.9,1.6,2.3,3.0,3.7)]; [b.cyl(q*1.0,.6,z,.6,.1,'paint_silver','x','BeltWheel',**N) for q in(-1,1) for z in(.3,1.7,3.1,4.4)]
        b.box(-.7,.7,2.4,2.95,-.3,3.9,'leather_dark','SeatCushion',nc=1); b.cyl(0,2.68,-.3,.55,1.4,'leather_dark','x','SeatFront',**N); b.slope(-.65,.65,3.3,2.9,4.2,4.3,.35,'leather_dark','SeatBack',nc=1); b.box(-.7,.7,1.4,2.4,-.2,4.4,'dark','SeatBase',nc=1); b.box(-.65,.65,2.86,3.02,-.2,1.3,'dark','DriverSeat',seat='drive',nc=1,tr=1); b.box(-.65,.65,2.86,3.02,1.7,3.1,'dark','Seat',seat=1,nc=1,tr=1)
        b.rod((0,3.0,-1.9),(0,4.1,-1.05),.24,'dark','SteerPost',nc=1); b.rod((-1.25,4.15,-.85),(1.25,4.15,-.85),.16,'steel','HandleBar',nc=1); [b.rod((q*.8,4.15,-.85),(q*1.3,4.12,-.7),.26,'rubber','HandGrip',nc=1) for q in(-1,1)]; b.cyl(0,4.2,-1.0,.5,.16,'dark','z','SteeringWheel',nc=1); b.cyl(0,4.2,-.92,.4,.05,'neon_white','z','Gauge',**N)
        b.box(-.7,.7,1.9,2.3,4.45,4.62,'neon_red','TailLight',nc=1); b.box(-1.0,1.0,1.0,1.3,4.6,5.3,'dark','Bumper',nc=1); b.rod((.95,1.2,-3.0),(1.35,1.0,-1.6),.24,'steel','Exhaust',**N)
        for k,x,z in(('FL',-1.4,-3.2),('FR',1.4,-3.2),('RL',-.8,3.2),('RR',.8,3.2)): b.cyl(x,.9,z,1.8,.4,'tyre','x','Wheel_'+k,nc=1,tr=1)
def igloo(b):
    """a round house of snow blocks with a small tunnel. Inside: a fur rug, cushions, a lamp"""
    R=10.6; T=1.0; F=[0,17,34,51,68]
    with b.group('SnowHouse'):
        for k,(p,q) in enumerate(zip(F,F[1:])):
            a0,a1=math.radians(p),math.radians(q); n=(19,18,15,10)[k]; w=2*math.pi*R*math.cos(a0)/n
            for i in range(n):
                a=360*(i+.5*(k%2))/n; v=(a+180)%360-180
                if abs(v)<(26,26,20,0)[k]: continue
                with b.at(0,0,0,turn=a): b.slope(-w/2+.05,w/2-.05,-R*math.cos(a0),R*math.sin(a0)+.1,-R*math.cos(a1),R*math.sin(a1)+.1,T,'snow','SnowBlock',hx=('#f4f9fc','#e9f1f7','#ffffff')[(i+k)%3])
        b.cyl(0,R*math.sin(math.radians(68))+.25,0,8.6,1.0,'snow',name='SnowTop')
        for m,z in enumerate((-15.4,-13.1,-10.8)):                                              # the tunnel, high enough to walk through
            for s in(-1,1): [b.box(s*3.9-.45,s*3.9+.45,1.7*j-.1,1.7*(j+1)-.1,z-1.15,z+1.15,'snow','SnowBlock',hx=('#eef5fa','#ffffff')[(j+m)%2]) for j in(0,1)]
            for i,a in enumerate((15,45,75,105,135,165)): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); b.add([3.9*c,3.3+3.9*s,z],[.9,2.2,2.3],'snow',R=turn3(0,0,a),name='SnowBlock',hx=('#eef5fa','#ffffff')[(i+m)%2])
        [b.oval(s*5.1,.7,-9.6,2.4,2.8,2.4,'snow','SnowHeap',nc=0) for s in(-1,1)]
        b.box(-3.4,3.4,-.12,0,-16.6,-8,'snow','SnowFloor'); b.cyl(0,-.06,0,20.4,.12,'snow',name='SnowFloor'); P(b,0,1,'F',rug,8,7,'cream','sand'); [P(b,x,z,f,floorcushion,c) for x,z,f,c in((-4.4,1,'R','aqua'),(4.4,1,'L','coral'),(0,4.6,'F','mustard'))]; b.cyl(0,.9,1,1.6,1.8,'oakw',name='LowTable'); b.cyl(0,2.2,1,.7,.8,'neon_amber',name='LampGlow',nc=1,light=[18,1.2]); [b.oval(x,.7,z,2.2,1.6,1.7,'fur_white','FurRoll') for x,z in((-5,4.6),(5,4.4))]
def floorcushion(b,c): b.box(-1.3,1.3,0,.7,-1.2,1.2,c,'FloorCushion',mat='Fabric'); b.seat(-1.1,1.1,.68,.8,-1,1,c)
def bigfir(b,h=40):
    """the village fir: very tall, with coloured lamps and a snow star on top"""
    pine(b,h,1.5); r=random.Random(9)
    with b.group('FirLights'):
        for i in range(44): t=i/44; y=h*(.17+.72*t); R=(h*.27*(1-t)**.85+.3)*1.32*.86; a=i*2.39996; b.ball(R*math.cos(a),y-R*.10,R*math.sin(a),.85,('neon_red','neon_amber','neon_blue','neon_green')[i%4],name='FirLamp',tag='DreamNight',**N)
        for i in range(6): a=i*math.pi/3; b.rod((0,h+1.6,0),(1.7*math.cos(a),h+1.6+1.7*math.sin(a),0),.24,'neon_white','SnowStar',**N); [b.rod((1.1*math.cos(a),h+1.6+1.1*math.sin(a),0),(1.1*math.cos(a)+.6*math.cos(a+q),h+1.6+1.1*math.sin(a)+.6*math.sin(a+q),0),.16,'neon_white','SnowStar',**N) for q in(-.9,.9)]
        b.cyl(0,.5,0,13,1.2,'snow',name='SnowRing'); b.cyl(0,.3,0,15,.8,'stone',name='FirRing')
def flagline(b,p,q,n=8):
    """a rope with small flags between two posts"""
    b.rod(p,q,.08,'rope','FlagRope',**N)
    for i in range(n): t=(i+.5)/n; x,y,z=[u+(v-u)*t for u,v in zip(p,q)]; dx,dz=(q[0]-p[0])/n*.33,(q[2]-p[2])/n*.33; b.tri((x-dx,y,z-dz),(x+dx,y,z+dz),(x,y-1.5,z),('red','petal_yellow','aqua','lime')[i%4],.05,'LineFlag',**N)
def skatehut(b):
    """the skate hut: a counter with skates"""
    b.start=(0,-6); w,d=26,14
    with b.group('SkateHut'):
        b.box(-w/2,w/2,-.6,0,-4,d,'deck','HutDeck'); b.box(-w/2,w/2,0,11,d-.8,d,'walnut_floor','HutWall'); [b.box(*sorted((s*w/2,s*(w/2-.8))),0,11,1,d-.8,'walnut_floor','HutWall') for s in(-1,1)]; b.box(-w/2,w/2,0,3.3,1,1.8,'walnut_floor','HutFront'); b.box(-w/2,w/2,3.3,3.55,.4,2.4,'oakw','SkateTop'); b.box(-w/2,w/2,9.6,11,1,1.8,'walnut_floor','HutFront'); [b.box(x-.4,x+.4,3.5,9.6,1,1.8,'charwood','HutPost') for x in(-w/2+.4,-4,4,w/2-.4)]
        b.box(-2.6,2.6,3.55,3.8,.7,1.7,'coral','SkateButton',nc=1,use='skate',ua=dict(What='Outdoor rink',Reach=11)); b.box(-w/2+1,w/2-1,0,8,d-2.4,d-.9,'oakw','SkateShelf')
        for i in range(8):
            for y in(1.4,4.0,6.4): x=-w/2+2.4+3*i; b.box(x-.6,x+.6,y,y+1.0,d-3.1,d-2.4,('whiteboard','aqua','coral')[(i+int(y))%3],'Skate',**N); b.box(x-.5,x-.38,y-.3,y,d-3.4,d-2.2,'steel','Blade',**N)
        with b.at(-8.4,0,.5): b.box(-1.4,1.4,3.55,4.1,.2,1.2,'dark','DrinkMenu',nc=1,use='order',ua=dict(Items='Hot chocolate|Mint tea|Cookie|Muffin',What='Warm drinks')); b.sign(0,5.2,1.0,3.6,1.3,'WARM DRINKS',st='blackboard',color='#ffe9c2',d=.08)
        npc(b,6.4,4,'F','Pippa','Skate helper',['Skates on, then onto the ice!','Bend your knees. And smile, that helps too.'],'#3f8fa8'); b.sign(0,12.6,-1.9,18,2.2,'ICE SKATES',st='aqua',color='#ffffff',d=.2); b.gable(-w/2-.2,w/2+.2,-1,d+.2,11,5,'roof_brown','walnut_floor',1.4); cap(b,-w/2-.2,w/2+.2,-1,d+.2,11,5,1.4); b.downlight(0,6,10.6)
def ground(b):
    b.start=(-2580,-1800); T=Town(b,'SkiBase',PAD,seed=41,pave='stone',walk=7); r=T.r
    T.street('z',-2580,30,-1840,-1790,lines=False); T.yard(-2648,-2512,-1880,-1840); T.snow.append((-2760,-2420,-2010,-1790))
    for q in((-2640,-2524,-1960,-1884),(-2612,-2568,-1972,-1960),(-2524,-2503.5,-1950,-1894),(-2664,-2640,-1930,-1914)): T.square(*q,'cobble','Plaza')
    path(T,[(-2642,-1892),(-2662,-1886),(-2690,-1889),(-2716,-1889)],7,'stone'); path(T,[(-2646,-1868),(-2676,-1858),(-2690,-1846),(-2736,-1845)],6,'stone'); path(T,[(-2514,-1862),(-2490,-1858),(-2456,-1858),(-2440,-1850)],6,'stone'); path(T,[(-2690,-1962),(-2660,-1956),(-2642,-1948)],7,'stone')
    T.keep+=[(-2660,-2500,-1885,-1836)]
    T.build(trees=0,lamps=48,signals=False,zebras=False,lampfn=lampstep,puddles=False)
    with b.group('VillageSquare'):
        P(b,-2582,-1922,'F',bigfir,y=-.1); [P(b,-2582+13*math.cos(a),-1922+13*math.sin(a),f,parkbench,y=-.1) for a,f in((0,'R'),(math.pi/2,'B'),(math.pi,'L'),(-math.pi/2,'F'))]
        P(b,-2626,-1940,'R',snowhut,'HOT DRINKS','Hot chocolate|Coffee|Mint tea|Soup','coral',('Nils','Drinks',['Careful, hot! The snow is right next to you, if you need it.'],'#d9534a'),y=-.1); P(b,-2626,-1906,'R',snowhut,'SWEET SNOW','Pretzel|Pancakes|Cookie|Cinnamon roll','petal_yellow',('Frida','Baker',['Pancakes as big as a snow shoe.'],'#f4c542'),y=-.1); P(b,-2540,-1954,'F',snowhut,'WOOL AND WARM','Scarf|Cap|Teddy bear|Cushion','teal',('Grandma Inga','Knitter',['I knit one scarf a day. This one took two.','Purple goes with everything. So does this scarf.'],'#7d5a9c'),y=-.1)
        P(b,-2538,-1893,'F',snowman,'red',y=-.1); P(b,-2531,-1891,'F',snowman,'aqua',.7,y=-.1); P(b,-2618,-1888,'F',snowman,'petal_yellow',1.1,y=-.1); P(b,-2608,-1948,'F',campfire,6,6.5,y=-.1)
        for x,z in((-2640,-1960),(-2524,-1960),(-2640,-1884),(-2524,-1884)): P(b,x,z,'F',lampstep,10,y=-.1)
        flagline(b,(-2640,9.6,-1960),(-2614,11,-1972.4),7); flagline(b,(-2566,11,-1972.4),(-2524,9.6,-1960),10)
        for x,z,f,n in((-2560,-1900,'B','Luna'),(-2553,-1903,'B','Storm')): P(b,x,z,f,puppy,n,'fur_grey','fur_white','pet','Husky',y=-.1)
        P(b,-2552,-1890,'F',lambda k:(k.box(-3,3,0,3.6,-1.6,3,'oakw','DogHouse'),k.gable(-3.2,3.2,-1.8,3.2,3.6,2,'roof_brown','oakw',.6,.4),k.box(-1.1,1.1,0,2.6,-1.75,-1.6,'dark','DogDoor',nc=1)),y=-.1)
    with b.group('IceRink'):
        x0,x1,z0,z1=-2740,-2668,-1948,-1896; b.box(x0,x1,-.5,.02,z0,z1,'ice','IceFloor',tag='DreamIce'); m=-2704
        for a in((x0-.6,x0,z0-.6,z1+.6),(x1,x1+.6,z0-.6,z1+.6),(x0,x1,z0-.6,z0),(x0,m-5,z1,z1+.6),(m+5,x1,z1,z1+.6)): b.box(a[0],a[1],-.6,3,a[2],a[3],'whiteboard','RinkBoard'); b.box(a[0]-.05,a[1]+.05,3,3.25,a[2]-.05,a[3]+.05,'aqua','RinkTop'); b.box(a[0]-.03,a[1]+.03,.2,.8,a[2]-.03,a[3]+.03,'coral','RinkStripe',nc=1)
        b.cyl(m,.035,(z0+z1)/2,16,.03,'aqua',name='IceRing',nc=1); b.cyl(m,.045,(z0+z1)/2,15.2,.03,'ice',name='IceRing',nc=1); [b.box(x-.2,x+.2,.02,.05,z0,z1,c,'IceLine',nc=1) for x,c in((m-18,'blue'),(m,'red'),(m+18,'blue'))]
        for x in(x0-2,m,x1+2):
            for z in(z0-2.4,z1+2.4):
                if x==m and z>z0: continue
                b.cyl(x,6,z,.5,13,'oakw',name='LampPost'); b.cyl(x,12.8,z,.9,.5,'snow',name='PostSnow',nc=1)
        for p,q in(((x0-2,12.2,z0-2.4),(m,12.2,z0-2.4)),((m,12.2,z0-2.4),(x1+2,12.2,z0-2.4)),((x0-2,12.2,z0-2.4),(x0-2,12.2,z1+2.4)),((x1+2,12.2,z0-2.4),(x1+2,12.2,z1+2.4)),((x0-2,12.2,z1+2.4),(m,12.2,z0-2.4)),((x1+2,12.2,z1+2.4),(m,12.2,z0-2.4))): bulbs_(b,p,q)
        P(b,-2704,-1884,'F',skatehut); [P(b,x,z1+4.6,'F',parkbench,y=-.3) for x in(-2732,-2676)]; P(b,-2690,-1920,'R',snowhelper); P(b,-2722,-1934,'L',snowhelper)
    with b.group('RunEnd'):
        [b.box(-2706+s*11-.4,-2706+s*11+.4,-.6,13,-1996.4,-1995.6,'red','GatePost') for s in(-1,1)]; b.sign(-2706,11.6,-1996.2,21,2.8,'FINISH',st='red',color='#ffffff',d=.3);
        with b.at(-2706,11.6,-1995.8,'B'): b.sign(0,0,0,21,2.8,'PEAK RUN',st='red',color='#ffffff',d=.12)
        [hay(b,-2706+s*(14+.6*k),-.4,-1990+4.6*k,90) for s in(-1,1) for k in range(5)]; [hay(b,-2722+4.6*k,-.4,-1962,0) for k in(0,1,6,7)]; [P(b,-2706+s*21,-1984,'F',flagpole_,c) for s,c in((-1,'aqua'),(1,'petal_yellow'))]; P(b,-2684,-1972,'R',skirack,6,y=-.3); P(b,-2684,-1986,'R',lambda k:[k.group('x') and None or sledge(k,-3.4+3.4*i,c) for i,c in enumerate(('red','aqua','lime'))],y=-.3)
    with b.group('SnowPlay'): P(b,-2470,-1986,'F',igloo,y=-.3); P(b,-2448,-1984,'F',snowman,'lime',1.2,y=-.3); P(b,-2492,-1984,'F',campfire,6,6.5,y=-.3); P(b,-2446,-1968,'L',parkbench,y=-.3)
    with b.group('Cars'):
        for i,(k,p) in enumerate((('suv','paint_blue'),('pickup','paint_white'),('suv','paint_orange'),('hatch','paint_green'))):
            with b.at(-2638+18*i+(56 if i>1 else 0),-.6,-1870,turn=0): car(b,k,p,'cream')
        for i,c in enumerate(('paint_red','paint_yellow','paint_blue','paint_green')):
            with b.at(-2664+8*i-4,-.32,-1984+2*(i%2),turn=8*i-12): scooter(b,c,'Snow Scooter')
    with b.group('People'):
        for x,z,f,n,ro,l,c in((-2598,-1966,'L','Ranger Ola','Mountain guide',['Up with the cable car, down with the sledge. Easy!','The top is 576 studs high. Take a scarf.'],'#d9773f'),(-2652,-1976,'R','Kai','Scooter helper',['The scooters like snow. And straight lines.','Drive around the trees, please. They were here first.'],'#2f6f8f'),(-2700,-1970,'F','Mia','Racer',['I count in snow flakes: one, two, wheee!'],'#e88aa8'),(-2562,-1934,'F','Oskar','Tree keeper',['Forty-four lamps. I counted them twice. It was cold.'],'#5f8a5a')): npc(b,x,z,f,n,ro,l,c,'#2f3f58',y=-.3 if x<-2640 else -.1)
    with b.group('Signs'): P(b,-2562,-1836,'R',signpost,(('Cable car',0),('Ice rink',270),('Lodge',90),('Skyline City',180)),y=-.1); P(b,-2540,-1802,'F',welcome,'DREAM PEAK','snow, sledges and hot chocolate',30,y=-.32); P(b,-2606,-1816,'R',busstop,'PEAK BUS',y=-.1); P(b,-2642,-1974,'F',lambda k:mapboard(k),y=-.1)
    with b.group('SnowHeaps'):
        for i in range(60):
            x,z=r.uniform(-2754,-2426),r.uniform(-2004,-1796)
            if any(q[0]-4<x<q[1]+4 and q[2]-4<z<q[3]+4 for q in T.keep+[(-2745,-2663,-1953,-1866),(-2645,-2500,-1975,-1836),(-2730,-2680,-2010,-1958),(-2602,-2558,-1850,-1790),(-2674,-2632,-1996,-1972),(-2506,-2424,-1962,-1882),(-2754,-2672,-1846,-1806),(-2492,-2424,-1856,-1812),(-2484,-2456,-2006,-1976),(-2622,-2558,-2006,-1970)]): continue
            heap(b,r,x,z,r.uniform(4,9),r.uniform(.8,2.0),r.uniform(4,8))
        for x in(-2650,-2510): [heap(b,r,x,-1876+9*i,6,2.4,7) for i in range(4)]
        [heap(b,r,-2580+s*24.5,-1800-9*i,6,2.,7) for s in(-1,1) for i in range(4)]
    for i in range(70):
        x,z=r.uniform(-2756,-2424),r.uniform(-2008,-1794)
        if any(q[0]-7<x<q[1]+7 and q[2]-7<z<q[3]+7 for q in T.keep+[(-2745,-2663,-1953,-1866),(-2645,-2500,-1975,-1836),(-2734,-2676,-2010,-1954),(-2606,-2554,-1850,-1790),(-2676,-2630,-1998,-1970),(-2508,-2424,-1962,-1882),(-2754,-2672,-1852,-1804),(-2494,-2422,-1866,-1812),(-2504,-2436,-2008,-1962),(-2624,-2556,-2008,-1970)]): continue
        T.plant(('SnowPine1','SnowPine2','SnowPine1','SnowRock1')[i%4],x,z)
    T.places=[('Peak Square','SQUARE',-2560,-1912,(-2640,-2524,-1960,-1884),'#dcd2c0'),('Outdoor Ice Rink','ICE RINK',-2704,-1890,(-2740,-2668,-1948,-1896),'#cfeef8'),('End of the Peak Run','RUN',-2706,-1966,(-2722,-2690,-2004,-1964),'#ffffff'),('Snow House','SNOW HOUSE',-2470,-2006,(-2481,-2459,-1997,-1975),'#e8f2f8')]
    T.save()
def bulbs_(b,p,q,n=8,sag=1.8):
    """a rope with warm bulbs"""
    L=[tuple(u+(v-u)*i/n if k!=1 else u+(v-u)*i/n-sag*4*(i/n)*(1-i/n) for k,(u,v) in enumerate(zip(p,q))) for i in range(n+1)]
    [b.rod(u,v,.07,'dark','BulbRope',**N) for u,v in zip(L,L[1:])]; [b.ball(u[0],u[1]-.3,u[2],.5,'neon_amber',name='Bulb',tag='DreamNight',**N) for u in L[1:-1]]
def snowhut(b,name,items,c,who):
    """a wooden winter hut with a counter and snow on its roof"""
    w,d=12,8
    with b.group('WinterHut'):
        b.box(-w/2,w/2,0,3.2,-d/2,-d/2+.7,'walnut_floor','HutFront'); b.box(-w/2,w/2,3.2,3.45,-d/2-.7,-d/2+1.1,'oakw','HutCounter'); b.box(-w/2,w/2,0,8.8,d/2-.6,d/2,'walnut_floor','HutWall'); [b.box(*sorted((s*w/2,s*(w/2-.6))),0,8.8,-d/2,d/2-.6,'walnut_floor','HutWall') for s in(-1,1)]; b.box(-w/2+.6,w/2-.6,-.02,.12,-d/2+.7,d/2-.6,'deck','HutFloor'); b.box(-w/2+.6,w/2-.6,7.6,8.8,-d/2,-d/2+.6,'walnut_floor','HutFront')
        b.gable(-w/2-.2,w/2+.2,-d/2-.6,d/2+.2,8.8,3.4,'roof_brown','walnut_floor',.9,.5); cap(b,-w/2-.2,w/2+.2,-d/2-.6,d/2+.2,8.8,3.4,.9,.5,.5); b.sign(0,8.2,-d/2-.05,w-1.6,1.4,name,st=c,color='#ffffff' if c!='petal_yellow' else '#5a3f1e',d=.14); [b.slope(-w/2+1.5*i,-w/2+1.5*i+1.5,-d/2-2.2,6.4,-d/2,7.4,.1,(c,'whiteboard')[i%2],'Awning',nc=1,mat='Fabric') for i in range(8)]
        b.box(-3.2,-1,3.45,3.9,-d/2-.4,-d/2+.5,'dark','HutMenu',nc=1,use='order',ua=dict(Items=items,What=name.title(),Reach=10)); [b.cyl(.4+1.1*i,3.95,-d/2+.1,.62,1.,('red','whiteboard','aqua','mustard')[i%4],name='Mug',**N) for i in range(4)]; b.box(-w/2+1,w/2-1,5.0,5.2,d/2-1.6,d/2-.6,'oakw','HutShelf',nc=1); [b.cyl(-4+1.6*i,5.8,d/2-1.1,.9,1.2,('oakw','clay','teal')[i%3],name='Jar',**N) for i in range(6)]; b.cyl(0,6.9,0,1.,.3,'neon',name='LampGlow',nc=1,light=[20,1.])
        npc(b,1.6,.4,'F',*who)
def snowhelper(b):
    """a seal of hard foam to hold on to on the ice"""
    with b.group('IceHelper'): b.oval(0,1.0,0,2.2,1.8,4.2,'aqua','HelperBody',nc=0); b.oval(0,2.0,-1.9,1.5,1.6,1.7,'aqua','HelperHead'); b.ball(0,2.0,-2.75,.4,'dark',name='HelperNose',**N); [b.ball(s*.42,2.4,-2.5,.22,'black',name='HelperEye',**N) for s in(-1,1)]; [b.rod((s*.9,2.2,-.4),(s*.9,3.4,.2),.18,'steel','HelperHandle',nc=1) for s in(-1,1)]; b.rod((-.9,3.4,.2),(.9,3.4,.2),.2,'coral','HelperHandle',nc=1); [b.oval(s*.6,.6,2.2,.9,.3,1.3,'aqua','HelperFin') for s in(-1,1)]
def flagpole_(b,c): b.cyl(0,7,0,.36,15,'whiteboard',name='FlagPole'); b.ball(0,14.6,0,.7,'gold',name='FlagTop',nc=1); b.box(.2,5.6,11,14,-.05,.05,c,'FlagCloth',nc=1,mat='Fabric')
def sledge(b,x=0,c='red'):
    """a wooden sledge"""
    with b.group('Sledge'),b.at(x,0,0):
        for s in(-1,1): b.box(s*.8-.09,s*.8+.09,0,.2,-1.9,2.2,c,'Runner',nc=1); b.rod((s*.8,.1,-1.85),(s*.8,.75,-2.4),.18,c,'Runner',**N); [b.box(s*.8-.08,s*.8+.08,.2,.8,z-.1,z+.1,'oakw','SledgeLeg',**N) for z in(-1.2,.4,1.8)]
        [b.box(-1+.42*i,-.64+.42*i,.8,.92,-2.2,2.2,'oakw','SledgeBoard',nc=1) for i in range(5)]; b.rod((-.8,.75,-2.4),(.8,.75,-2.4),.14,'steel','SledgeBar',**N)
def mapboard(b):
    """a big wooden board with the mountain on it"""
    with b.group('MountainMap'):
        [b.box(s*6.2-.35,s*6.2+.35,0,9.6,-.3,.4,'charwood','BoardPost') for s in(-1,1)]; b.box(-6,6,2.6,8.8,-.1,.3,'sky','BoardBack',nc=1); b.box(-6.4,6.4,8.8,9.3,-.5,.6,'charwood','BoardRoof',nc=1); b.box(-6.2,6.2,9.3,9.6,-.5,.6,'snow','BoardSnow',nc=1); b.sign(0,8.2,-.12,9,.9,'DREAM PEAK',st='red',color='#ffffff',d=.05)
        b.tri((-5.6,2.8,-.14),(2.6,2.8,-.14),(-1.6,7.4,-.14),'rock',.04,'MapHill',**N); b.tri((-.8,2.8,-.17),(5.6,2.8,-.17),(2.8,5.6,-.17),'rock',.04,'MapHill',hx='#9a948c',**N); b.tri((-2.9,6.0,-.2),(-.2,5.9,-.2),(-1.6,7.42,-.2),'snow',.04,'MapSnow',**N)
        L=[(-1.6,7.1),(-.6,6.4),(-2.2,5.8),(-.9,5.1),(-2.6,4.5),(-1.2,3.7),(-2.4,3.1)]; [b.rod((*p,-.24),(*q,-.24),.12,'red','MapLine',**N) for p,q in zip(L,L[1:])]; b.rod((3.6,3.0,-.24),(-1.4,7.1,-.24),.07,'dark','MapLine',**N); b.box(-1.2+2.0,-.4+2.0,4.6,5.1,-.3,-.2,'yellow','MapCabin',**N)
def lodge(b):
    """Dream Peak Lodge: a hall two floors high with an open stone fireplace, a dining room, four bedrooms, a terrace with hot tubs"""
    b.start=(0,-8); w,d=72,44
    with b.group('PeakLodge'):
        b.shell(-w/2,w/2,0,d,[(-28,9,9.8,'win',dict(sill=2.2,div=3)),(-15,9,9.8,'win',dict(sill=2.2,div=3)),(0,9,10.6,'glass'),(15,9,9.8,'win',dict(sill=2.2,div=3)),(28,9,9.8,'win',dict(sill=2.2,div=3))],[(-26,9,9.8,'win',dict(sill=2.2,div=3)),(-12,9,10.2,'glass'),(2,9,9.8,'win',dict(sill=2.2,div=3)),(20,8,9.8,'win',dict(sill=5,div=2))],[(11,8,9.8,'win',dict(sill=2.2,div=2)),(32,8,9.8,'win',dict(sill=2.2,div=2))],[(11,8,9.8,'win',dict(sill=2.2,div=2))],**LOG)
        b.room('Great hall',-w/2+.4,11.7,.4,d-.4,'walnut_floor'); b.room('Dining room',12.3,w/2-.4,.4,24.7,'walnut_floor'); b.room('Ski room',12.3,w/2-.4,25.3,d-.4,'tile_dark'); b.wall('z',12,.5,d-.5,[(9,8,10),(32,6,10)],st='oak'); b.wall('x',25,12.3,w/2-.5,[],st='oak')
        hall=(-28,4,17,33); st=(28.4,34.6,27,39.4)
        b.slab(-w/2+.45,w/2-.45,.45,d-.45,[hall,st],top=14,st='oak'); [b.box(x-.45,x+.45,12.5,13.1,.5,17 if -28<x<4 else d-.5,'charwood','CeilingBeam',nc=1) for x in(-32,-24,-16,-8,0,8,17,25)]
        with b.at(28.6,0,27.2): b.stairs(5.8,14,.85,1,'oakw','L',low=3)
        # the fireplace in the middle: open on two sides, the chimney goes up through the house
        b.box(-18,-6,0,47,23,27,'cobble','ChimneyStack'); P(b,-12,23,'F',fireplace,11,13); P(b,-12,27,'B',fireplace,11,13); b.box(-18.6,-5.4,47,48.2,22.4,27.6,'stone_dark','ChimneyTop'); b.box(-18.4,-5.6,48.2,48.7,22.6,27.4,'snow','ChimneySnow',nc=1)
        P(b,-20,13,'R',sofa,8,'cognac','cream'); P(b,-4,13,'L',sofa,8,'cognac','cream'); P(b,-12,13.4,'F',rug,11,9,'cream','cognac'); P(b,-12,12.6,'R',coffee); P(b,-12,36.6,'F',rug,12,8,'sage','cream'); P(b,-19,36.6,'R',armchair,'sage'); P(b,-5,36.6,'L',armchair,'sage'); P(b,-12,36.6,'F',coffee); P(b,-33,16,'R',books,8,8,'oakw'); P(b,-33.4,24,'R',lambda k:deer(k)); P(b,9.4,14.6,'L',reception,9,'walnut','oakw','WELCOME'); npc(b,10.6,14.6,'L','Heidrun','Lodge keeper',['Shoes off, socks on, hot chocolate in hand. Those are the rules.','Your room? Up the stairs. All of them are free.'],'#7d5a3c'); P(b,-2,d-.6,'F',piano); P(b,-32,41,'F',plant,6); P(b,8,41,'F',plant,6); [b.downlight(x,z,12.4) for x in(-32,8) for z in(8,38)]; [P(b,x,2.4,'F',plant,5) for x in(-7,7)]
        with b.at(-12,0,25): lampring(b,25.4,19,18)
        P(b,24,24.4,'F',cafecounter,16,'Soup|Pasta|Pancakes|Hot chocolate','Cinnamon roll|Cookie|Muffin','walnut','oakw','LODGE KITCHEN',None,('Cook Bjorn','Cook',['The soup is so thick, the spoon stands up.','Seconds? Thirds? I made a very big pot.'],'#fafafa')); [P(b,x,z,'F',ctable,4,'cognac','walnut',3.6,'black',1) for x,z in((17.6,6),(17.6,14),(30,6),(30,14))]; [b.downlight(x,z,12.4) for x in(18,30) for z in(6,16)]
        P(b,20,d-.7,'F',skirack,6); P(b,13.2,34,'R',lambda k:[k.box(-4+2*i-.8,-4+2*i+.8,0,.9,-1.4,0,('red','aqua','mustard','navyp','lime')[i],'SkiBoot',nc=1) for i in range(5)]); P(b,20,26,'B',lambda k:(k.box(-6,6,0,1.6,-2,0,'oakw','BootBench'),[k.seat(x-1.2,x+1.2,1.58,1.68,-1.7,-.3,'oakw') for x in(-4,0,4)],k.box(-6,6,6.2,6.6,-.4,0,'oakw','CoatRail',nc=1),[k.box(-5.4+2.1*i,-4.2+2.1*i,3.2,6.2,-.8,-.1,('red','navyp','teal','mustard','coral','sage')[i],'Coat',nc=1,mat='Fabric') for i in range(6)])); b.downlight(20,34,12.4)
        with b.at(0,14,0):
            b.shell(-w/2,w/2,0,d,wins(-w/2+2,w/2-2,8,4.6,3,9.4,div=2),wins(-w/2+2,w/2-2,7,5,3,9.4,div=2),[(7,4.6,9.4,'win',dict(sill=3)),(25,8,9.4,'win',dict(sill=3,div=2)),(38,4.6,9.4,'win',dict(sill=3))],[(7,4.6,9.4,'win',dict(sill=3)),(25,8,9.4,'win',dict(sill=3,div=2))],**LOG); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14,st='oak')
            b.wall('x',13.6,-w/2+.5,w/2-.5,[(-22,4.2,8.6,'door',dict(st='green')),(-5,4.2,8.6,'door',dict(st='green')),(13,4.2,8.6,'door',dict(st='green')),(22,4.2,8.6,'door',dict(st='green'))],st='oak'); [b.wall('z',x,.5,13.6,st='oak') for x in(-18,0,18)]; b.room('Gallery',-w/2+.4,w/2-.4,13.9,d-.4,'walnut_floor',holes=[hall,st])
            for k,(x0,x1) in enumerate(((-w/2+.4,-18.3),(-17.7,-.3),(.3,17.7),(18.3,w/2-.4))): m=(x0+x1)/2; e=k in(0,2); b.room('Bedroom %d'%(k+1),x0,x1,.4,13.3,'carpet_cream' if k%2 else 'carpet_green'); P(b,x0+.3 if e else x1-.3,7,'R' if e else 'L',bed,6,'cream',('coral','teal','mustard','sage')[k],'oakw'); P(b,x0+.3 if e else x1-.3,2.2,'R' if e else 'L',night,'oakw'); P(b,x1-.3 if e else x0+.3,5,'L' if e else 'R',wardrobe,6,'oakw','oakw'); b.downlight(m,7); P(b,m,6.6,'F',rug,6,8,('coral','teal','mustard','sage')[k],'cream')
            a0,a1,c0,c1=hall; b.rail('x',c0-.15,a0,a1); b.rail('x',c1+.15,a0,a1); b.rail('z',a0-.15,c0,c1); b.rail('z',a1+.15,c0,c1); b.rail('z',st[0]-.15,st[2],st[3]); b.rail('x',st[2]-.1,st[0],st[1])
            P(b,-32,d-3.6,'F',armchair,'cognac'); P(b,-26,d-.7,'F',books,8,8,'oakw'); P(b,8,d-3,'F',P_pool); P(b,20,d-.6,'F',books,8,8,'oakw'); [b.downlight(x,38) for x in(-30,-12,8,22)]
            b.gable(-w/2-.4,w/2+.4,-.4,d+.4,14,19,'roof_brown','walnut_floor',2.4); cap(b,-w/2-.4,w/2+.4,-.4,d+.4,14,19,2.4,.7,.8)
        for x in(-w/2,w/2):
            for z,s in((0,1),(d,-1)): logs(b,x,z,27.4,1 if x<0 else -1,s,18)
        # porch: posts, a balcony with the name
        b.box(-w/2,w/2,-.6,0,-7,0,'deck','PorchFloor'); [b.cyl(x,6.6,-6.2,1.1,13.4,'trunk',name='PorchPost') for x in(-34,-22,-8,8,22,34)]; b.box(-w/2,w/2,13.2,14,-7,-.4,'deck','Balcony'); [P(b,x,-3.0,'F',parkbench) for x in(-28,28)]; b.rail('x',-6.8,-w/2+.3,w/2-.3,3.4,14,'white','oakw'); b.sign(0,16.2,-7.0,34,3.2,'DREAM PEAK LODGE',st='charwood',color='#ffe9c2',d=.2); [P(b,s*7,-.2,'F',lantern) for s in(-1,1)]; [P(b,x,-6.4,'F',lambda k:hanglamp_(k),y=13.2) for x in(-15,0,15)]
        [b.box(-w/2,w/2,14.0,14.25,-7.2,-6.4,'snow','BalconySnow',nc=1)]
    with b.group('LodgeTerrace'):
        b.box(-w/2,w/2,-.6,0,d+.1,d+26,'deck','TerraceDeck'); P(b,-24,d+13,'F',hottub); P(b,20,d+13,'F',hottub); P(b,-3,d+14,'F',firepit); [P(b,-3+8*math.cos(a),d+14+8*math.sin(a),f,armchair,'sage') for a,f in((0,'L'),(math.pi,'R'),(math.pi/2,'F'))]; [P(b,x,d+22,'F',lounger,'cream') for x in(8,30)]; rail2(b,'x',d+25.7,-w/2,w/2,0,3.3,'oakw',8,'oakw'); [rail2(b,'z',s*(w/2-.3),d+.6,d+25.7,0,3.3,'oakw',8,'oakw') for s in(-1,1)]; bulbs_(b,(-w/2+1,12.5,d+.8),(-w/2+1,9,d+25),6); bulbs_(b,(w/2-1,12.5,d+.8),(w/2-1,9,d+25),6); [b.cyl(s*(w/2-1),4.4,d+25,.5,9.6,'oakw',name='BulbPost') for s in(-1,1)]
def P_pool(b): pooltable(b)
def hanglamp_(b): b.rod((0,0,0),(0,-1.6,0),.1,'dark','LampRope',**N); b.cyl(0,-2.3,0,1.3,1.3,'neon_amber',name='LampGlow',nc=1,tag='DreamNight',light=[22,1.]); b.cyl(0,-1.6,0,1.7,.25,'dark',name='LampTop',nc=1); b.cyl(0,-3,0,1.6,.2,'dark',name='LampTop',nc=1)
def lampring(b,y0,y,n=12,R=5.4):
    """a round wooden lamp on ropes"""
    with b.group('RingLamp'):
        for i in range(n): a,c=2*math.pi*i/n,2*math.pi*(i+1)/n; b.beam((R*math.cos(a),y,R*math.sin(a)),(R*math.cos(c),y,R*math.sin(c)),.5,.8,'charwood','LampRing',nc=1)
        for i in range(0,n,2): a=2*math.pi*(i+.5)/n; b.cyl(R*math.cos(a),y+.9,R*math.sin(a),.5,1.,'cream',name='LampCandle',**N); b.ball(R*math.cos(a),y+1.7,R*math.sin(a),.6,'neon_amber',name='LampGlow',**N,**(dict(light=[30,1.1]) if i%6==0 else {}))
        [b.rod((R*math.cos(a),y+.3,R*math.sin(a)),(R*math.cos(a)*.98,y0+2,R*math.sin(a)*.98),.1,'dark','LampRope',**N) for a in(.5,2.07,3.64,5.21)]
def deer(b):
    """a painted wooden deer on the wall, made by a carver"""
    b.box(-2.4,2.4,4.4,9.6,-.16,0,'oakw','WoodPicture',nc=1); b.oval(0,6.4,-.3,1.3,1.9,.4,'brown','DeerFace'); b.oval(0,5.6,-.5,.7,.7,.5,'cognac','DeerNose'); [b.ball(s*.36,6.8,-.5,.2,'black',name='DeerEye',**N) for s in(-1,1)]; [b.oval(s*.95,7.3,-.25,.9,.45,.25,'brown','DeerEar',R=turn3(0,0,s*24)) for s in(-1,1)]; [[b.rod(p,q,.16,'cream','DeerHorn',**N) for p,q in(((s*.3,7.3,-.25),(s*.9,8.6,-.25)),((s*.6,7.9,-.25),(s*1.5,8.2,-.25)),((s*.9,8.6,-.25),(s*.7,9.3,-.25)),((s*.9,8.6,-.25),(s*1.6,9.1,-.25)))] for s in(-1,1)]
def chalet(b,c='coral',num=1):
    """a small log house: one warm room with a bed, a sofa at the fire, a kitchen, a bathroom, and a hot tub on the porch"""
    b.start=(0,-10); w,d=28,24
    with b.group('LogHouse'):
        b.shell(-w/2,w/2,0,d,[(-8,7,9.4,'win',dict(sill=2.4,div=2)),(0,5,9.2,'door',dict(st='green')),(8,7,9.4,'win',dict(sill=2.4,div=2))],[(-7,7,9.4,'win',dict(sill=3,div=2)),(10,3,9.4,'win',dict(sill=6,div=1,gl='frost'))],[(7,5,9.4,'win',dict(sill=3))],[(7,5,9.4,'win',dict(sill=3))],**LOG)
        b.room('Log room',-w/2+.4,w/2-.4,.4,14.7,'walnut_floor'); b.room('Log bedroom',-w/2+.4,4.7,14.7,d-.4,'walnut_floor',rec=False); b.room('Log bathroom',5.3,w/2-.4,15.3,d-.4,'tile_dark'); b.wall('x',15,5.3,w/2-.5,[(8.4,3.6,8.5,'door',dict(st='oakw'))],st='oak'); b.wall('z',5,14.7,d-.5,[],st='oak')
        P(b,-w/2+.5,9,'R',fireplace,8,11); P(b,-5,8.6,'L',sofa,7,'cream',c); P(b,-9,8.6,'F',rug,7,8,c,'cream'); P(b,-7,d-.5,'F',bed,6.2,'cream',c,'oakw'); P(b,-2.4,d-.5,'F',night,'oakw'); P(b,-12,d-.5,'F',lambda k:k.box(-1,1,0,3,-1.8,0,'oakw','Chest')); P(b,w/2-.5,8,'L',kitchen,8,'oakw','stone_dark','oakw'); P(b,4.4,8.4,'F',ctable,2,c,'oakw'); b.downlight(-5,8); b.downlight(7,8); b.downlight(-5,19); b.downlight(9,19)
        P(b,11.6,d-.5,'F',shower,3.4,3.4,True,False); P(b,6.9,d-.5,'F',toilet); P(b,w/2-.5,17.8,'L',vanity,3.6,1,'oakw')
        b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=13,st='oak'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,12.6,11,'roof_brown','walnut_floor',2); cap(b,-w/2-.4,w/2+.4,-.4,d+.4,12.6,11,2.,.7,.7); b.box(-w/2-2.2,-w/2-.05,0,27,6.6,11.4,'cobble','Chimney'); b.box(-w/2-2.5,-w/2+.2,27,27.6,6.3,11.7,'snow','ChimneySnow',nc=1); [logs(b,x,z,12.4,1 if x<0 else -1,s) for x in(-w/2,w/2) for z,s in((0,1),(d,-1))]
        b.box(-w/2,w/2,-.6,0,-9,0,'deck','PorchFloor'); [b.cyl(x,5.4,-1.8+0,.7,10.8,'trunk',name='PorchPost',nc=1) for x in(-13,-3.4,3.4,13)]; b.sign(-2.9,6.6,-.06,1.4,1.4,str(num),st='charwood',color='#ffe9c2',d=.1); P(b,8.4,-4.6,'F',hottub) if num%2 else P(b,8.4,-4.8,'F',firepit); P(b,-8,-1.4,'F',parkbench); P(b,3.6,-.1,'F',lantern,6); P(b,-12.6,-6.4,'F',lambda k:[k.cyl(0,.5+.9*j,-1+1*i+.5*(j%2),.95,2.6,'trunk','x','FireWood',nc=j>0) for j in range(3) for i in range(3-j)])
def ch1(b): chalet(b,'coral',1)
def ch2(b): chalet(b,'teal',2)
def ch3(b): chalet(b,'mustard',3)
def station(b,top=False):
    """a cable-car station: a hall of wood and glass, open at the back, where two cabins come in. Yellow wheels turn the ropes"""
    b.start=(0,-8); w,d=44,30; H=18
    with b.group('CableStation'):
        b.ceil=H-.6; b.ext('x',.45,-w/2,w/2,[(-14,11,14,'win',dict(sill=1.6,div=3)),(0,11,11,'glass'),(14,11,14,'win',dict(sill=1.6,div=3))],-1,sto='walnut_floor',sti='oak',fr='charwood'); [b.ext('z',s*(w/2-.45),.9,d,[(9,9,14,'win',dict(sill=1.6,div=2)),(21,9,14,'win',dict(sill=1.6,div=2))],s,sto='walnut_floor',sti='oak',fr='charwood') for s in(-1,1)]; [b.box(*sorted((s*w/2,s*14)),0,H,d-.9,d,'cobble','StationWall') for s in(-1,1)]; b.box(-14,14,15,H,d-.9,d,'red','StationArch')
        b.room('Cable car hall',-w/2+.9,w/2-.9,.9,d,'tile_dark'); b.slab(-w/2+.9,w/2-.9,.9,d-.9,top=H,st='oak'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,H-.4,8,'roof_dark','walnut_floor',2.6); cap(b,-w/2-.4,w/2+.4,-.4,d+.4,H-.4,8,2.6,.7,.7)
        for s in(-1,1):                                       # the big wheel over each cabin, on two steel beams
            b.cyl(s*7,12.6,9.6,8.4,.5,'yellow',name='RopeWheel',nc=1); b.cyl(s*7,12.6,9.6,7.4,.54,'dark',name='RopeWheelIn',nc=1); b.cyl(s*7,12.6,9.6,1.6,1.4,'yellow',name='RopeWheelHub',nc=1); [b.rod((s*7+3.9*math.cos(a),12.6,9.6+3.9*math.sin(a)),(s*7-3.9*math.cos(a),12.6,9.6-3.9*math.sin(a)),.5,'yellow','RopeWheelArm',**N) for a in(0,1.047,2.094)]; b.box(s*7-.5,s*7+.5,13.4,17.2,9.1,10.1,'red','WheelPost',nc=1); b.box(s*7-.35,s*7+.35,15.4,16.2,4,d-1,'red','RopeBeam',nc=1)
            [b.box(s*7+q*5.6-.12,s*7+q*5.6+.12,0,3.4,12,d-1,'steel','GateRail') if q*s>0 else None for q in(-1,1)]; b.box(s*7-5.2,s*7+5.2,.0,.06,11.2,12,'yellow','StopStripe',nc=1);
            for q in(-1,1): b.box(s*7+q*6.1-.3,s*7+q*6.1+.3,0,.08,12,d-1,'yellow','StopStripe',nc=1)
        ln=('CableCar','CableCar2') if not top else ('CableCar2','CableCar'); stop=lambda n:(2 if top else 1) if n=='CableCar' else (1 if top else 2); go='Ride down' if top else 'Ride up'
        for k,s in enumerate((1,-1)): P(b,s*12.8,10.6,'F',ticket,ln[k],stop(ln[k]),'Cable car',go,('red','teal')[k],14)
        [getoff(b,ln[k],stop(ln[k]),'Dream Peak summit' if top else 'Dream Peak village',s*13,6,0) for k,s in enumerate((1,-1))]
        P(b,-w/2+1,20,'R',noticeboard,7,3.6); P(b,0,13.1,'F',lambda k:mapboard(k)); [P(b,s*18,24,'F',plant,5) for s in(-1,1)]; [P(b,s*17.6,3.4,'B',parkbench) for s in(-1,1)]; npc(b,-4.4,8,'F','Toni' if not top else 'Gustl','Cable-car driver',['Tickets are free today. The view is always free.','Hold on to your hat, and to your ice cream.'] if not top else ['Down with me, or down with the sledge? I would be slower.','Count the roofs down there. I stopped at fifty.'],'#c0392b','#2f3237'); [b.downlight(x,z,H-1.6) for x in(-12,0,12) for z in(6,)]
        b.sign(0,15.4,-.1,30,2.6,'DREAM PEAK SUMMIT' if top else 'CABLE CAR',st='red',color='#ffffff',d=.2); [P(b,s*7,-.3,'F',lantern) for s in(-1,1)]; b.box(-w/2,w/2,-.6,0,-4,0,'stone','StationStep')
def base(b): station(b)
def summit(b): station(b,True)
RUN=[]
def runpath():
    """the way of the sledge from the top to the village: just over the snow (world.py cuts the lane into the mountain)"""
    if not RUN:
        q=json.load(open('out/world.json'))['runs'][0]['P']; L=[(x,z) for x,_,z in q]; Q=[(-2790,YT-.0,-2716)]
        for i,(x,z) in enumerate(L): h=max(wh(x+u,z+v) for u,v in((0,0),(1.5,0),(-1.5,0),(0,1.5),(0,-1.5))); Q.append((x,h,z))
        Q+=[(-2706,Y-.32,-1990),(-2706,Y-.32,-1980),(-2706,Y-.32,-1970)]; RUN.extend(Q)
    return RUN
def topground(b):
    """the top of the mountain: a flat place with a fence, a view deck, telescopes, the summit stone and the start of the sledge run"""
    b.start=(-2832,-2760); T=Town(b,'PeakTop',TPAD,seed=43); r=T.r; T.snow.append(TPAD[:4])
    T.square(-2862,-2800,-2774,-2754,'stone','Plaza'); T.square(-2808,-2780,-2754,-2722,'stone','Plaza'); T.build(trees=0,lamps=0,signals=False,zebras=False,kerb=False,puddles=False)
    x0,x1,z0,z1=TPAD[:4]
    with b.group('SummitFence'): rail2(b,'x',z0+1.5,x0+1.5,x1-1.5,0,3.4,'oakw',8,'oakw'); rail2(b,'z',x0+1.5,z0+1.5,z1-2,0,3.4,'oakw',8,'oakw'); rail2(b,'x',z1-1.5,x0+1.5,-2856,0,3.4,'oakw',8,'oakw'); rail2(b,'z',x1-1.5,z0+1.5,-2796,0,3.4,'oakw',8,'oakw'); rail2(b,'z',x1-1.5,-2772,-2736,0,3.4,'oakw',8,'oakw')
    with b.group('SkyDeck'):                                                    # a deck that stands out over the edge, the last part with a glass floor
        b.box(-2806,-2776,-.8,0,-2796,-2772,'deck','DeckFloor'); b.box(-2776,-2752,-.8,0,-2796,-2794.8,'red','DeckBeam'); b.box(-2776,-2752,-.8,0,-2773.2,-2772,'red','DeckBeam'); b.box(-2753.2,-2752,-.8,0,-2794.8,-2773.2,'red','DeckBeam'); [b.box(x-.5,x+.5,-.8,-.1,-2794.8,-2773.2,'red','DeckBeam') for x in(-2768,-2760)]; b.box(-2776,-2753.2,-.1,0,-2794.8,-2773.2,'glass_rail','GlassFloor',tr=.45); [b.beam((-2753,-1,z),(-2780,-26,z),1.2,1.2,'red','DeckBrace',nc=1) for z in(-2795.4,-2772.6)]
        b.rail('x',-2795.8,-2776,-2752.4); b.rail('x',-2772.2,-2776,-2752.4); b.rail('z',-2752.3,-2795.6,-2772.4)
        for x,z,f in((-2754.6,-2790,'R'),(-2754.6,-2778,'R'),(-2784,-2793.6,'F')): P(b,x,z,f,telescope,'The whole world')
        P(b,-2798,-2784,'R',parkbench); b.sign(-2790,1.1,-2771.8,9,1.6,'SKY STEP',st='red',color='#ffffff',d=.12)
    with b.group('SummitStone'),b.at(-2832,0,-2766): b.cyl(0,.4,0,9,1.0,'rock',name='StoneRing'); b.oval(0,2.6,0,5.4,5.6,3.6,'rock','SummitStone',nc=0); b.oval(0,5.0,.1,4.2,1.6,3.0,'snow','StoneSnow'); b.sign(0,3.0,-1.86,3.8,1.7,'DREAM PEAK\n576',st='brass',color='#3a2c14',d=.08); b.cyl(2.8,9,0,.4,18,'whiteboard',name='FlagPole'); b.box(3,9.4,14.4,17.6,-.05,.05,'aqua','FlagCloth',nc=1,mat='Fabric'); b.ball(2.8,18.2,0,.8,'gold',name='FlagTop',nc=1)
    with b.group('SledgeStart'):
        Q=runpath(); x,y,z=-2790,0,-2717.5; pts=[(p[0],p[1]-YT+1.62,p[2]) for p in Q]
        b.box(-2795,-2785,-.5,.0,-2726,-2716.4,'deck','StartDeck'); b.box(x-1.5,x+1.5,y,y+.12,z-1.5,z+1.5,'red','SledgeMat',nc=1,use='slide',ua=dict(Path=trip.text([(round(p[0]-x,2),round(p[1]-y-.06,2),round(p[2]-z,2)) for p in pts]),Speed=64,What='Peak Run',Do='Sledge down',Sled=True,Reach=9))
        [b.box(x+s*7-.4,x+s*7+.4,-.4,12,-2719.4,-2718.6,'red','GatePost') for s in(-1,1)]; b.sign(x,11,-2719.1,14.6,2.6,'PEAK RUN',st='red',color='#ffffff',d=.3); [P(b,x+q,-2723.4,'F',sledge,0,c) for q,c in((-7,'aqua'),(7,'lime'))]; npc(b,-2783.4,-2724,'L','Lotta','Sledge helper',['Sit down, feet up, hold on. That is the whole course.','1,184 studs of snow. My record? I forgot to look.'],'#e88aa8','#2c3e5c'); P(b,-2800,-2724,'R',skirack,4)
    with b.group('SnowHeaps'): [heap(b,r,x,z,r.uniform(4,8),r.uniform(.8,1.8),r.uniform(4,7)) for x,z in((-2880,-2800),(-2884,-2770),(-2872,-2748),(-2862,-2730),(-2880,-2730),(-2812,-2810),(-2790,-2808),(-2780,-2764),(-2782,-2742),(-2866,-2726),(-2804,-2764))]
    P(b,-2806,-2760,'R',signpost,(('Sledge run',180),('Cafe',270),('Sky Step',0),('Cable car',180)),y=-.1); [P(b,x,z,'F',lampstep,10,y=-.1) for x,z in((-2860,-2756),(-2802,-2756),(-2808,-2772))]; P(b,-2872,-2760,'F',snowman,'red',1.,y=-.3)
    T.places=[('Sky Step','SKY STEP',-2782,-2784,(-2806,-2752,-2796,-2772),'#8fe0ea'),('Peak Run Start','SLEDGES',-2790,-2728,(-2796,-2784,-2726,-2716),'#ff8a75')]
    T.save()
def cloud(b):
    """Cloud Nine: a cafe with windows all around, a warm stove, and deck chairs in the sun"""
    b.start=(0,-8); w,d=46,26
    with b.group('CloudCafe'):
        b.ceil=12.4; b.shell(-w/2,w/2,0,d,[(-15,11,10.4,'win',dict(sill=1.6,div=3)),(0,8,10,'glass'),(15,11,10.4,'win',dict(sill=1.6,div=3))],[(-14,12,10.4,'win',dict(sill=1.6,div=3)),(1,12,10.4,'win',dict(sill=1.6,div=3))],[(7,9,10.4,'win',dict(sill=1.6,div=2)),(19,9,10.4,'win',dict(sill=1.6,div=2))],[(7,9,10.4,'win',dict(sill=1.6,div=2))],**LOG); b.room('Cloud Nine',-w/2+.4,w/2-.4,.4,d-.4,'walnut_floor'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=13,st='oak'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,12.6,9,'roof_dark','walnut_floor',2.2); cap(b,-w/2-.4,w/2+.4,-.4,d+.4,12.6,9,2.2,.7,.7)
        P(b,w/2-.6,18,'L',cafecounter,13,'Cloud latte|Hot chocolate|Mint tea|Soup','Cloud cake|Cinnamon roll|Pretzel','walnut','oakw','CLOUD NINE',None,('Wolke','Cafe owner',['The cloud cake is real. The cloud under it, too.','Hot chocolate with extra snow? I mean cream.'],'#f0806a')); [P(b,x,z,'F',ctable,4,'cognac','oakw',3.4,'black',1) for x,z in((-16,6),(-16,19.6),(-5,19.6),(5,19.6))]
        with b.at(6,0,9): b.cyl(0,.2,0,5,.4,'stone_dark',name='StoveBase'); b.cyl(0,2.6,0,3.2,4.4,'black',name='Stove'); b.cyl(0,8.8,0,1.,8.2,'black',name='StovePipe',nc=1); b.box(-.8,.8,1.6,3.4,-1.75,-1.5,'neon_amber','Flame',nc=1,use='fire',light=[24,1.2]); [b.cyl(1.9+.5*(i%2),.8+.7*(i//2),1.6,.7,2.,'trunk','x','FireWood',nc=1) for i in range(4)]
        P(b,-7,6.6,'R',armchair,'coral'); P(b,1.4,14.4,'B',armchair,'teal'); [b.downlight(x,z,11.6) for x in(-14,0,14) for z in(7,19)]; b.sign(0,11.6,-.1,18,2.0,'CLOUD NINE',st='charwood',color='#ffe9c2',d=.16)
        b.box(-w/2,w/2,-.6,0,-9,0,'deck','CafeDeck'); [P(b,x,-3.4,'F',lounger,c) for x,c in((-19,'coral'),(-14,'cream'),(14,'cream'),(19,'teal'))]; [P(b,x,-6.8,'F',lambda k:k.oval(0,.6,0,2.4,1.4,1.4,'fur_white','BlanketPile')) for x in(-9,9)]
A=[('peak','Snow Village',0,0,'F',Y),('pk_lodge','Dream Peak Lodge',-2496,-1922,'L',Y),('pk_base','Cable Car Station',-2590,-1973,'B',Y),('pk_ch1','Log House 1',-2738,-1834,'F',Y),('pk_ch2','Log House 2',-2692,-1834,'F',Y),('pk_ch3','Log House 3',-2442,-1840,'F',Y)]
B=[('peaktop','Mountain Top',0,0,'F',YT),('pk_summit','Summit Station',-2832,-2753,'F',YT),('pk_cloud','Cloud Nine Cafe',-2847,-2782,'B',YT)]
SKI=Region('SkiBase','Dream Peak',PAD[:4],Y,'#eef6fb','#f4f9fc',A,{'Dream Peak Lodge':'LODGE','Cable Car Station':'CABLE CAR','Log House 1':'HOUSE','Log House 2':'HOUSE','Log House 3':'HOUSE'},{'Dream Peak Lodge':'#b07a4a','Cable Car Station':'#e0665a'})
PEAK=Region('PeakTop','Peak Summit',TPAD[:4],YT,'#ffffff','#f4f9fc',B,{'Summit Station':'CABLE CAR','Cloud Nine Cafe':'CAFE'},{'Cloud Nine Cafe':'#f0c060','Summit Station':'#e0665a'})
REGIONS=[SKI,PEAK]
