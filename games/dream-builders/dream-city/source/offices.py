"""Skyline Offices: six floors of work and a roof garden, two lifts and stairs. Front looks along -Z. 72 wide, 56 deep."""
from common import *
from houses import beanbag
from roadside import weatherface
from grand import *
W2=dict(st='charwood')
def officecore(b,l,NL,bank,st='wall_warm'):
    """two lifts and a staircase. x -18..18, z 4..24, lifts open towards -Z"""
    with b.group('Core'):
        b.wall('x',4,-18.3,18.3,[(-4.5,5,8.5),(4.5,5,8.5),(14,4.4,8.5,'door',dict(st='charwood',hinge=1))],st=st)
        b.wall('z',-18,4.3,24,st='wall'); b.wall('z',18,4.3,24,st='wall'); b.wall('x',24,-17.7,17.7,[(14,4.4,8.5,'door',W2)] if l==1 else [],st='wall') if l in(1,NL) else None
        b.wall('z',-10,4.3,23.7); b.wall('z',10,4.3,13); b.box(-9.7,9.7,0,13,12.2,13.2,'wall','Wall')
        b.room('Stair landing',9.7,17.7,4,23.7,'terrazzo'); b.room('Stairs',5.5,9.7,13.2,23.7,'terrazzo',rec=False); b.downlight(14,14,b=.7)
        if l<NL:
            with b.group('Stairs'):
                b.box(-5,5.5,0,14,18.2,18.8,'wall','StairSpine')
                for i in range(7): x=5.5-1.5*i; b.box(x-1.5,x,i,i+1,13.2,18.2,'terrazzo','Step'); x=-5+1.5*i; b.box(x,x+1.5,7+i,8+i-(.1 if i==6 else 0),18.8,23.7,'terrazzo','Step')
                b.box(-9.7,-5,6,7,13.2,23.7,'terrazzo','HalfLanding'); b.cyl(-9.6,12,18.5,1,.1,'neon_white','x',nc=1,light=[16,.7])
        else: b.box(5.3,5.6,-.08,3.5,13.2,18.8,'glass_rail','Rail')
        for i,x in enumerate((-4.5,4.5)):
            with b.group(f'Lift{i+1}_L{l:02d}'):
                b.room('Lift cabin',x-4.1,x+4.1,4,12.2,'marble_dark',rec=False); b.box(x-4.2,x+4.2,9.2,9.5,4.3,12.2,'white','CabinCeiling'); b.box(x-3,x+3,9.1,9.2,6,10.5,'neon_white','CabinLight',nc=1,light=[14,.9])
                b.box(x-4.1,x+4.1,0,9.2,12,12.2,'steel','CabinBack'); b.box(x-3.2,x+3.2,3.4,8.4,11.93,12,'mirror','CabinMirror',nc=1); P(b,x,4,'F',cabintrim,NL)
                for q in(-1,1): b.box(x+q*4,x+q*4.2,0,9.2,4.3,12,'steel','CabinSide'); b.box(x+(.015 if q>0 else -2.55),x+(2.55 if q>0 else -.015),.03,8.45,4.36,4.5,'steel','LiftDoor',door='lift',slide=q*2.4,lift=[i+1,l],nc=0,bank=bank)
                b.box(x-3.8,x+3.8,.02,4,5,11.5,'white','CabinZone',tr=1,nc=1,zone=[i+1,l],noq=1,bank=bank)
                b.sign(x,9.3,3.7,2.4,.9,'L' if l==1 else str(l),d=.12); b.box(x+3,x+3.5,3.6,4.6,3.55,3.64,'brass','CallButton',nc=1,call=[i+1,l],bank=bank)
                for k in range(NL):
                    with b.at(x+3.98,0,6.1+.95*(k%2),'L'): b.box(-.36,.36,2.6+.85*(k//2),3.3+.85*(k//2),-.1,0,'brass','FloorButton',nc=1,button=[i+1,l,k+1],bank=bank,text='L' if k==0 else str(k+1),tc='#1d1a17')
def panes(b,ax,p,a0,a1,n,out,skip=()):
    """floor to ceiling glass with slim posts"""
    u=(a1-a0)/n
    for i in range(n):
        if i in skip: continue
        q=(a0+u*i+.12,a0+u*(i+1)-.12)
        if ax=='x': b.box(*q,.0,12.9,p-.08,p+.08,'glass_ext','Window')
        else: b.box(p-.08,p+.08,.0,12.9,*q,'glass_ext','Window')
def restrooms(b,x0,x1,z0,z1):
    """two rooms side by side, entered from z0"""
    m=(x0+x1)/2; b.room('Restroom W',x0,m,z0,z1,'ctile_blue'); b.room('Restroom M',m,x1,z0,z1,'ctile_mint'); b.wall('z',m,z0+.3,z1-.3)
    for a,c,s in((x0,m,1),(m,x1,-1)):
        for i in range(2): 
            z=z1-2.8-4.9*i; f='L' if s>0 else 'R'; x=(m-E) if s>0 else (m+E)
            with b.at(x,0,z,f),b.group('Stall'): toilet(b); b.box(s*2.4,s*2.6,.6,8,-4.8,0,'grey','Partition'); b.box(1.6,2.4,.6,8,-4.8,-4.6,'grey','Partition'); b.box(-2.4,-1.6,.6,8,-4.8,-4.6,'grey','Partition')
        P(b,(a+.45) if s>0 else (c-.45),z0+4.1,'R' if s>0 else 'L',vanity,6,2,'walnut'); b.downlight((a+c)/2,(z0+z1)/2)
    return [((x0+m)/2,3.8,8.5,'door',dict(st='teal')),((m+x1)/2,3.8,8.5,'door',dict(st='navyp'))]
def pod(b,n=3,c='white',ch='teal'):
    """desks back to back with a divider"""
    with b.group('DeskPod'):
        b.box(-2.7*n,2.7*n,2.4,4.3,-.06,.06,'char','Divider')
        for i in range(n):
            x=(i-(n-1)/2)*5.4; P(b,x,-.06,'F',workdesk,c,ch); P(b,x,.06,'B',workdesk,c,ch)
def camera(b):
    """tv camera on a stand, looks along -Z"""
    with b.group('TVCamera'):
        for a in(0,120,240):
            with b.at(turn=a): b.slope(-.09,.09,-1.4,.05,0,3.8,.16,'dark','Leg',nc=1)
        b.cyl(0,4.1,0,.4,.8,'steel',name='Head',nc=1); b.box(-.6,.6,4.4,5.6,-1.1,1.1,'dark','Body'); b.cyl(0,5,-1.5,.7,.8,'black','z','Lens',nc=1); b.cyl(0,5,-1.92,.56,.06,'glass_ext','z','Glass',nc=1); b.box(-.45,.45,5.0,5.7,1.1,1.25,'screen','Viewfinder',nc=1); b.ball(.4,5.72,-.9,.2,'neon_red',name='OnAir',nc=1)
def studiolight(b,y=11.4): 
    with b.group('StudioLight'): b.box(-.05,.05,y,13,-.05,.05,'black','Rod',nc=1); b.box(-.7,.7,y-1,y,-.6,.6,'dark','Lamp',nc=1); b.box(-.55,.55,y-1.06,y-1,-.45,.45,'neon_white','Beam',nc=1,light=[22,1.1])
def citymodel(b,w=11,d=7):
    """architects' table with a tiny model city"""
    r=random.Random(9)
    with b.group('CityModel'):
        b.box(-w/2,w/2,0,2.4,-d/2,d/2,'oakw','Table'); b.box(-w/2+.2,w/2-.2,2.4,2.5,-d/2+.2,d/2-.2,'grass','Ground',nc=1); b.box(-w/2+.2,w/2-.2,2.5,2.53,-.35,.35,'asphalt','Road',nc=1); b.box(-.35,.35,2.5,2.54,-d/2+.2,d/2-.2,'asphalt','Road',nc=1)
        for i in range(5):
            for s in(-1,1):
                for t in(-1,1): x=s*(.95+i*1.0); h=r.uniform(.5,2.6)*(1.25 if i<2 else .75); b.box(x-.33,x+.33,2.5,2.5+h,t*1.0-.33 if t>0 else -1.33,t*1.0+.33 if t>0 else -.67,('whiteboard','plaster_sand','plaster_blue','glass_ext','plaster_terra')[r.randrange(5)],'Building',nc=1); 
        for i in range(8): b.ball(-w/2+.8+i*1.32,2.75,(d/2-.7)*(1 if i%2 else -1),.55,'leaf2',name='Tree',nc=1)
def office(b):
    b.start=(0,-44); NL=7; BANK='Offices'; fl=lambda l:(l-1)*14
    with b.group('SkylineOffices'):
        with b.group('Facade'):
            top=fl(7)
            for i in range(7): b.box(-36+12*i-.3,-36+12*i+.3,0 if i not in(2,3,4) else 13,top+3.6,-33.1,-32.1,'black','Fin'); b.box(-36+12*i-.3,-36+12*i+.3,.02,top+3.6,24.12,25.1,'black','Fin')
            for i in range(6):
                for s in(-1,1): z=-32+56/5*i; b.box(s*36.1,s*37.1,0,top+3.6,z-.3,z+.3,'black','Fin') if 0<i<5 else None
            for l in range(1,8):
                y=fl(l)
                for a in((-36.4,36.4,-32.6,-31.9),(-36.4,36.4,23.9,24.6),(-36.6,-35.9,-31.9,23.9),(35.9,36.6,-31.9,23.9)): b.box(a[0],a[1],y-1.05,y-.02 if l>1 else -.12,a[2],a[3],'steel' if l<7 else 'black','Spandrel')
                if l==7: continue
                with b.at(0,y,0),b.group(f'Glass{l}'):
                    panes(b,'x',-32,-35.9,35.9,6,-1,(2,3) if l==1 else ()); panes(b,'x',24,-35.9,-18.3,2,1); panes(b,'x',24,18.3,35.9,2,1); panes(b,'z',-36,-31.9,23.9,5,-1); panes(b,'z',36,-31.9,23.9,5,1); b.box(-17.7,17.7,0,12.95,23.9,24.1,'wall_dark','BackPanel') if l>1 else None
            with b.group('Entrance'):
                b.box(-13,13,12.6,13.6,-42,-32.6,'black','Canopy'); b.box(-12.6,12.6,12.45,12.6,-41.6,-33,'neon_white','CanopyLight',nc=1,light=[24,.9])
                for s in(-1,1): b.cyl(s*11.4,6.3,-40.4,.8,12.6,'steel',name='Post'); b.door('x',-32,s*3.1,6,9.4,'glass',hinge=s,swing=1); b.box(s*6.2,s*11.9,0,12.9,-32.08,-31.92,'glass_ext','Window')
                b.box(-6.2,6.2,9.5,12.9,-32.08,-31.92,'glass_ext','Window'); b.open('x',-32,0,12)
                with b.at(0,0,-42): lightbox(b,24,2.6,'SKYLINE OFFICES',14.9,'#ffffff','black')
            with b.at(0,0,-33.2): lightbox(b,40,5,'SKYLINE',top+.6,'#ffffff','navyp')
        # ------------------------------------------------ 1 lobby
        with b.group('L1_Lobby'):
            b.box(-36,36,-1.1,-.1,-32,24,'concrete','Base'); b.room('Lobby',-36,36,-32,4,'marble'); officecore(b,1,NL,BANK,'marble_dark')
            b.wall('x',4,-35.8,-18.3,restrooms(b,-36,-18,4,24)); b.room('Bike and mail room',18,36,4,24,'concrete'); b.wall('x',4,18.3,35.8,[(27,5,9,'door',W2)])
            P(b,-15,-13,'R',reception,12,'walnut','marble','WELCOME'); npc(b,-16.4,-14,'R','Rania','Receptionist',['Welcome to Skyline Offices!','Dream Builders HQ is on floor 5.','The roof garden is on floor 7.'],'#2c3e5c'); P(b,-20.6,-13,'R',slats,15,11.4); b.box(-21,-20.65,0,11.6,-21,-5,'walnut','FeatureWall')
            P(b,-28.5,-26,'F',rug,13,10,'navy','sand'); P(b,-35.4,-25.6,'R',sofa,9,'cream','navy'); P(b,-28,-25.6,'F',coffee); P(b,-23,-25.6,'L',armchair,'cognac'); P(b,-28.6,-31.2,'B',planter,10,1.6,1.6); P(b,-34,-14,'F',plant,6.5); P(b,-30,-6,'R',aquarium,9); P(b,-14.6,-29.4,'F',plant,6.5)
            P(b,35.7,-14,'L',cafecounter,17,'Latte|Iced tea|Hot chocolate','Muffin|Croissant|Cookie','navyp','oakw','LOBBY CAFE',None,('Bilal','Barista',['Coffee before a big meeting?','The muffins are still warm.'],'#3f7fc4'))
            for x,z,d in((20,-26,0),(20,-17,1),(20,-8,2),(28.6,-27.6,1)): P(b,x,z,'F',ctable,2 if x>25 else 3,'teal','oakw',2.8,'black',d)
            b.sign(0,10.8,3.66,10,1.2,'LIFTS TO ALL FLOORS',st='black'); P(b,0,-14,'F',rug,10,30,'char','sand')
            with b.at(21.5,0,3.7): b.box(-2.85,2.85,2.4,8.6,-.2,0,'dark','FloorBoard',nc=1); b.box(-2.95,2.95,8.6,8.72,-.24,0,'brass','BoardEdge',nc=1); b.box(-2.95,2.95,2.28,2.4,-.24,0,'brass','BoardEdge',nc=1); b.sign(0,5.5,-.2,5.4,5.8,'7  ROOF GARDEN\n6  BOARDROOM\n5  DREAM BUILDERS HQ\n4  ARCHITECTS\n3  CITY NEWS\n2  PIXEL PALS GAMES\n1  LOBBY CAFE',st='dark',color='#ffe3b5')
            with b.group('GrandHall'):
                for x in(-9,9):
                    for z in(-25.5,-4.5): P(b,x,z,'F',column,13,1.8,'marble_dark')
                cove(b,-7,7,-24,-6,13); P(b,0,-15,'F',ringlamp); P(b,28,-17,'F',ringlamp,13,((2.6,2.2),(1.8,2.9)),(24,.8)); ropeline(b,[(-10.6,-8.6),(-10.6,-13),(-10.6,-17.4)]); P(b,-21.02,-13,'L',greenwall,12.4,8,1.6); P(b,-24.6,-6,'F',flowertable,('petal_white','petal_yellow','sage'),3.6)
            for x in(-28,-8,8,26):
                for z in(-25,-12): b.downlight(x,z)
            b.downlight(-10,0); b.downlight(10,0); b.downlight(27,14)
            with b.group('MailRoom'):
                P(b,35.7,14,'L',lambda k:(k.box(-6,6,2,9,-1.4,0,'steel','MailBoxes'),[k.box(-5.9+1.98*i,-4.1+1.98*i,2.2+1.7*j,3.7+1.7*j,-1.5,-1.4,'lightgrey','MailBox',nc=1,**(dict(use='mail') if (i,j)==(2,1) else {})) for i in range(6) for j in range(4)])); [b.box(20+i*2.2,20.3+i*2.2,0,3,19.4,22.6,'steel','BikeStand',nc=1) for i in range(5)]; P(b,18.4,14,'R',lambda k:[k.box(-3+q*2.1,-1.1+q*2.1,0,1.6+.3*q,-2,-.2,'card','Parcel') for q in range(3)])
        # ------------------------------------------------ 2 game studio
        def level(l,name,st,front='wall_warm',holes=()):
            b.slab(-35.9,35.9,-31.9,23.9,[(-10,9.7,13.2,23.7)]); b.room(name,-36,36,-32,4,st,holes=holes); officecore(b,l,NL,BANK,front)
        lights=lambda *q:[b.downlight(x,z) for x,z in (q or [(x,z) for x in(-27,-9,9,27) for z in(-24,-9)])]
        with b.at(0,fl(2),0),b.group('L2_PixelPals'):
            level(2,'Game studio','carpet_teal','purple'); lights()
            b.sign(-13.6,8,3.66,7,3,'PIXEL PALS',st='navyp',color='#ffd75e'); P(b,-25,-20,'F',pod,3,'white','purple'); P(b,-25,-6,'F',pod,3,'white','teal')
            for x in(-30.4,-19.6): npc(b,x,-24.6 if x<-25 else -15.4,'B' if x<-25 else 'F','Omar' if x<-25 else 'Mia','Game maker',['I am drawing a new hat for our game.','Bugs? What bugs?'] if x<-25 else ['Can you test our new level?','The dragon is too friendly.'],('#8465b5','#ee8a3c')[x>-25],'#2f3237','sit',1.4)
            for i in range(3): P(b,14+i*4.6,-31.4,'B',arcade,i+1)
            P(b,35.6,-22,'L',tv,12,'oakw','wall_navy'); P(b,26,-22,'F',rug,14,12,'mustard','teal'); [P(b,x,z,'R',beanbag,c) for x,z,c in((23,-26,'orange'),(22,-21,'teal'),(24,-16,'pink'))]
            P(b,6,-21,'F',pooltable); P(b,30,-6,'F',ctable,4,'yellow','oakw',3.4); P(b,19,-6,'F',lambda k:(k.box(-4,4,0,8.4,-.2,.2,'whiteboard','PostItWall'),[k.box(-3.6+(i%7)*1.05,-2.9+(i%7)*1.05,3.2+1.3*(i//7),3.9+1.3*(i//7),-.26,-.2,('yellow','pink','mint','orange')[(i*3+i//7)%4],'StickyNote',nc=1) for i in range(21)]))
            b.room('Sound room',18,36,4,24,'carpet_navy'); b.room('Kitchen',-36,-18,4,24,'ctile'); b.wall('x',4,18.3,35.8,[(27,4.4,9,'door',dict(st='purple'))]); b.wall('x',4,-35.8,-18.3,[(-27,7,10)])
            P(b,27,18,'F',drums); P(b,21.4,12,'R',lambda k:(k.box(-3,3,2.3,2.5,-1.8,0,'dark','KeyboardStand'),pianokeys(k,-2.7,2.7,2.5,-1.6,-.3))); P(b,35.6,10,'L',lambda k:(k.box(-3,3,0,2.6,-2,0,'walnut','MixDesk'),[k.box(-2.6+.5*i,-2.4+.5*i,2.6,2.75,-1.6,-.4,('neon_green','neon_red','neon_amber')[i%3],'Slider',nc=1) for i in range(11)],k.box(-1,1,3,4.3,-.3,-.2,'screen','Screen',nc=1,use='tv',ua=dict(Kind='pc')))); [b.box(18.35,18.6,2+3*j,4.6+3*j,16+2.8*i-1.2,16+2.8*i+1.2,('char','navy')[(i+j)%2],'SoundPanel',nc=1) for i in range(3) for j in range(3)]; b.downlight(27,14)
            P(b,-35.6,14,'R',kitchen,13,'purple','white','oakw'); P(b,-25,15,'F',dining,2,'mustard','oakw','black'); b.downlight(-27,14); P(b,-19.6,22,'F',plant,5)
        # ------------------------------------------------ 3 news
        with b.at(0,fl(3),0),b.group('L3_CityNews'):
            level(3,'News floor','walnut_floor','navyp'); lights((14,-24),(30,-24),(14,-8),(30,-8),(-6,-2))
            with b.group('NewsStudio'),b.at(0,0,-4):
                b.box(-35.4,-9,0,.5,-10,3.6,'charwood','Stage'); b.box(-35.4,-9,.5,11.4,2.6,3.2,'navyp','Backdrop'); 
                for i,x in enumerate((-31,-22.2,-13.4)): b.box(x-3.9,x+3.9,4,9.4,2.45,2.6,'screen','Screen',use='tv',ua=dict(Kind='tv',Channel=1)) if i==1 else (b.box(x-3.6,x+3.6,3.4,10,2.5,2.6,'blue','MapPanel',nc=1) if i==0 else (b.box(x-3.8,x+3.8,3.2,10.2,2.52,2.6,'steel','MapPanel',nc=1),P(b,x,2.5,'F',weatherface,7.2,3.5,9.9)))
                b.sign(-22.2,10.6,2.4,14,1.5,'CITY NEWS',st='red',color='#ffffff')
                for x,a in((-26.4,20),(-22.2,0),(-18,-20)):
                    with b.at(x,.5,-4+abs(x+22.2)*.18,turn=a): b.box(-2.3,2.3,0,2.6,-.9,.9,'blue','NewsDesk'); b.box(-2.4,2.4,2.6,2.8,-1.2,1,'white','NewsDeskTop'); b.box(-2.1,2.1,.9,1.1,-.96,-.9,'neon_blue','Glow',nc=1)
                for x in(-24.6,-19.8): P(b,x,.6,'F',chair,'navy','dark',y=.5)
                npc(b,-24.6,-.75,'F','Nora','News reader',['Good evening, city!','Today: a cat rode the lift to floor ten.'],'#cf4a3d','#2f3237','sit',1.95); npc(b,-12.5,-3,'F','Tariq','Weather',['Sunny with a chance of ice cream!','Pack a hat tomorrow.'],'#f4c542','#2c3e5c',y=.5)
                for x,z,a in((-27,-17,'B'),(-17,-17,'B')): P(b,x,z,a,camera)
                for x in(-30,-22,-14): P(b,x,-9,'F',studiolight); P(b,x,-13,'F',studiolight)
                for i in range(6): P(b,-30+i*3.2,-26,'B',schair,'blue')
                b.sign(-13.6,10.6,7.66,5,1.3,'ON AIR',st='red',color='#ffffff',name='OnAirSign')
            P(b,22,-18,'F',pod,4,'white','navy'); P(b,35.6,-26,'L',noticeboard,8); P(b,9,-29,'F',cooler); P(b,33,-29,'F',plant,6); npc(b,24.7,-22.4,'B','Sami','Reporter',['I need a big story by six o\'clock.','Do you have any news?'],'#5aa469','#2f3237','sit',1.4)
            b.room('Control room',18,36,4,24,'carpet_grey'); b.wall('x',4,18.3,35.8,[(27,4.4,9,'door',dict(st='navyp'))]); b.room('Make-up room',-36,-18,4,24,'carpet_red'); b.downlight(-27,9.5); b.downlight(-27,18.5); b.wall('x',4,-35.8,-18.3,[(-27,4.4,9,'door',dict(st='red',swing=-1))])
            P(b,27,23.6,'F',lambda k:(k.box(-7.6,7.6,2.6,11.4,-.4,0,'dark','ScreenWall'),[k.box(-7.2+3.65*i,-3.8+3.65*i,3+2.1*j,4.9+2.1*j,-.5,-.4,'screen','Screen',nc=1,use='tv',ua=dict(Kind=('tv','cinema','fish','tv')[(i+j)%4])) for i in range(4) for j in range(4) if (i+j)%2==0],[k.box(-7.2+3.65*i,-3.8+3.65*i,3+2.1*j,4.9+2.1*j,-.44,-.4,('blue','teal','navyp')[(i+j)%3],'ColourScreen',nc=1) for i in range(4) for j in range(4) if (i+j)%2],k.box(-6,6,0,2.6,-6,-4,'grey','ControlDesk'),[k.box(-5.5+.8*i,-5.1+.8*i,2.6,2.72,-5.6,-4.6,('neon_green','neon_red','neon_amber','neon_blue')[i%4],'Button',nc=1) for i in range(14)])); [P(b,x,14.4,'B',chair,'navy','dark') for x in(24,30)]; b.downlight(27,10)
        # ------------------------------------------------ 4 architects
        with b.at(0,fl(4),0),b.group('L4_Architects'):
            level(4,'Design floor','oak','wall_sage',[(13,36,-32,-13)]); lights()
            b.sign(-13.6,8,3.66,7,3,'BLUEPRINT ARCHITECTS',st='teal',color='#ffffff'); P(b,-4,-16,'F',citymodel,13,8); P(b,-25,-22,'F',pod,3,'oakw','green'); npc(b,-4,-9.6,'F','Huda','Architect',['This is a tiny model of our city!','Can you find the tower?'],'#3a9a98')
            for i in range(4):
                with b.at(-31+i*6,0,-4.6): 
                    with b.group('DraftTable'): b.slope(-2.1,2.1,-2.4,3,0,4.4,.16,'whiteboard','Board',use='paint',ua=dict(Kind='canvas',Seed=i+5)); [b.box(s*1.9,s*2.05,0,3.4,-1.6,-.9,'oakw','Leg',nc=1) for s in(-1,1)]
            b.wall('z',13,-31.7,-13,[(-16,4.4,9,'glass')],st='glass',t=.2); b.wall('x',-13,13.1,35.8,[],st='glass',t=.2); b.room('Glass meeting room',13,36,-32,-13,'carpet_green'); P(b,24.5,-22,'L',meeting,3,'sage','oakw'); P(b,35.6,-22,'L',tv,10,'walnut','wall_sage'); b.downlight(24,-22)
            P(b,24,-5,'F',lambda k:(k.box(-6,6,0,2.6,-1.5,1.5,'oakw','SampleTable'),[k.box(-5.6+1.25*i,-4.5+1.25*i,2.6,2.72,-1.1+.9*(i%2),-.1+.9*(i%2),s,'Sample',nc=1) for i,s in enumerate(('brick','marble','oak','roof_tile','terrazzo','cobble','ctile_blue','walnut','plaster_terra'))])); P(b,34,-9,'F',plant,6)
            b.wall('x',4,18.3,35.8,restrooms(b,18,36,4,24)); b.room('Library and coffee',-36,-18,4,24,'carpet_green'); b.wall('x',4,-35.8,-18.3,[(-27,7,10)]); P(b,-18-E,14,'L',books,12,9,'oakw'); P(b,-35.6,16,'R',lambda k:(k.box(-3,3,0,3.35,-1.8,0,'walnut','Bar'),coffeemachine(k,y=3.35))); P(b,-28,14,'F',ctable,4,'green','oakw',3.2); b.downlight(-27,14)
        # ------------------------------------------------ 5 Dream Builders HQ
        with b.at(0,fl(5),0),b.group('L5_DreamBuildersHQ'):
            level(5,'Dream Builders HQ','walnut_floor','navyp',[(-36,-20,-32,-8)]); lights()
            b.sign(-13.4,8.2,3.66,7.6,3.4,'DREAM BUILDERS HQ',st='navyp',color='#ffd75e'); P(b,-2,-25,'F',pod,4,'oakw','mustard'); npc(b,-7.4,-29.4,'B','Yara','Builder',['I am building a city, one block at a time.','Welcome, boss!'],'#f4c542','#2c3e5c','sit',1.4); npc(b,3.4,-20.6,'F','Khalid','Coder',['The lifts work. I tested them 200 times.','Coffee, code, repeat.'],'#3f7fc4','#2f3237','sit',1.4)
            b.wall('z',-20,-31.7,-8,[(-11.4,4.4,9,'glass')],st='glass',t=.2); b.wall('x',-8,-35.8,-20.1,[],st='glass',t=.2); b.room('Boss office',-36,-20,-32,-8,'carpet_navy')
            P(b,-28,-28.4,'B',desk,8,'walnut'); P(b,-28,-13.4,'F',rug,11,8,'navy','mustard'); P(b,-35.4,-13.6,'R',sofa,8,'cognac','navy'); P(b,-20.3,-20.6,'L',books,8,9); P(b,-34,-30,'F',plant,6); b.sign(-28,10.4,-8.12,8,1.3,'BOSS',st='navyp',color='#ffd75e',d=.1); P(b,-30,-19.6,'F',armchair,'mustard') ; P(b,-25.6,-19.6,'F',armchair,'mustard')
            with b.group('TowerModel'), b.at(20,0,-10): 
                b.box(-4,4,0,2.2,-3,3,'marble_dark','Plinth'); b.box(-3.8,3.8,2.2,2.3,-2.8,2.8,'grass','Lawn',nc=1); b.box(-2,2,2.3,3.2,-1.3,1.3,'stone','Podium',nc=1); [b.box(-1.7,1.7,3.2+.72*i,3.75+.72*i,-1.1,1.1,'glass_ext','Floor',nc=1) for i in range(7)]; [b.box(-1.8,1.8,3.75+.72*i,3.92+.72*i,-1.2,1.2,'stone','Slab',nc=1) for i in range(7)]; b.box(-1.2,.4,8.3,8.36,-.7,.1,'water_clear','Pool',nc=1); b.sign(0,1.3,-3,6,.9,'DREAM TOWER',st='marble_dark',color='#e0b04a',d=.06)
            P(b,35.6,-20,'L',tv,12,'walnut','wall_navy'); P(b,26.6,-20,'R',sofa,9,'cream','mustard'); P(b,30.4,-20,'F',coffee); P(b,33.6,-29.6,'F',plant,6); P(b,33.6,-3,'F',plant,6); P(b,14,-30,'F',cooler) ; P(b,29,-5,'F',ctable,4,'mustard','oakw',3.2)
            b.wall('x',4,-35.8,-18.3,restrooms(b,-36,-18,4,24)); b.room('Test lab',18,36,4,24,'carpet_teal'); b.wall('x',4,18.3,35.8,[(27,4.4,9,'door',dict(st='teal'))])
            for i in range(3): P(b,21.6+i*5.4,23.6,'F',workdesk,'white','mustard')
            P(b,35.6,12,'L',board,9,'Science'); P(b,18.3,12,'R',books,8,8,'oakw'); b.downlight(27,14)
        # ------------------------------------------------ 6 boardroom
        with b.at(0,fl(6),0),b.group('L6_Boardroom'):
            level(6,'Sky lounge','marble','marble_dark',[(-36,-8,-32,-3)]); lights((9,-24),(27,-24),(9,-8),(27,-8),(-6,-2))
            b.wall('z',-8,-31.7,-3,[(-9,5,9.4,'glass')],st='glass',t=.2); b.wall('x',-3,-35.8,-8.1,[],st='walnut',t=.5); b.room('Boardroom',-36,-8,-32,-3,'carpet_navy'); P(b,-22,-18,'F',meeting,6,'cognac','walnut'); P(b,-22,-3.3,'F',tv,14,'walnut','marble_dark'); P(b,-22,-18,'F',pendant,4,4,3.4); b.downlight(-31,-26); b.downlight(-13,-26); b.sign(-13.6,8.6,3.66,7,1.6,'BOARDROOM',st='black')
            npc(b,-16,-6.4,'F','Faisal','Director',['Every big idea starts small.','Have a seat, we are about to vote.'],'#2f3237','#2f3237')
            P(b,18,-24,'F',rug,18,12,'cream','sand'); P(b,18,-18.4,'F',sofa,10,'cream','cognac'); P(b,18,-23.8,'F',coffee); P(b,11,-24,'R',armchair,'cognac'); P(b,25,-24,'L',armchair,'cognac'); P(b,31,-24,'L',piano); P(b,35.6,-8,'L',juicebar,10,4); P(b,33,-29.6,'F',plant,6.5) ; P(b,-4.6,-29.6,'F',plant,6.5)
            b.wall('x',4,-35.8,-18.3,restrooms(b,-36,-18,4,24)); b.room('Staff gym',18,36,4,24,'rubber'); b.wall('x',4,18.3,35.8,[(27,6,9.4)])
            for i in range(3): P(b,21.4+i*5.2,23.2,'F',treadmill)
            P(b,35.4,11,'L',dumbbells,7); P(b,22,10,'F',bench); b.downlight(27,14)
        # ------------------------------------------------ 7 roof garden
        with b.at(0,fl(7),0),b.group('L7_RoofGarden'):
            b.slab(-35.9,35.9,-31.9,23.9,[(-10,9.7,13.2,23.7)]); b.room('Roof garden',-36,36,-32,4,'oak'); b.box(-36,-18,-.1,0,4,24,'grass','Lawn'); b.box(18,36,-.1,0,4,24,'grass','Lawn'); officecore(b,7,NL,BANK,'stone')
            for a in(('x',-31.7,-35.9,35.9),('x',23.7,-35.9,-18.3),('x',23.7,18.3,35.9),('z',-35.7,-31.7,23.7),('z',35.7,-31.7,23.7)): b.rail(*a,h=4)
            b.box(-19,19,13,14,3,25,'stone','CoreRoof'); 
            for x in(-31,31): P(b,x,14,'F',tree,13,1.0); P(b,x,-27,'F',lambda k:planter(k,7,4,1.8)); P(b,x*.72,20,'F',bush,1.3,'petal_pink')
            P(b,-33,0,'R',planter,8,2.2,1.8); P(b,33.4,-12,'L',planter,12,2.2,1.8); P(b,-22,-18,'F',firepit); [P(b,-22+dx,-18+dz,f,sofa,8,'linen','teal') for dx,dz,f in((0,7,'F'),(-8,0,'R'))]; P(b,-24,12,'F',hammock_stand)
            with b.group('Pergola'):
                for x in(6,24):
                    for z in(-27,-13): b.box(x-.4,x+.4,0,10,z-.4,z+.4,'oakw','Post')
                for z in(-27,-13): b.box(4.6,25.4,10,10.7,z-.3,z+.3,'oakw','Beam')
                for i in range(9): b.box(5.4+2.3*i,5.8+2.3*i,10.7,11.2,-28.6,-11.4,'oakw','Slat',nc=1)
                for i in range(6): b.ball(7+3.2*i,9.7,-20,.5,'neon',name='FairyLight',nc=1,**(dict(light=[16,.6]) if i%2 else {}))
                P(b,10,-20,'F',ctable,4,'teal','oakw',3.2); P(b,19.6,-20,'F',ctable,4,'teal','oakw',3.2,'black',1)
            P(b,24,-2,'F',lambda k:(cafecounter(k,14,'Iced tea|Lemonade|Latte','Cookie|Cake|Muffin','lime','oakw','ROOF CAFE',None,('Lulu','Barista',['Best view in the city!','Cold lemonade?'],'#9ccc4a')),k.box(-7.6,7.6,10.4,11,-8,.6,'oakw','KioskRoof'),k.box(-7.4,7.4,0,10.4,0,.4,'oakw','KioskBack'),[k.box(s*7,s*7.4,0,10.4,-7.6,-7.2,'oakw','KioskPost') for s in(-1,1)]))
            P(b,-6,-26,'F',lounger); P(b,-1,-26,'F',lounger)
        with b.group('OfficeGarden'):
            lot(b,-56,56,-56,-32.6,'paving'); lot(b,-56,-36.6,-32.6,40,'grass'); lot(b,36.6,56,-32.6,40,'grass'); lot(b,-36.6,36.6,24.6,40,'paving')
            for x in(-46,-30,30,46): P(b,x,-49,'F',tree,16,1.1); 
            for x in(-22,22): P(b,x,-44,'F',planter,12,3,1.6); P(b,x,-39.6,'F',parkbench)
            for z in(-16,4,24): P(b,-47,z,'F',tree,15,1.0); P(b,47,z,'F',tree,15,1.0)
            P(b,12,33,'F',bin); P(b,20,30,'F',parkbench)
def hammock_stand(b):
    from houses import hammock
    hammock(b)
