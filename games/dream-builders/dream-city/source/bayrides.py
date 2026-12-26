"""Everything of Dream Bay that travels a long way by itself: Sky Train, Dream Air plane, island boat, dolphins, gulls, camels. World coordinates.
Each one has a TripCentre (where the route starts) and TripCar models with a TripBase that looks where it travels. The scripts do the moving."""
from bayprops import *
import trip
from train import traincar, ROUTE as RAIL, STOPS, Z as RAILZ, H as RAILH
r45=lambda cx,cz,r,a,b,n:[(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cz+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
# --- routes in the world: x,y,z,speed[,wait]
GATE=(640,-.1,270)
AIR=[(640,0,270,0,24),(560,0,270,22),(440,0,270,24)]+[(x,0,z,17) for x,z in r45(410,312,42,-90,-270,4)]+[(480,0,354,40),(740,0,354,98),(800,3,354,102),(870,18,354,104),(970,50,354,104),(1110,100,350,104),(1270,142,325,104),(1420,165,240,104),(1500,176,90,104),(1510,182,-100,104),(1450,188,-310,104),(1310,194,-490,104),(1080,200,-600,104),(800,206,-620,104),(500,212,-560,104),(200,218,-470,104),(-90,222,-410,104),(-310,214,-300,104),(-430,196,-110,104),(-450,170,100,104),(-370,138,270,104),(-210,102,346,102),(-30,66,354,100),(140,36,354,98),(290,14,354,94),(385,2.6,354,90),(430,0,354,86),(735,0,354,20)]+[(x,0,z,15) for x,z in r45(752,312,42,90,-90,4)]+[(690,0,270,18)]
SAY='3:Welcome aboard Dream Air! Sit back, we leave soon.|26:Here we go! Look out of the window.|50:Below us: the sea, the lighthouse and Treasure Island.|64:Dream Bay is on your left.|78:And there is Dream City with the Dream Tower!|100:We land in a moment.|118:Welcome back! Jump to get off.'
SEAT=(1120,-4,-114)
BOAT=[(1120,0,-114,0,14),(1168,0,-126,13),(1232,0,-190,26),(1318,0,-330,30),(1330,0,-480,30),(1345,0,-610,28),(1430,0,-672,28),(1518,0,-590,28),(1540,0,-430,30),(1590,0,-200,32),(1640,0,40,32),(1672,0,280,32),(1650,0,430,28),(1555,0,480,28),(1440,0,430,30),(1370,0,270,32),(1310,0,80,32),(1290,0,-90,28),(1235,0,-178,22),(1136,0,-206,16),(1060,0,-198,12),(1026,0,-168,9),(1036,0,-134,8),(1064,0,-119,8),(1094,0,-114.4,8)]
BSAY='3:Welcome on the Sea Star! We go to the islands.|24:Can you see the dolphins?|36:Treasure Island! Come back with your own boat to visit it.|74:Look back: the whole city, seen from the sea.|126:We are nearly back at the pier.'
DOLPHIN=[]
for i in range(6):
    a=2*math.pi*i/6; a2=a+math.pi/6; DOLPHIN+= [(1300+62*math.cos(a),-6.8,-214+46*math.sin(a),24),(1300+62*math.cos(a2),1.6,-214+46*math.sin(a2),24)]
GULLS=[(1010,34,-60,20),(1080,40,-150,20),(1156,46,-140,20),(1158,38,-24,20),(1080,32,20,20)]
def centre(b,x,y,z,path,**ua): b.at;
def start(b,at,P,sea=False,**ua):
    with b.at(*at): b.spot(-.2,.2,0,.4,-.2,.2,'TripCentre',use='trip',ua=dict(Path=trip.text([(round(p[0]-at[0],2),round(p[1]-(at[1] if sea else 0),2),round(p[2]-at[2],2),*p[3:]) for p in P]),**ua))
def tseat(b,x,y,z,c='navy',back=2.6):
    """a seat that looks along -Z"""
    b.box(x-.85,x+.85,y+.3,y+1.5,z-.8,z+.8,c,'RideSeat',nc=1); b.box(x-.85,x+.85,y+1.5,y+1.5+back,z+.5,z+.9,c,'RideSeat',nc=1); b.box(x-.8,x+.8,y+1.48,y+1.68,z-.75,z+.5,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1)
def crewman(b,x,y,z,cap='navyp'):
    """a simple figure at the wheel"""
    with b.group('Crew'):
        b.box(x-.9,x+.9,y+1.6,y+3.6,z-.5,z+.5,'paint_white','Body',nc=1); b.ball(x,y+4.25,z,1.25,'bread',name='Head',nc=1); b.cyl(x,y+4.85,z,1.4,.45,cap,name='Cap',nc=1); b.box(x-.6,x+.6,y+4.6,y+4.72,z-1.05,z-.5,cap,'Cap',nc=1); [b.box(x+s*1.2-.3,x+s*1.2+.3,y+1.9,y+3.5,z-1.1,z+.2,'paint_white','Arm',nc=1) for s in(-1,1)]; b.box(x-.8,x+.8,y+.2,y+1.6,z-1.2,z+.5,cap,'Legs',nc=1)
def plane(b,c='aqua',c2='coral',rows=5):
    """Dream Air: 59 long, wings 58 wide, stands on the ground at y 0, nose along -Z. A plain passenger plane."""
    CY=9.6; R=5.1; q=R*math.tan(math.pi/8)+.06; zf,zb=-20,17; pw='paint_white'
    with b.group('TripCar'):
        b.box(-2.8,2.8,5.6,6.2,zf,zb,'dark','TripBase',nc=1); b.box(-3.4,3.4,6.2,6.3,zf,zb,'carpet_navy','CabinFloor',nc=1)
        def ring(k,st,t=.3,z0=zf,z1=zb,r=R,name='Body'):                          # side k of an eight-sided tube, 0 = bottom
            a=k*math.pi/4; s,co=math.sin(a),-math.cos(a); w=2*r*math.tan(math.pi/8)+.12
            b.add([s*(r-t/2),CY+co*(r-t/2),(z0+z1)/2],[w,t,z1-z0],st,'Block',[[co,s,0],[-s,co,0],[0,0,1]],name,nc=1)
        for k in(0,1,3,4,5,7): ring(k,c if k in(0,) else pw)
        for s in(-1,1):                                                             # sides with windows
            x0,x1=s*(R-.3),s*R; b.box(x0,x1,CY-q,CY-.3,zf,zb,pw,'Body',nc=1); b.box(x0,x1,CY+1.5,CY+q,zf,zb,pw,'Body',nc=1); b.box(s*(R-.2),s*(R-.1),CY-.3,CY+1.5,zf,zb,'carglass','Window',nc=1); b.box(s*R,s*(R+.05),CY-1.5,CY-.9,zf,zb,c,'Stripe',nc=1)
            for i in range(11): z=zf+(zb-zf)*i/10; b.box(x0,s*(R+.02),CY-.3,CY+1.5,z-.55,z+.55,pw,'WindowPost',nc=1)
            b.box(s*(R-.34),s*(R+.14),6.2,CY+2.4,-14.9,-11.9,c2,'PlaneDoor',nc=1); b.box(s*(R+.1),s*(R+.17),CY+.2,CY+1.4,-13.9,-12.9,'carglass','DoorWindow',nc=1); b.box(s*(R+.1),s*(R+.24),CY-.8,CY-.6,-14.6,-13.8,'steel','DoorHandle',nc=1)
            with b.at(s*(R+.03),CY+1.95,-5,'R' if s>0 else 'L'): b.sign(0,0,0,13,1.05,'DREAM  AIR',st='paint_white',color='#1f8a99',d=.04)
        # a round nose with four cockpit windows, and a wall between the pilots and the cabin
        b.ball(0,CY,zf,2*R+.3,pw,name='Nose',nc=1); [b.cyl(0,CY,z,2*R+.95,.4,pw,'z','BodyRing',nc=1) for z in(zf+.1,zb-.1)]
        for a in(-56,-19,19,56):
            a,e=math.radians(a),math.radians(24); d=(math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)); x=(math.cos(a),0,math.sin(a)); z=[-v for v in d]; y=(z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0])
            b.add([d[0]*(R+.02),CY+d[1]*(R+.02),zf+d[2]*(R+.02)],[2.9,1.9,.5],'carglass','Block',[[x[k],y[k],z[k]] for k in range(3)],'CockpitWindow',nc=1)
        for k,(w,y0,y1) in enumerate(((4.7,CY-1.9,CY+1.9),(3.4,6.3,CY+3.3),(2,CY+3.3,CY+4.7))): b.box(-w,w,y0,y1,zf+5.45+.02*k,zf+5.65+.02*k,pw,'CabinWall',nc=1)
        b.box(-1.1,1.1,6.3,CY+1.7,zf+5.66,zf+5.76,c,'CockpitDoor',nc=1); b.ball(.8,CY-.9,zf+5.86,.24,'gold',name='CockpitDoor',nc=1)
        for i in range(16):                                                         # the tail gets thinner and goes up
            u=(i+.5)/16; b.cyl(0,CY+3.1*u**1.5,zb+.5+i,2*R+.2-6.4*u**1.35,1.06,pw if i<8 else c,'z','Tail',nc=1)
        # wings, engines, tail
        for s in(-1,1):
            for i,(x0,x1,z0,z1,y) in enumerate(((4.4,13,-7,5,6.6),(13,21,-3.6,5.6,7.1),(21,28.6,-.4,6.2,7.7))): b.box(s*x0,s*x1,y,y+.7,z0,z1,'paint_silver' if i<2 else c,'Wing',nc=1); b.wedge(min(s*x0,s*x1),max(s*x0,s*x1),y,y+.7,z0-1.6,z0,'paint_silver' if i<2 else c,'B','WingEdge',nc=1)
            b.box(s*28.26,s*28.76,7.64,11,1.95,6.25,c2,'WingTip',nc=1); b.cyl(s*12.4,4.9,-6.4,3.6,7,pw,'z','Engine',nc=1); b.cyl(s*12.4,4.9,-9.95,3.9,.6,c2,'z','EngineRing',nc=1); b.cyl(s*12.4,4.9,-10.2,2.9,.2,'dark','z','EngineFan',nc=1); b.box(s*12.4-.3,s*12.4+.3,6,7,-6,-2,pw,'EngineArm',nc=1)
            b.box(s*1.4,s*9.4,CY+3.1,CY+3.6,26,31.4,'paint_silver','TailWing',nc=1); b.ball(s*28.4,8.2,1.8,.6,'neon_red' if s<0 else 'neon_green',name='WingLight',nc=1)
            [b.cyl(s*4.6,1.5,z,3,1.1,'tyre','x','PlaneWheel',nc=1) for z in(1,4.4)]; b.box(s*4.4,s*4.9,1.5,7,2.2,3.2,'steel','PlaneLeg',nc=1)
        for i in range(4): b.box(-.35,.35,CY+4+2.6*i,CY+6.6+2.6*i,23.4+1.9*i,32.4+.4*i,(c,c,c2,c)[i],'Fin',nc=1)
        [b.cyl(x,1.2,-20.6,2.4,.7,'tyre','x','PlaneWheel',nc=1) for x in(-.8,.8)]; b.box(-.3,.3,1.2,6,-20.9,-20.3,'steel','PlaneLeg',nc=1); b.box(-2.6,2.6,CY+4.5,CY+4.7,zf+1,zb-1,'neon_white','CabinLight',nc=1,light=[16,.6])
        for r in range(rows):
            for x in(-2.85,-1.05,1.05,2.85): tseat(b,x,6.3,-10+5.2*r,('navy','teal')[r%2])
        for s in(-1,1): tseat(b,s*1.7,6.3,-21.6,'char')
        b.box(-2.1,2.1,7.3,8.5,-23.7,-22.9,'dark','PlaneDash',nc=1); b.box(-1.8,1.8,8.5,8.6,-23.6,-23,'neon_blue','PlaneDash',nc=1)
def tourboat(b,c='paint_white',c2='coral'):
    """Sea Star: 42 long, 13 wide, water at y 0, bow along -Z"""
    h=6.5
    with b.group('TripCar'):
        b.box(-h+.6,h-.6,-.9,.9,-12,19,'dark','TripBase',nc=1); b.box(-h+.5,h-.5,.9,1.1,-12,19.4,'deck','TourDeck',nc=1)
        for s in(-1,1): b.box(s*(h-.5),s*h,-1,3.4,-12,20,c,'Hull',nc=1); b.box(s*h,s*(h+.06),1.9,2.7,-12,20,c2,'HullStripe',nc=1); b.box(s*(h-.6),s*(h+.1),3.4,3.65,-12,20,'oakw','HullRail',nc=1)
        b.box(-h+.5,h-.5,-1,3.4,19.5,19.98,c,'Hull',nc=1)
        for i in range(5): q=h*(1-.19*i)-.05; z=-12-2*i; b.box(-q,q,-1+.35*i,3.4+.12*i,z-2,z,c,'Bow',nc=1); b.box(-q-.06,q+.06,1.9,2.7,z-1.95,z-.05,c2,'HullStripe',nc=1); b.box(-q-.05,q+.05,3.4+.12*i,3.6+.12*i,z-2.05,z,'oakw','HullRail',nc=1)
        for x in(-5.6,5.6):
            for z in(-7,1.5,10,18.6): b.box(x-.15,x+.15,1.1,10,z-.15,z+.15,'whiteboard','RoofPost',nc=1)
        b.box(-6.3,6.3,10,10.4,-8,19.6,c2,'SunRoof',nc=1); b.box(-5.6,5.6,10.4,10.7,-7,18.6,'whiteboard','SunRoof',nc=1); [b.ball(x,9.7,z,.5,'neon_amber',name='BoatLamp',nc=1,tag='DreamNight',**(dict(light=[16,.7]) if x>0 else {})) for x in(-5.4,5.4) for z in(-2.6,6,14.4)]
        b.box(-3,3,1.1,4.6,-10.6,-9.8,'oakw','Helm',nc=1); b.slope(-3,3,-10.8,4.6,-10,7,.12,'carglass','WindScreen',nc=1); b.cyl(0,4.6,-9.4,1.9,.18,'walnut','z','ShipWheel',nc=1); crewman(b,0,1.1,-7.9)
        for z in(-1.8,4.6,11):
            for s,f in((-1,'L'),(1,'R')): _bench(b,s*.06,z,f,c2)
        for s in(-1,1):
            with b.at(s*(h+.08),1.2+.0,4,'R' if s>0 else 'L'): b.sign(0,0,0,14,1.2,'SEA  STAR',st='paint_white',color='#d2553f',d=.04)
        b.cyl(0,13,17,.16,5.4,'whiteboard',name='FlagPole',nc=1); b.box(-.05,.05,13.6,15.4,17.1,20,'aqua','Flag',nc=1)
def _bench(b,x,z,f,c):
    with b.at(x,1.1,z,f):
        b.box(-3,3,0,1.6,-1.8,-.1,'oakw','Bench',nc=1); b.box(-3,3,1.6,3.9,-.4,0,c,'Bench',nc=1); [b.box(-2.9+2*i,-1.1+2*i,1.5,1.7,-1.7,-.35,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1) for i in range(3)]
def dolphin(b,i,s=1):
    with b.group('TripCar'):
        b.box(-.5*s,.5*s,-.4*s,.4*s,-1.5*s,1.5*s,'paint_silver','TripBase',nc=1,ua=dict(Car=i))
        for d,z,L in((1.5,-2.2,1),(2,-.9,1.7),(2.1,.7,1.7),(1.6,2.1,1.3),(1,3.2,1.1)): b.cyl(0,0,z*s,d*s,L*s,'sky','z','Dolphin',nc=1)
        b.ball(0,-.05*s,-2.9*s,1.4*s,'sky',name='Dolphin',nc=1); b.cyl(0,-.25*s,-3.7*s,.5*s,1.2*s,'sky','z','Dolphin',nc=1); b.box(-.7*s,.7*s,-1.06*s,-.7*s,-2.2*s,1.8*s,'whiteboard','Belly',nc=1); b.wedge(-.12*s,.12*s,.9*s,2*s,-.1*s,1.3*s,'sky','B','DolphinFin',nc=1)
        b.box(-1.6*s,1.6*s,-.12*s,.12*s,3.7*s,4.6*s,'sky','DolphinTail',nc=1); [b.box(q*.9*s,q*2*s,-.6*s,-.42*s,-1.3*s,-.4*s,'sky','DolphinFin',nc=1) for q in(-1,1)]; [b.ball(q*.62*s,.18*s,-3*s,.24*s,'black',name='Eye',nc=1) for q in(-1,1)]
def gull(b,i):
    with b.group('TripCar'):
        b.box(-.3,.3,-.25,.25,-1,1,'whiteboard','TripBase',nc=1,ua=dict(Car=i)); b.ball(0,.15,-1.15,.62,'whiteboard',name='Gull',nc=1); b.box(-.1,.1,0,.18,-1.75,-1.35,'orange','Beak',nc=1); b.box(-.25,.25,-.05,.08,1,1.7,'lightgrey','Gull',nc=1)
        for s in(-1,1): b.add([s*1.1,.35,-.1],[1.9,.1,.9],'whiteboard','Block',[[math.cos(.3),-s*math.sin(.3),0],[s*math.sin(.3),math.cos(.3),0],[0,0,1]],'Wing',nc=1); b.add([s*2.5,.5,.05],[1.2,.08,.7],'lightgrey','Block',[[math.cos(.12),s*math.sin(.12),0],[-s*math.sin(.12),math.cos(.12),0],[0,0,1]],'Wing',nc=1)
PAD=(846,.5,275)
HELI=[(846,.5,275,0,16),(846,18,275,9),(836,36,262,16),(770,64,246,30),(670,88,204,40),(560,104,122,40),(500,112,40,38),(488,114,-30,38),(500,110,-120,40),(546,102,-230,40),(596,98,-340,40),(650,94,-450,40),(740,86,-540,40),(850,76,-555,40),(948,66,-480,40),(985,58,-350,40),(1008,54,-215,40),(1080,68,-190,40),(1180,92,-186,38),(1276,100,-130,36),(1290,98,-40,38),(1230,90,40,40),(1120,74,90,40),(1010,60,130,38),(936,50,190,34),(898,42,236,24),(880,34,268,15),(862,27,280,10),(848,21,277,8),(846,12,275,7)]
HSAY='3:Welcome to the Sky Tour! Up we go in a moment.|32:Look, the Sky Needle!|44:Under us: the stadium.|57:The beach is full of people today.|68:Hello, lighthouse!|86:Back to the helipad. Jump to get off.'
def heli(b,c='coral',c2='whiteboard'):
    """a round friendly sightseeing helicopter: 6 seats, big windows, skids. y 0 = ground, nose along -Z"""
    with b.group('TripCar'):
        b.box(-2.6,2.6,1.9,2.3,-5,5,'dark','TripBase',nc=1); b.box(-3,3,1.6,1.95,-5,5,c,'HeliBelly',nc=1)
        for s in(-1,1): b.box(s*2.8,s*3.1,1.9,4,-5,5,c,'HeliSide',nc=1); b.box(s*2.88,s*3,4,7.4,-5,5,'carglass','HeliGlass',nc=1); [b.box(s*2.8,s*3.12,4,7.4,z-.15,z+.15,c2,'HeliPost',nc=1) for z in(-4.9,-1.6,1.7,4.9)]; b.cyl(s*3,.25,-.4,.4,13,'steel','z','Skid',nc=1); [b.box(s*2.8-.12,s*2.8+.12,.3,1.8,z-.12,z+.12,'steel','SkidLeg',nc=1) for z in(-3.4,3.4)]
        b.box(-3.05,3.05,7.4,8,-5,5.4,c,'HeliRoof',nc=1); b.ball(0,4.2,-5,5.6,'carglass',name='HeliNose',nc=1); b.box(-3,3,1.95,3.3,-5.6,-5,c,'HeliNoseTrim',nc=1); b.box(-3.05,3.05,1.9,7.4,4.9,5.4,c,'HeliBack',nc=1)
        for i,(d,L) in enumerate(((3.6,3),(2.6,3.4),(1.7,4.6),(1.1,4.6))): z=5.4+sum((3,3.4,4.6,4.6)[:i])+L/2; b.cyl(0,6.1+.12*i,z,d,L+.1,(c,c2,c,c)[i],'z','HeliTail',nc=1)
        b.box(-.15,.15,5.6,10.6,19.4,21.4,c2,'HeliFin',nc=1); b.box(-2.4,2.4,6.4,6.6,17.6,19,c2,'HeliFin',nc=1); b.cyl(0,8.9,.4,.6,2,'steel',name='RotorMast',nc=1); b.box(-1.6,1.6,8,8.6,-1.4,2.6,c2,'HeliRoof',nc=1)
        with b.group('Rotor'): b.cyl(0,10,.4,1.6,.4,'dark',name='RotorHub',nc=1); b.box(-14,14,9.95,10.1,-.2,1,'dark','Blade',nc=1); b.box(-.6,.6,9.93,10.08,-13.6,14.4,'dark','Blade',nc=1)
        for x in(-1.4,1.4): tseat(b,x,2.3,-3,'char'); tseat(b,x,2.3,.2,'navy'); tseat(b,x,2.3,3.4,'navy')
        b.box(-2.4,2.4,2.3,4.2,-5,-4.4,'dark','HeliDash',nc=1); b.ball(0,1.6,-5.4,.7,'neon_white',name='HeliLamp',nc=1)
        for s in(-1,1):
            with b.at(s*3.12,3,1.8,'R' if s>0 else 'L'): b.sign(0,0,0,5.4,1.1,'SKY TOUR',st=c,color='#ffffff',d=.04)
def rides(b):
    b.start=(640,250)
    with b.group('SkyTrain'):
        at=(STOPS[0][0],RAILH,RAILZ); start(b,at,[(p[0]+at[0],p[1],p[2]+at[2],*p[3:]) for p in RAIL],Back=True,Title='Sky Train',Names='|'.join(n for _,n in STOPS),Vehicle='train')
        for i,e in((0,-1),(1,0),(2,1)):
            with b.at(at[0]+24-24*i,at[1],at[2],'R'): traincar(b,e,('aqua','coral','aqua')[i])
    with b.group('DreamPlane'):
        start(b,GATE,AIR,Loop=True,Title='Dream Air',Names='Dream Bay Airport',Say=SAY,Bank=75,Vehicle='plane')
        with b.at(*GATE,'L'): plane(b)
    with b.group('SkyTour'):
        start(b,PAD,HELI,sea=True,Loop=True,Title='Sky Tour',Names='Helipad',Say=HSAY,Flat=True,Bank=9,Vehicle='heli')
        T=trip.Trip(HELI,loop=True); d=T.soft(0)
        with b.at(*PAD,turn=math.degrees(math.atan2(-d[0],-d[2]))): heli(b)
    with b.group('TourBoat'):
        start(b,SEAT,BOAT,Loop=True,Title='Sea Star',Names='The Pier',Say=BSAY,Bank=-6,Vehicle='boat')
        with b.at(*SEAT,'R'): tourboat(b)
    for n,P,K,mk in(('Dolphins',DOLPHIN,3,dolphin),('Gulls',GULLS,4,gull)):
        T=trip.Trip(P,loop=True)
        with b.group(n):
            p=P[0]; at=(round(p[0],2),p[1],round(p[2],2)); S=9 if n=='Dolphins' else round(T.length/K,2); start(b,at,P,sea=True,Loop=True,Vehicle='animal',Bank=0 if n=='Dolphins' else 40,Spread=S)
            for i in range(K):                                                             # every one at its own place along the route
                q=T.at(-S*i); d=T.flat(-S*i); o=(i-(K-1)/2)*4.2 if n=='Dolphins' else 0
                with b.at(q[0]+o*d[2],q[1]+(0 if n=='Dolphins' else 2.5*(i%2)),q[2]-o*d[0],turn=math.degrees(math.atan2(-d[0],-d[2]))): mk(b,i)
