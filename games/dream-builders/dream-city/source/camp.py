"""Desert Camp: tents around a fire, a pond with palms, camels, a falcon, a telescope and two dune buggies. World middle -470,-120; the flat sand is y 0 here.
The pond and the track are real ground (src/shared/Dunes.luau): the water is 3.7 studs lower than the sand."""
from common import *
from nature import palm,boulder,tuft,reeds,bush
from houses import tent,coffeetray,floorsofa
from furniture import firepit
from props import npc,lantern,food
from bayprops import telescope
from beasts import petcamel,falcon
from vehicles import buggy
import land, random
CX,CZ=-470,-120; PX,PZ,PR,_=land.PONDS[0]; PX-=CX; PZ-=CZ
def low(x,z): return float(land.height(x+CX,z+CZ)[0])-land.LOW            # height of the sand at a place of the camp
def bigtent(b,w,d,c,c2,inside):
    """a long black tent of goat hair on poles, open at the front; origin the middle of the front, front -Z"""
    with b.group('BigTent'):
        b.box(-w/2,w/2,0,.10,0,d,c,'TentCarpet'); [b.box(-w/2+.4+i*(w-.8)/2,-w/2+.4+(i+1)*(w-.8)/2-.4,.10,.14,.6,d-.6,(c2,'cream')[i%2],'TentRug',nc=1) for i in range(2)]
        n=max(2,round(w/9)); X=[-w/2+w*i/n for i in range(n+1)]; H=lambda i:9.2 if 0<i<n else 7.8
        for i,x in enumerate(X):
            b.rod((x,0,0),(x,H(i)-1.6,0),.3,'trunk','TentPole',nc=1); b.rod((x,0,d*.5),(x,H(i),d*.5),.34,'trunk','TentPole',nc=1); b.rod((x,0,d),(x,5.4,d),.3,'trunk','TentPole',nc=1); b.rod((x,H(i)-1.6,0),(x,0,-5.5),.09,'rope','TentRope',nc=1); b.rod((x,0,-5.6),(x,.7,-5.3),.18,'trunk','TentPeg',nc=1); b.rod((x,5.4,d),(x,0,d+4),.09,'rope','TentRope',nc=1)
        for i in range(n):                                                    # the cloth hangs a little between the poles
            a,q=X[i],X[i+1]; h0,h1=H(i),H(i+1); m=(a+q)/2; k=.45
            for (z0,e0),(z1,e1) in(((-.8,-1.9),(d*.5,0)),((d*.5,0),(d+.4,-3.9))):
                f=lambda x,h,e:h+e-(k if x==m else 0); hm=(h0+h1)/2
                for u,v,hu,hv in((a,m,h0,hm),(m,q,hm,h1)): b.quad((u,f(u,hu if e0>-3 else 9,e0),z0),(v,f(v,hv,e0),z0),(v,f(v,hv,e1) if e1>-3 else 5.5-(k if v==m else 0),z1),(u,f(u,hu,e1) if e1>-3 else 5.5-(k if u==m else 0),z1),('charwood','dark')[i%2],.12,'TentRoof',mat='Fabric')
        for s in(-1,1): b.box(s*w/2-.07,s*w/2+.07,.05,5.6,.8,d,'charwood','TentSide',mat='Fabric'); [b.box(s*w/2-.1,s*w/2+.1,y,y+.35,.83,d-.13,k_,'TentStripe',nc=1) for y,k_ in((1.5,c),(2.2,'cream'),(2.9,c2),(4.4,c))]
        b.box(-w/2,w/2,.05,5.4,d-.08,d+.06,'charwood','TentBack',mat='Fabric'); [b.box(-w/2+.12,w/2-.12,y,y+.35,d-.115,d-.07,k_,'TentStripe',nc=1) for y,k_ in((1.5,c),(2.2,'cream'),(2.9,c2),(4.4,c))]
        m=round(w/1.3); [b.oval(-w/2+w*(i+.5)/m,5.45 if n*(i+.5)/m%1 and True else 5.5,-.86,.16,.62,.16,(c,'cream',c2)[i%3],'Tassel') for i in range(m)]
        for i in range(n):
            x=(X[i]+X[i+1])/2; b.rod((x,8.1,d*.5),(x,6.5,d*.5),.05,'dark','LampRope',nc=1); b.box(x-.32,x+.32,5.5,6.4,d*.5-.32,d*.5+.32,'neon',name='Shade',nc=1,light=[20,.85],use='lamp'); b.box(x-.4,x+.4,6.4,6.55,d*.5-.4,d*.5+.4,'brass','LanternTop',nc=1); b.box(x-.4,x+.4,5.36,5.5,d*.5-.4,d*.5+.4,'brass','LanternFoot',nc=1); [b.box(x+u*.33-.04,x+u*.33+.04,5.5,6.4,d*.5+v*.33-.04,d*.5+v*.33+.04,'brass','LanternBar',nc=1) for u in(-1,1) for v in(-1,1)]
        inside(b)
def majlis(b):
    P(b,0,13.6,'F',floorsofa,24,'carpet_red','navy',y=.12); P(b,-12.6,7.2,'R',floorsofa,8,'carpet_red','mustard',y=.12); P(b,12.6,7.2,'L',floorsofa,8,'carpet_red','mustard',y=.12); P(b,0,7.4,'F',coffeetray,y=.12); P(b,-7,8.2,'F',brazier,y=.12)
    with b.at(8.4,.12,10): b.rod((0,0,0),(.5,2.6,0),.14,'oakw','OudNeck',nc=1); b.oval(-.06,.5,0,1.1,1.5,.6,'oak','Oud'); b.cyl(-.02,.6,-.3,.34,.04,'dark','z','OudHole',nc=1); [b.rod((-.06+.05*i,.2,-.32),(.42+.03*i,2.5,-.1),.02,'cream','OudString',nc=1) for i in range(4)]
def brazier(b):
    """a brass bowl with glowing coal and coffee pots on it"""
    with b.group('Brazier'):
        b.cyl(0,.35,0,1.0,.7,'brass',name='BowlFoot',nc=1); b.cyl(0,.85,0,2.2,.4,'brass',name='Bowl'); b.cyl(0,1.07,0,1.9,.08,'charwood',name='Coal',nc=1); [b.oval(.55*math.cos(i*1.26),1.13,.55*math.sin(i*1.26),.42,.26,.36,('neon_red','charwood','neon_amber')[i%3],'Coal') for i in range(5)]
        for x,z,s in((-.4,.1,1.),(.5,-.2,.8)): b.oval(x,1.55*s+.1,z,.62*s,.8*s,.62*s,'brass','CoffeePot'); b.cyl(x,1.55*s+.55*s,z,.3*s,.4*s,'brass',name='CoffeePot',nc=1); b.rod((x,1.6*s,z-.25*s),(x,2.05*s,z-.75*s),.1,'brass','Spout',nc=1); b.ball(x,2.35*s,z,.16,'brass',name='CoffeePot',nc=1)
def kitchen(b):
    with b.group('CampKitchen'):
        b.box(-5.4,5.4,.1,1.3,5.2,8.2,'walnut','LowTable'); b.box(-5.6,5.6,1.3,1.46,5.0,8.4,'oakw','LowTable'); b.box(-5.2,5.2,1.46,1.49,5.5,7.9,'carpet_teal','TableCloth',nc=1)
        [food(b,-4.4+1.9*i,1.49,6.1,i) for i in range(5)]; b.cyl(3.6,1.62,7.2,1.9,.26,'cobble',name='Bowl',nc=1); [b.oval(3.6+.5*math.cos(i),1.82,7.2+.5*math.sin(i),.34,.24,.24,'choc','Dates') for i in range(7)]; b.cyl(-4.2,2.0,7.4,.7,1.0,'aqua',name='WaterJug',nc=1); [b.cyl(-3.3+.5*i,1.66,7.4,.3,.34,'whiteboard',name='Cup',nc=1) for i in range(4)]
        b.box(-1.0,1.0,1.49,2.5,7.0,7.6,'oakw','MenuBoard',nc=1,use='order',ua=dict(Items='Dates|Arabic coffee|Mint tea|Flat bread|Grilled corn|Lentil soup',What='Camp kitchen')); b.sign(0,2.0,6.98,1.8,.8,'MENU',st='oakw',color='#4a2f1a',d=.03)
        for i,(x,z) in enumerate(((-3.6,3.6),(0,3.4),(3.6,3.6),(-7.4,6.8),(7.4,6.8))): b.cyl(x,.38,z,2.3,.56,('mustard','clay','teal','clay','mustard')[i],name='FloorCushion',nc=1); b.cyl(x,.68,z,2.0,.12,('mustard','clay','teal','clay','mustard')[i],name='FloorCushion',nc=1); b.box(x-.7,x+.7,.6,.76,z-.7,z+.7,'mustard','Seat',seat=1,nc=1,tr=1)
        for i in range(3): b.oval(-8.6+1.7*i,.9,10.6,1.5,1.6,1.4,('sand','cream','sand')[i],'Sack'); b.cyl(-8.6+1.7*i,1.72,10.6,.6,.3,'rope',name='SackTop',nc=1)
        b.box(5.2,8.8,.1,2.6,10,11.6,'oakw','Shelf',nc=1); [b.cyl(5.8+.8*i,3.0,10.8,.6,.8,('clay','cobble','teal','clay')[i],name='Pot_'+str(i),nc=1) for i in range(4)]
def sleeptent(b,c='clay'):
    """a small white tent with a bed on the carpet; origin the middle of the front"""
    w,d,h=9,11,8
    with b.group('SleepTent'):
        b.box(-w/2,w/2,0,.12,0,d,c,'TentCarpet'); b.rod((0,0,.1),(0,h,.1),.24,'trunk','TentPole',nc=1); b.rod((0,0,d-.1),(0,h,d-.1),.24,'trunk','TentPole',nc=1); b.rod((0,h,-.8),(0,h,d+.8),.26,'trunk','TentPole',nc=1)
        for s in(-1,1):
            b.quad((0,h+.05,-.5),(s*(w/2+.5),2.6,-.5),(s*(w/2+.5),2.6,d+.4),(0,h+.05,d+.4),'cream',.12,'TentRoof',mat='Fabric'); b.box(s*w/2-.06,s*w/2+.06,.05,3.1,0,d,'cream','TentSide',mat='Fabric'); b.box(s*w/2-.09,s*w/2+.09,1.2,1.6,.03,d-.08,c,'TentStripe',nc=1); [b.oval(s*(.5+.62*i),h-.35-.72*i,-.56,.14,.5,.14,(c,'mustard')[i%2],'Tassel') for i in range(7)]
            b.quad((s*.25,h-.6,.02),(s*w/2,2.9,.02),(s*w/2,0.1,.02),(s*(w/2-1.1),0.1,.02),'linen',.08,'TentDoor',mat='Fabric'); [b.rod((s*(w/2+.5),2.6,z),(s*(w/2+3),0,z),.07,'rope','TentRope',nc=1) for z in(.4,d-.4)]
        b.tri((0,h-.05,d),(-w/2,2.9,d),(w/2,2.9,d),'cream',.1,'TentBack',mat='Fabric'); b.box(-w/2,w/2,.05,2.95,d-.06,d+.06,'cream','TentBack',mat='Fabric')
        P(b,-1.2,10.6,'F',bed,5,c,'mustard','oakw',y=.12); b.box(2.4,4,.12,1.7,8.6,10.2,'oakw','Chest'); b.box(2.3,4.1,1.7,1.85,8.5,10.3,'walnut','Chest',nc=1); b.box(2.95,3.45,1.85,2.65,9.2,9.7,'neon',name='Shade',nc=1,light=[12,.6],use='lamp'); b.box(2.85,3.55,2.65,2.77,9.1,9.8,'brass','LanternTop',nc=1)
def stars(b):
    """a round floor of wood for looking at the stars"""
    with b.group('StarDeck'):
        b.cyl(0,.25,0,17,.5,'oakw',name='Deck'); [b.box(-8.2+1.37*i-.02,-8.2+1.37*i+.02,.5,.515,-math.sqrt(max(0,8.4**2-(-8.2+1.37*i)**2)),math.sqrt(max(0,8.4**2-(-8.2+1.37*i)**2)),'dark','DeckGap',nc=1) for i in range(1,12)]; b.cyl(0,.12,0,18.4,.24,'oakw',name='DeckStep')
        P(b,3.4,-1.5,'F',telescope,'The stars',y=.5)
        for i,(x,z,t) in enumerate(((-4.6,-2.6,-14),(-3.4,2.8,-30),(1.6,4.6,8))):
            with b.at(x,.5,z,turn=t): b.box(-1.3,1.3,0,.45,-3.2,1.6,('navy','teal','clay')[i],'Mattress',use='lie',seat=1) if False else None; b.box(-1.3,1.3,0,.4,-3.0,1.4,('navy','teal','clay')[i],'StarCushion'); b.slope(-1.3,1.3,1.2,.3,2.6,1.9,.4,('navy','teal','clay')[i],'StarCushion',nc=1); b.oval(0,1.35,2.0,2.0,.5,.8,'mustard','Cushion'); b.box(-.9,.9,.4,.55,-.5,1.2,'mustard','Seat',seat=1,nc=1,tr=1)
        with b.at(-6.2,.5,5.2,turn=130): b.box(-.12,.12,0,4,.0,.24,'oakw','BoardLeg',nc=1); b.box(-2,2,2.2,5,-.1,.08,'navyp','StarMap',nc=1); [b.ball(x,y,-.12,d,'whiteboard',name='Star',nc=1) for x,y,d in((-1.5,4.4,.14),(-.9,4.1,.12),(-.3,4.0,.12),(.2,3.7,.14),(.3,3.2,.12),(1.1,3.1,.12),(1.2,3.7,.14),(-1.2,2.8,.1),(-.6,2.6,.12))]; [b.beam((*p,-.11),(*q,-.11),.03,.02,'aqua','StarLine',up=(0,0,1),nc=1) for p,q in(((-1.5,4.4),(-.9,4.1)),((-.9,4.1),(-.3,4.0)),((-.3,4.0),(.2,3.7)),((.2,3.7),(.3,3.2)),((.3,3.2),(1.1,3.1)),((1.1,3.1),(1.2,3.7)),((1.2,3.7),(.2,3.7)))]
def well(b):
    with b.group('OldWell'):
        n=12
        for k in range(3): [b.add([2.1*math.cos((i+.5*(k%2))*2*math.pi/n),.45+.85*k,2.1*math.sin((i+.5*(k%2))*2*math.pi/n)],[.75,.83,1.15],'sandstone',R=turn3(0,-math.degrees((i+.5*(k%2))*2*math.pi/n),0),name='WellStone',hx=tint('#c9a77c',(1.,.93,1.06)[(i+k)%3])) for i in range(n)]
        b.cyl(0,.6,0,3.5,.2,'glass',name='WellWater',nc=1,hx='#3f6f7a'); [b.rod((s*2.2,0,0),(s*2.2,7,0),.36,'trunk','WellPost',nc=1) for s in(-1,1)]; b.rod((-2.6,6.6,0),(2.6,6.6,0),.32,'trunk','WellPost',nc=1); b.cyl(0,6.6,0,.8,1.2,'oakw','x','WellWheel',nc=1); b.rod((0,6.3,.35),(0,3.4,.35),.08,'rope','WellRope',nc=1); b.cyl(0,2.95,.35,.9,.9,'oakw',name='WellPail',nc=1); b.cyl(0,3.1,.35,.96,.1,'dark',name='WellPail',nc=1); b.rod((2.6,6.6,0),(3.1,5.9,0),.14,'steel','WellHandle',nc=1)
def camp(b):
    b.start=(56,2); r=random.Random(5); FX,FZ=24,-4; T=lambda x,z,f,fn,*a,**k:P(b,x,z,f,fn,*a,y=low(x,z)+k.pop('y',0),**k)
    b.box(-74,74,-1,0,-74,74,'sand','TestGround')
    with b.group('DesertCamp'):
        T(FX,FZ,'F',firepit)
        for i in range(8):                                                    # logs with cushions around the fire; free ways in the east and west
            a=math.radians(22.5+45*i); x,z=FX+7.6*math.cos(a),FZ+7.6*math.sin(a)
            with b.at(x,0,z,turn=-math.degrees(a)+90): b.rod((-2.1,.75,0),(2.1,.75,0),1.4,'trunk','LogSeat'); b.box(-1.7,1.7,1.36,1.56,-.6,.6,('carpet_red','carpet_teal','mustard','navy')[i%4],'LogCushion',nc=1); b.seat(-1.2,1.2,1.42,1.58,-.6,.6,('carpet_red','carpet_teal','mustard','navy')[i%4])
        P(b,FX,-28,'B',bigtent,27,14,'carpet_red','mustard',majlis); P(b,FX+4,33,'F',bigtent,24,13,'carpet_teal','clay',kitchen)
        for x,z,f,c in((-12,-40,'B','clay'),(-30,-42,'B','teal'),(-48,-34,'B','navy')): P(b,x,z,f,sleeptent,c)
        P(b,-9,62,'F',stars); P(b,7,20,'F',well)
        for x,z,t,n,c,q in((-38,-14,-150,'Sahra','carpet_teal',1.),(-22,-19,-195,'Dahab','carpet_red',.9),(-55,-10,-120,'Qamar','navy',1.12)):
            with b.at(x,low(x,z),z,turn=t): petcamel(b,n,c,q)
        with b.group('CamelRail'): [b.rod((x,-.4,-27.5),(x,3.4,-27.5),.4,'trunk','RailPost',nc=1) for x in(-58,-48,-38,-28,-18)]; [b.rod((-58,y,-27.5),(-18,y,-27.5),.26,'trunk','RailBar',nc=1) for y in(1.7,3.1)]; b.box(-44,-34,0,1.5,-26.6,-24.6,'oakw','FoodTrough'); b.box(-43.7,-34.3,1.5,1.58,-26.3,-24.9,'straw','Hay',nc=1); [b.oval(-43+1.3*i,1.7,-25.6+.3*(i%2),1.5,.6,1.1,'straw','Hay') for i in range(7)]
        P(b,42,-14,'L',falcon); P(b,46,-24,'L',lambda k:(k.box(-2.2,2.2,0,1.6,-1.2,1.2,'oakw','Chest'),k.box(-2.3,2.3,1.6,1.75,-1.3,1.3,'walnut','Chest',nc=1),k.sign(0,.9,-1.2,3.4,.9,'DATES FOR CAMELS',st='oakw',color='#4a2f1a',d=.06),till(k,'Dates|Meat|Carrot','Animal food',1.75)))
        with b.group('BuggyPark'):
            for i,c in enumerate(('paint_orange','paint_blue')): P(b,50+11*i,24,'F',buggy,c)
            for x in(44.2,55.5,67): b.rod((x,.2,16),(x,.2,31),.5,'trunk','ParkLog',nc=1)
            P(b,44,35,'F',lambda k:(k.rod((0,0,0),(0,5.6,0),.3,'trunk','BoardLeg',nc=1),k.sign(0,4.8,-.1,5,1.5,'DUNE BUGGIES',st='oakw',color='#4a2f1a',d=.14)))
        # lamps on ropes around the fire place
        Q=[(FX+16*math.cos(a),FZ+15*math.sin(a)) for a in[math.radians(q) for q in(30,90,150,210,270,330)]]
        with b.group('RopeLamps'):
            for i,(x,z) in enumerate(Q): b.rod((x,0,z),(x,8.6,z),.3,'trunk','LampPost',nc=1); b.ball(x,8.7,z,.5,'brass',name='LampPostTop',nc=1)
            for i in range(6):
                if i==5: continue                                           # open towards the way in
                (x0,z0),(x1,z1)=Q[i],Q[i+1]; pt=lambda t:(x0+(x1-x0)*t,8.4-4*1.3*t*(1-t),z0+(z1-z0)*t); [b.rod(pt(j/6),pt((j+1)/6),.07,'dark','LampRope',nc=1) for j in range(6)]; [b.ball(pt(j/6)[0],pt(j/6)[1]-.22,pt(j/6)[2],.36,'neon',name='Bulb',nc=1,tag='DreamNight') for j in range(1,6)]
            for x,z in(Q[1],Q[4]): b.ball(x,8.0,z,.4,'neon',name='Shade',nc=1,light=[30,.7],tag='DreamNight')
        # the pond: palms, reeds, stones
        with b.group('Oasis'):
            for i in range(11):
                a=math.radians(20+31*i); d=PR*r.uniform(.74,.95); x,z=PX+d*math.cos(a),PZ+d*math.sin(a); P(b,x,z,'F',palm,r.choice((13,15,17,19)),1,y=low(x,z)-.3)
            for i in range(26): a=r.uniform(0,6.28); d=PR*r.uniform(.56,.66); x,z=PX+d*math.cos(a),PZ+d*math.sin(a); reeds(b,x,low(x,z),z,r.choice((4,5,6)))
            for i in range(46): a=r.uniform(0,6.28); d=PR*r.uniform(.62,1.02); x,z=PX+d*math.cos(a),PZ+d*math.sin(a); tuft(b,x,low(x,z)-.05,z,r.uniform(1.4,2.6))
            for i in range(12): a=r.uniform(0,6.28); d=PR*r.uniform(.55,1.); x,z=PX+d*math.cos(a),PZ+d*math.sin(a); P(b,x,z,'F',boulder,r.uniform(1.2,3.2),r.choice(('sandstone','stone')),0,i%5,y=low(x,z)-.2)
            for i in range(7): a=r.uniform(0,6.28); d=PR*r.uniform(.8,1.); x,z=PX+d*math.cos(a),PZ+d*math.sin(a); P(b,x,z,'F',bush,r.uniform(1.6,2.6),y=low(x,z)-.1)
        for i in range(30):                                                   # dry grass and stones here and there
            a=r.uniform(0,6.28); d=r.uniform(50,73); x,z=d*math.cos(a),d*math.sin(a)
            if x>40 and abs(z-2)<9 or math.hypot(x-PX,z-PZ)<PR or math.hypot(x+9,z-62)<12 or 40<x<72 and 14<z<38: continue
            tuft(b,x,-.05,z,r.uniform(1.4,2.4),('#a59a5c','#b8a868','#8f8f55')) if i%3 else P(b,x,z,'F',boulder,r.uniform(1.2,2.8),'sandstone',0,i%5,y=-.1)
        with b.group('CampArch'),b.at(64,0,2,'R'):
            for s in(-1,1): b.rod((s*6.6,-.5,0),(s*6.2,9.4,0),.7,'trunk','ArchPost'); b.rod((s*6.6,0,1.6),(s*6.25,8,0),.3,'trunk','ArchPost',nc=1); P(b,s*6.4,-.4,'F',lantern,4.6,'brass',14)
            b.rod((-7.4,9.2,0),(7.4,9.2,0),.6,'trunk','ArchBeam',nc=1); [b.oval(-6.4+1.6*i,8.55,-.1,.2,1.0,.2,('carpet_red','cream','carpet_teal')[i%3],'Tassel') for i in range(9)]; b.sign(0,10.6,.1,9,1.9,'DESERT CAMP',st='oakw',color='#4a2f1a',d=.24); P(b,0,.2,'B',lambda k:k.sign(0,10.6,.1,9,1.9,'SEE YOU SOON!',st='oakw',color='#4a2f1a',d=.24))
        npc(b,40,-6,'R','Salem','Camp host',['Welcome to the Desert Camp! Sit down at the fire.','The two buggies are for everybody. Try the big dunes!','When the sun goes down, the lamps come on.'],'#e9e2d2','#c9b48a'); npc(b,FX+9,42,'F','Huda','Camp cook',['Dates and coffee first. That is how we welcome guests.','The soup is still hot. Take a bowl!'],'#8a4b5c','#3a3030')
        npc(b,-31,-22,'R','Faris','Camel friend',['Sahra, Dahab and Qamar love dates.','A camel does not keep water in its hump. It is fat, for long trips!','Come from the side, so they can see you.'],'#5a7a4a','#c9b48a'); npc(b,-4,56,'F','Layla','Star guide',['Out here the sky is really dark. Look through the telescope!','Long ago people found their way through the desert with the stars.'],'#33507a','#2f3237',y=.4)
        npc(b,46,-10,'L','Zayed','Falconer',['This is Saqr. He is faster than any car in the city.','Falcons see a tiny thing from far, far away.'],'#7a5238','#e9e2d2')
