"""Dream Bay Stadium (origin: middle of the pitch) and Bay Karts (origin: middle of its ground)."""
from bayprops import *
from offices import restrooms,camera
from streets import cart
from vehicles import wheel,wheelhand
import trip,gates
from kit import turn3
# ---------------------------------------------------------------- stadium
def flag(b,c,h=16):
    with b.group('Flag'): b.cyl(0,h/2,0,.35,h,'whiteboard',name='FlagPole'); b.box(.2,5.4,h-4,h-.4,-.06,.06,c,'FlagCloth',nc=1); b.box(.25,5.35,h-2.6,h-1.8,-.09,.09,'whiteboard','FlagCloth',nc=1); b.ball(0,h+.2,0,.7,'gold',name='FlagTop',nc=1)
def stand(b,L,rows,c,aisles=(0,),roof=True):
    """rows of seats. origin: middle of the front edge; the seats look along -Z and climb towards +Z"""
    D=3.4*rows; cuts=[-L/2]+[q for a in aisles for q in(a-2,a+2)]+[L/2]
    with b.group('Stand'):
        for i in range(rows):
            t=1.3+1.3*i; z=3.4*i; b.box(-L/2,L/2,-.1,t,z,z+3.4,'concrete','Terrace'); [b.box(a-2,a+2,t,t+.04,z,z+.5,'yellow','AisleLine',nc=1) for a in aisles]
            for u,v in zip(cuts[::2],cuts[1::2]):
                b.box(u+.4,v-.4,t,t+1.1,z+1.9,z+2.6,'dark','SeatLeg',nc=1); b.box(u+.4,v-.4,t+1.3,t+3,z+2.95,z+3.2,c[(i//2)%len(c)],'SeatBack',nc=1); n=int((v-u-.8)/2.9); [b.seat(u+.4+(v-u-.8)*(k+.5)/n-1.1,u+.4+(v-u-.8)*(k+.5)/n+1.1,t+1.1,t+1.4,z+1.45,z+2.95,c[(i//2)%len(c)]) for k in range(n)]
        h=1.3*rows+4; b.box(-L/2,L/2,-.1,h,D,D+.8,'whiteboard','StandWall'); [b.box(s*L/2,s*(L/2+.6),-.1,h,3.4,D+.8,'whiteboard','StandSide') for s in(-1,1)]; n=int(L/14); [b.box(-L/2+L*(i+.5)/n-4,-L/2+L*(i+.5)/n+4,1.4,h-1.4,D+.8,D+1.1,c[i%len(c)],'StandPanel',nc=1) for i in range(n)]
        if roof:
            for i in range(5): x=-L/2+2+(L-4)*i/4; b.box(x-.5,x+.5,h,h+9,D-.2,D+.8,'steel','RoofPost'); b.slope(x-.35,x+.35,D+.6,h+8.4,2,h+11.6,.8,'steel','RoofBeam',nc=1)
            b.slope(-L/2-2,L/2+2,D+2,h+8.8,.4,h+12.3,.5,'aqua','StandRoof'); [b.box(x-3,x+3,h+10.9,h+11.2,3,5,'neon_white','RoofLight',nc=1,light=[40,.8],tag='DreamNight') for x in(-L/3,0,L/3)]
def pitch(b):
    with b.group('Pitch'):
        for i in range(12): b.box(-72+12*i,-60+12*i,-1.1,0,-46,46,('turf','grass')[i%2],'Turf')
        L=lambda x0,x1,z0,z1:b.box(x0,x1,0,.05,z0,z1,'line','PitchLine',nc=1); w=.25
        for s in(-1,1):
            L(-66-w,66+w,s*42-w,s*42+w); L(s*66-w,s*66+w,-42,42)
            for d,h in((18,20),(7,10)): L(s*(66-d)-w,s*(66-d)+w,-h-w,h+w); [L(min(s*66,s*(66-d)),max(s*66,s*(66-d)),q*h-w,q*h+w) for q in(-1,1)]
            b.cyl(s*54,.03,0,.9,.06,'line',name='Spot',nc=1)
            with b.at(s*66,0,0,'L' if s>0 else 'R'): goal(b,18,7.4)
            for q in(-1,1): b.cyl(s*66,2.2,q*42,.16,4.4,'yellow',name='CornerPole',nc=1); b.box(s*66,s*66-s*1.3,3.4,4.3,q*42-.04,q*42+.04,'coral','CornerFlag',nc=1)
        L(-w,w,-42,42); b.cyl(0,.03,0,1.1,.06,'line',name='Spot',nc=1)
        for i in range(24):
            with b.at(turn=15*i): b.box(-1.33,1.33,0,.045,10-w,10+w,'line','PitchLine',nc=1)
        b.ball(0,1.2,0,2.3,'whiteboard',name='Football',use='football'); b.ball(-40,1.2,30,2.3,'petal_yellow',name='Football',use='football')
def teamhouse(b):
    """origin: middle of the street side, 88 wide, 36 deep, the pitch is behind (+Z)"""
    W=dict(sto='whiteboard',sti='wall',fr='aqua'); g=lambda x,w=9:(x,w,10.6,'win',dict(sill=2.4,div=3))
    with b.group('TeamHouse'):
        b.shell(-44,44,0,36,[g(-36),g(-24),(-3.05,6,10,'glass',dict(hinge=-1)),(3.05,6,10,'glass',dict(hinge=1)),g(16),g(26),g(36)],[(0,9,10.4),(-30,4.6,9,'door',dict(st='aqua')),g(34)],[g(10)],[g(9)],**W)
        b.room('Gate hall',-9,9,0,36,'terrazzo'); b.room('Changing room',-44,-9,0,36,'rubber_blue'); b.room('Fan shop',9,44,0,18,'gymfloor'); b.room('Press room',9,22,18,36,'carpet_navy'); D=restrooms(b,22.3,44,18,35.55)
        b.wall('z',-9,.45,35.55,[(28,4.6,9,'door',dict(st='aqua'))]); b.wall('z',9,.45,35.55,[(9,8,10),(27,4.4,9,'door',dict(st='navyp'))]); b.wall('x',18,9.3,43.55,D); b.wall('z',22,18.3,35.55)
        # gate hall
        for x in(-5,0,5): 
            with b.group('TurnStile'),b.at(x,0,7): b.box(-.7,.7,0,3.4,-1.4,1.4,'steel','GateBody'); b.box(-.5,.5,3.4,3.5,-1.2,1.2,'aqua','GateTop',nc=1); [b.cyl(1.5,2.6+.5*k,0,.16,1.7,'steel','x','GateBar',nc=1) for k in(-1,0,1)]; b.box(-.4,.4,3.5,3.8,-1.1,-.5,'neon_green','GateLight',nc=1)
        with b.group('Trophies'),b.at(-8.6,0,17,'R'): b.box(-6,6,0,2.4,-2,0,'walnut','TrophyCase'); b.box(-6,6,2.4,8,-1.9,-.1,'glass','TrophyGlass',nc=1); [(b.cyl(-4.6+2.3*i,2.7,-1,.9,.6,'dark',name='Cup',nc=1),b.cyl(-4.6+2.3*i,3.5,-1,.3,1.2,'gold',name='Cup',nc=1),b.cyl(-4.6+2.3*i,4.7,-1,1.3,1.4,'gold',name='Cup',nc=1)) for i in range(5)]; b.box(-.6,.6,8,8.8,-1.6,-1.4,'gold','CupCard',nc=1,use='read',ua=dict(Title='The trophies',Text='Bay Cup winners, five years in a row. The sixth cup has a place ready, right next to the door.'))
        npc(b,5.6,3.4,'F','Gate Gus','Gate helper',['Tickets? Today it is free!','The pitch is straight ahead. Kick the ball!'],'#1f8a99'); b.downlight(0,8); b.downlight(0,28); b.box(-3,3,0,.03,.6,35.4,'aqua','FloorPath',nc=1)
        # changing room
        P(b,-43.5,24,'R',locker,10,'aqua'); P(b,-20,.5,'B',locker,8,'coral'); 
        for z in(12,24): P(b,-27,z,'F',lambda k:(k.box(-7,7,1.3,1.6,-.8,.8,'oakw','BenchTop'),[k.box(x-.2,x+.2,0,1.3,-.7,.7,'steel','BenchLeg') for x in(-6,6)],[k.seat(-6.6+3.4*i,-3.6+3.4*i,1.6,1.7,-.8,.8,'oakw') for i in range(4)]))
        P(b,-9.6,14,'L',board,10,'Team plan'); [P(b,-42+4.4*i,35.5,'F',shower,4,3.6) for i in range(2)]; [b.downlight(x,z) for x in(-34,-18) for z in(9,27)]; npc(b,-14,14,'L','Coach Rosa','Football coach',['Pass, run, shoot. Easy!','The other team is scared of our mascot.'],'#cf4a3d'); P(b,-12,33,'F',ballrack)
        # fan shop
        P(b,20,11,'R',gondola,8,0,False,'Scarf'); P(b,28,11,'R',gondola,8,3,False,'Cap'); P(b,36,14.4,'F',rack,8,2); [P(b,x,2.2,'B',mannequin,c,'navyp') for x,c in((15,'aqua'),(35,'coral'))]
        with b.at(42.6,0,8,'L'): b.box(-2.6,2.6,0,3.3,-1.4,.2,'aqua','ShopDesk'); till(b,'Scarf|Cap|T-shirt|Football','Fan shop',3.3)
        npc(b,43,11.6,'L','Fay','Shop helper',['Blue scarf or red scarf?','I have every ticket since 2015.'],'#1f8a99'); b.downlight(18,9); b.downlight(34,9)
        # press room; on the outside of its wall a painted board for everybody on the pitch
        with b.group('PitchBoard'),b.at(14.6,0,36.47,'B'): b.box(-8.2,8.2,4.2,11,-.12,0,'navyp','Mural',nc=1); b.box(-8.24,8.24,4.16,4.5,-.16,0,'aqua','MuralLine',nc=1); b.box(-8.24,8.24,10.7,11.04,-.16,0,'aqua','MuralLine',nc=1); b.sign(0,8.6,-.12,14.6,2.5,'DREAM BAY',st='navyp',color='#ffffff',d=.04); b.sign(0,6,-.12,12.6,1.2,'OUR TEAM. OUR CITY.',st='navyp',color='#7fe3c4',d=.04)
        b.box(9.8,21.4,3,11,35.2,35.4,'navyp','PressWall',nc=1); [b.sign(11.7+3.9*i,9.4-2.6*j,35.2,3.5,1.1,('BAY','DREAM','GOAL')[(i+j)%3],st='navyp',color='#7fe3c4',d=.05) for i in range(3) for j in range(3)]
        P(b,15.6,31.4,'F',lambda k:(k.box(-4,4,0,3,-1,1,'aqua','PressDesk'),k.box(-4.2,4.2,3,3.2,-1.2,1.2,'whiteboard','PressTop'),[(k.cyl(x,3.7,-.3,.1,1,'black',name='Mic',nc=1),k.ball(x,4.2,-.3,.4,'dark',name='Mic',nc=1)) for x in(-2.4,0,2.4)])); [P(b,x,33.6,'F',chair,'navy','dark') for x in(13.8,17.4)]
        P(b,19,22,'B',camera); [P(b,x,23,'B',chair,'coral','dark') for x in(11.4,14.6)]; b.downlight(15.5,27)
    with b.group('VipDeck'):
        flatroof(b,-44.8,44.8,-.8,36.8,14,'whiteboard','deck',2.6,'aqua',gaps=[(43.9,45.1,27.2,33)])
        with b.group('DeckStairs'):
            with b.at(45.4,0,6): b.stairs(5,14,1.5,1,'concrete','LR',top='aqua')
            b.box(44.8,50.6,13,14,27,33.2,'deck','DeckLanding'); b.rail('z',50.4,27,32.9,y=14,top='aqua'); b.rail('x',33.0,45.1,50.25,y=14,top='aqua'); [b.box(50,50.6,-.1,13,z,z+.6,'steel','DeckPost') for z in(27.2,32.6)]
            with b.at(47.9,0,5.4): b.sign(0,16.6,0,5.4,1.6,'ROOF DECK',st='aqua',color='#ffffff'); [b.box(x-.2,x+.2,-.1,17.4,.02,.4,'steel','SignPost') for x in(-2.9,2.9)]
        with b.at(0,14,0): [P(b,x,24,'B',lambda k:sofa(k,9,'aqua','coral')) for x in(-22,-6,10)]; [P(b,x,30,'F',coffee) for x in(-22,-6,10)]; P(b,30,14,'L',juicebar,12,4); npc(b,33,14,'L','Vera','Juice maker',['Best seats in the house!'],'#f0806a'); [P(b,x,4,'F',planter,10) for x in(-30,-10,10)]; [P(b,x,16,'F',palm2,9,.7) for x in(-34,18)]
def stadium(b):
    b.start=(-121,60); b.box(-140,-122,-1.1,-.1,-92,92,'paving','TestGround')
    lot(b,-122,122,-92,92,'paving',[(-72,72,-46,46)],name='StadiumGround'); pitch(b)
    with b.group('Stadium'):
        with b.at(0,0,51): stand(b,112,6,('aqua','whiteboard','coral'),(-19,19))
        with b.at(0,0,-51,'B'): stand(b,112,6,('coral','whiteboard','aqua'),(-19,19))
        with b.at(77,0,0,'L'): stand(b,78,6,('petal_yellow','whiteboard'),(0,))
        with b.at(-118,0,0,'L'): teamhouse(b)
        with b.group('AdBoards'):
            T=('DREAM BAY','EAT FRUIT','SKY TRAIN','BE KIND','BAY MALL','GOOD GAME','SEA BREEZE')
            for s in(-1,1):
                for i in range(7): 
                    with b.at(-54+18*i,0,s*47.4,'F' if s>0 else 'B'): b.sign(0,1.2,0,14,2.3,T[(i+(s>0))%7],st=('aqua','coral','navyp')[i%3],color='#ffffff',d=.3)
            for i in range(4):
                with b.at(73.4,0,-27+18*i,'L'): b.sign(0,1.2,0,14,2.3,T[(i+3)%7],st=('coral','navyp','aqua')[i%3],color='#ffffff',d=.3)
        with b.group('ScoreBoard'):
            for z in(-14,14): b.box(-100.8,-99.2,14,42,z-.8,z+.8,'steel','BoardPost')
            b.box(-101,-99,27,43,-21,21,'navyp','BoardBox'); b.box(-99,-98.8,28,40,-20,20,'screen','MatchScreen',nc=1,use='screen',ua=dict(Kind='match',Face='Right'))
            with b.at(-98.95,0,0,'R'): b.sign(0,41.6,0,38,2,'DREAM BAY STADIUM',st='navyp',color='#7fe3c4',d=.1)
            with b.at(-101,0,0,'L'): b.sign(0,35,0,38,8,'DREAM BAY\nSTADIUM',st='navyp',color='#ffffff',d=.2)
        for x,z in((-76,-60),(-76,60),(88,-62),(88,62)):
            with b.group('FloodLight'): b.cyl(x,24,z,1.6,48,'steel',name='LightMast'); a=math.degrees(math.atan2(-x,-z))
            with b.at(x,48,z,turn=a+180): b.box(-7,7,-4,4,-1,0,'dark','LampPanel',nc=1); [b.box(-6.6+4.5*i,-2.6+4.5*i,-3.6+4*j,-.4+4*j,-1.2,-1,'neon_white','FloodLamp',nc=1,tag='DreamNight',**(dict(light=[60,2]) if (i,j)==(1,0) else {})) for i in range(3) for j in range(2)]
        for x,z,c in((-119,56,'aqua'),(-119,68,'coral'),(-119,-56,'aqua'),(-119,-68,'coral'),(104,84,'petal_yellow'),(104,-84,'petal_yellow')): P(b,x,z,'F',flag,c)
        P(b,84,58,'L',cart,'coral','Hot dog|Popcorn|Lemonade|Fries','Match snacks','MATCH SNACKS',y=-.1); npc(b,86.2,58,'L','Hugo','Snack seller',['Popcorn! Hot popcorn!'],'#f0806a',y=-.1); P(b,84,-58,'L',cart,'aqua','Ice cream|Water|Slush','Cool drinks','ICE COLD',y=-.1); npc(b,86.2,-58,'L','Ines','Drinks seller',['Cold water for the players!'],'#59c3cf',y=-.1)
        # players, mascot and fans
        npc(b,-20,8,'R','Leo Fast','Striker',['Pass me the ball!','I once scored from the car park.'],'#59c3cf','#fafafa'); npc(b,24,-14,'L','Maya Kick','Midfielder',['Kick the ball into the goal!','Good shot!'],'#59c3cf','#fafafa'); npc(b,60,0,'L','Big Ben','Goalkeeper',['Nothing gets past me. Almost nothing.'],'#f4c542','#2f3237'); npc(b,0,-48.6,'B','Shelly','Mascot',['Give me a B! Give me an A! Give me a Y!'],'#5aa469','#5aa469','dance',y=-.1)
        for x,i,n,c in((-30,2,'Sami','#f0806a'),(-8,3,'Rita','#59c3cf'),(6,1,'Paul','#f4c542'),(34,4,'Dina','#59c3cf')): npc(b,x,51+3.4*i+2.2,'F',n,'Fan',['Come on, Bay!','What a match!'],c,'#2c3e5c','sit',y=1.3+1.3*i+1.4)
        for x,i,n,c in((-26,3,'Otto','#cf4a3d'),(12,2,'Mona','#ee9ab4')): npc(b,x,-51-3.4*i-2.2,'B',n,'Fan',['Goal! Oh. Not yet.'],c,'#2c3e5c','sit',y=1.3+1.3*i+1.4)
# ---------------------------------------------------------------- karts
def kart(b,paint='paint_red',n=1):
    """one-seat racing kart; front looks along -Z"""
    N=dict(nc=1,noq=1)
    with b.group('Car'):
        b.box(-2.1,2.1,.45,1.3,-4,4,'dark','Chassis',tr=1,tag='DreamCar',ua=dict(Title='Bay Kart',TopSpeed=72,Wheelbase=5.8,Kart=True)); b.box(-1.6,1.6,.5,.62,-3.2,3.6,'dark','KartFloor',nc=1)
        for s in(-1,1):                                                            # the steel frame, side pods, pedals
            F=[(s*.9,.7,-4.3),(s*1.5,.7,-2.2),(s*1.7,.7,2.4),(s*1.4,.8,4.2)]; [b.rod(p,q,.24,'steel','KartFrame',nc=1) for p,q in zip(F,F[1:])]; b.rod((s*1.5,.7,-2.9),(s*2.0,.8,-2.9),.24,'steel','KartFrame',nc=1)
            b.oval(s*2.45,1.05,.15,1.0,1.0,3.5,paint,'KartPod'); b.box(s*1.95,s*2.9,.62,1.2,-1.2,1.5,paint,'KartPod',nc=1); b.box(s*2.92,s*2.96,.9,1.25,-.8,1.1,'whiteboard','KartPod',nc=1); b.rod((s*1.7,.75,-1.2),(s*2.4,.9,-1.2),.16,'steel','KartFrame',**N); b.rod((s*1.7,.75,1.4),(s*2.4,.9,1.4),.16,'steel','KartFrame',**N)
            b.box(s*.75-.22,s*.75+.22,.95,1.6,-3.0,-2.9,('lamp_red','lime')[s>0],'Pedal',nc=1); b.rod((s*.75,.7,-3.2),(s*.75,1.1,-2.95),.1,'steel','Pedal',**N)
        b.oval(0,1.05,-3.9,3.0,.95,1.9,paint,'KartNose'); b.quad((-1.0,1.3,-4.2),(1.0,1.3,-4.2),(.72,2.35,-2.5),(-.72,2.35,-2.5),paint,.16,'KartNose'); b.oval(0,.75,-4.45,5.2,.62,.9,'dark','KartBumper'); b.cyl(0,.85,4.35,.5,4.4,'dark','x','KartBumper',nc=1); b.rod((0,1.3,-3.0),(0,2.55,-1.42),.16,'steel','Column',nc=1)
        b.box(-.95,.95,.8,1.2,.1,2,'dark','SeatCushion',nc=1); [b.oval(s*.92,1.6,1.2,.4,1.4,2.2,'dark','SeatSide') for s in(-1,1)]; b.slope(-.85,.85,1.9,1.2,2.5,3.4,.3,'dark','SeatBack',nc=1); b.oval(0,3.4,2.5,1.7,.6,.45,'dark','SeatBack'); b.box(-.5,.5,1.2,1.24,.4,1.7,paint,'SeatStripe',**N)
        b.box(-.9,.9,1.24,1.42,.2,1.9,'dark','DriverSeat',seat='drive',nc=1,tr=1); wheelhand(b,0,2.6,-1.3)
        b.box(.3,1.6,.9,1.9,2.7,3.9,'lightgrey','KartEngine',nc=1); [b.box(.24,1.66,1.02+.17*k,1.08+.17*k,2.64,3.96,'steel','EngineFin',**N) for k in range(5)]; b.cyl(.95,2.1,3.3,.7,.5,'dark',name='EngineTop',nc=1); b.oval(-.7,1.35,3.3,1.1,1.0,1.2,'lamp_red','FuelTank'); b.cyl(-.7,1.9,3.3,.3,.14,'dark',name='FuelCap',**N); b.rod((1.6,1.3,3.5),(2.0,1.3,4.4),.3,'steel','Exhaust',nc=1); b.cyl(0,.8,2.9,.2,3.6,'steel','x','Axle',nc=1); b.cyl(.0,.8,2.9,1.0,.08,'steel','x','Sprocket',**N)
        b.add([0,1.93,-3.41],[1.05,1.0,.05],'whiteboard',R=turn3(58.3,0,0),name='KartNumber',nc=1,text=str(n),tc='#23272e')
        for k,x,z in(('FL',-2.3,-2.9),('FR',2.3,-2.9),('RL',-2.35,2.9),('RR',2.35,2.9)): wheel(b,k,x,z,.8,.95 if k[0]=='R' else .75)
TRACK=[(-54,-60),(-54,-18),(-54,20),(-40,42),(-13,44),(2,26),(-9,6),(-21,-14),(-14,-34),(14,-39),(30,-21),(28,7),(39,35),(58,32),(60,-1),(58,-43),(45,-69),(10,-73),(-30,-77),(-49,-75)]
def ribbon(b,pts,w,st,step=6,name='Track',kerb=True,y=0,loop=True):
    T=trip.Trip([(x,0,z,20) for x,z in pts],loop=loop); n=round(T.length/step); s=T.length/n; out=[]
    for i in range(n):
        p=T.at(s*(i+.5)); a=T.look(s*i,1); c=T.look(s*(i+1),1); d=T.look(s*(i+.5),1); bend=math.asin(max(-1,min(1,a[0]*c[2]-a[2]*c[0]))); out.append((p,d,bend))
        with b.at(p[0],y,p[2],turn=math.degrees(math.atan2(d[0],d[2]))):
            L=s+abs(bend)*w*.62; b.box(-w/2,w/2,-.5,-.03+.006*(i%3),-L/2,L/2,st,name)
            if kerb:
                for q in(-1,1): m=(s+q*bend*w/2)*1.02; b.box(q*w/2-.7,q*w/2+.7,-.4,.08+.006*(i%2),-m/2,m/2,('red','whiteboard')[i%2],'Kerb') if m>.5 else None
    return T,out
def karts(b):
    b.start=(-20,89); W=20
    lot(b,-72,72,-90,58,'grass',name='KartGrass',top=-.12); lot(b,-72,72,58,90,'paving',name='KartPaddock'); lot(b,-58,-8,50,58,'asphalt',name='PitLane',top=-.09)
    with b.group('KartTrack'):
        T,seg=ribbon(b,TRACK,W,'asphalt')
        with b.group('TyreWall'):
            for i,(p,d,k) in enumerate(seg):
                if abs(k)>.09 and not(p[2]>38 and p[0]<-6):
                    q=1 if k>0 else -1; x,z=p[0]+d[2]*q*(W/2+3)*1,p[2]-d[0]*q*(W/2+3)
                    if abs(x)<71 and z>-89:
                        with b.at(x,0,z,turn=math.degrees(math.atan2(d[0],d[2]))): b.box(-.9,.9,-.1,1.9,-3.4,3.4,('red','whiteboard','aqua')[i%3],'TyreStack')
        # start line, arch and four gates for the lap clock
        with b.at(-54,0,-22): [b.box(-W/2+1.25*i,-W/2+1.25*(i+1),0,.05,-1.25+1.25*j,1.25*j,('dark','whiteboard')[(i+j)%2],'StartLine',nc=1) for i in range(16) for j in range(2)]
        with b.group('StartArch'),b.at(-54,-.1,-22): gates.raceway(b)
        for g,at in enumerate((0,.27,.52,.78)):
            i=min(range(len(seg)),key=lambda j:(seg[j][0][0]+54)**2+(seg[j][0][2]+22)**2) if g==0 else None; j=(i if g==0 else (I0+round(len(seg)*at)))%len(seg)
            if g==0: I0=j
            p,d,_=seg[j]
            with b.at(p[0],0,p[2],turn=math.degrees(math.atan2(d[0],d[2]))): b.spot(-W/2-1,W/2+1,0,8,-2,2,'LapGate',tag='DreamGate',ua=dict(Gate=g+1))
        with b.group('Karts'):
            for i,c in enumerate(('paint_red','paint_blue','paint_yellow','paint_green','paint_white','paint_black','paint_red','paint_blue')): P(b,-54+6.6*i,64,'F',kart,c,i+1,y=-.1)
            [b.box(-54+6.6*i-3.2,-54+6.6*i-3,-.1,-.06,59,69,'line','KartLine',nc=1) for i in range(9)]
    with b.group('KartHouse'):
        x0,x1,z0,z1=10,58,64,86; W2=dict(sto='whiteboard',sti='wall',fr='coral')
        b.shell(x0,x1,z0,z1,[(22,14,10.4),(46,16,10.4,'win',dict(sill=.8,div=4))],[(22,6,9.6,'glass'),(44,12,10,'win',dict(sill=2,div=3))],[(75,6,9.6,'glass')],[(75,10,10,'win',dict(sill=2,div=3))],**W2)
        b.room('Kart garage',x0,33,z0,z1,'tile_dark'); b.room('Racer lounge',33,x1,z0,z1,'carpet_red'); b.wall('z',33,z0+.45,z1-.45,[(75,6,9.6)]); flatroof(b,x0-.8,x1+.8,z0-.8,z1+.8,14,'whiteboard','concrete',1.6,'coral'); b.sign(34,12.2,63.2,30,2.4,'BAY KARTS',st='coral',color='#ffffff',d=.2)
        P(b,11,70,'R',lambda k:(k.box(-4,4,0,3,-2.4,0,'steel','WorkBench'),k.box(-4,4,4,8.6,-.2,0,'dark','ToolWall',nc=1),[k.box(-3.4+.9*i,-3.1+.9*i,4.8+.6*(i%3),6.8+.4*(i%2),-.4,-.2,('coral','steel','petal_yellow')[i%3],'Tool',nc=1) for i in range(8)])); [b.cyl(12.6,.5+.95*i,82,2.2,.9,'tyre',name='TyrePile') for i in range(3)]; [b.cyl(15,.5+.95*i,83.4,2.2,.9,'tyre',name='TyrePile') for i in range(2)]; npc(b,28,72,'F','Turbo Tara','Kart mechanic',['Every kart is ready. Pick a colour!','Drive through the big arch to start your lap.'],'#cf4a3d','#2f3237')
        with b.at(45,0,85.4): b.box(-5,5,3.6,10,-.3,0,'black','LapFrame',nc=1); b.box(-4.8,4.8,3.8,9.8,-.36,-.3,'screen','LapScreen',nc=1,use='screen',ua=dict(Kind='laps'))
        P(b,45,77,'B',lambda k:sofa(k,9,'coral','navy')); [P(b,56.8,68+3.6*i,'L',arcade,i+1) for i in range(2)]; P(b,56.8,82,'L',vending,'Water|Lemonade|Snack bar'); P(b,36,66,'B',lambda k:[(k.box(-1+1.6*i-.6,-1+1.6*i+.6,3,3.2,-.8,.2,'oakw','HelmetShelf',nc=1),k.ball(-1+1.6*i,3.8,-.3,1.3,('coral','aqua','petal_yellow')[i],name='Helmet',nc=1,**(dict(use='take',ua=dict(Item='Helmet')) if i==1 else {}))) for i in range(3)]); b.downlight(16,75); b.downlight(27,75); b.downlight(40,75); b.downlight(52,75)
    with b.group('KartSeats'):
        [P(b,x,60.4,'B',parkbench) for x in(16,28,40,52)]
        for i in range(23): b.box(12+2*i-.1,12+2*i+.1,-.1,3.2,57.9,58.1,'whiteboard','FencePost',nc=1)
        b.box(11.8,56.2,3,3.3,57.85,58.15,'coral','FenceRail',nc=1); b.box(11.8,56.2,1.4,1.6,57.9,58.1,'whiteboard','FenceRail',nc=1); b.box(11.8,56.2,-.1,3.2,57.9,58.1,'white','FenceBlock',tr=1,noq=1)
    with b.group('KartTrees'):
        for x,z in((-68,-84),(-20,-52),(-34,0),(-34,-46),(6,-14),(12,14),(44,4),(44,-30),(0,-56),(-68,48),(24,-56),(66,48)): P(b,x,z,'F',tree if (x+z)%4 else palm2,14,1)
        for x,z,c in((8,88,'coral'),(-8,88,'aqua'),(-32,88,'coral')): P(b,x,z,'F',flag,c,14)
        npc(b,-62,60,'F','Marshal Mo','Race marshal',['Green light! Go, go, go!','Four gates, one lap. Your time is on the board.'],'#f4c542','#2f3237',y=-.1)
