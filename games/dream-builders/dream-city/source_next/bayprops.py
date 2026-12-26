"""New original things for Dream Bay: escalators, lifts, telescopes, boats, sun beds. Origin and direction as in furniture.py (front looks along -Z)."""
from common import *
def escalator(b,w=5,H=16,up=True,run=None,glass='glass_rail'):
    """moving stairs. origin: bottom end, middle; climbs towards +Z and arrives at height H. returns how long it is"""
    L=H*1.6 if run is None else run; n=int(L/1.5); a=math.hypot(L,H); N=dict(nc=1)
    with b.group('Escalator'):
        b.slope(-w/2+.5,w/2-.5,-.6,-.45-.6*H/L,L+.6,H-.45+.6*H/L,.7,'dark','EscalatorBelt',use='escalator',ua=dict(Speed=7 if up else -7,Rise=H,Run=L,Steps=n))
        b.slope(-w/2,w/2,-.4,-1.5,L,H-1.7,1.2,'steel','EscalatorBody',nc=1); m=max(3,round(a/6))
        for i in range(m+1): z=L*i/m; y=H*i/m; b.box(-w/2-.04,w/2+.04,y-2.9,y-1.2,z-.06,z+.06,'grey','EscalatorRib',**N) if 0<i<m else None
        for i in range(n):
            y=H*(i+.5)/n; z=L*(i+.5)/n; b.box(-w/2+.55,w/2-.55,y-.62,y-.02,z-.75,z+.72,'grey','EscalatorStep',nc=1,noq=1); b.box(-w/2+.55,w/2-.55,y-.05,y+.01,z-.75,z-.62,'yellow','EscalatorStep',nc=1,noq=1) if i%2 else None
        for s in(-1,1):
            x=s*(w/2-.25); b.slope(x-.06,x+.06,0,1.2,L,H+1.2,2.9,glass,'EscalatorSide'); b.slope(x-.2,x+.2,-.1,2.95,L+.1,H+2.95,.3,'black','EscalatorRail',nc=1); b.slope(x-.13,x+.13,-.1,2.72,L+.1,H+2.72,.14,'steel','EscalatorRail',nc=1); b.slope(x-.25,x+.25,0,-.2,L,H-.2,.7,'steel','EscalatorSkirt'); b.slope(x-s*.29-.03,x-s*.29+.03,0,.16,L,H+.16,.1,'neon_white','EscalatorGlow',**N)
            for z,y,q in((-1.1,0,-1),(L+1.1,H,1)):
                b.box(x-.06,x+.06,y+.3,y+2.8,min(z-q*1.2,z+q*.5),max(z-q*1.2,z+q*.5),glass,'EscalatorEnd'); b.box(x-.25,x+.25,y+.02,y+.42,min(z-q*1.2,z+q*.9),max(z-q*1.2,z+q*.9),'steel','EscalatorSkirt',**N)
                P=[(x,y+2.95,z-q*1.2),(x,y+2.95,z+q*.4),(x,y+2.62,z+q*.92),(x,y+1.8,z+q*1.1),(x,y+.95,z+q*.86),(x,y+.62,z+q*.4)]; [b.rod(u,v,.32,'black','EscalatorRail',**N) for u,v in zip(P,P[1:])]
        for z,y,q in((-1.15,0,-1),(L+1.15,H,1)): b.box(-w/2+.5,w/2-.5,y,y+.05,z-.95,z+.95,'steel','EscalatorPlate',**N); [b.box(-w/2+.6,w/2-.6,y+.05,y+.07,z-.8+.32*i,z-.7+.32*i,'dark','EscalatorPlate',**N) for i in range(6)]; b.box(-w/2+.5,w/2-.5,y+.05,y+.075,z-q*.95-.06,z-q*.95+.06,'yellow','EscalatorPlate',**N)
        x=w/2-.25; b.box(x-.34,x-.27,1.2,1.5,-1.0,-.7,'red','StopButton',**N); b.box(-x+.27,-x+.33,1.1,1.6,-1.2,-.6,'neon_green' if up else 'neon_red','EscalatorSignal',**N)
    return L
def lift(b,l,NL,bank,names=None,shaft=1,H=14,wall='wall',door='steel',frame=True):
    """one lift cabin on floor l of NL. origin: middle of its door, the cabin is behind (+Z), 8.4 wide and 8.4 deep"""
    nm=names or ['L']+[str(k) for k in range(2,NL+1)]; N=dict(nc=1)
    with b.group(f'Lift{shaft}_L{l:02d}'):
        if frame:
            b.wall('x',0,-4.5,4.5,[(0,5,8.5)],st=wall,y1=H-1)
            for q in(-1,1): b.wall('z',q*4.4,.3,8.6,st=wall,y1=H-1,t=.4)
            b.box(-4.6,4.6,0,H-1,8.3,8.7,wall,'Wall')
        b.room('Lift cabin',-4.1,4.1,0,8.3,'marble_dark',rec=False); b.box(-4.2,4.2,9.2,9.5,.3,8.3,'white','CabinCeiling'); b.box(-3,3,9.12,9.2,2,6.5,'neon_white','CabinLight',light=[14,.9],**N); [b.box(x0,x1,9.05,9.2,z0,z1,'steel','LightFrame',**N) for x0,x1,z0,z1 in((-3.15,3.15,1.85,2),(-3.15,3.15,6.5,6.65),(-3.15,-3,2,6.5),(3,3.15,2,6.5))]
        b.box(-4.1,4.1,0,9.2,8,8.2,'steel','CabinBack'); b.box(-3.2,3.2,3.4,8.4,7.93,8,'mirror','CabinMirror',**N); [b.box(x0,x1,y0,y1,7.88,8,'steel','MirrorEdge',hx='#8d949b',**N) for x0,x1,y0,y1 in((-3.3,3.3,8.4,8.5),(-3.3,3.3,3.3,3.4),(-3.3,-3.2,3.4,8.4),(3.2,3.3,3.4,8.4))]; b.box(-3.9,3.9,0,.4,7.94,8,'dark','CabinSkirting',**N)
        b.cyl(0,2.9,7.72,.16,7.6,'steel','x','HandRail',**N); [b.box(x-.05,x+.05,2.82,2.98,7.72,8,'steel','HandRail',**N) for x in(-3.3,0,3.3)]; b.cyl(-3.76,2.9,4.4,.16,6.0,'steel','z','HandRail',**N); [b.box(-4,-3.76,2.82,2.98,z-.05,z+.05,'steel','HandRail',**N) for z in(1.8,4.4,7)]
        for q in(-1,1):
            b.box(q*4,q*4.2,0,9.2,.3,8,'steel','CabinSide'); b.box((0 if q>0 else -2.55),(2.55 if q>0 else 0),.03,8.45,.36,.5,door,'LiftDoor',door='lift',slide=q*2.4,lift=[shaft,l],nc=0,bank=bank)
            [b.box(q*3.97,q*4,y0,y1,z0,z0+2.2,'steel','CabinPanel',hx='#a9b0b6',**N) for z0 in(.75,3.15,5.55) for y0,y1 in((.5,2.6),(3.2,8.8)) if q<0 or z0>4]
        b.box(-3.8,3.8,.02,4,1,7.5,'white','CabinZone',tr=1,nc=1,zone=[shaft,l],noq=1,bank=bank); b.box(-2.55,2.55,.0,.03,-.1,.55,'steel','DoorTrack',**N)
        b.sign(0,9.3,-.3,2.4,.9,nm[l-1],d=.12); [b.box(x0,x1,y0,y1,-.36,-.28,'brass','LiftSignFrame',**N) for x0,x1,y0,y1 in((-1.28,1.28,9.75,9.83),(-1.28,1.28,8.77,8.85),(-1.28,-1.2,8.85,9.75),(1.2,1.28,8.85,9.75))]
        b.box(2.92,3.58,3.4,4.8,-.36,-.3,'steel','CallPlate',**N); b.box(3,3.5,3.6,4.6,-.45,-.36,'brass','CallButton',nc=1,call=[shaft,l],bank=bank); b.cyl(3.25,4.1,-.46,.26,.03,'neon_white','z','CallLight',**N)
        r=(NL-1)//2; b.box(3.95,4,2.3,3.55+.85*r,1.6,3.55,'dark','ButtonPlate',**N)
        for k in range(NL):
            with b.at(3.98,0,2.1+.95*(k%2),'L'): b.box(-.36,.36,2.6+.85*(k//2),3.3+.85*(k//2),-.1,0,'brass','FloorButton',nc=1,button=[shaft,l,k+1],bank=bank,text=nm[k],tc='#1d1a17')
def telescope(b,what='The sea'):
    N=dict(nc=1)
    with b.group('Telescope'):
        b.cyl(0,.1,0,1.8,.2,'dark',name='Foot'); b.cyl(0,.32,0,1.1,.26,'dark',name='Foot',**N); b.cyl(0,1.95,0,.42,3.2,'dark',name='Post'); b.cyl(0,1.0,0,.6,.14,'gold',name='PostRing',**N); b.cyl(0,3.5,0,.8,.24,'dark',name='Head',**N); [b.box(s*.56-.07,s*.56+.07,3.55,4.45,-.28,.28,'dark','Fork',**N) for s in(-1,1)]; b.cyl(0,4.3,0,.3,1.36,'gold','x','ForkPin',**N)
        b.cyl(0,4.3,-.2,1,2.4,'teal','z','Tube',nc=1,use='telescope',ua=dict(What=what)); b.cyl(0,4.3,-1.45,1.2,.24,'gold','z','Ring',**N); b.cyl(0,4.3,-1.56,.96,.06,'glass_ext','z','Lens',hx='#3a5c78',**N); b.cyl(0,4.3,.55,1.08,.12,'gold','z','TubeRing',**N); b.cyl(0,4.3,1.12,.62,.34,'teal','z','TubeEnd',**N); b.cyl(0,4.3,1.4,.42,.3,'dark','z','EyePiece',**N); b.cyl(.0,4.94,-.1,.2,1.3,'dark','z','Finder',**N); [b.box(-.04,.04,4.74,4.9,z-.05,z+.05,'gold','Finder',**N) for z in(-.5,.3)]
        b.box(-.36,.36,2.3,2.95,-.32,-.2,'gold','TelescopePlate',**N); b.box(-.3,.3,2.36,2.89,-.34,-.32,'dark','TelescopePlate',**N); b.cyl(.72,3.9,0,.34,.12,'dark','x','FocusWheel',**N)
def rail2(b,ax,p,a0,a1,y=0,h=3.3,st='whiteboard',step=6,cable='steel'):
    """seaside railing: posts with caps, a round hand rail and three wires, and one see-through block so nobody falls"""
    N=dict(nc=1); Q=lambda a,yy:(a,yy,p) if ax=='x' else (p,yy,a)
    with b.group('Railing'):
        n=max(1,round((a1-a0)/step))
        for i in range(n+1): q=a0+(a1-a0)*i/n; b.cyl(*Q(q,y+h/2),.26,h,st,name='RailPost',**N); b.cyl(*Q(q,y+.06),.56,.12,st,name='RailFoot',**N); b.ball(*Q(q,y+h+.1),.34,st,name='RailCap',**N)
        for k,t in((h,.24),(h*.72,.09),(h*.46,.09),(h*.2,.09)): b.cyl(*Q((a0+a1)/2,y+k),t,a1-a0,st if t>.2 else cable,ax,'RailBar',**N)
        (b.box(a0,a1,y,y+h,p-.1,p+.1,'white','FenceBlock',tr=1,noq=1) if ax=='x' else b.box(p-.1,p+.1,y,y+h,a0,a1,'white','FenceBlock',tr=1,noq=1))
def parasol(b,c='coral',c2='whiteboard',h=8.6,d=8.8):
    """sun umbrella with eight cloth sides, ribs and a frill; centre of the foot"""
    N=dict(nc=1); r=d/2; a=[i*math.pi/4+.39 for i in range(9)]
    with b.group('Parasol'):
        b.cyl(0,.16,0,1.7,.32,'concrete',name='ParasolFoot'); b.cyl(0,.5,0,.4,.5,'steel',name='ParasolFoot',**N); b.cyl(0,h/2,0,.2,h,'whiteboard',name='ParasolPole',**N)
        for i in range(8):
            u,v=a[i],a[i+1]; P_=(r*math.cos(u),h-.55,r*math.sin(u)); Q_=(r*math.cos(v),h-.55,r*math.sin(v)); b.tri((0,h+.85,0),P_,Q_,(c,c2)[i%2],.07,'Parasol',mat='Fabric',**N); b.rod((0,h+.72,0),(P_[0]*.98,P_[1]-.08,P_[2]*.98),.07,'whiteboard','ParasolRib',**N)
            b.quad(P_,Q_,(Q_[0],Q_[1]-.42,Q_[2]),(P_[0],P_[1]-.42,P_[2]),(c,c2)[i%2],.05,'ParasolFrill',mat='Fabric',**N); b.rod((0,h-1.4,0),(P_[0]*.5,h+.12,P_[2]*.5),.05,'whiteboard','ParasolRib',**N) if i%2 else None
        b.ball(0,h+.95,0,.26,'brass',name='ParasolTop',**N); b.cyl(0,h-1.4,0,.34,.2,'steel',name='ParasolRing',**N)
def sunset(b,c='coral',c2='whiteboard'):
    """two sun beds and a parasol; origin between the heads, feet along -Z"""
    N=dict(nc=1)
    with b.group('SunBeds'):
        for s in(-1,1): P(b,s*3,0,'F',lounger,c2 if s<0 else c)
        P(b,0,-1.6,'F',parasol,c,c2); b.box(-.7,.7,1.3,1.4,-3.6,-2.4,'deck','SideTable',**N); [b.box(sx*.58-.06,sx*.58+.06,0,1.3,z-.06,z+.06,'deck','SideTable',**N) for sx in(-1,1) for z in(-3.45,-2.55)]
        b.cyl(-.25,1.68,-3,.34,.56,'glass',name='JuiceGlass',**N); b.cyl(-.25,1.62,-3,.28,.4,'orange',name='Juice',**N); b.rod((-.25,1.6,-3),(-.1,2.2,-3.05),.04,'red','Straw',**N); b.oval(.3,1.47,-2.8,.42,.06,.2,'dark','SunGlasses'); b.box(.06,.58,1.4,1.46,-3.4,-3.05,'aqua','Book',**N)
        [b.oval(x,.06,-7.3,.3,.1,.7,c,'FlipFlop') for x in(-3.3,-2.9)]
def hut(b,w=12,d=8,name='COCO HUT',items='Coconut juice|Mango juice|Ice cream',what='Beach hut',c='teal',staff=None):
    """little beach bar for juice and snacks with a straw roof; origin middle, counter at the front (-Z)"""
    r=luck(b,51); N=dict(nc=1)
    with b.group('BeachHut'):
        b.box(-w/2,w/2,0,.4,-d/2,d/2,'deck','HutFloor')
        for x in(-w/2+.5,w/2-.5):
            for z in(-d/2+.5,d/2-.5): b.cyl(x,4.6,z,.5,8.6,'bread',name='Bamboo'); [b.cyl(x,y,z,.58,.1,'bread',name='BambooRing',hx='#a8763f',**N) for y in(1.6,3.2,4.8,6.4,8.0)]; b.cyl(x,7.3,z,.66,.5,'rope',name='RopeTie',**N)
        for z in(-d/2+.5,d/2-.5): b.cyl(0,7.9,z,.36,w-.6,'bread','x','Bamboo',**N)
        for x in(-w/2+.5,w/2-.5): b.cyl(x,7.9,0,.36,d-.6,'bread','z','Bamboo',**N); [b.beam((x,7.9,q*(d/2-.5)),(x,11.2,0),.3,.3,'bread','Bamboo',up=(1,0,0),**N) for q in(-1,1)]
        b.box(-w/2+.8,w/2-.8,.4,7.6,d/2-.66,d/2-.44,'bread','HutBack'); m=round((w-1.6)/.42); [b.cyl(-w/2+.8+(w-1.6)*(i+.5)/m,4,d/2-.72,.4,7.2,'bread',name='BambooWall',hx=tint(STY['bread']['hex'],r.uniform(.88,1.08)),**N) for i in range(m)]
        b.box(-w/2+.8,w/2-.8,.4,3.5,-d/2+.4,-d/2+1.3,c,'HutCounter'); m=round((w-1.6)/.62); [b.box(-w/2+.8+(w-1.6)*i/m+.03,-w/2+.8+(w-1.6)*(i+1)/m-.03,.5,3.45,-d/2+.3,-d/2+.4,c,'CounterBoard',hx=tint(STY[c]['hex'],r.uniform(.9,1.12)),**N) for i in range(m)]; b.box(-w/2+.3,w/2-.3,3.5,3.75,-d/2-.4,-d/2+1.6,'deck','HutTop')
        for q in(-1,1):                                                      # three layers of straw with a rough lower edge
            b.slope(-w/2-1.6,w/2+1.6,q*(d/2+2),8.1,0,11.4,.5,'straw','StrawRoof')
            for k in range(3):
                t0=.02+.33*k; z0=q*(d/2+2.1)*(1-t0); y0=8.12+3.3*t0; n=round((w+3.2)/.95)
                for i in range(n): x=-w/2-1.6+(w+3.2)*(i+.5)/n; b.beam((x+r.uniform(-.1,.1),y0-.12-r.uniform(0,.28),z0+q*r.uniform(0,.3)),(x,y0+1.5,z0-q*(d/2+2)*.40),(w+3.2)/n+.12,.24,'straw','Straw',up=(0,1,0),hx=tint(STY['straw']['hex'],r.uniform(.82,1.12)),**N)
        b.cyl(0,11.55,0,.7,w+3.4,'straw','x','StrawTop',**N); [b.cyl(x,11.55,0,.78,.16,'rope','x','RopeTie',**N) for x in(-w/2,-w/6,w/6,w/2)]
        b.sign(0,7.1,-d/2-.1,w-3,1.7,name,st='oakw',color='#fff3dc',d=.2); [b.rod((s*(w/2-2.2),7.95,-d/2-.1),(s*(w/2-2.2),8.6,-d/2-.1),.07,'rope','SignRope',**N) for s in(-1,1)]; [b.box(-(w-3)/2-.1,(w-3)/2+.1,7.1+q*.9-.07,7.1+q*.9+.07,-d/2-.36,-d/2-.06,'trunk','SignEdge',**N) for q in(-1,1)]
        b.box(-w/2+1,w/2-1,4,4.2,d/2-1.5,d/2-.7,'oakw','HutShelf',**N); b.box(-w/2+1,w/2-1,5.9,6.05,d/2-1.4,d/2-.7,'oakw','HutShelf',**N)
        for i in range(int((w-3)/1.1)):
            x=-w/2+1.7+1.1*i; k=(i+len(name))%4; F=('orange','lime','petal_yellow','coral')
            if k==0: b.cyl(x,4.62,d/2-1.1,.44,.8,F[i%4],name='JuiceBottle',**N); b.cyl(x,5.14,d/2-1.1,.18,.26,F[i%4],name='JuiceBottle',**N); b.cyl(x,5.3,d/2-1.1,.22,.1,'whiteboard',name='JuiceBottle',**N)
            elif k==1: [b.ball(x+.24*q,4.42+.3*(q==0),d/2-1.1,.44,F[(i+q)%4],name='Fruit',**N) for q in(-1,0,1)]
            elif k==2: b.ball(x,4.62,d/2-1.1,.82,'trunk',name='Coconut',**N); b.ball(x+.05,4.98,d/2-1.2,.4,'whiteboard',name='Coconut',**N); b.rod((x,4.95,d/2-1.15),(x+.2,5.5,d/2-1.2),.05,'red','Straw',**N)
            else: b.cyl(x,4.55,d/2-1.1,.6,.7,'glass',name='Jar',**N); b.cyl(x,4.5,d/2-1.1,.52,.5,F[(i+1)%4],name='Jar',**N); b.cyl(x,4.94,d/2-1.1,.62,.08,'steel',name='JarLid',**N)
            b.cyl(x,6.3,d/2-1.05,.36,.5,('whiteboard','aqua','coral')[i%3],name='Cup',**N)
        with b.at(0,0,-d/2+1.5): till(b,items,what,3.75)
        with b.at(-w/2+2,3.75,-d/2+.6): b.cyl(0,.2,0,1.3,.4,'rope',name='FruitBasket',**N); [b.ball(.3*math.cos(i*1.26),.5,.3*math.sin(i*1.26),.46,('orange','lime','coral','petal_yellow','red')[i],name='Fruit',**N) for i in range(5)]
        with b.at(w/2-1.9,3.75,-d/2+.5): b.box(-.45,.45,0,.9,-.06,.02,'blackboard','PriceBoard',R=turn3(-10,0,0),**N)
        for x in(-w/2+1.2,0,w/2-1.2): b.rod((x,8.6,-d/2-1.4),(x,7.6,-d/2-1.4),.04,'dark','LampRope',**N); b.cyl(x,7.4,-d/2-1.4,.62,.4,'rope',name='BasketLamp',**N); b.ball(x,7.25,-d/2-1.4,.34,'neon',name='Bulb',nc=1,tag='DreamNight',**(dict(light=[16,.7]) if x==0 else {}))
        for i in range(3):
            with b.at((i-1)*3.4,0,-d/2+.2): _st(b)
        if staff: npc(b,-w/4,.6,'F',*staff,y=.4)
def _st(b,c='coral'):
    N=dict(nc=1)
    with b.group('Stool'):
        b.box(-.65,.65,1.95,2.25,-2.75,-1.45,c,'Seat',seat=1,tr=1); b.cyl(0,2.1,-2.1,1.3,.2,'oakw',name='StoolTop',**N); b.oval(0,2.22,-2.1,1.24,.2,1.24,c,'StoolPad'); [b.rod((math.cos(a)*.62,0,-2.1+math.sin(a)*.62),(math.cos(a)*.36,2.02,-2.1+math.sin(a)*.36),.13,'bread','StoolLeg',**N) for a in(.78,2.36,3.93,5.5)]
        R=[(math.cos(a)*.52,.72,-2.1+math.sin(a)*.52) for a in(.78,2.36,3.93,5.5)]; [b.rod(R[i],R[(i+1)%4],.08,'bread','StoolBar',**N) for i in range(4)]
def stall(b,w=12,name='SNACKS',items='Burger|Fries|Lemonade',c='coral',staff=None,menu_=None,y=0):
    """food stall against a wall. origin: middle of the back; the counter looks along -Z, 7 deep"""
    r=luck(b,53); N=dict(nc=1); hx=STY[c]['hex']
    with b.group('FoodStall'):
        b.box(-w/2,w/2,.2,3.2,-6.6,-5.2,c,'StallCounter'); b.box(-w/2+.1,w/2-.1,0,.2,-6.5,-5.2,'dark','Plinth',**N); m=max(3,round(w/2)); [b.box(-w/2+i*w/m+.12,-w/2+(i+1)*w/m-.12,.45,2.95,-6.67,-6.6,c,'StallPanel',hx=tint(hx,1.12),**N) for i in range(m)]; b.box(-w/2-.1,w/2+.1,3.2,3.4,-6.9,-5,'oakw','StallTop'); b.box(-w/2-.1,w/2+.1,3.1,3.2,-6.76,-6.6,'neon','CounterGlow',**N)
        b.box(-w/2+.3,w/2-.3,.15,3.2,-1.6,0,'steel','StallBack'); b.box(-w/2+.3,w/2-.3,3.2,3.35,-1.7,0,'steel','StallBackTop'); b.box(-w/2+.3,w/2-.3,3.35,6.4,-.12,0,'ctile','StallTiles',**N); q=round((w-.6)/1.8); [b.box(-w/2+.3+i*(w-.6)/q+.04,-w/2+.3+(i+1)*(w-.6)/q-.04,.3,3.1,-1.66,-1.6,'steel','UnitDoor',hx='#c9ced2',**N) for i in range(q)]; [b.box(-w/2+.3+(i+.5)*(w-.6)/q-.35,-w/2+.3+(i+.5)*(w-.6)/q+.35,2.8,2.88,-1.74,-1.66,'dark','DoorHandle',**N) for i in range(q)]
        for s in(-1,1): b.box(s*w/2-.15,s*w/2+.15,0,12.4,-6.75,0,'whiteboard','StallSide')
        b.box(-w/2-.17,w/2+.17,9.4,12.4,-7.3,-6.78,c,'StallBand'); [b.box(-w/2-.2,w/2+.2,yy,yy+.14,-7.36,-6.76,'whiteboard','BandLine',**N) for yy in(9.36,12.34)]; b.sign(0,10.9,-7.3,w-1,2.2,name,st=c,color='#ffffff',d=.08); b.box(-w/2+.3,w/2-.3,9.2,9.4,-6.7,-5.4,'neon','StallGlow',light=[14,.7],**N)
        n=max(4,round(w/1.2)); [b.slope(-w/2+i*w/n,-w/2+(i+1)*w/n,-9.0,8.2,-7.3,9.5,.1,(c,'whiteboard')[i%2],'Awning',mat='Fabric',**N) for i in range(n)]; [b.oval(-w/2+(i+.5)*w/n,8.12,-9.0,w/n*.98,.66,.1,(c,'whiteboard')[i%2],'AwningEdge') for i in range(n)]
        L=items.split('|'); menu(b,menu_ or '\n'.join(L[:3]),min(9,w-2),2.6,7.9)
        k=int((w/2-1)/1.5); x0,x1=-w/2+.6,-w/2+1.4+1.5*k-.6; [food(b,-w/2+1.4+1.5*i,3.42,-5.8,i+len(name)) for i in range(k)]; b.box(x0,x1,3.4,3.42,-6.4,-5.3,'steel','FoodTray',**N); b.slope(x0,x1,-6.75,4.5,-6.2,5.1,.05,'glass','FoodGlass',**N); b.box(x0,x1,3.4,4.5,-6.78,-6.72,'glass','FoodGlass',**N); b.box(x0,x1,5.05,5.13,-6.24,-5.3,'glass','FoodGlass',**N); [b.box(x-.04,x+.04,3.4,5.1,-5.36,-5.28,'steel','GlassPost',**N) for x in(x0+.04,x1-.04)]
        with b.at(w*.2,0,-5.9): till(b,items,name.title(),3.4)
        with b.at(w/2-1.1,3.4,-6.1): [b.cyl(.34*q,.28,0,.24,.5,('red','petal_yellow')[q>0],name='Sauce',**N) for q in(-1,1)]; [b.cyl(.34*q,.6,0,.09,.18,'whiteboard',name='Sauce',**N) for q in(-1,1)]; b.box(-.3,.3,0,.42,.35,.62,'steel','NapkinBox',**N)
        for i in range(int((w-2)/2.2)):
            x=-w/2+1.4+2.2*i
            if i%2: b.cyl(x,3.75,-.9,1,.8,('red','steel','petal_yellow')[i%3],name='Pot',**N); b.cyl(x,4.17,-.9,1.06,.06,'steel',name='PotLid',**N); b.ball(x,4.28,-.9,.18,'dark',name='PotLid',**N); [b.box(x+s*.5,x+s*.72,3.85,3.94,-1.02,-.78,'dark','PotHandle',**N) for s in(-1,1)]
            else: b.box(x-.8,x+.8,3.35,4.75,-1.35,-.25,('dark','steel')[i//2%2],'Oven',**N); b.box(x-.66,x+.36,3.5,4.6,-1.4,-1.35,'glass','OvenGlass',hx='#5b3a22',**N); b.box(x-.66,x+.36,3.7,3.76,-1.38,-1.34,'neon_amber','OvenGlow',**N); [b.cyl(x+.58,3.75+.32*j,-1.38,.16,.07,'whiteboard','z','OvenKnob',**N) for j in range(3)]
        b.box(-w/2+.8,w/2-.8,5.5,5.6,-.9,-.12,'steel','StallShelf',**N); [b.cyl(-w/2+1.3+.66*i,5.6+.12*(1+i%3),-.5,.44,.24*(1+i%3),('whiteboard','petal_yellow','red','teal')[i%4],name='Cups',**N) for i in range(int((w-2.2)/.66))]
        if staff: npc(b,w*.2,-3.4,'F',*staff)
def lifebuoy(b,y=4):
    """ring with a rope on a post"""
    N=dict(nc=1)
    with b.group('LifeRing'):
        b.box(-.12,.12,0,y+2.2,-.1,.1,'whiteboard','Post',**N); b.box(-.9,.9,y+1.95,y+2.1,-.55,.12,'red','LifeRoof',**N); b.box(-.7,.7,y-.55,y+2.0,-.12,-.06,'red','LifeBoard',**N)
        n=16; F=lambda i,q:(q*math.cos(i*6.2832/n),y+.75+q*math.sin(i*6.2832/n),-.32)
        for i in range(n): b.rod(F(i,.72),F(i+1,.72),.36,('red','whiteboard')[(i//2)%2],'Ring',**N); b.ball(*F(i,.72),.36,('red','whiteboard')[(i//2)%2],name='Ring',**N)
        for i in range(0,n,4): p,q=F(i+.5,.95),F(i+4.5,.95); m=F(i+2.5,1.06); b.rod(p,m,.05,'rope','RingRope',**N); b.rod(m,q,.05,'rope','RingRope',**N)
def beam(b,p,q,t,st,name='Beam',w=None,**k):
    """a straight bar between two points in space"""
    dx,dy,dz=[q[i]-p[i] for i in range(3)]; L=math.hypot(dx,dz)
    with b.at(p[0],0,p[2],turn=math.degrees(math.atan2(dx,dz))): b.slope(-(w or t)/2,(w or t)/2,0,p[1],L,q[1],t,st,name,**k)
def octa(b,r,y0,y1,st,skip=(),t=.8,name='OuterWall',**k):
    """eight-sided wall, r = distance to each side. side 0 is the front"""
    w=2*r*math.tan(math.pi/8)+t*.4
    for i in range(8):
        if i in skip: continue
        with b.at(turn=45*i): b.box(-w/2,w/2,y0,y1+(.02 if i%2 else 0),-r-t/2,-r+t/2,st[i%len(st)] if isinstance(st,(list,tuple)) else st,name,**k)
def octafloor(b,r,y0,y1,st,name='Floor',hole=None,**k):
    """eight-sided floor plate made of four boxes and corners"""
    q=r*math.tan(math.pi/8)
    for i in range(4):
        with b.at(turn=45*i): b.box(-r,r,y0+.004*i,y1-.004*i,-q,q,st,name,**k)
from craft import boat,tseat,crewman
from vehicles import carseat,wheelhand
