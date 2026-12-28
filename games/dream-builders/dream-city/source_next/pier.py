"""The Pier with the harbour, the lighthouse and Treasure Island. The pier is drawn in world coordinates, the other two around their own middle.
The water of the sea stands at y -4. Pontoons for boats are at -2.6, the pier itself is level with the street."""
from bayprops import *
from kit import yaw
import trip,gates
G=-.1; PON=-2.6; SEA_Y=-4
def rod(b):
    """fishing rod in a holder on the railing. origin on the deck at the railing, water is along -Z"""
    with b.group('Fishing'):
        b.box(-.25,.25,0,3.2,-.3,.2,'dark','RodHolder'); b.slope(-.07,.07,.2,2.6,-6.4,7.4,.12,'oakw','Rod',nc=1,use='fishing'); b.box(-.02,.02,-3.6,7.3,-6.42,-6.38,'whiteboard','Line',nc=1); b.ball(0,-3.7,-6.4,.6,'red',name='Float',nc=1); b.cyl(1.9,.6,.9,1.2,1.2,'blue',name='Bucket',nc=1); b.box(-2.9,-1.5,0,1.6,.4,1.8,'oakw','FishBox'); b.box(-2.9,-1.5,1.6,1.9,.4,1.8,'coral','Seat',seat=1)
def chairswing(b):
    """flying chairs: the scripts turn everything inside 'Turn'"""
    with b.group('Carousel'):
        b.cyl(0,.15,0,46,.5,'stone',name='SwingBase'); b.cyl(0,.42,0,38,.04,'aqua',name='SwingRing',nc=1); b.cyl(0,.44,0,24,.05,'petal_white',name='SwingRing',nc=1); b.cyl(0,.46,0,22,.06,'coral',name='SwingRing',nc=1); b.spot(-.2,.2,1,1.4,-.2,.2,'CarouselCentre',use='carousel',ua=dict(Period=15,What='Flying chairs',Do='Fly',Cheer='Wheee! Jump to get off.',Out=26,Reach=27))
        b.cyl(0,9,0,3,18,'petal_white',name='SwingMast'); b.cyl(0,1.3,0,6.4,1.8,'coral',name='MastFoot'); b.cyl(0,2.3,0,6.7,.24,'gold',name='MastRing',nc=1); b.cyl(0,.6,0,6.9,.4,'gold',name='MastRing',nc=1); b.cyl(0,10.3,0,3.4,.3,'gold',name='MastRing',nc=1)
        for i in range(8):                                                                   # mirrors and lamps around the mast
            with b.at(turn=45*i): b.box(-.56,.56,2.8,9.8,-1.62,-1.42,('aqua','petal_yellow')[i%2],'MastPanel',nc=1); b.box(-.4,.4,5.2,9.2,-1.68,-1.6,'mirror','MastMirror',nc=1); b.ball(0,3.9,-1.7,.5,'neon_amber',name='SwingLamp',nc=1,tag='DreamNight'); b.box(-1.05,1.05,.95,2.0,-3.24,-3.1,('petal_yellow','aqua')[i%2],'FootPanel',nc=1)
        n=22                                                                                 # a low fence with a gap for the steps
        for i in range(n+1):
            t=math.radians(-90+17+(360-34)*i/n); x,z=22.5*math.cos(t),22.5*math.sin(t); b.cyl(x,2,z,.3,3.3,'whiteboard',name='FencePost',nc=1); b.ball(x,3.75,z,.42,'gold',name='FenceKnob',nc=1)
            if i<n:
                q=math.radians(-90+17+(360-34)*(i+1)/n); b.beam((x,3.4,z),(22.5*math.cos(q),3.4,22.5*math.sin(q)),.3,.22,'coral','FenceRail'); b.beam((x,2.2,z),(22.5*math.cos(q),2.2,22.5*math.sin(q)),.14,1.7,('aqua','petal_white')[i%2],'FencePanel',nc=1)
        with b.group('Turn'):
            b.cyl(0,17.6,0,30,1.2,'aqua',name='SwingRoof',nc=1); b.cyl(0,18.8,0,22,1.2,'petal_white',name='SwingRoof',nc=1); b.cyl(0,20,0,13,1.2,'coral',name='SwingRoof',nc=1); b.ball(0,21.6,0,2.4,'gold',name='SwingTop',nc=1); b.rod((0,22.4,0),(0,24.8,0),.16,'gold','SwingPole',nc=1); b.box(.08,2.2,23.6,24.7,-.05,.05,'petal_yellow','SwingFlag',nc=1); b.cyl(0,14,0,4,6,'coral',name='SwingCore',nc=1); b.cyl(0,11.4,0,5,.4,'gold',name='SwingCoreRing',nc=1); b.cyl(0,16.9,0,26,.2,'petal_yellow',name='SwingUnder',nc=1)
            for i in range(12):
                with b.at(turn=30*i):
                    b.ball(0,17,-14.9,.8,'neon_amber',name='SwingLamp',nc=1,tag='DreamNight',**(dict(light=[16,.7]) if i%3==0 else {})); b.box(-3.9,3.9,15.9,17,-15,-14.7,('petal_yellow','coral')[i%2],'SwingTrim',nc=1); b.cyl(0,15.9,-14.85,2.6,.28,('coral','petal_yellow')[i%2],'z','SwingScallop',nc=1); b.rod((0,16.7,-2.2),(0,16.7,-14.6),.24,'gold','SwingRib',nc=1,noq=1); b.ball(0,18.3,-14.2,.42,'neon',name='SwingBulb',nc=1,noq=1,tag='DreamNight'); b.ball(0,19.5,-10.4,.4,'neon',name='SwingBulb',nc=1,noq=1,tag='DreamNight')
                    if i%2: b.box(-.95,.95,11.9,16.2,-2.2,-1.9,('aqua','petal_yellow','petal_white')[i//2%3],'CorePanel',nc=1); b.box(-.7,.7,12.6,15.6,-2.26,-2.18,'mirror','CoreMirror',nc=1)
                q=18.4 if i%2 else 14.4
                with b.group('Horse'),b.at(turn=30*i):                             # the carousel script lifts and lowers every chair a little
                    with b.at(0,4.6,-q):
                        c=('coral','aqua','petal_yellow')[i%3]
                        for s in(-1,1): b.slope(s*.95-.04,s*.95+.04,0,1.6,q-12.8,12.4,.08,'steel','Chain',nc=1)
                        b.box(-1,1,-.2,0,-1,.9,c,'Chair',nc=1); b.box(-.86,.86,0,.12,-.86,.8,'dark','ChairPad',nc=1); b.slope(-1,1,.9,-.1,1.3,2,.2,c,'ChairBack',nc=1); [b.box(s*1-.08,s*1+.08,.9,1.05,-.9,1.1,c,'ChairArm',nc=1) for s in(-1,1)]; b.box(-.95,.95,1,1.15,-1,-.85,'steel','ChairBar',nc=1); [b.rod((s*.96,0,-.9),(s*.96,1.0,-.92),.1,'steel','ChairFrame',nc=1,noq=1) for s in(-1,1)]
                        with b.at(0,0,-.05): b.box(-.9,.9,0,.16,-.8,.8,'dark','HorseSaddle',seat=1,nc=1,tr=1)
        b.box(-3,3,-.1,.3,-25.5,-22.8,'stone','CarouselStep')
def pier(b):
    b.start=(898,-92)
    with b.group('Ground'): b.box(886,906,-1,-.1,-125,-60,'paving','TestGround')
    with b.group('Deck'):
        b.box(906,1186,-1.1,G,-104,-80,'deck','PierDeck'); b.box(1100,1168,-1.1,G,-80,-28,'deck','PierDeck'); [b.box(930,1185.9,G,G+.12,z-.35,z+.35,'whiteboard','PierEdge',nc=1) for z in(-103.6,)]
        for x in range(944,1186,22):
            for z in(-102,-82): b.cyl(x,-7.6,z,1.5,13,'trunk',name='PierPost')
        for x in(1104,1134,1164):
            for z in(-56,-31): b.cyl(x,-8,z,1.5,13.6,'trunk',name='PierPost')
        for a,c in((930,1111),(1129,1186)): rail2(b,'x',-103.6,a,c,G,3.2,'whiteboard',8)
        for a,c in((930,951.6),(974.4,1043),(1051,1100),(1168,1186)): rail2(b,'x',-80.4,a,c,G,3.2,'whiteboard',8)
        rail2(b,'z',1100.4,-80,-28.4,G,3.2,'whiteboard',8); rail2(b,'z',1167.6,-80,-28.4,G,3.2,'whiteboard',8); rail2(b,'x',-28.4,1100.4,1167.6,G,3.2,'whiteboard',8)
        for i in range(7): P(b,940+38*i,-102.4 if i%2 else -81.6,'B' if i%2 else 'F',streetlamp,12,2.6)
        for x in(1104,1164): P(b,x,-31,'F',streetlamp,12,2.6)
        for x in(976,1016,1092,1150): P(b,x,-101.8,'B',parkbench)
        for x in(990,1078): P(b,x,-82,'F',parkbench); P(b,x+4,-82.2,'F',bin)
        P(b,1180,-101,'R',telescope,'Treasure Island',y=G); P(b,1180,-83,'R',telescope,'The sea',y=G); P(b,1090,-82.4,'F',lifebuoy,y=G); P(b,1000,-102,'B',lifebuoy,y=G)
        P(b,952,-97.4,'B',hut,12,8,'PIER SNACKS','Popcorn|Slush|Fries|Hot dog','Pier Snacks','coral',('Rico','Snack seller',['The gulls love my fries!','Popcorn for the flying chairs?'],'#f0806a'),y=G)
        with b.group('PierGate'),b.at(909.2,G,-92,'L'): gates.seaside(b)
    with b.group('FishingSpots'):
        for x in(1034,1048,1062): P(b,x,-103,'F',rod,y=G)
        P(b,1024,-81,'B',rod,y=G)
        npc(b,1041,-100,'F','Old Hamid','Fisher',['Quiet... they are biting.','I once caught a boot. Twice.'],'#4b7f62','#6b4d36',y=G)
    with b.group('PierPlaza'):
        P(b,1134,-54,'F',lambda k:chairswing(k),y=G)
        with b.group('PierGames'),b.at(1112,G,-86):
            b.box(-8,8,8.6,9,-3.4,3.4,'coral','GamesRoof',nc=1); [b.box(x-.15,x+.15,0,8.6,z-.15,z+.15,'whiteboard','GamesPost') for x in(-7.6,7.6) for z in(-3,3)]; b.sign(0,7.6,-3.3,12,1.6,'PIER GAMES',st='aqua',color='#ffffff',d=.2); [P(b,-5.2+3.5*i,2.6,'F',arcade,i+1) for i in range(3)]; b.box(-7.6,7.6,0,8.4,2.9,3.1,'whiteboard','GamesBack')
        npc(b,1108,-72,'L','Pip','Ride helper',['Hold on tight up there!','Tall or small, everybody can fly.'],'#59c3cf',y=G)
    with b.group('TourGate'):
        with b.at(1120,G,-103.6): gates.seaside(b,17.6,9.6,'ISLAND BOAT TOUR','coral',wheel=False)
        b.box(1111.4,1128.6,G,3,-103.65,-103.55,'white','FenceBlock',tr=1,noq=1); b.box(1113,1114.4,G,3.4,-102.6,-101.6,'aqua','Post'); b.box(1112.8,1114.6,3.4,4.5,-102.7,-101.5,'whiteboard','TicketButton',use='board',ua=dict(Trip='TourBoat',Stop=1,What='Island boat tour',Do='Get on the boat'))
        P(b,1124,-101.7,'B',lambda k:(k.box(-2.4,2.4,3.6,6.2,-.12,.12,'screen','NextTrain',nc=1,use='screen',ua=dict(Kind='trips',Trip='TourBoat',Stop=1)),k.box(-.15,.15,0,3.6,-.1,.1,'dark','Post',nc=1)),y=G); b.spot(1119,1121,0,.4,-99,-97,'TripExit',tag='DreamExit',ua=dict(Trip='TourBoat',Stop=1,Name='The Pier'))
        npc(b,1117.2,-101.6,'B','Captain Nour','Boat captain',['All aboard for the islands!','Look out for dolphins on the way.'],'#fafafa','#2c3e5c',y=G)
def harbour(b):
    with b.group('Harbour'):
        with b.at(1047,0,-80): b.slope(-3.6,3.6,-.4,G-.35,14.6,PON-.35,.7,'deck_grey','Ramp'); [b.slope(s*3.7-.08,s*3.7+.08,0,3,14.4,.5,.16,'whiteboard','RampRail',nc=1) for s in(-1,1)]; [b.box(s*3.7-.1,s*3.7+.1,y0,y0+3.2,z-.1,z+.1,'whiteboard','RampPost',nc=1) for s in(-1,1) for z,y0 in((0,-.2),(14.4,-2.6))]
        b.box(1041,1053,PON-1.6,PON,-66,42,'deck','Pontoon')
        for z in(-50,-20,10,38): b.box(1053,1080,PON-1.5,PON-.02,z-2.2,z+2.2,'deck','PontoonArm'); [b.cyl(x,-6.4,z+2.6,1.1,11,'trunk',name='Mooring') for x in(1066,1079)]
        for z in(-44,-28,-12): b.box(1026,1041,PON-1.5,PON-.02,z-1.6,z+1.6,'deck','PontoonArm')
        for z in(-64,-8,40): b.cyl(1047,PON+.6,z,.9,1.2,'dark',name='Bollard')
        for z in(-56,-26,4,34): b.cyl(1042,PON+4,z,.24,8,'dark',name='Pole',nc=1); b.box(1041.5,1042.5,PON+7.8,PON+8.4,z-.5,z+.5,'neon_white','HarbourLamp',nc=1,light=[24,1],tag='DreamNight')
        with b.group('HarbourSign'),b.at(1036,G,-82,'F'): b.box(-.2,.2,0,5.2,-.2,.15,'dark','Post'); b.box(-4,4,5,8.4,-.3,.2,'aqua','Board'); b.sign(0,6.7,-.31,7.6,3,'HARBOUR\nBoats are free',st='aqua',color='#ffffff',d=.05)
        b.box(1042.4,1043.6,PON,PON+3,38,40,'red','FuelBox'); npc(b,1050,-58,'L','Skipper Dana','Harbour master',['Take any boat you like, they are free.','Sail to Treasure Island, it is north east!','Jump to get out, then swim back.'],'#2c3e5c','#6b4d36',y=PON)
    with b.group('Boats'):
        K=[(1067,-42,'speed','paint_white','coral','cognac'),(1067,-28,'speed','paint_blue','whiteboard','cream'),(1067,-11.6,'fish','paint_white','teal','char'),(1067,2,'speed','paint_red','whiteboard','cream'),(1067,18.4,'speed','paint_yellow','navyp','char'),(1067,30,'fish','paint_green','petal_white','char')]
        for x,z,k,c,c2,s in K: P(b,x,z,'R',boat,k,c,c2,s,y=SEA_Y,**dict(top=95 if k=='speed' else 60))
        for z,c in((-39,'coral'),(-33,'aqua'),(-23,'petal_yellow'),(-17,'lime')): P(b,1033,z,'L',boat,'jet',c,'paint_white',y=SEA_Y,top=85)
LH=(1216,-92); ZIP=((1202.5,73.5,-88),(935.7,9,-56))              # the cable of the zip line, in the world
def zipline(b):
    """from the lighthouse balcony down to the beach"""
    with b.group('ZipLine'):
        beam(b,ZIP[0],ZIP[1],.18,'dark','ZipCable',nc=1); x,_,z=ZIP[1]
        b.box(x-9,x+7,-1.5,.6,z-6,z+6,'deck','ZipLanding'); [b.box(x-.7,x+.7,.6,10,z+s*3-.5,z+s*3+.5,'coral','ZipPost') for s in(-1,1)]; b.box(x-.6,x+.6,9,10,z-2.5,z+2.5,'coral','ZipBeam',nc=1); b.box(x-8.4,x-4,.6,.8,z-5,z+5,'rubber_blue','ZipMat',nc=1)
def thepier(b):
    pier(b); harbour(b); zipline(b)

def lighthouse(b):
    """64 steps up, a balcony all the way round, a turning lamp and a zip line. Door looks along -Z."""
    b.start=(0,-24); T=64
    with b.group('Rock'):
        octafloor(b,30,-14,-3,'rock','Rock'); octafloor(b,29.6,-3,G,'stone','RockTop'); r=random.Random(3)
        for i in range(16):
            a=2*math.pi*i/16; q=30+r.uniform(-1,3); b.ball(q*math.cos(a),-5+r.uniform(-1,1.4),q*math.sin(a),r.uniform(5,9),'rock',name='Boulder') if abs(math.degrees(math.atan2(-math.cos(a),-math.sin(a))))>28 else None
        octa(b,28.6,G,3,'glass_rail',skip=(0,),t=.2,name='RockRail'); octa(b,28.6,3,3.25,'whiteboard',skip=(0,),t=.4,name='RockRailTop')
        for s in(-1,1): b.box(s*7,s*12,G,3,-28.7,-28.5,'glass_rail','RockRail')
        for i in(2,3,5,6):
            with b.at(turn=45*i): P(b,0,-26,'B',parkbench)
        for x in(-17,17): P(b,x,-13,'F',palm2,14,.9)
        P(b,-15,12,'F',flowerbed,8,4,('petal_red','petal_white','petal_yellow'),y=G); P(b,15,12,'F',flowerbed,8,4,('petal_red','petal_white','petal_yellow'),y=G)
    with b.group('Tower'):
        R=10; w=2*R*math.tan(math.pi/8)+.36; bands=('whiteboard','red','whiteboard','red','whiteboard')
        b.room('Hall',-7,7,-7,7,'terrazzo'); octafloor(b,R,-.12,-.01,'terrazzo','Hall edge')
        for i in range(8):
            with b.at(turn=45*i):
                for j,c in enumerate(bands):
                    y0,y1=12.8*j,12.8*(j+1)-(.9 if j==4 else 0); y0+=.0 if j else -.1; e=.01*(i%2); lo,hi=-R-.4-e,-R+.4+e; win=(i+2*j)%4==2 and not(i==0 and j==0)
                    if i==0 and j==0:
                        for s in(-1,1): b.box(s*2.6,s*w/2,y0,y1,lo,hi,c,'OuterWall')
                        b.box(-2.6,2.6,8.6,y1,lo,hi,c,'OuterWall'); b.wall('x',-R,-2.6,2.6,[(0,5.2,8.6,'door',dict(st='teal'))],t=.6,y1=8.6)
                    elif win:
                        a=y0+5; [b.box(s*1.3,s*w/2,y0,y1,lo,hi,c,'OuterWall') for s in(-1,1)]; b.box(-1.3,1.3,y0,a,lo,hi,c,'OuterWall'); b.box(-1.3,1.3,a+4.6,y1,lo,hi,c,'OuterWall'); b.box(-1.3,1.3,a,a+4.6,-R-.06,-R+.06,'glass_ext','Window'); b.box(-1.5,1.5,a-.3,a+.03,-R-.7,-R+.1,'white','Sill')
                    else: b.box(-w/2,w/2,y0,y1,lo,hi,c,'OuterWall')
        with b.group('TowerTrim'):                                               # mouldings, window frames, a porch, brackets under the balcony
            out=-R-.42
            for i in range(8):
                with b.at(turn=45*i):
                    q=w/2+.12
                    if i==0: [b.box(u,v,-.1,1.5,out-.5,out,'stone_dark','BaseStone',nc=1) for u,v in((-q-.2,-2.75),(2.75,q+.2))]; [b.box(u,v,1.5,1.72,out-.62,out,'stone','BaseCap',nc=1) for u,v in((-q-.24,-2.75),(2.75,q+.24))]
                    else: b.box(-q-.2,q+.2,-.1,1.5,out-.5,out,'stone_dark','BaseStone',nc=1); b.box(-q-.24,q+.24,1.5,1.72,out-.62,out,'stone','BaseCap',nc=1)
                    for j in(1,2,3,4): b.box(-q,q,12.8*j-.2,12.8*j+.2,out-.2,out,'whiteboard','TowerRing',nc=1)
                    for j in range(5):
                        if (i+2*j)%4==2 and not(i==0 and j==0):
                            y=12.8*j+5; [b.box(u*1.42-.2,u*1.42+.2,y-.1,y+4.8,out-.16,out+.1,'white','WindowTrim',nc=1) for u in(-1,1)]; b.box(-1.75,1.75,y+4.56,y+5.1,out-.28,out+.1,'white','WindowTrim',nc=1); b.box(-.07,.07,y,y+4.6,-R-.14,-R+.1,'white','WindowBar',nc=1); b.box(-1.3,1.3,y+2.2,y+2.36,-R-.14,-R+.1,'white','WindowBar',nc=1)
                    for u in(-2.6,2.6): b.beam((u,T-4.4,out+.1),(u,T-1.9,-13.4),.5,.6,'whiteboard','BalconyBracket',up=(1,0,0),nc=1); b.box(u-.3,u+.3,T-5,T-1.8,out-.36,out,'whiteboard','BracketFoot',nc=1)
                    b.box(-q-.05,q+.05,T-2.1,T-1.8,out-.4,out,'red','TowerRing',nc=1)
                    k=2*8.6*math.tan(math.pi/8)/2
                    for y in(T+4.6,T+7.8): b.box(-k,k,y-.06,y+.06,-8.74,-8.46,'dark','LampBar',nc=1) if i else None
                    b.box(-.06,.06,T+1.4,T+11,-8.74,-8.46,'dark','LampBar',nc=1) if i else None
            for s_ in(-1,1): b.cyl(s_*3.1,4.7,out-2.2,.62,9.2,'whiteboard',name='PorchPost'); b.box(s_*3.1-.5,s_*3.1+.5,-.1,.5,out-2.7,out-1.7,'stone','PorchFoot',nc=1); b.box(s_*3.1-.45,s_*3.1+.45,9.1,9.4,out-2.65,out-1.75,'red','PorchCap',nc=1)
            b.gable(-3.9,3.9,out-2.9,out,9.4,1.9,'red','whiteboard',.3,.3) if hasattr(b,'gable') else None; b.sign(0,10.1,out-2.98,5,.9,'BAY LIGHT',st='whiteboard',color='#c0392b',d=.08); P(b,0,out-.05,'F',lambda k:(k.box(-.3,.3,8.8,9.3,-.8,-.2,'neon','PorchLamp',nc=1,light=[12,.7],tag='DreamNight')))
            b.rod((0,T+18.6,0),(0,T+23,0),.2,'dark','VanePole',nc=1); b.beam((-2,T+21.2,0),(2,T+21.2,0),.14,.2,'dark','WindVane',nc=1); b.shape([2.0,T+21.2,0],[1,0,0],[0,1,0],[(0,-.6),(1.1,0)],[(0,.6),(1.1,0)],.12,'gold','WindVane',noq=1); b.oval(-1.8,T+21.9,0,1.5,.8,.2,'gold','WindVane'); b.rod((0,T+20,-1.1),(0,T+20,1.1),.12,'dark','WindVane',nc=1); b.rod((-1.1,T+20,0),(1.1,T+20,0),.12,'dark','WindVane',nc=1)
            for i in range(9): b.cyl(-7.4,.18+.0*i,-15,2.6-.26*i,.14+.06*i,'rope',name='RopeCoil',nc=1,noq=1) if i%2==0 else None
            for x,z,c in((9.2,-14.6,'coral'),(10.9,-13.8,'petal_yellow')): b.oval(x,1.0,z,1.6,2.1,1.6,c,'Buoy'); b.cyl(x,1.0,z,1.66,.4,'whiteboard',name='BuoyRing',nc=1); b.rod((x,2,z),(x,3,z),.16,'dark','BuoyPole',nc=1)
        b.cyl(0,T/2,0,2.2,T,'whiteboard',name='StairPost')
        with b.group('Stairs'):
            for i in range(T):
                with b.at(turn=202.5+22.5*i): b.box(-1.82,1.82,i+.3,i+1,-9,-.7,'oakw','Step'); b.box(-.06,.06,i+1,i+4.2,-9.05,-8.95,'brass','StairBar',nc=1) if i%2 else None
            for i in range(9):                                                 # the top floor is a part of the same circle
                with b.at(turn=202.5+22.5*(T+i)): b.box(-1.95,1.95,T-.7+.003*(i%2),T+.003*(i%2),-9.7,-.7,'oakw','TopFloor')
            for i in range(5): b.cyl(0,10+12.8*i,0,3.2,.5,'neon_white',name='StairLamp',nc=1,light=[18,.9])
        # balcony and lamp room
        for i in range(8):
            with b.at(turn=45*i): q=2*15*math.tan(math.pi/8); b.box(-q/2,q/2,T-.8+.004*(i%2),T+.004*(i%2),-15,-9.5,'stone','Balcony'); b.box(-q/2+.3,q/2-.3,T-1.8,T-.8,-12.6,-10.1,'stone','BalconyBase')
        octa(b,14.6,T,T+3.3,'glass_rail',skip=(0,),t=.2,name='BalconyRail'); octa(b,14.6,T+3.3,T+3.6,'red',skip=(0,),t=.4,name='BalconyRailTop')
        for u,v in((-6.05,-6.9+.0),(-1.4,6.05)): b.box(u,v,T,T+3.3,-14.7,-14.5,'glass_rail','BalconyRail') if v>u else None; b.box(u,v,T+3.3,T+3.6,-14.8,-14.4,'red','BalconyRailTop') if v>u else None
        for i in range(8):
            with b.at(turn=45*i):
                q=2*8.6*math.tan(math.pi/8)
                if i!=0: b.box(-q/2,q/2,T,T+1.4,-8.8,-8.4,'whiteboard','LampWall'); b.box(-q/2,q/2,T+1.4,T+11,-8.68,-8.52,'glass_rail','LampGlass')
                b.box(-q/2,q/2,T+11,T+12.4,-9,-8.3,'red','LampTop'); b.box(-q/2-.15,-q/2+.15,T,T+11,-8.85,-8.35,'dark','LampPost')
        b.cyl(0,T+13,0,19,1.4,'red',name='LightRoof'); b.cyl(0,T+14.4,0,14,1.6,'red',name='LightRoof',nc=1); b.cyl(0,T+16,0,8,1.6,'red',name='LightRoof',nc=1); b.ball(0,T+17.6,0,2.6,'gold',name='LightTop',nc=1)
        with b.group('Lantern'):
            b.cyl(0,T+2,0,3,4,'steel',name='LampFoot'); b.cyl(0,T+7,0,4,5.6,'neon_white',name='Lens',nc=1,light=[60,1.6],tag='DreamNight',use='beam'); [b.box(-1.6+2*s*0,1.6,T+4.6,T+9.4,s*2.1-.1,s*2.1+.1,'glass_rail','LensGlass',nc=1) for s in(-1,1)]
        for i in(4,6):
            with b.at(turn=45*i): P(b,0,-13,'F',telescope,'The whole bay',y=T)
        # start of the zip line, in front of the door of the lamp room. the building looks to -X, so world (x,z) is here (-z,x)
        w=lambda p:(-(p[2]-LH[1]),p[1],p[0]-LH[0]); A,C=w(ZIP[0]),w(ZIP[1])
        with b.group('ZipStart'):
            [b.box(A[0]+q*2.6-.25,A[0]+q*2.6+.25,T,T+10,A[2]-.25,A[2]+.25,'coral','ZipPost') for q in(-1,1)]; b.box(A[0]-2.9,A[0]+2.9,T+9.4,T+10.2,A[2]-.4,A[2]+.4,'coral','ZipBeam',nc=1); b.box(A[0]-.7,A[0]+.7,T+7.4,T+7.7,A[2]+.6,A[2]+.9,'aqua','ZipGrip',nc=1,use='slide',ua=dict(Path=trip.text([(0,-4.2,0),(C[0]-A[0],C[1]-4.9-(T+7.55),C[2]-A[2]-.75)]),Speed=52,Hang=True,What='Zip line',Do='Ride to the beach')); [b.box(A[0]+q*.6-.04,A[0]+q*.6+.04,T+7.7,T+9.4,A[2]+.7,A[2]+.8,'dark','ZipStrap',nc=1) for q in(-1,1)]
    npc(b,12,-17,'F','Salim','Lighthouse keeper',['64 steps, I count them every morning.','At night the lamp shows ships the way.','You can ride the zip line from the top!'],'#2c3e5c','#6b4d36',y=G)

def island(b):
    """Treasure Island: sand, palms, a camp and a chest. Origin at sea level in the middle; water is at y 0 here."""
    b.start=(-34,0)
    with b.group('Island'):
        octafloor(b,46,-12.6,-1.6,'beach_sand','IslandSand'); octafloor(b,41,-1.6,-.4,'beach_sand','IslandSand'); octafloor(b,36,-.4,.8,'beach_sand','IslandSand'); octafloor(b,30,.8,2,'beach_sand','IslandSand'); octafloor(b,20,2,3.2,'grass','IslandGrass')
        r=random.Random(5)
        for i in range(9): a=2*math.pi*(i+.4)/9; q=24+r.uniform(-3,3); P(b,q*math.cos(a),q*math.sin(a),'F',palm2,13+r.uniform(0,5),.9+.1*(i%3),y=2)
        for x,z,d in((14,12,13),(20,7,9),(9,17,8)): b.ball(x,3.2,z,d,'rock',name='IslandRock')
        for i in range(10): a=2*math.pi*i/10+.3; b.ball(43*math.cos(a),-1.6,43*math.sin(a),r.uniform(3,6),'rock',name='ShoreRock') if abs(a-math.pi)>.5 else None
        b.box(-72,-40,.2,1.4,-3,3,'deck','IslandDock'); [b.cyl(x,-5,z,1,12.6,'trunk',name='DockPost') for x in(-71,-58) for z in(-3.4,3.4)]; b.box(-44,-39,-.8,.2,-3,3,'deck','DockStep')
        with b.group('Camp'):
            P(b,-6,-4,'F',firepit,y=3.2)
            for a in(20,100,180,270):
                with b.at(-6,3.2,-4,turn=a): b.cyl(0,.8,-6,1.6,5,'trunk','x','Log',nc=0); b.box(-1.8,1.8,1.55,1.75,-6.7,-5.3,'oakw','Seat',seat=1)
            with b.group('Tent'),b.at(6,3.2,-12,'L'): b.slope(-4,4,-3.4,-.1,0,6.2,.2,'orange','Tent'); b.slope(-4,4,3.4,-.1,0,6.2,.2,'orange','Tent'); b.box(-4,4,0,.12,-3,3,'navy','TentMat',nc=1); P(b,3.4,-1,'L',lambda k:k.box(-1.2,1.2,.1,.6,-5.6,0,'blue','SleepingBag',nc=1,use='bed',ua=dict(Wide=False)))
        with b.group('Treasure'),b.at(4,3.2,8,turn=200):
            b.box(-1.7,1.7,0,1.5,-1.1,1.1,'walnut','Chest'); b.box(-1.75,1.75,1.5,2.3,-1.15,1.15,'walnut','ChestLid',nc=1,use='chest'); [b.box(x-.16,x+.16,-.02,2.34,-1.2,1.2,'gold','ChestBand',nc=1) for x in(-1.2,1.2)]; b.box(-.3,.3,1.1,1.8,-1.25,-1.1,'gold','ChestLock',nc=1); b.cyl(-3,.35,0,1,.1,'gold','x','Coin',nc=1); b.cyl(2.6,.06,-1.6,1,.1,'gold',name='Coin',nc=1); b.cyl(3.2,.06,-.8,1,.1,'gold',name='Coin',nc=1)
        with b.group('BigX'),b.at(4,3.2,3): [b.add([0,.04,0],[5,.06,.9],'red','Block',yaw(a),'X',nc=1) for a in(45,-45)]
        with b.group('IslandSign'),b.at(-37,.8,7,'L'): b.box(-.2,.2,0,6,-.2,.2,'trunk','Post'); b.box(-3.6,3.6,3.6,6.6,-.35,-.1,'oakw','Board'); b.sign(0,5.1,-.36,7,2.6,'TREASURE ISLAND',st='oakw',color='#fff3dc',d=.05)
        npc(b,-10,3,'L','Captain Coral','Explorer',['X marks the spot!','I lost my map, but I kept my hat.'],'#cf4a3d','#6b4d36',y=3.2)
