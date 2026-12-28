"""Four places out in the land. Star Hill: an observatory with a giant star telescope and a planet hall. Blue Lake Camp: tents, a tree house with a zip line, a long jetty, canoes.
Red Canyon View: a diner, a rope bridge over the canyon, the place where the balloon starts. Grape Hill: a grape farm with a juice press."""
from bits import *
from beasts import goat,rabbit
from bayprops import telescope,rail2,hut,lifebuoy
from vehicles import car,van
from craft import hull,inside,boat
from grand import chandelier
from peak import bulbs_,flagpole_,logs
from valley import tractor
import trip
def barrel(b,x,y,z,t=0,lie=False,s=1.):
    """a wooden barrel with iron rings"""
    with b.at(x,y,z,turn=t):
        if lie: b.cyl(0,1.35*s,0,2.5*s,3.4*s,'oakw','z','Barrel'); b.cyl(0,1.35*s,0,2.75*s,1.9*s,'oakw','z','Barrel'); [b.cyl(0,1.35*s,q*s,2.62*s+(.16*s if abs(q)<1 else 0),.18*s,'dark','z','BarrelRing',**N) for q in(-1.3,-.6,.6,1.3)]
        else: b.cyl(0,1.7*s,0,2.5*s,3.4*s,'oakw',name='Barrel'); b.cyl(0,1.7*s,0,2.75*s,1.9*s,'oakw',name='Barrel'); [b.cyl(0,(1.7+q)*s,0,2.62*s+(.16*s if abs(q)<1 else 0),.18*s,'dark',name='BarrelRing',**N) for q in(-1.3,-.6,.6,1.3)]
# --- Star Hill -----------------------------------------------------------------------------------------------
OY=112; OPAD=(-905,-745,-2330,-2190,OY)
def star(b):
    b.start=(-780,-2246); T=Town(b,'Observatory',OPAD,seed=51,pave='stone',walk=7); r=T.r
    T.street('x',-2246,30,-808,-745,lines=False); T.yard(-836,-796,-2276,-2216); T.lawn(-905,-745,-2330,-2190); T.square(-852,-836,-2262,-2230,'paving','Plaza'); T.keep+=[(-842,-790,-2282,-2210)]
    path(T,[(-846,-2230),(-846,-2214),(-862,-2206),(-884,-2206)],7,'stone'); path(T,[(-846,-2262),(-838,-2290),(-820,-2304)],6,'stone')
    T.build(trees=0,lamps=48,signals=False,zebras=False,lampfn=lampstep,puddles=False)
    with b.group('StarTerrace'),b.at(-880,-.1,-2204): b.cyl(0,.1,0,26,.2,'deck',name='StarFloor'); [P(b,8*math.cos(a),8*math.sin(a),f,telescope,w,y=.2) for a,f,w in((0,'R','The stars'),(math.pi/2,'B','The snowy mountains'),(math.pi,'L','Dream Peak'))]; b.cyl(0,.25,0,7,.2,'navyp',name='StarRing',**N); [b.box(-.22,.22,.36,.4,-3.2,3.2,'gold','CompassArm',R=None,**N) if False else b.add([0,.38,0],[.3,.06,6.4],'gold',R=turn3(0,q,0),name='CompassArm',**N) for q in(0,45,90,135)]
    with b.group('Picnic'): [P(b,x,z,'F',picnic,y=-.3) for x,z in((-816,-2308),(-832,-2312))]; P(b,-800,-2312,'F',campfire,6,6.5,y=-.3)
    with b.group('Cars'):
        for i,(k,p) in enumerate((('hatch','paint_blue'),('suv','paint_white'))):
            with b.at(-829,-.6,-2268+13*i+(26 if i else 0),'R'): car(b,k,p,'cream')
    npc(b,-874,-2200,'L','Stella','Star guide',['That bright one? A planet. It does not blink.','Make a wish. But quietly, so that it hears you.'],'#4a4f8a',y=.1); P(b,-792,-2266,'F',signpost,(('Star hall',270),('Star terrace',300),('Skyline City',90)),y=-.1); P(b,-770,-2226,'B',welcome,'STAR HILL','the sky is open',26,y=-.32); P(b,-842,-2284,'R',bikerack_)
    for i in range(34):
        x,z=r.uniform(-900,-750),r.uniform(-2326,-2194)
        if any(q[0]-6<x<q[1]+6 and q[2]-6<z<q[3]+6 for q in T.keep+[(-906,-848,-2300,-2214),(-852,-836,-2268,-2224),(-812,-745,-2268,-2224),(-898,-862,-2218,-2190),(-840,-792,-2322,-2300)]): continue
        T.plant(('Pine1','Birch1','Pine2','Bush1','Flowers1')[i%5],x,z)
    T.places=[('Star Terrace','STARS',-862,-2208,(-894,-866,-2218,-2192),'#7a83c9')]; T.save()
def bikerack_(b): S.bikerack(b,('blue','red'))
def planetball(b,x,y,z,d,c,ring=None,rope=0): b.ball(x,y,z,d,c,name='Planet',nc=1); b.cyl(x,y,z,d*2,.12,ring,name='PlanetRing',**N) if ring else None; b.rod((x,y+d/2,z),(x,y+d/2+rope,z),.05,'dark','PlanetRope',**N) if rope else None
def dome(b,R,y,st,n=24,B=(0,20,40,60,78),slit=3,t=.5):
    """a round roof of metal plates with a gap for the telescope (the gap looks to -Z)"""
    for p,q in zip(B,B[1:]):
        a0,a1=math.radians(p),math.radians(q); w=2*R*math.cos(a0)*math.tan(math.pi/n)+.08
        for i in range(n):
            a=360*i/n; v=(a+180)%360-180
            if abs(v)<slit*180/n: continue
            with b.at(0,y,0,turn=a): b.slope(-w/2,w/2,-R*math.cos(a0),R*math.sin(a0),-R*math.cos(a1),R*math.sin(a1),t,st,'DomePlate',nc=1,hx=('#eef1f4','#e4e8ec')[i%2])
    b.cyl(0,y+R*math.sin(math.radians(B[-1]))+.1,1.4,2*R*math.cos(math.radians(B[-1]))+.6,.6,st,name='DomeTop',nc=1)
def bigscope(b):
    """the giant star telescope on its fork: only glass and mirrors, for looking at stars"""
    with b.group('GiantTelescope'):
        b.cyl(0,.6,0,11,1.2,'zinc_dark',name='ScopeBase'); b.cyl(0,1.5,0,9,.7,'yellow',name='ScopeRing'); [b.box(s*3.6-.7,s*3.6+.7,1.8,9.4,-1.6,1.6,'white','ScopeFork') for s in(-1,1)]; b.cyl(0,8.4,0,2.6,9.2,'zinc_dark','x','ScopeAxle',nc=1)
        a=math.radians(38); f=(0,math.sin(a),-math.cos(a)); at=lambda q:(0,8.4+q*f[1],q*f[2])
        for u,v,d,c in((-6.5,-5.4,5.6,'navyp'),(-5.4,2.4,5.0,'whiteboard'),(2.4,3.4,5.4,'aqua'),(3.4,12.2,4.6,'whiteboard'),(12.2,13.2,5.0,'navyp')): b.rod(at(u),at(v),d,c,'ScopeTube')
        b.rod(at(13.2),at(13.3),4.2,'glass_ext','ScopeLens',hx='#33506e',**N); b.rod(at(-7.6),at(-6.5),1.5,'dark','ScopeEye',nc=1); b.rod((3.0,8.4-3.4*f[1]*-1,3.4*f[2]*-1) if False else (2.9,6.6,2.2),(2.9,12.5,-5.4),.9,'dark','ScopeFinder',**N)
        e=at(-8.6); b.box(-1.2,1.2,e[1]-1.4,e[1]+1.4,e[2]-1,e[2]+1,'dark','ScopeSeat',nc=1,tr=1,use='telescope',ua=dict(What='The stars',Reach=11)); b.box(-1.8,1.8,0,1.6,7.0,10.2,'zinc_dark','ScopeStep'); [b.box(-1.8,1.8,0,.8,10.2,11.6,'zinc_dark','ScopeStep')]
def observatory(b):
    """the star hall: planets that hang from the ceiling, a small star cinema, a round tower room with the giant telescope"""
    b.start=(0,-8); w,d=64,40; W=dict(sto='white',sti='wall',fr='black')
    with b.group('Observatory'):
        hole=(10.6,16.8,13.0,26.4)
        b.shell(-w/2,w/2,0,d,[(-20,10,10.2,'win',dict(sill=1.4,div=3)),(0,9,10.6,'glass'),(20,10,10.2,'win',dict(sill=1.4,div=3))],[(0,10,10.2,'win',dict(sill=2,div=3))],[],[(8,8,10.2,'win',dict(sill=2,div=2))],**W)
        b.room('Planet hall',-11.7,w/2-.4,.4,d-.4,'marble_dark'); b.room('Star cinema',-w/2+.4,-12.3,.4,d-.4,'carpet_navy'); b.wall('z',-12,.5,d-.5,[(9,6,9.4,'door',dict(st='navyp'))],st='wall_navy'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,[hole],top=14,st='wall_navy')
        with b.at(11,0,13.2): b.stairs(5.4,14,.94,1,'zinc_dark','LR')
        # planets on ropes: small ones near the lamp in the middle
        with b.at(3,0,17):
            b.ball(0,9.6,0,3.4,'neon_amber',name='SunBall',nc=1,light=[34,1.4]); b.rod((0,11.2,0),(0,13.1,0),.08,'dark','PlanetRope',**N)
            for x,y,z,s,c,g in((3.4,9.4,-1,.7,'clay',None),(-4.6,10,1.6,1.1,'petal_yellow',None),(5.6,9.0,4.2,1.2,'blue',None),(-7,9.4,-4,.9,'red',None),(1,9.8,-9,2.4,'sand',None),(9.4,9.8,-6.4,2.0,'mustard','sand'),(-6,9.0,10,1.5,'sky',None),(7,9.4,12.4,1.4,'navy',None)): planetball(b,x,y,z,s,c,g,13.1-y-s/2)
        P(b,23,25,'F',reception,10,'navy','marble','STAR HILL','neon_blue'); npc(b,23,27,'F','Professor Nova','Star researcher',['Up the stairs is the giant eye. It can see yesterday!','A year on the little red planet has 687 days. Think of the birthdays.'],'#2c3e5c'); P(b,-6,34,'F',globe,1.2,4);
        with b.at(26,0,8): b.box(-3,3,0,2.6,-2,2,'dark','StoneCase'); b.box(-2.9,2.9,2.6,5.6,-1.9,1.9,'glass','CaseGlass',nc=1); b.oval(0,3.4,0,2.6,1.6,1.8,'charwood','SkyStone',hx='#4b4643'); b.sign(0,1.6,-2.02,4.6,1.2,'A STONE THAT FELL\nFROM THE SKY',st='navyp',color='#ffffff',d=.05)
        P(b,-11.4,24,'R',noticeboard,8,4,4.6,2); P(b,-3,d-.6,'F',art,8,5,('navy','petal_yellow','coral')); [b.downlight(x,z,13,18,.6) for x in(-4,14,26) for z in(6,)]
        # the star cinema: lie back and look at the ceiling
        with b.group('StarCinema'):
            r=random.Random(4); [b.ball(r.uniform(-31,-13),r.uniform(12.2,12.9),r.uniform(1,39),r.choice((.14,.18,.26)),'neon_white',name='CeilingStar',**N) for i in range(70)]; b.cyl(-22,1.2,20,3.4,2.4,'dark',name='StarProjector'); b.ball(-22,3.4,20,2.6,'zinc_dark',name='StarProjector',nc=1); [b.ball(-22+1.2*math.cos(i*1.05),3.4+.5*(i%3-1),20+1.2*math.sin(i*1.05),.3,'neon_blue',name='ProjectorEye',**N) for i in range(6)]; b.ball(-22,4.9,20,.4,'neon_blue',name='LampGlow',nc=1,light=[26,.7])
            for i in range(10):
                a=i*36+18;
                with b.at(-22,0,20,turn=a): b.box(-1.3,1.3,.5,1.3,-9.4,-6.4,'navy','StarSeat'); b.slope(-1.3,1.3,-9.4,1.2,-11.4,3.2,.5,'navy','StarSeatBack',nc=1); b.box(-1.1,1.1,0,.5,-9.2,-6.8,'dark','StarSeatFoot');
                with b.at(-22,0,20,turn=a),b.at(0,0,-7.9,'B'): b.seat(-1.1,1.1,1.28,1.42,-1,1,'navy')
            P(b,-22,d-.6,'F',tv,12,'navyp','wall_navy')
        b.sign(0,12.4,-.1,26,2.0,'STAR HILL OBSERVATORY',st='black',color='#9fd0ff',d=.16)
        # the round tower room with the dome
        with b.at(4,14,20):
            R=17.6; n=24; w_=2*R*math.tan(math.pi/n)+.06
            b.cyl(0,-.05,0,2*R,.1,'rubber_blue',name='DomeFloorRing') if False else None
            for z0,z1 in((-16,-12),(-12,-8),(-8,-4),(-4,0),(0,4),(4,8),(8,12),(12,16)):
                h=math.sqrt(R*R-max(abs(z0),abs(z1))**2)
                for q in b.cut([-h,h,z0,z1],[(hole[0]-4,hole[1]-4,hole[2]-20,hole[3]-20)]): b.box(q[0],q[1],-.1,0,q[2],q[3],'rubber_blue','Dome floor')
            for i in range(n):
                a=360*i/n; v=(a+180)%360-180
                with b.at(0,0,0,turn=a): b.box(-w_/2,w_/2,0,7.6,-R-.5,-R,'white','DomeWall'); b.box(-w_/2,w_/2,7.6,8.3,-R-.7,-R+.1,'zinc_dark','DomeTrack',nc=1); b.box(-w_/2,w_/2,3.0,6.4,-R-.52,-R+.02,'glass_ext','DomeWindow',**N) if i%4==2 else None
            with b.at(0,0,0,turn=20): dome(b,R+.1,8.3,'whiteboard',n); P(b,0,0,'F',bigscope)
            b.rail('z',hole[0]-4.15,hole[2]-20,hole[3]-20); b.rail('z',hole[1]-3.85,hole[2]-20,hole[3]-20); b.rail('x',hole[2]-20.15,hole[0]-4,hole[1]-4); P(b,-13,-6,'R',workdesk,'white','navy'); P(b,-14.4,5,'R',lambda k:whiteb(k)); [b.cyl(x,.05,z,1.2,.1,'neon_red',name='FloorLamp',nc=1,light=[16,.5]) for x,z in((-9,-11),(9,-11),(-9,11))]
            b.rooms.append(dict(n='/'.join(b.path+['Dome room']),x=sorted((b.pt(-12,0,0)[0],b.pt(12,0,0)[0])),z=sorted((b.pt(0,0,-12)[2],b.pt(0,0,12)[2])),y=b.pt(0,0,0)[1],area=576))
        cut=[(4-R-.6,4+R+.6,20-R-.6,20+R+.6)]; [b.box(q[0],q[1],13.9,14.6,q[2],q[3],'concrete','RoofDeck') for q in b.cut([-w/2-.3,w/2+.3,-.3,d+.3],cut)]; [b.box(*q,13.9,15.6,*z,'white','RoofEdge',nc=1) for q,z in(((-w/2-.5,w/2+.5),(-.5,.1)),((-w/2-.5,w/2+.5),(d-.1,d+.5)),((-w/2-.5,-w/2+.1),(0,d)),((w/2-.1,w/2+.5),(0,d)))]
def whiteb(b): b.box(-4,4,2.6,7.4,-.1,.1,'whiteboard','Board',nc=1); b.box(-4.2,4.2,2.4,2.6,-.4,.1,'zinc','BoardTray',nc=1); [b.box(s*3.6-.1,s*3.6+.1,0,2.6,-.1,.1,'zinc','BoardLeg',nc=1) for s in(-1,1)]; [b.ball(-3+1.1*i,5+.9*math.sin(i*1.3),-.14,.24,'navy',name='BoardStar',**N) for i in range(6)]; [b.beam((-3+1.1*i,5+.9*math.sin(i*1.3),-.13),(-1.9+1.1*i,5+.9*math.sin((i+1)*1.3),-.13),.06,.03,'coral','BoardLine',up=(0,0,1),**N) for i in range(5)]
# --- Blue Lake Camp ------------------------------------------------------------------------------------------
LY=4; LPAD=(-1180,-940,-1190,-1050,LY)
def camptent(b,c='coral',c2='cream'):
    """a camping tent for two: a soft roof on poles, open at the front, sleeping bags and a lamp inside"""
    w,d,h=9,11,6.6
    with b.group('CampTent'):
        b.box(-w/2,w/2,-.1,.12,0,d,'dark','TentFloor')
        for s in(-1,1):
            b.quad((0,h,-.8),(s*(w/2+.2),0,.2),(s*(w/2+.2),0,d),(0,h,d-.6),c,.1,'TentRoof',mat='Fabric'); b.quad((0,h+.14,2.2),(s*(w*.27),h*.48,2.2),(s*(w*.27),h*.48,d-2.4),(0,h+.14,d-2.4),c2,.08,'TentFly',mat='Fabric',nc=1); b.tri((s*.3,h-.3,-.3),(s*w/2,.05,.1),(s*(w/2-1.5),.05,-.2),c2,.08,'TentDoor',mat='Fabric'); [b.rod((s*(w/2+.1),.4,z),(s*(w/2+2),0,z),.06,'rope','TentRope',**N) for z in(.6,d-.6)]
        b.tri((0,h,d-.6),(-w/2-.2,0,d),(w/2+.2,0,d),c,.1,'TentBack',mat='Fabric'); b.rod((0,0,-.6),(0,h,-.7),.16,'steel','TentPole',nc=1); b.rod((0,h,-.8),(0,h,d-.5),.14,'steel','TentPole',**N)
        for s,q in((-1,'teal'),(1,'mustard')): b.box(s*1.9-1.4,s*1.9+1.4,.12,.75,2.6,9.2,q,'Mattress',nc=1,mat='Fabric',use='bed',ua=dict(Wide=False,What='Sleeping bag')); b.oval(s*1.9,1.0,8.6,2.2,.8,1.3,'cream','Pillow'); b.box(s*1.9-1.42,s*1.9+1.42,.74,.86,2.6,6.6,q,'BagTop',nc=1,mat='Fabric',hx=tint(STY[q]['hex'],.86))
        b.rod((0,h-.2,4),(0,h-1.3,4),.05,'dark','LampRope',**N); b.box(-.3,.3,h-2.2,h-1.3,3.7,4.3,'neon',name='Shade',nc=1,light=[14,.8],use='lamp')
def canoe(b,c='coral',name='Canoe'):
    """a canoe for two with a paddle"""
    T=[(-7,.06,1.75,.05,1.0,.72),(-5.2,.9,1.3,.5,.1,-.2),(-2.5,1.45,1.0,1.0,-.25,-.42),(0,1.6,.95,1.15,-.3,-.45),(2.5,1.45,1.0,1.0,-.25,-.42),(5.2,.9,1.3,.5,.1,-.2),(7,.06,1.75,.05,1.0,.72)]
    with b.group('Boat'):
        b.box(-1.3,1.3,-.5,1.0,-6.4,6.4,'dark','Chassis',tr=1,tag='DreamCar',ua=dict(Title=name,TopSpeed=26,Wheelbase=10,Boat=True,Low=.5)); hull(b,T,c,'cream',c,'oakw',.12,.24,.18,.6,.2); [b.beam((-w,.98,z),(w,.98,z),.24,.12,'oakw','Thwart',nc=1) for z,w in((-3.4,1.3),(0,1.5),(3.4,1.3))]
        for z,q in((2.2,'drive'),(-2.2,1)): b.box(-1.1,1.1,.45,.62,z-.7,z+.7,'oakw','CanoeSeat',nc=1); b.box(-1,1,.62,.72,z-.7,z+.7,'dark','DriverSeat' if q=='drive' else 'Seat',seat=q,nc=1,tr=1)
        b.rod((-1.9,1.5,2.6),(1.7,1.2,-.4),.14,'oakw','Paddle',nc=1); [b.oval(x,y,z,.9,.12,1.5,'oakw','PaddleBlade',R=turn3(0,130,0)) for x,y,z in((-2.3,1.53,2.95),(2.1,1.17,-.75))]; b.box(-.7,.7,-.2,.5,3.9,5.1,'teal','DryBag',nc=1)
def treehouse(b):
    """a house in a big old tree: a ladder, a deck with a rail, a hut with two bunks, and the start of the zip line"""
    H=17; r=random.Random(12)
    with b.group('TreeHouse'):
        b.cyl(0,H/2+4,0,5,H+8,'trunk',name='BigTrunk'); [b.rod((1.6*math.cos(a),1.2,1.6*math.sin(a)),(4.4*math.cos(a),-.8,4.4*math.sin(a)),1.9,'trunk','Root',nc=1) for a in(.3,1.6,2.9,4.1,5.3)]; [b.rod((0,H+3,0),(9*math.cos(a),H+15+2*math.sin(a*3),9*math.sin(a)),1.5,'trunk','Branch',nc=1) for a in(.5,1.8,3.1,4.4,5.6)]
        for i in range(26): a=i*2.39996; R=12.5*math.sqrt((i+.5)/26); b.oval(R*math.cos(a),H+20-R*R*.045+r.uniform(-1.5,1.5),R*math.sin(a),r.uniform(7.5,10.5),r.uniform(5,7),r.uniform(7.5,10.5),'leaf','Leaves',hx=r.choice(('#5c8f45','#6a9f50','#4f8240','#77a958')),noq=1)
        for q in b.cut([-9,9,-9,9],[(-9,-5.4,4.6,8.2)]): b.box(q[0],q[1],H-.8,H,q[2],q[3],'deck','TreeDeck')
        [b.beam((2*sx,H-9,2*sz),(8*sx,H-.8,8*sz),.7,.7,'oakw','DeckBrace',nc=1) for sx in(-1,1) for sz in(-1,1)]; b.truss(-7.2,8.6,-.2,H+3.6,'oakw')
        rail2(b,'x',-8.8,-8.8,-2.6,H,3.4,'oakw',6,'oakw'); rail2(b,'x',-8.8,2.6,8.8,H,3.4,'oakw',6,'oakw'); rail2(b,'z',-8.8,-8.8,4.4,H,3.4,'oakw',6,'oakw'); rail2(b,'z',8.8,-8.8,8.8,H,3.4,'oakw',6,'oakw'); rail2(b,'x',8.8,-5.2,8.8,H,3.4,'oakw',6,'oakw')
        # the hut sits on the right side of the trunk
        with b.at(5.4,H,3.6): b.box(-3.2,3.2,0,7,4.2,4.6,'walnut_floor','HutWall'); b.box(2.8,3.2,0,7,-3.6,4.2,'walnut_floor','HutWall'); b.box(-3.2,-2.8,0,7,.6,4.2,'walnut_floor','HutWall'); [b.box(*q,0,7,-4,-3.6,'walnut_floor','HutWall') for q in((-3.2,-2.0),(1.8,3.2))]; b.box(-2.0,1.8,6.2,7,-4,-3.6,'walnut_floor','HutWall'); b.gable(-3.6,3.6,-4.2,4.8,7,3,'roof_brown','walnut_floor',.8,.4); b.box(-2.6,2.6,.1,1.1,1.6,4.1,'teal','Mattress',nc=1,mat='Fabric',use='bed',ua=dict(Wide=False,What='Tree bunk')); b.oval(-1.7,1.4,3.0,1.3,.7,1.8,'cream','Pillow'); b.box(-.35,.35,5.0,5.9,-.35,.35,'neon',name='Shade',nc=1,light=[16,.9],use='lamp'); b.rod((0,5.9,0),(0,7.6,0),.05,'dark','LampRope',**N)
        b.sign(-5.6,H+5.6,-8.7,5.6,1.5,'ZIP LINE',st='coral',color='#ffffff',d=.14); [b.box(-5.6+q*2.4-.15,-5.6+q*2.4+.15,H,H+6.4,-8.75,-8.5,'oakw','SignPost',nc=1) for q in(-1,1)]
def zip_(b,A,C,y0,name):
    """a steel rope from A down to C (x, y, z), a handle to hold on to. y0: the floor where you start"""
    [b.box(A[0]+q*2.6-.25,A[0]+q*2.6+.25,y0,A[1]+.6,A[2]-.25,A[2]+.25,'oakw','ZipPost') for q in(-1,1)]; b.box(A[0]-2.9,A[0]+2.9,A[1]-.1,A[1]+.7,A[2]-.4,A[2]+.4,'oakw','ZipBeam',nc=1); b.rod(A,C,.16,'steel','ZipRope',nc=1); u=[C[i]-A[i] for i in range(3)]; L=math.dist(A,C)
    g=(A[0]+u[0]/L*1.4,A[1]-2.4,A[2]+u[2]/L*1.4); b.box(g[0]-.7,g[0]+.7,g[1]-.15,g[1]+.15,g[2]-.15,g[2]+.15,'coral','ZipGrip',nc=1,use='slide',ua=dict(Path=trip.text([(0,round(A[1]+u[1]/L*1.4-3.4-g[1],2),0),(round(C[0]-g[0]-u[0]/L*3,2),round(C[1]-3.6-g[1],2),round(C[2]-g[2]-u[2]/L*3,2))]),Speed=44,Hang=True,What='Zip line',Do=name,Reach=9)); b.rod((g[0],g[1],g[2]),(g[0],A[1],g[2]),.1,'dark','ZipStrap',**N)
def lake(b):
    b.start=(-980,-1120); T=Town(b,'LakeCamp',LPAD,seed=52,pave='sandstone',walk=6); r=T.r
    T.street('x',-1120,26,-1004,-940,lines=False); T.yard(-1040,-1004,-1144,-1092); T.lawn(-1180,-940,-1190,-1050); T.keep+=[(-1046,-1000,-1150,-1086)]
    path(T,[(-1040,-1118),(-1070,-1118),(-1100,-1130),(-1130,-1124),(-1156,-1104)],7,'sandstone'); path(T,[(-1078,-1120),(-1084,-1150),(-1088,-1189)],7,'sandstone')
    T.build(trees=0,lamps=48,signals=False,zebras=False,kerb=False,lampfn=lampstep,puddles=False)
    with b.group('Tents'):
        P(b,-1112,-1088,'F',campfire,8,7,y=-.3)
        for i,(x,z,t,c,c2) in enumerate(((-1140,-1070,-35,'coral','cream'),(-1118,-1060,-10,'teal','petal_yellow'),(-1094,-1062,20,'mustard','cream'),(-1146,-1146,-120,'sage','cream'),(-1142,-1170,-70,'sky','whiteboard'))):
            with b.at(x,-.3,z,turn=t): camptent(b,c,c2)
        P(b,-1160,-1084,'F',treehouse,y=-.3)
    with b.group('CampKitchen'): P(b,-1064,-1078,'F',hut,14,9,'CAMP KITCHEN','Pancakes|Soup|Hot chocolate|Grilled corn|Apple','Camp kitchen','green',('Finn','Camp cook',['Pancakes at sunrise. And at noon. And now.','The bear ate my spoon. It was a very small bear. Maybe a squirrel.'],'#5f8a5a'),y=-.3); [P(b,x,z,'F',picnic,y=-.3) for x,z in((-1074,-1098),(-1058,-1096))]; P(b,-1044,-1072,'F',bbq,y=-.3)
    with b.group('Hammocks'): P(b,-1016,-1068,'F',hammock_,y=-.3); P(b,-994,-1072,'F',hammock_,y=-.3)
    with b.group('Cars'):
        with b.at(-1026,-.6,-1106,'R'): van(b,'paint_white','teal','HAPPY CAMPER','Camper Van')
        with b.at(-1026,-.6,-1130,'R'): car(b,'pickup','paint_green','cream')
    # the shore: a boat house, a long jetty, canoes, a diving deck
    with b.group('BoatHouse'),b.at(-1052,-.3,-1186,'B'): b.box(-12,12,0,10,11.4,12,'walnut_floor','HutWall') if False else None; b.box(-11,11,-.4,.2,0,14,'deck','BoatFloor'); [b.box(*sorted((s*11,s*10.4)),0,9.6,0,14,'walnut_floor','HutWall') for s in(-1,1)]; b.box(-11,11,0,9.6,13.4,14,'walnut_floor','HutWall'); b.gable(-11.2,11.2,-.6,14.4,9.6,5,'roof_blue','walnut_floor',1.4); b.sign(0,10.6,-.7,16,1.8,'BOAT HOUSE',st='navyp',color='#ffffff',d=.14); [b.box(-10,10,y,y+.3,9.6,13.2,'oakw','BoatShelf',nc=1) for y in(3.2,6.4)]; [b.oval(-5+10*i,y+1.1,11.4,8.6,1.9,2.4,c,'ShelfBoat') for i,y,c in((0,.3,'coral'),(1,3.5,'teal'),(0,6.7,'mustard'))]; [P(b,-9.8,2+3*i,'R',lambda k:k.oval(0,1.4,0,1.2,2.4,.7,'orange','LifeVest')) for i in range(3)]; npc(b,5,4,'F','Captain Lili','Boat keeper',['Canoes are at the jetty. Paddle, do not splash. All right, splash a little.','The lake is as deep as four of me.'],'#2f6f8f',y=.2)
    y0=-LY-.6
    with b.group('LakeJetty'):
        X=-1092; b.box(X-4,X+4,y0-.4,y0,-1316,-1232,'deck','JettyDeck'); b.box(X-14,X+14,y0-.4,y0,-1328,-1316,'deck','JettyDeck'); [b.cyl(X+q,y0-5,z,.8,13 if q in(-14,14) else 12,'trunk',name='JettyPost') for q,z in[(s*3.8,z) for s in(-1,1) for z in(-1300,-1284,-1268,-1252,-1238)]+[(s*13.6,z) for s in(-1,1) for z in(-1327,-1317)]]; [b.rod((X+s*3.8,y0+.9,-1238),(X+s*3.8,y0+.9,-1300),.12,'rope','JettyRope',**N) for s in(-1,1)]
        P(b,X-10,-1326,'F',telescope,'The other shore',y=y0); P(b,X,-1319,'F',parkbench,y=y0); P(b,X+3.4,-1262,'R',lifebuoy,y=y0)
        for s in(-1,1): b.rod((X+s*9,y0+.2,-1326),(X+s*10.6,y0+6,-1333),.18,'oakw','FishingRod',nc=1,use='fishing'); b.rod((X+s*10.6,y0+6,-1333),(X+s*11,-LY-4.1,-1336),.05,'white','FishingLine',**N); b.ball(X+s*11,-LY-4.0,-1336,.7,'red',name='Float',nc=1); b.box(X+s*7-.8,X+s*7+.8,y0,y0+1.4,-1326,-1324.4,'teal','BaitBox',nc=1)
        b.truss(X+4.6,-1290,-LY-9,y0+3.4,'steel')
        for i,(x,z,c) in enumerate(((X-8,-1279,'coral'),(X-8,-1298,'petal_yellow'),(X+9,-1277,'teal'))):
            with b.at(x,-2*LY,z): canoe(b,c)
        with b.at(X+10,-2*LY,-1302): boat(b,'jet','paint_white','aqua')
    with b.group('SwimDeck'):                                             # a floating deck with a small slide
        x,z=-1150,-1322; b.box(x-9,x+9,-2*LY-.6,-2*LY+.9,z-9,z+9,'deck','FloatDeck'); [b.cyl(x+q*7.6,-2*LY-.5,z,2.2,17,'blue','z','FloatTank',nc=1) for q in(-1,1)]; b.truss(x+9.6,z,-2*LY-6,-2*LY+3,'steel'); b.box(x-4,x+4,-2*LY+7.4,-2*LY+8,z+1,z+8,'oakw','DiveDeck'); [b.box(x+q*3.7-.25,x+q*3.7+.25,-2*LY+.9,-2*LY+7.4,z+v-.25,z+v+.25,'oakw','DivePost') for q in(-1,1) for v in(1.4,7.6)]; b.truss(x+4.6,z+4.4,-2*LY+.9,-2*LY+11,'oakw'); b.box(x-1.2,x+1.2,-2*LY+8,-2*LY+8.3,z-5.5,z+3,'sky','DiveBoard'); [b.rail('z',x+q*3.85,z+1.2,z+(7.8 if q<0 else 3),3,-2*LY+8) for q in(-1,1)]; b.rail('x',z+7.85,x-3.7,x+3.7,3,-2*LY+8)
    zip_(b,(-1165.6,17+7.4-.3,-1093.6),(-1099,-LY+7.2,-1230),17-.3,'Ride to the lake')
    with b.group('ZipEnd'): [b.box(-1099+q*2.6-.3,-1099+q*2.6+.3,-7,-LY+7.6,-1230.3,-1229.7,'oakw','ZipPost') for q in(-1,1)]; b.box(-1102,-1096,-LY+7,-LY+7.6,-1230.4,-1229.6,'oakw','ZipBeam',nc=1)
    with b.group('Signs'): P(b,-998,-1098,'R',signpost,(('Lake',0),('Tents',270),('Tree house',250),('Skyline City',90)),y=-.1); P(b,-966,-1098,'F',welcome,'BLUE LAKE','camp, swim, look at stars',28,y=-.32)
    with b.group('People'): [npc(b,x,z,f,n,ro,l,c,y=-.3) for x,z,f,n,ro,l,c in((-1124,-1104,'B','Ranger Sam','Camp ranger',['Marshmallows on a stick, not on the ranger.','At night you hear the lake. It says: shhh.'],'#7a8a4a'),(-1080,-1104,'L','Yuki','Camper',['I counted eleven frogs. One of them counted me.'],'#e88aa8'))]
    for i in range(64):
        x,z=r.uniform(-1176,-944),r.uniform(-1186,-1054)
        if any(q[0]-5<x<q[1]+5 and q[2]-5<z<q[3]+5 for q in T.keep+[(-1152,-1034,-1112,-1050),(-1156,-1128,-1184,-1136),(-1066,-1038,-1190,-1164),(-1176,-1140,-1104,-1066),(-1010,-940,-1140,-1100),(-1026,-984,-1080,-1062),(-984,-950,-1106,-1090)]): continue
        T.plant(('Pine1','Pine2','Birch1','Fern1','Pine3','Mushrooms1')[i%6],x,z)
    T.places=[('Camp Fire','CAMP',-1096,-1106,(-1150,-1080,-1110,-1056),'#a5d48a'),('Tree House','TREE HOUSE',-1160,-1106,(-1172,-1150,-1096,-1076),'#7fb56a'),('Lake Jetty','JETTY',-1092,-1204,(-1100,-1084,-1330,-1232),'#d8b98a')]
    T.save()
def hammock_(b):
    """a hammock between two posts"""
    with b.group('Hammock'):
        [b.rod((s*6,0,0),(s*6.6,6.6,0),.5,'trunk','HammockPost') for s in(-1,1)]; [b.rod((s*6.4,5.4,0),(s*3.4,3.0,q),.08,'rope','HammockRope',**N) for s in(-1,1) for q in(-1.2,0,1.2)]
        for u,v in(((-3.4,3.0),(-1.7,2.2)),((-1.7,2.2),(0,1.95)),((0,1.95),(1.7,2.2)),((1.7,2.2),(3.4,3.0))): b.quad((u[0],u[1],-1.3),(v[0],v[1],-1.3),(v[0],v[1],1.3),(u[0],u[1],1.3),('coral','cream')[int(abs(u[0]*10))%2],.12,'HammockCloth',mat='Fabric',nc=1)
        b.box(-1,1,2.0,2.12,-1,1,'coral','Seat',seat=1,nc=1,tr=1)
# --- Red Canyon View -----------------------------------------------------------------------------------------
CY=152; CPAD=(-2200,-2060,-280,-190,CY)
BR0,BR1=(-2262,-235),(-2462,-235)
def ropebridge(b):
    """a foot bridge of ropes and planks over the red canyon, 200 studs long"""
    L=BR0[0]-BR1[0]; a0=wh(*BR0)-CY+.7; a1=wh(*BR1)-CY+.7; Z=BR0[1]; h=lambda t:a0+(a1-a0)*t-15*4*t*(1-t); n=74
    with b.group('RopeBridge'):
        for i in range(n):
            t=(i+.5)/n; x=BR0[0]-L*t; s=(h(t+.004)-h(t-.004))/(.008*L); A=math.degrees(math.atan(s)); b.add([x,h(t),Z],[L/n+.02,.34,6.4],'oakw',R=turn3(0,0,-A),name='BridgePlank',hx=('#a98357','#b48d5f','#9c784f')[i%3])
        m=20
        for q in(-1,1):
            for i in range(m):
                t,u=i/m,(i+1)/m; p,v=(BR0[0]-L*t,h(t),Z+q*3.3),(BR0[0]-L*u,h(u),Z+q*3.3); b.rod((p[0],p[1]+3.8,p[2]),(v[0],v[1]+3.8,v[2]),.26,'rope','BridgeRope',**N); b.rod((p[0],p[1]-.2,p[2]),(v[0],v[1]-.2,v[2]),.22,'rope','BridgeRope',**N); b.rod((p[0],p[1]-.2,p[2]),(p[0],p[1]+3.8,p[2]),.12,'rope','BridgeRope',**N); b.rod((p[0],p[1]-.1,p[2]),(v[0],v[1]+3.7,v[2]),.09,'rope','BridgeRope',**N); b.beam((p[0],p[1]+1.9,p[2]),(v[0],v[1]+1.9,v[2]),.3,4.2,'white','BridgeSide',tr=1,noq=1)
        for x,y,s in((BR0[0],a0,1),(BR1[0],a1,-1)):
            for q in(-1,1): b.box(x-.6,x+.6,y-4,y+8,Z+q*4-.6,Z+q*4+.6,'trunk','BridgePost'); b.box(x-.8,x+.8,y+8,y+8.4,Z+q*4-.8,Z+q*4+.8,'dark','PostTop',nc=1); b.rod((x,y+7,Z+q*4),(x+s*9,y-1,Z+q*4.4),.24,'rope','BridgeRope',**N)
            b.box(x-.5,x+.5,y+7,y+7.7,Z-4,Z+4,'trunk','BridgePost',nc=1); b.box(x+(0 if s>0 else -7),x+(7 if s>0 else 0),y-1.4,y+.1,Z-4,Z+4,'deck','BridgeStep')
def canyon(b):
    b.start=(-2080,-236); T=Town(b,'CanyonView',CPAD,seed=53,pave='sandstone',walk=6,road='asphalt'); r=T.r; Yh=lambda x,z:wh(x,z)-CY
    T.street('x',-236,30,-2100,-2060,lines=False); T.yard(-2140,-2100,-264,-208); T.square(-2200,-2140,-250,-222,'sandstone','Plaza'); T.keep+=[(-2146,-2094,-270,-202)]
    T.build(trees=0,lamps=0,signals=False,zebras=False,puddles=False)
    with b.group('Trail'):                                                # stones that mark the way to the bridge
        for i in range(8):
            x=-2204-7.4*i; [b.oval(x,Yh(x,-235+q*5)+.2,-235+q*5+r.uniform(-.6,.6),r.uniform(1.4,2.4),r.uniform(1,1.7),r.uniform(1.3,2.2),'rock','TrailStone',hx=r.choice(('#b0603f','#a65638','#bd6d48')),nc=0) for q in(-1,1)]
    ropebridge(b)
    with b.group('WestLookout'):                                          # the other side: a wooden tower with a telescope, a fire place
        x,z=-2492,-262; y=Yh(x,z); [b.box(x+q*4-.5,x+q*4+.5,y-1,y+20,z+v*4-.5,z+v*4+.5,'trunk','TowerPost') for q in(-1,1) for v in(-1,1)]
        for q in b.cut([x-5,x+5,z-5,z+5],[(x+1.4,x+4.6,z+2,z+5)]): b.box(q[0],q[1],y+13.4,y+14,q[2],q[3],'deck','TowerDeck')
        b.truss(x+3,z+5.2,y-.4,y+17.4,'oakw'); rail2(b,'x',z-4.8,x-4.8,x+4.8,y+14,3.3,'oakw',5,'oakw'); [rail2(b,'z',x+q*4.8,z-4.8,z+4.8,y+14,3.3,'oakw',5,'oakw') for q in(-1,1)]; rail2(b,'x',z+4.8,x-4.8,x+1.2,y+14,3.3,'oakw',5,'oakw'); b.gable(x-5,x+5,z-5,z+5,y+20,3.4,'roof_brown','walnut_floor',1.4,.5); [b.beam((x+q*4,y+1,z-4),(x-q*4,y+12,z-4),.4,.4,'trunk','TowerCross',nc=1) for q in(-1,1)]; P(b,x-2,z-3.4,'F',telescope,'The red canyon',y=y+14); P(b,-2486,-226,'F',campfire,6,6.5,y=Yh(-2486,-226)); npc(b,-2474,-250,'R','Old Rocky','Canyon guide',['Listen: hallo ... allo ... lo. The canyon answers.','The river made all this. It had a lot of time.'],'#b0603f',y=Yh(-2474,-250))
    with b.group('CanyonEdge'):
        E=[(-2246,-290),(-2250,-268),(-2254,-250)]; F=[(-2254,-222),(-2252,-206),(-2240,-190)]
        for Q in(E,F):
            for p,q in zip(Q,Q[1:]): u,v=(p[0],Yh(*p),p[1]),(q[0],Yh(*q),q[1]); [b.beam((u[0],u[1]+k,u[2]),(v[0],v[1]+k,v[2]),.3,.4,'trunk','EdgeRail',nc=1) for k in(1.8,3.4)]; b.beam((u[0],u[1]+2,u[2]),(v[0],v[1]+2,v[2]),.4,4,'white','EdgeBlock',tr=1,noq=1)
            [b.box(p[0]-.4,p[0]+.4,Yh(*p)-2,Yh(*p)+3.9,p[1]-.4,p[1]+.4,'trunk','EdgePost') for p in Q]
        [P(b,x,z,'L',telescope,'The red canyon',y=Yh(x,z)) for x,z in((-2247,-258),(-2248,-212))]; [P(b,x,z,'L',parkbench,y=Yh(x,z)) for x,z in((-2238,-274),(-2234,-202))]
    with b.group('BalloonPlace'),b.at(-2176,-.1,-206): b.cyl(0,.05,0,22,.2,'deck',name='BalloonFloor'); b.cyl(0,.18,0,16,.12,'red',name='BalloonRing',**N); b.cyl(0,.22,0,14.4,.12,'deck',name='BalloonRing',**N);
    P(b,-2160,-216,'R',ticket,'BalloonRide',1,'Balloon ride','Fly over the canyon','red',14,y=-.1); getoff(b,'BalloonRide',1,'Red Canyon View',-2162,-222,0); npc(b,-2164,-210,'L','Aurelia','Balloon captain',['Up we go! The wind is the driver, I only wave.','From up there cars look like beans.'],'#d9534a',y=-.9); [P(b,x,z,'F',flagpole_,c,y=-.3) for x,z,c in((-2192,-194,'red'),(-2158,-194,'mustard'))]
    P(b,-2120,-276,'B',hut,14,8,'CANYON SHOP','Water|Cap|Toy plane|Adventure book|Fruit cup','Canyon shop','coral',('Ben','Shop keeper',['Everything here is red. I like red.'],'#b0603f'),y=-.3)
    with b.group('Cars'):
        for i,(k,p) in enumerate((('suv','paint_orange'),('saloon','paint_silver'))):
            with b.at(-2131,-.6,-255+37*i,'R'): car(b,k,p,'cream')
    P(b,-2098,-214,'R',signpost,(('Rope bridge',270),('Balloon',300),('Diner',250),('Dream City',90)),y=-.1); P(b,-2076,-214,'F',welcome,'RED CANYON','mind the edge',26,y=-.4); [b.oval(x,.2,z,s,s*.7,s*.9,'rock','RedRock',hx='#a95a3c',nc=0) for x,z,s in((-2072,-270,5),(-2084,-274,3.4),(-2194,-274,4.4))]
    for x,z,k in((-2068,-262,'Cactus1'),(-2090,-200,'Cactus2'),(-2190,-284,'DryBush1'),(-2150,-196,'DryBush2'),(-2110,-198,'Cactus1'),(-2074,-196,'RedRock1'),(-2196,-198,'DryBush1')): T.plant(k,x,z)
    T.places=[('Rope Bridge','BRIDGE',-2214,-235,(-2470,-2254,-240,-230),'#c39f70'),('Balloon Place','BALLOON',-2158,-224,(-2188,-2164,-218,-194),'#e0665a')]
    T.save()
def diner(b):
    """Red Rock Diner: a long shiny counter, red booths, a music box, windows onto the canyon"""
    b.start=(0,-8); w,d=42,26
    with b.group('RedRockDiner'):
        b.ceil=12.6; b.shell(-w/2,w/2,0,d,[(-13,11,10,'win',dict(sill=2,div=3)),(0,7,9.8,'glass'),(13,11,10,'win',dict(sill=2,div=3))],[(-12,8,10,'win',dict(sill=4,div=2)),(12,8,10,'win',dict(sill=4,div=2))],[(8,9,10,'win',dict(sill=2,div=2))],[(8,9,10,'win',dict(sill=2,div=2))],sto='sandstone',sti='wall_warm',fr='red'); b.room('Diner',-w/2+.4,w/2-.4,.4,d-.4,'ctile_check'); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=13.4)
        P(b,2,d-.8,'F',cafecounter,24,'Burger|Fries|Corn|Lemonade|Strawberry shake','Pancakes|Donut|Muffin','red','steel','RED ROCK',None,('Dolly','Diner cook',['Burger, corn, shake. In that order. Or not!','The pie won a prize. I gave it the prize.'],'#e88aa8')); [P(b,x,5.4,'F',booth,'red',5) for x in(-16,-8.6,8.6,16)]; P(b,-w/2+1,20,'R',lambda k:jukebox(k)); [b.downlight(x,z,12) for x in(-14,0,14) for z in(6,17)]
        flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,13.4,'sandstone','concrete',1.6,'red'); b.sign(0,16.6,-.5,26,3.2,'RED ROCK DINER',st='red',color='#fff3dc',d=.3); [b.box(x-.25,x+.25,13.4,17.6,-.4,.1,'steel','SignPost',nc=1) for x in(-12,12)]; [b.slope(-w/2+3*i,-w/2+3*i+3,-5,9.8,0,11.8,.14,('red','cream')[i%2],'Awning',nc=1,mat='Fabric') for i in range(14)]; b.box(-w/2,w/2,-.5,0,-10,0,'deck','DinerDeck'); [P(b,x,-6,'F',ctable,4,'red','steel',3.4,'steel') for x in(-14,14)]
def jukebox(b): b.box(-2,2,0,4.4,-1.8,0,'walnut','MusicBox',use='music'); b.cyl(0,4.4,-.9,4,1.8,'walnut','z','MusicBox',nc=1); b.cyl(0,4.4,-1.86,3.2,.08,'neon_amber','z','BoxGlow',nc=1,light=[14,.8]); [b.box(-1.7+.0+q,-1.5+q,.6,4.2,-1.9,-1.8,c,'BoxTube',**N) for q,c in((0,'neon_pink'),(.4,'neon_blue'),(2.8,'neon_blue'),(3.2,'neon_pink'))]
# --- Grape Hill ----------------------------------------------------------------------------------------------
GY=36; GPAD=(-2940,-2780,1400,1540,GY)
def grape(b):
    b.start=(-2920,1480); T=Town(b,'Vineyard',GPAD,seed=54,pave='sandstone',walk=5); r=T.r
    T.street('x',1480,26,-2940,-2896,lines=False); T.square(-2896,-2850,1450,1510,'cobble','Plaza'); T.lawn(-2940,-2780,1400,1540); T.keep+=[(-2902,-2796,1444,1516)]; T.deep+=[(-2940,-2896,1467,1493)]
    T.build(trees=0,lamps=0,signals=False,zebras=False,kerb=False,puddles=False)
    rows=[(z,-2932+0,-2862) for z in(1408,1418,1428,1438)]+[(z,-2932,-2790) for z in(1520,1530)]
    with b.group('VineRows'):
        for z,x0,x1 in rows:
            [b.box(x-.15,x+.15,-.4,4.6,z-.15,z+.15,'oakw','VinePost',nc=1) for x in range(x0,x1+1,10)]; [b.rod((x0,y,z),(x1,y,z),.07,'steel','VineWire',**N) for y in(2.4,4.2)]
            for i in range(int((x1-x0)/5)): x=x0+2.5+5*i; b.oval(x,3.3,z,4.9,2.4,1.5,'leaf','VineLeaves',hx=r.choice(('#6f9a4a','#7fa858','#8a9e4a','#a08a48')),noq=1); b.oval(x+r.uniform(-1.5,1.5),2.2,z-.6,.6,1.1,.6,'purple','GrapeBunch',**(dict(use='take',ua=dict(Item='Grapes'),nc=1) if i%7==3 else {}))
    with b.group('Yard'):
        P(b,-2873,1480,'F',lambda k:grapefountain(k),y=-.1); P(b,-2888,1456,'F',lambda k:[barrel(k,-3+3*i,0,0) for i in range(3)]+[barrel(k,-1.5+3*i,3.4,0) for i in range(2)],y=-.1); P(b,-2860,1457,'F',lambda k:[grapecrate(k,-2.6+2.6*i,0,0) for i in range(3)]+[grapecrate(k,-1.3+2.6*i,1.6,0) for i in range(2)],y=-.1); P(b,-2890,1504,'R',parkbench,y=-.1); P(b,-2866,1506,'B',picnic,y=-.1); P(b,-2882,1506,'B',picnic,y=-.1)
        with b.at(-2888,-.1,1492,turn=100): tractor(b,'paint_blue','Grape Tractor')
        [P(b,x,z,'F',goat,n,2.2,'fur_sand',y=-.3) for x,z,n in((-2852,1424,'Pepper'),(-2840,1430,'Olive'))]; ranch(b,[(-2858,1412),(-2826,1412),(-2826,1440),(-2858,1440),(-2858,1412)])
        npc(b,-2866,1468,'L','Farmer Livia','Grape farmer',['Red ones are sweet, green ones are cheeky.','We press the juice here. With our feet? Only on Sundays.'],'#8a4f7d',y=-.1); P(b,-2922,1500,'F',signpost,(('Juice press',90),('Green Valley',90),('Red Canyon',0)),y=-.1); P(b,-2918,1456,'F',welcome,'GRAPE HILL','fresh grape juice',26,y=-.32); [P(b,x,z,'F',lampstep,9,y=-.1) for x,z in((-2894,1452),(-2894,1508),(-2852,1452),(-2852,1508))]
    for x,z,k in((-2930,1452,'Oak1'),(-2790,1410,'Oak2'),(-2800,1430,'AppleTree1'),(-2786,1444,'AppleTree1'),(-2930,1508,'Oak3'),(-2812,1408,'AppleTree1'),(-2788,1512,'Oak1'),(-2908,1452,'Flowers2'),(-2908,1508,'Flowers3'),(-2784,1480,'Flowers1')): T.plant(k,x,z)
    T.places=[]; T.save()
def grapecrate(b,x,y,z):
    with b.at(x,y,z): b.box(-1.15,1.15,0,1.5,-.9,.9,'oakw','GrapeCrate'); [b.ball(-.8+.4*(i%5),1.6,-.5+.5*(i//5),.5,('purple','lime')[int(x*10)%2],name='Grape',**N) for i in range(15)]
def grapefountain(b): b.cyl(0,.7,0,13,1.4,'stone',name='FountainRing'); b.cyl(0,1.36,0,11.6,.12,'water',name='FountainWater',nc=1); b.cyl(0,2.2,0,2,4.4,'stone',name='FountainPost'); b.cyl(0,4.4,0,6,.6,'stone',name='FountainBowl'); b.cyl(0,4.66,0,5.2,.1,'water',name='Water',nc=1); [b.ball(.55*math.cos(i*2.4)*(1-i/14),5+.2*i,.55*math.sin(i*2.4)*(1-i/14),.7,'purple',name='StoneGrape',**N) for i in range(12)]
def press(b):
    """the grape house: a big wooden press, rows of juice barrels, a tasting room and a terrace under vines"""
    b.start=(0,-8); w,d=56,38; W=dict(sto='plaster_terra',sti='wall_warm',fr='charwood')
    with b.group('GrapeHouse'):
        b.shell(-w/2,w/2,0,d,[(-20,8,9.8,'win',dict(sill=2.6,div=2)),(-4,8,10,'door',dict(st='charwood')),(14,8,9.8,'win',dict(sill=2.6,div=2)),(23,5,9.8,'win',dict(sill=2.6,div=1))],[(-16,8,9.8,'win',dict(sill=2.6,div=2)),(14,10,10,'slide')],[(12,7,9.8,'win',dict(sill=2.6,div=2)),(27,7,9.8,'win',dict(sill=2.6,div=2))],[(12,7,9.8,'win',dict(sill=2.6,div=2))],**W)
        b.room('Press hall',-w/2+.4,3.7,.4,d-.4,'cobble'); b.room('Tasting room',4.3,w/2-.4,.4,d-.4,'walnut_floor'); b.wall('z',4,.5,d-.5,[(14,8,9.8),(30,5,9.4,'door',dict(st='charwood'))]); b.slab(-w/2+.45,w/2-.45,.45,d-.45,top=14,st='oak'); b.gable(-w/2-.4,w/2+.4,-.4,d+.4,13.8,11,'roof_tile','plaster_terra',1.8)
        with b.group('GrapePress'),b.at(-14,0,13): b.cyl(0,.6,0,12,1.2,'stone',name='PressBase'); b.cyl(0,3.2,0,8,4,'oakw',name='PressTub'); [b.cyl(0,y,0,8.2,.24,'dark',name='PressRing',**N) for y in(1.7,3.2,4.7)]; b.cyl(0,5.3,0,7.2,.5,'purple',name='PressGrapes',nc=1); b.cyl(0,5.9,0,7,.7,'charwood',name='PressPlate',nc=1); b.cyl(0,9,0,1.2,6,'steel',name='PressScrew',nc=1); [b.box(s*5-.6,s*5+.6,0,12.4,-.8,.8,'charwood','PressPost') for s in(-1,1)]; b.box(-5.8,5.8,11,12.6,-1,1,'charwood','PressBeam',nc=1); b.rod((-4,9.6,0),(4,9.6,0),.4,'oakw','PressBar',**N); b.box(-.6,.6,1.2,1.7,-6.6,-3.8,'zinc','JuicePipe',nc=1); b.cyl(0,.9,-7,2.6,1.8,'oakw',name='JuicePail'); b.cyl(0,1.7,-7,2.2,.12,'purple',name='Juice',**N)
        for i in range(5):
            for y in range(2 if i<4 else 1): barrel(b,-w/2+3.4+3.4*i+1.7*y,.2+2.9*y,d-5,0,True,1.15)
        b.box(-w/2+1,-w/2+20,0,.3,d-7.4,d-2.4,'oakw','BarrelRail',nc=1); [grapecrate(b,-24,0,4+2.4*i) for i in range(3)]; [grapecrate(b,-24,1.6,5.2+2.4*i) for i in range(2)]; npc(b,-6,22,'L','Uncle Otto','Press master',['Turn, squeeze, drip, drink. That is the whole job.','This barrel is older than my hat.'],'#6b4a34'); [b.downlight(x,z) for x in(-20,-6) for z in(8,24)]
        P(b,16,d-.6-9,'F',cafecounter,16,'Fruit juice|Lemonade|Water','Cheese|Bread|Grapes|Olives','walnut','oakw','GRAPE BAR',None,('Nonna Pia','Juice maker',['No sugar in there. Only sun.','Cheese with grapes: try it, then thank me.'],'#c25a6a')) if False else P(b,27.4,22,'L',cafecounter,16,'Fruit juice|Lemonade|Water','Cheese|Bread|Grapes|Olives','walnut','oakw','GRAPE BAR',None,('Nonna Pia','Juice maker',['No sugar in there. Only sun.','Cheese with grapes: try it, then thank me.'],'#c25a6a')); [P(b,x,z,'F',ctable,4,'cognac','walnut',3.4,'black',1) for x,z in((10,7),(19,7),(10,22),(10,31))]; [b.downlight(x,z) for x in(10,21) for z in(8,28)]; b.sign(10-2,12.2,-.1,18,1.8,'GRAPE HOUSE',st='charwood',color='#ffe9c2',d=.14)
        b.box(-4,w/2,-.6,0,d+.1,d+16,'deck','Terrace'); [b.box(x-.3,x+.3,0,10,z-.3,z+.3,'oakw','PergolaPost') for x in(-3,8,19,27.4) for z in(d+2,d+15)]; [b.box(-4,w/2+.4,10,10.6,z-.25,z+.25,'oakw','PergolaBeam',nc=1) for z in(d+2,d+15)]; r=random.Random(3); [b.box(x-.2,x+.2,10.6,11,d+1,d+16,'oakw','PergolaBar',nc=1) for x in range(-3,29,4)]; [b.oval(r.uniform(-2,27),11.3,r.uniform(d+2,d+15),5,1.3,4,'leaf','VineLeaves',hx=r.choice(('#6f9a4a','#7fa858','#8a9e4a')),noq=1) for i in range(20)]; [b.oval(r.uniform(-2,27),10.2,r.uniform(d+2,d+15),.6,1.2,.6,'purple','GrapeBunch') for i in range(14)]; [P(b,x,d+8.6,'F',ctable,4,'cognac','oakw',3.4,'black',1) for x in(3,13,23)]
OBS=Region('Observatory','Star Hill',OPAD[:4],OY,'#a9b2e6','#a9cf8a',[('star','Star Hill',0,0,'F',OY),('ob_hall','Star Hill Observatory',-852,-2246,'R',OY)],{'Star Hill Observatory':'STARS'},{'Star Hill Observatory':'#7a83c9'})
LAKE=Region('LakeCamp','Blue Lake Camp',LPAD[:4],LY,'#8fd0e8','#9fcf86',[('lake','Lake Camp',0,0,'F',LY)],{})
CANYON=Region('CanyonView','Red Canyon',CPAD[:4],CY,'#e88a62','#d99a72',[('canyon','Canyon View',0,0,'F',CY),('cv_diner','Red Rock Diner',-2178,-261,'L',CY)],{'Red Rock Diner':'DINER'},{'Red Rock Diner':'#e0665a'})
GRAPE=Region('Vineyard','Grape Hill',GPAD[:4],GY,'#c08ad0','#b9cf8a',[('grape','Grape Farm',0,0,'F',GY),('vy_press','Grape House',-2846,1480,'L',GY)],{'Grape House':'JUICE'},{'Grape House':'#d9905f'})
REGIONS=[OBS,LAKE,CANYON,GRAPE]
