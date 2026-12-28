"""More original furniture and street things. Origin: floor, middle of the back edge, front looks along -Z (unless it says centre)."""
from furniture import *
from kit import STY, turn3, tint, unit, sub
import random
def npc(b,x,z,face,name,role,lines,shirt='#3a9a98',pants='#2f3237',pose='stand',y=0):
    """a person who lives here: appears when players are near"""
    with b.at(x,y,z,face): b.spot(-.5,.5,0,.1,-.5,.5,'PersonSpot',use='npc',ua=dict(Name=name,Role=role,Lines='|'.join(lines),Shirt=shirt,Pants=pants,Pose=pose))
# ---------------------------------------------------------------- school
def schair(b,c='teal'):
    b.seat(-.7,.7,1.27,1.42,-1.45,-.1,c); roll(b,-.7,.7,1.34,-1.46,.15,c); b.add([0,2.42,-.06],[1.4,1.1,.12],c,R=turn3(7,0,0),name='Back'); roll(b,-.7,.7,2.96,.01,.13,c)
    for s in(-1,1): b.rod((s*.72,0,-1.5),(s*.56,1.28,-1.25),.1,'steel','Leg',nc=1); b.rod((s*.72,0,.1),(s*.56,2.5,-.06),.1,'steel','Leg',nc=1)
def sdesk(b,c='teal',i=0):
    """centre of the desk; the student looks along -Z"""
    with b.group('SchoolDesk'):
        b.box(-1.5,1.5,2.33,2.45,-.9,.6,'oakw','Top'); b.box(-1.52,1.52,2.30,2.41,.6,.65,c,'TopEdge',nc=1); b.box(-1.2,1.2,1.95,2.05,-.7,.4,'lightgrey','DeskShelf',nc=1)
        for s in(-1,1): b.rod((s*1.42,0,-.8),(s*1.3,2.33,-.62),.12,'steel','Leg'); b.rod((s*1.42,0,.55),(s*1.3,2.33,.38),.12,'steel','Leg'); b.box(s*1.2,s*1.36,1.95,2.33,-.6,.36,'steel','DeskSide',nc=1)
        if i%3==0: b.box(-.72,-.04,2.45,2.47,-.5,.02,'white','Pages',nc=1); b.box(-.02,.66,2.45,2.47,-.5,.02,'white','Pages',nc=1); b.box(-.78,.72,2.44,2.455,-.54,.06,('book1','book2','mustard')[i%4%3],'Book',nc=1); [b.box(-.62,-.14,2.47,2.475,-.4+.12*q,-.36+.12*q,'grey','Lines',nc=1) for q in range(3)]
        elif i%3==1: b.box(.3,1.1,2.45,2.63,-.6,-.35,('pink','blue','lime')[i%5%3],'PencilCase',nc=1); b.rod((-.5,2.48,-.3),(.05,2.48,-.1),.05,'yellow','Pencil',nc=1); b.box(-.9,-.2,2.45,2.5,-.2,.35,('teal','red','blue')[i%3],'Notebook',nc=1)
        else: b.cyl(1.1,2.66,-.55,.2,.42,('aqua','coral')[i%2],name='WaterBottle',nc=1); b.box(-.8,.0,2.45,2.47,-.4,.2,'white','Paper',nc=1)
        with b.at(0,0,2): schair(b,c)
def tdesk(b,c='walnut'):
    """teacher's desk, centre; teacher sits at +Z side looking along -Z"""
    r=luck(b,61); N=dict(nc=1); hx=STY[c]['hex']
    with b.group('TeacherDesk'):
        b.box(-3,3,2.45,2.62,-1.2,1.2,c,'Top'); b.box(-3.06,3.06,2.42,2.56,-1.26,1.26,c,'TopEdge',hx=tint(hx,.86),**N); b.box(-3,-1.6,.12,2.45,-1.1,1.1,c); b.box(2.8,3,0,2.45,-1.1,1.1,c); b.box(-1.6,2.8,.8,2.45,-1.05,-.9,c); b.box(-2.94,-1.66,0,.12,-1.0,1.0,'dark','Plinth',**N)
        [b.box(-1.55+1.09*i+.06,-1.55+1.09*(i+1)-.06,.95,2.3,-1.1,-1.05,c,'DeskPanel',hx=tint(hx,1.14),**N) for i in range(4)]; [b.box(-2.94,-1.66,.22+.74*i,.88+.74*i,1.1,1.16,c,'Drawer',hx=tint(hx,1.16),**N) for i in range(3)]; [b.box(-2.55,-2.05,.55+.74*i,.63+.74*i,1.16,1.24,'brass','DrawerHandle',**N) for i in range(3)]
        b.oval(2,2.88,-.4,.52,.5,.52,'red','Apple'); b.rod((2,3.08,-.4),(2.04,3.26,-.4),.05,'trunk','AppleStem',**N); leaf(b,(2.03,3.2,-.4),(2.26,3.28,-.36),.12,'#5f9150')
        [b.add([-2.1,2.70+.16*i,-.3],[1.0,.15,.75],('book2','book1','book3')[i],R=turn3(0,r.uniform(-10,10),0),name='Books',**N) for i in range(3)]; b.cyl(1.35,2.86,-.75,.32,.46,'teal',name='PenCup',**N); [b.rod((1.35,2.9,-.75),(1.35+.1*math.cos(i*1.6),3.35,-.75+.1*math.sin(i*1.6)),.05,('red','blue','petal_yellow','green')[i],'Pen',**N) for i in range(4)]
        [b.add([1.75+.03*i,2.63+.02*i,.45],[.72,.02,.95],'whiteboard',R=turn3(0,r.uniform(-9,9),0),name='Papers',**N) for i in range(3)]; b.cyl(2.55,2.82,.5,.32,.38,'mustard',name='Mug',**N); b.cyl(2.55,3.015,.5,.27,.01,'choc',name='Coffee',**N)
        with b.at(.2,0,-.35,'B'): b.box(-.95,.95,2.7,3.95,-.12,-.04,'screen','Screen',use='tv',ua=dict(Kind='pc'),**N); b.box(-1,1,2.66,4,-.04,.04,'grey','Laptop',**N); b.box(-1,1,2.62,2.69,-1.2,-.04,'grey','Laptop',**N); [b.box(-.85,.85,2.69,2.705,-.36-.14*i,-.26-.14*i,'dark','Keys',**N) for i in range(4)]
        with b.at(.2,0,3.3): officechair(b,'leather_dark')
def board(b,w=11,subject='Maths',h=5.4,y=3):
    """smart board with quiz questions"""
    with b.group('SmartBoard'):
        b.box(-w/2-.2,w/2+.2,y-.2,y+h+.2,-.14,0,'lightgrey','Frame',nc=1); b.box(-w/2,w/2,y,y+h,-.2,-.14,'screen','Screen',nc=1,use='quiz',ua=dict(Kind='board',Subject=subject)); b.box(-w/2,w/2,y-.35,y-.2,-.4,0,'steel','Tray',nc=1); [b.cyl(-w*.3+.5*i,y-.13,-.3,.12,.42,c,'x','Marker',nc=1) for i,c in enumerate(('red','blue','green','black'))]; b.box(w*.28,w*.28+.6,y-.2,y,-.36,-.1,'navyp','Wiper',nc=1); b.box(-1.1,1.1,y+h+.2,y+h+.55,-.9,0,'dark','Projector',nc=1)
def noticeboard(b,w=6,h=3.4,y=4.2,k=0):
    r=luck(b,30); C=('petal_yellow','petal_pink','whiteboard','mint','petal_blue')
    with b.group('NoticeBoard'):
        b.box(-w/2-.14,w/2+.14,y-.14,y+h+.14,-.09,0,'oakw','BoardFrame',nc=1); b.box(-w/2,w/2,y,y+h,-.12,-.02,'cork','Board',nc=1)
        for i in range(int(w/1.15)):
            x=-w/2+.65+i*1.12; q=(i*7+k)%5; y0=y+.35+.22*(q%3); y1=y+1.9+.25*(q%2); a=r.uniform(-5,5); R=turn3(0,0,a); b.add([x,(y0+y1)/2,-.135],[.84,y1-y0,.02],C[q],R=R,name='Notice',nc=1); b.ball(x,y1-.12,-.16,.1,('red','blue','green')[i%3],name='Pin',nc=1)
            [b.add([x,(y0+y1)/2+.22-.2*j,-.148],[.6-.12*(j%2),.05,.01],'grey',R=R,name='Writing',nc=1) for j in range(3)]
            if i%2==0 and h>2.9: b.add([x+.3,y+h-.55,-.135],[.62,.6,.02],C[(q+2)%5],R=turn3(0,0,-a),name='Notice',nc=1); b.ball(x+.3,y+h-.32,-.16,.1,'yellow',name='Pin',nc=1)
def clock(b,y=9,d=2):
    """real clock: the hands follow the time in the game"""
    with b.group('Clock'): b.cyl(0,y,-.08,d,.16,'dark','z','ClockRim',nc=1); b.cyl(0,y,-.17,d*.88,.04,'whiteboard','z','ClockFace',nc=1,use='clock',ua=dict(Size=d)); [b.add([math.sin(i*math.pi/6)*d*.37,y+math.cos(i*math.pi/6)*d*.37,-.195],[d*.03,d*(.09 if i%3==0 else .05),.02],'dark',R=turn3(0,0,-30*i),name='HourMark',nc=1) for i in range(12)]
def locker(b,n=6,c='teal',w=1.5,h=7.2):
    with b.group('Lockers'):
        b.box(-n*w/2,n*w/2,.2,h,-1.6,0,'grey','LockerBody'); b.box(-n*w/2+.05,n*w/2-.05,0,.2,-1.5,0,'dark','Plinth'); b.box(-n*w/2-.05,n*w/2+.05,h,h+.12,-1.76,0,'grey','LockerTop',nc=1)
        for i in range(n):
            x=-n*w/2+w*i; b.box(x+.05,x+w-.05,.25,h-.1,-1.72,-1.6,c,'LockerDoor',nc=1,hx=tint(STY[c]['hex'],(1.,.95,1.04)[i%3]),**(dict(use='locker') if i%3==1 else {})); b.box(x+w-.34,x+w-.18,3.3,4.1,-1.78,-1.72,'steel','LockerHandle',nc=1); b.cyl(x+w-.26,3.0,-1.76,.2,.09,'zinc_dark','z','Lock',nc=1)
            for j in range(3): b.box(x+.35,x+w-.35,h-.75-.2*j,h-.67-.2*j,-1.75,-1.72,'dark','Vent',nc=1)
            b.box(x+.45,x+w-.45,h-1.75,h-1.4,-1.745,-1.72,'white','Number',nc=1,text=str(i+1),tc='#2b2a2a')
def canteen(b,c='orange'):
    """long table with round corners, seats both sides on one steel frame; centre"""
    N=dict(nc=1)
    with b.group('CanteenTable'):
        b.box(-3.6,3.6,2.36,2.5,-1.2,1.2,'whiteboard','Top'); b.box(-3.66,3.66,2.33,2.46,-1.26,1.26,'grey','TopEdge',hx='#5a6066',**N)
        for x in(-2.4,2.4): b.rod((x,0,-.95),(x,2.33,-.45),.2,'steel','Leg'); b.rod((x,0,.95),(x,2.33,.45),.2,'steel','Leg'); b.rod((x,1.0,-2.3),(x,1.0,2.3),.18,'steel','LegBar',**N); [b.rod((x,1.0,s*2.3),(x,1.24,s*2.3),.18,'steel','LegBar',**N) for s in(-1,1)]; [b.rod((x,.0,s*2.3),(x,1.0,s*2.3),.16,'steel','LegBar',**N) for s in(-1,1)]
        b.rod((-2.4,.98,0),(2.4,.98,0),.16,'steel','LegBar',**N); [b.rod((-2.5,1.16,s*2.3),(2.5,1.16,s*2.3),.16,'steel','LegBar',**N) for s in(-1,1)]
        for s in(-1,1):
            for i in range(3):
                x=-2.4+2.4*i
                with b.at(x,0,s*2.3,'F' if s>0 else 'B'): b.seat(-1.1,1.1,1.2,1.4,-.7,.7,c,tr=1); b.cyl(0,1.33,0,1.5,.14,c,name='SeatTop',**N); b.oval(0,1.42,0,1.36,.1,1.36,c,'SeatTop',hx=tint(STY[c]['hex'],1.1)); b.cyl(0,1.24,0,.7,.08,'steel',name='SeatPlate',**N)
        k=len(b.parts)%3
        if k==0: b.box(-1.9,-.5,2.5,2.56,-.9,.0,'teal','Tray',**N); food(b,-1.5,2.55,-.45,3); b.cyl(-.8,2.74,-.6,.3,.36,'glass',name='Glass',**N)
        elif k==1: b.cyl(0,2.86,0,.5,.72,'aqua',name='WaterJug',**N); b.cyl(0,3.24,0,.54,.06,'whiteboard',name='WaterJug',**N); [b.cyl(.6*q,2.66,.3,.26,.32,'glass',name='Glass',**N) for q in(-1,1)]
        else: b.box(-.3,.3,2.5,2.86,-.1,.1,'steel','NapkinBox',**N); b.cyl(.6,2.64,0,.18,.28,'whiteboard',name='Salt',**N); b.cyl(.85,2.64,0,.18,.28,'dark',name='Pepper',**N)
def food(b,x,y,z,k):
    q=lambda *a,**o: b.cyl(*a,nc=1,**o)
    b.cyl(x,y+.02,z,1.0,.04,'whiteboard',name='FoodPlate',nc=1)
    if k%6==0: q(x,y+.12,z,.8,.16,'bread',name='Food'); q(x,y+.23,z,.86,.07,'green',name='Food'); q(x,y+.31,z,.78,.1,'choc',name='Food'); b.oval(x,y+.40,z,.84,.42,.84,'bread','Food')
    elif k%6==1: q(x,y+.15,z,.85,.2,'bread',name='Food'); q(x,y+.24,z,.82,.1,'pink',name='Food'); q(x,y+.245,z,.28,.11,'choc',name='Food'); [b.box(x+.28*math.cos(i*1.3)-.03,x+.28*math.cos(i*1.3)+.03,y+.29,y+.31,z+.28*math.sin(i*1.3)-.07,z+.28*math.sin(i*1.3)+.07,('yellow','aqua','lime')[i%3],'Food',nc=1) for i in range(5)]
    elif k%6==2: [b.oval(x+.22*i,y+.24,z+.05*abs(i),.36,.40-.08*abs(i),.40-.09*abs(i),'bread','Food',R=turn3(0,-24*i,0),hx=tint('#d79a55',1-.06*abs(i))) for i in(-2,-1,0,1,2)]
    elif k%6==3: q(x,y+.18,z,.46,.3,'choc',name='Food'); b.oval(x,y+.40,z,.60,.34,.60,'petal_pink','Food'); b.oval(x,y+.55,z,.36,.26,.36,'petal_pink','Food'); b.ball(x,y+.70,z,.16,'red',name='Food',nc=1)
    elif k%6==4: b.ball(x-.2,y+.24,z,.42,'orange',name='Food',nc=1); b.ball(x+.22,y+.24,z+.1,.42,'lime',name='Food',nc=1); b.ball(x,y+.24,z-.22,.40,'red',name='Food',nc=1)
    else: b.wedge(x-.35,x+.35,y+.04,y+.5,z-.4,z+.4,'petal_yellow','B','Food',nc=1); b.box(x-.36,x+.36,y+.04,y+.52,z+.4,z+.46,'bread','Food',nc=1)
def servery(b,w=14,items='Pasta|Salad bowl|Fruit cup',what='Lunch'):
    """serving counter with a warm glass top; origin back wall, staff stand between"""
    N=dict(nc=1)
    with b.group('Servery'):
        b.box(-w/2,w/2,.15,3,-1.4,0,'steel','BackUnit'); b.box(-w/2+.1,w/2-.1,0,.15,-1.3,0,'dark','Plinth',**N); b.box(-w/2,w/2,3,3.15,-1.5,0,'steel','WorkTop'); n=round(w/1.9); b.box(-w/2,w/2,3.15,6.2,-.08,0,'ctile','Tiles',**N)
        [(b.box(-w/2+i*w/n+.04,-w/2+(i+1)*w/n-.04,.25,2.9,-1.46,-1.4,'steel','UnitDoor',hx='#c9ced2',**N),b.box(-w/2+(i+.5)*w/n-.4,-w/2+(i+.5)*w/n+.4,2.6,2.7,-1.54,-1.46,'dark','DoorHandle',**N)) for i in range(n)]
        b.box(-w/2+1,-w/2+3.4,3.15,3.2,-1.2,-.3,'screen','Hob',use='cook',**N); [b.cyl(-w/2+q,3.21,-.75,.78,.02,'grey',name='HobRing',**N) for q in(1.7,2.7)]; b.cyl(-w/2+1.7,3.6,-.75,1,.76,'steel',name='Pot',**N); b.cyl(-w/2+1.7,3.98,-.75,1.06,.05,'steel',name='PotRim',**N); [b.box(-w/2+1.7+s*.5,-w/2+1.7+s*.72,3.75,3.83,-.88,-.62,'dark','PotHandle',**N) for s in(-1,1)]; b.cyl(-w/2+2.7,3.4,-.75,.9,.3,'charwood',name='Pan',**N); b.rod((-w/2+3.1,3.45,-.75),(-w/2+3.9,3.55,-.85),.1,'dark','PanHandle',**N)
        b.box(-w/2+.8,-w/2+3.6,5.6,6.6,-1.5,0,'steel','CookerHood',**N); b.box(-w/2+1.6,-w/2+2.8,6.6,9.5,-1.0,0,'steel','CookerHood',**N); b.box(-w/2+1,-w/2+3.4,5.55,5.6,-1.3,-.2,'neon_white','HoodLight',light=[9,.5],**N)
        b.box(w/2-3,w/2-1.4,3.15,3.19,-1.2,-.3,'grey','Sink',**N); tap(b,w/2-2.2,3.15,-.2,1,.75,3.19); b.box(-w/2+4.4,w/2-.4,5.0,5.12,-1.0,-.08,'steel','Shelf',**N); [b.cyl(-w/2+4.9+.62*i,5.12+.11*(1+i%3),-.55,.5,.22*(1+i%3),('whiteboard','whiteboard','teal','mustard')[i%4],name=('Plates','Bowls','Jar','Jar')[i%4],**N) for i in range(int((w-5.4)/.62))]
        b.rod((-w/2+4.4,4.5,-.16),(-w/2+7.4,4.5,-.16),.07,'steel','HookRail',**N); [(b.rod((-w/2+4.7+.5*i,4.5,-.2),(-w/2+4.7+.5*i,3.75,-.2),.06,'steel','Ladle',**N),b.oval(-w/2+4.7+.5*i,3.66,-.24,.28,.2,.2,'steel','Ladle')) for i in range(5)]
        b.box(-w/2,w/2,.2,2.9,-7,-5.4,'teal','Counter'); b.box(-w/2+.1,w/2-.1,0,.2,-6.9,-5.4,'dark','Plinth',**N); m=round(w/2.3); [b.box(-w/2+i*w/m+.1,-w/2+(i+1)*w/m-.1,.45,2.65,-7.06,-7,'teal','CounterPanel',hx=tint(STY['teal']['hex'],1.12),**N) for i in range(m)]
        b.box(-w/2-.1,w/2+.1,2.9,3.05,-7.1,-5.3,'steel','Top'); [b.cyl(0,2.86,-7.25-.24*i,.09,w,'steel','x','TrayRail',**N) for i in range(3)]; [b.box(-w/2+w*(i+.5)/m-.05,-w/2+w*(i+.5)/m+.05,2.7,2.82,-7.8,-7.05,'steel','TrayRail',**N) for i in range(m)]
        b.box(-w/2,w/2,4.6,4.7,-6.9,-5.6,'glass','Guard',**N); b.box(-w/2,w/2,3.05,4.6,-6.9,-6.84,'glass','Guard',**N); [b.box(x-.05,x+.05,3.05,4.59,-6.92,-6.8,'steel','GuardPost',**N) for x in[-w/2+.03+i*(w-.06)/3 for i in range(4)]]; b.box(-w/2+.2,w/2-.2,4.52,4.6,-6.4,-6.2,'neon_amber','WarmLight',light=[12,.55],hx='#ffcf8a',**N)
        n=int(w/2.2)
        for i in range(n): x=-w/2+w*(i+.5)/n; b.box(x-.95,x+.95,3.05,3.1,-6.68,-5.6,'steel','DishFrame',**N); b.box(x-.85,x+.85,3.1,3.13,-6.6,-5.7,'whiteboard','Dish',**N); food(b,x-.35,3.1,-6.15,i); food(b,x+.4,3.1,-6.1,i+2); b.box(x-.22,x+.22,4.7,4.98,-6.88,-6.84,'whiteboard','PriceTag',**N)
        b.box(-.8,.8,3.0,3.06,-7.75,-7.15,'orange','Tray',use='order',ua=dict(Items=items,What=what),**N); [b.box(w/2-1.7,w/2-.3,3.05+.07*i,3.1+.07*i,-6.7,-5.8,('orange','petal_yellow')[i%2],'TrayPile',**N) for i in range(6)]
def labbench(b,n=3):
    """science bench, centre; stools on +Z side"""
    w=n*3
    with b.group('LabBench'):
        b.box(-w/2,w/2,2.75,2.95,-1.4,1.2,'dark','Top'); b.box(-w/2+.2,w/2-.2,.2,2.75,-1.2,.2,'whiteboard','Body'); b.box(-w/2+.3,w/2-.3,0,.2,-1.1,.1,'dark','Plinth')
        for i in range(n*2): x=-w/2+.25+i*(w-.5)/(n*2); u=(w-.5)/(n*2); b.box(x+.04,x+u-.04,.26,2.68,-1.26,-1.2,'whiteboard','Door',nc=1,hx='#e6ebee'); b.box(x+u-.24,x+u-.16,1.9,2.5,-1.34,-1.26,'steel','DoorHandle',nc=1)
        b.box(-w/2+.4,-w/2+1.8,2.95,2.98,-.9,.1,'steel','Sink',nc=1); tap(b,-w/2+1.1,2.95,-1,1,.7,2.98)
        with b.group('LabKit'):
            b.box(-.9,1.75,2.95,3.02,-.5,.5,'lightgrey','Mat',nc=1); b.cyl(0,3.37,0,.6,.7,'glass',name='Beaker',nc=1); b.cyl(0,3.25,0,.52,.42,'teal',name='Liquid',nc=1,use='lab'); b.cyl(0,3.73,0,.66,.04,'glass',name='BeakerRim',nc=1)
            b.box(.52,1.62,3.02,3.12,-.16,.16,'oakw','TubeRack',nc=1); b.box(.52,1.62,3.38,3.46,-.16,.16,'oakw','TubeRack',nc=1); [b.box(q-.04,q+.04,3.12,3.38,-.16,.16,'oakw','TubeRack',nc=1) for q in(.56,1.58)]
            for i,c in enumerate(('petal_red','petal_yellow','petal_blue')): b.cyl(.76+.31*i,3.38,0,.17,.62,'glass',name='Tube',nc=1); b.cyl(.76+.31*i,3.26,0,.13,.36,c,name='TubeLiquid',nc=1)
        if n>2: x=w/2-1.4; b.box(x-.32,x+.32,2.95,3.05,-.55,.25,'dark','Microscope',nc=1); b.rod((x,3.0,.12),(x,3.95,.0),.17,'lightgrey','Microscope',nc=1); b.rod((x,3.35,-.32),(x,4.2,.1),.2,'dark','Microscope',nc=1); b.box(x-.26,x+.26,3.28,3.34,-.5,.0,'steel','Microscope',nc=1)
        for i in range(n):
            x=(i-(n-1)/2)*3
            with b.group('Stool'), b.at(x,0,2.1): b.seat(-.5,.5,1.98,2.2,-.5,.5,'dark'); b.cyl(0,2.1,0,1.24,.22,'dark',name='StoolTop',nc=1); [b.rod((s*.62,0,q*.62),(s*.34,2.0,q*.34),.09,'steel','Leg',nc=1) for s in(-1,1) for q in(-1,1)]; b.cyl(0,.72,0,1.12,.06,'steel',name='FootRing',nc=1)
def easel(b,i=0):
    """painter's easel on three legs with a canvas, paints and brushes"""
    r=luck(b,41+i)
    with b.group('Easel'):
        for s in(-1,1): b.beam((s*1.15,0,-.55),(s*.28,6.5,-.02),.17,.11,'oakw','Leg',up=(0,0,1),nc=1)
        b.beam((0,0,1.35),(0,5.7,.06),.15,.1,'oakw','Leg',up=(0,0,1),nc=1); b.box(-.09,.09,1.7,6.9,-.32,-.18,'oakw','EaselMast',nc=1); b.box(-1.5,1.5,2.0,2.14,-.8,-.2,'oakw','Ledge',nc=1); b.box(-1.5,1.5,2.14,2.24,-.8,-.72,'oakw','Ledge',nc=1); b.box(-.8,.8,1.2,1.32,-.42,-.3,'oakw','EaselBar',nc=1)
        b.box(-1.5,1.5,2.16,5.6,-.48,-.33,'whiteboard','Canvas',nc=1,use='paint',ua=dict(Kind='canvas',Seed=i+1)); b.box(-1.46,1.46,2.2,5.56,-.33,-.26,'oakw','CanvasFrame',nc=1); b.box(-.22,.22,5.55,5.85,-.52,-.16,'oakw','EaselClamp',nc=1); b.cyl(0,5.7,-.55,.14,.1,'brass','z','EaselKnob',nc=1)
        [b.box(-1.32+.36*k,-1.06+.36*k,2.14,2.42,-.68,-.54,c,'PaintTube',nc=1) for k,c in enumerate(('red','yellow','blue','green'))]; [b.rod((.35+.17*k,2.2,-.62),(.42+.17*k,3.0,-.52),.05,'oakw','Brush',nc=1) for k in range(3)]; [b.oval(.42+.17*k,3.05,-.51,.09,.17,.09,('red','teal','purple')[k],'BrushTip') for k in range(3)]
        for k in range(5): b.oval(r.uniform(-1.2,1.2),.015,r.uniform(-1.3,.5),r.uniform(.15,.4),.03,r.uniform(.15,.35),('red','yellow','teal','purple','blue')[k],'PaintDrop')
def drums(b):
    """drum kit on a carpet: bass drum, snare, two toms, floor tom, hi-hat, two cymbals"""
    N=dict(nc=1)
    def shell(x,y,z,d,l,name='Drum',c='red'):
        b.cyl(x,y,z,d,l,c,name=name,**N); [b.cyl(x,y+q*(l/2-.03),z,d+.09,.08,'steel',name='DrumRim',**N) for q in(-1,1)]; b.cyl(x,y+l/2+.03,z,d*.95,.05,'whiteboard',name='Skin',**N)
        n=max(4,round(d*3.2)); [b.box(x+math.cos(i*6.2832/n)*(d/2+.03)-.04,x+math.cos(i*6.2832/n)*(d/2+.03)+.04,y-l*.32,y+l*.32,z+math.sin(i*6.2832/n)*(d/2+.03)-.04,z+math.sin(i*6.2832/n)*(d/2+.03)+.04,'steel','DrumLug',**N) for i in range(n)]
    def tripod(x,z,h,d=.07): [b.rod((x,h*.24,z),(x+.55*math.cos(a),0,z+.55*math.sin(a)),d,'steel','Stand',**N) for a in(.5,2.6,4.7)]; b.cyl(x,h/2+.05,z,d,h-.1,'steel',name='Stand',**N); b.cyl(x,h*.5,z,d*2,.12,'steel',name='Stand',**N)
    with b.group('Drums'):
        b.box(-3.4,3.4,0,.06,-3.6,1.2,'carpet_red','DrumCarpet',**N); b.box(-3.25,3.25,.06,.075,-3.45,1.05,'cream','DrumCarpet',**N); b.box(-3.1,3.1,.075,.09,-3.3,.9,'carpet_red','DrumCarpet',**N)
        b.cyl(0,1.5,-2,2.8,1.6,'red','z','BassDrum',**N); [b.cyl(0,1.5,-2+q*.79,2.92,.12,'dark','z','DrumRim',**N) for q in(-1,1)]; b.cyl(0,1.5,-2.86,2.6,.05,'whiteboard','z','Skin',use='drums',**N); b.cyl(0,1.5,-2.89,.9,.03,'dark','z','DrumBadge',**N); b.sign(0,1.5,-2.91,.8,.3,'DREAM',st='dark',color='#ffd98a',d=.02)
        [b.box(1.44*math.cos(a)-.05,1.44*math.cos(a)+.05,1.5+1.44*math.sin(a)-.05,1.5+1.44*math.sin(a)+.05,-2.7,-1.3,'steel','DrumLug',**N) for a in[i*.7854 for i in range(8)]]; [b.rod((s*1.2,.7,-2.4),(s*1.7,.05,-2.8),.09,'steel','Stand',**N) for s in(-1,1)]
        shell(-1.5,2.4,-1.0,1.5,.6); tripod(-1.5,-1.0,2.1); shell(1.75,1.45,-.7,1.85,1.7); [b.rod((1.75+.95*math.cos(a),1.6,-.7+.95*math.sin(a)),(1.75+.98*math.cos(a),.03,-.7+.98*math.sin(a)),.08,'steel','Stand',**N) for a in(.4,2.5,4.6)]; shell(-.65,3.55,-2.0,1.2,.8); shell(.75,3.55,-2.0,1.35,.85); b.cyl(.05,3.1,-2.0,.12,1.2,'steel',name='Stand',**N); b.rod((-.65,3.4,-2),(.75,3.4,-2),.1,'steel','Stand',**N)
        for x,z,h,d in((-2.75,-2.3,4.9,1.9),(2.75,-2.4,4.7,2.1)): tripod(x,z,h); b.add([x,h,z],[d,.05,d],'gold','Cylinder' if 0 else 'Oval',turn3(12,0,8 if x<0 else -8),name='Cymbal',**N); b.ball(x,h+.06,z,.24,'gold',name='Cymbal',**N)
        tripod(-2.75,-.5,3.3); [b.oval(-2.75,y,-.5,1.45,.07,1.45,'gold','Cymbal') for y in(3.0,3.16)]
        b.cyl(0,.7,0,.16,1.3,'steel',name='StoolBase',**N); [b.rod((0,.55,0),(.62*math.cos(a),.09,.62*math.sin(a)),.08,'steel','StoolBase',**N) for a in(.5,2.6,4.7)]; b.cyl(0,1.44,0,1.3,.24,'dark',name='StoolTop',**N); b.oval(0,1.56,0,1.26,.16,1.26,'leather_dark','StoolTop'); b.seat(-.6,.6,1.4,1.6,-.6,.6,'dark',tr=1)
        [b.rod((-1.9,2.79,-1.5+.18*i),(-.9,2.82,-1.1+.22*i),.06,'oakw','DrumStick',**N) for i in range(2)]
def xylophone(b,n=10):
    """each bar is a note: click it"""
    S=(0,2,4,5,7,9,11,12,14,16,17,19); C=('red','orange','yellow','lime','green','teal','blue','purple','pink','red','orange','yellow'); N=dict(nc=1)
    with b.group('Xylophone'):
        w=n*.5
        for s in(-1,1): [b.rod((s*(w/2-.05),2.5,q),(s*(w/2+.1),.12,q+(q+.8)*.35),.14,'oakw','Leg') for q in(-1.35,-.25)]; b.rod((s*(w/2+.03),1.1,-1.45),(s*(w/2+.03),1.1,-.12),.1,'oakw','Leg',**N); [b.ball(s*(w/2+.1),.1,q+(q+.8)*.35,.2,'dark',name='XyloWheel',**N) for q in(-1.35,-.25)]
        for q,e in((-1.42,.1),(-.18,-.1)): b.beam((-w/2-.05,2.62,q),(w/2+.05,2.62,q+e*1.6),.1,.16,'oakw','Frame')
        for s in(-1,1): b.box(s*(w/2-.04),s*(w/2+.1),2.54,2.72,-1.5,-.1,'oakw','Frame')
        for i in range(n):
            x=-w/2+.25+.5*i; d=.6-.03*i; b.box(x-.2,x+.2,2.72,2.82,-.8-d,-.8+d,C[i],'Bar',use='note',ua=dict(N=S[i]-7),**N); [b.cyl(x,2.83,-.8+q*d*.66,.07,.03,'steel',name='BarPin',**N) for q in(-1,1)]; b.cyl(x,2.5-.6+.035*i,-.8,.26,1.2-.07*i,'brass',name='Pipe',**N)
        for k in range(2): b.rod((-.6+.5*k,2.88,-1.75),(.2+.5*k,2.95,-.5),.05,'oakw','Mallet',**N); b.ball(.2+.5*k,2.96,-.5,.2,('red','blue')[k],name='Mallet',**N)
def globe(b,y=0,d=2.2):
    with b.group('Globe'):
        b.cyl(0,y+.1,0,d*.7,.2,'walnut',name='Foot',nc=1); b.cyl(0,y+.5,0,.15,.8,'brass',name='Pin',nc=1); b.ball(0,y+.7+d/2,0,d,'blue',name='Earth',nc=1,use='globe'); b.cyl(0,y+.7+d/2,0,d*.8,d*.8+1.2,'white',name='GlobeSolid',tr=1,noq=1)
        for x,yy,z,q,e in((-.25,.2,-.38,.42,.8),(.28,-.15,-.36,.36,1.4),(.42,.2,.2,.34,1.),(-.35,-.2,.34,.4,.7),(.05,.46,.05,.3,.6),(-.44,.0,-.1,.24,1.5),(.1,-.44,.1,.34,.5)): b.ball(x*d,y+.7+d/2+yy*d,z*d,q*d,'green' if yy<.4 and yy>-.4 else 'white',name='Land',nc=1)
def aquarium(b,w=6,h=3.4,y=2.6):
    """fish tank with stones, plants, a small castle, bubbles and fish; the light works"""
    r=luck(b,43); N=dict(nc=1)
    with b.group('Aquarium'):
        b.box(-w/2,w/2,.2,y-.12,-2,0,'walnut','Cabinet'); b.box(-w/2+.1,w/2-.1,0,.2,-1.9,0,'dark','CabinetFoot',**N); b.box(-w/2-.06,w/2+.06,y-.12,y,-2.07,0,'dark','CabinetTop',**N); n=max(2,round(w/1.7)); hx=tint(STY['walnut']['hex'],1.12)
        [b.box(-w/2+.05+i*(w-.1)/n+.03,-w/2+.05+(i+1)*(w-.1)/n-.03,.3,y-.2,-2.05,-2,'walnut','CabinetDoor',hx=hx,**N) for i in range(n)]; [b.box(-w/2+.05+(i+(.86 if i%2==0 else .14))*(w-.1)/n-.04,-w/2+.05+(i+(.86 if i%2==0 else .14))*(w-.1)/n+.04,y*.45,y*.45+.5,-2.11,-2.05,'steel','DoorHandle',**N) for i in range(n)]
        b.box(-w/2,w/2,y,y+h,-2,0,'water_clear','Tank',**N); b.box(-w/2,w/2,y,y+h,-1.9,-.1,'glass','TankSolid',tr=1,noq=1); b.box(-w/2,w/2,y+h,y+h+.3,-2.05,.02,'dark','Lid',**N); b.box(-w/2+.3,w/2-.3,y+h-.05,y+h,-1.3,-.7,'neon_white','TankLight',light=[12,.6],**N); b.box(-w/2+.04,w/2-.04,y+.02,y+.24,-1.95,-.05,'sand_floor','Gravel',**N)
        [b.box(s*(w/2-.03),s*(w/2+.03),y,y+h,q-.03,q+.03,'dark','TankEdge',**N) for s in(-1,1) for q in(-2.0,-.02)]
        b.box(-w/2+.05,w/2-.05,y+.24,y+h,-.15,-.05,'blue','Screen',use='tv',ua=dict(Kind='fish'),**N)
        for i in range(max(5,round(w*1.5))): x=r.uniform(-w/2+.3,w/2-.3); z=r.uniform(-1.75,-.4); q=r.uniform(.2,.5); b.oval(x,y+.26,z,q,q*.6,q*.8,'stone','TankStone',hx=tint('#8d877c',r.uniform(.75,1.2)))
        for i in range(max(4,round(w*.9))):
            x=-w/2+.4+(w-.8)*(i+.5)/max(4,round(w*.9))+r.uniform(-.15,.15); z=r.uniform(-1.6,-.5); [leaf(b,(x,y+.22,z),(x+r.uniform(-.25,.25),y+h*r.uniform(.4,.85),z+r.uniform(-.2,.2)),.13,('#4f8f4a','#76b05a','#2f7a55')[(i+k)%3],name='Weed') for k in range(3)]
        x=w*.24; [b.cyl(x+q*.42,y+.24+a/2,-1.0,.36,a,'sandstone',name='TankCastle',**N) for q,a in((-1,1.0),(1,1.3))]; b.box(x-.42,x+.42,y+.24,y+.85,-1.1,-.9,'sandstone','TankCastle',**N); [b.shape('cone' if 0 else 'Ball',x+q*.42,y+.3+a,-1.0,.34,.34,.34,'coral',name='TankCastle',**N) if 0 else b.ball(x+q*.42,y+.28+a,-1.0,.34,'coral',name='TankCastle',**N) for q,a in((-1,1.0),(1,1.3))]
        for i in range(6): b.ball(-w*.36+.06*math.sin(i*2),y+.5+(h-.8)*i/5,-1.4,.07+.012*i,'white',name='Bubble',**N)
        for i in range(max(4,round(w*.8))):
            x=r.uniform(-w/2+.5,w/2-.5); yy=y+r.uniform(.9,h-.5); z=r.uniform(-1.7,-.5); q=r.choice((-1,1)); c=('orange','petal_yellow','petal_blue','coral')[i%4]; b.oval(x,yy,z,.46,.27,.14,c,'Fish'); b.tri((x-q*.2,yy,z),(x-q*.40,yy+.15,z),(x-q*.40,yy-.15,z),c,.03,'Fish',**N); b.ball(x+q*.14,yy+.04,z-.06,.05,'dark',name='Fish',**N); b.box(x+q*.02-.03,x+q*.02+.03,yy-.12,yy+.12,z-.075,z+.075,'whiteboard','Fish',**N)
# ---------------------------------------------------------------- sport and play
def hoop(b,y=9.4,wall=True):
    """basketball hoop; origin the wall"""
    N=dict(nc=1)
    with b.group('Hoop'):
        if not wall:
            b.cyl(0,(y+1)/2,.05,.5,y+1,'navyp',name='Post'); b.cyl(0,2.6,.05,1.0,5.0,'blue',name='PostPad',**N); b.cyl(0,.1,.05,1.5,.2,'steel',name='PostFoot',**N); [b.cyl(.55*math.cos(a),.24,.05+.55*math.sin(a),.16,.1,'dark',name='Bolt',**N) for a in(.78,2.36,3.93,5.5)]
            for yy,q in((y+.55,.26),(y+2.2,.2)): b.rod((0,yy-(.9 if q>.22 else 0),0),(0,yy,-3.0),q,'navyp','Arm',**N)
        with b.at(0,0,0 if wall else -2.4):
            b.box(-3,3,y-.4,y+3.6,-1,-.86,'whiteboard','Backboard'); [b.box(x0,x1,y0,y1,-1.06,-.8,'navyp','BoardEdge',**N) for x0,x1,y0,y1 in((-3.08,3.08,y+3.5,y+3.68),(-3.08,3.08,y-.62,y-.34),(-3.08,-2.9,y-.34,y+3.5),(2.9,3.08,y-.34,y+3.5))]
            [b.box(x0,x1,y0,y1,-1.05,-1,'red','Target',**N) for x0,x1,y0,y1 in((-1,1,y+1.75,y+1.9),(-1,1,y+.4,y+.55),(-1,-.85,y+.55,y+1.75),(.85,1,y+.55,y+1.75))]
            if wall: [b.rod((s*1.6,yy,0),(s*1.2,yy,-.9),.16,'steel','Arm',**N) for s in(-1,1) for yy in(y+.3,y+2.8)]; [b.box(s*1.6-.25,s*1.6+.25,yy-.25,yy+.25,-.06,0,'steel','ArmPlate',**N) for s in(-1,1) for yy in(y+.3,y+2.8)]
            b.box(-.45,.45,y-.3,y+.2,-1.2,-1,'orange','RimPlate',**N); [b.rod((s*.3,y-.2,-1.1),(s*.55,y-.03,-1.35),.09,'orange','RimPlate',**N) for s in(-1,1)]
            n=14; pt=lambda i,r_,h_: (r_*math.cos(i*6.2832/n),h_,-2.15+r_*math.sin(i*6.2832/n))
            for i in range(n): b.rod(pt(i,1.,y),pt(i+1,1.,y),.12,'orange','Rim',**N); b.rod(pt(i,.97,y-.04),pt(i+1,.78,y-.62),.035,'whiteboard','Net',**N); b.rod(pt(i+1,.97,y-.04),pt(i,.78,y-.62),.035,'whiteboard','Net',**N); b.rod(pt(i,.78,y-.62),pt(i+1 if i%2 else i-1,.62,y-1.35),.035,'whiteboard','Net',**N)
            b.spot(-.6,.6,y-.9,y-.1,-2.75,-1.55,'HoopZone')
def ballrack(b):
    with b.group('BallRack'):
        for y in(.8,2.4): [b.cyl(0,y+.06,z,.12,4.1,'steel','x','Shelf',nc=1) for z in(-1.0,-.4)]
        for s in(-1,1): b.box(s*1.95,s*2.1,.3,3.5,-1.3,-.1,'steel','Side'); [b.cyl(s*2.02,.17,z,.34,.14,'tyre','x','RackWheel',nc=1) for z in(-1.15,-.25)]
        for y in(.92,2.52):
            for i in range(3):
                x=-1.3+1.3*i; b.ball(x,y+.55,-.7,1.05,'orange',name='RackBall',nc=1,**(dict(use='take',ua=dict(Item='Basketball')) if y>2 and i==1 else {})); b.add([x,y+.55,-.7],[.05,1.07,1.07],'dark','Cylinder',turn3(20*i,35*i,0),'BallLine',nc=1); b.add([x,y+.55,-.7],[.05,1.07,1.07],'dark','Cylinder',turn3(0,35*i,90),'BallLine',nc=1)
def goal(b,w=14,h=6.4):
    """football goal with a real net"""
    N=dict(nc=1); D=2.8; d=1.3
    with b.group('Goal'):
        for s in(-1,1): b.cyl(s*w/2,h/2,0,.4,h,'whiteboard',name='Post'); b.box(s*w/2-.05,s*w/2+.05,0,h,0,D,'glass_rail','Net',tr=1); b.rod((s*w/2,h,0),(s*w/2,h-.1,d),.14,'steel','NetPost',**N); b.rod((s*w/2,h-.1,d),(s*w/2,0,D),.14,'steel','NetPost',**N); b.rod((s*w/2,.08,0),(s*w/2,.08,D),.14,'steel','NetPost',**N)
        b.cyl(0,h,0,.4,w,'whiteboard','x','Bar',**N); b.rod((-w/2,.08,D),(w/2,.08,D),.14,'steel','NetPost',**N); b.rod((-w/2,h-.1,d),(w/2,h-.1,d),.1,'steel','NetPost',**N); b.box(-w/2,w/2,0,h,D-.05,D+.05,'glass_rail','Net',tr=1); b.box(-w/2,w/2,h-.05,h,0,D,'glass_rail','Net',tr=1,**N)
        q=.045; n=round(w/.7)
        for i in range(n+1): x=-w/2+w*i/n; b.beam((x,h-.1,d),(x,.08,D),q,q,'whiteboard','NetLine',up=(1,0,0),noq=1,**N); b.beam((x,h-.02,.1),(x,h-.1,d),q,q,'whiteboard','NetLine',up=(1,0,0),noq=1,**N)
        for i in range(1,10): t=i/10; b.box(-w/2,w/2,h-.1-(h-.18)*t-q/2,h-.1-(h-.18)*t+q/2,d+(D-d)*t-q/2,d+(D-d)*t+q/2,'whiteboard','NetLine',noq=1,**N)
        for s in(-1,1):
            for i in range(1,8): y=h*i/8; b.box(s*w/2-q/2,s*w/2+q/2,y-q/2,y+q/2,.1,d+(D-d)*(1-y/h),'whiteboard','NetLine',noq=1,**N)
            for i in range(1,4): z=D*i/4; b.box(s*w/2-q/2,s*w/2+q/2,.1,h if z<d else (h-.1)*(D-z)/(D-d),z-q/2,z+q/2,'whiteboard','NetLine',noq=1,**N)
        b.spot(-w/2,w/2,0,h,.6,2.6,'GoalZone',use='goal')
def swings(b,n=3):
    """centre; swings move along Z"""
    w=n*3.4+1; N=dict(nc=1)
    with b.group('Swings'):
        b.box(-w/2-1.4,w/2+1.4,-.04,.06,-5.4,5.4,'rubber' if 'rubber' in STY else 'tyre','SoftGround',hx='#7a4a3c',**N)
        b.cyl(0,9,0,.45,w+.6,'red','x','Beam'); [b.cyl(s*(w/2+.32),9,0,.56,.1,'yellow','x','BeamCap',**N) for s in(-1,1)]
        for s in(-1,1):
            for q in(-1,1): b.rod((s*(w/2+.28),0,q*3.1),(s*w/2,9,0),.36,'red','Leg'); b.cyl(s*(w/2+.28),.12,q*3.1,.9,.16,'yellow',name='LegFoot',**N)
            b.rod((s*(w/2+.17),3.9,-1.76),(s*(w/2+.17),3.9,1.76),.24,'yellow','LegBar',**N); b.ball(s*w/2,9,0,.66,'red',name='BeamJoint',**N)
        for i in range(n):
            x=(i-(n-1)/2)*3.4; c=('blue','yellow','green')[i%3]
            [b.cyl(x+s*.85,9,0,.58,.24,'steel','x','SwingRing',**N) for s in(-1,1)]
            with b.group('Swing'):
                b.seat(x-.95,x+.95,1.5,1.7,-.55,.55,c,'SwingSeat',nc=1,use='swing',ua=dict(PivotY=7.4)); [b.cyl(x,1.6,q*.55,.2,1.9,c,'x','SeatEdge',**N) for q in(-1,1)]
                for s in(-1,1): b.box(x+s*.85-.02,x+s*.85+.02,2.9,8.9,-.05,.05,'steel','Chain',nc=1,noq=1); b.box(x+s*.85-.05,x+s*.85+.05,2.9,8.9,-.02,.02,'steel','Chain',nc=1,noq=1); b.cyl(x+s*.85,3.9,0,.13,1.5,c,name='ChainGrip',noq=1,**N); [b.rod((x+s*.85,2.95,0),(x+s*.85,1.62,q*.42),.06,'steel','Chain',noq=1,**N) for q in(-1,1)]
def slide(b,h=6,c='yellow'):
    """steps at +Z, slides down to -Z; centre of the platform; with a small roof"""
    N=dict(nc=1)
    with b.group('Slide'):
        for i in range(6): b.box(-1.1,1.1,h*(i+1)/6-.22,h*(i+1)/6-(.05 if i==5 else 0),1.6+1.1*(5-i),1.6+1.1*(6-i)+.14,'oakw','Step'); b.box(-1.1,1.1,0,h*(i+1)/6-.22,1.6+1.1*(5-i)+.1,1.6+1.1*(6-i),'blue','Step',tr=1)
        for s in(-1,1):
            b.beam((s*1.18,-.1,8.4),(s*1.18,h-.1,1.75),.16,.5,'blue','StepSide',**N); [b.rod((s*1.2,h*k/6+.1,1.6+1.1*(6-k)+.5),(s*1.2,h*k/6+2.7,1.6+1.1*(6-k)+.5),.13,'red','HandPost',**N) for k in(1,3,5)]; b.rod((s*1.2,h/6+2.75,7.6),(s*1.2,h+2.35,1.75),.18,'red','HandRail',**N)
        b.box(-1.5,1.5,h-.3,h,-1.6,1.6,'oakw','Platform'); [b.box(-1.5+.6*i-.02,-1.5+.6*i+.02,h,h+.012,-1.6,1.6,'dark','BoardGap',**N) for i in range(1,5)]
        for s in(-1,1):
            for z in(-1.45,1.45): b.cyl(s*1.6,(h+6.2)/2,z,.32,h+6.2,'green',name='Post'); b.ball(s*1.6,h+6.2,z,.4,'yellow',name='PostTop',**N)
            b.box(s*1.52,s*1.62,h+.25,h+2.5,-1.3,1.3,'red','Side'); [b.cyl(s*1.5,h+1.45,q*.62,.7,.06,'yellow','x','PanelRing',**N) for q in(-1,1)]; [b.cyl(s*1.485,h+1.45,q*.62,.44,.06,'sky','x','PanelRing',**N) for q in(-1,1)]
        with b.at(0,h+6.1,0): [b.quad((s*2.1,0,-2),(s*2.1,0,2),(0,1.6,2),(0,1.6,-2),'red' if s<0 else 'coral',.12,'PlayRoof') for s in(-1,1)]; [b.tri((-1.9,.02,q*1.7),(1.9,.02,q*1.7),(0,1.5,q*1.7),'yellow',.08,'PlayRoof') for q in(-1,1)]
        b.slope(-1.25,1.25,-1.6,h-.15,-10.6,.55,.3,c,'SlideBed',use='conveyor',ua=dict(Speed=20)); b.box(-1.25,1.25,.4,.74,-12.4,-10.6,c,'SlideEnd'); [b.box(s*.9-.1,s*.9+.1,0,.42,-12.1,-11.9,'steel','SlideLeg',**N) for s in(-1,1)]
        for s in(-1,1): b.slope(s*1.25,s*1.4,-1.6,h+.45,-10.6,1.05,1.0,c,'Side',hx=tint(STY[c]['hex'],.9)); b.rod((s*1.33,h+.95,-1.7),(s*1.33,1.52,-10.7),.26,c,'SlideRim',**N); b.box(s*1.25,s*1.4,.4,1.32,-12.4,-10.6,c,'Side',hx=tint(STY[c]['hex'],.9)); b.rod((s*1.33,1.45,-10.6),(s*1.33,1.3,-12.4),.26,c,'SlideRim',**N)
        b.box(-1.5,1.5,h+2.5,h+2.66,-1.72,-1.56,'red','SlideTopBar',**N); b.box(-2.6,2.6,-.03,.05,-15.2,-11.4,'tyre','SoftGround',hx='#7a4a3c',**N)
def roundabout(b,d=8):
    """spins when somebody sits on it; centre"""
    N=dict(nc=1); C=('red','yellow','teal','orange')
    with b.group('Roundabout'):
        b.cyl(0,.03,0,d+3.2,.08,'tyre',name='SoftGround',hx='#7a4a3c',**N); b.cyl(0,.35,0,1,.7,'steel',name='Hub'); b.cyl(0,.75,0,d,.3,'teal',name='Disc',use='spin'); b.cyl(0,.75,0,d+.12,.14,'yellow',name='Disc',**N); b.cyl(0,.905,0,d*.93,.02,'grey',name='Disc',hx='#7f8a90',**N); b.cyl(0,1.9,0,.4,2.2,'steel',name='Mast',**N); b.ball(0,3.05,0,.62,'yellow',name='Mast',**N)
        for i in range(8):
            with b.at(turn=45*i+22.5): b.box(-.05,.05,.915,.925,-d*.45,-.6,('red','yellow')[i%2],'Disc',**N)
        for i in range(4):
            with b.at(turn=90*i):
                b.seat(-.9,.9,.95,1.2,-d/2+.5,-d/2+2,C[i],'SpinSeat'); b.box(-.9,.9,1.2,2.2,-d/2+1.9,-d/2+2.05,C[i],'SpinSeat',**N)
                P=[(0,2.85,-.1),(0,2.95,-d/2+1.4),(0,2.75,-d/2+.55),(0,.9,-d/2+.38)]; [b.rod(p,q,.15,'steel','Bar',**N) for p,q in zip(P,P[1:])]; [b.ball(*p,.17,'steel',name='Bar',**N) for p in P[1:3]]
            with b.at(turn=90*i+45): P=[(0,1.95,-.1),(0,2.0,-d/2+.9),(0,.9,-d/2+.5)]; [b.rod(p,q,.13,'red','Bar',**N) for p,q in zip(P,P[1:])]; b.ball(*P[1],.15,'red',name='Bar',**N)
def climb(b):
    """climbing frame with real ladders, a net, a climbing wall and a small roof; centre"""
    N=dict(nc=1); r=random.Random(9)
    with b.group('ClimbingFrame'):
        for x in(-3,3):
            for z in(-3,3): b.cyl(x,5.25,z,.4,10.5,'green',name='Post'); b.cyl(x,.08,z,.8,.16,'dark',name='PostFoot',**N)
        b.box(-3.15,3.15,5.9,6.2,-3.15,3.15,'oakw','Deck'); [b.box(-3.15+.7*i-.02,-3.15+.7*i+.02,6.2,6.212,-3.15,3.15,'dark','BoardGap',**N) for i in range(1,9)]
        for q in(-1,1):
            b.box(-3,3,6.2,8.4,q*2.95-.07,q*2.95+.07,('red','yellow')[q>0],'Panel'); b.rod((-3,8.45,q*2.95),(3,8.45,q*2.95),.2,'green','PanelRail',**N)
            for k in range(3): x=-1.9+1.9*k; [b.cyl(x,7.3,q*(2.95+.08*o),1.3,.03,'dark','z','PanelGame',**N) for o in(-1,1)]; [b.cyl(x,7.3,q*(2.95+.1*o),1.1,.03,('teal','petal_yellow','petal_blue')[k],'z','PanelGame',**N) for o in(-1,1)]
        b.truss(-4.2,0,0,8); b.gable(-3.2,3.2,-3.2,3.2,10.5,2.6,'red','yellow',.5,.35)
        for i in range(5): b.rod((3.4+2*i,7.7,-1.3),(3.4+2*i,7.7,1.3),.2,'yellow','MonkeyBar',**N)
        for z in(-1.3,1.3): b.rod((3.1,7.9,z),(11.8,7.9,z),.22,'green','Beam',**N); b.cyl(11.75,4,z,.32,8,'green',name='Post'); b.ball(11.75,8.05,z,.4,'yellow',name='PostTop',**N); b.cyl(11.75,.08,z,.7,.16,'dark',name='PostFoot',**N)
        b.rod((11.75,1.2,-1.3),(11.75,1.2,1.3),.18,'yellow','EndLadder',**N); [b.rod((11.75,1.2+1.1*k,-1.3),(11.75,1.2+1.1*k,1.3),.18,'yellow','EndLadder',**N) for k in range(1,6)]
        # climbing wall under the deck (back) and a net (front)
        b.box(-2.8,2.8,.2,5.9,2.86,3.0,'oakw','ClimbWall'); [b.oval(-2.4+.98*(i%6)+r.uniform(-.2,.2),.8+.95*(i//6)+r.uniform(-.2,.2),3.06,.42,.34,.26,('red','yellow','blue','lime','orange')[i%5],'ClimbHold') for i in range(30)]
        [b.rod((-2.7+.9*i,5.9,-3.05),(-3.1+1.033*i,.1,-4.6),.08,'rope','ClimbNet',**N) for i in range(7)]; [b.rod((-2.7-.4*t,5.9-5.8*t,-3.05-1.55*t),(2.7+.4*t,5.9-5.8*t,-3.05-1.55*t),.08,'rope','ClimbNet',**N) for t in(.14,.31,.48,.65,.82)]
        b.box(-5.4,13.2,-.04,.05,-6,5,'tyre','SoftGround',hx='#7a4a3c',**N)
def sandpit(b,w=12,d=10):
    """sand with a castle, a bucket, a spade and moulds"""
    N=dict(nc=1); r=random.Random(3); Y=.35
    with b.group('Sandpit'):
        for s in(-1,1): b.box(-w/2,w/2,0,.7,s*(d/2-.6),s*d/2,'oakw','Edge'); b.box(s*(w/2-.6),s*w/2,0,.7,-d/2+.6,d/2-.6,'oakw','Edge'); b.box(-w/2-.08,w/2+.08,.7,.8,s*(d/2-.72),s*(d/2+.08),'oakw','EdgeTop',hx=tint('#c39f70',1.08),**N); b.box(s*(w/2-.72),s*(w/2+.08),.7,.79,-d/2+.6,d/2-.6,'oakw','EdgeTop',hx=tint('#c39f70',1.08),**N)
        [b.cyl(s*(w/2-.3),.45,q*(d/2-.3),.95,.9,'trunk',name='CornerPost',**N) for s in(-1,1) for q in(-1,1)]
        b.box(-w/2+.6,w/2-.6,0,Y,-d/2+.6,d/2-.6,'sand_floor','Sand'); [b.oval(r.uniform(-w/2+1.6,w/2-1.6),Y,r.uniform(-d/2+1.6,d/2-1.6),r.uniform(1.6,3.2),r.uniform(.2,.5),r.uniform(1.4,2.6),'sand_floor','SandHeap') for _ in range(7)]
        # castle: four towers, walls, a keep and a flag
        with b.at(-2.2,Y,1.2):
            b.oval(0,0,0,4.6,.7,4.4,'sand_floor','SandHeap')
            for x in(-1,1):
                for z in(-1,1): b.cyl(x*1.05,.75,z*1.05,.72,1.3,'sand_floor',name='Castle',**N); b.cyl(x*1.05,1.44,z*1.05,.84,.16,'sand_floor',name='Castle',**N); [b.box(x*1.05+.33*math.cos(a)-.07,x*1.05+.33*math.cos(a)+.07,1.5,1.66,z*1.05+.33*math.sin(a)-.07,z*1.05+.33*math.sin(a)+.07,'sand_floor','Castle',**N) for a in[i*1.257 for i in range(5)]]
            for s in(-1,1): b.box(-.9,.9,.2,1.05,s*1.05-.14,s*1.05+.14,'sand_floor','Castle',**N); b.box(s*1.05-.14,s*1.05+.14,.2,1.03,-.9,.9,'sand_floor','Castle',**N)
            b.cyl(0,1.0,0,1.1,1.6,'sand_floor',name='Castle'); b.cyl(0,1.86,0,1.24,.18,'sand_floor',name='Castle',**N); b.box(-.18,.18,.3,.75,-1.22,-1.16,'brown','CastleDoor',**N); b.rod((0,1.8,0),(0,3.0,0),.07,'oakw','Stick',**N); b.tri((.03,3.0,0),(.03,2.55,0),(.75,2.78,0),'red',.04,'Flag',**N)
            [b.oval(1.6*math.cos(a),.32,1.6*math.sin(a),.2,.14,.2,'cream','Shell') for a in(.3,1.5,2.4,3.9,5.2)]
        with b.at(2.6,Y,-1.6): b.cyl(0,.42,0,.86,.84,'blue',name='Bucket',**N); b.cyl(0,.86,0,1.0,.08,'blue',name='Bucket',**N); b.oval(0,.84,0,.84,.3,.84,'sand_floor','SandHeap'); P=[(-.46,.85,0),(-.32,1.35,0),(.32,1.35,0),(.46,.85,0)]; [b.rod(p,q,.05,'whiteboard','BucketHandle',**N) for p,q in zip(P,P[1:])]
        with b.at(3.3,Y,.9,turn=35): b.rod((0,.12,0),(0,.5,-1.1),.1,'oakw','Spade',**N); b.box(-.22,.22,.02,.08,.0,.62,'red','Spade',**N); b.box(-.2,.2,.47,.57,-1.16,-1.06,'red','Spade',**N)
        [b.oval(.9+.7*i,Y+.08,2.9-.3*i,.5,.18,.5,('petal_yellow','coral','teal')[i],'SandMould') for i in range(3)]
def seesaw(b):
    """long board on a stand; two seats with handles, tyres under the ends"""
    N=dict(nc=1)
    with b.group('Seesaw'):
        for s in(-1,1): b.beam((s*.75,0,-1.0),(s*.62,1.62,0),.2,.26,'blue','Base',up=(1,0,0)); b.beam((s*.75,0,1.0),(s*.62,1.62,0),.2,.26,'blue','Base',up=(1,0,0))
        b.cyl(0,1.62,0,.36,1.7,'steel','x','Axle',**N); b.box(-1.0,1.0,0,.1,-1.3,1.3,'dark','BasePlate',**N)
        b.box(-.4,.4,1.5,1.75,-5.5,5.5,'yellow','Plank',use='seesaw'); b.box(-.46,.46,1.56,1.68,-5.56,5.56,'orange','Plank',**N)
        for s,f in((-1,'B'),(1,'F')):
            b.cyl(0,.18,s*5.0,1.3,.5,'tyre','x','Tyre',**N)
            with b.at(0,0,s*4.6,f):
                b.seat(-.6,.6,1.76,1.95,-.6,.6,'blue','SawSeat'); b.oval(0,1.95,.05,1.24,.22,1.3,'blue','SawSeat'); b.box(-.56,.56,1.95,2.5,.52,.62,'blue','SawSeat',**N)
                P=[(-.55,1.75,-1.2),(-.55,2.6,-1.2),(.55,2.6,-1.2),(.55,1.75,-1.2)]; b.rod((0,1.7,-1.2),(0,2.7,-1.2),.14,'steel','Handle',**N); b.rod((-.62,2.7,-1.2),(.62,2.7,-1.2),.12,'steel','Handle',**N); [b.rod((q*.4,2.7,-1.2),(q*.66,2.7,-1.2),.18,'red','Handle',**N) for q in(-1,1)]
# ---------------------------------------------------------------- cafe, shop
def menu(b,lines,w=4,h=3,y=6.4,c='#fff3dc',st='blackboard'):
    for x0,x1,y0,y1 in((-w/2-.16,w/2+.16,y+h,y+h+.16),(-w/2-.16,w/2+.16,y-.16,y),(-w/2-.16,-w/2,y,y+h),(w/2,w/2+.16,y,y+h)): b.box(x0,x1,y0,y1,-.22,0,'oakw','MenuFrame',nc=1)
    b.box(-w/2,w/2,y,y+h,-.17,-.02,st,'Menu',nc=1,text=lines,tc=c)
def till(b,items,what,y=3.45,c='dark'):
    with b.group('Till'): b.box(-.62,.62,y,y+.26,-.95,-.05,c,'TillDrawer',nc=1); b.box(-.18,.18,y+.1,y+.16,-.97,-.95,'steel','TillDrawer',nc=1); b.box(-.6,.6,y+.36,y+1.1,-.55,-.42,c,'Till',nc=1,use='order',ua=dict(Items=items,What=what)); b.box(-.54,.54,y+.42,y+1.04,-.41,-.40,'neon_blue','TillScreen',nc=1,hx='#cfe9ff'); b.box(-.1,.1,y+.2,y+.45,-.5,-.4,c,'TillStand',nc=1); b.box(.8,1.12,y,y+.12,-.9,-.35,c,'CardReader',nc=1); b.box(.84,1.08,y+.12,y+.14,-.62,-.4,'neon_green','CardReader',nc=1)
def pastrycase(b,w=5,items='Croissant|Donut|Cupcake',what='Fresh from the oven',y=0):
    with b.group('PastryCase'):
        b.box(-w/2,w/2,.2,1.6,-1.8,0,'walnut','Base'); b.box(-w/2+.1,w/2-.1,0,.2,-1.7,0,'dark','Plinth'); b.box(-w/2,w/2,1.6,3.5,-1.85,-1.78,'glass','Glass'); b.slope(-w/2,w/2,-1.82,3.5,-1.3,4.22,.07,'glass','Glass',nc=1); b.box(-w/2,w/2,4.2,4.35,-1.34,0,'oakw','Top'); b.box(-w/2,w/2,1.58,1.68,-1.88,-1.75,'steel','CaseEdge',nc=1)
        for s in(-1,1): b.box(s*(w/2-.07),s*w/2,1.6,4.2,-1.4,0,'glass','Glass',nc=1); b.box(s*(w/2-.09),s*(w/2+.02),1.62,3.5,-1.89,-1.765,'steel','CaseEdge',nc=1)
        b.box(-w/2+.1,w/2-.1,2.85,2.92,-1.5,-.1,'glass','Shelf',nc=1); b.box(-w/2+.1,w/2-.1,4.1,4.2,-1.3,-1.15,'neon','Glow',nc=1); [b.box(-w/2+.1+i*(w-.2)/6+.05,-w/2+.1+(i+1)*(w-.2)/6-.05,.4,1.42,-1.86,-1.8,'walnut','BasePanel',nc=1,hx=tint(STY['walnut']['hex'],1.15)) for i in range(6)]
        n=int(w/1.05)
        for r,yy in enumerate((1.6,2.92)):
            for i in range(n): x=-w/2+.6+i*(w-1.2)/max(1,n-1); food(b,x,yy,-.85,(i+r*2)%4 if i%2 else r*3); b.box(x-.2,x+.2,yy+.01,yy+.24,-1.5,-1.46,'white','PriceTag',nc=1)
        b.box(-.5,.5,4.35,4.8,-1.0,-.94,'whiteboard','PriceCard',nc=1,use='order',ua=dict(Items=items,What=what))
def cafecounter(b,w=16,items='Latte|Hot chocolate|Mint tea',cakes='Croissant|Donut|Cupcake',front='teal',top='oakw',name='MENU',menus=None,staff=('Mia','Barista',['Hi! What can I get you?','Our hot chocolate is the best in town.','Have a seat, I will bring it over.'],'#5a3826')):
    """whole coffee counter; origin back wall, about 7 studs deep"""
    with b.group('CafeCounter'):
        b.box(-w/2,w/2,0,3.2,-1.3,0,'walnut','BackUnit'); b.box(-w/2,w/2,3.2,3.35,-1.4,0,top); b.box(-w/2,w/2,3.35,6,-.1,0,'ctile','Tiles',nc=1); b.box(-w/2,w/2,5,5.12,-1,-.1,'oakw','Shelf',nc=1); b.box(-w/2,w/2,4.94,5,-.5,-.3,'neon','Glow',nc=1)
        for i in range(int(w/1.1)):
            x=-w/2+.7+i*1.1; k=i%4
            if k==0: b.cyl(x,5.36,-.55,.5,.48,'choc',name='Jar',nc=1); b.cyl(x,5.64,-.55,.54,.1,'oakw',name='JarLid',nc=1)
            elif k==1: [(b.cyl(x-.18+.4*j,5.32,-.55,.34,.38,c_,name='Mug',nc=1),b.box(x-.21+.4*j,x-.15+.4*j,5.22,5.42,-.80,-.70,c_,'MugHandle',nc=1)) for j,c_ in enumerate(('white',front))]
            elif k==2: b.box(x-.3,x+.3,5.12,5.62,-.8,-.3,'card','CoffeeBag',nc=1); b.box(x-.3,x+.3,5.62,5.72,-.62,-.48,'card','CoffeeBag',nc=1); b.box(x-.2,x+.2,5.24,5.48,-.82,-.8,front,'BagLabel',nc=1)
            else: b.cyl(x,5.28,-.55,.42,.32,'plaster_terra',name='Pot',nc=1); [leaf(b,(x,5.4,-.55),(x+.34*math.cos(q*1.26),5.78+.1*(q%2),-.55+.3*math.sin(q*1.26)),.17,'#6a9a55',name='Herb') for q in range(5)]
        M=menus or ['COFFEE\nLatte  Mocha\nCappuccino','WARM\nHot chocolate\nMint tea','SWEET\nCroissant  Donut\nCupcake']; n=len(M)
        for i,m in enumerate(M):
            with b.at((i-(n-1)/2)*(w/n),0,0): menu(b,m,w/n-.7,3,7)
        with b.at(-w/4,0,0): coffeemachine(b,items,3.35)
        with b.at(w/4,0,0): juicer(b,y=3.35)
        pw=min(6,w*.4); b.box(-w/2,w/2-pw,0,3.1,-6.6,-5.2,front,'Counter'); b.box(-w/2-.15,w/2-pw,3.1,3.3,-6.9,-5,top,'Top'); b.box(-w/2,w/2-pw,.15,.3,-6.68,-6.6,'neon','Glow',nc=1)
        for i in range(int((w-pw)/1.2)): b.box(-w/2+.3+1.2*i,-w/2+.5+1.2*i,.4,3,-6.66,-6.6,'oakw','Slat',nc=1)
        with b.at(w/2-pw/2,0,-5): pastrycase(b,pw,cakes)
        with b.at(-w/2+(w-pw)*.62,0,-5.3): till(b,items,'Order here',3.3)
        b.cyl(-w/2+1,3.6,-6,.5,.6,'glass',name='TipJar',nc=1); b.cyl(-w/2+2,3.5,-6,.5,.4,'plaster_terra',name='Pot',nc=1); b.ball(-w/2+2,4,-6,.8,'leaf2',name='Plant',nc=1)
        if staff: npc(b,-w/2+(w-pw)*.62,-3.3,'F',staff[0],staff[1],staff[2],'#2f3237',staff[3])
def ctable(b,n=2,c='cognac',top='oakw',d=2.8,leg='black',deco=0):
    """round cafe table, centre"""
    with b.group('CafeTable'):
        b.cyl(0,2.43,0,d,.14,top,name='Top'); b.cyl(0,2.32,0,d*.94,.09,leg,name='TopEdge',nc=1); b.cyl(0,1.2,0,.24,2.2,leg,name='Leg'); b.cyl(0,.05,0,1.5,.1,leg,name='Foot',nc=1); b.cyl(0,.16,0,.6,.14,leg,name='Foot',nc=1)
        if deco%3==0: b.cyl(.35,2.52,.3,.62,.04,'white',name='Saucer',nc=1); b.cyl(.35,2.68,.3,.34,.28,'white',name='Cup',nc=1); b.cyl(.35,2.823,.3,.28,.01,'choc',name='Coffee',nc=1); b.box(-.7,-.1,2.5,2.52,-.5,-.1,'whiteboard','MenuCard',nc=1)
        elif deco%3==1: b.cyl(0,2.75,0,.26,.5,'glass',name='Vase',nc=1); r=luck(b,31); [(b.rod((0,2.6,0),(math.cos(q*2.1)*.2,3.2+.1*q,math.sin(q*2.1)*.2),.04,'green','Stem',nc=1),bloom(b,r,math.cos(q*2.1)*.22,3.25+.1*q,math.sin(q*2.1)*.22,.34,('petal_pink','petal_white','petal_yellow')[q])) for q in range(3)]
        else: b.box(-.3,.3,2.5,2.86,-.1,.1,'steel','NapkinBox',nc=1); b.box(-.26,.26,2.56,2.94,-.06,.06,'white','Napkins',nc=1); b.cyl(.55,2.62,.1,.18,.24,'white',name='Salt',nc=1); b.cyl(.55,2.62,-.14,.18,.24,'dark',name='Pepper',nc=1)
        for i in range(n):
            with b.at(turn=360*i/n+(45 if n==4 else 0)), b.at(0,0,d/2+1.35): chair(b,c,leg)
def booth(b,c='teal',w=5):
    """two benches facing each other with a table; centre, benches along X"""
    with b.group('Booth'):
        b.box(-w/2+.4,w/2-.4,2.4,2.55,-1.3,1.3,'oakw','Top'); b.box(-w/2+.36,w/2-.36,2.36,2.5,-1.34,1.34,'steel','TopEdge',nc=1); b.box(-.3,.3,0,2.36,-.3,.3,'black','Leg'); b.box(-1,1,0,.1,-.7,.7,'black','Foot',nc=1)
        for s,f in((1,'F'),(-1,'B')):
            with b.at(0,0,s*3.5,f):
                b.box(-w/2,w/2,0,1.2,-1.8,0,'walnut','BenchBase'); b.box(-w/2,w/2,1.55,4.24,-.34,0,c,'BenchBack'); roll(b,-w/2,w/2,4.24,-.18,.4,c); n=max(3,round(w/1.1)); [b.oval(-w/2+w*(i+.5)/n,2.95,-.36,w/n*.98,2.4,.36,c,'BenchPad') for i in range(n)]
                for q in(-1,1): cushion(b,q*w/4-w/4+.04,q*w/4+w/4-.04,1.2,1.55,-1.98,-.5,c,'Seat',.05,seat=1)
        b.cyl(-w/2+1,2.76,0,.3,.42,'red',name='Sauce',nc=1); b.cyl(-w/2+1,3.02,0,.12,.14,'white',name='Sauce',nc=1); b.cyl(-w/2+1.4,2.72,.1,.24,.34,'yellow',name='Sauce',nc=1); b.box(-w/2+.8,-w/2+1.5,2.55,2.95,-.42,-.28,'steel','NapkinBox',nc=1)
def gondola(b,w=10,k=0,one=False,item='Snack'):
    """shop shelf with goods, both sides; centre"""
    C=[('red','yellow','blue'),('green','orange','whiteboard'),('teal','pink','petal_yellow'),('purple','lime','card')]
    with b.group('ShopShelf'):
        b.box(-w/2,w/2,0,6.2,-.12,.12,'lightgrey','Back'); [b.box(x-.08,x+.08,0,6.3,-.215,.215,'grey','ShelfPost',nc=1) for x in(-w/2,0,w/2)]
        for s in((-1,) if one else (-1,1)):
            for r,y in enumerate((.4,2.2,4)):
                b.box(-w/2,w/2,y,y+.14,s*.12,s*1.7,'white','Shelf'); b.box(-w/2,w/2,y-.04,y+.16,s*1.7,s*1.74,('green','petal_yellow')[r%2],'PriceStrip',nc=1); n=int(w/1.7); u=w/n
                for i in range(n):
                    x=-w/2+u*(i+.5); c=C[(k+i//2)%4][(i+r)%3]; h=(1.1,.8,1.3)[(i+r+k)%3]; lb='whiteboard' if c!='whiteboard' else 'blue'
                    if (i+k)%4==3:
                        for q in(-.48,0,.48): b.cyl(x+q,y+.14+.38,s*1.1,.44,.76,c,name='Goods',nc=1); b.cyl(x+q,y+.14+.38,s*1.1,.455,.34,lb,name='Label',nc=1)
                    elif (i+k)%4==1:
                        for q in(-.36,.36): b.cyl(x+q,y+.14+h*.36,s*1.05,.5,h*.72,c,name='Goods',nc=1); b.cyl(x+q,y+.14+h*.82,s*1.05,.24,h*.24,lb,name='Goods',nc=1)
                    else: b.box(x-.64,x-.02,y+.14,y+.14+h,s*.45,s*1.5,c,'Goods',nc=1); b.box(x+.02,x+.64,y+.14,y+.14+h*.96,s*.45,s*1.47,c,'Goods',nc=1,hx=tint(STY[c]['hex'],.93)); b.box(x-.55,x+.55,y+.14+h*.34,y+.14+h*.70,s*1.46,s*1.515,lb,'Label',nc=1)
            b.box(-w/2,w/2,5.85,6.2,s*.12,s*.2,'green','PriceRail',nc=1,use='take',ua=dict(Item=item))
        b.box(-w/2-.1,w/2+.1,0,.4,-1.7 if True else 0,(1.7 if not one else .12),'grey','Base')
def crate(b,x,z,c,n=6,y=2.2,item=None,w=2.2):
    r=random.Random(int(x*13+z*7)+n)
    with b.group('Crate'), b.at(x,0,z):
        b.box(-w/2+.02,w/2-.02,y-.49,y-.3,-1.08,1.08,'oakw','CrateFloor')
        for s in(-1,1): [b.box(-w/2,w/2,y-.5+.38*q,y-.2+.38*q,s*1.02,s*1.1,'oakw','CrateSide',nc=1,hx=tint('#c39f70',(.95,1.05)[q])) for q in(0,1)]; [b.box(s*(w/2-.08),s*w/2,y-.5+.38*q,y-.2+.38*q,-1.02,1.02,'oakw','CrateSide',nc=1,hx=tint('#c39f70',(1.02,.92)[q])) for q in(0,1)]
        if not (STY[c]['mat']=='LeafyGrass'):
            for i in range(n): u=-w/2+.45+(i%3)*(w-.9)/2; v=-.5+(i//3)*.75; h=y+.02+.12*(i%2); b.ball(u,h,v,.72,c,name='Fruit',nc=1,hx=tint(STY[c]['hex'],r.uniform(.88,1.12)),**(dict(use='take',ua=dict(Item=item)) if item and i==1 else {})); b.cyl(u+.03,h+.36,v,.05,.14,'trunk',name='FruitStem',nc=1)
            for i in range(3): b.ball(r.uniform(-.55,.55),y+.42,r.uniform(-.3,.4),.7,c,name='Fruit',nc=1,hx=tint(STY[c]['hex'],r.uniform(.88,1.12)))
        else:
            for i in range(n): b.ball(-w/2+.45+(i%3)*(w-.9)/2,y+.02+.12*(i%2),-.5+(i//3)*.75,.72,c,name='Fruit',nc=1,**(dict(use='take',ua=dict(Item=item)) if item and i==1 else {}))
def rack(b,w=6,k=0):
    """clothes rail you can try outfits from; centre"""
    C=('blush','navyp','mustard','sage','red','whiteboard','teal','purple')
    with b.group('ClothesRail'):
        for s in(-1,1): b.cyl(s*w/2,2.75,0,.14,5.4,'black',name='Post',nc=1); b.box(s*w/2-.08,s*w/2+.08,.12,.24,-.9,.9,'black','Foot',nc=1); [b.ball(s*w/2,.1,q*.8,.2,'dark',name='RackWheel',nc=1) for q in(-1,1)]
        b.cyl(0,5.36,0,.12,w,'black','x','Rail',nc=1,use='wardrobe'); n=int(w/.62)
        for i in range(n): x=-w/2+.45+i*(w-.9)/(n-1); c=C[(i*3+k)%8]; y=2.6+.5*((i+k)%2); a=((i*37+k*11)%9-4)*1.6; R=turn3(0,a,0); b.add([x,(y+4.95)/2,0],[.17,4.95-y,1.2],c,R=R,name='Clothes',nc=1); b.add([x,4.72,0],[.19,.44,1.62],c,R=R,name='Clothes',nc=1,hx=tint(STY[c]['hex'],.94)); b.cyl(x,5.16,0,.05,.42,'steel',name='Hook',nc=1)
def mannequin(b,top='red',bot='navyp',hat=None):
    with b.group('Mannequin'):
        b.cyl(0,.1,0,2.2,.2,'white',name='Stand'); b.cyl(0,.22,0,1.9,.06,'steel',name='Stand',nc=1); b.oval(0,2.55,0,1.12,.8,.62,bot,'Hips')
        for s in(-1,1): b.rod((s*.3,.28,0),(s*.27,2.5,0),.44,bot,'Leg',nc=1); b.oval(s*.3,.34,-.16,.36,.24,.72,'white','Foot'); b.rod((s*.62,4.25,0),(s*.86,3.3,.04),.30,top,'Arm',nc=1); b.rod((s*.86,3.3,.04),(s*.72,2.6,-.36),.2,'creamp','ForeArm',nc=1); b.ball(s*.71,2.5,-.42,.26,'creamp',name='Hand',nc=1); b.ball(s*.58,4.28,0,.42,top,name='Shoulder',nc=1)
        b.box(-.5,.5,2.6,4.3,-.26,.26,top,'Body'); b.oval(0,3.75,0,1.26,1.5,.72,top,'Chest'); b.cyl(0,4.62,0,.32,.4,'creamp',name='Neck',nc=1); b.oval(0,5.14,-.02,.74,.96,.84,'creamp','Head')
        if hat: b.cyl(0,5.44,0,1.5,.08,hat,name='Hat',nc=1); b.cyl(0,5.68,0,.86,.44,hat,name='Hat',nc=1)
def vending(b,items='Water|Orange juice|Snack bar'):
    with b.group('Vending'):
        b.box(-1.7,1.7,.15,7.6,-2.36,0,'red','Machine'); b.box(-1.6,1.6,0,.15,-2.2,-.1,'dark','Feet'); b.box(-1.5,.7,1.8,7,-2.42,-2.36,'dark','Window',nc=1); b.box(-1.5,.7,6.86,6.98,-2.62,-2.42,'neon_white','Glow',nc=1,light=[10,.5]); [b.box(x0,x1,y0,y1,-2.66,-2.36,'steel','WindowFrame',nc=1) for x0,x1,y0,y1 in((-1.58,.78,7,7.1),(-1.58,.78,1.7,1.8),(-1.58,-1.48,1.8,7),(.68,.78,1.8,7))]
        for r in range(4):
            b.box(-1.46,.66,2.06+1.2*r,2.12+1.2*r,-2.6,-2.42,'steel','VendShelf',nc=1)
            for i in range(4): c=('teal','orange','lime','pink','yellow')[(i+r)%5]; b.cyl(-1.2+.52*i,2.47+1.2*r,-2.5,.36,.7,c,name='Can',nc=1); b.cyl(-1.2+.52*i,2.84+1.2*r,-2.5,.3,.05,'steel',name='CanTop',nc=1)
        b.box(.92,1.5,4.9,5.5,-2.42,-2.36,'neon_blue','VendDisplay',nc=1); b.box(.95,1.45,3.7,4.7,-2.44,-2.36,'neon_green','Buttons',nc=1,use='order',ua=dict(Items=items,What='Vending machine')); b.box(1.05,1.35,3.0,3.4,-2.44,-2.36,'dark','CardReader',nc=1); b.box(-1.2,.4,.6,1.3,-2.42,-2.36,'black','Slot',nc=1); b.box(-1.7,1.7,7.1,7.6,-2.4,-2.36,'whiteboard','VendTop',nc=1)
def cooler(b):
    N=dict(nc=1)
    with b.group('WaterCooler'):
        b.box(-.7,.7,.12,3.3,-1.4,0,'white','Body'); b.box(-.62,.62,0,.12,-1.3,-.08,'dark','Plinth',**N); b.box(-.56,.56,.3,1.75,-1.44,-1.4,'white','CoolerDoor',hx='#dfe5e8',**N); b.box(-.5,.5,1.95,2.95,-1.42,-1.36,'grey','CoolerNiche',**N); b.box(-.46,.46,1.95,2.02,-1.62,-1.36,'dark','DripTray',**N)
        b.box(-.32,-.12,2.55,2.75,-1.58,-1.4,'blue','CoolerTap',use='order',ua=dict(Items='Water',What='Water cooler'),**N); b.box(.12,.32,2.55,2.75,-1.58,-1.4,'red','CoolerTap2',**N); b.cyl(0,3.36,-.7,.9,.14,'white',name='BottleNeck',**N); b.cyl(0,4.25,-.7,1.24,1.6,'water_clear',name='Bottle',**N); [b.cyl(0,3.75+.5*i,-.7,1.3,.08,'aqua',name='BottleRing',**N) for i in range(3)]; b.oval(0,5.05,-.7,1.22,.4,1.22,'aqua','Bottle')
        b.cyl(.92,2.6,-.5,.36,1.5,'white',name='CupHolder',**N); b.cyl(.92,1.8,-.5,.32,.12,'whiteboard',name='Cup',**N); b.box(.68,.8,2.2,2.9,-.62,-.38,'grey','CupHolder',**N)
# ---------------------------------------------------------------- office
def workdesk(b,c='white',chairc='teal'):
    """one desk against a screen, centre back edge; person sits at -Z side looking +Z"""
    r=luck(b,32)
    with b.group('WorkDesk'):
        b.box(-2.6,2.6,2.38,2.52,-2.6,-.1,c,'Top'); b.box(-2.62,2.62,2.36,2.5,-2.63,-2.6,'oakw','TopEdge',nc=1); b.cyl(-1.95,2.525,-.5,.24,.02,'dark',name='CableHole',nc=1)
        for s in(-1,1): b.box(s*2.38,s*2.5,.1,2.38,-1.5,-1.3,'grey','Leg'); b.box(s*2.34,s*2.54,0,.12,-2.4,-.3,'grey','DeskFoot',nc=1)
        b.box(1.2,2.3,.1,2.2,-2.2,-.4,'lightgrey','DrawerUnit',nc=1); [b.box(1.24,2.26,y,y+.62,-2.26,-2.2,'lightgrey','Drawer',nc=1,hx='#dfe3e6') for y in(.16,.84,1.52)]
        b.box(-1.15,1.15,2.95,4.45,-.75,-.69,'screen','Screen',use='tv',ua=dict(Kind='pc')); b.box(-1.21,1.21,2.89,4.51,-.69,-.6,'dark','ScreenBack',nc=1); b.box(-.1,.1,2.54,3.2,-.6,-.5,'steel','Stand',nc=1); b.box(-.5,.5,2.52,2.56,-.95,-.35,'steel','ScreenFoot',nc=1)
        b.box(-.8,.8,2.52,2.58,-1.8,-1.3,'dark','Keyboard',nc=1); [b.box(-.74,.74,2.58,2.6,-1.75+.12*i,-1.67+.12*i,'grey','Keys',nc=1) for i in range(4)]; b.oval(1.12,2.57,-1.55,.2,.14,.32,'dark','Mouse')
        m=('red','blue','yellow')[len(b.parts)%3]; b.cyl(1.75,2.70,-1.1,.32,.36,m,name='Mug',nc=1); b.cyl(1.75,2.885,-1.1,.27,.01,'choc',name='Coffee',nc=1); b.box(1.72,1.78,2.6,2.82,-1.36,-1.26,m,'MugHandle',nc=1); [b.add([-1.85+.03*i,2.53+.02*i,-1.2],[.72,.02,.95],'whiteboard',R=turn3(0,r.uniform(-9,9),0),name='Papers',nc=1) for i in range(3)]; b.rod((-1.95,2.6,-1.3),(-1.6,2.6,-1.0),.05,'blue','Pen',nc=1)
        k=r.randrange(3)
        if k==0: b.cyl(-1.35,2.66,-.55,.36,.28,'plaster_terra',name='Pot',nc=1); [leaf(b,(-1.35,2.75,-.55),(-1.35+.4*math.cos(q*1.26),3.2+.12*(q%2),-.55+.34*math.sin(q*1.26)),.16,'#5f9150') for q in range(5)]
        elif k==1: b.box(-1.7,-1.0,2.52,3.1,-.4,-.34,'oakw','PhotoFrame',nc=1); b.box(-1.62,-1.08,2.6,3.02,-.41,-.4,'sky','PhotoFrame',nc=1)
        else: b.box(-2.3,-1.4,2.52,2.66,-.75,-.2,'steel','PaperTray',nc=1); b.box(-2.26,-1.44,2.66,2.7,-.73,-.22,'white','Papers',nc=1)
        with b.at(0,0,-4.4,'B'): officechair(b,chairc)
def officechair(b,c='teal'):
    """swivel chair on five wheels (same seat as the other chairs)"""
    with b.group('Chair'):
        cushion(b,-.85,.85,1.32,1.62,-1.85,-.1,c,'Seat',.06,seat=1); b.cyl(0,.85,-.95,.18,.95,'steel',name='Leg',nc=1); b.box(-.6,.6,1.2,1.32,-1.5,-.4,'dark','SeatPlate',nc=1)
        for i in range(5): a=i*1.2566+.3; x,z=.85*math.cos(a),-.95+.85*math.sin(a); b.rod((0,.42,-.95),(x,.26,z),.13,'dark','Leg',nc=1); b.ball(x,.12,z,.24,'dark',name='ChairWheel',nc=1)
        b.box(-.09,.09,1.3,2.4,-.12,.02,'dark','BackBar',nc=1); b.box(-.74,.74,2.0,3.35,-.28,-.1,c,'Back'); roll(b,-.74,.74,3.35,-.19,.18,c); b.oval(0,2.6,-.27,1.36,1.25,.2,c,'Puff')
        for s in(-1,1): b.box(s*.86,s*.98,1.4,2.1,-.95,-.8,'dark','ArmBar',nc=1); b.box(s*.8,s*1.04,2.1,2.2,-1.4,-.5,'dark','ArmPad',nc=1)
def meeting(b,n=3,c='leather_dark',top='walnut'):
    dining(b,n,c,top,'black')
def printer(b):
    """big office copier with paper drawers, a glass top and a screen"""
    N=dict(nc=1)
    with b.group('Printer'):
        b.box(-1.2,1.2,.15,2.6,-2,0,'grey','Body',hx='#c4c9cd'); [b.ball(s*1.0,.1,q,.2,'dark',name='PrinterWheel',**N) for s in(-1,1) for q in(-1.8,-.2)]; [b.box(-1.12,1.12,.25+.56*i,.75+.56*i,-2.06,-2,'grey','PaperDrawer',hx='#dde1e4',**N) for i in range(3)]; [b.box(-.4,.4,.6+.56*i,.68+.56*i,-2.1,-2.05,'dark','DrawerGrip',**N) for i in range(3)]
        b.box(-1.0,1.0,2.6,3.0,-1.9,-.1,'dark','PrinterGap',**N); b.box(-.8,.8,2.62,2.68,-2.15,-.6,'grey','PaperTray',**N); [b.box(-.62,.62,2.68+.02*i,2.695+.02*i,-2.0,-.8,'whiteboard','Papers',**N) for i in range(2)]
        b.box(-1.25,1.25,3.0,3.6,-2.05,0,'whiteboard','Top'); b.box(-1.0,.75,3.6,3.63,-1.7,-.3,'dark','Glass',**N); b.box(-1.15,.9,3.63,3.95,-1.85,-.1,'whiteboard','ScanLid',hx='#e8ebed',**N); b.box(-.8,.6,3.95,4.05,-1.5,-.4,'grey','PaperFeed',**N); b.box(-.7,.5,4.05,4.07,-1.4,-.2,'whiteboard','Papers',**N)
        b.slope(.5,1.2,-2.3,3.45,-1.85,3.75,.08,'dark','PrintPanel',**N); b.box(.95,1.12,3.66,3.76,-2.1,-1.95,'neon_green','PrintButton',use='print',**N); b.slope(.56,.9,-2.24,3.52,-1.95,3.71,.02,'neon_blue','PrintScreen',hx='#bfe3ff',**N)
def reception(b,w=10,c='walnut',top='marble',name=None,glow='neon'):
    """reception desk, centre back edge is where staff stand"""
    r=luck(b,47); N=dict(nc=1); hx=STY[c]['hex']
    with b.group('ReceptionDesk'):
        b.box(-w/2,w/2,.18,3.4,-2.2,-1.2,c,'Desk'); b.box(-w/2+.1,w/2-.1,0,.18,-2.1,-1.25,'dark','DeskFoot',**N); b.box(-w/2-.15,w/2+.15,3.4,3.6,-2.6,-.9,top,'Top'); b.box(-w/2-.1,w/2+.1,3.33,3.4,-2.5,-1.0,'brass','TopLine',**N); b.box(-w/2,w/2,.18,.26,-2.24,-2.2,glow,'Glow',**N)
        n=round(w/.42); [b.box(-w/2+w*(i+.5)/n-.12,-w/2+w*(i+.5)/n+.12,.34,3.3,-2.29,-2.2,c,'DeskSlat',hx=tint(hx,r.uniform(.92,1.1)),**N) for i in range(n)]
        b.box(-w/2,w/2,2.4,2.55,-1.2,.2,c,'Shelf',**N); [b.box(s*(w/2-.12),s*w/2,0,2.55,-1.2,.1,c,'DeskEnd',**N) for s in(-1,1)]; b.box(-w/2+.3,-w/2+1.9,.1,2.35,-1.1,0,c,'DrawerUnit',hx=tint(hx,1.1),**N); [b.box(-w/2+.36,-w/2+1.84,.2+.72*i,.84+.72*i,0,.06,c,'Drawer',hx=tint(hx,1.18),**N) for i in range(3)]
        with b.at(w*.2,0,-.6,'B'): b.box(-.95,.95,2.75,3.95,-.1,-.03,'screen','Screen',use='tv',ua=dict(Kind='pc'),**N); b.box(-1,1,2.7,4,-.03,.05,'black','ScreenBack',**N); b.box(-.1,.1,2.55,2.8,.0,.1,'dark','ScreenFoot',**N); b.box(-.4,.4,2.55,2.6,-.2,.25,'dark','ScreenFoot',**N)
        b.box(w*.2-.7,w*.2+.7,2.55,2.61,-.2,.15,'dark','Keyboard',**N); [b.box(w*.2-.64,w*.2+.64,2.61,2.625,-.16+.1*i,-.09+.1*i,'grey','Keys',**N) for i in range(3)]
        x=-w*.35; b.cyl(x,3.92,-1.7,.46,.64,'marble_dark',name='Vase',**N); [leaf(b,(x,4.15,-1.7),(x+.6*math.cos(a),4.7+.2*math.sin(a*3),-1.7+.6*math.sin(a)),.2,'#5f9150') for a in[i*.9 for i in range(7)]]; [bloom(b,r,x+.36*math.cos(a),4.72+.14*(k%2),-1.7+.36*math.sin(a),.46,('petal_white','petal_pink')[k%2]) for k,a in enumerate([i*1.05 for i in range(6)])]; bloom(b,r,x,4.98,-1.7,.5,'petal_white')
        x=w*.02; b.cyl(x,3.66,-1.8,.5,.1,'brass',name='DeskBell',**N); b.oval(x,3.74,-1.8,.42,.3,.42,'brass','DeskBell'); b.ball(x,3.92,-1.8,.09,'dark',name='DeskBell',**N); [b.add([x+1.0+.02*i,3.62+.02*i,-1.75],[.62,.02,.86],'whiteboard',R=turn3(0,r.uniform(-7,7),0),name='Papers',**N) for i in range(3)]; b.rod((x+.85,3.7,-1.9),(x+1.25,3.7,-1.6),.05,'navyp','Pen',**N)
        with b.at(w*.42,3.6,-1.7): b.cyl(0,.04,0,.6,.08,'brass',name='LampFoot',**N); b.rod((0,.05,0),(0,.95,0),.07,'brass','LampPole',**N); b.cyl(0,1.15,0,.75,.5,'cream',name='Shade',light=[8,.45],use='lamp',**N)
        if name: b.sign(0,1.9,-2.3,w*.7,1.1,name,st=c,color='#ffe3b5',d=.06)
def lightbox(b,w,h,text,y,c='#ffffff',st='navyp'): b.sign(0,y,0,w,h,text,st=st,color=c,d=.35)
# ---------------------------------------------------------------- party
def roundtable(b,n=6,cloth='petal_white',c='gold',flower='petal_pink',d=5):
    r=luck(b,33)
    with b.group('PartyTable'):
        b.cyl(0,1.25,0,d,2.5,cloth,name='Cloth'); b.cyl(0,2.56,0,d+.2,.12,cloth,name='Top',nc=1); [b.oval(math.cos(i*.7854)*d*.485,1.2,math.sin(i*.7854)*d*.485,1.5,2.42,.34,cloth,'ClothFold',R=turn3(0,90-math.degrees(i*.7854),0)) for i in range(8)]
        b.cyl(0,2.66,0,1.5,.05,'gold',name='CentrePlate',nc=1); b.cyl(0,3,0,.42,.66,'glass',name='Vase',nc=1)
        for i in range(7): a=i*2.4; q=.12+.075*i; bloom(b,r,q*math.cos(a),3.75-.05*i,q*math.sin(a),.62,flower if i%2 else 'petal_white')
        for i in range(5): a=i*1.257+.4; leaf(b,(0,3.3,0),(.8*math.cos(a),3.35,.8*math.sin(a)),.26,'#6a9a55')
        [b.cyl(1.05*math.cos(a),2.76,1.05*math.sin(a),.2,.3,'glass',name='CandleGlass',nc=1) for a in(.5,2.6,4.7)]; [b.ball(1.05*math.cos(a),2.86,1.05*math.sin(a),.12,'neon_amber',name='CandleLight',nc=1) for a in(.5,2.6,4.7)]
        for i in range(n):
            with b.at(turn=360*i/n):
                z=d/2-.72; b.cyl(0,2.64,z,1.04,.03,c,name='UnderPlate',nc=1); b.cyl(0,2.67,z,.9,.05,'whiteboard',name='Plate',nc=1); b.box(-.18,.18,2.69,2.75,z-.24,z+.24,flower,'Napkin',nc=1); b.cyl(.68,2.8,z-.3,.24,.34,'glass',name='Glass',nc=1); [b.box(x-.03,x+.03,2.62,2.65,z-.34,z+.34,'gold','Spoon',nc=1) for x in(-.64,-.74)]
                with b.at(0,0,d/2+1.7):
                    b.seat(-.72,.72,1.4,1.6,-1.5,-.1,'petal_white'); b.oval(0,1.62,-.8,1.42,.22,1.36,'petal_white','Puff'); [b.box(x-.05,x+.05,1.6,3.5,-.18,-.08,c,'Back',nc=1) for x in(-.66,-.22,.22,.66)]; [b.box(-.7,.7,y,y+.1,-.19,-.07,c,'Back',nc=1) for y in(2.3,3.4)]; [b.rod((s*.76,0,q),(s*.66,1.42,q*.9-.05),.1,c,'Leg',nc=1) for s in(-1,1) for q in(-1.45,-.08)]
def flowerarch(b,w=8,h=9,f=('petal_pink','petal_white','petal_red')):
    with b.group('FlowerArch'):
        for s in(-1,1): b.box(s*w/2-.25,s*w/2+.25,0,h,-.25,.25,'whiteboard','Post')
        b.box(-w/2-.25,w/2+.25,h,h+.5,-.25,.25,'whiteboard','Beam'); R=random.Random(4); n=40
        for i in range(n):
            t=(i+.5)/n*(2*h+w); x,y=(-w/2,t) if t<h else ((-w/2+t-h,h+.3) if t<h+w else (w/2,2*h+w-t)); y=max(.5,y); leafy(b,R,x+R.uniform(-.2,.2),y,R.uniform(-.2,.2),R.uniform(.9,1.3),G2,.02)
            for k in range(2): bloom(b,R,x+R.uniform(-.6,.6),y+R.uniform(-.35,.35),(-.62,.62)[k]+R.uniform(-.1,.1),R.uniform(.62,.95),f[(i+k)%len(f)],eye=k==0)
def cake(b,tiers=4,c='petal_white',f='petal_pink'):
    with b.group('CakeTable'):
        b.cyl(0,1.25,0,4.6,2.5,'petal_white',name='Cloth'); b.cyl(0,2.55,0,4.8,.12,'gold',name='Top',nc=1); y=2.62
        for i in range(tiers):
            d=3.2-.68*i; b.cyl(0,y+.5,0,d,1,c if i%2==0 else f,name='Cake',nc=1,**(dict(use='cake') if i==0 else {})); b.cyl(0,y+.08,0,d+.12,.16,'gold',name='CakeRibbon',nc=1); 
            for k in range(3): a=k*2.1+i; bloom(b,random.Random(i*5+k),d/2*math.cos(a),y+1.02,d/2*math.sin(a),.62,'petal_red' if k%2 else f); [b.ball(d/2*math.cos(k*2.1+q*.42),y+.98,d/2*math.sin(k*2.1+q*.42),.14,'petal_white',name='Icing',nc=1) for q in range(5)]
            y+=1
        b.tri((1.5,2.66,-1.75),(1.9,2.66,-1.75),(1.7,2.66,-1.2),'steel',.04,'CakeServer'); b.rod((1.7,2.68,-1.7),(1.7,2.78,-2.15),.09,'gold','CakeServer',nc=1)
def dj(b,w=8):
    """music desk with two record players, a mixer with sliders and two loud speakers"""
    N=dict(nc=1)
    with b.group('MusicDesk'):
        b.box(-w/2,w/2,.1,3.4,-2.4,-.4,'dark','Desk'); b.box(-w/2-.08,w/2+.08,3.4,3.48,-2.5,-.3,'grey','DeskTop',hx='#3a3d42',**N); b.box(-w/2+.3,w/2-.3,.4,3,-2.46,-2.4,'dark','DeskFront',hx='#17181b',**N)
        [b.box(-w/2+.45+i*(w-.9)/12+.05,-w/2+.45+(i+1)*(w-.9)/12-.05,.6,.6+.35*q+.3,-2.5,-2.46,('neon_purple','neon_pink','neon_blue')[q%3],'DeskGlow',tag='DreamPulse',**N) for i in range(12) for q in[(2,4,6,3,5,2,4,6,5,3,4,2)[i]]]
        for s in(-1,1):
            b.box(s*2-1.1,s*2+1.1,3.48,3.62,-2.2,-.6,'grey','Deck',hx='#4a4e54',**N); b.cyl(s*2-.18,3.66,-1.4,1.44,.08,'grey',name='DeckPlate',**N); b.cyl(s*2-.18,3.72,-1.4,1.36,.04,'black',name='Record',**N); b.cyl(s*2-.18,3.745,-1.4,.46,.02,('red','teal')[s>0],name='RecordLabel',**N); b.cyl(s*2-.18,3.78,-1.4,.06,.08,'steel',name='DeckPin',**N); b.cyl(s*2+.85,3.72,-.9,.3,.2,'steel',name='DeckArm',**N); b.rod((s*2+.85,3.82,-.9),(s*2+.35,3.8,-1.7),.05,'steel','DeckArm',**N); b.box(s*2+.75,s*2+.95,3.62,3.68,-2.0,-1.3,'dark','DeckSlider',**N)
            x0=s*(w/2+1.8); b.box(x0-1.2,x0+1.2,.12,6.4,-2.2,0,'dark','Speaker'); [b.box(x0+q*1.1-.12,x0+q*1.1+.12,0,.12,-2.1,-.1,'steel','SpeakerFoot',**N) for q in(-1,1)]; b.box(x0-1.24,x0+1.24,6.4,6.5,-2.24,0,'grey','SpeakerTop',hx='#3a3d42',**N)
            for yy,q in((1.75,1.9),(4.1,1.6)): b.cyl(x0,yy,-2.24,q,.08,'grey','z','ConeRing',**N); b.cyl(x0,yy,-2.27,q*.86,.06,'charwood','z','Cone',**N); b.oval(x0,yy,-2.3,q*.36,q*.36,.16,'dark','Cone'); [b.cyl(x0+q*.46*math.cos(a),yy+q*.46*math.sin(a),-2.29,.09,.03,'steel','z','Bolt',**N) for a in(.78,2.36,3.93,5.5)]
            b.box(x0-.7,x0+.7,5.3,6.0,-2.26,-2.2,'charwood','Horn',**N); b.box(x0-.5,x0+.5,5.45,5.85,-2.28,-2.24,'dark','Horn',**N); b.box(x0-.35,x0+.35,.35,.55,-2.23,-2.2,'neon_pink','SpeakerLight',tag='DreamPulse',**N)
        b.box(-.75,.75,3.48,3.7,-2.2,-.7,'dark','MixerBox',**N); b.box(-.6,.6,3.7,3.74,-2.1,-1.7,'neon_pink','Mixer',use='music',**N); [b.box(-.55+.3*i,-.5+.3*i,3.7,3.72,-1.55,-.85,'grey','MixerLine',**N) for i in range(5)]; [b.box(-.62+.3*i,-.42+.3*i,3.71,3.8,-1.4+.12*((i*2)%4),-1.28+.12*((i*2)%4),('whiteboard','red')[i==2],'MixerSlider',**N) for i in range(5)]; b.rod((-.2,3.7,-.75),(-.45,4.6,-1.2),.05,'dark','Mic',**N); b.oval(-.47,4.68,-1.25,.2,.28,.2,'steel','Mic')
def dancefloor(b,w=20,d=16,s=4):
    C=('neon_pink','neon_blue','neon_purple','neon_amber'); N=dict(nc=1)
    with b.group('DanceFloor'):
        b.box(-w/2,w/2,-.02,.06,-d/2,d/2,'dark','DanceBase',**N)
        for i in range(int(w/s)):
            for j in range(int(d/s)): b.box(-w/2+s*i+.08,-w/2+s*(i+1)-.08,.0,.12,-d/2+s*j+.08,-d/2+s*(j+1)-.08,C[(i+j*2)%4],'DanceTile',tag='DreamPulse',**N); b.box(-w/2+s*i+.3,-w/2+s*(i+1)-.3,.12,.135,-d/2+s*j+.3,-d/2+s*(j+1)-.3,'glass','DanceGlass',**N)
        for q in(-1,1): b.box(-w/2-.4,w/2+.4,0,.14,q*(d/2),q*(d/2+.4),'brass','Edge',**N); b.box(q*(w/2),q*(w/2+.4),0,.139,-d/2,d/2,'brass','Edge',**N)
        b.spot(-1,1,1,2,-1,1,'DanceSpot',use='dance')
# ---------------------------------------------------------------- street and garden
def streetlamp(b,h=13,arm=3.2):
    """lights up at night; walk-through so nobody gets stuck"""
    with b.group('StreetLamp'):
        b.cyl(0,.1,0,1.15,.2,'dark',name='Foot',nc=1); b.cyl(0,.75,0,.62,1.2,'dark',name='Foot',nc=1); b.cyl(0,1.42,0,.7,.14,'dark',name='FootRing',nc=1); b.cyl(0,h*.36,0,.36,h*.6,'dark',name='Pole',nc=1); b.cyl(0,h*.80,0,.26,h*.34,'dark',name='Pole',nc=1); b.cyl(0,h*.655,0,.42,.16,'dark',name='PoleRing',nc=1)
        P=[(0,h-.45,0),(0,h+.05,-.35),(0,h+.22,-1.1),(0,h-.02,-arm+.5)]; [b.rod(p,q,.2,'dark','Arm',nc=1) for p,q in zip(P,P[1:])]; b.ball(0,h-.42,0,.34,'dark',name='PoleTop',nc=1)
        b.box(-.42,.42,h-.22,h+.02,-arm-.95,-arm+.75,'dark','LampHead',nc=1); b.box(-.36,.36,h-.32,h-.22,-arm-.85,-arm+.65,'neon_white','StreetLight',nc=1,light=[34,1.1],tag='DreamNight')
def parkbench(b,c='oakw'):
    with b.group('Bench'):
        for s in(-1,1):
            x=s*2.45; b.box(x-.1,x+.1,.1,1.3,-1.62,-1.42,'dark','Leg'); b.box(x-.1,x+.1,.1,1.3,-.4,-.2,'dark','Leg'); b.box(x-.12,x+.12,0,.12,-1.8,0,'dark','LegFoot',nc=1); b.box(x-.1,x+.1,1.16,1.3,-1.75,-.1,'dark','LegBar',nc=1); b.slope(x-.09,x+.09,-.18,1.3,.12,3.6,.18,'dark','BackBar',nc=1); b.box(x-.12,x+.12,2.1,2.22,-1.7,-.05,'dark','ArmRest',nc=1); b.box(x-.08,x+.08,1.5,2.1,-1.62,-1.48,'dark','ArmPost',nc=1)
        for q in(-1,1): b.seat(q*1.4-1.35,q*1.4+1.35,1.3,1.44,-1.8,-.1,c,tr=1)
        [b.box(-2.8,2.8,1.34,1.48,-1.8+.36*i,-1.52+.36*i,c,'Slat',nc=1,hx=tint(STY[c]['hex'],(1.,.94,1.05,.97,1.02)[i])) for i in range(5)]
        for i,y in enumerate((1.95,2.5,3.05)): b.add([0,y,-.17+.065*i*1.4],[5.6,.42,.12],c,R=turn3(7,0,0),name='Slat',nc=1,hx=tint(STY[c]['hex'],(.96,1.04,1.)[i]))
def bin(b):
    with b.group('Bin'): b.cyl(0,1.4,0,1.36,2.5,'dark',name='Bin'); b.cyl(0,.1,0,1.5,.2,'dark',name='BinFoot',nc=1); [b.box(math.cos(i*.7854)*.70-.09,math.cos(i*.7854)*.70+.09,.25,2.5,math.sin(i*.7854)*.70-.09,math.sin(i*.7854)*.70+.09,'oakw','BinSlat',nc=1) for i in range(8)]; b.cyl(0,2.66,0,1.56,.12,'steel',name='Lid',nc=1); b.cyl(0,2.78,0,.86,.12,'black',name='BinHole',nc=1); b.cyl(0,3.3,0,1.6,.1,'dark',name='BinRoof',nc=1); [b.box(s*.66-.05,s*.66+.05,2.7,3.28,-.05,.05,'dark','BinBar',nc=1) for s in(-1,1)]
def fence(b,x0,x1,h=3.4,st='whiteboard',step=1.5):
    """picket fence along X"""
    with b.group('Fence'):
        for y in(.9,2.4): b.box(x0,x1,y,y+.25,-.1,.1,st,'Rail')
        n=max(1,int((x1-x0)/step))
        for i in range(n+1): x=x0+(x1-x0)*i/n; b.box(x-.3,x+.3,.08,h-.3,-.22,-.1,st,'Picket',nc=1); b.add([x,h-.3,-.16],[.424,.424,.12],st,R=turn3(0,0,45),name='PicketTop',nc=1)
        b.box(x0,x1,0,h,-.05,.05,'white','FenceBlock',tr=1,noq=1)
def letterbox(b,c='red',n=''):
    with b.group('LetterBox'):
        b.box(-.14,.14,0,3,-.14,.14,'oakw','Post',nc=1); b.box(-.22,.22,0,.2,-.22,.22,'oakw','PostFoot',nc=1); b.box(-.55,.55,3,3.6,-1,.6,c,'Mailbox',nc=1,use='mail'); b.cyl(0,3.6,-.2,1.1,1.6,c,'z','MailTop',nc=1); b.box(-.45,.45,3.08,3.62,-1.04,-1,c,'MailDoor',nc=1,hx=tint(STY[c]['hex'],.85)); b.ball(0,3.62,-1.07,.12,'brass',name='MailKnob',nc=1); b.box(.56,.62,3.3,4.3,-.3,-.18,'yellow','Flag',nc=1); b.box(.56,.62,4.0,4.3,-.18,.22,'yellow','Flag',nc=1)
def fountain(b,d=16,h=5):
    with b.group('Fountain'):
        n=16; a_=math.tan(math.pi/n)
        for i in range(n):
            with b.at(turn=360/n*i): b.box(-d/2*a_,d/2*a_,0,1.5-.02*(i%2),d/2-.7,d/2-.06,'stone','Basin'); b.box(-(d/2+.12)*a_,(d/2+.12)*a_,1.5,1.72-.02*(i%2),d/2-.8,d/2+.14,'stone','BasinRim',nc=1); b.box(-(d/2+.06)*a_,(d/2+.06)*a_,0,.3,d/2-.1,d/2+.12,'stone','BasinFoot',nc=1)
        b.cyl(0,.6,0,d-.9,1.2,'water',name='FountainWater',nc=1); b.cyl(0,.05,0,d-.9,.1,'ctile_blue',name='BasinFloor'); b.cyl(0,.7,0,2.6,1.4,'stone',name='StemFoot'); b.cyl(0,h*.38,0,1.2,h*.64,'stone',name='Stem'); b.cyl(0,h*.42,0,1.6,.24,'stone',name='StemRing',nc=1); b.oval(0,h*.68,0,d*.38,h*.24,d*.38,'stone','BowlUnder')
        b.cyl(0,h*.7,0,d*.38,.5,'stone',name='Bowl'); b.cyl(0,h*.7+.3,0,d*.40,.14,'stone',name='BowlRim',nc=1); b.cyl(0,h*.7+.35,0,d*.34,.08,'water',name='FountainWater',nc=1); b.cyl(0,h*.85,0,.7,h*.3,'stone',name='Stem',nc=1); b.oval(0,h*.95,0,d*.17,h*.11,d*.17,'stone','TopBowl'); b.ball(0,h+.15,0,.95,'stone',name='Top',nc=1,use='fountain')
        [b.cyl(math.cos(i*1.57+.8)*d*.30,1.25,math.sin(i*1.57+.8)*d*.30,.24,.2,'steel',name='WaterJet',nc=1) for i in range(4)]
def busstop(b,name='CITY BUS'):
    with b.group('BusStop'):
        b.box(-6,6,8.5,8.7,-4,.2,'navyp','Roof'); [b.box(x0,x1,8.3,8.78,z0,z1,'steel','RoofEdge',nc=1) for x0,x1,z0,z1 in((-6.1,6.1,-4.1,-3.95),(-6.1,6.1,.15,.3),(-6.1,-5.95,-3.95,.15),(5.95,6.1,-3.95,.15))]; b.box(-5,5,8.42,8.5,-2.3,-2.0,'neon_white','StopLight',nc=1,light=[18,.7],tag='DreamNight'); b.box(-5.8,5.8,.6,8.2,-.1,0,'glass','Back'); [b.box(x-.07,x+.07,.4,8.4,-.16,.04,'steel','BackPost',nc=1) for x in(-1.95,1.95)]; b.box(-5.8,5.8,.45,.6,-.16,.04,'steel','BackRail',nc=1)
        for s in(-1,1): b.box(s*5.8,s*6,0,8.4,-.2,.1,'steel','Post'); b.box(s*5.9,s*6,.6,8.2,-3,-.2,'glass','Side',nc=1); b.box(s*5.86,s*6.02,0,8.4,-3.14,-3,'steel','SidePost',nc=1)
        for i in range(3): b.seat(-3.9+2.6*i,-1.5+2.6*i,1.3,1.44,-1.8,-.3,'oakw'); [b.box(-3.9+2.6*i,-1.5+2.6*i,1.44,1.47,-1.8+.5*q,-1.4+.5*q,'oakw','Slat',nc=1,hx=tint('#c39f70',(1,.93,1.04)[q])) for q in range(3)]
        b.box(-4,4,0,1.3,-1.2,-1,'steel','BenchLeg'); b.sign(0,9.05,-3.9,8,1.1,name,st='navyp',d=.2)
        b.box(4.35,5.6,2.6,6.4,-.24,-.12,'whiteboard','TimeTable',nc=1); b.box(4.45,5.5,5.7,6.25,-.26,-.24,'navyp','TimeTable',nc=1); [b.box(4.5,5.45,5.4-.32*i,5.5-.32*i,-.255,-.24,('grey','teal')[i%3==0],'TimeTable',nc=1) for i in range(8)]
        b.box(-5.6,-4.35,2.4,6.6,-.24,-.12,'aqua','Poster',nc=1); b.cyl(-4.98,5.2,-.26,.86,.03,'petal_yellow','z','Poster',nc=1); b.tri((-5.5,2.6,-.26),(-4.45,2.6,-.26),(-4.95,4.6,-.26),'coral',.02,'Poster')
def signpost(b,arms):
    """arms: (text, turn) boards on one post, each with an arrow end"""
    N=dict(nc=1)
    with b.group('SignPost'):
        b.cyl(0,5,0,.36,10,'dark',name='Post',**N); b.cyl(0,.5,0,.7,1.0,'dark',name='PostFoot',**N); b.cyl(0,.08,0,1.1,.16,'dark',name='PostFoot',**N); b.cyl(0,1.05,0,.8,.12,'gold',name='PostRing',**N); b.cyl(0,9.95,0,.56,.14,'gold',name='PostRing',**N); b.ball(0,10.35,0,.7,'gold',name='Knob',**N)
        for i,(t,a) in enumerate(arms):
            with b.at(0,9.2-1.25*i,0,turn=a):
                b.sign(0,0,-.25,6.4,1,t,st='green',color='#ffffff',d=.18); b.box(-3.2,3.2,-.5,.5,-.24,-.2,'green','SignBack',**N); [b.box(-3.26,3.26,q*.5-.05,q*.5+.05,-.45,-.17,'whiteboard','SignEdge',**N) for q in(-1,1)]; [b.box(s*3.2-.05,s*3.2+.05,-.5,.5,-.45,-.17,'whiteboard','SignEdge',**N) for s in(-1,1)]; b.cyl(0,0,0,.5,.5,'dark',name='SignClamp',**N)
def car_space(b,w=11,d=20): b.box(-w/2,-w/2+.35,0,.03,-d,0,'line','ParkingLine',nc=1); b.box(w/2-.35,w/2,0,.03,-d,0,'line','ParkingLine',nc=1)
def trampoline(b,d=12):
    with b.group('Trampoline'):
        b.cyl(0,2.2,0,d,.2,'dark',name='Bed',use='bounce'); n=16; a_=math.tan(math.pi/n)
        for i in range(n):
            with b.at(turn=360/n*i): b.box(-(d/2+.1)*a_,(d/2+.1)*a_,2.12,2.42-.03*(i%2),d/2-.55,d/2+.25,'blue','Pad',nc=1); (b.rod((0,0,d/2+.1),(0,2.2,d/2-.05),.2,'steel','Leg',nc=1) if i%2==0 else None); (b.cyl(0,4.6,d/2+.3,.14,4.6,'steel',name='NetPost',nc=1),b.ball(0,6.95,d/2+.3,.26,'yellow',name='NetPost',nc=1)) if i%2==0 else None
        b.box(-1.2,1.2,0,1.1,-d/2-2,-d/2-.4,'oakw','Step')
def bbq(b):
    with b.group('Grill'):
        b.box(-1.8,1.8,.35,2.5,-1.6,-.25,'dark','Body'); [b.box(s*.05,s*1.7,.5,2.2,-1.66,-1.6,'steel','GrillDoor',nc=1) for s in(-1,1)]; [b.box(s*.25-.05,s*.25+.05,1.1,1.8,-1.76,-1.66,'dark','GrillHandle',nc=1) for s in(-1,1)]; b.box(-1.85,1.85,2.5,2.8,-1.72,-.2,'steel','GrillFront',nc=1); [b.cyl(-1.2+.6*i,2.65,-1.78,.24,.12,'dark','z','Knob',nc=1) for i in range(5)]
        b.box(-1.7,1.7,2.8,2.86,-1.6,-.3,'steel','Hob',nc=1,use='cook',ua=dict(Dishes='Burger|Grilled corn|Kebab',What='Grill')); [b.box(-1.6+.29*i,-1.54+.29*i,2.86,2.9,-1.55,-.35,'black','GrillBar',nc=1) for i in range(12)]; b.cyl(-.5,2.98,-.95,.8,.16,'choc',name='Pot',nc=1); b.cyl(.5,2.98,-1.1,.7,.14,'choc',name='Patty',nc=1)
        b.slope(-1.8,1.8,-.2,2.9,.35,4.3,.12,'dark','Lid',nc=1); b.cyl(0,4.3,.12,.12,2.6,'steel','x','LidHandle',nc=1); [b.box(s*1.85,s*2.9,2.5,2.62,-1.55,-.35,'oakw','SideTable',nc=1) for s in(-1,1)]; [b.cyl(s*1.5,.2,z,.4,.16,'tyre','x','GrillWheel',nc=1) for s in(-1,1) for z in(-1.4,-.45)]
def roller(b,w,h=9,c='whiteboard'):
    """garage door that rolls up; centre, on the wall line"""
    with b.group('GarageDoor'): b.box(-w/2,w/2,0,h,-.12,.12,c,'GarageDoor',door='roller')
def lantern(b,y=8,c='brass',r=12):
    with b.group('Lantern'):
        b.box(-.32,.32,y+.04,y+1.06,-.87,-.23,'neon',name='Shade',nc=1,light=[r,.6],use='lamp'); [b.box(sx*.33-.05,sx*.33+.05,y,y+1.1,z-.05,z+.05,c,'LanternBar',nc=1) for sx in(-1,1) for z in(-.88,-.22)]; b.box(-.42,.42,y-.08,y+.04,-.97,-.13,c,'LanternFoot',nc=1)
        b.wedge(-.47,.47,y+1.1,y+1.5,-1.02,-.55,c,'B','LanternTop',nc=1); b.wedge(-.47,.47,y+1.1,y+1.5,-.55,-.08,c,'F','LanternTop',nc=1); b.ball(0,y+1.55,-.55,.18,c,name='LanternKnob',nc=1); b.box(-.08,.08,y+.9,y+1.05,-.3,0,c,'Bracket',nc=1); b.box(-.22,.22,y+.5,y+1.35,-.07,0,c,'WallPlate',nc=1)
def poolsteps(b,w=6,n=5,d=1.6,st='ctile_blue',rails=True):
    """steps down into a pool; origin the pool edge, water towards -Z. Dark edges you can see under water, a steel rail to hold on"""
    for i in range(n): b.box(-w/2,w/2,-8,-.6-1.3*i,-d*(i+1),-d*i,st,'PoolStepsIn'); b.box(-w/2+.02,w/2-.02,-.6-1.3*i,-.57-1.3*i,-d*(i+1)+.04,-d*(i+1)+.3,'navy','StepEdge',nc=1,noq=1)
    for s in((-1,1) if rails else ()):
        x=s*(w/2-.35); P=[(x,.3,1.0),(x,3.0,.8),(x,3.3,.2),(x,3.0,-.5),(x,1.35,-2.6),(x,-1.0,-5.2),(x,-3.6,-5.5)]
        for i,(p,q) in enumerate(zip(P,P[1:])): b.rod(p,q,.17,'steel','PoolRail',nc=1,noq=1); b.ball(*p,.18,'steel',name='PoolRail',nc=1,noq=1)
        b.cyl(x,.48,1.0,.42,.08,'steel',name='RailFoot',nc=1,noq=1)
def poolladder(b):
    """steel ladder over the edge; origin the pool edge, water towards -Z"""
    with b.group('PoolLadder'):
        for s in(-1,1):
            x=s*.8; P=[(x,.35,1.3),(x,2.7,1.15),(x,3.15,.6),(x,2.75,.0),(x,.2,-.35),(x,-4.6,-.42)]
            for p,q in zip(P,P[1:]): b.rod(p,q,.16,'steel','LadderRail',nc=1,noq=1); b.ball(*q,.17,'steel',name='LadderRail',nc=1,noq=1)
            b.cyl(x,.48,1.3,.4,.07,'steel',name='RailFoot',nc=1,noq=1)
        for i in range(4): b.box(-.75,.75,-.75-1.1*i,-.62-1.1*i,-.75,-.3,'steel','LadderStep',nc=1,noq=1)
def groundpool(b,x0,x1,z0,z1,cope='stone',steps='B',rails=True):
    """swimming pool in the ground, 8 deep, with a mosaic line, lanes, ladders and lights. returns the hole to cut out of the garden"""
    with b.group('Pool'):
        b.box(x0-1,x1+1,-9,-8,z0-1,z1+1,'ctile_blue','PoolFloor')
        for a in((x0-1,x1+1,z0-1,z0),(x0-1,x1+1,z1,z1+1),(x0-1,x0,z0,z1),(x1,x1+1,z0,z1)): b.box(a[0],a[1],-8,.15,a[2],a[3],'ctile_blue','PoolWall')
        for a in((x0-1.6,x1+1.6,z0-1.6,z0+.12),(x0-1.6,x1+1.6,z1-.12,z1+1.6),(x0-1.6,x0+.12,z0+.12,z1-.12),(x1-.12,x1+1.6,z0+.12,z1-.12)): b.box(a[0],a[1],.15,.45,a[2],a[3],cope,'PoolEdge')
        b.water(x0,x1,-8,0,z0,z1)
        for x in((x0+x1)/2-(x1-x0)/4,(x0+x1)/2+(x1-x0)/4): b.box(x-1.2,x+1.2,-3,-2.4,z0,z0+.1,'neon_blue','PoolLight',nc=1,light=[20,.8]); b.box(x-1.35,x+1.35,-3.15,-2.25,z0,z0+.05,'steel','LightRing',nc=1,noq=1)
        # a band of small dark tiles at the water line, the gutter in the edge, lanes on the floor
        for st,y0,y1,t in(('navy',-.95,-.35,.05),('pool_tile',-1.15,-.95,.06)):
            for a in((x0,x1,z0,z0+t),(x0,x1,z1-t,z1)): b.box(a[0],a[1],y0,y1,a[2],a[3],st,'WaterLine',nc=1,noq=1)
            for a in((x0,x0+t),(x1-t,x1)): b.box(a[0],a[1],y0,y1,z0+t,z1-t,st,'WaterLine',nc=1,noq=1)
        for z in(z0-.95,z1+.75): b.box(x0-.75,x1+.75,.45,.47,z,z+.2,'dark','PoolGutter',nc=1,noq=1)
        for x in(x0-.95,x1+.75): b.box(x,x+.2,.45,.47,z0-.75,z1+.75,'dark','PoolGutter',nc=1,noq=1)
        long=x1-x0>=z1-z0; w=(z1-z0) if long else (x1-x0); n=max(1,int(w//9))
        for i in range(n):
            q=(z0 if long else x0)+w*(i+.5)/n; A=(x0+5,x1-5,q-.35,q+.35) if long else (q-.35,q+.35,z0+5,z1-5); b.box(A[0],A[1],-8,-7.97,A[2],A[3],'navy','LaneLine',nc=1,noq=1)
            for e in(0,1): b.box(*((A[e]-.35+.0*e,A[e]+.35) if long else (q-1.2,q+1.2)),-8,-7.965,*((q-1.2,q+1.2) if long else (A[2+e]-.35,A[2+e]+.35)),'navy','LaneLine',nc=1,noq=1)
        b.cyl((x0+x1)/2,-7.95,(z0+z1)/2,1.4,.06,'steel',name='FloorDrain',nc=1,noq=1)
        T={'B':((x0+x1)/2,z1,'F'),'F':((x0+x1)/2,z0,'B'),'R':(x1,(z0+z1)/2,'L'),'L':(x0,(z0+z1)/2,'R')}
        with b.at(T[steps][0],0,T[steps][1],T[steps][2]): poolsteps(b,rails=rails)
        o={'B':'F','F':'B','L':'R','R':'L'}[steps]; e=((x1-x0)/2-3) if o in 'FB' else ((z1-z0)/2-3)
        for s in((-1,1) if w>14 else (1,)) if rails else ():
            with b.at(T[o][0]+(s*e if o in 'FB' else 0),0,T[o][1]+(s*e if o in 'LR' else 0),T[o][2]): poolladder(b)
    return (x0-1,x1+1,z0-1,z1+1)
