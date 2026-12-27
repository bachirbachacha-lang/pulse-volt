"""Bits for the regions of the big world: a region of the map, ticket posts for the rides, timber houses, wooden fences, hay, crates, paths."""
from towns import *
from vehicles import car
from kit import sty,tint,STY,unit
import random, math
import highstreet as hs
N=dict(nc=1,noq=1)
class Region:
    """one place on the map of the world. SETS: (file, name, x, z, way, height of the floor); the first one is the ground"""
    def __init__(s,TOWN,name,edge,y,colour,ground,SETS,SHORT,COLOUR=None,BOX=None,DOOR=None): s.TOWN=TOWN; s.REGION=dict(name=name,edge=tuple(edge),y=y,colour=colour,ground=ground); s.SETS=SETS; s.SHORT=SHORT; s.COLOUR=COLOUR or {}; s.BOX=BOX or {}; s.DOOR=DOOR or {}
def ticket(b,trip,stop,what,do,c='coral',reach=12,h=3.4):
    """a post with a big button: press it and you wait for the ride. The front looks to -Z"""
    b.box(-.45,.45,0,h,-.3,.3,'dark','BoardPost'); b.box(-1.5,1.5,h,h+2.1,-.3,.3,c,'BoardButton',nc=1,use='board',ua=dict(Trip=trip,Stop=stop,What=what,Do=do,Reach=reach)); b.sign(0,h+1.05,-.31,2.7,1.7,what.upper(),st=c,color='#ffffff',d=.05); b.box(-1.7,1.7,h+2.1,h+2.4,-.5,.5,'whiteboard','BoardRoof',nc=1)
def getoff(b,trip,stop,name,x=0,z=0,y=0): b.spot(x-1,x+1,y+.1,y+.5,z-1,z+1,'TripExit',tag='DreamExit',ua=dict(Trip=trip,Stop=stop,Name=name))
def steep(b,x0,x1,z0,z1,y,h,st='roof_tile',wall='plaster_white',over=1.2,t=.6,beams='charwood',front=True,backw=True):
    """a steep roof with its ridge along z, so the pointed side looks at the street"""
    m=(x0+x1)/2; w=(x1-x0)/2; g=h/w
    with b.group('Roof'):
        for s in(-1,1):
            a=(m+s*(w+over),y-over*g); L=math.hypot(w+over,h+over*g); u=((w+over)/L,(h+over*g)/L); b.add([(a[0]+m)/2+s*u[1]*t*.5,(a[1]+y+h)/2+u[0]*t*.5,(z0+z1)/2],[L+.3,t,z1-z0+2*over],st,R=[[-s*u[0],s*u[1],0],[u[1],u[0],0],[0,0,-s]] if s<0 else [[-u[0],u[1],0],[u[1],u[0],0],[0,0,-1]],name='RoofSlope')
        b.box(m-.5,m+.5,y+h+.1,y+h+.75,z0-over-.1,z1+over+.1,st,'Ridge',nc=1,hx=tint(STY[st]['hex'],.8))
        for on,z,s in((front,z0,-1),(backw,z1,1)):
            if on: b.tri((x0,y-.05,z-s*.2),(x1,y-.05,z-s*.2),(m,y+h,z-s*.2),wall,.5,'GableWall'); [b.beam((m+q*w,y,z+s*.12),(m,y+h,z+s*.12),.3,.55,beams,'GableBeam',up=(0,0,1),**N) for q in(-1,1)] if beams else None; b.box(m-w*.55,m+w*.55,y+h*.42,y+h*.42+.5,z+(s*.02 if s>0 else -.3),z+(.3 if s>0 else .02),beams or wall,'GableBeam',**N)
def flowerbox(b,x,y,z,w,r):
    b.box(x-w/2,x+w/2,y-.7,y,z-.9,z,'oakw','FlowerBox',nc=1); [b.oval(x-w/2+.5+(w-1)*(i+.5)/int(w),y+.25,z-.45,1.1,.9,1.,'petal_red','BoxFlower',hx=r.choice(('#d9534a','#f0c24a','#e88aa8','#fff1ec','#c25aa0')),noq=1) for i in range(int(w))]
def timber(b,w,d,n=1,wall='plaster_white',beam='charwood',roof='roof_tile',shop=None,name='SHOP',c='clay',seed=1,sc='#fff3dc'):
    """a half-timbered house: a real shop or hall on the ground, flats above it behind windows with flower boxes, a steep roof. The front looks to -Z"""
    r=random.Random(seed); F=10.; H=13.9+F*n; x0,x1=-w/2,w/2; m=max(2,round(w/7)); u=(w-1)/m
    with b.group('TimberHouse'):
        with b.group('Shop'):
            b.ext('x',.45,x0,x1,[(x0+4.2,5,9.4,'glass' if shop is not hs.closed else 'door',dict(hinge=-1) if shop is not hs.closed else dict(st='green')),((x0+8+x1-1.4)/2,x1-1.4-x0-8,9.8,'win',dict(sill=2.4,div=max(2,round((w-9)/5))))],-1,sto='stone' if seed%3 else 'brick',sti='wall',fr='charwood'); b.ext('z',x0+.45,.9,d-.9,(),-1,sto='stone' if seed%3 else 'brick'); b.ext('z',x1-.45,.9,d-.9,(),1,sto='stone' if seed%3 else 'brick'); b.ext('x',d-.45,x0,x1,(),1,sto='stone' if seed%3 else 'brick')
            if shop is not hs.closed: b.sign(0,11.6,-.12,min(w-3,len(name)*1.35+2),1.5,name,st='charwood',color=sc,d=.2); b.beam((x1-1.2,9.6,-.1),(x1-1.2,9.6,-3),.2,.2,'dark','SignArm',**N); b.box(x1-1.3,x1-1.1,7.4,9.3,-2.9,-1.1,c,'HangSign',nc=1); [b.slope(x0+8+.0+2*i,x0+10+2*i,-3.4,9.1,.1,10.6,.1,(c,'cream')[i%2],'Awning',nc=1,mat='Fabric') for i in range(int((w-9.4)/2))]
            if shop: shop(b,w-1.8,d-1.8)
        with b.group('Flats'):
            b.box(x0-.7,x1+.7,13,13.9,-.7,d,beam,'FloorBand'); b.box(x0-.4,x1+.4,13.9,H,-.4,.6,wall,'FrontWall'); b.box(x0,x1,13.9,H,d-1,d,wall,'BackWall'); [b.box(*sorted((s*w/2,s*(w/2-1))),13.9,H,.6,d-1,wall,'SideWall') for s in(-1,1)]; b.box(x0-.5,x1+.5,H-.5,H+.2,-.6,d+.1,beam,'TopBeam')
            for f in range(n):
                y=13.9+F*f; [b.box(x0+.1+u*i-.32+.4,x0+.1+u*i+.32+.4,y,y+F,-.62,-.38,beam,'Beam',nc=1) for i in range(m+1)]; b.box(x0-.4,x1+.4,y+2.6,y+3.1,-.6,-.38,beam,'Beam',nc=1); b.box(x0-.4,x1+.4,y+F-.6,y+F,-.66,-.38,beam,'Beam',nc=1) if f<n-1 else None
                for i in range(m):
                    a=x0+.5+u*(i+.5); b.box(a-1.5,a+1.5,y+3.3,y+7.9,-.56,-.3,'glass_ext','FlatGlass',nc=1); b.box(a-1.4,a+1.4,y+3.4,y+7.8,-.6,-.55,'neon','FlatLight',tag='DreamNight',hx=r.choice(('#ffd9a0','#ffe6c0','#ffcf8a')),**N) if r.random()<.55 else None; b.box(a-.1,a+.1,y+3.3,y+7.9,-.68,-.5,'whiteboard','WindowBar',**N); b.box(a-1.5,a+1.5,y+5.8,y+6,-.68,-.5,'whiteboard','WindowBar',**N); [b.box(*sorted((a+s*1.55,a+s*2.35)),y+3.1,y+8.1,-.7,-.42,('green','teal','clay','navyp')[seed%4],'Shutter',nc=1) for s in(-1,1)] if u>5.4 else None; flowerbox(b,a,y+3.2,-.6,3,r) if (i+f+seed)%2 else None
                    if i in(0,m-1): s=1 if i==0 else -1; b.beam((a-s*(u/2-.3),y+.2,-.5),(a+s*(u/2-.3),y+2.6,-.5),.22,.5,beam,'Beam',up=(0,0,1),**N)
        steep(b,x0-.4,x1+.4,-.4,d,H+.2,w*.52,roof,wall,1.3,.6,beam)
        with b.at(0,H+.2,-.4): b.box(-1.4,1.4,w*.08,w*.08+3.4,-.12,.1,'glass_ext','AtticGlass',nc=1); b.box(-.1,.1,w*.08,w*.08+3.4,-.2,-.05,'whiteboard','WindowBar',**N)
        b.box(x1-w*.3-1.1,x1-w*.3+1.1,H+w*.1,H+w*.52+3,d*.6-1.1,d*.6+1.1,'brick','Chimney'); b.box(x1-w*.3-1.4,x1-w*.3+1.4,H+w*.52+3,H+w*.52+3.6,d*.6-1.4,d*.6+1.4,'stone_dark','ChimneyTop'); [b.cyl(x1-w*.3+q*.5,H+w*.52+4.1,d*.6,.6,1.,'clay',name='ChimneyPot',nc=1) for q in(-1,1)]
def timberrow(b,x,z,f,L,d=30):
    """a row of timber houses. L: (width, floors, wall, beam, roof, shop, name, colour)"""
    W=sum(q[0] for q in L)
    with b.at(x,0,z,f):
        a=-W/2
        for i,q in enumerate(L):
            with b.at(a+q[0]/2,0,0): timber(b,q[0],d,*q[1:],seed=i*3+int(abs(x+z))%7+1)
            a+=q[0]
def ranch(b,pts,h=3.6,st='oakw',step=8,gate=()):
    """a wooden fence with three bars along the points"""
    with b.group('RanchFence'):
        for p,q in zip(pts,pts[1:]):
            L=math.dist(p,q); n=max(1,round(L/step)); d=((q[0]-p[0])/L,(q[1]-p[1])/L)
            for i in range(n+1): x,z=p[0]+d[0]*L*i/n,p[1]+d[1]*L*i/n; b.box(x-.3,x+.3,-.3,h+.3,z-.3,z+.3,st,'FencePost',nc=1)
            for y in(.9,2.1,3.3): b.beam((p[0],y,p[1]),(q[0],y,q[1]),.22,.42,st,'FenceBar',nc=1)
            b.beam((p[0],h/2,p[1]),(q[0],h/2,q[1]),.4,h,'white','FenceBlock',tr=1,noq=1)
def hay(b,x,y,z,t=0,w=4,h=2,d=2):
    with b.at(x,y,z,turn=t): b.box(-w/2,w/2,0,h,-d/2,d/2,'straw','HayBale'); [b.box(-w/2-.02,w/2+.02,-.0,h+.03,q-.06,q+.06,'rope','HayRope',**N) for q in(-d/4,d/4)]
def roundbale(b): b.cyl(0,2.4,0,4.8,4.2,'straw','x','RoundBale'); [b.cyl(q,2.4,0,4.86,.12,'rope','x','HayRope',**N) for q in(-1.2,0,1.2)]
def path(T,pts,w=8,st='sandstone',name='ParkPath2',step=10):
    """a foot path through a park: flat pieces, one after the other, along a soft line"""
    import trip; b=T.b; R=trip.Trip([(x,0,z,20) for x,z in pts]); n=max(2,round(R.length/step))
    with b.group('Path'):
        for i in range(n):
            p,q=R.at(R.length*i/n),R.at(R.length*(i+1)/n); d=math.dist(p,q); m=[(u+v)/2 for u,v in zip(p,q)]
            with b.at(m[0],0,m[2],turn=math.degrees(math.atan2(q[0]-p[0],q[2]-p[2]))): b.box(-w/2,w/2,-.6,-.1+.004*(i%3),-d/2-w*.06,d/2+w*.06,st,name)
    for i in range(int(R.length/16)): p=R.at(16*i); T.keep.append((p[0]-w/2-2,p[0]+w/2+2,p[2]-w/2-2,p[2]+w/2+2))
def lampstep(b,h=8.6,c='neon'):
    """a small garden lamp"""
    b.cyl(0,.2,0,1,.4,'stone_dark',name='LampFoot',nc=1); b.cyl(0,h/2,0,.28,h,'dark',name='LampPost'); b.cyl(0,h+.7,0,1.1,1.3,c,name='LampGlow',nc=1,tag='DreamNight',light=[24,.8]); b.cyl(0,h+1.5,0,1.5,.3,'dark',name='LampTop',nc=1)
def crate_(b,s=2.4,st='oakw'): b.box(-s/2,s/2,0,s,-s/2,s/2,st,'Crate'); [b.box(-s/2-.05,s/2+.05,y,y+.25,-s/2-.05,s/2+.05,st,'CrateBand',hx=tint(STY[st]['hex'],.75),**N) for y in(.1,s-.35)]
def picnic(b,st='oakw'):
    """a table with two benches"""
    with b.group('PicnicTable'):
        b.box(-3,3,2.7,3,-1.3,1.3,st,'Table'); [b.beam((x,0,s*2.2),(x,2.7,-s*.4),.3,.3,st,'Leg',nc=1) for x in(-2,2) for s in(-1,1)]
        for s in(-1,1): b.box(-3,3,1.45,1.7,s*2.6-.6,s*2.6+.6,st,'Bench'); [b.seat(x-1.2,x+1.2,1.68,1.78,s*2.6-.6,s*2.6+.6,st) for x in(-1.5,1.5)]
def campfire(b,seats=6,r=6.5):
    """stones, logs, a flame, tree trunks to sit on"""
    with b.group('CampFire'):
        for i in range(9): a=i*2*math.pi/9; b.oval(2.4*math.cos(a),.3,2.4*math.sin(a),1.3,1.,1.2,'rock','FireStone',noq=1)
        [b.rod((1.5*math.cos(a),.3,1.5*math.sin(a)),(-.2*math.cos(a),1.5,-.2*math.sin(a)),.5,'trunk','FireLog',nc=1) for a in(0,1.26,2.5,3.8,5.0)]; b.box(-.9,.9,.4,2.6,-.9,.9,'neon_amber','Flame',nc=1,tr=.6,use='fire',light=[34,1.4])
        for i in range(seats):
            with b.at(0,0,0,turn=360*i/seats): b.cyl(0,.7,-r,1.4,4.2,'trunk','x','LogSeat'); b.seat(-1.5,1.5,1.35,1.5,-r-.5,-r+.5,'oakw')
def container(b,c='#b5523b',L=20,open_=False,ribs=7):
    """a steel sea box, 8 wide and 8.5 high"""
    k=dict(hx=c); w,h=8,8.5
    if not open_: b.box(-w/2,w/2,0,h,-L/2,L/2,'zinc','Container',mat='CorrodedMetal' if False else 'Metal',**k)
    else: b.box(-w/2,w/2,0,.4,-L/2,L/2,'oakw','ContainerFloor'); b.box(-w/2,w/2,h-.3,h,-L/2,L/2,'zinc','ContainerRoof',**k); [b.box(*sorted((s*w/2,s*(w/2-.25))),.4,h-.3,-L/2,L/2,'zinc','ContainerSide',**k) for s in(-1,1)]; b.box(-w/2,w/2,.4,h-.3,L/2-.25,L/2,'zinc','ContainerSide',**k)
    d=dict(hx=tint(c,.72)); [b.box(s*(w/2)-.25,s*(w/2)+.25,-.02,h+.02,t*(L/2)-.25,t*(L/2)+.25,'zinc','ContainerPost',**d,**N) for s in(-1,1) for t in(-1,1)]; [b.box(s*(w/2+.03)-.06,s*(w/2+.03)+.06,.6,h-.6,-L/2+L*(i+.5)/ribs-.5,-L/2+L*(i+.5)/ribs+.5,'zinc','ContainerRib',**d,**N) for s in(-1,1) for i in range(ribs)]
    if not open_: [b.rod((x,.5,-L/2-.12),(x,h-.5,-L/2-.12),.14,'steel','DoorBar',**N) for x in(-2.6,-1,1,2.6)]
def polyroad(b,P,w,st='asphalt',name='Road',y=-.6,thick=.8,step=10,loop=False,kerb=None,line=None,over=.55):
    """a road along a soft line: flat plates that overlap a little on the outside of a bend. Returns the line"""
    import trip; T=trip.Trip([(x,0,z,20) for x,z in P],loop=loop); n=max(2,round(T.length/step)); s=T.length/n; out=[]
    for i in range(n):
        p=T.at(s*(i+.5)); a=T.look(s*i,1); c=T.look(s*(i+1),1); d=T.look(s*(i+.5),1); bend=math.asin(max(-1,min(1,a[0]*c[2]-a[2]*c[0]))); out.append((p,d,bend))
        with b.at(p[0],0,p[2],turn=math.degrees(math.atan2(d[0],d[2]))):
            L=s+abs(bend)*w*over+.05; b.box(-w/2,w/2,y-thick,y+.006*(i%3),-L/2,L/2,st,name)
            if kerb and abs(bend)>.02:
                for q in(-1,1):
                    m=(s+q*bend*w/2)*1.02
                    if m>.6: b.box(q*w/2-1.1,q*w/2+1.1,y-.4,y+.1+.006*(i%2),-m/2,m/2,kerb[i%2],'Kerb')
            if line: b.box(-.2,.2,y+.01,y+.05,-s*.3,s*.3,'line','RoadLine',**N)
    return T,out
_L=None
def wh(x,z):
    """how high the land is there in the world"""
    global _L
    if _L is None:
        import numpy as np; _L=np.load('out/world.npz')['H'].astype(float)
    u,v=(x+4608)/16,(z+4096)/16; i,j=int(u),int(v); f,g=u-i,v-j; H=_L; return float((H[i,j]*(1-f)+H[i+1,j]*f)*(1-g)+(H[i,j+1]*(1-f)+H[i+1,j+1]*f)*g)
def ringway(cx,cz,rx,rz,n=12,a0=0): return [(cx+rx*math.cos(a0+2*math.pi*i/n),cz+rz*math.sin(a0+2*math.pi*i/n)) for i in range(n)]
