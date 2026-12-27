"""Things on flat roofs: cooling machines, vents, skylights, hatches, pipes, a dish, solar panels, path slabs.
fill(b, name) runs by itself for every building (run.py): it only uses roofs where nobody walks and only places that are really free."""
import math, random, zlib
from kit import *
from dress import Space
N=dict(nc=1); NQ=dict(nc=1,noq=1)
def fan(b,x,y,z,d):
    """a fan under a round grid"""
    b.cyl(x,y+.1,z,d,.24,'steel',name='FanRing',**N); b.cyl(x,y+.2,z,d-.24,.06,'black',name='FanHole',**NQ)
    for i in range(2): b.add([x,y+.235,z],[d-.3,.03,d*.16],'zinc_dark',R=turn3(0,45+i*90,0),name='FanBlade',**NQ)
    b.cyl(x,y+.27,z,d*.24,.06,'steel',name='FanHub',**NQ)
def chiller(b,w=6.4,fans=2):
    """a big cooling machine on rails; origin middle"""
    d=3.4
    with b.group('RoofChiller'):
        for z in(-d/2+.3,d/2-.3): b.box(-w/2-.3,w/2+.3,0,.35,z-.15,z+.15,'zinc_dark','Rail')
        b.box(-w/2,w/2,.35,3.3,-d/2,d/2,'lightgrey','Unit'); b.box(-w/2-.05,w/2+.05,3.3,3.45,-d/2-.05,d/2+.05,'zinc','UnitTop',**N)
        for s in(-1,1):
            b.box(-w/2+.3,w/2-1.7,.75,2.95,s*(d/2-.02)-.03,s*(d/2-.02)+.03,'black','CoilHole',**NQ)
            for i in range(4): b.box(-w/2+.25,w/2-1.65,.86+.54*i,1.14+.54*i,s*d/2-.05,s*d/2+.05,'zinc','Louvre',**NQ)
        b.box(w/2-1.45,w/2-.15,.6,3.05,-d/2-.05,-d/2+.02,'zinc','ServiceDoor',**NQ); b.box(w/2-.45,w/2-.33,1.6,2.1,-d/2-.12,-d/2-.05,'black','DoorGrip',**NQ); b.box(w/2-1.2,w/2-.8,2.45,2.8,-d/2-.07,-d/2-.05,'yellow','Plate',**NQ)
        for i in range(fans): fan(b,-w/2+(w-.0)*(i+.5)/fans,3.45,0,min(2.5,w/fans-.4))
        b.rod((w/2,1.0,.5),(w/2+1.1,1.0,.5),.34,'steel','Pipe',**N); b.ball(w/2+1.1,1.0,.5,.36,'steel',name='PipeBend',**NQ); b.rod((w/2+1.1,1.0,.5),(w/2+1.1,.1,.5),.34,'steel','Pipe',**N); b.cyl(w/2+1.1,.08,.5,.8,.16,'zinc_dark',name='PipeFoot',**NQ)
def split(b):
    """small cooling machine with one fan on the side"""
    with b.group('RoofUnit'):
        for x in(-1.0,1.0): b.box(x-.15,x+.15,0,.3,-.75,.75,'rubber','Foot',**N)
        b.box(-1.55,1.55,.3,2.5,-.62,.62,'whiteboard','Unit'); b.box(-1.6,1.6,2.5,2.58,-.67,.67,'zinc','UnitTop',**N); b.cyl(-.35,1.4,-.62,1.8,.1,'black','z','FanHole',**NQ); b.cyl(-.35,1.4,-.68,1.86,.05,'zinc','z','FanRing',**NQ); b.cyl(-.35,1.4,-.7,1.62,.05,'black','z','FanHole',**NQ)
        for i in range(2): b.add([-.35,1.4,-.73],[1.5,.3,.03],'zinc_dark',R=turn3(0,0,35+90*i),name='FanBlade',**NQ)
        [b.box(.75,1.4,.7+.25*i,.8+.25*i,-.65,-.6,'zinc','Louvre',**NQ) for i in range(6)]; b.rod((1.55,.8,.2),(1.95,.8,.2),.14,'black','Hose',**NQ); b.rod((1.95,.8,.2),(1.95,.03,.2),.14,'black','Hose',**NQ)
def vent(b,k=0):
    """vents: 0 round cap, 1 whirling ball, 2 box with a hood"""
    with b.group('RoofVent'):
        if k==0: b.cyl(0,.12,0,1.5,.24,'zinc_dark',name='VentFoot',**N); b.cyl(0,.9,0,.95,1.5,'zinc',name='VentPipe'); b.cyl(0,1.75,0,1.6,.14,'zinc_dark',name='VentCap',**N); b.oval(0,1.86,0,1.5,.4,1.5,'zinc_dark','VentCap')
        elif k==1:
            b.cyl(0,.35,0,1.2,.7,'zinc',name='VentPipe'); b.ball(0,1.2,0,1.5,'steel',name='VentBall',**N); [b.add([.7*math.cos(i*math.pi/3),1.2,.7*math.sin(i*math.pi/3)],[.05,1.05,.24],'zinc_dark',R=turn3(0,-math.degrees(i*math.pi/3)+30,0),name='VentFin',**NQ) for i in range(6)]; b.cyl(0,1.93,0,.6,.1,'zinc_dark',name='VentCap',**NQ)
        else: b.box(-.9,.9,0,1.3,-.9,.9,'zinc','VentBox'); b.box(-1.15,1.15,1.6,1.75,-1.15,1.15,'zinc_dark','VentHood',**N); [b.box(x-.05,x+.05,1.3,1.6,z-.05,z+.05,'zinc_dark','VentLeg',**NQ) for x in(-.8,.8) for z in(-.8,.8)]; b.box(-.75,.75,1.28,1.5,-.75,.75,'black','VentHole',**NQ)
def skylight(b,w=5,d=5):
    """a small glass pyramid on a frame"""
    with b.group('Skylight'):
        t=.3; b.box(-w/2,w/2,0,.8,-d/2,-d/2+t,'whiteboard','SkyFrame'); b.box(-w/2,w/2,0,.8,d/2-t,d/2,'whiteboard','SkyFrame'); [b.box(s*w/2 if s<0 else w/2-t,-w/2+t if s<0 else w/2,0,.8,-d/2+t,d/2-t,'whiteboard','SkyFrame') for s in(-1,1)]
        h=.8+min(w,d)*.26; c=(0,h,0); C=[(-w/2+.1,.8,-d/2+.1),(w/2-.1,.8,-d/2+.1),(w/2-.1,.8,d/2-.1),(-w/2+.1,.8,d/2-.1)]
        for i in range(4): b.tri(C[i],C[(i+1)%4],c,'glass_ext',.08,'SkyGlass',nc=1); b.rod(C[i],c,.14,'whiteboard','SkyBar',**N)
        b.ball(0,h,0,.24,'whiteboard',name='SkyKnob',**NQ)
def hatch(b):
    """the way out for the people who repair things"""
    with b.group('RoofHatch'):
        b.box(-1.5,1.5,0,1.0,-1.7,1.7,'whiteboard','HatchBox'); b.box(-1.62,1.62,1.0,1.18,-1.82,1.82,'zinc','HatchLid',**N); b.box(-.35,.35,1.18,1.26,-1.55,-1.4,'black','HatchGrip',**NQ)
        for s in(-1,1): b.rod((s*1.35,1.0,1.75),(s*1.35,3.3,1.75),.12,'yellow','HatchRail',**N); b.rod((s*1.35,3.3,1.75),(s*1.35,3.3,.6),.12,'yellow','HatchRail',**N); b.rod((s*1.35,3.3,.6),(s*1.35,1.1,.6),.12,'yellow','HatchRail',**N); b.ball(s*1.35,3.3,1.75,.13,'yellow',name='HatchRail',**NQ); b.ball(s*1.35,3.3,.6,.13,'yellow',name='HatchRail',**NQ)
def dish(b):
    """a satellite dish on a pole"""
    with b.group('SatDish'):
        b.box(-.8,.8,0,.2,-.8,.8,'concrete','DishFoot',**N); b.rod((0,.2,0),(0,2.2,0),.2,'steel','DishPole',**N); b.shape([0,2.7,-.2],unit((1,0,0)),unit((0,.88,.47)),[(-.01,-.01),(.01,-.01)],[(-.01,.01),(.01,.01)],.02,'steel','DishPin',noq=1)
        A=turn3(28,0,0); b.add([0,2.75,-.15],[2.7,2.7,.42],'whiteboard',R=A,sh='Oval',name='DishBowl',**N); b.add([0,2.69,-.27],[2.36,2.36,.3],'lightgrey',R=A,sh='Oval',name='DishBowl',**NQ)
        b.rod((0,1.7,-.55),(0,2.75,-1.75),.09,'steel','DishArm',**NQ); b.box(-.16,.16,2.62,2.94,-1.95,-1.65,'black','DishEye',**NQ)
def mast(b):
    """an antenna"""
    with b.group('RoofMast'):
        b.box(-.6,.6,0,.25,-.6,.6,'concrete','MastFoot',**N); b.rod((0,.2,0),(0,9,0),.18,'steel','Mast',**N); [b.rod((-w/2,y,0),(w/2,y,0),.07,'steel','MastRod',**NQ) for y,w in((8.4,1.4),(7.8,1.9),(7.2,2.4))]; [b.rod((s*1.9,.05,q*1.9),(0,5.6,0),.04,'steel','MastRope',**NQ) for s,q in((-1,-1),(1,-1),(0,1.3))]; b.ball(0,9.08,0,.26,'neon_red',name='MastLamp',**NQ)
def tank(b,c='zinc'):
    """a water tank on legs"""
    with b.group('RoofTank'):
        [b.box(x-.14,x+.14,0,1.4,z-.14,z+.14,'zinc_dark','TankLeg') for x in(-1.4,1.4) for z in(-1.4,1.4)]; b.box(-1.7,1.7,1.4,1.6,-1.7,1.7,'zinc_dark','TankFloor'); b.cyl(0,3.4,0,3.4,3.6,c,name='Tank'); [b.cyl(0,y,0,3.48,.1,'zinc_dark',name='TankBand',**NQ) for y in(2.2,3.4,4.6)]; b.oval(0,5.2,0,3.4,.9,3.4,c,'TankTop'); b.cyl(0,5.7,0,.9,.16,'zinc_dark',name='TankLid',**NQ)
        b.rod((1.0,1.5,-1.0),(1.0,.05,-1.0),.22,'steel','Pipe',**NQ)
def solar(b,n=3):
    """a row of tilted sun panels"""
    with b.group('SolarRow'):
        for i in range(n):
            x=(i-(n-1)/2)*3.5; o=b.shape
            with b.at(x,0,0):
                b.slope(-1.65,1.65,-1.1,.45,1.1,1.65,.12,'navyp','SolarPanel',nc=1); b.slope(-1.72,1.72,-1.16,.36,1.16,1.6,.08,'steel','SolarFrame',**NQ)
                b.slope(-.03,.03,-1.08,.54,1.08,1.73,.03,'steel','SolarLine',**NQ); b.slope(-1.6,1.6,-.03,1.12,.03,1.15,.05,'steel','SolarLine',**NQ)
                b.box(-1.36,1.36,0,.12,.9,1.1,'zinc_dark','SolarLeg',**NQ); [b.box(s*1.3-.06,s*1.3+.06,.1,1.5,.95,1.07,'zinc_dark','SolarLeg',**NQ) for s in(-1,1)]
def duct(b,l=9):
    """an air pipe that lies on the roof with a bend down at both ends"""
    with b.group('RoofDuct'):
        b.box(-l/2,l/2,.7,1.9,-.65,.65,'zinc','Duct'); n=max(2,int(l/3)); [b.box(-l/2+l*i/n-.06,-l/2+l*i/n+.06,.64,1.96,-.71,.71,'zinc_dark','DuctBand',**NQ) for i in range(n+1)]; [b.box(s*(l/2-.6)-.65,s*(l/2-.6)+.65,0,.7,-.65,.65,'zinc','Duct',**N) for s in(-1,1)]; [b.box(x-.1,x+.1,0,.7,-.5,.5,'zinc_dark','DuctLeg',**NQ) for x in(-l/6,l/6)]
def pipes(b,l=10):
    """two thin pipes on blocks"""
    with b.group('RoofPipes'):
        [b.rod((-l/2,.42,z),(l/2,.42,z),.2,c,'Pipe',**N) for z,c in((-.25,'steel'),(.25,'copper' if 'copper' in STY else 'steel'))]; [b.box(-l/2+.8+i*(l-1.6)/3-.2,-l/2+.8+i*(l-1.6)/3+.2,0,.32,-.55,.55,'rubber','PipeBlock',**NQ) for i in range(4)]; [b.rod((s*l/2,.42,z),(s*l/2,.02,z),.2,c,'Pipe',**NQ) for s in(-1,1) for z,c in((-.25,'steel'),(.25,'copper' if 'copper' in STY else 'steel'))]
def fill(b,house):
    """returns how many things stand on the roofs"""
    if house.startswith(('tower','lighthouse','camp','streets','bay','pier','island','props','vehicles','train','needle','waterpark')) and house not in('bayvilla','bayfamily','baycourt'): return 0
    sp=Space(b.parts); r=random.Random(zlib.crc32((house+'roof').encode())); home=house.startswith(('villa','family','cottage','court','town','cabin','beachhouse','bayvilla','bayfamily','baycourt')); n=0; old=b.path; made=dict(hatch=0,mast=0,dish=0,tank=0,solar=0)
    D=[p for p in b.parts if p['n']=='RoofDeck' and p['sh']=='Block' and p['R'][1][1]>.99]
    for p in sorted(D,key=lambda p:-p['s'][0]*p['s'][2]):
        t=p['c'][1]+p['s'][1]/2; ex=abs(p['R'][0][0])*p['s'][0]/2+abs(p['R'][0][2])*p['s'][2]/2; ez=abs(p['R'][2][0])*p['s'][0]/2+abs(p['R'][2][2])*p['s'][2]/2; x0,x1,z0,z1=p['c'][0]-ex,p['c'][0]+ex,p['c'][2]-ez,p['c'][2]+ez; area=4*ex*ez
        if area<130 or min(ex,ez)<4.5: continue
        if any(abs(R['y']-t)<1.2 and R['x'][0]<x1-1 and R['x'][1]>x0+1 and R['z'][0]<z1-1 and R['z'][1]>z0+1 for R in b.rooms): continue       # somebody walks here
        if any(q.get('seat') or q.get('use') for q in(sp.P[k] for k in sp.hits([x0,t+.05,z0],[x1,t+6,z1]))): continue
        if any(sp.P[k]['n'] not in('Parapet','Coping','RoofMoulding') and sp.B[k][1][0]-sp.B[k][0][0]>ex and sp.B[k][1][2]-sp.B[k][0][2]>ez for k in sp.hits([x0+1,t+.3,z0+1],[x1-1,t+40,z1-1])): continue   # another floor or roof above it
        def put(fn,w,d,h,tries=26,gap=1.2,edge=2.4,turn=None):
            nonlocal n
            for _ in range(tries):
                face=turn or r.choice('FBLR'); u,v=(w,d) if face in 'FB' else(d,w)
                if x1-x0<u+2*edge or z1-z0<v+2*edge: continue
                x=round(r.uniform(x0+edge+u/2,x1-edge-u/2)*2)/2; z=round(r.uniform(z0+edge+v/2,z1-edge-v/2)*2)/2
                if sp.hits([x-u/2-gap,t+.02,z-v/2-gap],[x+u/2+gap,t+h,z+v/2+gap]): continue
                k=len(b.parts); b.path=['RoofThings']
                with b.at(x,t,z,face): fn(b)
                b.path=old; [sp.add(q) for q in b.parts[k:]]; n+=1; return x,z
        big=area>1400
        if not home:
            if not made['hatch'] and put(hatch,3.3,3.7,3.4,turn='F'): made['hatch']=1
            for _ in range(max(1,min(4,round(area/1100)))): put(lambda k:chiller(k,6.4 if big else 4.6,2 if big else 1),9.2 if big else 7.4,3.8,4)
            if area>500: [put(lambda k:skylight(k,5,5),5,5,2.6,turn='F') for _ in range(min(4,round(area/900)+1))]
            if area>800: put(lambda k:duct(k,9),9,1.6,2.2)
            if area>600 and made['solar']<2: [put(lambda k:solar(k,4),14.2,2.6,2) and made.update(solar=made['solar']+1) for _ in range(2 if big else 1)]
            if not made['tank'] and area>700 and put(tank,3.8,3.8,6): made['tank']=1
        elif area>300: [put(split,3.8,1.6,2.8) for _ in range(2)]; put(lambda k:solar(k,3),10.7,2.6,2) if not made['solar'] and not any(q['n'].startswith('Solar') for q in b.parts) and not made.update(solar=1) else None
        else: put(split,3.8,1.6,2.8)
        for i in range(max(2,min(7,round(area/330)))): put(lambda k,i=i:vent(k,(i+n)%3),1.8,1.8,2.2,gap=.8,edge=1.6)
        if not made['dish'] and put(dish,3,3.8,4.4,edge=1.6): made['dish']=1
        if not made['mast'] and not home and put(mast,4.4,4.4,9.2): made['mast']=1
        put(lambda k:pipes(k,min(10,(x1-x0)*.4)),min(10,(x1-x0)*.4)+.3,1.2,.7,gap=.6,turn='F')
    b.path=old; return n
