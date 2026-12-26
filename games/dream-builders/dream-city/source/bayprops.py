"""New original things for Dream Bay: escalators, lifts, telescopes, boats, sun beds. Origin and direction as in furniture.py (front looks along -Z)."""
from common import *
def palm2(b,h=16,s=1):
    """a lighter palm tree for long rows"""
    with b.group('Palm'):
        b.cyl(0,h*.25,0,1.2*s,h*.5+.1,'trunk',name='Trunk'); b.cyl(.15*s,h*.75,0,.95*s,h*.5+.1,'trunk',name='Trunk',nc=1)
        for i in range(7):
            with b.at(.2*s,h,0,turn=51.4*i+9): b.slope(-.6*s,.6*s,-.2,.1,-3.6*s,1.2*s,.14,'leaf' if i%2 else 'leaf2','Frond',nc=1); b.slope(-.5*s,.5*s,-3.6*s,1.2*s,-6.6*s,-1*s-(i%3)*.4,.14,'leaf' if i%2 else 'leaf2','Frond',nc=1)
def escalator(b,w=5,H=16,up=True,run=None,glass='glass_rail'):
    """moving stairs. origin: bottom end, middle; climbs towards +Z and arrives at height H. returns how long it is"""
    L=H*1.6 if run is None else run; n=int(L/1.5); a=math.hypot(L,H)
    with b.group('Escalator'):
        b.slope(-w/2+.5,w/2-.5,-.6,-.45-.6*H/L,L+.6,H-.45+.6*H/L,.7,'dark','EscalatorBelt',use='escalator',ua=dict(Speed=7 if up else -7,Rise=H,Run=L,Steps=n))
        b.slope(-w/2,w/2,-.4,-1.5,L,H-1.7,1.2,'steel','EscalatorBody',nc=1)
        for i in range(n):
            y=H*(i+.5)/n; z=L*(i+.5)/n; b.box(-w/2+.55,w/2-.55,y-.62,y-.02,z-.75,z+.72,'grey','EscalatorStep',nc=1,noq=1); b.box(-w/2+.55,w/2-.55,y-.05,y+.01,z-.75,z-.62,'yellow','EscalatorStep',nc=1,noq=1) if i%2 else None
        for s in(-1,1):
            x=s*(w/2-.25); b.slope(x-.08,x+.08,0,1.2,L,H+1.2,2.9,glass,'EscalatorSide'); b.slope(x-.2,x+.2,-.1,2.95,L+.1,H+2.95,.3,'black','EscalatorRail',nc=1); b.slope(x-.25,x+.25,0,-.2,L,H-.2,.7,'steel','EscalatorSkirt')
            for z,y in((-1.1,0),(L+1.1,H)): b.box(x-.2,x+.2,y+.02,y+3.05,z-.7,z+.7,'black','EscalatorEnd')
        b.box(-w/2+.5,w/2-.5,0,.04,-2,-.3,'steel','EscalatorPlate',nc=1); b.box(-w/2+.5,w/2-.5,H,H+.04,L+.3,L+2,'steel','EscalatorPlate',nc=1)
    return L
def lift(b,l,NL,bank,names=None,shaft=1,H=14,wall='wall',door='steel',frame=True):
    """one lift cabin on floor l of NL. origin: middle of its door, the cabin is behind (+Z), 8.4 wide and 8.4 deep"""
    nm=names or ['L']+[str(k) for k in range(2,NL+1)]
    with b.group(f'Lift{shaft}_L{l:02d}'):
        if frame:
            b.wall('x',0,-4.5,4.5,[(0,5,8.5)],st=wall,y1=H-1)
            for q in(-1,1): b.wall('z',q*4.4,.3,8.6,st=wall,y1=H-1,t=.4)
            b.box(-4.6,4.6,0,H-1,8.3,8.7,wall,'Wall')
        b.room('Lift cabin',-4.1,4.1,0,8.3,'marble_dark',rec=False); b.box(-4.2,4.2,9.2,9.5,.3,8.3,'white','CabinCeiling'); b.box(-3,3,9.1,9.2,2,6.5,'neon_white','CabinLight',nc=1,light=[14,.9])
        b.box(-4.1,4.1,0,9.2,8,8.2,'steel','CabinBack'); b.box(-3.2,3.2,3,8.4,7.93,8,'mirror','CabinMirror',nc=1)
        for q in(-1,1): b.box(q*4,q*4.2,0,9.2,.3,8,'steel','CabinSide'); b.box((0 if q>0 else -2.55),(2.55 if q>0 else 0),.03,8.45,.36,.5,door,'LiftDoor',door='lift',slide=q*2.4,lift=[shaft,l],nc=0,bank=bank)
        b.box(-3.8,3.8,.02,4,1,7.5,'white','CabinZone',tr=1,nc=1,zone=[shaft,l],noq=1,bank=bank)
        b.sign(0,9.3,-.3,2.4,.9,nm[l-1],d=.12); b.box(3,3.5,3.6,4.6,-.45,-.3,'brass','CallButton',nc=1,call=[shaft,l],bank=bank)
        for k in range(NL):
            with b.at(3.98,0,2.1+.95*(k%2),'L'): b.box(-.36,.36,2.6+.85*(k//2),3.3+.85*(k//2),-.1,0,'brass','FloorButton',nc=1,button=[shaft,l,k+1],bank=bank,text=nm[k],tc='#1d1a17')
def telescope(b,what='The sea'):
    with b.group('Telescope'):
        b.cyl(0,.15,0,1.6,.3,'dark',name='Foot'); b.cyl(0,2,0,.4,3.6,'dark',name='Post'); b.cyl(0,4.3,-.2,1,2.4,'teal','z','Tube',nc=1,use='telescope',ua=dict(What=what)); b.cyl(0,4.3,-1.45,1.2,.2,'gold','z','Ring',nc=1); b.cyl(0,4.3,1.1,.5,.4,'dark','z','EyePiece',nc=1)
def rail2(b,ax,p,a0,a1,y=0,h=3.3,st='whiteboard',step=6,cable='steel'):
    """seaside railing: posts and three thin bars, and one see-through block so nobody falls"""
    with b.group('Railing'):
        n=max(1,round((a1-a0)/step))
        for i in range(n+1):
            q=a0+(a1-a0)*i/n; (b.box(q-.15,q+.15,y,y+h,p-.15,p+.15,st,'RailPost',nc=1) if ax=='x' else b.box(p-.15,p+.15,y,y+h,q-.15,q+.15,st,'RailPost',nc=1))
        for k,t in((h,.14),(h*.66,.07),(h*.33,.07)):
            (b.box(a0,a1,y+k-t,y+k+t,p-t,p+t,st if t>.1 else cable,'RailBar',nc=1) if ax=='x' else b.box(p-t,p+t,y+k-t,y+k+t,a0,a1,st if t>.1 else cable,'RailBar',nc=1))
        (b.box(a0,a1,y,y+h,p-.1,p+.1,'white','FenceBlock',tr=1,noq=1) if ax=='x' else b.box(p-.1,p+.1,y,y+h,a0,a1,'white','FenceBlock',tr=1,noq=1))
def sunset(b,c='coral',c2='whiteboard'):
    """two sun beds and a parasol; origin between the heads, feet along -Z"""
    with b.group('SunBeds'):
        for s in(-1,1): P(b,s*3,0,'F',lounger,c2 if s<0 else c)
        b.cyl(0,.2,-1.6,1.6,.4,'concrete',name='ParasolFoot'); b.cyl(0,4.4,-1.6,.22,8.4,'whiteboard',name='ParasolPole',nc=1); b.cyl(0,8.4,-1.6,8.4,.25,c,name='Parasol',nc=1); b.cyl(0,8.65,-1.6,5,.3,c2,name='Parasol',nc=1); b.cyl(0,8.95,-1.6,2,.3,c,name='Parasol',nc=1)
def hut(b,w=12,d=8,name='COCO HUT',items='Coconut juice|Mango juice|Ice cream',what='Beach hut',c='teal',staff=None):
    """little beach bar for juice and snacks with a straw roof; origin middle, counter at the front (-Z)"""
    with b.group('BeachHut'):
        b.box(-w/2,w/2,0,.4,-d/2,d/2,'deck','HutFloor'); [b.cyl(x,4.6,z,.55,8.6,'bread',name='Bamboo') for x in(-w/2+.5,w/2-.5) for z in(-d/2+.5,d/2-.5)]
        b.box(-w/2+.8,w/2-.8,.4,7.6,d/2-.7,d/2-.4,'bread','HutBack'); b.box(-w/2+.8,w/2-.8,.4,3.5,-d/2+.3,-d/2+1.3,c,'HutCounter'); b.box(-w/2+.3,w/2-.3,3.5,3.75,-d/2-.4,-d/2+1.6,'deck','HutTop')
        for q in(-1,1): b.slope(-w/2-1.6,w/2+1.6,q*(d/2+2),8.1,0,11.4,.7,'straw','StrawRoof');
        b.sign(0,7.4,-d/2-.3,w-3,1.7,name,st='oakw',color='#fff3dc',d=.2); [b.box(-w/2+1.4+1.5*i,-w/2+2.4+1.5*i,4.2,5.6+(i%2)*.5,d/2-1.3,d/2-.75,('orange','lime','petal_yellow','coral','aqua')[i%5],'Fruit',nc=1) for i in range(int((w-3)/1.5))]; b.box(-w/2+1,w/2-1,4,4.2,d/2-1.5,d/2-.7,'oakw','HutShelf',nc=1)
        with b.at(0,0,-d/2+1.5): till(b,items,what,3.75)
        for i in range(3):
            with b.at((i-1)*3.4,0,-d/2+.2): _st(b)
        if staff: npc(b,-w/4,.6,'F',*staff,y=.4)
def _st(b,c='coral'):
    with b.group('Stool'): b.cyl(0,1,-2.1,.25,2,'steel',name='StoolLeg',nc=1); b.cyl(0,.06,-2.1,1.2,.12,'steel',name='StoolFoot',nc=1); b.box(-.65,.65,1.95,2.25,-2.75,-1.45,c,'Seat',seat=1)
def stall(b,w=12,name='SNACKS',items='Burger|Fries|Lemonade',c='coral',staff=None,menu_=None,y=0):
    """food stall against a wall. origin: middle of the back; the counter looks along -Z, 7 deep"""
    with b.group('FoodStall'):
        b.box(-w/2,w/2,0,3.2,-6.6,-5.2,c,'StallCounter'); b.box(-w/2-.1,w/2+.1,3.2,3.4,-6.9,-5,'oakw','StallTop'); b.box(-w/2+.3,w/2-.3,0,3.2,-1.6,0,'steel','StallBack'); b.box(-w/2+.3,w/2-.3,3.2,3.35,-1.7,0,'steel','StallBackTop'); b.box(-w/2+.3,w/2-.3,3.35,6.4,-.12,0,'ctile','StallTiles',nc=1)
        for s in(-1,1): b.box(s*w/2-.15,s*w/2+.15,0,12.4,-6.75,0,'whiteboard','StallSide')
        b.box(-w/2-.17,w/2+.17,9.4,12.4,-7.3,-6.78,c,'StallBand'); b.sign(0,10.9,-7.3,w-1,2.2,name,st=c,color='#ffffff',d=.08); b.box(-w/2+.3,w/2-.3,9.2,9.4,-6.7,-5.4,'neon','StallGlow',nc=1,light=[14,.7])
        L=items.split('|'); menu(b,menu_ or '\n'.join(L[:3]),min(9,w-2),2.6,7.9)
        [food(b,-w/2+1.4+1.5*i,3.4,-5.8,i+len(name)) for i in range(int((w/2-1)/1.5))]
        with b.at(w*.2,0,-5.9): till(b,items,name.title(),3.4)
        for i in range(int((w-2)/2.2)): x=-w/2+1.4+2.2*i; (b.cyl(x,3.75,-.9,1,.8,('red','steel','petal_yellow')[i%3],name='Pot',nc=1) if i%2 else b.box(x-.7,x+.7,3.35,4.7,-1.3,-.3,('dark','steel')[i//2%2],'Oven',nc=1))
        if staff: npc(b,w*.2,-3.4,'F',*staff)
def lifebuoy(b,y=4):
    """ring on a post"""
    with b.group('LifeRing'):
        b.box(-.12,.12,0,y+1.2,-.1,.1,'whiteboard','Post',nc=1)
        for i in range(8):
            a=math.pi*i/4+.39; b.add([.8*math.cos(a),y+.8*math.sin(a),-.3],[.34,.7,.36],('red','whiteboard')[i%2],'Block',[[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]],'Ring',nc=1)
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
def boat(b,kind='speed',c='paint_white',c2='coral',seats='leather',title=None,top=95):
    """a boat you can drive. origin: middle, water level is y=0, bow looks along -Z"""
    W,L=(8,22) if kind=='speed' else ((3.6,10) if kind=='jet' else (10,26)); h,l=W/2,L/2
    with b.group('Boat'):
        b.box(-h+.3,h-.3,-1.2,1.5 if kind!='jet' else 1,-l+1,l-.5,'dark','Chassis',tr=1,tag='DreamCar',ua=dict(Title=title or {'speed':'Speed Boat','jet':'Wave Rider','fish':'Fishing Boat'}[kind],TopSpeed=top,Wheelbase=8 if kind=='jet' else 14,Boat=True,Low=round(1.2+.0,2)))
        if kind=='jet':
            b.box(-1.5,1.5,-.8,.9,-l+3,l-.6,c,'Hull',nc=1); b.wedge(-1.5,1.5,-.8,.9,-l+.4,-l+3,c,'B','Bow',nc=1); b.box(-1.7,1.7,.9,1.1,-l+2.6,l-.5,c2,'Rim',nc=1); b.box(-.7,.7,1.1,2,-1.4,l-1.2,'dark','Saddle',nc=1); b.slope(-.6,.6,-l+2.6,1.1,-1.6,2.9,.8,c2,'Nose',nc=1)
            b.box(-.7,.7,1.9,2.1,-1,1,'dark','DriverSeat',seat='drive',nc=1,tr=1); b.box(-.7,.7,1.9,2.1,1.2,3,'dark','Seat',seat=1,nc=1,tr=1); b.cyl(0,3.15,-1.8,.2,2.4,'dark','x','SteeringWheel',nc=1); b.cyl(0,2.4,-1.9,.3,1.4,'dark',name='Column',nc=1); [b.box(s*1.2-.3,s*1.2+.3,.95,1.12,-1.5,3,'rubber','FootMat',nc=1) for s in(-1,1)]; b.box(-.3,.3,-.6,.2,l-.7,l-.1,'dark','Jet',nc=1)
            return
        for s in(-1,1): b.box(s*(h-.5),s*h,-.6,2.4,-l+7,l-.4,c,'HullSide',nc=1); b.box(s*(h-.02),s*(h+.05),1.4,1.9,-l+7,l-.4,c2,'Stripe',nc=1); b.box(s*(h-.7),s*(h+.12),2.4,2.62,-l+7,l-.4,'whiteboard','Rim',nc=1)
        b.box(-h+.5,h-.5,-1.1,.2,-l+7,l-.4,c,'HullFloor',nc=1); b.box(-h+.5,h-.5,.2,.3,-l+7,l-.9,'deck','BoatDeck',nc=1); b.box(-h+.5,h-.5,-.9,2.4,l-.9,l-.42,c,'Stern',nc=1)
        for i in range(4):                                                         # the bow gets narrower in steps
            q=h*(1-.23*i)-.05; z=-l+7-1.75*i; b.box(-q,q,-.9+.3*i,2.4,z-1.75,z,c,'Bow',nc=1); b.box(-q-.05,q+.05,1.4,1.9,z-1.7,z-.05,c2,'Stripe',nc=1); b.box(-q-.1,q+.1,2.4,2.62 if i else 2.64,z-1.8,z,'whiteboard' if i else 'deck','Rim',nc=1)
        b.box(-h+.5,h-.5,.3,3.1,-l+6.6,-l+7.6,c,'Dash',nc=1); b.slope(-h+.7,h-.7,-l+6.7,3.1,-l+7.9,5,.14,'carglass','WindScreen',nc=1)
        zz=-l+11.2; carseat(b,-1.7,zz,1.75,seats,True); carseat(b,1.7,zz,1.75,seats); [b.box(s*1.7-.5,s*1.7+.5,.3,1.4,zz-.6,zz+.6,'steel','SeatLeg',nc=1) for s in(-1,1)]; wheelhand(b,-1.7,3.2,-l+8.7)
        if kind=='speed':
            b.box(-h+.6,h-.6,.3,1.4,l-3.6,l-1,seats,'BackBench',nc=1); b.box(-h+.6,h-.6,1.4,3.4,l-1.6,l-1,seats,'BackBench',nc=1); [b.box(x-.9,x+.9,1.4,1.6,l-3.5,l-1.7,'dark','Seat',seat=1,nc=1,tr=1) for x in(-2.1,0,2.1)]
        else:
            [b.box(s*(h-1)-.12,s*(h-1)+.12,2.6,8,z-.12,z+.12,'whiteboard','CabinPost',nc=1) for s in(-1,1) for z in(-l+7.4,zz+3)]; b.box(-h+.5,h-.5,8,8.4,-l+6.8,zz+3.6,c2,'CabinRoof',nc=1); [crate(b,x,l-3.4,'paint_silver',5,1.4) for x in(-2.4,2.4)]; [b.slope(s*(h-1)-.05,s*(h-1)+.05,l-2,2.6,l+5,9,.12,'oakw','Rod',nc=1) for s in(-1,1)]; [b.box(s*2.4-.9,s*2.4+.9,1.4,1.6,zz+3.2,zz+5,'dark','Seat',seat=1,nc=1) for s in(-1,1)]
        for s in(-1,1): b.box(s*1.2-.6,s*1.2+.6,-1.4,3.2,l-.5,l+.9,'dark','Motor',nc=1); b.box(s*1.2-.62,s*1.2+.62,2.4,2.8,l-.52,l+.92,c2,'MotorStripe',nc=1)
        b.box(-.5,.5,2.62,3,-l+.6,-l+1.4,'neon_white','HeadLight',nc=1)
from vehicles import carseat,wheelhand
