"""Things for an airport: suitcases, desks, scanners, the round bag belt, waiting lines, stairs on wheels."""
from common import *
from furniture import *
from props import *
N=dict(nc=1); NQ=dict(nc=1,noq=1)
SHADE={'coral':'#cc6455','teal':'#2c7b79','mustard':'#bd9338','purple':'#6b52a0','navy':'#263550','lime':'#8fb83a','petal_pink':'#d997ab','oakw':'#9c7c52','grey':'#777c80'}
def suitcase(b,x,z,c,y=0,h=2.4,use=False,lite=False):
    """a hard case with ribs, corners, wheels and a handle"""
    w,d=.72,.42; k=SHADE.get(c); T=dict(use='take',ua=dict(Item='Suitcase')) if use else {}
    with b.group('Suitcase'):
        b.box(x-w,x+w,y+.2,y+h,z-d,z+d,c,'Case',nc=1,**T)
        if lite:
            b.box(x-w-.03,x+w+.03,y+.2+(h-.2)*.46,y+.2+(h-.2)*.54,z-d-.03,z+d+.03,c,'CaseRib',**NQ,hx=k); b.box(x-.3,x+.3,y+h,y+h+.16,z-.07,z+.07,'dark','CaseHandle',**N); return
        for u in(-.42,-.14,.14,.42): b.box(x+u-.06,x+u+.06,y+.34,y+h-.14,z-d-.045,z+d+.045,c,'CaseRib',**NQ,hx=k)
        b.box(x-w-.02,x+w+.02,y+.18,y+h+.02,z-.045,z+.045,'dark','CaseZip',**NQ)
        for u in(-1,1):
            for v in(-1,1): b.ball(x+u*(w-.12),y+h-.1,z+v*(d-.12),.3,c,name='CaseCorner',**NQ,hx=k); b.cyl(x+u*(w-.16),y+.1,z+v*(d-.12),.2,.1,'rubber','x','CaseWheel',**NQ)
        for u in(-.3,.3): b.rod((x+u,y+h,z+.2),(x+u,y+h+.78,z+.2),.06,'steel','CaseHandle',**NQ)
        b.box(x-.38,x+.38,y+h+.74,y+h+.9,z+.13,z+.27,'dark','CaseHandle',**N); b.box(x-.24,x+.24,y+h+.02,y+h+.12,z-.24,z-.1,'dark','CaseGrip',**NQ)
        b.box(x+w-.1,x+w+.05,y+h*.66,y+h*.8,z-.1,z+.1,'petal_yellow','CaseTag',**NQ)
def checkin(b,n,name):
    """desk with a bag belt. origin: middle of the desk's back edge"""
    with b.group('CheckIn'):
        b.box(-3.6,1.2,.35,3.36,-1.5,-.05,'whiteboard','Desk'); b.box(-3.5,1.1,0,.35,-1.3,-.1,'dark','DeskPlinth'); b.box(-3.85,1.45,3.36,3.6,-1.95,.2,'marble','DeskTop')
        b.box(-3.55,1.15,.75,2.95,-1.6,-1.5,'aqua','DeskPanel',nc=1); [b.box(-3.55+.94*i-.02,-3.55+.94*i+.02,.75,2.95,-1.63,-1.6,'whiteboard','DeskLine',**NQ) for i in range(1,5)]; b.box(-3.6,1.2,3.02,3.12,-1.64,-1.5,'neon_white','DeskGlow',**NQ); b.box(-3.6,1.2,.35,.62,-1.58,-1.5,'steel','KickPlate',**NQ)
        b.box(-3.85,-2.9,3.6,4.3,-1.9,-1.75,'glass_rail','DeskScreen',**N)
        # the scale and the belt that takes the case away through the flaps
        b.box(1.4,3.8,0,.94,-2.6,3.4,'steel','BagScale'); b.box(1.62,3.58,.94,1.06,-2.5,3.4,'dark','BagBelt',nc=1); [b.box(*q,.94,1.42,-2.6,3.4,'zinc','BeltSide',**N) for q in((1.4,1.6),(3.6,3.8))]; [b.cyl(2.6,.96,z,.16,1.96,'steel','x','BeltRoller',**NQ) for z in(-2.5,.4)]
        [b.box(1.62,3.58,1.055,1.075,z-.03,z+.03,'zinc_dark','BeltJoint',**NQ) for z in(-1.8,-1.0,-.2,1.2,2.0,2.8)]
        b.box(1.42,3.78,1.41,1.52,2.69,3.41,'zinc','FlapFrame',**N); [b.box(*q,1.42,4.3,2.7,3.4,'whiteboard','FlapFrame',**N) for q in((1.4,1.62),(3.58,3.8))]; b.box(1.4,3.8,4.3,4.7,2.7,3.4,'whiteboard','FlapFrame',**N); [b.box(1.64+.325*i,1.64+.325*i+.3,1.1,4.3,2.95+.03*(i%2),3.0+.03*(i%2),'dark','BagFlap',**NQ) for i in range(6)]
        b.rod((1.5,.94,-2.5),(1.5,3.1,-2.5),.12,'steel','ScalePole',**NQ); b.box(1.2,1.8,3.05,3.5,-2.62,-2.4,'dark','ScaleScreen',**N); b.sign(1.5,3.27,-2.625,.5,.26,'18 kg',st='screen',color='#6dff8f',d=.03)
        # on the desk
        b.box(-2.3,-.5,3.95,5.0,-.72,-.6,'dark','Monitor',nc=1); b.box(-2.2,-.6,4.04,4.92,-.6,-.57,'screen','MonitorScreen',**NQ); b.box(-1.5,-1.3,3.6,4.1,-.74,-.62,'dark','MonitorStand',**NQ); b.box(-1.8,-1.0,3.6,3.65,-.9,-.45,'dark','MonitorFoot',**NQ); b.box(-2.1,-.7,3.6,3.66,-.42,.0,'grey','Keyboard',**NQ)
        b.box(.1,.9,3.6,4.05,-.95,-.2,'char','TicketPrinter',**N); b.box(.22,.78,4.02,4.3,-.9,-.86,'whiteboard','Ticket',**NQ,R=turn3(-18)); b.box(-1.3,-.1,3.6,3.68,-1.75,-1.05,'aqua','CheckInButton',nc=1,use='checkin',ua=dict(What='Check-in desk '+str(n))); b.cyl(-.7,3.7,-1.4,.42,.06,'neon_green',name='ButtonLight',**NQ)
        b.box(-2.7,-1.7,3.6,3.62,-1.7,-1.1,'whiteboard','Leaflet',**NQ); b.cyl(-3.3,3.78,-.8,.3,.36,'teal',name='PenCup',**NQ); [b.rod((-3.3,3.8,-.8),(-3.3+u,4.25,-.8+v),.05,q,'Pen',**NQ) for u,v,q in((.08,.05,'red'),(-.09,.03,'blue'))]
        # the sign above
        b.box(-3.7,3.7,8.3,10.3,1.15,1.5,'navyp','DeskSign',nc=1); [b.box(-3.8,3.8,y,y+.12,1.08,1.56,'steel','SignFrame',**NQ) for y in(8.2,10.28)]; b.box(-3.55,-2.05,8.5,10.1,1.08,1.15,'petal_yellow','DeskNumber',**N); b.sign(-2.8,9.3,1.08,1.3,1.4,str(n),st='petal_yellow',color='#2c3e5c',d=.03); b.sign(.8,9.3,1.14,5.2,1.3,name,st='navyp',color='#ffffff',d=.04); [b.rod((x,10.3,1.35),(x,18,1.35),.1,'steel','Rod',**NQ) for x in(-3,3)]
        suitcase(b,2.6,1.6,('coral','teal','mustard','purple')[n%4],1.06)
def seatrow(b,n=5,c='navy'):
    """seats on one long bar, as in every airport"""
    hx={'navy':'#2a3950','coral':'#c95f50'}.get(c)
    with b.group('AirportSeats'):
        w=n*2.2; b.box(-w/2,w/2,1.05,1.3,-1.35,-1,'steel','SeatBar')
        for x in(-w/2+1.1,0,w/2-1.1) if n>3 else(-w/2+.9,w/2-.9): b.rod((x,1.1,-1.18),(x,.12,-1.18),.22,'steel','SeatLeg',**N); b.box(x-.12,x+.12,0,.14,-2.1,-.3,'steel','SeatFoot',**N)
        for i in range(n):
            x=-w/2+2.2*i+1.1; b.seat(x-.94,x+.94,1.42,1.7,-2,-.3,c); b.cyl(x,1.56,-2,.28,1.88,c,'x','SeatEdge',**NQ); b.slope(x-.94,x+.94,-.35,1.7,.1,3.95,.24,c,'SeatBack',nc=1); b.slope(x-.7,x+.7,-.5,1.95,-.12,3.7,.1,c,'BackPad',nc=1,noq=1,hx=hx); b.box(x-.12,x+.12,1.28,1.5,-1.4,-.9,'steel','SeatFix',**NQ)
        for i in range(n+1): x=-w/2+2.2*i; b.box(x-.09,x+.09,2.38,2.52,-1.75,-.1,'dark','ArmTop',**NQ); b.box(x-.05,x+.05,1.2,2.38,-1.0,-.8,'steel','ArmPost',**NQ)
def scanner(b):
    """walk-through arch that says beep"""
    with b.group('Scanner'):
        for s in(-1,1):
            b.box(s*1.95,s*2.6,0,8.4,-.8,.8,'whiteboard','ScanSide'); b.box(s*1.88,s*2.67,0,.5,-.9,.9,'zinc_dark','ScanFoot'); b.box(s*1.9,s*1.95,.6,8.2,-.5,.5,'aqua','ScanPanel',**NQ); b.cyl(s*2.27,4.45,-.8,.3,7.9,'whiteboard',name='ScanEdge',**NQ); b.box(s*2.2,s*2.34,1.2,7.6,-.98,-.93,'neon_blue','ScanStrip',**NQ)
        b.box(-2.6,2.6,8.4,9.4,-.8,.8,'whiteboard','ScanTop'); b.box(-2.7,2.7,9.36,9.52,-.9,.9,'zinc','ScanCap',**NQ); b.box(-1.6,1.6,8.62,9.12,-.88,-.8,'neon_green','ScanLight',nc=1,use='scanner'); [b.box(-1.75,1.75,y,y+.08,-.92,-.8,'dark','ScanFrame',**NQ) for y in(8.52,9.14)]
        b.box(-1.86,1.86,0,.05,-1.4,1.4,'aqua','ScanFloor',nc=1); [b.box(s*.28,s*.75,.05,.065,-.55,.55,'whiteboard','FootMark',**NQ) for s in(-1,1)]
def xray(b):
    """bag scanner with a belt; bags travel through it"""
    with b.group('BagScanner'):
        b.box(-1.5,1.5,.5,2.36,-9,9,'grey','BeltBody'); [b.box(-1.3,1.3,0,.5,z-.5,z+.5,'zinc_dark','BeltFoot') for z in(-8,-3.2,3.2,8)]; b.box(-1.3,1.3,2.36,2.5,-9,9,'dark','BagBelt',use='conveyor',ua=dict(Speed=3)); [b.box(s*1.3,s*1.55,2.3,2.72,-9,9,'steel','BeltSide',**N) for s in(-1,1)]; [b.cyl(0,2.3,s*9,.42,2.9,'steel','x','BeltRoller',**N) for s in(-1,1)]
        b.box(-1.95,1.95,2.72,6.2,-2.6,2.6,'navyp','XRay',nc=1); b.box(-1.6,1.6,6.2,6.6,-2.3,2.3,'navyp','XRayTop',**N); b.box(-1.98,1.98,4.8,5.3,-2.62,2.62,'aqua','XRayStripe',**N); [b.box(s*1.96,s*2.02,3.1,4.5,-1.4,1.4,'steel','XRayDoor',**NQ) for s in(-1,1)]
        for z in(-2.62,2.62): b.box(-1.5,1.5,5.4,5.7,z-.06,z+.06,'dark','XRayMouth',**NQ); [b.box(-1.3+.45*i,-.9+.45*i,2.56,5.4,z-.04+.02*(i%2),z+.04+.02*(i%2),'dark','XRayCurtain',**N) for i in range(6)]
        b.rod((2.1,0,-1.2),(2.1,4.6,-1.2),.16,'steel','ScreenPole',**N); b.box(2.05,2.25,4.3,6.1,-2.5,.1,'dark','Monitor',**N); b.box(2.25,2.28,4.42,5.98,-2.38,-.02,'sky','BagPicture',**NQ); b.box(2.28,2.3,4.7,5.6,-1.9,-.5,'orange','BagPicture',**NQ); b.box(2.3,2.32,5.1,5.3,-1.6,-.8,'blue','BagPicture',**NQ)
        for i,z in enumerate((-7,-4.6,5,7.6)):
            b.box(-1.0,1.0,2.5,2.6,z-.75,z+.75,'zinc','Tray',**N); [b.box(*q,2.6,2.9,*r,'zinc','TrayEdge',**NQ) for q,r in(((-1.0,1.0),(z-.75,z-.68)),((-1.0,1.0),(z+.68,z+.75)),((-1.0,-.93),(z-.68,z+.68)),((.93,1.0),(z-.68,z+.68)))]; suitcase(b,0,z,('coral','teal','mustard','purple')[i],2.55,1.7,lite=True)
BELT=dict(HX=11.4,HZ=3.5)
def beltway(s,hx=BELT['HX'],hz=BELT['HZ']):
    """a point on the belt: two straight sides and two round ends. Gives x, z and the way it turns (degrees); the same sums stand in Machines.luau"""
    L=hx-hz; c=math.pi*hz; u=s%(4*L+2*c)
    if u<2*L: return -L+u,-hz,0.
    u-=2*L
    if u<c: a=u/hz; return L+hz*math.sin(a),-hz*math.cos(a),math.degrees(a)
    u-=c
    if u<2*L: return L-u,hz,180.
    u-=2*L; a=u/hz; return -L-hz*math.sin(a),hz*math.cos(a),180+math.degrees(a)
def carousel_(b):
    """bag carousel with round ends: the scripts move the bags and the plates round it"""
    hx,hz=BELT['HX'],BELT['HZ']; L=hx-hz; R=hz+1.7; full=4*L+2*math.pi*hz
    with b.group('BagCarousel'):
        b.box(-L,L,.4,1.62,-R,R,'steel','CarouselBody'); [b.cyl(s*L,1.01,0,2*R,1.22,'steel',name='CarouselBody') for s in(-1,1)]; b.box(-L,L,0,.4,-R+.4,R-.4,'dark','CarouselFoot'); [b.cyl(s*L,.2,0,2*R-.8,.4,'dark',name='CarouselFoot') for s in(-1,1)]
        b.box(-L,L,1.6,1.7,-R,R,'whiteboard','CarouselRim',nc=1); [b.cyl(s*L,1.65,0,2*R+.04,.1,'whiteboard',name='CarouselRim',nc=1) for s in(-1,1)]; b.box(-L,L,1.66,1.74,-R+.22,R-.22,'rubber','CarouselBelt',nc=1); [b.cyl(s*L,1.70,0,2*R-.44,.08,'rubber',name='CarouselBelt',nc=1) for s in(-1,1)]
        n=26
        for i in range(n):
            x,z,t=beltway(full*i/n)
            with b.group('BeltPlate'),b.at(x,0,z,turn=-t): b.box(-.98,.98,1.74,1.79,-1.42,1.42,'char' if i%2 else 'rubber','BeltSlat',**NQ)
        r=hz-1.72; b.box(-L,L,1.7,3.6,-r,r,'whiteboard','CarouselMiddle'); [b.cyl(s*L,2.65,0,2*r,1.9,'whiteboard',name='CarouselMiddle') for s in(-1,1)]; b.box(-L,L,2.9,3.3,-r-.03,r+.03,'aqua','CarouselStripe',**NQ); [b.cyl(s*L,3.1,0,2*r+.06,.4,'aqua',name='CarouselStripe',**NQ) for s in(-1,1)]; b.box(-L,L,3.6,3.72,-r-.08,r+.08,'marble','MiddleTop',**N); [b.cyl(s*L,3.66,0,2*r+.16,.12,'marble',name='MiddleTop',**N) for s in(-1,1)]
        with b.at(0,3.7,0):
            b.rod((0,0,0),(0,3.4,0),.4,'steel','ScreenPole',**N); b.box(-3.2,3.2,3.2,5.6,-.3,.3,'dark','BagScreen',nc=1)
            for q in('F','B'):
                with b.at(face=q): b.box(-3.05,3.05,3.35,5.45,-.33,-.3,'screen','BagScreenFace',**NQ); b.sign(-.4,4.8,-.335,5,.95,'DREAM AIR',st='screen',color='#ffd75e',d=.02); b.sign(0,3.85,-.335,5.6,.7,'From: everywhere',st='screen',color='#ffffff',d=.02); b.box(2.2,2.9,4.45,5.15,-.35,-.33,'petal_yellow','BagNumber',**NQ)
        for s in(-1,1):
            with b.at(s*(L-.6),3.72,0): b.box(-1.5,1.5,0,.7,-.7,.7,'aqua','PlantBox',**N); [b.oval(-1+.5*j,1.0+.12*(j%2),0,.8,1.0,.9,'leaf' if j%2 else 'leaf2','Leaf',**{}) for j in range(5)]
        b.spot(-.2,.2,1.78,1.85,-.2,.2,'BagCentre',use='bagbelt',ua=dict(HX=hx,HZ=hz))
        for i in range(9):
            x,z,t=beltway(full*(i+.35*(i%3==1))/9); c=('coral','teal','mustard','purple','navy','lime','petal_pink','oakw','grey')[i]; k=SHADE[c]
            with b.group('Bag'),b.at(x,0,z,turn=-t+(12,-8,5)[i%3]):
                if i%4==3: b.cyl(0,2.32,0,1.06,2.0,c,'x','Case',nc=1); [b.cyl(u,2.32,0,1.1,.1,c,'x','CaseRib',**NQ,hx=k) for u in(-.6,.6)]; [b.cyl(s*1.0,2.32,0,.9,.06,c,'x','CaseEnd',**NQ,hx=k) for s in(-1,1)]; b.box(-.4,.4,2.84,3.0,-.08,.08,'dark','CaseHandle',**N)
                else:
                    h=(1.0,1.25,1.1)[i%3]; b.box(-1.0,1.0,1.8,1.8+h,-.66,.66,c,'Case',nc=1); [b.box(u-.05,u+.05,1.86,1.84+h,-.7,.7,c,'CaseRib',**NQ,hx=k) for u in(-.6,-.2,.2,.6)]; b.box(-1.02,1.02,1.8+h*.47,1.8+h*.53,-.68,.68,'dark','CaseZip',**NQ); b.box(-.35,.35,1.8+h*.4,1.8+h*.6,-.86,-.74,'dark','CaseHandle',**N); [b.cyl(1.04,2.0,s*.45,.2,.1,'rubber','x','CaseWheel',**NQ) for s in(-1,1)]; b.box(-.98,-.72,1.8+h,1.86+h,-.4,.1,'petal_yellow','CaseTag',**NQ)
def trolley(b):
    """bag trolley: a frame on three wheels, a basket and a push bar"""
    with b.group('Trolley'):
        for s in(-1,1): b.rod((s*1.2,.5,1.6),(s*.7,.5,-1.7),.12,'steel','Trolley',**N); b.rod((s*1.2,.5,1.6),(s*1.2,3.2,2.1),.12,'steel','Trolley',**N); b.cyl(s*1.2,.25,1.5,.5,.18,'rubber','x','TrolleyWheel',**N)
        b.cyl(0,.25,-1.5,.5,.18,'rubber','x','TrolleyWheel',**N); [b.box(-1.1+.12*i,1.1-.12*i,.5,.58,1.3-.7*i,1.5-.7*i,'steel','TrolleySlat',**NQ) for i in range(5)]; b.rod((-1.3,3.2,2.1),(1.3,3.2,2.1),.2,'coral','TrolleyBar',**N)
        b.box(-1.15,1.15,2.3,2.36,1.2,1.95,'steel','TrolleyShelf',**N); b.rod((-1.1,2.8,1.15),(1.1,2.8,1.15),.08,'steel','Trolley',**NQ); [b.rod((s*1.1,2.8,1.15),(s*1.2,2.9,2.0),.08,'steel','Trolley',**NQ) for s in(-1,1)]; b.box(-1,1,.95,2.1,1.72,1.76,'aqua','TrolleyAd',**NQ)
def barrier(b,pts,c='aqua'):
    """a waiting line: poles with a belt between them. pts: (x,z) corners"""
    with b.group('WaitingLine'):
        for x,z in pts: b.cyl(x,.05,z,1.1,.1,'zinc_dark',name='PoleFoot',**N); b.cyl(x,1.75,z,.2,3.4,'steel',name='BeltPole',nc=1); b.cyl(x,3.45,z,.32,.42,'dark',name='BeltHead',**N)
        for (x0,z0),(x1,z1) in zip(pts,pts[1:]): b.beam((x0,3.42,z0),(x1,3.42,z1),.03,.2,c,'BeltBand',**NQ)
def airstairs(b,h=6.2):
    """stairs on wheels up to the door of the plane"""
    with b.group('AirStairs'):
        n=6
        for i in range(n): b.box(-2.2,2.2,0,1.03*(i+1),1.5*i,1.5*(i+1),'whiteboard','AirStep'); b.box(-2.05,2.05,1.03*(i+1),1.03*(i+1)+.03,1.5*i+.06,1.5*(i+1),'rubber','StepMat',**NQ); b.box(-2.2,2.2,1.03*(i+1)-.1,1.03*(i+1)+.045,1.5*i-.03,1.5*i+.08,'yellow','StepEdge',**NQ)
        b.box(-2.2,2.2,0,h,9,13,'whiteboard','AirLanding',use='airstairs',ua=dict(Trip='DreamPlane')); b.box(-2.05,2.05,h,h+.03,9.05,12.95,'rubber','StepMat',**NQ)
        for s in(-1,1):
            b.shape([s*2.21,0,0],[0,0,1],[0,1,0],[(0,0),(9,0)],[(0,.6),(9,h-.2)],.06,'aqua','AirSide',s,noq=1); b.box(s*2.2,s*2.27,0,h-.1,9,13,'aqua','AirSide',**NQ)
            b.rod((s*2.3,3.2,.1),(s*2.3,h+3.2,9.05),.16,'steel','AirRail',**N); b.rod((s*2.3,1.75,.1),(s*2.3,h+1.75,9.05),.1,'steel','AirRail',**NQ); b.rod((s*2.3,h+3.2,9.05),(s*2.3,h+3.2,12.9),.16,'steel','AirRail',**N); b.rod((s*2.3,h+1.75,9.05),(s*2.3,h+1.75,12.9),.1,'steel','AirRail',**NQ)
            for z in(.1,3.1,6.1,9.05,11,12.9): y=0 if z<.2 else(h if z>9 else h*z/9.05); b.rod((s*2.3,y,z),(s*2.3,y+3.2,z),.12,'steel','AirPost',**N)
            b.box(s*2.2,s*2.35,h,h+3,9,13,'white','FenceBlock',tr=1,noq=1)
            for z in(1.6,10.8): b.cyl(s*2.5,.75,z,1.5,.5,'tyre','x','StairWheel',**N); b.cyl(s*2.77,.75,z,.8,.06,'steel','x','StairRim',**NQ)
        b.box(-2.4,2.4,.5,.9,12.9,13.4,'zinc_dark','Bumper',**N); [b.box(-2.4+.8*i,-2+.8*i,.5,.9,13.4,13.43,'yellow','BumperStripe',**NQ) for i in range(6)]
def gatedesk(b,**use):
    """the desk at the gate"""
    with b.group('GateDesk'):
        b.box(-3,3,.35,3.36,-1.5,-.05,'whiteboard','Desk'); b.box(-2.9,2.9,0,.35,-1.3,-.1,'dark','DeskPlinth'); b.box(-3.25,3.25,3.36,3.6,-1.95,.2,'marble','DeskTop'); b.box(-2.95,2.95,.75,2.95,-1.6,-1.5,'aqua','DeskPanel',nc=1); [b.box(-2.95+.98*i-.02,-2.95+.98*i+.02,.75,2.95,-1.63,-1.6,'whiteboard','DeskLine',**NQ) for i in range(1,6)]; b.box(-3,3,3.02,3.12,-1.64,-1.5,'neon_white','DeskGlow',**NQ)
        b.box(-.6,.6,3.6,3.72,-1.4,-.6,'aqua','GateButton',nc=1,**use); b.cyl(0,3.74,-1,.44,.06,'neon_green',name='ButtonLight',**NQ); b.box(1.2,2.9,3.95,5,-.62,-.5,'dark','Monitor',**N); b.box(1.3,2.8,4.05,4.9,-.5,-.47,'screen','MonitorScreen',**NQ); b.box(1.95,2.15,3.6,4.1,-.64,-.52,'dark','MonitorStand',**NQ); b.box(1.4,2.7,3.6,3.66,-.35,.05,'grey','Keyboard',**NQ)
        b.box(-2.6,-1.8,3.6,4.1,-1.5,-.8,'char','TicketReader',**N); b.box(-2.5,-1.9,4.1,4.13,-1.4,-1.0,'neon_blue','ReaderGlass',**NQ); b.rod((-1.2,3.6,-.5),(-1.35,4.5,-.7),.06,'dark','Microphone',**NQ); b.ball(-1.36,4.55,-.72,.2,'dark',name='Microphone',**NQ)
def slot(b,w,h,text,y,c='#ffffff',st='navyp',ic=None):
    """a big hanging direction sign with a glowing edge. origin: the wall behind it"""
    b.box(-w/2,w/2,y-h/2,y+h/2,-.3,0,st,'WaySign',**N); [b.box(-w/2-.06,w/2+.06,v,v+.1,-.36,.02,'steel','SignFrame',**NQ) for v in(y-h/2-.06,y+h/2-.04)]; b.sign(0,y,-.3,w*.94,h*.8,text,st=st,color=c,d=.03)
