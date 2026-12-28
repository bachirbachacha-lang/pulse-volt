"""Wonder Park, the big fun park between the port and the green valley: a roller coaster with a lift hill, a drop and a helix, a giant wheel, a drop tower, flying swings, bumper cars,
a carousel, a park train, a stage, an arcade with warm lamps, a food hall and a toy shop."""
from bits import *
from streets import ferris,carousel,fairtrain,cart
from parkthings import bandstand
from vehicles import car,chassis,wheelhand
from mall import claw
from peak import bulbs_,flagpole_
import trip
PAD=(-640,-40,1500,1920,4); Y=PAD[4]
# --- the roller coaster: every point is (x, height over the ground of the park, z) -----------------------------------------------------------
CX=-408; HX,HZ=-494,1756
def comet():
    """the whole way of the coaster with its speeds. First the way itself, then the speed from the height: down is fast, up is slow"""
    P=[(CX,7,1730),(CX,7,1700),(-411,7.2,1674),(-424,8,1652),(-446,10,1639),(-470,16,1634),(-498,35,1632),(-528,56,1632),(-556,75,1632),(-576,83,1634),(-596,84,1644),(-608,80,1660),(-613,68,1677),(-614,46,1694),(-614,25,1710),(-614,12,1728),(-614,9,1750),(-614,18,1774),(-614,38,1796),(-612,52,1816),(-605,56,1838),(-589,52,1858),(-566,40,1871),(-542,22,1879),(-518,11,1884),(-496,13,1884),(-474,26,1880),(-453,35,1870),(-439,35,1852),(-434,31,1832),(-436,28,1810),(-440,26,1786)]
    lift=(6,9); n=len(P)
    for i in range(1,15):                                              # the helix: round and round, smaller and lower
        a=45*i; u=i/14; R=54-14*u; P.append((round(HX+R*math.cos(math.radians(a)),1),round(25-17*u,1),round(HZ-R*math.sin(math.radians(a)),1)))
    P+=[(-468,7.4,1799),(-444,7.1,1804),(-424,7,1805.5),(-411.6,7,1799),(CX,7,1786),(CX,7,1764)]
    v2=100.; out=[]
    for i,p in enumerate(P):
        if i==0: out.append((*p,0,14)); continue
        d=math.dist(p,P[i-1])
        if i<=5: v=10
        elif i<=9: v=11; v2=v*v
        else: v2=max(150,v2+72*(P[i-1][1]-p[1])-1.9*d); v=min(74,math.sqrt(v2))
        out.append((*p,round(v,1)))
    for k,v in zip(range(-1,-7,-1),(7,12,18,26,34,40)): out[k]=(*out[k][:3],min(v,out[k][3]))
    return out
COMET=comet(); BANK=46
def speed(T,d):
    for t0,t1,at,v,g in T.legs:
        s=v*(t1-t0)+g*(t1-t0)**2/2
        if at<=d<=at+s+1e-6: return math.sqrt(max(0,v*v+2*g*(d-at)))
    return 0
def frame(T,d,top,soft=4):
    """place, right, up and forward of a car at d: the same sums as in Trips.luau"""
    at=T.at(d); f=T.look(d,soft); a,c=T.flat(d-10),T.flat(d+10); q=min(1,speed(T,d%T.length)/top); r=max(-.55,min(.55,BANK*(a[2]*c[0]-a[0]*c[2])/20*q*q))
    X=[-f[2],0,f[0]]; L=math.hypot(X[0],X[2]); X=[X[0]/L,0,X[2]/L]; U=[X[1]*f[2]-X[2]*f[1],X[2]*f[0]-X[0]*f[2],X[0]*f[1]-X[1]*f[0]]; c_,s_=math.cos(r),math.sin(r)
    return at,[X[k]*c_+U[k]*s_ for k in range(3)],[U[k]*c_-X[k]*s_ for k in range(3)],f
def coastertrack(b):
    T=trip.Trip(COMET,loop=True); top=max(l[3] for l in T.legs); n=round(T.length/8.2); s=T.length/n; F=[frame(T,s*i,top) for i in range(n)]
    pt=lambda f,x,y:tuple(f[0][k]+f[1][k]*x+f[2][k]*y for k in range(3))
    with b.group('Coaster'):
        with b.group('Track'):
            for i in range(n):
                p,q=F[i],F[(i+1)%n]
                for x in(-1.8,1.8): b.rod(pt(p,x,-.75),pt(q,x,-.75),.5,'coral','CoasterRail',nc=1)
                b.rod(pt(p,0,-2.3),pt(q,0,-2.3),.95,'navy','CoasterSpine',nc=1); [b.rod(pt(p,x,-.8),pt(p,0,-2.2),.3,'navy','CoasterTie',**N) for x in(-1.8,1.8)]
        with b.group('Supports'):
            low=[(f[0][0],f[0][1],f[0][2]) for f in F]
            for i in range(0,n,4):
                x,y,z=pt(F[i],0,-2.6)
                if y<3.2: continue
                if any(abs(q[0]-x)<5 and abs(q[2]-z)<5 and q[1]<y-3 for q in low): continue
                b.cyl(x,y/2,z,1.5 if y>20 else 1.1,y,'navy',name='CoasterPost'); b.box(x-1.6,x+1.6,-.3,.5,z-1.6,z+1.6,'concrete','CoasterFoot')
                if y>24:
                    R=F[i][1]; L=math.hypot(R[0],R[2]) or 1
                    for s_ in(-1,1):
                        u=(x+s_*R[0]/L*y*.3,0,z+s_*R[2]/L*y*.3)
                        if not any(abs(q[0]-(x+u[0])/2)<6 and abs(q[2]-(z+u[2])/2)<6 and q[1]<y*.5+6 for q in low): b.rod(u,(x,y-3,z),.9,'navy','CoasterLeg',nc=1); b.box(u[0]-1.2,u[0]+1.2,-.3,.4,u[2]-1.2,u[2]+1.2,'concrete','CoasterFoot')
        with b.group('LiftHill'):                                         # the chain and the stairs beside the lift hill
            L=[(-470,16,1634),(-498,35,1632),(-528,56,1632),(-556,75,1632)]
            for p,q in zip(L,L[1:]): b.rod((p[0],p[1]-.8,p[2]),(q[0],q[1]-.8,q[2]),.4,'dark','LiftChain',**N); b.beam((p[0],p[1]-1.4,p[2]+4),(q[0],q[1]-1.4,q[2]+4),2.4,.3,'zinc_dark','LiftStairs',nc=1); [b.rod((p[0],p[1]+2,p[2]+z),(q[0],q[1]+2,q[2]+z),.2,'yellow','LiftHandrail',**N) for z in(2.9,5.1)]; [b.rod((m[0],m[1]-1.4,m[2]+z),(m[0],m[1]+2,m[2]+z),.16,'yellow','LiftHandrail',**N) for m in(p,[(u+v)/2 for u,v in zip(p,q)]) for z in(2.9,5.1)]
def coasterstation(b):
    """the station with a wavy striped roof; y 7 = floor level with the cars"""
    x0,x1,z0,z1=CX+3.2,CX+15,1712,1782
    with b.group('CometStation'):
        b.box(x0,x1,-.4,7,z0,z1,'terrazzo','CoasterDeck'); b.box(CX-15,CX-3.2,-.4,7,z0,z1,'terrazzo','CoasterDeck'); [b.box(x-.4 if x<CX else x,x if x<CX else x+.4,7,7.05,z0,z1,'yellow','DeckLine',**N) for x in(CX-3.2,CX+3.2)]
        with b.at(x1+8.0,-.1,1766,'R'): b.stairs(12,7,1.1,7.1/7,'terrazzo','LR')
        b.rail('z',x1-.2,z0,1759.6,3.4,7); b.rail('z',x1-.2,1772.4,z1,3.4,7); b.rail('x',z0+.2,x0+.4,x1,3.4,7); b.rail('x',z1-.2,x0+.4,x1,3.4,7); b.rail('z',CX-14.8,z0,z1,3.4,7)
        for z in(1716,1734,1752,1778): [b.box(x-.4,x+.4,7,18.4+q,z-.4,z+.4,'whiteboard','StationPost') for x,q in((CX-14.2,0),(CX+14.2,1.8))]
        n=12; u=(z1-z0+6)/n
        for i in range(n):
            z=z0-3+u*i; y=lambda x,z_:18.8+(x-CX+15)/30*1.8+1.3*math.sin((z_-z0)/11); b.quad((CX-17,y(CX-17,z),z),(CX+17,y(CX+17,z),z),(CX+17,y(CX+17,z+u),z+u),(CX-17,y(CX-17,z+u),z+u),('coral','cream')[i%2],.3,'StationRoof',nc=1)
        [P(b,CX+11,z,'L',ticket,'Comet',1,'Comet','Ride the roller coaster','coral',14,y=7) for z in(1734,1752)]; getoff(b,'Comet',1,'Comet station',CX+11.6,1720,7); b.sign(CX+15.6,14.6,1737,1,1,'',st='coral') if False else None
        with b.at(CX+15.4,0,1738,'R'): b.sign(0,14.4,-.3,24,4.4,'COMET',st='navyp',color='#ffb454',d=.5); [b.ball(-13.4+26.8*i/12,17.2,-.5,.7,'neon_amber',name='SignBulb',nc=1,tag='DreamNight',**(dict(light=[14,.6]) if i%4==2 else {})) for i in range(13)]
        with b.at(CX-9,7,1720,'B'): b.box(-2.2,2.2,0,3.4,-1,1,'navyp','ControlDesk'); b.slope(-2,2,-1,3.4,1,3.9,.2,'lightgrey','ControlTop',nc=1); [b.ball(-1.4+.7*i,3.85,0,.34,('neon_red','neon_green','neon_amber','neon_blue','neon_red')[i],name='ControlKnob',**N) for i in range(5)]
        npc(b,CX-9,1724.6,'R','Zoe','Coaster driver',['Hands up on the big drop. Both of them!','Bar down, hat off, smile on.','Fifty-six percent of the riders scream. The others just forgot.'],'#e8694a',y=7)
def cometcars(b):
    """the train: three cars with four seats. They stand in the station, the scripts drive them"""
    x,y,z=COMET[0][:3]
    for i in range(3):
        with b.group('TripCar'),b.at(x,Y+y,z+11*i):
            b.box(-1.7,1.7,-.3,.0,-4.6,4.6,'dark','TripBase',ua=dict(Car=i),nc=1); [b.quad((s*1.75,-.2,-4.6),(s*1.75,-.2,4.6),(s*2.1,1.5,4.4),(s*2.1,1.2,-4.4),'coral',.16,'CoasterSide',nc=1) for s in(-1,1)]; [b.beam((s*2.0,.75,-4.5),(s*2.0,.95,4.5),.12,.4,'petal_yellow','CoasterStripe',**N) for s in(-1,1)]; [b.cyl(s*1.8,-.6,zz,.9,.4,'dark','x','CoasterWheel',nc=1) for s in(-1,1) for zz in(-3.4,3.4)]
            if i==0: b.oval(0,.7,-5.2,3.6,2.1,4.2,'coral','CoasterNose'); b.oval(0,1.2,-5.6,2.2,1.2,3.2,'petal_yellow','CoasterNose'); [b.ball(s*1.0,.9,-6.9,.5,'neon_white',name='CoasterLamp',nc=1) for s in(-1,1)]
            else: b.quad((-1.9,-.2,-4.6),(1.9,-.2,-4.6),(2.0,1.6,-4.5),(-2.0,1.6,-4.5),'coral',.16,'CoasterFront',nc=1)
            b.box(-1.9,1.9,-.2,1.7,4.4,4.6,'coral','CoasterBack',nc=1); b.rod((0,-.3,4.6),(0,-.3,6.4),.3,'dark','Coupling',**N) if i<2 else None
            for zz in(-1.9,2.3):
                b.box(-1.7,1.7,.0,.75,zz-.8,zz+.8,'navy','CoasterSeat',nc=1); b.slope(-1.7,1.7,zz+.8,.6,zz+1.5,3.4,.3,'navy','CoasterSeatBack',nc=1); [b.oval(s*.85,3.5,zz+1.5,.9,.8,.4,'navy','HeadRest') for s in(-1,1)]; b.rod((-1.7,1.5,zz-.95),(1.7,1.5,zz-.95),.22,'yellow','LapBar',nc=1); [b.rod((s*1.75,.9,zz+.2),(s*1.7,1.5,zz-.95),.16,'yellow','LapBar',**N) for s in(-1,1)]
                [b.box(s*.85-.7,s*.85+.7,.75,.95,zz-.7,zz+.7,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1) for s in(-1,1)]
# --- the drop tower -----------------------------------------------------------------------------------------------
DX,DZ=-340,1852; DROP=[(DX,1.2,DZ,0,12),(DX,30,DZ,13),(DX,88,DZ,13),(DX,97,DZ,3),(DX,97.6,DZ,2),(DX,96,DZ,10),(DX,70,DZ,48),(DX,34,DZ,58),(DX,16,DZ,26),(DX,8,DZ,9),(DX,3,DZ,4)]
def droptower(b):
    H=112
    with b.group('SkyDrop'),b.at(DX,0,DZ):
        b.cyl(0,.2,0,44,.6,'terrazzo',name='DropFloor'); b.cyl(0,.52,0,30,.06,'yellow',name='DropRing',**N); b.cyl(0,.56,0,28.6,.06,'navy',name='DropRing',**N); [b.box(sx*2.6-.5,sx*2.6+.5,.5,H,sz*2.6-.5,sz*2.6+.5,'whiteboard','DropPost') for sx in(-1,1) for sz in(-1,1)]
        for i in range(14):
            y0,y1=.5+8*i,.5+8*(i+1)
            for f in('F','B','L','R'):
                with b.at(0,0,0,f): b.rod((-2.6,y0,-2.6),(2.6,y1,-2.6),.34,'coral' if i%2 else 'petal_yellow','DropCross',**N); b.box(-2.6,2.6,y1-.2,y1+.2,-2.8,-2.4,'whiteboard','DropBeam',**N)
        b.cyl(0,H+1,0,9,2,'coral',name='DropTop'); b.cyl(0,H+3.4,0,6,2.8,'petal_yellow',name='DropTop',nc=1); b.rod((0,H+4.6,0),(0,H+13,0),.3,'steel','DropPole',nc=1); b.ball(0,H+13.4,0,1.4,'neon_red',name='Beacon',nc=1,light=[40,1],tag='DreamNight'); [b.ball(4.6*math.cos(a),H+1,4.6*math.sin(a),.8,'neon_amber',name='DropBulb',nc=1,tag='DreamNight') for a in[math.pi*i/6 for i in range(12)]]
        for f in('F','B'):
            with b.at(0,0,0,f): b.sign(0,H+7.6,-.4,11,4.2,'SKY\nDROP',st='navyp',color='#ffd75e',d=.3)
        P(b,-13,-15.6,'F',ticket,'SkyDrop',1,'Sky Drop','Up, up ... and down','navyp',14,y=.5); getoff(b,'SkyDrop',1,'Sky Drop',13,-14,.5); npc(b,-9,-17,'F','Milo','Drop master',['Three, two ... I never say one.','From the top you can see the ships in the port.'],'#4a5fb0',y=.5)
        for i in range(12):
            a=math.radians(30*i+15)
            if i in(8,9): continue
            p,q=(21*math.cos(a-.262),21*math.sin(a-.262)),(21*math.cos(a+.262),21*math.sin(a+.262)); [b.rod((p[0],y,p[1]),(q[0],y,q[1]),.3,'steel','DropFence',nc=1) for y in(1.9,3.6)]; b.cyl(p[0],2.1,p[1],.5,3.4,'coral',name='DropFence'); b.beam((p[0],2.2,p[1]),(q[0],2.2,q[1]),.3,3.6,'white','FenceBlock',tr=1,noq=1)
def dropcar(b):
    with b.group('TripCar'),b.at(DX,Y+DROP[0][1],DZ):
        b.box(-.5,.5,.0,.3,-.5,.5,'dark','TripBase',ua=dict(Car=0),nc=1,tr=1)
        for i in range(12):
            with b.at(turn=30*i):
                b.box(-1.76,1.76,2.0,2.7,-6.4,-4.3,'navy','DropSeat',nc=1); b.box(-1.76,1.76,2.7,6.8,-4.9,-4.3,('coral','petal_yellow')[i%2],'DropBack',nc=1); b.oval(0,6.6,-5.0,1.6,.9,.5,'navy','HeadRest'); [b.rod((s*.8,6.3,-5.1),(s*.8,4.0,-6.5),.24,'yellow','ShoulderBar',nc=1) for s in(-1,1)]; b.rod((-.8,4.0,-6.5),(.8,4.0,-6.5),.24,'yellow','ShoulderBar',nc=1); b.box(-.8,.8,2.7,2.86,-6.3,-4.9,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1)
        b.cyl(0,7.2,0,10.4,.8,'whiteboard',name='DropCarTop',nc=1); b.cyl(0,1.6,0,9.6,.8,'whiteboard',name='DropCarTop',nc=1)
# --- the flying swings ----------------------------------------------------------------------------------------------
def flyswing(b):
    """chairs on chains round a painted column; the scripts turn it"""
    with b.group('FlyingSwings'):
        b.cyl(0,.2,0,56,.6,'terrazzo',name='SwingFloor'); b.cyl(0,.52,0,54,.05,'aqua',name='SwingRing',**N); b.cyl(0,.55,0,50,.05,'terrazzo',name='SwingRing',**N); b.spot(-.2,.2,1,1.4,-.2,.2,'CarouselCentre',use='carousel',ua=dict(Period=13,Out=30,Cheer='Wheee! Jump to get off.',Reach=31,What='Flying swings',Do='Fly a round'))
        b.cyl(0,2,0,10,3,'petal_white',name='SwingBase'); [b.box(-1.5,1.5,.9,3.1,-5.1,-4.9,'gold','SwingPanel',nc=1) if False else None]
        with b.group('Turn'):
            b.cyl(0,14,0,4.6,24,'petal_white',name='SwingColumn',nc=1); [b.cyl(0,6+5*i,0,4.8,.5,('coral','gold')[i%2],name='ColumnRing',**N) for i in range(4)]
            for i in range(12):
                with b.at(turn=30*i): b.box(-.9,.9,5,24,-2.5,-2.36,('mirror','aqua')[i%2],'ColumnPanel',**N) if i%2==0 else None; b.slope(-5.1,5.1,-19,23.4,-2,28,.4,('coral','petal_white')[i%2],'SwingRoof',nc=1); b.box(-5.1,5.1,21.4,23.6,-19.3,-18.9,('petal_white','coral')[i%2],'SwingTrim',nc=1); b.ball(0,22.5,-19.5,.8,'neon_amber',name='SwingBulb',nc=1,tag='DreamNight',**(dict(light=[20,.7]) if i%3==0 else {})); b.rod((0,23,-2),(0,22.6,-18.4),.4,'gold','SwingArm',**N)
            b.ball(0,29,0,2.4,'gold',name='SwingTop',nc=1)
            for i in range(16):
                with b.group('Chair'),b.at(turn=22.5*i):
                    A=(0,22.4,-17.6); c=(0,5.2,-23.2); [b.rod((s*.8,A[1],A[2]),(s*.8,c[1]+2.2,c[2]+dz*.3),.12,'steel','SwingChain',**N) for s in(-1,1) for dz in(-1,1)]; b.box(-1.1,1.1,c[1]-.3,c[1],c[2]-.8,c[2]+.8,('coral','teal','petal_yellow','navy')[i%4],'ChairSeat',nc=1); b.box(-1.1,1.1,c[1],c[1]+2,c[2]+.7,c[2]+.95,('coral','teal','petal_yellow','navy')[i%4],'ChairBack',nc=1); [b.box(s*1.1-.08,s*1.1+.08,c[1],c[1]+2.2,c[2]-.7,c[2]+.8,'gold','ChairArm',**N) for s in(-1,1)]; b.rod((-1.1,c[1]+1.1,c[2]-.75),(1.1,c[1]+1.1,c[2]-.75),.16,'gold','ChairBar',**N)
                    with b.at(turn=-90): b.box(-c[2]-.6 if False else c[2]*-1-.6,-c[2]+.6,c[1],c[1]+.16,-.8,.8,'dark','HorseSaddle',seat=1,nc=1,tr=1)
# --- bumper cars ----------------------------------------------------------------------------------------------------------
def bumper(b,paint='paint_red'):
    """a little electric car with a fat rubber ring; it is made for bumping"""
    with b.group('Car'):
        chassis(b,5,6.4,.35,2.2,'Bumper Car',21,3.6)
        for i in range(12):
            a,c=math.radians(30*i),math.radians(30*(i+1)); b.rod((2.4*math.cos(a),1.0,3.1*math.sin(a)),(2.4*math.cos(c),1.0,3.1*math.sin(c)),1.0,'rubber','BumperRing',nc=1)
        b.oval(0,1.5,-.6,4.6,2.6,4.6,paint,'BodyLow'); b.oval(0,1.6,1.4,4.4,2.2,3.2,paint,'BodyLow'); b.box(-1.5,1.5,1.4,2.3,-.4,1.9,'dark','SeatCushion',nc=1); b.slope(-1.5,1.5,1.9,1.7,2.6,4.2,.4,'dark','SeatBack',nc=1); [b.ball(s*1.1,2.3,-2.5,.7,'neon_white',name='HeadLight',nc=1) for s in(-1,1)]; b.quad((-1.1,2.55,-1.2),(1.1,2.55,-1.2),(.9,1.9,-2.6),(-.9,1.9,-2.6),'whiteboard',.08,'BodyStripe',nc=1); b.rod((0,2.2,2.9),(0,10.6,3.4),.16,'steel','PowerPole',nc=1); b.box(-.5,.5,10.6,10.8,3.0,3.8,'steel','PowerShoe',nc=1)
        b.rod((0,2.3,-1.0),(0,3.1,-.55),.16,'steel','Column',nc=1); wheelhand(b,0,3.2,-.5); b.box(-1.1,1.1,2.3,2.5,-.2,1.6,'dark','DriverSeat',seat='drive',nc=1,tr=1); [b.cyl(s*1.7,.6,z,1.2,.5,'dark','x','Wheel_'+k,nc=1,tr=1) for k,s,z in(('FL',-1,-1.8),('FR',1,-1.8),('BL',-1,1.8),('BR',1,1.8))]
def bumperhall(b,w=66,d=46):
    with b.group('BumperCars'):
        b.box(-w/2,w/2,-.4,.12,0,d,'zinc_dark','BumperFloor',hx='#4c5560'); [b.box(*q,.12,1.7,*z,'rubber_red','BumperWall') for q,z in(((-w/2,-6),(0,1)),((6,w/2),(0,1)),((-w/2,w/2),(d-1,d)),((-w/2,-w/2+1),(1,d-1)),((w/2-1,w/2),(1,d-1)))]; [b.box(*q,1.7,1.9,*z,'petal_yellow','WallCap',nc=1) for q,z in(((-w/2,-6),(-.1,1.1)),((6,w/2),(-.1,1.1)),((-w/2,w/2),(d-1.1,d+.1)),((-w/2-.1,-w/2+1.1),(1,d-1)),((w/2-1.1,w/2+.1),(1,d-1)))]
        for x in(-w/2+.6,0 if False else -11,11,w/2-.6):
            for z in(-1.4,d+1.4): b.box(x-.6,x+.6,-.4,14,z-.6,z+.6,'whiteboard','HallPost'); b.box(x-.7,x+.7,-.4,3,z-.7,z+.7,'coral','HallPostFoot',nc=1)
        b.box(-w/2+1,w/2-1,12.0,12.15,1,d-1,'steel','PowerGrid',nc=1,tr=.35,mat='DiamondPlate'); b.box(-w/2-2,w/2+2,14,14.8,-3,d+3,'navy','HallRoof'); [b.box(-w/2-2.2,w/2+2.2,13.6,16.2,*z,'coral','HallEdge',nc=1) for z in((-3.4,-3),(d+3,d+3.4))]; [b.box(*q,13.6,16.2,-3,d+3,'coral','HallEdge',nc=1) for q in((-w/2-2.4,-w/2-2),(w/2+2,w/2+2.4))]; b.sign(0,17.8,-3.4,34,4,'BUMPER CARS',st='navyp',color='#ffb454',d=.5); [b.ball(-w/2+w*i/16,13.4,-3.5,.7,('neon_amber','neon_pink','neon_blue')[i%3],name='HallBulb',nc=1,tag='DreamNight') for i in range(17)]; [b.box(x-3,x+3,13.8,14,z-.3,z+.3,('neon_pink','neon_blue')[k%2],'HallTube',nc=1,light=[30,.8]) for k,(x,z) in enumerate(((-18,12),(18,12),(-18,34),(18,34),(0,23)))]
        for i,(x,z,t,c) in enumerate(((-24,8,200,'paint_red'),(-14,30,120,'paint_blue'),(-2,14,170,'paint_yellow'),(10,34,60,'paint_green'),(22,12,220,'paint_orange'),(24,36,20,'paint_red'),(2,38,-30,'paint_blue'))):
            with b.at(x,.12,z,turn=t): bumper(b,c)
        npc(b,-9,-4,'F','Bruno','Bumper boss',['Bump softly! That was a joke. Bump properly.','Get in, hold W, look innocent.'],'#c8483c'); [b.box(x-.1,x+.1,0,3.2,-6.6,-6.4,'steel','QueuePost',nc=1) for x in(-14,-20,-26)]; [b.rod((x,2.9,-6.5),(x-6,2.9,-6.5),.14,'red','QueueRope',**N) for x in(-14,-20)]
# --- the park ---------------------------------------------------------------------------------------------------------------
def parkgate(b,w=40,h=24):
    """the big gate: two striped towers with pointed roofs, a rainbow and the name"""
    with b.group('WonderGate'):
        for s in(-1,1):
            x=s*w/2; b.cyl(x,h/2-2,0,9,h-4,'petal_white',name='GateTower'); [b.cyl(x,2.6+5*i,0,9.2,1.4,('coral','petal_yellow','aqua','mint')[i%4],name='TowerBand',nc=1) for i in range(4)]; b.cyl(x,h-3.6,0,10.6,.9,'gold',name='TowerRing',nc=1); [b.cyl(x,h-2.6+1.5*i,0,10-1.9*i,1.5,('coral','petal_white')[i%2],name='TowerRoof',nc=1) for i in range(5)]; b.rod((x,h+4.6,0),(x,h+10,0),.2,'gold','FlagPole',nc=1); b.box(x,x+3.6,h+7.8,h+9.8,-.06,.06,('petal_yellow','aqua')[s>0],'Pennant',nc=1,mat='Fabric'); [b.box(x+q*2.4-.8,x+q*2.4+.8,9,12.5,-4.55,-4.3,'neon','TowerWindow',nc=1,hx='#ffdf9a') for q in(-1,1) if False]; b.cyl(x,12,-4.4,2.6,.3,'neon_amber','z','TowerWindow',nc=1,hx='#ffd98f')
        for k,c in enumerate(('red','orange','yellow','green','blue','purple')):
            R=w/2-5.4-1.0*k; m=16; q=[(R*math.cos(math.pi*i/m),9+(R*.62+1.5)*math.sin(math.pi*i/m),0) for i in range(m+1)]; [b.beam(u,v,1.0,1.0,c,'RainbowArch',up=(math.cos(math.pi*(i+.5)/m),math.sin(math.pi*(i+.5)/m),0),nc=1) for i,(u,v) in enumerate(zip(q,q[1:]))]
        for f in('F','B'):
            with b.at(0,0,0,f): b.sign(0,h+1.4,-.9,30,4.6,'WONDER PARK',st='navyp',color='#ffd75e',d=.5); [b.ball(-14+2*i,h+4.2,-1.1,.6,('neon_amber','neon_pink','neon_blue')[i%3],name='GateBulb',nc=1,tag='DreamNight',**(dict(light=[16,.6]) if i%5==2 else {})) for i in range(15)]
        [b.box(s*15.4-.3,s*15.4+.3,h-3,h+1,-.3,.3,'gold','SignHolder',nc=1) for s in(-1,1)]; [b.box(s*7.2-.9,s*7.2+.9,0,4.2,-3,3,'aqua','TurnGate') for s in(-1,1)]; [b.cyl(s*7.2,4.7,0,1,1,'gold',name='TurnGateTop',nc=1) for s in(-1,1)]
def balloons(b):
    """a seller with a big bunch of balloons"""
    r=random.Random(5)
    with b.group('BalloonCart'):
        b.box(-1.6,1.6,.9,3.2,-1,1,'aqua','CartBox'); [b.cyl(s*1.7,.9,0,1.8,.24,'whiteboard','x','CartWheel',nc=1) for s in(-1,1)]
        for i in range(14): x,y,z=r.uniform(-2.6,2.6),r.uniform(8.6,12.6),r.uniform(-2.2,2.2); b.oval(x,y,z,1.5,1.9,1.5,('coral','petal_yellow','aqua','mint','petal_pink','purple')[i%6],'Balloon',**(dict(use='take',ua=dict(Item='Balloon',Reach=14)) if i%5==0 else {})); b.rod((x,y-.9,z),(0,3.2,0),.05,'whiteboard','BalloonRope',**N)
def funstage(b):
    with b.group('FunStage'):
        b.box(-18,18,-.4,2.6,2,20,'walnut_floor','StageFloor'); b.box(-18.2,18.2,2.3,2.7,1.8,2,'neon_pink','StageEdge',nc=1); [b.box(s*17-.8,s*17+.8,2.6,18,q-.8,q+.8,'dark','StagePost') for s in(-1,1) for q in(3,19)]; [b.box(-17,17,17+1.2*j,17.4+1.2*j,q-.2,q+.2,'zinc_dark','StageTruss',nc=1) for q in(3,19) for j in(0,1)]; b.slope(-19,19,1,18.6,21,20.6,.5,'navy','StageRoof'); b.box(-16,16,2.6,17,19.4,19.8,'dark','StageBack'); P(b,0,19.3,'F',tv,20,'dark','dark') if False else b.box(-10,10,6,16,19.2,19.36,'neon_blue','StageScreen',nc=1,hx='#6fb7ff',tag='DreamPulse'); b.sign(0,16.2,1.6,24,2.4,'FUN  STAGE',st='navyp',color='#ff9ad0',d=.4)
        P(b,0,15,'F',dj,8,y=2.6); [P(b,s*13,6,'F',speaker,y=2.6) for s in(-1,1)]; [b.cyl(-12+6*i,16.4,3.4,1.1,1.6,'dark',name='StageLamp',nc=1) for i in range(5)]; [b.cyl(-12+6*i,15.55,3.4,.9,.1,('neon_pink','neon_blue','neon_amber','neon_purple','neon_green')[i],name='StageLampGlow',nc=1,light=[24,1]) for i in range(5)]
        with b.at(-16,-.4,2): b.box(-2,2,0,1.0,-2.4,0,'walnut_floor','StageStep'); b.box(-2,2,0,2.0,-1.2,0,'walnut_floor','StageStep')
        P(b,0,-11,'F',dancefloor,24,16)
def speaker(b): b.box(-1.8,1.8,0,7,-1.4,1.4,'dark','Speaker'); [b.cyl(0,y,-1.42,d,.08,'grey','z','SpeakerCone',nc=1) for y,d in((1.8,2.8),(4.4,2.2),(6.1,1.1))]
def park(b):
    b.start=(-340,1560); T=Town(b,'WonderPark',PAD,seed=71,pave='paving',walk=8); r=T.r; G=-.1
    T.street('z',-340,30,1500,1536); T.yard(-444,-236,1534,1598); T.square(-392,-288,1598,1640,'paving','Plaza'); T.square(-360,-320,1640,1700,'cobble','Plaza'); T.square(-392,-288,1700,1786,'paving','Plaza'); T.square(-288,-60,1722,1752,'cobble','Plaza'); T.square(-364,-316,1786,1826,'cobble','Plaza'); T.square(-316,-150,1836,1850,'paving','Plaza'); T.square(-134,-74,1692,1722,'paving','Plaza'); T.square(-150,-60,1846,1890,'rubber_green','Plaza')
    T.lawn(-640,-40,1500,1920); T.keep+=[(-452,-230,1528,1604)]
    T.build(trees=48,lamps=48,signals=False,zebras=False)
    with b.group('ParkingLines'):
        for i in range(16):
            for z,f in((1536,'B'),(1596,'F')):
                x=-436+12.8*i
                if f=='B' and -362<x<-318: continue
                P(b,x,z,f,car_space,11,18,y=-.58)
    with b.group('Cars'):
        for i,(x,z,f,k,p) in enumerate(((-423.2,1587,'B','suv','paint_blue'),(-384.8,1587,'B','hatch','paint_yellow'),(-295.2,1587,'B','saloon','paint_white'),(-269.6,1545,'F','pickup','paint_red'))):
            with b.at(x,-.6,z,f): car(b,k,p,'cream')
    P(b,-340,1616,'F',parkgate,y=G); coastertrack(b); coasterstation(b); droptower(b); P(b,-244,1802,'F',flyswing,y=G); P(b,-160,1762,'F',bumperhall,y=G)
    P(b,-262,1686,'F',carousel,y=G); P(b,-204,1662,'B',fairtrain,38,20,y=G); P(b,-104,1674,'B',ferris,44,50,14,y=G)
    with b.group('TrainStop'),b.at(-204,G,1662,'B'): b.box(-22,22,0,.6,-27.2,-23.4,'stone','StationPlatform'); [b.box(x-.25,x+.25,.6,8.4,-26.8,-26.3,'aqua','StationPost',nc=1) for x in(-18,0,18)]; b.box(-23,23,8.4,8.8,-28,-22.6,'aqua','StationRoof',nc=1); b.sign(0,7.4,-27.2,14,1.3,'PARK TRAIN',st='petal_white',color='#2f8f9a',d=.1); b.box(5,6.6,3,4.4,-26.9,-26.5,'neon_green','RideButton',nc=1,use='ride',text='RIDE',tc='#1d3b24')
    P(b,-122,1868,'F',lambda k:k.group('LittleLand') and None) if False else None
    with b.group('LittleLand'): P(b,-136,1862,'F',trampoline,13,y=G); P(b,-136,1880,'F',trampoline,13,y=G); P(b,-112,1864,'F',slide,6,'coral',y=G); P(b,-90,1866,'F',climb,y=G); P(b,-72,1880,'F',sandpit,y=G); P(b,-114,1884,'F',props_round,y=G); P(b,-92,1884,'F',seesaw,y=G); b.sign(-105,7,1846.6,26,2.6,'LITTLE LAND',st='aqua',color='#ffffff',d=.3); [b.box(x-.3,x+.3,0,8.2,1846.6,1847.2,'coral','SignPost') for x in(-117,-93)]
    P(b,-226,1864,'F',funstage,y=G)
    with b.group('CentreSquare'): P(b,-340,1742,'F',fountain,22,7,y=G); [P(b,-340+q*34,1716+44*k,'F',flowerbed,9,4,y=G) for q in(-1,1) for k in(0,1)]; [P(b,-340+q*17,1742,'R' if q<0 else 'L',parkbench,y=G) for q in(-1,1)]; P(b,-340,1759,'F',parkbench,y=G)
    with b.group('Carts'):
        for x,z,f,c,items,what,text in((-366,1662,'R','red','Popcorn|Candy|Lemonade','Park food','POPCORN'),(-366,1684,'R','teal','Slush|Donut|Hot dog','Park food','SNACKS'),(-276,1757,'F','yellow','Strawberry cone|Chocolate cone|Vanilla cone','Ice cream','ICE CREAM'),(-300,1830,'F','pink','Candy|Slush|Popcorn','Park food','SWEETS'),(-128,1757 if False else 1716,'F','blue','Fries|Hot dog|Water','Park food','FRIES')): P(b,x,z,f,cart,c,items,what,text,y=G)
        P(b,-314,1648,'L',balloons,y=G); P(b,-298,1712,'L',balloons,y=G)
    npc(b,-310.6,1646.6,'L','Pia','Balloon seller',['One balloon for you! Do not fly away.','The red ones are the bravest.'],'#3aa8b0',y=G); npc(b,-330,1628,'F','Ringo','Park host',['Welcome to Wonder Park! Everything is free today.','First the Comet, then the ice cream. Never the other way round!'],'#e8694a','#2c3e5c','cheer',y=G); npc(b,-110,1686,'B','Wendy','Wheel helper',['Press the green button to ride.','At the top you can wave to the whole world.'],'#f4c542','#2c3e5c',y=G); npc(b,-352,1766,'R','Tariq','Visitor',['I rode the Comet five times. My hair is still up there.'],'#5a9fd4',y=G); npc(b,-282,1738,'L','Ella','Visitor',['The swings! The swings!'],'#ee9ab4','#3f7fc4','cheer',y=G); npc(b,-229,1846,'F','DJ Sky','Music maker',['Step on the lights and dance!'],'#8465b5',y=G) if False else None
    with b.group('ParkLights'):
        L=[(x,z) for z in(1652,1692) for x in(-358,-322)]+[(x,z) for x in(-384,-296) for z in(1706,1780)]+[(x,z) for x in(-262,-210,-158,-106) for z in(1724,1750)]+[(-360,1820),(-320,1820),(-280,1843),(-190,1843)]
        for i,(x,z) in enumerate(L): b.cyl(x,6.4,z,.5,13,'navy',name='LightPost'); b.box(x-.7,x+.7,-.1,.9,z-.7,z+.7,'stone','LightFoot',nc=1); b.cyl(x,13,z,2.2,.5,'coral',name='LampTop',nc=1); b.ball(x,12.3,z,1.4,'neon',name='LampGlow',nc=1,tag='DreamNight',light=[34,.9])
        for z in(1652,1692): bulbs_(b,(-358,12,z),(-322,12,z),8,2)
        for x in(-358,-322): bulbs_(b,(x,12,1652),(x,12,1692),9,2.4)
        for x in(-262,-210,-158,-106): bulbs_(b,(x,12,1724),(x,12,1750),6,1.8)
        for x,u in((-262,-210),(-210,-158),(-158,-106)): [bulbs_(b,(x,12,z),(u,12,z),11,2.6) for z in(1724,1750)]
    with b.group('ParkThings'):
        for x,z,f in((-384,1650,'R'),(-296,1626,'L'),(-384,1626,'R'),(-250,1728,'B'),(-186,1746,'F'),(-140,1728,'B'),(-80,1746,'F'),(-314,1790,'L'),(-270,1852,'F')): P(b,x,z,f,parkbench,y=G)
        for x,z in((-380,1654),(-256,1728),(-134,1728),(-318,1794)): P(b,x,z,'F',bin,y=G)
        P(b,-310,1700,'F',signpost,(('Comet',270),('Big Wheel',90),('Sky Drop',180),('Bumper cars',120),('Little Land',140)),y=G); [P(b,x,z,'F',flagpole_,c,y=G) for x,z,c in((-388,1602,'coral'),(-292,1602,'aqua'),(-388,1636,'petal_yellow'),(-292,1636,'mint'))]
        [P(b,x,z,'F',flowerbed,w,4,y=-.3) for x,z,w in((-402,1612,9),(-278,1612,9),(-402,1630,9),(-278,1630,9))]; P(b,-420,1606,'F',busstop,'WONDER PARK',y=-.3)
    path(T,[(-318,1650),(-306,1668)],8,'paving') if False else None
    busy=[(-452,-230,1500,1604),(-396,-284,1594,1790),(-288,-56,1716,1756),(-372,-312,1780,1884),(-318,-146,1830,1892),(-154,-56,1840,1896),(-282,-206,1764,1836),(-200,-120,1754,1814),(-122,-54,1754,1804),(-324,-284,1640,1700),(-282,-242,1664,1706),(-252,-156,1634,1696),(-160,-50,1650,1724),(-626,-386,1622,1896),(-330,-284,1784,1838),(-280,-200,1888,1916)]
    for i in range(150):
        x,z=r.uniform(-634,-46),r.uniform(1506,1914)
        if any(q[0]-3<x<q[1]+3 and q[2]-3<z<q[3]+3 for q in busy): continue
        T.plant(('Oak1','Oak2','Birch1','Bush1','Flowers1','Oak3','Flowers2','Bush2')[i%8],x,z)
    TR=trip.Trip(COMET,loop=True); way=[TR.at(TR.length*i/300) for i in range(300)]
    for i in range(120):                                                 # bushes and small trees under the coaster, away from its way
        x,z=r.uniform(-624,-428),r.uniform(1626,1892)
        if any((q[0]-x)**2+(q[2]-z)**2<(196 if q[1]<30 else 40) for q in way): continue
        T.plant(('Bush1','Flowers1','Bush2','Flowers3','Birch1','Fern1')[i%6],x,z)
    T.places=[('Comet','COMET',-384,1762,(-416,-390,1712,1782),'#f0805a'),('Big Wheel','WHEEL',-104,1690,(-150,-58,1666,1684),'#8fb7e8'),('Sky Drop','SKY DROP',-340,1822,(-362,-318,1830,1874),'#8a8fd8'),('Flying Swings','SWINGS',-244,1768,(-272,-216,1774,1830),'#7fcfc8'),('Bumper Cars','BUMPER',-160,1754,(-193,-127,1762,1808),'#e87a6a'),('Fun Stage','STAGE',-226,1844,(-246,-206,1866,1886),'#e0a0d0'),('Little Land','KIDS',-105,1842,(-148,-62,1848,1890),'#a5d8a0')]
    T.save()
def props_round(b): S_roundabout(b)
from props import roundabout as S_roundabout
# --- the buildings ----------------------------------------------------------------------------------------------------------
def neonrow(b,x0,x1,y,z,cs=('neon_pink','neon_amber','neon_teal')): [b.box(x0,x1,y+.5*i,y+.2+.5*i,z-.08,z,c,'NeonLine',**N) for i,c in enumerate(cs)]
def prizewheel(b,R=4.2):
    """the lucky wheel: twelve coloured fields, pegs, a pointer; free to spin"""
    C=('coral','petal_yellow','aqua','purple','mint','orange'); ic=('TEDDY','CANDY','STAR','CAP','BALL','CAKE','BALLOON','TOY CAR','COMIC','DONUT','SCARF','SURPRISE')
    with b.group('PrizeWheel'):
        b.box(-3,3,0,.8,-1.6,.4,'charwood','WheelFoot'); b.box(-.7,.7,.8,R+2.6,-.3,.3,'charwood','WheelPost'); y=R+2.4
        with b.group('Wheel'):
            b.cyl(0,y,-.9,2*R,.5,'walnut','z','Wheel',nc=1); n=12
            for i in range(n):
                a=2*math.pi*(i+.5)/n; u,v=math.radians(360*i/n),math.radians(360*(i+1)/n); p=lambda t,q:(q*math.cos(t),y+q*math.sin(t),-1.17); b.tri(p(0,0),p(u,R-.25),p(v,R-.25),C[i%6],.04,'WheelField',nc=1); b.ball((R-.12)*math.cos(u),y+(R-.12)*math.sin(u),-1.3,.3,'gold',name='WheelPeg',**N)
                b.add([R*.62*math.cos(a),y+R*.62*math.sin(a),-1.21],[1.7,.5,.03],'whiteboard',R=turn3(0,0,math.degrees(a)),name='WheelLabel',text=ic[i],tc='#3a2a4a',ua=dict(Field=i+1),**N)
            b.cyl(0,y,-1.3,1.2,.4,'gold','z','WheelHub',nc=1)
        b.quad((-.45,y+R+.7,-1.45),(.45,y+R+.7,-1.45),(.05,y+R-.7,-1.45),(-.05,y+R-.7,-1.45),'red',.14,'WheelPointer',nc=1); b.box(-1.0,1.0,1.2,2.4,-2.0,-1.6,'neon_amber','PrizeWheelSpot',nc=1,use='prizewheel',ua=dict(What='Lucky wheel',Do='Spin (free)',Reach=11),text='SPIN',tc='#5a2a10')
        [b.ball((R+.5)*math.cos(2*math.pi*i/16),y+(R+.5)*math.sin(2*math.pi*i/16),-.7,.4,('neon_amber','neon_pink')[i%2],name='WheelBulb',nc=1,tag='DreamNight') for i in range(16)]; b.cyl(0,y,-.55,2*R+1.6,.3,'charwood','z','WheelRing',nc=1); b.box(-R-.6,R+.6,.8,y+2,-1.0,.3,'white','WheelGuard',tr=1,noq=1)
def wp_arcade(b):
    """Night Owl Arcade: dark wood, warm amber lamps, neon, a patterned carpet, ten game machines, three claw machines, a lucky wheel and a prize counter"""
    b.start=(0,-8); w,d=52,38; W=dict(sto='charwood',sti='charwood',fr='black')
    with b.group('NightOwlArcade'):
        b.shell(-w/2,w/2,0,d,[(-16,12,10.4,'win',dict(sill=1,div=3)),(0,9,10.4,'glass'),(16,12,10.4,'win',dict(sill=1,div=3))],[(18,4.4,9.2,'door',dict(st='charwood'))],[],[],**W); b.room('Arcade',-w/2+.4,w/2-.4,.4,d-.4,'carpet_navy'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14,st='charwood'); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'charwood','concrete',2,'neon_amber'); r=random.Random(8)
        [b.add([r.uniform(-w/2+2,w/2-2),.02,r.uniform(2,d-2)],[r.uniform(.8,2),.04,r.uniform(.3,.9)],('coral','mustard','teal','purple')[i%4],R=turn3(0,r.uniform(0,180),0),name='CarpetSpot',**N) for i in range(40)]
        [P(b,-w/2+.7,6+4.6*i,'R',arcade,1+i%3) for i in range(6)]; [P(b,w/2-.7,6+4.6*i,'L',arcade,1+(i+1)%3) for i in range(4)]; [P(b,x,d-.7,'F',claw,c) for x,c in((-20,'coral'),(-15,'purple'),(-10,'teal'))]; P(b,2,d-1.4,'F',prizewheel)
        with b.group('PrizeCounter'),b.at(17,0,29,'F') if False else b.at(13,0,d-8): b.box(-6.5,6.5,0,3.6,-1.2,1.2,'walnut','ShopCounter'); b.box(-6.7,6.7,3.6,3.9,-1.4,1.4,'marble_dark','CounterTop'); b.box(-6.5,6.5,.3,.7,-1.28,-1.2,'neon_amber','CounterGlow',nc=1,light=[14,.6]); [b.box(-6,6,4.6+2.3*i,4.8+2.3*i,5.6,7.4,'walnut','PrizeShelf',nc=1) for i in range(3)]; [b.oval(-5+1.7*(j%7),5.6+2.3*(j//7),6.4,1.2,1.4,1.1,('coral','petal_yellow','aqua','mint','petal_pink','purple')[j%6],'PrizeToy',**(dict(use='take',ua=dict(Item=('Teddy bear','Toy car','Toy star')[j//7%3],Reach=13)) if j%7==3 else {})) for j in range(21)]; b.sign(0,11.8,7.3,11,1.5,'PRIZES',st='charwood',color='#ffb454',d=.08); npc(b,-2,3,'F','Neo','Arcade host',['The highest score of the week gets the biggest smile.','The claw is moody today. Be nice to it.','Spin the lucky wheel, it costs nothing.'],'#8465b5')
        P(b,-3,16,'F',pooltable); P(b,8,13,'F',lambda q:airhockey(q)); neonrow(b,-24,24,11.2,d-.44); [b.box(s*(w/2-.44),s*(w/2-.52),10.8+.5*i,11.0+.5*i,3,d-3,c,'NeonLine',**N) if s>0 else b.box(-w/2+.44,-w/2+.52,10.8+.5*i,11.0+.5*i,3,d-3,c,'NeonLine',**N) for s in(-1,1) for i,c in enumerate(('neon_pink','neon_amber','neon_teal'))]
        for x in(-15,-3,9,20):
            for z in(9,20,31): b.cyl(x,12,z,.09,4,'dark',name='LampCord',**N); b.cyl(x,9.9,z,2.4,1.2,'bronze',name='AmberShade',nc=1); b.cyl(x,9.35,z,1.8,.2,'neon',name='AmberLamp',nc=1,hx='#ffb454',light=[18,.75])
        P(b,-20,2.4,'B',vending); P(b,20,3,'B',booth,'cognac',5) if False else None
        with b.group('OwlSign'): b.sign(4,17.6,-.6,30,3.4,'NIGHT OWL ARCADE',st='charwood',color='#ffb454',d=.4); b.oval(-15.5,17.8,-.8,3.6,4.4,1,'walnut','Owl'); [b.cyl(-15.5+s*.8,18.7,-1.3,1.3,.2,'neon_amber','z','OwlEye',nc=1) for s in(-1,1)]; [b.cyl(-15.5+s*.8,18.7,-1.42,.5,.1,'dark','z','OwlEye',**N) for s in(-1,1)]; b.tri((-15.8,18.1,-1.35),(-15.2,18.1,-1.35),(-15.5,17.5,-1.35),'orange',.1,'OwlBeak',nc=1); [b.box(x-.3,x+.3,14,16.4,-.7,-.3,'dark','SignPost',nc=1) for x in(-8,4,16)]
def airhockey(b):
    b.box(-2.6,2.6,1.6,2.7,-4.4,4.4,'navyp','HockeyTable'); b.box(-2.3,2.3,2.7,2.74,-4.1,4.1,'whiteboard','HockeyTop',nc=1); [b.box(*q,2.7,3.05,*z,'neon_pink','HockeyRim',nc=1) for q,z in(((-2.6,-2.4),(-4.4,4.4)),((2.4,2.6),(-4.4,4.4)),((-2.4,2.4),(-4.4,-4.2)),((-2.4,2.4),(4.2,4.4)))]; [b.box(s*2-.3,s*2+.3,0,1.6,z-.3,z+.3,'dark','HockeyLeg',nc=1) for s in(-1,1) for z in(-3.6,3.6)]; b.box(-2.3,2.3,2.74,2.76,-.08,.08,'red','HockeyLine',**N); b.cyl(0,2.76,0,1.4,.02,'coral',name='HockeyLine',**N); [b.cyl(0,2.95,z,.7,.3,c,name='HockeyHandle',**N) for z,c in((-3,'red'),(3,'blue'))]; b.cyl(.9,2.8,.8,.5,.1,'dark',name='HockeyPuck',**N)
def wp_food(b):
    """the food hall: three counters, long tables, bunting"""
    b.start=(0,-8); w,d=60,40; W=dict(sto='petal_white',sti='wall_warm',fr='aqua')
    with b.group('FoodHall'):
        b.shell(-w/2,w/2,0,d,[(-20,14,10.6,'win',dict(sill=1.4,div=3)),(0,12,10.8,'slide'),(20,14,10.6,'win',dict(sill=1.4,div=3))],[],[(12,10,10.4,'win',dict(sill=2,div=2)),(27,8,10.4,'win',dict(sill=2,div=2))],[(12,10,10.4,'win',dict(sill=2,div=2)),(27,8,10.4,'win',dict(sill=2,div=2))],**W); b.room('Food hall',-w/2+.4,w/2-.4,.4,d-.4,'ctile_check'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'petal_white','concrete',1.8,'coral')
        for x,c,items,cakes,name,who in((-19.4,'coral','Burger|Fries|Hot dog|Lemonade','Donut|Muffin|Cookie','GRILL',('Gus','Grill cook',['Burgers fly here too. Into your hands!','More sauce? Always more sauce.'],'#cf4a3d')),(0,'aqua','Pizza|Pasta|Salad bowl|Water','Cake|Cupcake|Croissant','PIZZA',('Nina','Pizza cook',['Hot out of the oven. Careful, it bites back.'],'#3aa8b0')),(19.4,'mustard','Mango shake|Strawberry shake|Orange juice|Iced tea','Donut|Cookie|Cupcake','SHAKES',('Yaz','Shake mixer',['Before the drop tower: no shake. After: two.'],'#d9a441'))): P(b,x,d-.7,'F',cafecounter,17,items,cakes,c,'whiteboard',name,None,who)
        for x in(-20,-7,7,20):
            for z in(8,18): P(b,x,z,'F',ctable,4,('coral','aqua','mustard','sage')[(int(x)+int(z))%4],'oakw',3.4,'whiteboard',1)
        [b.downlight(x,z) for x in(-20,0,20) for z in(6,16,26)]; [bunt(b,(-w/2+1,12.6,z),(w/2-1,12.6,z)) for z in(10,20)]; b.sign(0,12.6,-.12,30,2.2,'FOOD HALL',st='coral',color='#ffffff',d=.2); [b.slope(-w/2+4*i,-w/2+4*i+4,-5,10.6,0,12.2,.14,('coral','petal_white')[i%2],'Awning',nc=1,mat='Fabric') for i in range(15)]
def bunt(b,p,q,n=16):
    C=('coral','petal_yellow','aqua','mint','petal_pink'); L=[tuple(u+(v-u)*i/n if k!=1 else u+(v-u)*i/n-1.2*4*(i/n)*(1-i/n) for k,(u,v) in enumerate(zip(p,q))) for i in range(n+1)]
    [b.rod(u,v,.06,'whiteboard','BuntRope',**N) for u,v in zip(L[::2],L[2::2])]; [b.tri((u[0]-.7,u[1],u[2]),(u[0]+.7,u[1],u[2]),(u[0],u[1]-1.5,u[2]),C[i%5],.05,'Bunting',**N) for i,u in enumerate(L[1:-1])]
def wp_shop(b):
    b.start=(0,-8); w,d=38,24
    with b.group('ToyParade'):
        b.shell(-w/2,w/2,0,d,[(-11,11,10,'win',dict(sill=1.2,div=3)),(0,7,9.8,'glass'),(11,11,10,'win',dict(sill=1.2,div=3))],[(12,4.4,9.2,'door',dict(st='purple'))],[],[],sto='petal_pink',sti='wall',fr='purple'); b.room('Toy shop',-w/2+.4,w/2-.4,.4,d-.4,'walnut_floor'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'petal_pink','concrete',1.8,'purple')
        [P(b,x,11,'L',gondola,10,k,item=it) for x,k,it in((-7,1,'Toy car'),(7,3,'Teddy bear'))]; P(b,-w/2+.6,9,'R',rack,8,2); P(b,-w/2+.6,18,'R',rack,8,4); P(b,-13,d-.6,'F',lambda q:hats(q)); P(b,-3,d-3.4,'F',lambda q:(q.box(-5,5,0,3.4,-1.2,1.2,'purple','ShopCounter'),q.box(-5.2,5.2,3.4,3.7,-1.4,1.4,'marble','CounterTop'))); P(b,-3,d-3.2,'F',till,'Teddy bear|Toy star|Cap|T-shirt|Balloon|Candy','Toy Parade',y=3.7); npc(b,-4,d-1.4,'F','Lulu','Toy seller',['The big bear in the corner is called Humphrey. He is not for sale.','Everything squeaks. I am sorry.'],'#a05fb5'); P(b,15.4,d-3,'L',bigbear); [b.downlight(x,z) for x in(-12,0,12) for z in(6,17)]
        b.sign(0,12.6,-.12,24,2.2,'TOY PARADE',st='purple',color='#ffe07a',d=.2); [b.slope(-w/2+3.8*i,-w/2+3.8*i+3.8,-4,10.4,0,12,.14,('purple','petal_white')[i%2],'Awning',nc=1,mat='Fabric') for i in range(10)]
def hats(b): b.box(-4,4,0,8.6,-.2,0,'purple','HatWall',nc=1); [(b.oval(-3+1.5*(i%5),2.2+2*(i//5),-.75,1.2,.8,1.1,('coral','teal','navy','petal_yellow','mint')[i%5],'CapTop'),b.box(-3.5+1.5*(i%5),-2.5+1.5*(i%5),2.0+2*(i//5),2.1+2*(i//5),-1.7,-.9,('coral','teal','navy','petal_yellow','mint')[i%5],'CapBrim',nc=1,**(dict(use='take',ua=dict(Item='Cap')) if i==7 else {}))) for i in range(15)]
def bigbear(b):
    """a teddy as big as a person"""
    f='fur_brown'
    with b.group('BigBear'): b.oval(0,3,0,4.6,5.4,3.8,f,'BearBody',nc=0); b.oval(0,2.8,-1.2,3.2,3.8,2.2,'fur_sand','BearTummy'); b.oval(0,7,0,3.8,3.5,3.4,f,'BearHead'); b.oval(0,6.5,-1.5,1.7,1.3,1.2,'fur_sand','BearNose'); b.ball(0,6.9,-2.1,.5,'dark',name='BearNose',**N); [b.ball(s*.8,7.5,-1.5,.4,'dark',name='BearEye',**N) for s in(-1,1)]; [b.oval(s*1.5,8.5,0,1.2,1.2,.8,f,'BearEar') for s in(-1,1)]; [b.oval(s*2.4,3.8,-.9,1.4,3,1.5,f,'BearArm') for s in(-1,1)]; [b.oval(s*1.5,.9,-2,1.7,1.7,3.2,f,'BearLeg') for s in(-1,1)]; [b.cyl(s*1.5,.9,-3.55,1.1,.1,'fur_sand','z','BearFoot',**N) for s in(-1,1)]; b.quad((-1,5.3,-1.75),(1,5.3,-1.75),(1,4.7,-1.95),(-1,4.7,-1.95),'red',.14,'BearBow',nc=1)
WP=Region('WonderPark','Wonder Park',PAD[:4],Y,'#f3a6c0','#b9dc9a',[('park','Wonder Park',0,0,'F',Y),('wp_shop','Toy Parade',-318,1670,'L',Y),('wp_arcade','Night Owl Arcade',-314,1808,'L',Y),('wp_food','Food Hall',-90,1756,'F',Y)],{'Toy Parade':'TOYS','Night Owl Arcade':'ARCADE','Food Hall':'FOOD'},{'Toy Parade':'#e6a0c0','Night Owl Arcade':'#c08a52','Food Hall':'#f0a070'})
REGIONS=[WP]
