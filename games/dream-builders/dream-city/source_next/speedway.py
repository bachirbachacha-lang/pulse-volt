"""The Speedway: a race track in the desert, about 2,300 long, with a grandstand, pit garages, a foot bridge, six racing cars and its own lap clock.
World coordinates for the ground set, heights count from the floor of the place (4)."""
from bits import *
from vehicles import wheel,carseat,wheelhand,chassis
from bayprops import rail2
import gates,sport
PAD=(-1720,-900,230,840,4); Y=PAD[4]; W=44
TRACK=[(-1080,490),(-1250,490),(-1430,490),(-1586,492),(-1662,526),(-1688,600),(-1662,684),(-1676,756),(-1622,804),(-1546,790),(-1504,724),(-1452,668),(-1376,662),(-1322,716),(-1268,786),(-1180,800),(-1112,754),(-1118,684),(-1078,632),(-1002,640),(-946,598),(-950,526),(-1002,492)]
START=-1330
def racer(b,paint='paint_red',c2='whiteboard',n=1):
    """an open racing car with wings and big wheels. You sit in the middle. The front looks along -Z"""
    with b.group('Car'):
        chassis(b,6.4,14.4,.7,2.6,'Dream Racer',150,9.6); b.parts[-1].setdefault('ua',{}).update(Kart=True,Track='Speedway') if b.parts[-1].get('tag')=='DreamCar' else None
        [p.setdefault('ua',{}).update(Kart=True,Track='Speedway') for p in b.parts[-6:] if p.get('tag')=='DreamCar']
        b.box(-1.7,1.7,.62,.8,-5.6,6.4,'dark','RaceFloor',nc=1); b.box(-2.9,2.9,.62,.8,-1.4,4.4,'dark','RaceFloor',nc=1)
        # nose, tub and engine cover: soft shapes along the middle
        S=[(-8.2,.34,1.0,1.5),(-6.4,.62,.95,1.85),(-4.2,.95,.8,2.3),(-2.2,1.25,.8,2.6)]
        for (z0,w0,a0,t0),(z1,w1,a1,t1) in zip(S,S[1:]):
            b.quad((-w0,t0,z0),(w0,t0,z0),(w1,t1,z1),(-w1,t1,z1),paint,.12,'RaceNose'); [b.quad((s*w0,a0,z0),(s*w0,t0,z0),(s*w1,t1,z1),(s*w1,a1,z1),paint,.12,'RaceNose') for s in(-1,1)]
        b.oval(0,1.24,-8.2,.76,.6,1.0,paint,'RaceNose'); b.box(-.16,.16,1.95,1.99,-6.2,-4.4,c2,'NoseStripe',R=None,**N) if hasattr(b,'zz') else None
        for s in(-1,1):
            b.box(*sorted((s*1.2,s*1.45)),.8,2.62,-2.2,2.6,paint,'RaceTub',nc=1); b.oval(s*2.2,1.45,1.5,1.6,1.35,5.6,paint,'SidePod'); b.box(*sorted((s*1.45,s*2.85)),.8,1.3,-.8,3.9,paint,'SidePod',nc=1); b.box(*sorted((s*1.55,s*2.7)),1.05,1.85,-1.2,-1.0,'black','AirMouth',nc=1); b.box(*sorted((s*2.92,s*2.98)),1.1,1.7,.4,2.6,c2,'PodStripe',**N)
            b.box(*sorted((s*1.0,s*3.2)),.42,.56,-8.9,-7.6,paint,'FrontWing',nc=1); b.box(*sorted((s*1.1,s*3.2)),.62,.72,-8.3,-7.7,c2,'FrontWing',nc=1); b.box(*sorted((s*3.14,s*3.24)),.4,1.15,-9,-7.4,c2,'WingEnd',nc=1); b.box(*sorted((s*2.0,s*2.12)),.9,3.6,6.0,7.5,c2,'WingEnd',nc=1)
            for z,y in((-5.0,1.35),(-4.0,1.1)): b.rod((s*.8,y,z),(s*2.5,1.25,-4.6),.12,'dark','Wishbone',**N)
            for z in(4.4,5.6): b.rod((s*.7,1.4,z),(s*2.4,1.3,5.0),.12,'dark','Wishbone',**N)
            b.rod((s*1.1,2.6,1.4),(s*.95,3.9,.9),.2,'dark','Halo',nc=1); b.rod((s*.95,3.9,.9),(0,3.95,-1.1),.2,'dark','Halo',nc=1); b.rod((s*1.1,2.55,-1.4),(s*1.65,2.85,-1.55),.08,'dark','MirrorArm',**N); b.oval(s*1.85,2.92,-1.55,.62,.36,.22,paint,'Mirror')
        b.rod((0,3.95,-1.1),(0,2.6,-1.7),.2,'dark','Halo',nc=1); b.quad((-.75,2.6,2.6),(.75,2.6,2.6),(.3,2.2,6.2),(-.3,2.2,6.2),paint,.14,'EngineCover'); [b.quad((s*.75,2.6,2.6),(s*1.2,1.0,2.8),(s*.5,1.0,6.4),(s*.3,2.2,6.2),paint,.14,'EngineCover') for s in(-1,1)]; b.oval(0,3.3,2.5,1.1,1.5,1.7,paint,'AirBox'); b.oval(0,3.45,1.72,.66,.6,.3,'black','AirMouth'); b.box(-.05,.05,2.3,3.6,3.0,5.6,paint,'SharkFin',nc=1)
        b.box(-2.05,2.05,3.42,3.54,6.3,7.4,paint,'RearWing',nc=1); b.slope(-2.0,2.0,6.9,3.55,7.5,3.95,.1,c2,'RearWing',nc=1); b.box(-2.0,2.0,1.5,1.6,6.6,7.2,'dark','RearWing',nc=1); [b.rod((s*.3,2.0,6.2),(s*.3,3.42,6.8),.14,'dark','WingPost',nc=1) for s in(-1,1)]; b.box(-.18,.18,1.7,2.1,6.6,6.7,'neon_red','TailLight',nc=1); b.cyl(0,1.75,6.5,.5,.5,'steel','z','Exhaust',nc=1)
        b.box(-1.2,1.2,.8,1.0,-2.2,2.6,'dark','CarFloor',nc=1); b.slope(-.85,.85,1.3,1.1,2.2,3.0,.3,'dark','SeatBack',nc=1); b.oval(0,3.05,2.05,1.0,.7,.5,'dark','HeadRest'); b.box(-.9,.9,1.0,1.25,-.3,1.7,'dark','DriverSeat',seat='drive',nc=1,tr=0); b.cyl(0,2.55,-1.05,1.0,.12,'dark','z','SteeringWheel',nc=1); b.rod((0,2.3,-1.7),(0,2.55,-1.1),.14,'steel','Column',nc=1); b.quad((-.7,2.62,-2.1),(.7,2.62,-2.1),(.55,3.1,-1.6),(-.55,3.1,-1.6),'carglass',.05,'WindScreen')
        b.box(-.45,.45,2.0,2.04,-5.2,-4.3,'whiteboard','RaceNumber',nc=1,R=None) if hasattr(b,'zz') else None
        [b.box(*sorted((s*3.0,s*3.05)),1.0,1.9,-.4,.5,'whiteboard','RaceNumber',nc=1,text=str(n),tc='#1d2230') for s in(-1,1)]
        for k,x,z in(('FL',-2.75,-4.6),('FR',2.75,-4.6),('RL',-2.7,5.0),('RR',2.7,5.0)): wheel(b,k,x,z,1.2,1.15 if k[0]=='F' else 1.5,'paint_silver',2)
def tyres(b,n=4,c='red'): [b.cyl(0,.45+.9*i,0,2.3,.86,'tyre',name='TyrePile',nc=i>0) for i in range(n)]; b.cyl(0,.92*n,0,1.1,.1,c,name='TyreTop',**N)
def startlights(b):
    """a steel arch over the start line with five red lamps"""
    gates.raceway(b,W+8,22,'DREAM SPEEDWAY')
def footbridge(b,L,h=17):
    """a covered foot bridge over the track. Stairs at both ends. Local x runs across the track"""
    n=17
    with b.group('FootBridge'):
        b.box(-L/2-6,L/2+6,h-1,h,-4,4,'steel','BridgeDeck'); [b.box(x-1,x+1,0,h-1,z-1,z+1,'concrete','BridgePost') for x in(-L/2-4,L/2+4) for z in(-3,3)]
        for z in(-4,4): rail2(b,'x',z,-L/2-6,L/2+6,h,3.6,'whiteboard',8); b.box(-L/2,L/2,h-3,h-1,z-.3,z+.3,'coral','BridgeBeam',nc=1)
        [b.box(x-.25,x+.25,h,h+9,s*3.6-.25,s*3.6+.25,'whiteboard','RoofPost',nc=1) for x in(-L/2-4,-L/6,L/6,L/2+4) for s in(-1,1)]; b.box(-L/2-7,L/2+7,h+9,h+9.5,-5,5,'coral','BridgeRoof'); [b.box(x-1.5,x+1.5,h+8.8,h+9,-.3,.3,'neon_white','RoofLight',nc=1,tag='DreamNight',light=[24,.8]) for x in(-L/4,L/4)]
        for s in(-1,1): b.box(*sorted((s*(L/2+6),s*(L/2+12))),h-1,h,-4,4,'steel','BridgeDeck'); rail2(b,'z',s*(L/2+12),-4,4,h,3.6,'whiteboard',8); rail2(b,'x',4,*sorted((s*(L/2+6),s*(L/2+12))),h,3.6,'whiteboard',6)
        for s in(-1,1):
            with b.at(s*(L/2+9),0,-4-1.5*n,'F'): b.stairs(5.6,n,1.5,1,'concrete','LR','white','whiteboard')
def tribune(b,L,rows,c,roof=True): sport.stand(b,L,rows,c,(-L/4,L/4),roof)
def ground(b):
    b.start=(-1300,250); T=Town(b,'Speedway',PAD,seed=51,pave='paving',walk=9); r=T.r
    T.street('z',-1300,30,230,340); T.street('x',324,30,-1560,-1040,lines=True)
    T.square(-1440,-1160,356,448,'paving','RacePlaza'); T.yard(-1290+8,-1120,248,300); T.yard(-1480,-1322,248,300)
    T.lawn(-1720,-900,230,452); T.holes.append((-1712,-908,452,836,Y-.55,0)); T.holes.append((-1600,-1000,520,640,Y-.5,4)); T.keep+=[(-1450,-1150,340,460)]
    T.build(trees=48,lamps=48,signals=False,tree=('Palm1','Palm2','Palm3'),puddles=False)
    with b.group('RaceTrack'):
        L,seg=sport.ribbon(b,TRACK,W,'asphalt',step=11,name='RaceTrack')
        # white lines at both edges of the straights, steel rails behind the run-off, tyre walls outside every bend
        n=len(seg)
        with b.group('TrackRails'):
            for i,(p,d,k) in enumerate(seg):
                t=math.degrees(math.atan2(d[0],d[2])); out=1 if k>0 else -1
                for q in(-1,1):
                    o=W/2+(16 if q==out and abs(k)>.05 else 9); x,z=p[0]+d[2]*q*o,p[2]-d[0]*q*o
                    if any((g[0][0]-x)**2+(g[0][2]-z)**2<(W/2+5)**2 for g in seg) or (-1470<x<-1150 and z>470 and z<560): continue
                    s=11*(1+ (k*q*o/11))+.4
                    if s<2: continue
                    with b.at(x,0,z,turn=t):
                        b.box(-.25,.25,1.1,2.5,-s/2,s/2,'zinc','GuardRail',nc=0); b.box(-.3,.3,-.4,2.7,-.3,.3,'zinc_dark','RailPost',nc=1) if i%2==0 else None
                        if q==out and abs(k)>.09: b.box(-q*1.6-.9,-q*1.6+.9,-.4,1.7,-s/2+.3,s/2-.3,('red','whiteboard')[i%2],'TyreStack')
        P(b,START,490,'L',lambda k:[k.box(-W/2+2*i,-W/2+2*(i+1),-.02,.03,-2+2*j,2*j,('dark','whiteboard')[(i+j)%2],'StartLine',nc=1) for i in range(22) for j in range(2)])
        with b.group('StartArch'),b.at(START,-.1,490,'L'): startlights(b)
        j0=min(range(n),key=lambda j:(seg[j][0][0]-START)**2+(seg[j][0][2]-490)**2)
        for g,at in enumerate((0,.27,.52,.78)):
            p,d,_=seg[(j0+round(n*at))%n]
            with b.at(p[0],0,p[2],turn=math.degrees(math.atan2(d[0],d[2]))): b.spot(-W/2-2,W/2+2,0,8,-2,2,'LapGate',tag='DreamGate',ua=dict(Gate=g+1,Track='Speedway'))
        for i in range(6): x,z=START+16+17*i,490+(-9 if i%2 else 9); b.box(x-6.6,x-6.2,-.02,.03,z-4,z+4,'line','GridLine',nc=1)
    with b.group('RaceCars'):
        for i,(p,c) in enumerate((('paint_red','whiteboard'),('paint_blue','yellow'),('paint_yellow','dark'),('paint_green','whiteboard'),('paint_white','coral'),('paint_orange','navyp'))): P(b,START+16+17*i,490+(-9 if i%2 else 9),'L',racer,p,c,i+1,y=-.02)
    with b.group('PitLane'):
        T.b.box(-1440,-1150,-.6,-.06,518,548,'asphalt','PitLane'); [b.box(-1440+20*i,-1430+20*i,-.07,-.02,520.4,520.9,'line','PitLine',**N) for i in range(14)]; b.box(-1430,-1160,-.4,2.4,514.6,515.6,'whiteboard','PitWall'); [b.box(-1430+18*i,-1421+18*i,2.4,2.7,514.5,515.7,'red','PitWallTop',nc=1) for i in range(15)]
        for i in range(3):                                          # the little desks where the teams watch the clock
            with b.at(-1390+80*i,-.1,519.6,'B'): b.box(-5,5,0,2.6,-1,1,('red','navyp','mustard')[i],'PitDesk'); b.box(-5.6,5.6,8.4,8.8,-2.6,1.6,('red','navyp','mustard')[i],'PitRoof',nc=1); [b.box(x-.15,x+.15,0,8.4,.8,1.1,'steel','RoofPost',nc=1) for x in(-5,5)]; [b.box(-3.6+3*k-1.2,-3.6+3*k+1.2,3,4.8,.2,.4,'neon_blue','PitScreen',nc=1,hx=('#27506b','#2c6b57','#6b4427')[k]) for k in range(3)]; [b.seat(-3.6+3.6*k-.9,-3.6+3.6*k+.9,1.9,2.2,-3.2,-1.6,'dark') for k in range(3)]; [b.cyl(-3.6+3.6*k,.95,-2.4,.4,1.9,'steel',name='StoolLeg',nc=1) for k in range(3)]
        for x,z,c in((-1424,552,'red'),(-1420,554,'yellow'),(-1168,552,'whiteboard')): P(b,x,z,'F',tyres,4,c)
    with b.group('GrandStands'):
        with b.at(-1330,-.1,452,'B'): tribune(b,132,7,('red','whiteboard'))
        for x,c in((-1190,('mustard','whiteboard')),(-1470,('navyp','whiteboard'))):
            with b.at(x,-.1,452,'B'): tribune(b,60,5,c,False)
        for x,i,n_,c in((-1370,2,'Zaki','#cf4a3d'),(-1352,4,'Lena','#f4c542'),(-1318,3,'Oscar','#5b7fb0'),(-1296,1,'Mimi','#ee8a3c'),(-1280,5,'Farid','#cf4a3d')): npc(b,x,452-3.4*i-2.2,'B',n_,'Fan',['GO GO GO!','Number three! Did you SEE that?','I love the smell of sun cream and tyres.'],c,'#2c3e5c','sit',y=1.3+1.3*i+1.4)
    with b.group('RacePlaza'):
        P(b,-1300,344,'F',welcome,'DREAM SPEEDWAY','fasten your seat belt',40,y=-.1) if False else None
        for x,z,f,c,it,w,t in((-1410,372,'F','coral','Hot dog|Popcorn|Lemonade|Fries','Race snacks','PIT STOP SNACKS'),(-1386,372,'F','aqua','Ice cream|Slush|Water','Cool drinks','ICE COLD'),(-1214,372,'F','mustard','Burger|Fries|Orange juice','Burgers','BURGER BOX'),(-1190,372,'F','teal','Cap|T-shirt|Toy car|Helmet','Fan shop','FAN SHOP')): P(b,x,z,f,cart,c,it,w,t,y=-.1)
        npc(b,-1410,374.4,'F','Pit Pete','Snack seller',['Hot dogs! Faster than the cars!'],'#ee8a3c',y=-.1); npc(b,-1190,374.4,'F','Cara','Shop helper',['A cap keeps the sun out and the speed in.'],'#1f8a99',y=-.1); [P(b,x,z,'F',picnic,y=-.1) for x in(-1400,-1380,-1220,-1200) for z in(392,410)]
        for i,c in enumerate(('red','whiteboard','navyp','mustard','coral','aqua')): P(b,-1360+24*i,352,'F',sport.flag,c,20,y=-.1)
        with b.at(-1300,-.1,392): [b.cyl(0,.4+.8*k,0,16-3*k,.8,'stone_dark' if k==0 else 'stone',name='TrophyFoot') for k in range(2)]; b.cyl(0,3.4,0,2.6,3.6,'gold',name='TrophyFoot2',nc=1); [b.cyl(0,5.4+1.2*k,0,3+1.5*k,1.2,'gold',name='BigTrophy',nc=1) for k in range(4)]; [b.cyl(s*5.4,8.2,0,3.4,.6,'gold','z','TrophyEar',nc=1) for s in(-1,1)]; b.sign(0,3.2,-1.6,5,1.4,'WINNERS',st='dark',color='#ffd75e',d=.2)
        P(b,-1340,358,'F',signpost,(('Grandstand',180),('Pit lane',150),('Way out',0)),y=-.1); P(b,-1262,358,'F',busstop,'RACE BUS',y=-.1) if False else None
        for x,z,f in((-1424,440,'F'),(-1240,440,'F'),(-1172,440,'F')): P(b,x,z,f,vending,y=-.1)
        with b.at(-1246,-.1,430,'F'): b.box(-7,7,0,11.6,.3,1,'dark','LapFrame'); b.box(-6.6,6.6,1.6,11,-.02,.3,'screen','LapScreen',nc=1,use='screen',ua=dict(Kind='laps',Track='Speedway'))
    with b.group('BridgeOver'),b.at(-1500,-.1,490,'R'): footbridge(b,74)
    with b.group('Podium'),b.at(-1240,-.4,622,'F'):
        for i,(x,h) in enumerate(((0,4),(-7,2.8),(7,2))): b.box(x-3.4,x+3.4,0,h,-3,3,('gold','paint_silver','clay')[i],'PodiumStep'); b.sign(x,h/2,-3.02,2,1.6,str(i+1),st='whiteboard',color='#1d2230',d=.06)
        b.box(-12,12,0,14,4,4.6,'navyp','PodiumWall'); b.sign(0,10.4,3.9,18,3,'DREAM SPEEDWAY',st='navyp',color='#ffd75e',d=.1); [b.box(x-1.7,x+1.7,0,.8,-4.6,-3,'concrete','PodiumStair') for x in(0,)]
    with b.group('People'):
        for x,z,f,n_,ro,l,c in((START+4,518,'F','Marshal Mo','Race marshal',['Drive over the chequered line. Your lap begins right there!','Four gates, one lap. No short cuts, I can see you.'],'#ee8a3c'),(-1420,530,'R','Turbo Tara','Race mechanic',['New tyres in three seconds. All right, four.','The blue car pulls a little to the left.'],'#cf4a3d'),(-1240,608,'F','Champion Kai','Racing driver',['Slow into the bend, fast out of it. That is the whole secret.'],'#5b7fb0'),(-1296,360,'B','Ticket Tim','Ticket man',['Race day is every day!'],'#1f8a99')): npc(b,x,z,f,n_,ro,l,c,y=-.1)
    for i in range(26):
        x,z=r.uniform(-1710,-910),r.uniform(240,440)
        if -1600<x<-1020 and z<460: continue
        T.plant(('Palm1','Rock1','Bush1','Palm2')[i%4],x,z)
    T.places=[('Race Track','TRACK',START+40,514,(-1700,-920,470,820),'#5a6070'),('Main Grandstand','STAND',-1330,446,(-1396,-1264,424,452),'#ff8a75')]; T.save()
def pits(b):
    """the pit building: six garages, a hall with the clock, stairs up to a lounge and a long balcony over the start"""
    b.start=(0,-14); w,d=228,44; x0=-w/2; W2=dict(sto='whiteboard',sti='wall',fr='steel'); C=('red','navyp','mustard','green','coral','teal')
    with b.group('PitBuilding'):
        G=[(x0+15+30*i,24,11,'arch') for i in range(6)]; hx=(x0+180,w/2); m=(hx[0]+hx[1])/2; hole=(hx[1]-7,hx[1]-1.2,12,34)
        b.shell(-w/2,w/2,0,d,G+[(m-8,8,10.4,'glass'),(m+10,12,10.4,'win',dict(sill=1,div=3))],[(m-8,8,10.4,'glass')]+[(x0+15+30*i,8,10,'win',dict(sill=4,div=2)) for i in range(6)],(),[(22,10,10,'win',dict(sill=2,div=2))],**W2)
        for i in range(6):
            a=x0+30*i; b.room('Garage %d'%(i+1),a+.4,a+29.6,.4,d-.4,'tile_dark' if i%2 else 'lightgrey'); b.wall('z',a+30,.45,d-.45,st='wall') ; b.box(a+3,a+27,10.8,12.6,-.7,-.45,C[i],'GarageBand',nc=1); b.sign(a+15,11.7,-.75,8,1.4,'BOX %d'%(i+1),st=C[i],color='#ffffff',d=.08)
            P(b,a+3,30,'R',lambda k:(k.box(-6,6,0,3,-2.4,0,C[i],'ToolChest'),k.box(-6,6,3,3.2,-2.5,0,'steel','ChestTop',nc=1),[k.box(-5.6+2.9*q,-3+2.9*q,.5+.8*v,1.1+.8*v,-2.46,-2.4,'steel','Drawer',nc=1) for q in range(4) for v in range(3)],k.box(-6,6,4.4,9.6,-.2,0,'dark','ToolWall',nc=1),[k.box(-5.2+1.2*q,-4.9+1.2*q,5+.7*(q%3),7.6+.5*(q%2),-.4,-.2,('red','steel','mustard')[q%3],'Tool',nc=1) for q in range(9)])); [P(b,a+24+2.6*(q%2),36+2.6*(q//2),'F',tyres,3+(q%2),('red','yellow','whiteboard')[i%3]) for q in range(3)]; b.downlight(a+15,12,r=26); b.downlight(a+15,30,r=26)
            if i in(1,4): P(b,a+15,20,'F',racer,('paint_black','paint_white')[i==4],('gold','red')[i==4],7+i)
            else: b.box(a+8,a+22,.02,.08,6,34,C[i],'GarageMat',nc=1)
        b.room('Pit hall',hx[0]+.4,hx[1]-.4,.4,d-.4,'terrazzo'); P(b,m-4,d-.6,'F',cafecounter,14,'Hot chocolate|Orange juice|Water','Hot dog|Muffin|Banana','red','oakw','RACER BAR',None,('Bruna','Barista',['One juice with extra speed?'],'#cf4a3d')); P(b,hx[0]+.9,14,'R',sofa,9,'red','whiteboard'); [P(b,x,20,'F',ctable,2,'red') for x in(m-6,m+4)]; [b.downlight(x,z) for x in(m-12,m+6) for z in(10,28)]
        with b.at(hx[1]-4.1,0,12.2): b.stairs(5.4,14,1.5,1,'steel','L')
        b.slab(-w/2+.45,w/2-.45,.45,d-.45,[hole],top=14)
        with b.at(0,14,0):
            b.shell(-w/2,w/2,14,d,[(x0+14+20*i,16,10.4,'win',dict(sill=.8,div=3)) for i in range(5)]+[(x0+112,8,10.4,'glass')]+[(x0+130+20*i,16,10.4,'win',dict(sill=.8,div=3)) for i in range(5)],[(x0+20+38*i,10,10,'win',dict(sill=2.6,div=2)) for i in range(5)],[(30,10,10,'win',dict(sill=2.6,div=2))],[(24,8,10.4,'glass')],**W2)
            b.room('Racing lounge',x0+.4,x0+150,14.4,d-.4,'carpet_red'); b.room('Race control',x0+150,w/2-.4,14.4,d-.4,'carpet_navy',holes=[hole]); b.wall('z',x0+150,14.45,d-.45,[(24,6,9.6)]); b.rail('z',hole[0]-.2,14.6,34); b.rail('x',34.2,hole[0],hole[1])
            for i in range(4): P(b,x0+22+32*i,24,'B',sofa,10,('navy','red')[i%2],'whiteboard'); P(b,x0+22+32*i,17.4,'F',lambda k:(k.box(-3,3,1.2,1.5,-1.2,1.2,'oakw','LowTable'),[k.box(x-.2,x+.2,0,1.2,-.8,.8,'dark','Leg',nc=1) for x in(-2.4,2.4)]))
            P(b,x0+40,d-.6,'F',tv,12,'dark','wall_dark'); P(b,x0+90,d-.6,'F',cafecounter,16,'Lemonade|Iced tea|Coffee','Mini pizza|Donut|Fruit cup','navy','oakw','WINNERS BAR',None,('Sergio','Waiter',['From up here you see every bend.'],'#ffffff')); P(b,x0+128,d-.7,'F',vending); P(b,x0+6,38,'R',plant,6); [b.downlight(x0+12+26*i,z,r=26) for i in range(6) for z in(20,36)]
            for i in range(3): P(b,x0+164+18*i,17,'F',lambda k:(k.box(-7,7,0,3,-.4,2,'navyp','ControlDesk'),[k.box(-6+4.2*q,-2.6+4.2*q,3.2,5.6,.4,.6,'neon_blue','ControlScreen',nc=1,hx=('#1d4f5a','#2c6b57','#24506e')[q]) for q in range(3)],k.seat(-1.2,1.2,1.8,2.1,3.2,5.2,'char'),k.cyl(0,.9,4.2,.4,1.8,'steel',name='ChairFoot',nc=1),k.box(-1.2,1.2,2.1,4.8,5.2,5.5,'char','ChairBack',nc=1)))
            npc(b,x0+176,26,'F','Ms Clockwork','Race boss',['Every lap, every second. The clock never sleeps.'],'#2c3e5c'); P(b,x0+186,d-.5,'F',lambda k:(k.box(-6,6,2.4,10.6,-.3,0,'dark','LapFrame',nc=1),k.box(-5.7,5.7,2.7,10.3,-.36,-.3,'screen','LapScreen',nc=1,use='screen',ua=dict(Kind='laps',Track='Speedway')))); [b.downlight(x0+160+20*i,z,r=26) for i in range(3) for z in(20,36)]
            # the balcony: over the pit lane, along the whole front
            b.box(-w/2,w/2,-.7,0,-5,14,'concrete','Balcony'); rail2(b,'x',-4.8,-w/2,w/2,0,3.6,'whiteboard',8); [rail2(b,'z',s*(w/2-.1),-4.8,14,0,3.6,'whiteboard',7) for s in(-1,1)]; flatroof(b,-w/2-.8,w/2+.8,-2,d+.8,14,'whiteboard','concrete',1.6,'red'); [b.box(x-.4,x+.4,0,14,-1.6,-.8,'steel','BalconyPost') for x in range(-110,111,44)]; [P(b,x,6,'B',lambda k:[(k.seat(-4.2+2.8*q-1.1,-4.2+2.8*q+1.1,1.6,1.9,-1,1,'red'),k.box(-4.2+2.8*q-1.1,-4.2+2.8*q+1.1,1.9,4.2,1,1.3,'red','SeatBack',nc=1),k.box(-4.2+2.8*q-.9,-4.2+2.8*q+.9,0,1.6,-.6,.8,'dark','SeatLeg',nc=1)) for q in range(4)]) for x in(-88,-44,44,88)]
            b.sign(0,12.4,-2.2,70,2.6,'DREAM SPEEDWAY',st='red',color='#ffffff',d=.3)
A=[('speedway','Race Track and Stands',0,0,'F',4),('sp_pits','Pit Building',-1290,550,'F',4)]
SPEED=Region('Speedway','Dream Speedway',PAD[:4],4,'#ff8a75','#ecd2a6',A,{'Pit Building':'PITS'},{'Pit Building':'#f4f1ec'})
REGIONS=[SPEED]
