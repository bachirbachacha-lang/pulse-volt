"""More original furniture and street things. Origin: floor, middle of the back edge, front looks along -Z (unless it says centre)."""
from furniture import *
import random
def npc(b,x,z,face,name,role,lines,shirt='#3a9a98',pants='#2f3237',pose='stand',y=0):
    """a person who lives here: appears when players are near"""
    with b.at(x,y,z,face): b.spot(-.5,.5,0,.1,-.5,.5,'PersonSpot',use='npc',ua=dict(Name=name,Role=role,Lines='|'.join(lines),Shirt=shirt,Pants=pants,Pose=pose))
# ---------------------------------------------------------------- school
def schair(b,c='teal'):
    b.seat(-.7,.7,1.25,1.45,-1.5,-.1,c); b.box(-.7,.7,1.9,3,-.18,-.04,c,'Back')
    for s in(-1,1): b.box(s*.58,s*.7,0,1.25,-1.35,-.15,'steel','Leg',nc=1)
def sdesk(b,c='teal',i=0):
    """centre of the desk; the student looks along -Z"""
    with b.group('SchoolDesk'):
        b.box(-1.5,1.5,2.3,2.45,-.9,.6,'oakw','Top')
        for s in(-1,1): b.box(s*1.32,s*1.45,0,2.3,-.75,.45,'steel','Leg')
        if i%3==0: b.box(-.7,0,2.45,2.55,-.5,0,('book1','book2','mustard')[i%4%3],'Book',nc=1)
        elif i%3==1: b.box(.3,1.1,2.45,2.65,-.6,-.35,('pink','blue','lime')[i%5%3],'PencilCase',nc=1)
        with b.at(0,0,2): schair(b,c)
def tdesk(b,c='walnut'):
    """teacher's desk, centre; teacher sits at +Z side looking along -Z"""
    with b.group('TeacherDesk'):
        b.box(-3,3,2.45,2.65,-1.2,1.2,c); b.box(-3,-1.6,0,2.45,-1.1,1.1,c); b.box(2.8,3,0,2.45,-1.1,1.1,c); b.box(-1.6,2.8,.8,2.45,-1.05,-.9,c)
        b.ball(2,2.95,-.4,.55,'red',name='Apple',nc=1); b.box(-2.6,-1.6,2.65,2.95,-.7,.1,'book2','Books',nc=1)
        with b.at(.2,0,-.35,'B'): b.box(-.95,.95,2.7,3.95,-.12,-.04,'screen','Screen',nc=1,use='tv',ua=dict(Kind='pc')); b.box(-1,1,2.66,4,-.04,.04,'grey','Laptop',nc=1)
        with b.at(.2,0,3.3): chair(b,'leather_dark')
def board(b,w=11,subject='Maths',h=5.4,y=3):
    """smart board with quiz questions"""
    with b.group('SmartBoard'):
        b.box(-w/2-.2,w/2+.2,y-.2,y+h+.2,-.14,0,'lightgrey','Frame',nc=1); b.box(-w/2,w/2,y,y+h,-.2,-.14,'screen','Screen',nc=1,use='quiz',ua=dict(Kind='board',Subject=subject)); b.box(-w/2,w/2,y-.35,y-.2,-.4,0,'steel','Tray',nc=1)
def noticeboard(b,w=6,h=3.4,y=4.2,k=0):
    with b.group('NoticeBoard'):
        b.box(-w/2,w/2,y,y+h,-.1,0,'cork','Board',nc=1)
        for i in range(int(w/1.15)):
            x=-w/2+.65+i*1.12; q=(i*7+k)%5; b.box(x-.42,x+.42,y+.4+.25*(q%3),y+1.9+.25*(q%2),-.14,-.1,('petal_yellow','petal_pink','whiteboard','mint','petal_blue')[q],'Notice',nc=1)
def clock(b,y=9,d=2):
    """real clock: the hands follow the time in the game"""
    with b.group('Clock'): b.cyl(0,y,-.08,d,.16,'dark','z','ClockRim',nc=1); b.cyl(0,y,-.17,d*.88,.04,'whiteboard','z','ClockFace',nc=1,use='clock',ua=dict(Size=d))
def locker(b,n=6,c='teal',w=1.5,h=7.2):
    with b.group('Lockers'):
        b.box(-n*w/2,n*w/2,0,h,-1.6,0,'grey','LockerBody')
        for i in range(n):
            x=-n*w/2+w*i; b.box(x+.05,x+w-.05,.25,h-.2,-1.72,-1.6,c,'LockerDoor',nc=1,**(dict(use='locker') if i%3==1 else {})); b.box(x+w-.3,x+w-.2,3.4,4,-1.8,-1.72,'steel','LockerHandle',nc=1); b.box(x+.35,x+w-.35,h-1.2,h-.9,-1.75,-1.72,'dark','Vent',nc=1)
def canteen(b,c='orange'):
    """long table, benches both sides; centre"""
    with b.group('CanteenTable'):
        b.box(-3.6,3.6,2.3,2.5,-1.2,1.2,'whiteboard','Top')
        for x in(-2.4,2.4): b.box(x-.15,x+.15,0,2.3,-.9,.9,'steel','Leg')
        for s in(-1,1):
            for i in range(3):
                x=-2.4+2.4*i
                with b.at(x,0,s*2.3,'F' if s>0 else 'B'): b.seat(-1.1,1.1,1.2,1.4,-.7,.7,c); 
            b.box(-3.4,3.4,0,1.2,s*2.3-.1,s*2.3+.1,'steel','Leg',nc=1)
def food(b,x,y,z,k):
    if k%6==0: b.cyl(x,y+.18,z,.8,.3,'bread',name='Food',nc=1); b.cyl(x,y+.36,z,.7,.08,'red',name='Food',nc=1)
    elif k%6==1: b.cyl(x,y+.14,z,.85,.22,'pink',name='Food',nc=1); b.cyl(x,y+.2,z,.28,.24,'choc',name='Food',nc=1)
    elif k%6==2: b.box(x-.4,x+.4,y+.02,y+.4,z-.25,z+.25,'bread','Food',nc=1)
    elif k%6==3: b.cyl(x,y+.2,z,.5,.36,'choc',name='Food',nc=1); b.ball(x,y+.45,z,.55,'petal_pink',name='Food',nc=1)
    elif k%6==4: b.ball(x-.2,y+.24,z,.45,'orange',name='Food',nc=1); b.ball(x+.22,y+.24,z+.1,.45,'lime',name='Food',nc=1)
    else: b.wedge(x-.35,x+.35,y+.02,y+.5,z-.4,z+.4,'petal_yellow','B','Food',nc=1)
def servery(b,w=14,items='Pasta|Salad bowl|Fruit cup',what='Lunch'):
    """serving counter; origin back wall, staff stand between"""
    with b.group('Servery'):
        b.box(-w/2,w/2,0,3,-1.4,0,'steel','BackUnit'); b.box(-w/2,w/2,3,3.15,-1.5,0,'white'); b.box(-w/2+1,-w/2+3.4,3.15,3.2,-1.2,-.3,'screen','Hob',nc=1,use='cook'); b.cyl(-w/2+1.7,3.55,-.75,1,.7,'steel',name='Pot',nc=1); b.box(w/2-3,w/2-1.4,3.15,3.19,-1.2,-.3,'grey','Sink',nc=1); tap(b,w/2-2.2,3.15,-.2,1,.75,3.19)
        b.box(-w/2,w/2,0,2.9,-7,-5.4,'teal','Counter'); b.box(-w/2-.1,w/2+.1,2.9,3.05,-7.6,-5.3,'steel','Top'); b.box(-w/2,w/2,4.6,4.7,-6.9,-5.6,'glass','Guard',nc=1); b.box(-w/2,w/2,3.05,4.6,-6.9,-6.84,'glass','Guard',nc=1)
        n=int(w/2.2)
        for i in range(n): x=-w/2+w*(i+.5)/n; b.box(x-.85,x+.85,3.05,3.12,-6.6,-5.7,'whiteboard','Dish',nc=1); food(b,x-.35,3.1,-6.15,i); food(b,x+.4,3.1,-6.1,i+2)
        b.box(-.8,.8,3.05,3.1,-7.5,-7,'orange','Tray',nc=1,use='order',ua=dict(Items=items,What=what))
def labbench(b,n=3):
    """science bench, centre; stools on +Z side"""
    w=n*3
    with b.group('LabBench'):
        b.box(-w/2,w/2,2.75,2.95,-1.4,1.2,'dark','Top'); b.box(-w/2+.2,w/2-.2,0,2.75,-1.2,.2,'whiteboard','Body')
        b.box(-w/2+.4,-w/2+1.8,2.95,2.98,-.9,.1,'steel','Sink',nc=1); tap(b,-w/2+1.1,2.95,-1,1,.7,2.98)
        with b.group('LabKit'):
            b.box(-.9,1.6,2.95,3.02,-.5,.5,'lightgrey','Mat',nc=1); b.cyl(0,3.37,0,.6,.7,'glass',name='Beaker',nc=1); b.cyl(0,3.25,0,.52,.42,'teal',name='Liquid',nc=1,use='lab')
            for i,c in enumerate(('petal_red','petal_yellow','petal_blue')): b.cyl(.7+.35*i,3.3,0,.2,.56,c,name='Tube',nc=1)
        for i in range(n):
            x=(i-(n-1)/2)*3
            with b.group('Stool'), b.at(x,0,2.1): b.cyl(0,1,0,.25,2,'steel',nc=1); b.cyl(0,.05,0,1.2,.1,'steel',nc=1); b.seat(-.6,.6,2,2.2,-.6,.6,'dark')
def easel(b,i=0):
    with b.group('Easel'):
        for s in(-1,1): b.box(s*.9,s*1.05,0,6.4,-.25,-.1,'oakw','Leg',nc=1)
        b.box(-1.3,1.3,2,2.15,-.7,-.1,'oakw','Ledge',nc=1); b.box(-1.5,1.5,2.15,5.6,-.45,-.3,'whiteboard','Canvas',nc=1,use='paint',ua=dict(Kind='canvas',Seed=i+1)); b.box(-.1,.1,0,5.4,.5,.65,'oakw','Leg',nc=1)
def drums(b):
    with b.group('Drums'):
        b.cyl(0,1.5,-2,2.8,1.6,'red','z','BassDrum',nc=1); b.cyl(0,1.5,-2.82,2.5,.05,'whiteboard','z','Skin',nc=1,use='drums')
        for x,z,y,d,l in((-1.5,-1.3,2.6,1.5,.7),(1.6,-1.2,2.2,1.8,1),(-.6,-2,3.5,1.2,.8),(.7,-2,3.5,1.2,.8)): b.cyl(x,y,z,d,l,'red',name='Drum',nc=1); b.cyl(x,y+l/2+.02,z,d*.95,.05,'whiteboard',name='Skin',nc=1)
        for x in(-2.4,2.5): b.cyl(x,2.1,-2,.1,4.2,'steel',name='Stand',nc=1); b.cyl(x,4.2,-2,1.7,.06,'gold',name='Cymbal',nc=1)
        b.cyl(0,.7,0,1.2,1.4,'dark',name='StoolBase'); b.seat(-.6,.6,1.4,1.6,-.6,.6,'dark')
def xylophone(b,n=10):
    """each bar is a note: click it"""
    S=(0,2,4,5,7,9,11,12,14,16,17,19); C=('red','orange','yellow','lime','green','teal','blue','purple','pink','red','orange','yellow')
    with b.group('Xylophone'):
        w=n*.5
        for s in(-1,1): b.box(s*(w/2-.1),s*(w/2+.05),0,2.6,-1.4,-.2,'oakw','Leg')
        b.box(-w/2,w/2,2.55,2.7,-1.5,-.1,'oakw','Frame')
        for i in range(n): x=-w/2+.25+.5*i; d=.6-.03*i; b.box(x-.2,x+.2,2.7,2.82,-.8-d,-.8+d,C[i],'Bar',nc=1,use='note',ua=dict(N=S[i]-7))
def globe(b,y=0,d=2.2):
    with b.group('Globe'):
        b.cyl(0,y+.1,0,d*.7,.2,'walnut',name='Foot',nc=1); b.cyl(0,y+.5,0,.15,.8,'brass',name='Pin',nc=1); b.ball(0,y+.7+d/2,0,d,'blue',name='Earth',nc=1,use='globe')
        for x,yy,z,q in((-.25,.2,-.38,.42),(.28,-.15,-.36,.36),(.42,.2,.2,.34),(-.35,-.2,.34,.4),(.05,.42,.05,.3)): b.ball(x*d,y+.7+d/2+yy*d,z*d,q*d,'green',name='Land',nc=1)
def aquarium(b,w=6,h=3.4,y=2.6):
    with b.group('Aquarium'):
        b.box(-w/2,w/2,0,y,-2,0,'walnut','Cabinet'); b.box(-w/2,w/2,y,y+h,-2,0,'water_clear','Tank',nc=1); b.box(-w/2,w/2,y+h,y+h+.3,-2.05,.02,'dark','Lid',nc=1); b.box(-w/2+.04,w/2-.04,y+.02,y+.3,-1.95,-.05,'sand_floor','Gravel',nc=1)
        b.box(-w/2+.05,w/2-.05,y+.3,y+h,-.15,-.05,'blue','Screen',nc=1,use='tv',ua=dict(Kind='fish'))
        for x,c in((-w*.3,'green'),(w*.1,'lime'),(w*.35,'green')): b.box(x-.1,x+.1,y+.3,y+2.1,-1,-.8,c,'Weed',nc=1)
# ---------------------------------------------------------------- sport and play
def hoop(b,y=9.4,wall=True):
    """basketball hoop; origin the wall"""
    with b.group('Hoop'):
        if not wall: b.box(-.35,.35,0,y+1.4,-.3,.4,'navyp','Post'); b.box(-.25,.25,y+.2,y+.8,-3,0,'navyp','Arm',nc=1)
        with b.at(0,0,0 if wall else -2.4):
            b.box(-3,3,y-.4,y+3.6,-1,-.8,'whiteboard','Backboard'); b.box(-1,1,y+.4,y+1.9,-1.06,-1,'red','Target',nc=1); b.box(-.9,.9,y+.5,y+1.8,-1.08,-1.05,'whiteboard','Target',nc=1)
            if wall: b.box(-.3,.3,y+.4,y+1.2,-.8,0,'steel','Arm',nc=1)
            for i in range(10):
                a=math.pi*2*i/10
                with b.at(1.0*math.cos(a),y,-2.15+1.0*math.sin(a),turn=-math.degrees(a)): b.box(-.07,.07,-.07,.07,-.33,.33,'orange','Rim',nc=1); b.box(-.03,.03,-1.3,-.07,-.05,.05,'whiteboard','Net',nc=1)
            b.spot(-.6,.6,y-.9,y-.1,-2.75,-1.55,'HoopZone')
def ballrack(b):
    with b.group('BallRack'):
        for y in(.8,2.4): b.box(-2,2,y,y+.12,-1.3,-.1,'steel','Shelf',nc=1)
        for s in(-1,1): b.box(s*1.95,s*2.1,0,3.4,-1.3,-.1,'steel','Side')
        for y in(.92,2.52):
            for i in range(3): b.ball(-1.3+1.3*i,y+.55,-.7,1.05,'orange',name='RackBall',nc=1,**(dict(use='take',ua=dict(Item='Basketball')) if y>2 and i==1 else {}))
def goal(b,w=14,h=6.4):
    with b.group('Goal'):
        for s in(-1,1): b.cyl(s*w/2,h/2,0,.4,h,'whiteboard',name='Post'); b.box(s*w/2-.05,s*w/2+.05,0,h,0,2.8,'glass_rail','Net')
        b.cyl(0,h,0,.4,w,'whiteboard','x','Bar',nc=1); b.box(-w/2,w/2,0,h,2.75,2.85,'glass_rail','Net'); b.box(-w/2,w/2,h-.05,h,0,2.8,'glass_rail','Net',nc=1); b.spot(-w/2,w/2,0,h,.6,2.6,'GoalZone',use='goal')
def swings(b,n=3):
    """centre; swings move along Z"""
    w=n*3.4+1
    with b.group('Swings'):
        b.cyl(0,9,0,.45,w,'red','x','Beam')
        for s in(-1,1):
            for q in(-1,1): b.slope(s*w/2-.2,s*w/2+.2,q*3,0,0,9.1,.4,'red','Leg')
        for i in range(n):
            x=(i-(n-1)/2)*3.4
            with b.group('Swing'):
                b.seat(x-.95,x+.95,1.5,1.7,-.55,.55,('blue','yellow','green')[i%3],'SwingSeat',nc=1,use='swing',ua=dict(PivotY=7.4))
                for s in(-1,1): b.box(x+s*.85-.04,x+s*.85+.04,1.7,8.9,-.04,.04,'steel','Chain',nc=1,noq=1)
def slide(b,h=6,c='yellow'):
    """steps at +Z, slides down to -Z; centre of the platform"""
    with b.group('Slide'):
        for i in range(6): b.box(-1.1,1.1,h*i/6,h*(i+1)/6-(.05 if i==5 else 0),1.6+1.1*(5-i),1.6+1.1*(6-i),'blue','Step')
        b.box(-1.5,1.5,h-.3,h,-1.6,1.6,'blue','Platform')
        for s in(-1,1): b.box(s*1.5,s*1.65,h-.3,h+2.6,-1.6,1.6,'red','Side'); b.box(s*1.35,s*1.6,0,h-.3,-1.5,-1.2,'red','Post'); b.slope(s*1.25,s*1.45,-1.6,h+.5,-10.6,1.1,1.1,'red','Side')
        b.slope(-1.25,1.25,-1.6,h-.15,-10.6,.55,.3,c,'SlideBed',use='conveyor',ua=dict(Speed=20)); b.box(-1.25,1.25,.4,.74,-12.4,-10.6,c,'SlideEnd')
def roundabout(b,d=8):
    """spins when somebody sits on it; centre"""
    with b.group('Roundabout'):
        b.cyl(0,.35,0,1,.7,'steel',name='Hub'); b.cyl(0,.75,0,d,.3,'teal',name='Disc',use='spin'); b.cyl(0,1.9,0,.4,2.2,'steel',name='Mast',nc=1)
        for i in range(4):
            with b.at(turn=90*i): b.seat(-.9,.9,.95,1.2,-d/2+.5,-d/2+2,('red','yellow','orange','lime')[i],'SpinSeat'); b.box(-.06,.06,2.8,2.95,-d/2+1,0,'steel','Bar',nc=1); b.box(-.06,.06,.9,2.9,-d/2+.9,-d/2+1.05,'steel','Bar',nc=1)
def climb(b):
    """climbing frame with real ladders; centre"""
    with b.group('ClimbingFrame'):
        for x in(-3,3):
            for z in(-3,3): b.box(x-.2,x+.2,0,10.5,z-.2,z+.2,'green','Post')
        b.box(-3.15,3.15,5.9,6.2,-3.15,3.15,'oakw','Deck'); 
        for q in(-1,1): b.box(-3,3,6.2,8.4,q*2.95-.07,q*2.95+.07,('red','yellow')[q>0],'Panel')
        b.truss(-4.2,0,0,8); b.gable(-3.2,3.2,-3.2,3.2,10.5,2.6,'red','yellow',.5,.35)
        for i in range(5): b.box(3.2+2*i,3.6+2*i,7.6,7.8,-1.3,1.3,'yellow','MonkeyBar',nc=1)
        for z in(-1.3,1.3): b.box(3.2,11.8,7.8,8,z-.1,z+.1,'green','Beam',nc=1); b.box(11.6,11.9,0,8,z-.15,z+.15,'green','Post')
def sandpit(b,w=12,d=10):
    with b.group('Sandpit'):
        for s in(-1,1): b.box(-w/2,w/2,0,.7,s*(d/2-.6),s*d/2,'oakw','Edge'); b.box(s*(w/2-.6),s*w/2,0,.7,-d/2+.6,d/2-.6,'oakw','Edge')
        b.box(-w/2+.6,w/2-.6,0,.35,-d/2+.6,d/2-.6,'sand_floor','Sand')
        b.cyl(-2,.9,1,1.6,1.1,'sand_floor',name='Castle'); b.cyl(-.3,.75,1.6,1.2,.8,'sand_floor',name='Castle'); b.box(-2.05,-1.95,1.4,2.4,.95,1.05,'oakw','Stick',nc=1); b.box(-1.95,-1.3,1.95,2.35,.97,1.03,'red','Flag',nc=1); b.cyl(2.4,.7,-1.6,.9,.7,'blue',name='Bucket',nc=1)
def seesaw(b):
    with b.group('Seesaw'):
        b.wedge(-.6,.6,0,1.5,-.9,0,'red','B','Base'); b.wedge(-.6,.6,0,1.5,0,.9,'red','F','Base')
        b.box(-.5,.5,1.5,1.75,-5.5,5.5,'yellow','Plank',use='seesaw')
        for s,f in((-1,'B'),(1,'F')):
            with b.at(0,0,s*4.6,f): b.seat(-.6,.6,1.76,1.95,-.6,.6,'blue','SawSeat'); b.box(-.6,.6,2.6,2.75,-1.3,-1.15,'steel','Handle',nc=1); b.box(-.07,.07,1.75,2.7,-1.3,-1.15,'steel','Handle',nc=1)
# ---------------------------------------------------------------- cafe, shop
def menu(b,lines,w=4,h=3,y=6.4,c='#fff3dc',st='blackboard'):
    b.box(-w/2-.12,w/2+.12,y-.12,y+h+.12,-.12,0,'oakw','MenuFrame',nc=1); b.box(-w/2,w/2,y,y+h,-.17,-.12,st,'Menu',nc=1,text=lines,tc=c)
def till(b,items,what,y=3.45,c='dark'):
    with b.group('Till'): b.box(-.55,.55,y,y+.25,-.9,-.1,c,nc=1); b.box(-.6,.6,y+.3,y+1.05,-.55,-.4,c,'Till',nc=1,use='order',ua=dict(Items=items,What=what)); b.box(-.1,.1,y+.2,y+.4,-.5,-.4,c,nc=1)
def pastrycase(b,w=5,items='Croissant|Donut|Cupcake',what='Fresh from the oven',y=0):
    with b.group('PastryCase'):
        b.box(-w/2,w/2,0,1.6,-1.8,0,'walnut','Base'); b.box(-w/2,w/2,1.6,4.2,-1.85,-1.78,'glass','Glass'); b.box(-w/2,w/2,4.2,4.35,-1.85,0,'oakw','Top')
        for s in(-1,1): b.box(s*(w/2-.07),s*w/2,1.6,4.2,-1.78,0,'glass','Glass',nc=1)
        b.box(-w/2+.1,w/2-.1,2.85,2.92,-1.6,-.1,'glass','Shelf',nc=1); b.box(-w/2+.1,w/2-.1,4.1,4.2,-1.6,-1.45,'neon','Glow',nc=1)
        n=int(w/1.05)
        for r,yy in enumerate((1.6,2.92)):
            for i in range(n): food(b,-w/2+.6+i*(w-1.2)/max(1,n-1),yy,-.9,(i+r*2)%4 if i%2 else r*3)
        b.box(-.5,.5,4.35,4.8,-1.2,-.7,'whiteboard','PriceCard',nc=1,use='order',ua=dict(Items=items,What=what))
def cafecounter(b,w=16,items='Latte|Hot chocolate|Mint tea',cakes='Croissant|Donut|Cupcake',front='teal',top='oakw',name='MENU',menus=None,staff=('Mia','Barista',['Hi! What can I get you?','Our hot chocolate is the best in town.','Have a seat, I will bring it over.'],'#5a3826')):
    """whole coffee counter; origin back wall, about 7 studs deep"""
    with b.group('CafeCounter'):
        b.box(-w/2,w/2,0,3.2,-1.3,0,'walnut','BackUnit'); b.box(-w/2,w/2,3.2,3.35,-1.4,0,top); b.box(-w/2,w/2,3.35,6,-.1,0,'ctile','Tiles',nc=1); b.box(-w/2,w/2,5,5.12,-1,-.1,'oakw','Shelf',nc=1); b.box(-w/2,w/2,4.94,5,-.5,-.3,'neon','Glow',nc=1)
        for i in range(int(w/1.1)):
            x=-w/2+.7+i*1.1; k=i%4
            if k==0: b.cyl(x,5.4,-.55,.5,.55,'choc',name='Jar',nc=1)
            elif k==1: b.cyl(x-.18,5.32,-.55,.34,.38,'white',name='Mug',nc=1); b.cyl(x+.22,5.32,-.55,.34,.38,front,name='Mug',nc=1)
            elif k==2: b.box(x-.3,x+.3,5.12,5.7,-.8,-.3,'card','CoffeeBag',nc=1)
            else: b.cyl(x,5.28,-.55,.42,.3,'plaster_terra',name='Pot',nc=1); b.ball(x,5.68,-.55,.62,'leaf2',name='Herb',nc=1)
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
        b.cyl(0,2.42,0,d,.16,top,name='Top'); b.cyl(0,1.2,0,.28,2.3,leg,name='Leg'); b.cyl(0,.05,0,1.5,.1,leg,name='Foot',nc=1)
        if deco%3==0: b.cyl(.3,2.65,.2,.34,.3,'white',name='Cup',nc=1)
        elif deco%3==1: b.cyl(0,2.75,0,.3,.5,'glass',name='Vase',nc=1); b.ball(0,3.2,0,.55,'petal_pink',name='Flower',nc=1)
        for i in range(n):
            with b.at(turn=360*i/n+(45 if n==4 else 0)), b.at(0,0,d/2+1.35): chair(b,c,leg)
def booth(b,c='teal',w=5):
    """two benches facing each other with a table; centre, benches along X"""
    with b.group('Booth'):
        b.box(-w/2+.4,w/2-.4,2.35,2.55,-1.3,1.3,'oakw','Top'); b.box(-.3,.3,0,2.35,-.3,.3,'black','Leg')
        for s,f in((1,'F'),(-1,'B')):
            with b.at(0,0,s*3.5,f):
                b.box(-w/2,w/2,0,1.2,-1.9,0,'walnut','BenchBase'); b.box(-w/2,w/2,1.55,4.4,-.5,0,c,'BenchBack')
                for q in(-1,1): b.seat(q*w/4-w/4+.04,q*w/4+w/4-.04,1.2,1.55,-1.95,-.5,c)
        b.cyl(-w/2+1,2.7,0,.4,.3,'red',name='Sauce',nc=1)
def gondola(b,w=10,k=0,one=False,item='Snack'):
    """shop shelf with goods, both sides; centre"""
    C=[('red','yellow','blue'),('green','orange','whiteboard'),('teal','pink','petal_yellow'),('purple','lime','card')]
    with b.group('ShopShelf'):
        b.box(-w/2,w/2,0,6.2,-.12,.12,'lightgrey','Back'); 
        for s in((-1,) if one else (-1,1)):
            for r,y in enumerate((.4,2.2,4)):
                b.box(-w/2,w/2,y,y+.14,s*.12,s*1.7,'white','Shelf'); n=int(w/1.7)
                for i in range(n):
                    x=-w/2+w*(i+.5)/n; c=C[(k+i//2)%4][(i+r)%3]; h=(1.1,.8,1.3)[(i+r+k)%3]
                    if (i+k)%4==3: 
                        for q in(-.35,.35): b.cyl(x+q,y+.14+.42,s*.95,.55,.84,c,name='Goods',nc=1)
                    else: b.box(x-.62,x+.62,y+.14,y+.14+h,s*.45,s*1.5,c,'Goods',nc=1)
            b.box(-w/2,w/2,5.85,6.2,s*.12,s*.2,'green','PriceRail',nc=1,use='take',ua=dict(Item=item))
        b.box(-w/2-.1,w/2+.1,0,.4,-1.7 if True else 0,(1.7 if not one else .12),'grey','Base')
def crate(b,x,z,c,n=6,y=2.2,item=None,w=2.2):
    with b.group('Crate'), b.at(x,0,z):
        b.box(-w/2,w/2,y-.5,y-.3,-1.1,1.1,'oakw','CrateFloor'); 
        for s in(-1,1): b.box(-w/2,w/2,y-.5,y+.2,s*1,s*1.1,'oakw','CrateSide',nc=1); b.box(s*(w/2-.1),s*w/2,y-.5,y+.2,-1,1,'oakw','CrateSide',nc=1)
        for i in range(n): b.ball(-w/2+.45+(i%3)*(w-.9)/2,y+.02+.12*(i%2),-.5+(i//3)*.75,.72,c,name='Fruit',nc=1,**(dict(use='take',ua=dict(Item=item)) if item and i==1 else {}))
def rack(b,w=6,k=0):
    """clothes rail you can try outfits from; centre"""
    C=('blush','navyp','mustard','sage','red','whiteboard','teal','purple')
    with b.group('ClothesRail'):
        for s in(-1,1): b.box(s*w/2-.08,s*w/2+.08,0,5.4,-.08,.08,'black','Post',nc=1); b.box(s*w/2-.1,s*w/2+.1,0,.12,-.9,.9,'black','Foot',nc=1)
        b.box(-w/2,w/2,5.3,5.42,-.06,.06,'black','Rail',nc=1,use='wardrobe')
        n=int(w/.62)
        for i in range(n): x=-w/2+.45+i*(w-.9)/(n-1); b.box(x-.1,x+.1,2.6+.5*((i+k)%2),5.1,-.7,.7,C[(i*3+k)%8],'Clothes',nc=1)
def mannequin(b,top='red',bot='navyp',hat=None):
    with b.group('Mannequin'):
        b.cyl(0,.15,0,2.2,.3,'white',name='Stand'); 
        for s in(-1,1): b.box(s*.05,s*.48,.3,2.3,-.25,.25,bot,'Leg',nc=1); b.box(s*.55,s*.95,2.5,4.4,-.22,.22,top,'Arm',nc=1)
        b.box(-.55,.55,2.3,4.5,-.3,.3,top,'Body'); b.ball(0,5.1,0,1.1,'creamp',name='Head',nc=1)
        if hat: b.cyl(0,5.55,0,1.5,.12,hat,name='Hat',nc=1); b.cyl(0,5.85,0,.95,.6,hat,name='Hat',nc=1)
def vending(b,items='Water|Orange juice|Snack bar'):
    with b.group('Vending'):
        b.box(-1.7,1.7,0,7.6,-2.4,0,'red','Machine'); b.box(-1.5,.7,1.8,7,-2.46,-2.4,'dark','Window',nc=1); b.box(-1.5,.7,6.9,7.05,-2.5,-2.4,'neon_white','Glow',nc=1,light=[10,.5])
        for r in range(4):
            for i in range(4): b.cyl(-1.2+.52*i,2.5+1.2*r,-2.5,.36,.7,('teal','orange','lime','pink','yellow')[(i+r)%5],name='Can',nc=1)
        b.box(.95,1.45,4,5,-2.48,-2.4,'neon_green','Buttons',nc=1,use='order',ua=dict(Items=items,What='Vending machine')); b.box(-1.2,.4,.6,1.3,-2.46,-2.4,'black','Slot',nc=1)
def cooler(b):
    with b.group('WaterCooler'): b.box(-.7,.7,0,3.3,-1.4,0,'white','Body'); b.cyl(0,4.1,-.7,1.2,1.6,'water_clear',name='Bottle',nc=1); b.box(-.2,.2,2.4,2.6,-1.6,-1.4,'blue','CoolerTap',nc=1,use='order',ua=dict(Items='Water',What='Water cooler'))
# ---------------------------------------------------------------- office
def workdesk(b,c='white',chairc='teal'):
    """one desk against a screen, centre back edge; person sits at -Z side looking +Z"""
    with b.group('WorkDesk'):
        b.box(-2.6,2.6,2.35,2.52,-2.6,-.1,c,'Top')
        for s in(-1,1): b.box(s*2.4,s*2.55,0,2.35,-2.4,-.3,'grey','Leg')
        b.box(-1.15,1.15,2.95,4.45,-.75,-.65,'screen','Screen',use='tv',ua=dict(Kind='pc')); b.box(-.12,.12,2.52,3,-.65,-.5,'black','Stand',nc=1); b.box(-.75,.75,2.52,2.6,-1.75,-1.3,'dark','Keyboard',nc=1); b.cyl(1.7,2.72,-1.2,.34,.4,('red','blue','yellow')[len(b.parts)%3],name='Mug',nc=1); b.box(-2.2,-1.5,2.52,2.62,-1.6,-.7,'whiteboard','Papers',nc=1)
        with b.at(0,0,-4.4,'B'): chair(b,chairc,'dark')
def meeting(b,n=3,c='leather_dark',top='walnut'):
    dining(b,n,c,top,'black')
def printer(b):
    with b.group('Printer'): b.box(-1.2,1.2,0,2.6,-2,0,'grey','Body'); b.box(-1.25,1.25,2.6,3.6,-2.05,0,'whiteboard','Top'); b.box(-.9,.9,3.6,3.66,-1.6,-.4,'dark','Glass',nc=1); b.box(-.8,.8,2.75,2.95,-2.4,-2.05,'lightgrey','PaperTray',nc=1); b.box(.5,1,3.66,3.8,-1.9,-1.6,'neon_green','PrintButton',nc=1,use='print')
def reception(b,w=10,c='walnut',top='marble',name=None,glow='neon'):
    """reception desk, centre back edge is where staff stand"""
    with b.group('ReceptionDesk'):
        b.box(-w/2,w/2,.15,3.4,-2.2,-1.2,c,'Desk'); b.box(-w/2-.15,w/2+.15,3.4,3.6,-2.6,-.9,top,'Top'); b.box(-w/2,w/2,0,.15,-2.1,-1.25,glow,'Glow',nc=1); b.box(-w/2,w/2,2.4,2.55,-1.2,.2,c,'Shelf',nc=1)
        with b.at(w*.2,0,-.6,'B'): b.box(-.95,.95,2.65,3.95,-.1,-.03,'screen','Screen',nc=1,use='tv',ua=dict(Kind='pc')); b.box(-1,1,2.6,4,-.03,.05,'black',nc=1)
        b.cyl(-w*.35,3.95,-1.7,.4,.7,'marble_dark',name='Vase',nc=1); b.ball(-w*.35,4.6,-1.7,1,'petal_white',name='Flowers',nc=1)
        if name: b.sign(0,1.9,-2.2,w*.7,1.1,name,st=c,color='#ffe3b5',d=.06)
def lightbox(b,w,h,text,y,c='#ffffff',st='navyp'): b.sign(0,y,0,w,h,text,st=st,color=c,d=.35)
# ---------------------------------------------------------------- party
def roundtable(b,n=6,cloth='petal_white',c='gold',flower='petal_pink',d=5):
    with b.group('PartyTable'):
        b.cyl(0,1.25,0,d,2.5,cloth,name='Cloth'); b.cyl(0,2.56,0,d+.2,.12,cloth,name='Top',nc=1); b.cyl(0,3,0,.5,.8,'glass',name='Vase',nc=1)
        for i in range(5): a=i*1.257; b.ball(.42*math.cos(a),3.6+.12*(i%2),.42*math.sin(a),.62,flower if i%2 else 'petal_white',name='Flower',nc=1)
        for i in range(n):
            with b.at(turn=360*i/n): 
                b.cyl(0,2.65,d/2-.7,.9,.05,'whiteboard',name='Plate',nc=1)
                with b.at(0,0,d/2+1.7): b.seat(-.75,.75,1.4,1.62,-1.5,-.1,'petal_white'); b.box(-.75,.75,1.62,3.5,-.2,-.05,c,'Back',nc=1); [b.box(s*.6,s*.74,0,1.4,-1.4,-.15,c,'Leg',nc=1) for s in(-1,1)]
def flowerarch(b,w=8,h=9,f=('petal_pink','petal_white','petal_red')):
    with b.group('FlowerArch'):
        for s in(-1,1): b.box(s*w/2-.25,s*w/2+.25,0,h,-.25,.25,'whiteboard','Post')
        b.box(-w/2-.25,w/2+.25,h,h+.5,-.25,.25,'whiteboard','Beam'); R=random.Random(4)
        for i in range(34):
            t=i/33*(2*h+w); x,y=(-w/2,t) if t<h else ((-w/2+t-h,h+.3) if t<h+w else (w/2,2*h+w-t))
            b.ball(x+R.uniform(-.3,.3),max(.5,y),R.uniform(-.35,.35),R.uniform(.8,1.35),('leaf2',*f)[i%4],name='Flower',nc=1)
def cake(b,tiers=4,c='petal_white',f='petal_pink'):
    with b.group('CakeTable'):
        b.cyl(0,1.25,0,4.6,2.5,'petal_white',name='Cloth'); b.cyl(0,2.55,0,4.8,.12,'gold',name='Top',nc=1); y=2.62
        for i in range(tiers):
            d=3.2-.68*i; b.cyl(0,y+.5,0,d,1,c if i%2==0 else f,name='Cake',nc=1,**(dict(use='cake') if i==0 else {})); b.cyl(0,y+.08,0,d+.12,.16,'gold',name='CakeRibbon',nc=1); 
            for k in range(3): a=k*2.1+i; b.ball(d/2*math.cos(a),y+1,d/2*math.sin(a),.42,'petal_red' if k%2 else f,name='SugarFlower',nc=1)
            y+=1
        b.box(1.5,2,2.6,2.7,-1.7,-1.2,'steel','CakeKnife',nc=1)
def dj(b,w=8):
    with b.group('MusicDesk'):
        b.box(-w/2,w/2,0,3.4,-2.4,-.4,'dark','Desk'); b.box(-w/2+.3,w/2-.3,.4,3,-2.5,-2.4,'neon_purple','DeskGlow',nc=1,tag='DreamPulse')
        for s in(-1,1): b.cyl(s*2,3.5,-1.4,1.8,.2,'grey',name='Deck',nc=1); b.cyl(s*2,3.62,-1.4,1.5,.06,'black',name='Record',nc=1); b.box(s*(w/2+.6),s*(w/2+3),0,6.4,-2.2,0,'dark','Speaker'); b.cyl(s*(w/2+1.8),1.8,-2.22,1.8,.08,'grey','z','Cone',nc=1); b.cyl(s*(w/2+1.8),4.4,-2.22,1.5,.08,'grey','z','Cone',nc=1)
        b.box(-.6,.6,3.4,3.7,-2,-1,'neon_pink','Mixer',nc=1,use='music')
def dancefloor(b,w=20,d=16,s=4):
    C=('neon_pink','neon_blue','neon_purple','neon_amber')
    with b.group('DanceFloor'):
        for i in range(int(w/s)):
            for j in range(int(d/s)): b.box(-w/2+s*i+.05,-w/2+s*(i+1)-.05,.0,.12,-d/2+s*j+.05,-d/2+s*(j+1)-.05,C[(i+j*2)%4],'DanceTile',nc=1,tag='DreamPulse')
        b.box(-w/2-.4,w/2+.4,0,.1,-d/2-.4,-d/2,'gold','Edge',nc=1); b.spot(-1,1,1,2,-1,1,'DanceSpot',use='dance')
# ---------------------------------------------------------------- street and garden
def streetlamp(b,h=13,arm=3.2):
    """lights up at night; walk-through so nobody gets stuck"""
    with b.group('StreetLamp'): b.cyl(0,.4,0,.9,.8,'dark',name='Foot',nc=1); b.cyl(0,h/2,0,.32,h,'dark',name='Pole',nc=1); b.box(-.12,.12,h-.25,h-.05,-arm,0,'dark','Arm',nc=1); b.box(-.45,.45,h-.4,h-.22,-arm-.9,-arm+.7,'neon_white','StreetLight',nc=1,light=[34,1.1],tag='DreamNight')
def parkbench(b,c='oakw'):
    with b.group('Bench'):
        for s in(-1,1): b.box(s*2.3,s*2.6,0,1.3,-1.7,-.1,'dark','Leg')
        for q in(-1,1): b.seat(q*1.4-1.35,q*1.4+1.35,1.3,1.5,-1.8,-.1,c)
        for y in(2,2.6,3.2): b.box(-2.8,2.8,y,y+.4,-.25,-.1,c,'Slat',nc=1)
def bin(b): 
    with b.group('Bin'): b.cyl(0,1.4,0,1.5,2.8,'dark',name='Bin'); b.cyl(0,2.85,0,1.6,.15,'steel',name='Lid',nc=1)
def palm(b,h=16,s=1):
    with b.group('Palm'):
        for i in range(4): b.cyl(.12*i*s,h*(i+.5)/4,0,(1.25-.13*i)*s,h/4+.1,'trunk',name='Trunk',**({} if i==0 else dict(nc=1)))
        for i in range(9):
            with b.at(.4*s,h,0,turn=40*i+7): b.slope(-.55*s,.55*s,-.2,.1,-3.4*s,1.3*s,.14,'leaf' if i%2 else 'leaf2','Frond',nc=1); b.slope(-.5*s,.5*s,-3.4*s,1.3*s,-6.4*s,-.9*s-(i%3)*.4,.14,'leaf' if i%2 else 'leaf2','Frond',nc=1)
        for k in range(4): b.ball(.4*s+.6*math.cos(k*1.6),h-.5,.6*math.sin(k*1.6),.7*s,'bread',name='Dates',nc=1)
def cypress(b,h=12):
    with b.group('Cypress'): b.cyl(0,1,0,.7,2,'trunk',name='Trunk'); [b.ball(0,2.4+i*(h-3.4)/4,0,(3,3.3,2.9,2.2,1.4)[i],'leaf' if i%2 else 'leaf3',name='Leaves',nc=1) for i in range(5)]
def bush(b,s=1,f=None):
    with b.group('Bush'):
        for x,z,d,c in((0,0,2.4,'leaf2'),(1,.3,1.8,'leaf'),(-1,-.2,1.9,'leaf3')): b.ball(x*s,d*.32*s,z*s,d*s,c,name='Leaves',nc=1)
        if f: [b.ball((.9*math.cos(i*1.3))*s,(1.05+.2*(i%2))*s,.8*math.sin(i*1.3)*s,.45*s,f,name='Flower',nc=1) for i in range(5)]
def flowerbed(b,w=8,d=3,f=('petal_red','petal_yellow','petal_pink'),edge='stone'):
    with b.group('FlowerBed'):
        b.box(-w/2,w/2,0,.7,-d/2,d/2,edge,'Edge'); b.box(-w/2+.3,w/2-.3,.7,.78,-d/2+.3,d/2-.3,'soil','Soil',nc=1); n=int(w/1.1)
        for i in range(n):
            for j in range(max(1,int(d/1.3))): x=-w/2+.8+i*(w-1.6)/max(1,n-1); z=-d/2+.75+j*1.2; b.ball(x,1.15,z,.95,'leaf2',name='Leaves',nc=1); b.ball(x+.1,1.62,z,.55,f[(i+j)%len(f)],name='Flower',nc=1)
def fence(b,x0,x1,h=3.4,st='whiteboard',step=1.5):
    """picket fence along X"""
    with b.group('Fence'):
        for y in(.9,2.4): b.box(x0,x1,y,y+.25,-.1,.1,st,'Rail')
        n=max(1,int((x1-x0)/step))
        for i in range(n+1): x=x0+(x1-x0)*i/n; b.box(x-.3,x+.3,0,h,-.22,-.1,st,'Picket',nc=1)
        b.box(x0,x1,0,h,-.05,.05,'white','FenceBlock',tr=1,noq=1)
def hedge(b,x0,x1,h=4,d=1.6): b.box(x0,x1,0,h,-d/2,d/2,'leaf','Hedge')
def letterbox(b,c='red',n=''):
    with b.group('LetterBox'): b.box(-.12,.12,0,3,-.12,.12,'oakw','Post',nc=1); b.box(-.6,.6,3,4,-1,.6,c,'Mailbox',nc=1,use='mail'); b.box(.6,.7,3.5,4.5,-.4,-.1,'yellow','Flag',nc=1); 
def fountain(b,d=16,h=5):
    with b.group('Fountain'):
        for i in range(12):
            with b.at(turn=30*i): b.box(-d*.1335,d*.1335,0,1.7-.03*(i%2),d/2-.7,d/2,'stone','Basin')
        b.cyl(0,.6,0,d-.9,1.2,'water',name='FountainWater',nc=1); b.cyl(0,.05,0,d-.9,.1,'ctile_blue',name='BasinFloor'); b.cyl(0,h*.35,0,1.4,h*.7,'stone',name='Stem'); b.cyl(0,h*.7,0,d*.38,.5,'stone',name='Bowl'); b.cyl(0,h*.7+.27,0,d*.34,.08,'water',name='FountainWater',nc=1); b.cyl(0,h*.85,0,.7,h*.3,'stone',name='Stem',nc=1); b.ball(0,h,0,1.1,'stone',name='Top',nc=1,use='fountain')
def busstop(b,name='CITY BUS'):
    with b.group('BusStop'):
        b.box(-6,6,8.4,8.7,-4,.2,'navyp','Roof'); b.box(-5.8,5.8,.6,8.2,-.1,0,'glass','Back'); 
        for s in(-1,1): b.box(s*5.8,s*6,0,8.4,-.2,.1,'steel','Post'); b.box(s*5.9,s*6,.6,8.2,-3,-.2,'glass','Side',nc=1)
        for i in range(3): b.seat(-3.9+2.6*i,-1.5+2.6*i,1.3,1.5,-1.8,-.3,'oakw')
        b.box(-4,4,0,1.3,-1.2,-1,'steel','BenchLeg'); b.sign(0,8.95,-3.9,8,1.1,name,st='navyp',d=.2)
def signpost(b,arms):
    """arms: (text, turn) boards on one post"""
    with b.group('SignPost'):
        b.cyl(0,5,0,.4,10,'dark',name='Post',nc=1); b.ball(0,10.2,0,.8,'gold',name='Knob',nc=1)
        for i,(t,a) in enumerate(arms):
            with b.at(0,9.2-1.25*i,0,turn=a): b.sign(0,0,-.25,6.4,1,t,st='green',color='#ffffff',d=.18); b.box(-3.2,3.2,-.5,.5,-.24,-.2,'green','SignBack',nc=1)
def car_space(b,w=11,d=20): b.box(-w/2,-w/2+.35,0,.03,-d,0,'line','ParkingLine',nc=1); b.box(w/2-.35,w/2,0,.03,-d,0,'line','ParkingLine',nc=1)
def trampoline(b,d=12):
    with b.group('Trampoline'):
        b.cyl(0,2.2,0,d,.2,'dark',name='Bed',use='bounce'); 
        for i in range(12):
            with b.at(turn=30*i): b.box(-d*.135,d*.135,2.1,2.45-.03*(i%2),d/2-.5,d/2+.3,'blue','Pad',nc=1); (b.box(-.1,.1,0,2.1,d/2-.1,d/2+.1,'steel','Leg',nc=1) if i%2==0 else None)
        b.box(-1.2,1.2,0,1.1,-d/2-2,-d/2-.4,'oakw','Step')
def bbq(b):
    with b.group('Grill'): b.box(-1.8,1.8,1.4,2.8,-1.7,-.2,'dark','Body'); b.box(-1.7,1.7,2.8,2.86,-1.6,-.3,'steel','Hob',nc=1,use='cook',ua=dict(Dishes='Burger|Grilled corn|Kebab',What='Grill')); b.cyl(-.5,2.98,-.95,.8,.2,'choc',name='Pot',nc=1); b.slope(-1.8,1.8,-.2,2.9,.5,4.4,.15,'dark','Lid',nc=1); [b.box(s*1.5,s*1.7,0,1.4,-1.5,-.4,'dark','Leg',nc=1) for s in(-1,1)]
def roller(b,w,h=9,c='whiteboard'):
    """garage door that rolls up; centre, on the wall line"""
    with b.group('GarageDoor'): b.box(-w/2,w/2,0,h,-.12,.12,c,'GarageDoor',door='roller')
def lantern(b,y=8,c='brass',r=12):
    with b.group('Lantern'): b.box(-.35,.35,y,y+1.1,-.9,-.2,'neon',name='Shade',nc=1,light=[r,.6],use='lamp'); b.wedge(-.45,.45,y+1.1,y+1.5,-1,-.55,c,'B','LanternTop',nc=1); b.wedge(-.45,.45,y+1.1,y+1.5,-.55,-.1,c,'F','LanternTop',nc=1); b.box(-.08,.08,y+.9,y+1.05,-.3,0,c,'Bracket',nc=1)
def poolsteps(b,w=6,n=5,d=1.6,st='ctile_blue'):
    """steps down into a pool; origin the pool edge, water towards -Z"""
    for i in range(n): b.box(-w/2,w/2,-8,-.6-1.3*i,-d*(i+1),-d*i,st,'PoolStepsIn')
def groundpool(b,x0,x1,z0,z1,cope='stone',steps='B'):
    """swimming pool in the ground, 8 deep. returns the hole to cut out of the garden"""
    with b.group('Pool'):
        b.box(x0-1,x1+1,-9,-8,z0-1,z1+1,'ctile_blue','PoolFloor')
        for a in((x0-1,x1+1,z0-1,z0),(x0-1,x1+1,z1,z1+1),(x0-1,x0,z0,z1),(x1,x1+1,z0,z1)): b.box(a[0],a[1],-8,.15,a[2],a[3],'ctile_blue','PoolWall')
        for a in((x0-1.6,x1+1.6,z0-1.6,z0+.12),(x0-1.6,x1+1.6,z1-.12,z1+1.6),(x0-1.6,x0+.12,z0+.12,z1-.12),(x1-.12,x1+1.6,z0+.12,z1-.12)): b.box(a[0],a[1],.15,.45,a[2],a[3],cope,'PoolEdge')
        b.water(x0,x1,-8,0,z0,z1)
        for x in((x0+x1)/2-(x1-x0)/4,(x0+x1)/2+(x1-x0)/4): b.box(x-1.2,x+1.2,-3,-2.4,z0,z0+.1,'neon_blue','PoolLight',nc=1,light=[20,.8])
        with b.at((x0+x1)/2 if steps in 'FB' else (x1 if steps=='R' else x0),0,z1 if steps=='B' else (z0 if steps=='F' else (z0+z1)/2),{'B':'F','F':'B','R':'L','L':'R'}[steps]): poolsteps(b)
    return (x0-1,x1+1,z0-1,z1+1)
