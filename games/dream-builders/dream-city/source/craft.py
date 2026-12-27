"""Boats, the passenger plane, the sightseeing helicopter, the island boat, dolphins and gulls: real shapes instead of boxes.
Water level or ground is y 0, the front looks along -Z. The names the scripts need: Chassis, DriverSeat, Seat, SteeringWheel, HeadLight, TripCar, TripBase, TripSeat, EngineFan, RotorHub, Blade, TailRotor."""
from common import *
from kit import STY,turn3,tint,unit,sub,cross,cols
from furniture import cushion,roll
from vehicles import carseat,wheelhand
N=dict(nc=1,noq=1)
def mix(p,q,t): return [a+(c-a)*t for a,c in zip(p,q)]
def hull(b,T,c,c2=None,bottom=None,rim='whiteboard',t=.16,rw=.36,rh=.2,at=.66,sh=.42,keel=True):
    """a boat's hull. T from bow to stern: (z, half width at the rim, height of the rim, half width at the water line, its height, height of the keel)"""
    for s in(-1,1):
        R=[(s*w,y,z) for z,w,y,cw,cy,ky in T]; C=[(s*cw,cy,z) for z,w,y,cw,cy,ky in T]; K=[(0,ky,z) for z,w,y,cw,cy,ky in T]
        b.skin(C,R,c,t,'Hull'); b.skin(K,C,bottom or c,t,'HullBottom') if keel else None
        [b.beam(p,q,rw,rh,rim,'Rim',nc=1) for p,q in zip(R,R[1:])]; [b.beam(p,q,.2,.16,bottom or 'dark','Chine',**N) for p,q in zip(C[1:],C[2:])]
        if c2: L=[[v+(s*.04 if k==0 else 0) for k,v in enumerate(mix(p,q,at))] for p,q in zip(C,R)]; [b.beam(p,q,.12,sh,c2,'Stripe',nc=1) for p,q in zip(L,L[1:])]
    z,w,y,cw,cy,ky=T[-1]; b.quad((-w,y,z),(w,y,z),(cw,cy,z),(-cw,cy,z),c,t,'Stern'); b.tri((-cw,cy,z),(cw,cy,z),(0,ky,z),bottom or c,t,'Stern')
def inside(b,T,y,st='deck',wall='whiteboard',name='BoatDeck',t=.12):
    """the floor at height y and the inner walls, a little smaller than the hull so nothing pokes out"""
    W=[(z,cw+(w-cw)*(y-cy)/(ry-cy)-.2,w-.3,ry-.06) for z,w,ry,cw,cy,ky in T]
    for (z0,a,_,_),(z1,c,_,_) in zip(W,W[1:]): b.deck(z0,y,a,z1,y,c,st,t,name,nc=1)
    for s in(-1,1): b.skin([(s*a,y,z) for z,a,q,r in W],[(s*q,r,z) for z,a,q,r in W],wall,.1,'InnerSide')
def rails(b,P,h=1.0,st='steel',d=.1):
    """a steel rail on posts that follows the points"""
    T=[(x,y+h,z) for x,y,z in P]; [b.rod(p,q,d,st,'BowPost',**N) for p,q in zip(P,T)]; [b.rod(p,q,d,st,'BowRail',**N) for p,q in zip(T,T[1:])]
def motor(b,x,z,c2):
    b.oval(x,2.55,z+.35,1.25,1.5,1.95,'dark','Motor'); b.box(x-.63,x+.63,2.3,2.48,z-.35,z+1.05,c2,'MotorStripe',nc=1); b.box(x-.28,x+.28,-.9,2.2,z+.0,z+.7,'dark','Motor',nc=1); b.box(x-.45,x+.45,-.2,-.1,z-.1,z+1.1,'dark','MotorFin',**N); b.cyl(x,-.75,z+.5,.42,1.2,'dark','z','Motor',nc=1); b.box(x-.4,x+.4,1.4,1.9,z-.45,z+.1,'steel','MotorArm',nc=1)
    for i in range(3): a=i*2.094; b.add([x+.32*math.cos(a),-.75+.32*math.sin(a),z+1.12],[.62,.3,.05],'steel',R=turn3(25,0,math.degrees(a)),name='Propeller',**N)
def boat(b,kind='speed',c='paint_white',c2='coral',seats='leather',title=None,top=95):
    """a boat you can drive. origin: middle, water level is y=0, bow looks along -Z"""
    W,L=(8,22) if kind=='speed' else ((3.6,10) if kind=='jet' else (10,26)); h,l=W/2,L/2
    with b.group('Boat'):
        b.box(-h+.3,h-.3,-1.2,1.5 if kind!='jet' else 1,-l+1,l-.5,'dark','Chassis',tr=1,tag='DreamCar',ua=dict(Title=title or {'speed':'Speed Boat','jet':'Wave Rider','fish':'Fishing Boat'}[kind],TopSpeed=top,Wheelbase=8 if kind=='jet' else 14,Boat=True,Low=1.2))
        if kind=='jet':
            T=[(-5,.06,1.42,.05,.85,.6),(-3.7,1.0,1.28,.55,.12,-.35),(-1.7,1.58,1.08,1.08,-.22,-.72),(.6,1.78,1.0,1.32,-.28,-.78),(4.4,1.62,.95,1.3,-.22,-.68)]; hull(b,T,c,c2,'dark',c2,.12,.26,.2,.55,.26)
            for (z0,w0,y0,*_),(z1,w1,y1,*_) in zip(T,T[1:]): b.deck(z0,y0,w0,z1,y1,w1,c,.12,'JetDeck',nc=1)
            b.oval(0,1.5,-2.5,2.1,1.5,3.2,c2,'Nose'); b.quad((-.8,1.9,-3.3),(.8,1.9,-3.3),(.62,2.75,-2.0),(-.62,2.75,-2.0),'carglass',.08,'WindScreen'); b.box(-.62,.62,1.0,1.62,-1.5,l-1.2,c2,'SaddleFoot',nc=1); b.cyl(0,1.62,1.0,1.16,4.6,'dark','z','Saddle',nc=1); b.oval(0,1.95,2.9,1.2,.7,1.5,'dark','Saddle'); [b.box(-.6,.6,2.1,2.2,z-.03,z+.03,c2,'SaddleSeam',**N) for z in(-.4,1.1)]
            b.box(-.7,.7,1.9,2.1,-1,1,'dark','DriverSeat',seat='drive',nc=1,tr=1); b.box(-.7,.7,1.9,2.1,1.2,3,'dark','Seat',seat=1,nc=1,tr=1); b.cyl(0,3.12,-1.8,.13,1.5,'steel','x','SteeringWheel',nc=1); [b.rod((s*.7,3.12,-1.8),(s*1.2,3.05,-1.5),.2,'dark','Grip',nc=1) for s in(-1,1)]; b.rod((0,2.1,-2.3),(0,3.1,-1.85),.3,'dark','Column',nc=1); b.box(-.4,.4,2.95,3.1,-2.35,-1.95,'dark','JetDial',nc=1); b.box(-.3,.3,3.1,3.12,-2.3,-2.0,'neon_blue','JetDial',**N)
            for s in(-1,1): b.box(s*1.2-.32,s*1.2+.32,1.0,1.1,-1.5,3.6,'rubber','FootMat',nc=1); b.rod((s*.75,2.3,-2.7),(s*1.15,2.65,-2.6),.09,'dark','MirrorArm',**N); b.oval(s*1.25,2.72,-2.6,.5,.34,.24,c2,'Mirror'); b.box(s*.35,s*.75,1.55,1.75,-3.75,-3.65,'neon_white','JetLamp',**N)
            b.box(-.3,.3,-.6,.2,l-.7,l-.1,'dark','Jet',nc=1); b.box(-1.1,1.1,.55,.7,l-.7,l+.1,'dark','JetStep',nc=1); return
        if kind=='speed': T=[(-11,.06,3.25,.05,1.55,1.3),(-9.2,1.78,3.08,.85,.55,.1),(-6.8,3.08,2.92,1.95,-.1,-.75),(-3.9,3.82,2.76,2.85,-.4,-1.15),(0,4.0,2.62,3.3,-.5,-1.25),(10.6,3.9,2.5,3.35,-.5,-1.2)]
        else: T=[(-13,.06,4.5,.05,2.0,1.7),(-11,2.05,4.15,1.0,.65,.2),(-8,3.95,3.6,2.5,-.2,-.8),(-4,4.9,3.02,3.8,-.5,-1.25),(2,5.0,2.76,4.2,-.55,-1.3),(12.6,4.8,2.66,4.2,-.5,-1.2)]
        hull(b,T,c,c2,'lamp_red' if kind=='fish' else 'dark','whiteboard'); z3=T[3][0]
        for (z0,w0,y0,*_),(z1,w1,y1,*_) in zip(T[:3],T[1:4]): b.deck(z0,y0,w0,z1,y1,w1,'whiteboard' if kind=='speed' else 'deck',.14,'BowDeck',nc=1)
        inside(b,T[3:],.3); b.box(-h+.75,h-.75,.3,2.45,l-.95,l-.55,'whiteboard','InnerSide',nc=1)
        for s in(-1,1): rails(b,[(s*T[1][1]*.78,T[1][2],T[1][0]),(s*T[2][1]*.86,T[2][2],T[2][0]),(s*T[3][1]*.9,T[3][2],T[3][0]-.6)],1.05); b.cyl(s*(T[2][1]-.45),T[2][2]+.14,T[2][0]+1.2,.16,.7,'steel','z','Cleat',**N); b.cyl(s*(h-.3),2.75,l-1.6,.16,.7,'steel','z','Cleat',**N); b.box(s*(T[1][1]*.6)-.14,s*(T[1][1]*.6)+.14,T[1][2]+.1,T[1][2]+.3,T[1][0]-.5,T[1][0]-.2,'neon_red' if s<0 else 'neon_green','SideLight',**N)
        b.rod((T[1][1]*.78,T[1][2]+1.05,T[1][0]),(-T[1][1]*.78,T[1][2]+1.05,T[1][0]),.1,'steel','BowRail',**N); b.box(-.34,.34,T[0][2]-.02,T[0][2]+.32,T[0][0]+.55,T[0][0]+1.1,'neon_white','HeadLight',nc=1)
        zz=-l+11.2; carseat(b,-1.7,zz,1.75,seats,True); carseat(b,1.7,zz,1.75,seats); [b.cyl(s*1.7,.85,zz,.5,1.1,'steel',name='SeatLeg',nc=1) for s in(-1,1)]; wheelhand(b,-1.7,3.2,-l+8.7)
        zd=-l+7.2; dw=2.9 if kind=='speed' else 3.2; b.box(-dw,dw,.3,2.75,z3-.1 if kind=='speed' else zd-.9,zd+.3,c,'Dash',nc=1); b.slope(-dw,dw,zd+.2,2.9,zd+1.0,2.45,.14,'dark','DashTop',nc=1); [b.cyl(x,2.86,zd+.45,.42,.06,'whiteboard',name='Dial',**N) for x in(-2.4,-1.9,-1.2)]; b.box(.2,1.4,2.85,3.35,zd+.35,zd+.42,'neon_blue','BoatScreen',**N,hx='#bfe3ff'); b.box(-.35,.35,.3,2.2,zd+.3,zd+1.1,'dark','Throttle',nc=1); b.rod((.0,2.2,zd+.8),(.0,2.7,zd+.6),.12,'steel','ThrottleBar',**N)
        if kind=='speed':
            f=(2.3,2.82,zd-.35); g=(2.0,4.7,zd+.9); u=(h-.55,2.66,zd+1.1); v=(h-.75,4.3,zd+2.0); b.quad((-f[0],*f[1:]),f,g,(-g[0],*g[1:]),'carglass',.08,'WindScreen')
            for s in(-1,1): q=lambda p:(s*p[0],p[1],p[2]); b.quad(q(f),q(u),q(v),q(g),'carglass',.08,'WindScreen'); [b.rod(q(p),q(r),.1,'steel','ScreenFrame',**N) for p,r in((g,v),(f,g),(u,v))]
            b.rod((-g[0],*g[1:]),g,.1,'steel','ScreenFrame',**N); [cushion(b,x-.98,x+.98,1.0,1.42,l-3.6,l-1.7,seats,'Cushion',.08) for x in(-2.1,0,2.1)]; b.box(-h+.7,h-.7,.3,1.0,l-3.5,l-1.2,c,'BenchFoot',nc=1); b.box(-h+.7,h-.7,1.0,3.0,l-1.7,l-1.2,seats,'BackBench',nc=1); roll(b,-h+.7,h-.7,3.0,l-1.45,.5,seats); [b.box(x-.9,x+.9,1.4,1.6,l-3.5,l-1.7,'dark','Seat',seat=1,nc=1,tr=1) for x in(-2.1,0,2.1)]
            b.box(-h+1.0,h-1.0,2.52,2.64,l-1.2,l-.5,'deck','SunDeck',nc=1); b.box(-h+.8,h-.8,.0,.14,l-.4,l+.95,'deck','SwimStep',nc=1); [b.rod((s*2.9,.1,l+.7),(s*2.9,2.3,l-.2),.1,'steel','Ladder',**N) for s in(-1,)]; b.oval(0,T[2][2]+.06,-7.0,1.7,.16,1.5,'carglass','BowHatch')
        else:
            z0,z1,y0,y1=-l+7.1,zz+3.2,2.6,8.0; X=h-1.05
            for s in(-1,1):
                b.box(s*(X-.1),s*(X+.1),2.3,4.3,z0,z1,c,'CabinWall',nc=1); b.box(s*(X-.04),s*(X+.04),4.3,7.5,z0+.2,z1-.1,'carglass','CabinGlass',nc=1); [b.box(s*X-.13,s*X+.13,4.3,y1,z-.13,z+.13,c,'CabinPost',nc=1) for z in(z0+.1,(z0+z1)/2+.4,z1-.1)]; b.box(s*(X-.1),s*(X+.1),7.5,y1,z0,z1,c,'CabinWall',nc=1); b.rod((s*(X+.35),8.2,z0-.6),(s*(X+.35),8.2,z1+.5),.42,c2,'RoofEdge',nc=1)
                [b.cyl(s*(h+.05),1.6,z,1.5,.42,'tyre','x','Fender',nc=1) for z in(-1,4.2,9.4)]; [b.rod((s*(h+.05),2.8,z),(s*(h+.05),2.2,z),.09,'rope','FenderRope',**N) for z in(-1,4.2,9.4)]
                b.rod((s*(h-1),2.6,l-2),(s*(h+.3),9.4,l+4.2),.13,'oakw','Rod',nc=1); b.rod((s*(h+.3),9.4,l+4.2),(s*(h+.8),1.4,l+6.6),.05,'whiteboard','Line',**N); b.cyl(s*(h-1),2.4,l-2,.34,.9,'steel',name='RodHolder',**N)
                cushion(b,s*2.4-.95,s*2.4+.95,1.0,1.45,zz+3.2,zz+5,seats,'Cushion',.08); b.box(s*2.4-.85,s*2.4+.85,.3,1.0,zz+3.3,zz+4.9,c,'BenchFoot',nc=1); b.box(s*2.4-.9,s*2.4+.9,1.4,1.6,zz+3.2,zz+5,'dark','Seat',seat=1,nc=1,tr=1)
            b.box(-X,X,2.75,4.6,z0-.1,z0+.1,c,'CabinWall',nc=1); b.quad((-X+.1,4.6,z0),(X-.1,4.6,z0),(X-.1,7.7,z0-.45),(-X+.1,7.7,z0-.45),'carglass',.08,'WindScreen'); [b.rod((x,4.6,z0-.02),(x,7.8,z0-.48),.2,c,'CabinPost',nc=1) for x in(-X+.05,0,X-.05)]; b.box(-X-.35,X+.35,8.0,8.35,z0-.8,z1+.6,c2,'CabinRoof',nc=1); b.box(-X+.3,X-.3,8.35,8.5,z0-.3,z1+.2,'whiteboard','CabinRoof',nc=1)
            b.cyl(0,10.2,z1-1,.22,3.6,'whiteboard',name='Mast',nc=1); b.ball(0,12.1,z1-1,.5,'neon_white',name='MastLamp',nc=1); b.oval(1.6,8.95,z0+1.2,1.7,.9,1.7,'whiteboard','RadarDome'); b.cyl(-1.7,8.75,z0+.3,.4,1.0,'brass','z','Horn',**N)
            with b.at(X+.12,5.4-1.6,z1-1.4,'R'): b.cyl(0,-.3,-.1,1.7,.3,'coral','z','LifeRing',nc=1); b.cyl(0,-.3,-.12,1.0,.3,c,'z','LifeRing',nc=1)
            b.cyl(0,1.5,l-6.4,1.7,4.2,'rope','x','NetDrum',nc=1); [b.cyl(s*2.2,1.5,l-6.4,2.3,.2,'steel','x','NetDrum',nc=1) for s in(-1,1)]; [crate(b,x,l-3.4,'paint_silver',5,1.4) for x in(-2.4,2.4)]
        [motor(b,s*1.2,l-.3,c2) for s in(-1,1)]
def tseat(b,x,y,z,c='navy',back=2.6):
    """a travel seat that looks along -Z: cushion, back, head rest, two arms"""
    b.box(x-.82,x+.82,y+1.0,y+1.5,z-.8,z+.75,c,'RideSeat',nc=1); b.cyl(x,y+1.27,z-.8,.46,1.62,c,'x','RideSeat',nc=1); b.slope(x-.80,x+.80,z+.62,y+1.3,z+.95,y+1.3+back,.32,c,'RideSeat',nc=1); b.box(x-.62,x+.62,y+1.0+back,y+1.65+back,z+.70,z+1.02,'whiteboard','HeadCloth',**N); b.box(x-.6,x+.6,y,y+1.0,z-.3,z+.4,'dark','SeatFoot',nc=1)
    for s in(-1,1): b.box(x+s*.92-.1,x+s*.92+.1,y+2.15,y+2.3,z-.7,z+.6,'dark','ArmRest',**N); b.box(x+s*.92-.06,x+s*.92+.06,y+1.2,y+2.15,z+.3,z+.5,'dark','ArmPost',**N)
    b.box(x-.5,x+.5,y+1.9,y+2.9,z+1.02,z+1.12,'dark','SeatPocket',**N); b.box(x-.8,x+.8,y+1.48,y+1.68,z-.75,z+.5,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1)
def crewman(b,x,y,z,cap='navyp'):
    """a friendly figure at the wheel, made of round shapes"""
    with b.group('Crew'):
        b.oval(x,y+2.75,z,1.7,2.3,1.05,'paint_white','Body'); b.ball(x,y+4.4,z-.03,1.12,'bread',name='Head',nc=1); b.cyl(x,y+3.82,z,.42,.4,'bread',name='Neck',nc=1); b.cyl(x,y+4.88,z,1.22,.36,cap,name='Cap',nc=1); b.oval(x,y+5.06,z,1.34,.34,1.34,'whiteboard','Cap'); b.box(x-.45,x+.45,y+4.68,y+4.76,z-.95,z-.45,'dark','Cap',nc=1); [b.ball(x+s*.2,y+4.45,z-.55,.13,'black',name='Eye',**N) for s in(-1,1)]; b.oval(x,y+4.18,z-.53,.4,.08,.1,'lamp_red','Smile')
        for s in(-1,1): b.rod((x+s*.85,y+3.5,z),(x+s*1.05,y+2.75,z-.35),.42,'paint_white','Arm',nc=1); b.rod((x+s*1.05,y+2.75,z-.35),(x+s*.72,y+2.95,z-1.2),.36,'paint_white','Arm',nc=1); b.ball(x+s*.7,y+2.97,z-1.28,.38,'bread',name='Hand',nc=1); b.rod((x+s*.42,y+1.75,z),(x+s*.45,y+.25,z),.62,cap,'Legs',nc=1); b.oval(x+s*.46,y+.16,z-.2,.55,.34,1.0,'dark','Shoe')
def nose_pane(b,c,r,az,el,w,h,st='carglass',name='CockpitWindow',off=.0,roll_=0):
    """a pane that lies on an egg shape. c centre, r the three half sizes, az and el say where"""
    a,e=math.radians(az),math.radians(el); p=(r[0]*math.sin(a)*math.cos(e),r[1]*math.sin(e),-r[2]*math.cos(a)*math.cos(e)); n=unit([p[i]/r[i]**2 for i in range(3)]); X=unit(cross((0,1,0),n)); Y=cross(n,X)
    b.add([c[i]+p[i]+n[i]*off for i in range(3)],[w,h,.12],st,'Block',cols(X,Y,n),name,nc=1)
def plane(b,c='aqua',c2='coral',rows=5):
    """Dream Air: 63 long, wings 58 wide, stands on the ground at y 0, nose along -Z. A plain passenger plane."""
    CY=10.0; R=5.1; zf,zb=-20,17; pw='paint_white'; M=16; wd=2*R*math.tan(math.pi/M)+.07; hs=R*math.tan(math.pi/M)
    with b.group('TripCar'):
        b.box(-2.8,2.8,5.6,6.2,zf,zb,'dark','TripBase',nc=1); b.box(-3.5,3.5,6.2,6.3,zf,zb,'carpet_navy','CabinFloor',nc=1); b.box(-.55,.55,6.3,6.33,zf+6,zb,'carpet_teal','Aisle',**N)
        for k in range(M):                                                          # a sixteen-sided tube; side 0 is the bottom, 4 and 12 have the windows
            a=k*2*math.pi/M; s,co=math.sin(a),-math.cos(a)
            if k not in(4,12): b.add([s*(R-.15),CY+co*(R-.15),(zf+zb)/2],[wd,.3,zb-zf],pw if k not in(0,1,15) else c,'Block',[[co,s,0],[-s,co,0],[0,0,1]],'Body',nc=1)
        for s in(-1,1):
            x0,x1=s*(R-.3),s*R; b.box(x0,x1,CY-hs-.03,CY-.62,zf,zb,pw,'Body',nc=1); b.box(x0,x1,CY+.82,CY+hs+.03,zf,zb,pw,'Body',nc=1); b.box(s*(R-.2),s*(R-.12),CY-.62,CY+.82,zf,zb,'cabinglass','Window',nc=1); n=19; u=(zb-zf)/n
            for i in range(n+1): z=zf+u*i; b.box(x0,s*(R+.012),CY-.62,CY+.82,max(zf,z-.42),min(zb,z+.42),pw,'WindowPost',nc=1); (i<n and i%2==0 and b.box(s*(R-.32),s*(R-.30),CY+.35,CY+.86,z+.38,z+u-.38,'lightgrey','Blind',**N))
            k=[(s*(R+.015)*math.cos(q),CY-(R+.015)*math.sin(q)) for q in(.24,.62)]; b.quad((*k[0],zf),(*k[1],zf),(*k[1],zb),(*k[0],zb),c,.05,'Stripe',s); b.box(s*(R-.0),s*(R+.03),CY-.98,CY-.82,zf,zb,c2,'Stripe',**N)
            b.box(s*(R-.34),s*(R+.10),6.3,CY+2.0,-14.9,-11.9,c2,'PlaneDoor',nc=1); b.box(s*(R+.08),s*(R+.15),CY-.2,CY+.9,-13.9,-12.9,'cabinglass','DoorWindow',nc=1); b.box(s*(R+.08),s*(R+.22),CY-1.3,CY-1.1,-14.6,-13.8,'steel','DoorHandle',nc=1); b.box(s*(R-.2),s*(R+.06),6.3,CY+1.9,11.4,13.6,pw,'BackDoor',nc=1); [b.box(s*(R+.03),s*(R+.075),6.3,CY+1.9,z-.03,z+.03,'dark','DoorGap',**N) for z in(11.4,13.6)]
            a=math.pi/M*2; x,y=s*(R+.03)*math.cos(a*1.0),CY+(R+.03)*math.sin(a*1.0)
            with b.at(x,y,-4,'R' if s>0 else 'L'): b.add([0,0,.0],[13,1.35,.05],'paint_white',R=turn3(-math.degrees(a),0,0),name='Sign',nc=1,text='DREAM  AIR',tc='#1f8a99')
        [b.cyl(0,CY,z,2*R+.05,.1,'lightgrey','z','BodySeam',**N) for z in(zf+.02,zb-.02)] if False else None
        NR=(R+.02,R+.02,8.2); b.oval(0,CY,zf,2*NR[0],2*NR[1],2*NR[2],pw,'Nose'); [nose_pane(b,(0,CY,zf),NR,a,e,w,h,off=.02) for a,e,w,h in((-13,27,2.15,1.6),(13,27,2.15,1.6),(-37,27,2.1,1.5),(37,27,2.1,1.5),(-60,26,1.5,1.2),(60,26,1.5,1.2))]; [b.rod((s*2.2,CY-1.6,zf-6.9),(s*2.2,CY-1.6,zf-7.6),.12,'steel','Pitot',**N) for s in(-1,1)]
        for k,(w,y0,y1) in enumerate(((4.7,CY-1.9,CY+1.9),(3.4,6.3,CY+3.3),(2,CY+3.3,CY+4.7))): b.box(-w,w,y0,y1,zf+5.45+.02*k,zf+5.65+.02*k,pw,'CabinWall',nc=1)
        b.box(-1.1,1.1,6.3,CY+1.7,zf+5.66,zf+5.76,c,'CockpitDoor',nc=1); b.ball(.8,CY-.9,zf+5.86,.24,'gold',name='CockpitDoor',nc=1); b.box(-4.3,4.3,6.3,CY+2.6,zb-.5,zb-.3,pw,'CabinWall',nc=1); b.box(-3.2,3.2,CY+2.6,CY+4,zb-.5,zb-.3,pw,'CabinWall',nc=1)
        b.oval(0,CY+.55,zb,2*R-.02,2*R-1.05,38,pw,'Tail',R=turn3(4.5,0,0)); b.oval(0,CY+.2,zb,2*R+.03,2*R+.03,22,pw,'Tail'); b.cyl(0,CY+2.05,zb+18.4,1.2,1.1,'dark','z','TailPipe',nc=1)
        def wing(s,x0,y0,L,rise,lo,hi,t,st,name): D=math.hypot(L,rise); U=[s*L/D,rise/D,0]; b.shape([s*x0,y0,0],U,[0,0,1],lo,hi,t,st,name); return lambda u,z:(s*x0+U[0]*u,y0+U[1]*u,z)
        for s in(-1,1):
            LE,TE=[(0,-9.2),(9,-3.8),(25.6,4.0)],[(0,6.2),(9,5.4),(25.6,8.0)]; w=wing(s,3.6,6.5,25,1.9,LE,TE,.56,'paint_silver','Wing'); [b.rod(w(*p),w(*q),.72,'steel','WingEdge',nc=1) for p,q in zip(LE,LE[1:])]; [b.rod(w(*p),w(*q),.30,'paint_silver','WingEdge',nc=1) for p,q in zip(TE,TE[1:])]
            [b.rod([v+(.31 if k==1 else 0) for k,v in enumerate(w(*p))],[v+(.31 if k==1 else 0) for k,v in enumerate(w(*q))],.06,'dark','FlapLine',**N) for p,q in(((1.2,3.6),(9,3.2)),((9,3.2),(24.5,6.9)),((15,-.7+1.2),(24.5,4.9)))]; [b.oval(*[v-(.42 if k==1 else 0) for k,v in enumerate(w(u,z))],.6,.7,3.4,'paint_silver','FlapArm') for u,z in((5.4,5.4),(13.2,6.0),(18.5,6.9))]
            p,q=w(25.4,4.6),w(25.4,8.0); b.quad(p,q,(q[0]+s*.9,q[1]+3.4,q[2]+1.2),(p[0]+s*.9,p[1]+3.4,p[2]+3.1),c2,.26,'WingTip'); b.ball(*w(25.5,5.4),.5,'neon_red' if s<0 else 'neon_green',name='WingLight',nc=1)
            ex,ey=s*12.4,4.75; b.cyl(ex,ey,-6.9,3.7,5.2,pw,'z','Engine',nc=1); b.cyl(ex,ey,-9.6,3.95,.75,'paint_silver','z','EngineRing',nc=1); b.cyl(ex,ey,-8.2,3.74,.5,c2,'z','EngineBand',**N); b.cyl(ex,ey,-10.0,3.2,.12,'black','z','EngineHole',nc=1); b.oval(ex,ey,-4.4,3.68,3.68,8.4,pw,'Engine'); b.cyl(ex,ey,-1.2,2.1,2.2,'steel','z','EnginePipe',nc=1); b.oval(ex,ey,-.4,1.3,1.3,3,'dark','EngineCone')
            for i in range(6): b.add([ex,ey,-10.08],[3.05,.30,.07],'steel',R=turn3(0,0,i*30),name='EngineFan',nc=1)
            b.oval(ex,ey,-10.1,1.0,1.0,1.5,'whiteboard','EngineNose'); b.shape([ex,0,0],[0,0,1],[0,1,0],[(-9,6.0),(-1.5,6.0)],[(-9,6.4),(-6.5,7.0),(-1.5,7.0)],.5,pw,'EngineArm')
            L2,T2=[(0,25.2),(9.2,30.2)],[(0,31.6),(9.2,33.0)]; w2=wing(s,1.2,CY+3.0,9,1.1,L2,T2,.40,'paint_silver','TailWing'); b.rod(w2(*L2[0]),w2(*L2[1]),.48,'steel','WingEdge',nc=1)
            for z in(1,4.4): b.cyl(s*4.6,1.5,z,3,.95,'tyre','x','PlaneWheel',nc=1); b.cyl(s*4.6+s*.49,1.5,z,1.5,.06,'paint_silver','x','PlaneHub',**N)
            b.rod((s*4.6,1.5,1),(s*4.6,1.5,4.4),.5,'steel','PlaneLeg',nc=1); b.rod((s*4.6,1.5,2.7),(s*4.5,6.6,2.7),.56,'steel','PlaneLeg',nc=1); b.rod((s*4.5,3,2.7),(s*3.4,6.2,.6),.26,'steel','PlaneLeg',nc=1); b.box(s*5.3,s*5.4,3.2,6.4,1.4,4,pw,'GearDoor',nc=1)
        F=[(0,CY+3.3,20.5),(0,CY+3.4,33.6),(0,CY+14.4,36.0),(0,CY+14.4,30.6)]; b.quad(*F,c,.5,'Fin'); b.rod(F[0],F[3],.62,'steel','FinEdge',nc=1); b.rod(F[3],F[2],.5,c,'FinEdge',nc=1); k=lambda t,u:mix(mix(F[0],F[3],t),mix(F[1],F[2],t),u); b.quad(k(.56,.04),k(.56,1),k(.80,1),k(.80,.04),c2,.58,'FinStripe'); b.rod([.27,*k(.02,.72)[1:]],[.27,*k(.98,.72)[1:]],.05,'dark','FlapLine',**N); b.rod([-.27,*k(.02,.72)[1:]],[-.27,*k(.98,.72)[1:]],.05,'dark','FlapLine',**N); b.quad((0,CY+4.4,15.5),(0,CY+4.4,21.5),(0,CY+5.6,21.5),(0,CY+5.0,19.5),c,.44,'Fin')
        [b.cyl(x,1.2,-20.6,2.4,.6,'tyre','x','PlaneWheel',nc=1) for x in(-.8,.8)]; [b.cyl(s*1.12,1.2,-20.6,1.1,.06,'paint_silver','x','PlaneHub',**N) for s in(-1,1)]; b.rod((0,1.2,-20.6),(0,6,-20.3),.5,'steel','PlaneLeg',nc=1); b.rod((0,3.2,-20.5),(0,5.8,-18),.24,'steel','PlaneLeg',nc=1); b.box(-.45,.45,3.2,3.6,-21.0,-20.8,'neon_white','PlaneLamp',nc=1); [b.oval(0,y,4,.6,.4,.9,'neon_red','Beacon2') for y in(CY+R+.05,CY-R-.05)]
        # inside: ceiling, light, lockers over the seats, rows of seats
        b.box(-1.7,1.7,CY+4.1,CY+4.25,zf+6,zb-.5,'whiteboard','CabinCeiling',nc=1); [b.box(s*1.75-.1,s*1.75+.1,CY+3.9,CY+4.1,zf+6,zb-.5,'neon_white','CabinLight',**N) for s in(-1,1)]; b.box(-.5,.5,CY+4.0,CY+4.1,-4,4,'neon_white','CabinLight',nc=1,light=[16,.6])
        for s in(-1,1):
            b.box(s*2.3,s*4.1,CY+2.35,CY+3.45,zf+6.6,zb-1,'whiteboard','Locker',nc=1); b.cyl(s*2.35,CY+2.9,(zf+6.6+zb-1)/2,1.1,zb-1-zf-6.6,'whiteboard','z','Locker',nc=1); [b.box(s*1.78,s*1.84,CY+2.4,CY+3.4,z-.03,z+.03,'grey','LockerGap',**N) for z in range(-10,16,4)]; [b.box(s*3-.5,s*3+.5,CY+2.30,CY+2.36,z-.2,z+.2,'neon','ReadLight',**N) for z in(-10.6,-5.4,-.2,5,10.2)]
        for r in range(rows):
            for x in(-2.85,-1.05,1.05,2.85): tseat(b,x,6.3,-10+5.2*r,('navy','teal')[r%2])
        for s in(-1,1): tseat(b,s*1.7,6.3,-21.6,'char')
        b.box(-2.1,2.1,7.3,8.5,-23.7,-22.9,'dark','PlaneDash',nc=1); b.box(-1.8,1.8,8.5,8.6,-23.6,-23,'neon_blue','PlaneDash',nc=1); [b.cyl(x,8.0,-22.88,.5,.05,('neon_green','neon_blue')[i%2],'z','Dial',**N) for i,x in enumerate((-1.6,-.9,.9,1.6))]; [b.rod((s*1.7,7.4,-22.9),(s*1.7,8.5,-22.5),.14,'dark','Yoke',**N) for s in(-1,1)]
def tourboat(b,c='paint_white',c2='coral'):
    """Sea Star: 42 long, 13 wide, water at y 0, bow along -Z"""
    h=6.5; T=[(-22,.06,4.6,.05,1.9,1.4),(-19.2,2.4,4.25,1.2,.5,-.1),(-15.6,4.6,3.85,3.1,-.4,-1.1),(-11.5,6.1,3.55,4.9,-.8,-1.9),(-6,6.5,3.4,5.6,-.9,-2.1),(20,6.4,3.4,5.6,-.9,-2.0)]
    with b.group('TripCar'):
        b.box(-h+.6,h-.6,-.9,.9,-12,19,'dark','TripBase',nc=1,tr=1); inside(b,T[3:],1.1,name='TourDeck'); hull(b,T,c,c2,'navyp','oakw',.2,.5,.24,.62,.7)
        for (z0,w0,y0,*_),(z1,w1,y1,*_) in zip(T[:3],T[1:4]): b.deck(z0,y0,w0,z1,y1,w1,'deck',.16,'BowDeck',nc=1)
        b.box(-h+.62,h-.62,1.1,3.3,19.3,19.6,'whiteboard','InnerSide',nc=1); b.box(-h+1.2,h-1.2,1.1,3.5,-11.7,-11.4,'whiteboard','InnerSide',nc=1)
        for s in(-1,1): rails(b,[(s*T[1][1]*.8,T[1][2],T[1][0]),(s*T[2][1]*.88,T[2][2],T[2][0]),(s*T[3][1]*.92,T[3][2],T[3][0])],1.5,'whiteboard',.16); [b.cyl(s*(h+.12),1.6,z,1.7,.44,'tyre','x','Fender',nc=1) for z in(-8,1,10,18)]
        b.rod((2.4*.8,5.75,-19.2),(-2.4*.8,5.75,-19.2),.16,'whiteboard','BowRail',**N); b.cyl(0,4.5,-20.2,.5,.5,'steel',name='Bollard',**N)
        for x in(-5.6,5.6):
            for z in(-7,1.5,10,18.6): b.cyl(x,5.6,z,.3,9,'whiteboard',name='RoofPost',nc=1); b.rod((x,8.8,z),(x*.8,10,z),.18,'whiteboard','RoofArm',**N)
        b.box(-6.3,6.3,10,10.4,-8,19.6,c2,'SunRoof',nc=1); b.box(-5.6,5.6,10.4,10.7,-7,18.6,'whiteboard','SunRoof',nc=1); [b.box(-6.25,6.25,9.8,10.0,z-.12,z+.12,'whiteboard','RoofRib',**N) for z in(-7,1.5,10,18.6)]; [b.box(-6.4+i*.8,-6.0+i*.8,9.55,10.0,z,z+.06,('whiteboard',c2)[i%2],'Fringe',**N) for i in range(16) for z in(-8.05,)]; [b.ball(x,9.7,z,.5,'neon_amber',name='BoatLamp',nc=1,tag='DreamNight',**(dict(light=[16,.7]) if x>0 else {})) for x in(-5.4,5.4) for z in(-2.6,6,14.4)]
        b.box(-3,3,1.1,4.6,-10.6,-9.8,'oakw','Helm',nc=1); b.box(-3.15,3.15,4.6,4.75,-10.75,-9.6,'walnut','HelmTop',nc=1); [b.cyl(x,4.8,-9.9,.44,.08,'brass',name='Dial',**N) for x in(-2.2,-1.5,1.5,2.2)]; b.slope(-3,3,-10.8,4.7,-10.1,7.4,.1,'cabinglass','WindScreen',nc=1); [b.rod((x,4.7,-10.8),(x,7.4,-10.1),.14,'brass','ScreenFrame',**N) for x in(-3,3)]
        b.cyl(0,4.6,-9.4,1.7,.12,'walnut','z','ShipWheel',nc=1); b.cyl(0,4.6,-9.35,1.25,.14,'deck','z','ShipWheel',**N); [b.add([0,4.6,-9.33],[2.3,.13,.13],'walnut',R=turn3(0,0,45*i),name='WheelSpoke',**N) for i in range(4)]; crewman(b,0,1.1,-7.9)
        for z in(-1.8,4.6,11):
            for s,f in((-1,'L'),(1,'R')): _bench(b,s*.06,z,f,c2)
        for s in(-1,1):
            with b.at(s*(h-.0),1.15,4,'R' if s>0 else 'L'): b.sign(0,1.35,-.16,14,1.0,'SEA  STAR',st='paint_white',color='#d2553f',d=.04)
            with b.at(s*(h-.7),2.3,-9.6+18,'L' if s>0 else 'R'): b.cyl(0,0,-.16,1.7,.3,'coral','z','LifeRing',nc=1); b.cyl(0,0,-.2,1.0,.3,'whiteboard','z','LifeRing',nc=1)
        b.cyl(0,13,17,.16,5.4,'whiteboard',name='FlagPole',nc=1); [b.box(-.05,.05,13.6+.08*(i%2),15.4+.08*(i%2),17.1+.75*i,17.1+.75*(i+1),'aqua','Flag',nc=1) for i in range(4)]; b.oval(0,11.4,-3,2.0,1.2,2.0,'whiteboard','RadarDome')
def _bench(b,x,z,f,c):
    with b.at(x,1.1,z,f):
        b.box(-3,3,1.2,1.32,-1.75,-.2,'oakw','Bench',nc=1); [b.box(q-.12,q+.12,0,1.2,-1.6,-.3,'whiteboard','BenchLeg',nc=1) for q in(-2.7,0,2.7)]; [cushion(b,-2.95+2*i,-1.05+2*i,1.32,1.6,-1.8,-.3,c,'Cushion',.05) for i in range(3)]; [b.box(-3,3,y,y+.5,-.34+.05*q,-.18+.05*q,'oakw','BenchSlat',nc=1) for q,y in enumerate((1.9,2.6,3.3))]
        [b.box(-2.9+2*i,-1.1+2*i,1.5,1.7,-1.7,-.35,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1) for i in range(3)]
def dolphin(b,i,s=1):
    g='#7f9fb3'
    with b.group('TripCar'):
        b.box(-.5*s,.5*s,-.4*s,.4*s,-1.5*s,1.5*s,'paint_silver','TripBase',nc=1,tr=1,ua=dict(Car=i)); b.oval(0,0,-.4*s,2.0*s,2.2*s,7.4*s,'sky','Dolphin',hx=g); b.oval(0,-.02*s,2.6*s,1.15*s,1.25*s,4.4*s,'sky','Dolphin',R=turn3(4,0,0),hx=g); b.oval(0,-.28*s,-.8*s,1.72*s,1.85*s,6.2*s,'whiteboard','Belly'); b.oval(0,.12*s,-3.1*s,1.45*s,1.5*s,2.0*s,'sky','Dolphin',hx=g); b.oval(0,-.18*s,-4.1*s,.62*s,.46*s,1.7*s,'sky','Dolphin',hx=g)
        f=dict(st='sky',hx=tint(g,.9)); b.tri((0,.9*s,-1.1*s),(0,.95*s,.7*s),(0,2.15*s,.9*s),f['st'],.16*s,'DolphinFin',hx=f['hx'])
        for q in(-1,1): b.tri((q*.7*s,-.4*s,-1.7*s),(q*.75*s,-.5*s,-.7*s),(q*2.1*s,-1.0*s,-.4*s),f['st'],.14*s,'DolphinFin',hx=f['hx']); b.tri((0,.05*s,4.2*s),(q*.15*s,.05*s,5.0*s),(q*1.7*s,.1*s,5.3*s),f['st'],.14*s,'DolphinTail',hx=f['hx']); b.ball(q*.66*s,.14*s,-3.3*s,.2*s,'black',name='Eye',nc=1); b.oval(q*.26*s,-.3*s,-4.1*s,.06*s,.05*s,1.2*s,'dark','Smile')
def gull(b,i):
    with b.group('TripCar'):
        b.box(-.3,.3,-.25,.25,-1,1,'whiteboard','TripBase',nc=1,tr=1,ua=dict(Car=i)); b.oval(0,0,0,.62,.62,2.3,'whiteboard','Gull'); b.ball(0,.16,-1.15,.56,'whiteboard',name='Gull',nc=1); b.oval(0,.08,-1.55,.14,.16,.6,'orange','Beak'); b.tri((0,.05,.8),(-.45,.05,1.75),(.45,.05,1.75),'lightgrey',.08,'Gull'); [b.ball(q*.24,.24,-1.3,.09,'black',name='Eye',**N) for q in(-1,1)]
        for s in(-1,1): P=[(s*.2,.2,-.6),(s*.2,.2,.45),(s*1.9,.72,.5),(s*1.9,.76,-.55)]; b.quad(*P,'whiteboard',.09,'Wing'); b.tri(P[3],P[2],(s*3.6,.5,.65),'lightgrey',.08,'Wing'); b.tri((s*2.9,.6,.18),(s*2.9,.58,.62),(s*3.62,.5,.66),'dark',.09,'WingPoint')
def heli(b,c='coral',c2='whiteboard'):
    """a round friendly sightseeing helicopter: 6 seats, big windows, skids. y 0 = ground, nose along -Z"""
    with b.group('TripCar'):
        b.box(-2.6,2.6,1.9,2.3,-5,5,'dark','TripBase',nc=1); b.oval(0,2.6,0,6.3,2.3,15,c,'HeliBelly'); b.box(-2.7,2.7,2.3,2.34,-5,4.9,'carpet_navy','CabinFloor',**N)
        for s in(-1,1):
            b.box(s*2.9,s*3.1,2.1,4,-5,5,c,'HeliSide',nc=1); b.box(s*2.94,s*3.02,4,7.4,-5,5,'cabinglass','HeliGlass',nc=1); [b.box(s*2.86,s*3.12,4,7.5,z-.12,z+.12,c2,'HeliPost',nc=1) for z in(-4.95,-1.6,1.7,4.95)]; [b.box(s*3.1,s*3.13,2.4,7.3,z-.03,z+.03,'dark','DoorGap',**N) for z in(-1.42,1.52)]; [b.box(s*3.1,s*3.22,3.55,3.7,z,z+.7,'steel','DoorHandle',**N) for z in(-2.6,.6)]; b.cyl(s*2.75,7.55,0,1.0,10,c,'z','RoofEdge',nc=1)
            K=[(s*3,.25,6.2),(s*3,.25,-5.2),(s*3,.6,-6.4),(s*3,1.2,-7.0)]; [b.rod(p,q,.34,'steel','Skid',nc=1) for p,q in zip(K,K[1:])]; [b.rod((s*3,.3,z),(s*1.9,1.9,z),.28,'steel','SkidLeg',nc=1) for z in(-3.4,3.4)]; b.box(s*2.7,s*3.6,1.35,1.45,-1.2,1.2,'dark','Step',nc=1)
        b.box(-2.9,2.9,7.5,8.05,-5,5.2,c,'HeliRoof',nc=1); b.oval(0,4.75,-5,6.0,6.5,9.4,'cabinglass','HeliNose'); b.oval(0,3.0,-5,6.1,2.9,9.6,c,'HeliNoseTrim'); [b.rod((x,3.6,-9.35+abs(x)*.4),(x*1.5,7.75,-5.8),.16,c2,'HeliPost',nc=1) for x in(-1.0,1.0)]; b.oval(0,5.1,5,6.0,5.8,7.6,c,'HeliBack')
        P=[(0,6.3,7.2),(0,6.7,13),(0,7.1,19.6)]; b.rod(P[0],P[1],2.1,c,'HeliTail',nc=1); b.rod(P[1],P[2],1.45,c,'HeliTail',nc=1); b.oval(0,6.2,7.6,3.4,3.3,8.6,c,'HeliTail'); b.rod((0,6.72,13.0),(0,6.8,14.4),1.62,c2,'HeliBand',nc=1); b.oval(0,7.1,19.8,1.45,1.45,2.6,c,'HeliTail')
        b.quad((0,7.4,17.6),(0,7.4,20.6),(0,12.2,22.8),(0,12.2,21.2),c2,.32,'HeliFin'); b.quad((0,6.6,18.6),(0,6.6,20.4),(0,4.4,21.4),(0,4.4,20.6),c2,.28,'HeliFin'); b.box(-2.9,2.9,6.85,7.0,15.8,17.2,c2,'HeliFin',nc=1); [b.box(s*2.8,s*2.95,6.3,8.0,15.7,17.5,c,'HeliFin',nc=1) for s in(-1,1)]
        b.cyl(.55,9.2,21.2,.5,.8,'steel','x','TailHub',nc=1); [b.add([1.0,9.2,21.2],[.08,4.2,.42],'dark',R=turn3(90*i,0,0),name='TailRotor',nc=1) for i in(0,1)]
        b.oval(0,8.3,.9,3.6,2.2,8.4,c2,'HeliRoof'); [b.rod((s*1.0,8.5,4.0),(s*1.5,8.9,5.6),.6,'dark','Exhaust',nc=1) for s in(-1,1)]; [b.box(s*1.5,s*1.74,8.1,8.8,-1.4,.6,'dark','AirIntake',**N) for s in(-1,1)]; b.cyl(0,9.1,.4,.5,1.9,'steel',name='RotorMast',nc=1)
        with b.group('Rotor'):
            b.cyl(0,10,.4,1.5,.36,'dark',name='RotorHub',nc=1)
            for i in range(4): a=i*math.pi/2+.4; b.add([7.3*math.cos(a),10.02,.4+7.3*math.sin(a)],[13.6,.10,.95],'dark',R=turn3(4,-math.degrees(a),0),name='Blade',nc=1); b.add([13.7*math.cos(a),10.03,.4+13.7*math.sin(a)],[.9,.12,.97],'yellow',R=turn3(4,-math.degrees(a),0),name='Blade',nc=1)
        for x in(-1.4,1.4): tseat(b,x,2.3,-3,'char'); tseat(b,x,2.3,.2,'navy'); tseat(b,x,2.3,3.4,'navy',2.2)
        b.box(-2.0,2.0,2.3,4.0,-5.6,-4.9,'dark','HeliDash',nc=1); b.box(-1.7,1.7,4.0,4.5,-5.5,-5.35,'dark','HeliDash',nc=1); [b.cyl(x,4.2,-5.3,.4,.05,('neon_green','neon_blue')[i%2],'z','Dial',**N) for i,x in enumerate((-1.3,-.7,.7,1.3))]; b.rod((-1.4,2.4,-4.2),(-1.4,3.8,-3.9),.13,'dark','Stick',**N); b.ball(0,1.75,-7.2,.7,'neon_white',name='HeliLamp',nc=1); b.oval(0,12.4,22,.3,.4,.3,'neon_red','Beacon2')
        for s in(-1,1):
            with b.at(s*3.14,3.0,0,'R' if s>0 else 'L'): b.sign(0,0,0,5.0,.95,'SKY TOUR',st=c,color='#ffffff',d=.04)
