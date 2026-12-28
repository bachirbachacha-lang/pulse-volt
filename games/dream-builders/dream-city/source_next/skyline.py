"""Skyline City: tall towers, every one with its own shape. Each has a furnished hall on the ground, one special floor high up and two lifts between them.
Origin: middle of the tower, the way in is at the front (-Z). One floor is 14 studs. The town itself (streets, squares, park) is in skycity.py."""
from bayprops import *
from grand import *
from kit import sty,tint,STY,yaw
from skyneedle import octaplate,octaroom
from streets import cart
from offices import citymodel
import random
for a in [('tower_blue','#4f7f9e','Glass',.26,.3),('tower_green','#5a8f88','Glass',.28,.26),('tower_dark','#2f3f4b','Glass',.24,.32),('tower_gold','#a07b41','Glass',.26,.3),('tower_silver','#9db4c1','Glass',.28,.3),('tower_rose','#a5776e','Glass',.28,.28)]: sty(*a)
N=dict(nc=1,noq=1)
def lit(b,r,hx,hz,y0,n,cols,cnt,skip=()):
    """rooms with their light on at night, right behind the glass"""
    taken=[]
    for _ in range(cnt):
        f=r.randrange(n); 
        if f in skip: continue
        y=y0+14*f; s=r.randrange(4); W=hx if s<2 else hz; w=r.choice((7,10,14)); a=r.uniform(-W+w/2+1,W-w/2-1); c=r.choice(('#ffd9a0','#ffe6c0','#fff0d8','#ffcf8a')); d=.35; e=.55
        q=(a-w/2,a+w/2,y+1.2,y+11.4)
        if any(t[0]==f and t[1]==s and q[0]<t[3]+.3 and t[2]<q[1]+.3 for t in taken): continue          # two lights in one place would flicker
        taken.append((f,s,q[0],q[1]))
        if s<2: z=(-1,1)[s]*(hz-e); b.box(q[0],q[1],q[2],q[3],z-d/2,z+d/2,'neon','TowerLight',tag='DreamNight',hx=c,**N)
        else: x=(-1,1)[s-2]*(hx-e); b.box(x-d/2,x+d/2,q[2],q[3],q[0],q[1],'neon','TowerLight',tag='DreamNight',hx=c,**N)
def box(b,hx,hz,y0,n,gl='tower_blue',nx=5,nz=5,fin='steel',fw=.5,fd=.8,plate='whiteboard',core=True,lights=8,k=0,open_=(),top=True,over=0.,cx=0,cz=0,ph=None,gate=None):
    """a piece of a glass tower: floor plates, tall sheets of glass, posts between them, a dark middle. open_: floors that are real rooms. gate: number of the sheet at the front that leaves an opening of 10.4 high on the lowest floor"""
    r=random.Random(100+k); H=14*n; y1=y0+H
    with b.at(cx,0,cz):
        for i in range(n+(1 if top else 0)): b.box(-hx+.06-over,hx-.06+over,y0+14*i-1.1,y0+14*i-.1,-hz+.06-over,hz-.06+over,plate,'FloorPlate',hx=ph)
        for s in(-1,1):
            for i in range(nx):
                u=2*hx/nx; a=-hx+u*i; b.box(a+.02,a+u-.02,y0-.1 if s>0 or i!=gate else y0+10.4,y1-1.1,s*hz-.12,s*hz+.12,gl,'TowerGlass')
            for i in range(nz): u=2*hz/nz; a=-hz+u*i; b.box(s*hx-.12,s*hx+.12,y0-.1,y1-1.1,a+.14,a+u-.14,gl,'TowerGlass')
            if fin:
                for i in range(nx+1): a=-hx+2*hx/nx*i; b.box(a-fw/2,a+fw/2,y0-1.1,y1-.05,s*hz+(0 if s>0 else -fd),s*hz+(fd if s>0 else 0),fin,'TowerFin',**N)
                for i in range(1,nz): a=-hz+2*hz/nz*i; b.box(s*hx+(0 if s>0 else -fd),s*hx+(fd if s>0 else 0),y0-1.1,y1-.05,a-fw/2,a+fw/2,fin,'TowerFin',**N)
        if core:
            c=[]; a=0
            for f in sorted(set(open_))+[n]:
                if f>a: b.box(-hx*.55,hx*.55,y0+14*a-.1,y0+14*f-1.1,-hz*.55,hz*.55,'char','TowerCore',mat='SmoothPlastic',hx='#4b5258')
                a=f+1
        lit(b,r,hx,hz,y0,n,None,lights,open_)
def lifts(b,l,NL,bank,names,z=0,wall='wall',H=14,frame=True,door='steel',x0=0):
    for k,x in enumerate((-4.6,4.6)):
        with b.at(x0+x,0,z): lift(b,l,NL,bank,names,k+1,H,wall,door,frame)
def doors(b): return [(-3.05,6,10,'glass',dict(hinge=-1)),(3.05,6,10,'glass',dict(hinge=1))]
def hall(b,hx,hz,name,bank,names,who,lines,floor='marble',wall='wall',stone='stone',acc='teal',wood='walnut',mid='flowers',fr='black',shirt='#2c3e5c',lz=None,canopy='black',sign=True,glow='#ffe3b5'):
    """the hall on the ground"""
    lz=hz-12 if lz is None else lz; NL=len(names)
    with b.group('Hall'):
        side=wins(-hz+3,hz-3,4,9,1.4,11,div=2); b.shell(-hx,hx,-hz,hz,doors(b)+wins(-hx+1.5,-9,max(1,round((hx-10)/11)),(hx-11)/max(1,round((hx-10)/11))-.9,1.2,11.2,div=2)+wins(9,hx-1.5,max(1,round((hx-10)/11)),(hx-11)/max(1,round((hx-10)/11))-.9,1.2,11.2,div=2),wins(-hx+3,hx-3,5,7,3,10.6,div=2),side,side,sto=stone,sti=wall,fr=fr)
        b.room('Hall',-hx+.45,hx-.45,-hz+.45,hz-.45,floor); lifts(b,1,NL,bank,names,lz,wall)
        b.sign(0,11.3,lz-.35,17,1.5,name.upper(),st='dark',color=glow,d=.1)
        for s in(-1,1):
            P(b,s*(hx-9),-hz+11,'F',column,13,1.7); P(b,s*(hx-9),lz-6,'F',column,13,1.7)
        P(b,-hx+3.4,4,'R',reception,12,wood,'marble',name.split()[0].upper()); npc(b,-hx+1.9,4,'R',who[0],who[1],lines,shirt)
        P(b,hx-9,-3,'L',lsofa,11,8,'cream',acc); P(b,hx-13.4,-3,'L',coffee); P(b,hx-12.4,-3,'L',rug,13,12,'sand',acc); P(b,-hx+9,-hz+7,'R',armchair,acc); P(b,-hx+15,-hz+7,'L',armchair,acc); P(b,-hx+12,-hz+7,'F',side_table)
        for x,z in((-hx+3,-hz+3),(hx-3,-hz+3),(hx-3,hz-3),(-hx+3,hz-3),(11.5,lz+2),(-11.5,lz+2)): P(b,x,z,'F',plant,6.4,'marble' if x<0 else 'brass')
        P(b,hx-.5,8,'L',art,6,4,('navy',acc if acc in STY and STY[acc]['mat']=='Fabric' else 'cognac','cream'),7.2) if hz>24 else None
        if mid=='flowers': P(b,0,-6,'F',flowertable)
        elif mid=='wave': P(b,0,-6,'F',wave)
        elif mid=='model': P(b,0,-6,'F',citymodel,11,7)
        elif mid=='piano': P(b,-1,-5,'F',piano)
        elif mid=='aquarium': P(b,0,-5,'F',aquarium,9,4.4,1.6)
        elif mid=='sculpture': P(b,0,-6,'F',sculpture)
        P(b,0,-hz+9,'F',chandelier,13,2.2,6.4); P(b,-15,lz-9,'F',leaflets) if hx>22 else None          # in the small halls it would stand behind the desk
        for x in(-hx+8,hx-8): [b.downlight(x,z) for z in(-hz+7,0,hz-7)]
        b.downlight(0,lz-5)
    with b.group('Entrance'):
        b.box(-11,11,12.2,13.3,-hz-10,-hz-.45,canopy,'Canopy'); b.box(-10.6,10.6,12.06,12.2,-hz-9.6,-hz-.5,'neon_white','CanopyLight',nc=1,light=[24,.9]); [b.box(s*10.2-.35,s*10.2+.35,-.1,12.2,-hz-9.6,-hz-8.9,canopy,'CanopyPost') for s in(-1,1)]
        if sign: b.box(-10,10,13.3,17.2,-hz-9.9,-hz-9.3,canopy,'NameWall'); b.sign(0,15.25,-hz-9.92,19,3.2,name.upper(),st=canopy if STY[canopy]['mat']!='Metal' else 'dark',color=glow,d=.14)
        b.box(-6,6,-.1,.02,-hz-9,-hz-.45,'carpet_grey','DoorMat',nc=1)
        for s in(-1,1): P(b,s*13.6,-hz-4,'F',planter,5,2.4,1.7)
def ringroom(b,name,hx,hz,floor,hole=None): b.room(name,-hx+.3,hx-.3,-hz+.3,hz-.3,floor)
def spire(b,y,h,d=1.6,st='steel',red=True):
    for i,(a,c,w) in enumerate(((0,.45,1.),(.45,.78,.6),(.78,1.,.3))): b.cyl(0,y+h*(a+c)/2,0,d*w,h*(c-a),st,name='Spire',**N)
    if red: b.ball(0,y+h,0,1.3,'neon_red',name='SpireLight',tag='DreamNight',**N)
def parapet(b,hx,hz,y,st,h=2.2,t=.7):
    for a in((-hx,hx,-hz,-hz+t),(-hx,hx,hz-t,hz),(-hx,-hx+t,-hz+t,hz-t),(hx-t,hx,-hz+t,hz-t)): b.box(a[0],a[1],y-1.1,y+h,a[2],a[3],st,'Parapet')
def seats4(b,x,z,c='teal'): P(b,x,z,'F',sofa,8,'cream',c); P(b,x,z-8.6,'B',sofa,8,'cream',c); P(b,x,z-4.3,'F',coffee)
# ---------------------------------------------------------------- 1 Crystal Tower
def crystal(b):
    """eight glass sides that lean in, cut like a crystal, 540 studs to the tip of the mast"""
    b.start=(0,-46); BANK='Crystal'; names=('L','26'); hx=32
    with b.group('CrystalTower'):
        hall(b,hx,hx,'Crystal Tower',BANK,names,('Nadia','Front desk'),['Welcome to Crystal Tower! The lounge is on floor 26.','From up there you can see the snow mountain.'],'marble','wall','tower_silver','navy',mid='wave',canopy='steel',glow='#ffffff')
        S=[(14,32.6,11),(182,29.5,11.5),(350,24.6,11),(448,19.,8.5),(500,3.4,1.6)]; r=random.Random(4)
        def ring(s): y,h,c=s; return [(-h+c,y,-h),(h-c,y,-h),(h,y,-h+c),(h,y,h-c),(h-c,y,h),(-h+c,y,h),(-h,y,h-c),(-h,y,-h+c)]
        with b.group('CrystalSkin'):
            for k,(p,q) in enumerate(zip(S,S[1:])):
                A,B=ring(p),ring(q)
                for i in range(8): j=(i+1)%8; b.quad(A[i],A[j],B[j],B[i],'tower_blue' if i%2==0 else 'tower_silver',.3,'TowerGlass'); b.beam(A[i],B[i],.9,.9,'steel','CrystalEdge',**N); b.beam(A[i],A[j],.9,1.1,'whiteboard','CrystalEdge',**N) if k<4 else None
            for i in range(1,32):
                y=14*i; k=next(j for j in range(len(S)-1) if y<S[j+1][0]); t=(y-S[k][0])/(S[k+1][0]-S[k][0]); h=S[k][1]+(S[k+1][1]-S[k][1])*t; c=S[k][2]+(S[k+1][2]-S[k][2])*t
                if y>=448: break
                b.box(-h+.5,h-.5,y-1.1,y-.1,-h+c,h-c,'whiteboard','FloorPlate'); b.box(-h+c,h-c,y-1.09,y-.11,-h+.5,-h+c,'whiteboard','FloorPlate'); b.box(-h+c,h-c,y-1.09,y-.11,h-c,h-.5,'whiteboard','FloorPlate')
                if i<31 and i!=25 and r.random()<.75:
                    s=r.randrange(4); w=r.choice((8,12,16))
                    with b.at(turn=90*s): a=r.uniform(-h+c+w/2,h-c-w/2) if h-c>w/2 else 0; b.box(a-w/2,a+w/2,y+1,y+11,-h+1.3,-h+1.6,'neon','TowerLight',tag='DreamNight',hx='#ffe2b4',**N)
            b.box(-15,15,14,348.9,-15,15,'char','TowerCore',mat='SmoothPlastic',hx='#4b5258'); b.box(-11,11,364,447,-11,11,'char','TowerCore',mat='SmoothPlastic',hx='#4b5258'); spire(b,498,44,2.2)
        with b.group('CrystalLounge'),b.at(0,350,0):
            h=22.6; b.room('Crystal lounge',-h,h,-h,h,'oak'); lifts(b,2,2,BANK,names,6,'wall_navy')
            for t in range(4):
                with b.at(turn=90*t): b.box(-13,13,-.1,12,-23.4,-23.1,'glass','LoungeEdge',tr=1,noq=1); b.box(-13,13,3.3,3.5,-23.3,-23.1,'steel','LoungeRail',nc=1); [b.box(x-.08,x+.08,0,3.3,-23.28,-23.12,'steel','LoungeRailPost',nc=1) for x in(-12.6,-6.3,0,6.3,12.6)]
                with b.at(turn=90*t+45): b.box(-7.6,7.6,-.1,12,-25.6,-25.3,'glass','LoungeEdge',tr=1,noq=1); b.box(-7.6,7.6,3.3,3.5,-25.5,-25.3,'steel','LoungeRail',nc=1); [b.box(x-.08,x+.08,0,3.3,-25.48,-25.32,'steel','LoungeRailPost',nc=1) for x in(-7.2,0,7.2)]
            b.sign(0,11.3,5.65,15,1.4,'CRYSTAL LOUNGE',st='navyp',color='#bfe3ff',d=.08)
            P(b,-13,-10,'R',lsofa,11,8,'cream','navy'); P(b,-8.4,-10,'R',coffee); P(b,-10,-10,'R',rug,13,12,'sand','navy'); P(b,14,-12,'L',armchair,'navy'); P(b,14,-6,'L',armchair,'navy'); P(b,14.4,-9,'F',side_table)
            for x,z,f,w in((0,-20,'F','The city'),(-20,6,'L','Snow mountain'),(20,6,'R','The sea')): P(b,x,z,f,telescope,w)
            P(b,14,17,'B',juicebar,10,4); npc(b,-14,16,'F','Layan','Guide',['Look west: the snow never melts up there.','The blue roof far away is Dream Bay.'],'#4f7f9e')
            for x,z in((-15,-15),(15,-15),(0,-9),(-15,14),(15,12)): b.downlight(x,z)
            P(b,-17,-17,'F',plant,6.4); P(b,17,-17,'F',plant,6.4)
# ---------------------------------------------------------------- 2 Spiral Tower
def spiral(b):
    """every floor is turned a little: a quarter turn from the ground to the top"""
    b.start=(0,-46); BANK='Spiral'; names=('L','29'); h=23; F=28; r=random.Random(8)
    with b.group('SpiralTower'):
        hall(b,30,28,'Spiral Tower',BANK,names,('Karim','Front desk'),['Every floor is turned three degrees. Count them!','The music room is right at the top.'],'terrazzo','wall','plaster_white','coral',mid='piano',canopy='charwood')
        b.box(-31.4,31.4,12.9,14.2,-29.4,29.4,'whiteboard','PodiumRoof'); parapet(b,31.4,29.4,14.2,'whiteboard',1.6)
        with b.group('SpiralFloors'):
            for i in range(1,F+1):
                with b.at(0,14*i+(.3 if i==1 else 0),0,turn=90*(i-1)/(F-1)):
                    b.box(-h-2.4,h+2.4,-1.1,-.1,-h-2.4,h+2.4,'whiteboard','FloorPlate')
                    for s in(-1,1): b.box(-h,h,-.1,12.9,s*h-.12,s*h+.12,'tower_blue','TowerGlass'); b.box(s*h-.12,s*h+.12,-.1,12.9,-h+.12,h-.12,'tower_blue','TowerGlass')
                    for s,q in((-1,-1),(1,-1),(-1,1),(1,1)): b.box(s*(h+2.05)-.14,s*(h+2.05)+.14,-.1,3.2,q*(h+2.05)-.14,q*(h+2.05)+.14,'steel','BalconyPost',**N)
                    for s in(-1,1): b.box(-h-2.1,h+2.1,2.9,3.2,s*(h+2.05)-.1,s*(h+2.05)+.1,'steel','BalconyRail',**N); b.box(s*(h+2.05)-.1,s*(h+2.05)+.1,2.9,3.2,-h-2.1,h+2.1,'steel','BalconyRail',**N)
                    if i<F and r.random()<.8: s=r.choice((-1,1)); w=r.choice((10,16,22)); a=r.uniform(-h+w/2+1,h-w/2-1); b.box(a-w/2,a+w/2,1,11,s*(h-.7)-.15,s*(h-.7)+.15,'neon','TowerLight',tag='DreamNight',hx='#ffdca6',**N)
            b.box(-12,12,14,14*F-1.1,-12,12,'char','TowerCore',mat='SmoothPlastic',hx='#4b5258'); Y=14*F+14
            b.box(-h-2.4,h+2.4,Y-1.1,Y-.1,-h-2.4,h+2.4,'whiteboard','FloorPlate'); parapet(b,h+2.4,h+2.4,Y,'whiteboard',2.6)
            for i in range(10):                                         # the turn goes on in the air: a crown of beams
                with b.at(0,Y+3+3.4*i,0,turn=6*i): s=h*(1-.075*i); [b.box(-s,s,-.35,.35,q*s-.35,q*s+.35,'whiteboard','CrownBeam',**N) for q in(-1,1)]; [b.box(q*s-.35,q*s+.35,-.34,.34,-s,s,'whiteboard','CrownBeam',**N) for q in(-1,1)]
            spire(b,Y,52,1.8)
        with b.group('SkyMusicRoom'),b.at(0,14*F,0):
            b.room('Sky music room',-h+.2,h-.2,-h+.2,h-.2,'oak'); lifts(b,2,2,BANK,names,8,'wall_clay'); b.sign(0,11.3,7.65,15,1.4,'SKY MUSIC ROOM',st='charwood',color='#ffcf9a',d=.08)
            P(b,-13,-8,'R',piano); P(b,-15,12,'R',drums); P(b,14,-9,'L',dj,8); P(b,1,-8,'F',dancefloor,16,12,4); P(b,17,8,'L',sofa,8,'cream','coral'); P(b,8.5,-20,'B',armchair,'coral'); P(b,-6,-20,'B',armchair,'coral'); npc(b,17,-2,'L','Dana','Pianist',['Do you know the song of the spiral?','Press the keys. Loud is good!'],'#f0806a')
            for x,z in((-14,-14),(14,-14),(0,-14),(-15,6),(15,4)): b.downlight(x,z)
# ---------------------------------------------------------------- 3 Garden Tower
def green(b,x0,x1,z,y,s=-1,k=0):
    """a long planter on a balcony with plants that hang over the edge"""
    r=random.Random(int(y*7+x0*3+k)); b.box(x0,x1,y-.1,y+1.7,z-.8,z+.8,'whiteboard','GreenBox',nc=1); n=max(2,round((x1-x0)/6.5)); u=(x1-x0)/n
    for i in range(n):
        x=x0+u*(i+.5)+r.uniform(-.6,.6); w=u*r.uniform(.95,1.25); c=r.choice(('#4f7d45','#5c8a4c','#6b9455','#467040','#7a9e58')); b.oval(x,y+2.1+r.uniform(-.2,.5),z,w,r.uniform(2.6,4.2),2.6,'leaf','GreenBush',hx=c,noq=1)
        if i%2==k%2: b.oval(x+r.uniform(-1,1),y+.1,z+s*1.1,w*.7,r.uniform(3,5),1.2,'leaf2','GreenVine',hx=tint(c,1.1),noq=1)
def garden(b):
    """a tower full of trees, with a park on its terrace"""
    b.start=(0,-48); BANK='Garden'; names=('L','8','15'); r=random.Random(5)
    with b.group('GardenTower'):
        hall(b,36,30,'Garden Tower',BANK,names,('Salma','Gardener'),['Two hundred plants live in this tower.','The park is on floor 8. Bring a book!'],'oak','wall_sage','oakw','sage','oakw',mid='flowers',fr='charwood',canopy='charwood',lz=16)
        box(b,36,30,14,6,'tower_green',6,5,'oakw',.7,1.,'whiteboard',lights=10,k=1); box(b,30,16,98,7,'tower_green',5,3,'oakw',.7,1.,'whiteboard',lights=9,k=2,open_=(0,),cz=14,gate=2); box(b,20,13,196,6,'tower_green',4,3,'oakw',.7,1.,'whiteboard',lights=7,k=3,open_=(0,),cz=17,cx=-8)
        with b.group('GreenBalconies'):
            for i in range(1,6): y=14+14*i; [green(b,x,x+20,-31.6,y,-1,i) for x in((-34,8) if i%2 else (-12,))]; green(b,-10 if i%2 else -30,12 if i%2 else -8,31.6,y,1,i); [b.box(x-.3,x+20.3,y-1,y-.15,-32.7,-30.1,'whiteboard','BalconyPlate') for x in((-34,8) if i%2 else (-12,))]
            for i in range(1,7): y=98+14*i; x=(-28,-2,-16)[i%3]; green(b,x,x+22,-3.6,y,-1,i); b.box(x-.3,x+22.3,y-1,y-.15,-4.7,-2.1,'whiteboard','BalconyPlate')
            for i in range(1,6): y=196+14*i; x=(-26,-14)[i%2]; green(b,x,x+16,2.4,y,-1,i); b.box(x-.3,x+16.3,y-1,y-.15,1.3,3.9,'whiteboard','BalconyPlate')
        with b.group('TerracePark'),b.at(0,98,0):                       # floor 8: a park in the open air in front of the lifts
            b.room('Terrace park',-35,35,-29,-2.4,'deck'); parapet(b,36,30,0,'whiteboard',1.2); [b.rail('x',-29.6,-35.4,35.4,3.6,1.2,top='steel')]; [b.rail('z',s*35.6,-29.3,29.6,3.6,1.2,top='steel') for s in(-1,1)]; [b.rail('x',29.6,*sorted((s*30.2,s*35.4)),3.6,1.2,top='steel') for s in(-1,1)]
            for x0,x1,z0,z1 in((-34,-20,-28,-18),(20,34,-28,-18),(-8,8,-28,-22)): b.box(x0,x1,0,1.4,z0,z1,'stone','ParkBed'); b.box(x0+.4,x1-.4,1.4,1.5,z0+.4,z1-.4,'grass','ParkBedGrass',nc=1)
            for x,z,h in((-28,-23,14),(27,-23,15),(-30,-9,12),(31,-9,12)): P(b,x,z,'F',tree,h,.8,y=1.4 if z<-20 else 0)
            for x in(-4,4): P(b,x,-25,'F',flowerbed,6,3,y=1.4)
            P(b,-14,-20,'B',parkbench); P(b,14,-20,'B',parkbench); P(b,-20,-7,'R',lsofa,11,8,'cream','sage'); P(b,16,-8,'L',ctable,3,'sage'); P(b,24,-7,'L',ctable,2,'sage'); npc(b,2,-13,'F','Hana','Gardener',['Smell this one. Jasmine!','The tree on the left is as old as the tower.'],'#5a8a4a')
        with b.group('TerraceHall'),b.at(0,98,14):
            b.room('Garden cafe',-29.7,29.7,-15.7,15.7,'oak'); [b.box(s*4.4-.3,s*4.4+.3,0,10.4,-16.3,-15.7,'oakw','GateFrame') for s in(-1,1)]; b.box(-6,6,10.0,10.5,-16.3,-15.7,'oakw','GateFrame'); [b.box(*sorted((s*4.7,s*5.96)),0,10.0,-16.1,-15.9,'glass','GateGlass') for s in(-1,1)]; b.box(-6,6,-.1,.02,-16.5,-15.6,'steel','GateSill',nc=1); lifts(b,2,3,BANK,names,2,'wall_sage'); b.sign(0,11.3,1.65,15,1.4,'TERRACE PARK',st='charwood',color='#d8f0c0',d=.08)
            P(b,-28.9,-2,'R',cafecounter,16,'Mint tea|Lemonade|Hot chocolate','Croissant|Cupcake|Fruit cup','sage','oakw','GREEN CUP',None,('Basil','Barista',['Fresh mint, from the balcony!','Everything here grows upstairs.'],'#7c9a76'))
            for x,z in((14,-9),(22,-9),(14,2),(23,3)): P(b,x,z,'F',ctable,2,'sage')
            for x,z in((-15,-10),(0,-9),(15,-10),(20,8)): b.downlight(x,z)
            P(b,26,12,'F',plant,6.4); P(b,-26,13,'F',plant,6.4)
        with b.group('TreeHouseRoom'),b.at(-8,196,17):
            b.room('Quiet room',-19.7,19.7,-12.7,12.7,'oak'); lifts(b,3,3,BANK,names,3,'wall_sage',x0=8); P(b,-14,-6,'R',floor_nest); P(b,-14,8,'F',books,8,8,'oakw'); P(b,-2,-9,'F',armchair,'sage'); P(b,4,-9,'F',armchair,'sage'); P(b,1,-9,'F',side_table)
            P(b,16,-9,'L',telescope,'The green valley'); npc(b,-7,3,'F','Rami','Reader',['Shhh. Chapter twelve!'],'#7c9a76'); [b.downlight(x,z) for x,z in((-12,-6),(0,-6),(12,-8),(-12,7))]
        with b.group('GardenRoof'):
            Y=280; b.box(-28,12,Y-.1,Y+1.2,4,30,'soil','RoofSoil'); b.box(-27.6,11.6,Y+1.2,Y+1.32,4.4,29.6,'grass','RoofGrass',nc=1); [P(b,x,z,'F',tree,h,.9,y=Y+1.2) for x,z,h in((-22,10,15),(-8,20,18),(5,10,14),(-20,24,12))]; [P(b,x,z,'F',bush,1.4,y=Y+1.2) for x,z in((-14,8),(-1,13),(8,24),(-14,27))]
        with b.group('StepRoof'):
            Y=196; b.box(-30,30,Y-.1,Y+.9,-1.9,3.6,'soil','RoofSoil'); [P(b,x,.6,'F',bush,1.2,y=Y+.9) for x in(-26,-17,-6,6,16,25)]; b.box(12.4,30,Y-.1,Y+.9,3.6,30,'soil','RoofSoil'); [P(b,x,z,'F',tree,h,.8,y=Y+.9) for x,z,h in((20,11,14),(24,24,16))]
def floor_nest(b):
    """a round nest of cushions"""
    b.cyl(0,.35,0,11,.7,'cream',name='NestRing'); b.cyl(0,.72,0,8.4,.1,'sage',name='NestMat',nc=1)
    for i in range(7): a=i*.9; x,z=4.1*math.cos(a),4.1*math.sin(a); b.seat(x-1.1,x+1.1,.7,1.3,z-1.1,z+1.1,('sage','cream','mustard')[i%3],'Seat')
# ---------------------------------------------------------------- 4 Sunrise Gate
def gate(b):
    """two towers with a bridge at the top: a gate as high as the clouds"""
    b.start=(0,-46); BANK='Gate'; names=('L','18'); X=36
    with b.group('SunriseGate'):
        with b.at(-X,0,0): hall(b,18,24,'Sunrise Gate',BANK,names,('Tariq','Guard'),['The gallery is in the bridge. Do not look down!','Left leg: up. Right leg: offices.'],'marble_dark','wall_dark','stone_dark','mustard','walnut','none',canopy='bronze',lz=13)
        with b.at(X,0,0),b.group('EastHall'):
            b.shell(-18,18,-24,24,doors(b)+[(-13,7,11.2,'win',dict(sill=1.2,div=2)),(13,7,11.2,'win',dict(sill=1.2,div=2))],wins(-16,16,4,6,3,10.6,div=2),wins(-21,21,4,9,1.4,11,div=2),wins(-21,21,4,9,1.4,11,div=2),sto='stone_dark',sti='wall_dark',fr='black')
            b.room('Coffee hall',-17.5,17.5,-23.5,23.5,'marble_dark'); P(b,0,22.6,'F',cafecounter,16,'Latte|Mint tea|Hot chocolate','Croissant|Donut|Cupcake','mustard','oakw','GATE COFFEE',None,('Sami','Barista',['The best coffee between two towers.'],'#c99a3f'))
            for x,z in((-11,-14),(10,-14),(-11,-3),(11,-3),(0,-8),(-12,8),(12,8)): P(b,x,z,'F',ctable,2,'mustard')
            for x,z in((-10,-14),(10,-14),(0,0),(-10,8),(10,8)): b.downlight(x,z)
            b.box(-11,11,12.2,13.3,-34,-24.45,'bronze','Canopy'); b.sign(0,15.2,-33.9,19,3.2,'GATE COFFEE',st='dark',color='#ffd79a',d=.14); b.box(-10,10,13.3,17.2,-33.9,-33.3,'bronze','NameWall'); [b.box(s*10.2-.35,s*10.2+.35,-.1,12.2,-33.6,-32.9,'bronze','CanopyPost') for s in(-1,1)]
        for s in(-1,1): box(b,18,24,14,16,'tower_gold',4,5,'bronze',.6,.9,'creamp',lights=12,k=10+s,cx=s*X,top=False)
        box(b,54,24,238,5,'tower_gold',12,5,'bronze',.6,.9,'creamp',core=False,lights=12,k=13,open_=(0,)); b.box(-40,40,251,307,-9,9,'char','TowerCore',mat='SmoothPlastic',hx='#4b5258')
        b.box(-55,55,306.9,310.4,-25,25,'bronze','GateCrown'); b.box(-54.4,54.4,310.4,310.6,-24.4,24.4,'concrete','RoofDeck'); b.box(-18,18,236,236.9,-23.5,23.5,'neon','GateGlow',tag='DreamNight',hx='#ffcf8a',**N)
        with b.group('GateGallery'),b.at(0,238,0):
            b.room('Gate gallery',-53.6,53.6,-23.6,23.6,'marble'); lifts(b,2,2,BANK,names,12,'wall_dark',x0=-X)
            b.sign(-X,11.3,11.65,15,1.4,'GATE GALLERY',st='dark',color='#ffd79a',d=.08)
            for x in(-18,0,18): 
                b.box(x-6,x+6,0,9.6,-.4,.4,'wall','GalleryWall')
                with b.at(x,0,-.4): art(b,8,5.2,(('navy','cognac','cream'),('sage','mustard','cream'),('clay','navy','blush'))[int(x/18)+1],5.4)
                with b.at(x,0,.4,'B'): art(b,8,5.2,(('mustard','navy','cream'),('cognac','sage','blush'),('navy','cream','cognac'))[int(x/18)+1],5.4)
            for x,z,g in((-9,-13,0),(9,-13,1),(0,13,2)): P(b,x,z,'F',(sculpture,wave,globe)[g])
            for x in(-24,24): P(b,x,-14,'F',parkbench,'walnut'); P(b,x,14,'B',parkbench,'walnut')
            b.box(-8,8,.0,.04,-23,-16,'glass_rail','GlassFloor',nc=1); P(b,44,-8,'L',lsofa,11,8,'cream','mustard'); P(b,48,14,'L',telescope,'The old town'); P(b,34,16,'B',piano); npc(b,10,3.5,'B','Huda','Artist',['I painted this one in one night.','Stand back. Now squint. See it?'],'#c99a3f'); npc(b,-24,-6,'R','Majid','Museum guard',['Please do not touch the paintings.'],'#2f3237')
            for x in(-46,-24,0,24,46): b.downlight(x,-12); b.downlight(x,14) if abs(x)<30 else None
# ---------------------------------------------------------------- 5 Pearl Tower
def pearl(b):
    """a round tower with white rings and a pearl on top"""
    b.start=(0,-46); BANK='Pearl'; names=('L','24'); R=25.; F=22; r=random.Random(6)
    with b.group('PearlTower'):
        hall(b,30,28,'Pearl Tower',BANK,names,('Lulwa','Front desk'),['The pearl on the roof is as big as a house.','Tea is served on floor 24, right below it.'],'marble','wall','plaster_white','aqua','oakw','aquarium',canopy='steel',glow='#ffffff')
        b.box(-31.4,31.4,12.9,14.2,-29.4,29.4,'whiteboard','PodiumRoof'); parapet(b,31.4,29.4,14.2,'whiteboard',1.6); [P(b,s*27.6,z,'F',bush,1.3,y=14.2) for s in(-1,1) for z in(-24,-8,8,24)]
        with b.group('PearlSkin'):
            top=14*(F+1); 
            for y0,y1 in((14,top-.12),): b.cyl(0,(y0+y1)/2,0,2*R,y1-y0,'tower_silver',name='TowerGlass'); b.cyl(0,(y0+top-1.1)/2,0,R*1.1,top-1.1-y0,'char',name='TowerCore',mat='SmoothPlastic',hx='#4b5258')
            for i in range(1,F+3):
                w=2*R+2.6+1.5*math.sin(i*.55); b.cyl(0,14*i-.6,0,w,1.5,'whiteboard',name='PearlRing',nc=1)
                if i<=F and r.random()<.8:
                    a=r.uniform(0,360)
                    with b.at(turn=a): b.box(-5,5,14*i+1.2,14*i+11,-R*.95,-R*.95+.3,'neon','TowerLight',tag='DreamNight',hx='#ffe2b4',**N)
            for i in range(20):
                a=2*math.pi*(i+.5)/20; x,z=(R+.15)*math.cos(a),(R+.15)*math.sin(a); b.cyl(x,(14+top+13)/2,z,.5,top-1,'steel',name='TowerFin',**N)
            w=2*R*math.tan(math.pi/20)+.05                                          # the tea room: a ring of clear glass and a round ceiling
            for i in range(20):
                with b.at(0,top,0,turn=18*i): b.box(-w/2,w/2,-.12,13,-R-.02,-R+.22,'glass_ext','TeaRoomGlass')
            b.cyl(0,top+13.4,0,2*R+.4,.9,'ceiling',name='Slab')
            Y=top+14; b.cyl(0,Y+.2,0,2*R+3,1.6,'whiteboard',name='PearlRing'); b.cyl(0,Y+3,0,20,5,'steel',name='PearlCup'); b.ball(0,Y+23,0,40,'paint_white',name='Pearl',refl=.2); [b.cyl(0,Y+23+h,0,2*math.sqrt(400-h*h)+.7,.5,'neon_blue',name='PearlGlow',tag='DreamNight',**N) for h in(-9,0,9)]; spire(b,Y+42,26,1.4)
        with b.group('PearlTeaRoom'),b.at(0,top,0):
            h=R; octaplate(b,h*.985,-.1,0,'marble','Pearl tea room floor'); octaroom(b,'Pearl tea room',16.5); lifts(b,2,2,BANK,names,4.5,'wall_navy'); b.sign(0,11.3,4.15,15,1.4,'PEARL TEA ROOM',st='navyp',color='#e8f6ff',d=.08)
            for i,a in enumerate((-78,-50,-22,22,50,78)): x,z=17.6*math.sin(math.radians(a)),-17.6*math.cos(math.radians(a)); P(b,x,z,'F' if abs(a)<40 else ('L' if a<0 else 'R'),ctable,2,'aqua','marble',2.8,'brass',i%3)
            P(b,0,-7,'F',roundtable,6,'petal_white','aqua','petal_pink',5); npc(b,-12,1,'F','Reem','Tea master',['White tea, green tea, red tea. Which one are you?','The pearl hums a little when it is windy.'],'#59c3cf'); P(b,15,3,'L',telescope,'Skyline Park'); P(b,-16.5,4,'R',console,5,'oakw')
            for x,z in((-12,-10),(12,-10),(0,-16),(-14,2),(14,2)): b.downlight(x,z)
# ---------------------------------------------------------------- 6 Net Tower
def net(b):
    """dark glass in a white net, with a pool on the roof"""
    b.start=(0,-46); BANK='Net'; names=('L','28'); h=28; F=25   # 25 floors: the roof is on Roblox's 4-stud water grid
    with b.group('NetTower'):
        hall(b,31,31,'Net Tower',BANK,names,('Ziad','Front desk'),['The white net carries the whole tower.','There is a pool on the roof. Yes, really.'],'terrazzo','wall','stone','teal','walnut','sculpture',canopy='whiteboard',glow='#2c3e5c')
        box(b,h,h,14,F,'tower_dark',4,4,None,plate='grey',lights=26,k=20); top=14+14*F
        with b.group('Net'):
            n=6; H=14*F/n; w=2*h/2; o=h+.9
            for t in range(4):
                with b.at(turn=90*t):
                    for i in range(n):
                        for j in range(2):
                            x=-h+w*j; y=14+H*i; b.beam((x,y,-o),(x+w,y+H,-o),1.5,1.1,'whiteboard','NetBeam',up=(0,0,1),nc=1); b.beam((x+w,y,-o-.02),(x,y+H,-o-.02),1.5,1.1,'whiteboard','NetBeam',up=(0,0,1),nc=1)
                    for i in range(n+1): b.box(-o-.5,o+.5,14+H*i-.7,14+H*i+.7,-o-.5,-o+.5,'whiteboard','NetRing',nc=1)
                    b.box(-o-.6,-o+.6,12.9,top+12,-o-.6,-o+.6,'whiteboard','NetPost')
                    b.box(-o,o,top+11.4,top+12.4,-o-.5,-o+.5,'whiteboard','NetRing',nc=1)
        with b.group('RoofPool'),b.at(0,top,0):
            b.room('Roof pool deck',-h+.2,h-.2,-h+.2,h-.2,'deck',holes=()); [b.rail('x',s*(h-.5),-h+.4,h-.4,3.8,0,top='steel') for s in(-1,1)]; [b.rail('z',s*(h-.5),-h+.4,h-.4,3.8,0,top='steel') for s in(-1,1)]
            lifts(b,2,2,BANK,names,14,'wall',10.6); b.box(-10,10,9.6,10.6,13.4,23.2,'whiteboard','LiftRoof')
            P(b,-14,-12,'F',groundpool_up); [P(b,x,-6,'B',lounger,'linen') for x in(3,8)]; P(b,5.5,-10,'F',sunset,'aqua'); P(b,16,-16,'L',juicebar,10,4); P(b,20,4,'L',hottub_up); P(b,-20,16,'F',bush,1.4); npc(b,12,6,'F','Malik','Pool guard',['No running! It is a long way down.','The water is warm. Jump in!'],'#ee8a3c'); P(b,-22,6,'R',lsofa,11,8,'cream','teal')
def hottub_up(b):
    with b.group('RoundTub'): tubround(b)
def tubround(b):
    """a round whirlpool that stands on the deck"""
    b.cyl(0,1.2,0,11,2.4,'walnut',name='TubWall'); b.cyl(0,2.45,0,11.4,.3,'marble',name='TubRim',nc=1); b.cyl(0,2.5,0,9,.34,'pool_tile',name='TubRing',nc=1)
    b.cyl(0,2.7,0,8.8,.1,'water',name='TubWater',nc=1); b.box(-2.9,2.9,1.6,2.6,-2.9,2.9,'water','HotTubWater',nc=1,noq=1,tr=1,light=[14,1]); b.box(-.9,.9,2.6,2.8,4.6,5.4,'steel','TubPanel',nc=1,use='hottub')
    for i in range(6): a=i*math.pi/3; b.seat(3.4*math.cos(a)-.8,3.4*math.cos(a)+.8,1.6,2.2,3.4*math.sin(a)-.8,3.4*math.sin(a)+.8,'pool_tile','TubSeat')
def groundpool_up(b):
    """a pool with a raised wall, steps outside and real water inside: 16 x 16 and 4 deep, so it fits Roblox's water grid"""
    for z0,z1 in((-8.8,-8),(8,8.8)): b.box(-8.8,8.8,0,4.5,z0,z1,'stone','PoolWall'); b.box(-9,9,4.5,4.65,z0-.2,z1+.2,'marble','PoolRim',nc=1)
    for x0,x1 in((-8.8,-8),(8,8.8)): b.box(x0,x1,0,4.5,-8,8,'stone','PoolWall'); b.box(x0-.2,x1+.2,4.5,4.65,-7.8,7.8,'marble','PoolRim',nc=1)
    b.box(-8,8,0,.06,-8,8,'pool_tile','PoolFloor'); [b.box(*q,.06,4.4,*z,'pool_tile','PoolTiles',**N) for q,z in(((-8,-7.94),(-8,8)),((7.94,8),(-8,8)),((-7.94,7.94),(-8,-7.94)),((-7.94,7.94),(7.94,8)))]; b.box(-8,8,0,4,-8,8,'water_deep','PoolWater',nc=1,noq=1,use='water')
    with b.at(8.8,0,0,'R'):
        for i in range(4): b.box(-3,3,0,.9*(i+1),-1.2*(4-i),-1.2*(3-i),'stone','PoolStep')
        for s in(-1,1): b.rod((s*3.2,4.0,-4.6),(s*3.2,7.4,0),.16,'steel','PoolHandrail',**N); b.rod((s*3.2,0,-4.6),(s*3.2,4.0,-4.6),.16,'steel','PoolHandrail',**N); b.rod((s*3.2,3.6,-.1),(s*3.2,7.4,-.1),.16,'steel','PoolHandrail',**N)
# ---------------------------------------------------------------- 7 Golden Hour Tower
def goldtower(b):
    """steps, bronze ribs and a lantern on top, like the towers of a hundred years ago"""
    b.start=(0,-48); BANK='Gold'; names=('L','20')
    with b.group('GoldenHourTower'):
        hall(b,34,30,'Golden Hour Tower',BANK,names,('Farah','Front desk'),['Tonight there is dancing on floor 20.','The lantern on top is lit at sunset.'],'marble_dark','wall_warm','sandstone','cognac','walnut','flowers',canopy='bronze',glow='#ffd79a')
        box(b,34,30,14,10,'tower_gold',8,7,'bronze',.9,1.1,'creamp',lights=14,k=30); box(b,27,24,154,8,'tower_gold',6,5,'bronze',.9,1.1,'creamp',lights=12,k=31); box(b,20,18,266,4,'tower_gold',5,4,'bronze',.9,1.1,'creamp',lights=6,k=32,open_=(0,))
        for y,hx,hz in((154,34,30),(266,27,24),(322,20,18)):
            parapet(b,hx+.9,hz+.9,y,'sandstone',2.6); [b.box(sx*(hx-.2)-1.6,sx*(hx-.2)+1.6,y-1,y+7,sz*(hz-.2)-1.6,sz*(hz-.2)+1.6,'sandstone','CornerStone') for sx in(-1,1) for sz in(-1,1)]; [b.box(sx*(hx-.2)-1,sx*(hx-.2)+1,y+7,y+9,sz*(hz-.2)-1,sz*(hz-.2)+1,'gold','CornerTip',nc=1) for sx in(-1,1) for sz in(-1,1)]
        with b.group('Lantern'):
            for i,(w,h) in enumerate(((14,16),(10,14),(6,12))):
                y=322+sum(q[1] for q in((14,16),(10,14),(6,12))[:i]); b.box(-w+.8,w-.8,y,y+h,-w+.8,w-.8,'neon','LanternGlow',tag='DreamNight',hx='#ffcf7a',nc=1); b.box(-w-.6,w+.6,y+h-1,y+h,-w-.6,w+.6,'sandstone','LanternPlate')
                for t in range(4):
                    with b.at(turn=90*t): [b.box(-w+2*w*k/4-.5,-w+2*w*k/4+.5,y,y+h-1,-w-.3,-w+.7,'bronze','LanternRib',nc=1) for k in range(5)]
            spire(b,364,46,2.2,'gold')
        with b.group('GoldenHall'),b.at(0,266,0):
            b.room('Golden hall',-19.6,19.6,-17.6,17.6,'walnut_floor'); lifts(b,2,2,BANK,names,8.6,'wall_warm'); b.sign(0,11.3,8.25,15,1.4,'GOLDEN HALL',st='walnut',color='#ffd79a',d=.08)
            P(b,0,-6,'F',dancefloor,20,12,4); P(b,-15.5,-4,'R',piano); P(b,16,-6,'L',dj,8); P(b,-14,-14.5,'B',sofa,7,'cream','cognac'); P(b,14,-14.8,'B',sofa,7,'cream','cognac'); npc(b,-13,6,'F','Omar','Dance teacher',['One, two, three. One, two, three.','Step on my feet. Everybody does.'],'#a9683c')
            P(b,0,-6,'F',chandelier,13,2.2,6.4); [b.downlight(x,z) for x,z in((-13,-12),(13,-12),(-14,4),(14,4))]
# ---------------------------------------------------------------- 8 Stack Tower
def blocks(b):
    """six boxes on top of each other, none of them straight"""
    b.start=(0,-46); BANK='Stack'; names=('L','14'); B=[(0,0,30,28,'tower_blue','whiteboard'),(9,-3,26,24,'tower_rose','whiteboard'),(-8,4,28,22,'tower_dark','whiteboard'),(7,-2,25,25,'tower_silver','whiteboard'),(-6,2,23,22,'tower_green','whiteboard')]; y=14
    with b.group('StackTower'):
        hall(b,30,28,'Stack Tower',BANK,names,('Yara','Front desk'),['It looks like it falls over. It does not!','Children: floor 14. Adults too, really.'],'oak','wall','plaster_terra','orange','oakw','model',canopy='charwood')
        for i,(x,z,hx,hz,gl,pl) in enumerate(B):
            n=4 if i!=2 else 5; box(b,hx,hz,y,n,gl,4,4,'whiteboard',1.4,.9,pl,lights=7,k=40+i,cx=x,cz=z,open_=(4,) if i==2 else (),core=True,top=False)
            if i==2: Y=y+14*4; ox,oz=x,z
            y+=14*n
            b.box(x-hx-1,x+hx+1,y-1.1,y+.02,z-hz-1,z+hz+1,'whiteboard','BlockRoof')
            if i<4: 
                nx,nz,mx,mz=B[i+1][:4]; free=[(a,c) for a in(-1,1) for c in(-1,1) if abs(x+a*(hx-3)-nx)>mx+1.5 or abs(z+c*(hz-3)-nz)>mz+1.5]
                for a,c in free: P(b,x+a*(hx-3.2),z+c*(hz-3.2),'F',tree,9,.5,y=y)
        with b.at(B[-1][0],0,B[-1][1]): parapet(b,24,23,y,'whiteboard',2.4); spire(b,y,34,1.4)
        with b.group('PlayLoft'),b.at(ox,Y,oz):
            b.room('Play loft',-27.7,27.7,-21.7,21.7,'rubber_blue'); lifts(b,2,2,BANK,names,10,'wall',x0=8); b.sign(8,11.3,9.65,15,1.4,'PLAY LOFT',st='orange',color='#ffffff',d=.08)
            P(b,-20,-12,'F',slide,6,'yellow'); P(b,-8,-13,'F',trampoline,11); P(b,-20,8,'F',sandpit,11,9); P(b,6,-12,'F',seesaw); P(b,20,-14,'L',arcade,1); P(b,20,-9,'L',arcade,2); P(b,20,-4,'L',arcade,3); P(b,-6,13,'F',ballrack); P(b,24,8,'L',sofa,8,'cream','orange'); npc(b,-2,2,'F','Bubbles','Play helper',['Shoes off, please!','The slide goes swoosh.'],'#f4c542')
            for x,z in((-20,-12),(-8,-12),(6,-12),(20,-10),(-18,8),(22,12)): b.downlight(x,z)
# ---------------------------------------------------------------- 9 Wave House
def wavehouse(b):
    """homes with balconies like waves"""
    b.start=(0,-48); BANK='WaveHouse'; names=('L','12'); F=17
    with b.group('WaveHouse'):
        hall(b,36,24,'Wave House',BANK,names,('Bilal','House keeper'),['Twenty families live here. The show flat is on floor 12.','Your post? In the hall, on the left.'],'terrazzo','wall','plaster_white','aqua','oakw','aquarium',canopy='whiteboard',glow='#2c3e5c',lz=11)
        box(b,34,20,14,F,'tower_blue',7,3,None,plate='whiteboard',lights=26,k=50,open_=(10,),core=True)
        with b.group('Waves'):
            for i in range(1,F+2):
                y=14*i-.6
                for j,x in enumerate((-22,0,22)): d=30+5*math.sin(i*.62+j*1.9); [b.cyl(x,y+.004*j,s*(20-d/2+5.4+2.6*math.sin(i*.62+j*1.9+(0 if s<0 else 2))),d,1.,'whiteboard',name='WavePlate') for s in(-1,1)]
                if i<=F:
                    for j,x in enumerate((-22,0,22)):
                        if (i+j)%3==0: P(b,x+6*math.sin(i),-22.5,'F',bush,.9,y=14*i-.1)
        with b.group('RoofGarden'),b.at(0,14*(F+1),0): parapet(b,34.4,20.4,0,'whiteboard',2.4); [P(b,x,z,'F',tree,h,.7) for x,z,h in((-24,8,12),(20,-6,13),(8,10,11))]; b.box(-10,10,-.1,9,-7,7,'whiteboard','RoofHouse')
        with b.group('ShowFlat'),b.at(0,14*11,0):
            b.room('Show flat',-33.7,33.7,-19.7,19.7,'oak'); lifts(b,2,2,BANK,names,9.6,'wall'); b.sign(0,11.3,9.25,15,1.4,'SHOW FLAT',st='dark',color='#ffffff',d=.08)
            b.wall('z',12,-19.5,8,[(-2,4.4,8.5,'door',dict(st='oakw'))]); b.wall('x',8,12.3,33.5,[(24,4.4,8.5,'door',dict(st='oakw'))])
            P(b,-32.6,-4,'R',kitchen,13,'mint','marble','oakw'); P(b,-23.5,-4,'R',island,7,3,'marble','oakw','aqua'); P(b,-8,-13,'F',dining,3,'aqua','oakw','black'); P(b,-6,3,'F',lsofa,11,8,'cream','aqua'); P(b,-6,-3,'F',coffee); P(b,-22,18.6,'F',books,8,8,'oakw')
            P(b,32,-8,'L',bed,6.4,'sand','aqua'); P(b,32.4,-14,'L',night,'oakw'); P(b,32.4,-2,'L',night,'oakw'); P(b,20,-18,'B',armchair,'aqua'); P(b,29,17.6,'F',vanity,6,2,'oakw'); P(b,32.6,12,'L',toilet); P(b,18,16.2,'F',tub)
            for x,z in((-26,-12),(-14,-6),(0,-12),(4,4),(-24,8),(22,-10),(26,2),(22,14)): b.downlight(x,z)
            npc(b,-14,-16,'F','Mona','Neighbour',['This could be your kitchen!','I hear the sea at night. No, wait, that is the traffic.'],'#59c3cf')
# ---------------------------------------------------------------- 10 Sail Tower
def sail(b):
    """a bent front like a sail in the wind, higher on one side"""
    b.start=(0,-48); BANK='Sail'; names=('L','16'); R=78.; cz=52.; A=[-30+7.5*i for i in range(9)]; H=[20+1.7*i for i in range(8)]
    with b.group('SailTower'):
        hall(b,36,26,'Sail Tower',BANK,names,('Jana','Front desk'),['The wind makes music in the top. Listen!','The restaurant is on floor 16.'],'marble','wall','plaster_white','coral','oakw','wave',canopy='whiteboard',glow='#2c3e5c')
        b.box(-37.4,37.4,12.9,14.2,-27.4,27.4,'whiteboard','PodiumRoof'); r=random.Random(9)
        with b.group('SailSkin'):
            for i in range(8):
                a=A[i]+3.75; n=round(H[i]); w=2*R*math.sin(math.radians(3.75))+.06
                with b.at(0,0,cz,turn=-a):
                    top=14*(n+1); b.box(-w/2,w/2,14.2,top,-R-.14,-R+.14,'tower_silver','TowerGlass'); b.box(-w/2-.3,-w/2+.3,14.2,top+3,-R-1.1,-R+.2,'whiteboard','SailRib',nc=1)
                    if i==7: b.box(w/2-.3,w/2+.3,14.2,top+3,-R-1.1,-R+.2,'whiteboard','SailRib',nc=1)
                    for f in range(1,n+2): b.box(-w/2,w/2,14*f-1.1,14*f-.1,-R-.6,-R+(9 if f==15 else 3.2),'whiteboard','SailPlate',nc=int(f!=15))
                    for f in range(1,n):
                        if r.random()<.3 and f!=15: b.box(-w/2+.8,w/2-.8,14*f+1.2,14*f+11,-R+.9,-R+1.2,'neon','TowerLight',tag='DreamNight',hx='#ffe2b4',**N)
                    x_=0
            # the body behind the sail: blocks that become higher step by step
            for i in range(4): x0=-36+18*i; n=round((H[2*i]+H[2*i+1])/2); z0=-23.4+(2.6 if i in(0,3) else 0); [b.box(x0,x0+18,a_,b_,z0+.4,20,'char','TowerCore',mat='SmoothPlastic',hx='#5a636b') for a_,b_ in((14.2,14*15-1.1),(14*16-.1,14*n))]; b.box(x0,x0+18,14.2,14*n+8,20,21,'whiteboard','SailBack'); [b.box(x0+2.5+6.6*k,x0+2.5+6.6*k+4.4,20,14*n-6,20.98,21.12,'tower_dark','TowerGlass',nc=1) for k in range(2)]
            for s in(-1,1): n=round(H[0] if s<0 else H[7]); b.box(s*36-.5,s*36+.5,14.2,14*n+8,-21,21,'whiteboard','SailSide'); b.box(s*36.4-.2,s*36.4+.2,20,14*n,-12,12,'tower_dark','TowerGlass',nc=1)
            spire(b,14*H[7]+20,60,1.8)
        with b.group('SailRestaurant'),b.at(0,14*15,0):
            b.room('Sail restaurant',-35.4,35.4,-20.5,19.9,'walnut_floor'); lifts(b,2,2,BANK,names,10.4,'wall_clay'); b.box(-35.4,35.4,12.9,13,-20.5,19.9,'ceiling','RoomCeiling'); b.sign(0,11.3,10.05,15,1.4,'SAIL RESTAURANT',st='dark',color='#ffcf9a',d=.08)
            for i,x in enumerate((-29,-19,-9,9,19,29)): P(b,x,-15,'F',ctable,4 if i%2 else 2,'coral','marble',3.2,'brass',i%3)
            for x in(-24,24): P(b,x,-4,'F',roundtable,6,'petal_white','coral','petal_yellow',5)
            P(b,-34.6,9,'R',servery,14,'Grilled fish|Pasta|Salad bowl','Dinner'); P(b,33,8,'L',piano); npc(b,0,-6,'F','Chef Nour','Cook',['Today: fish with lemon and rice.','A table by the window? They are all by the window!'],'#f0806a')
            for x in(-28,-10,10,28): [b.downlight(x,z) for z in(-13,2)]
