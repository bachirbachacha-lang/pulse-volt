"""Small things along the streets of both cities: kerbs, drains, manholes, patches, stop lines, road signs, hydrants, post boxes, bikes, posters, puddles."""
import math, random, json, os
from common import *
import roads
R0=-.6                                                                # top of the asphalt
def kerbs(b,rects,skip=()):
    """a stone edge along every border between road and pavement. rects: all road rectangles"""
    X=sorted({v for r in rects for v in r[:2]}); Z=sorted({v for r in rects for v in r[2:]}); on=lambda x,z:any(r[0]<x<r[1] and r[2]<z<r[3] for r in rects); L=[]
    def run(ax,fix,A,test):
        cur=None
        for p,q in zip(A,A[1:]):
            m=(p+q)/2; s=test(m)
            if cur and cur[2]==s: cur[1]=q
            else:
                if cur and cur[2]: L.append((ax,fix,*cur))
                cur=[p,q,s]
        if cur and cur[2]: L.append((ax,fix,*cur))
    for x in X: run('x',x,Z,lambda z:(on(x+.01,z)-on(x-.01,z)))                     # +1: road on the right side of the line
    for z in Z: run('z',z,X,lambda x:(on(x,z+.01)-on(x,z-.01)))
    for ax,f,p,q,s in L:
        if any(k[0]==ax and abs(k[1]-f)<.1 and k[2]<=p+.1 and k[3]>=q-.1 for k in skip): continue
        u,v=(f-.55,f+.02) if s>0 else (f-.02,f+.55); n=max(1,math.ceil((q-p)/400))
        for i in range(n):
            a,c=p+(q-p)*i/n,p+(q-p)*(i+1)/n
            b.box(u,v,-.62,-.03,a,c,'concrete','Kerb',nc=1,hx='#c4bfb5') if ax=='x' else b.box(a,c,-.62,-.03,u,v,'concrete','Kerb',nc=1,hx='#c4bfb5')
    return L
def flat(b,x0,x1,z0,z1,st,name,y=.02,**k): b.box(x0,x1,R0-.05,R0+y,z0,z1,st,name,nc=1,noq=1,**k)
def drain(b,x,z,ax):
    w,l=(.95,1.8) if ax=='x' else (1.8,.95); flat(b,x-w/2,x+w/2,z-l/2,z+l/2,'dark','Drain',.022); b.box(x-w/2+.12,x+w/2-.12,R0-.05,R0+.035,z-l/2+.12,z+l/2-.12,'steel','DrainGrid',nc=1,noq=1,hx='#4b4e52',mat='DiamondPlate')
def manhole(b,x,z): b.cyl(x,R0,z,2.7,.05,'dark',name='Manhole',nc=1,noq=1,hx='#36383b'); b.cyl(x,R0,z,2.35,.075,'steel',name='ManholeCover',nc=1,noq=1,hx='#5c5f63',mat='DiamondPlate')
def patches(b,rects,r,every=1900):
    """repaired pieces of road, a little darker or lighter, and lines of tar"""
    for x0,x1,z0,z1 in rects:
        for i in range(int((x1-x0)*(z1-z0)/every)):
            w,l=r.uniform(2,5),r.uniform(3,9); w,l=(w,l) if z1-z0>x1-x0 else (l,w); x,z=r.uniform(x0+w,x1-w),r.uniform(z0+l,z1-l); f=r.choice((.86,.9,1.1)); flat(b,x-w/2,x+w/2,z-l/2,z+l/2,'asphalt','Patch',.008,hx=tint('#4c4d50',f)); b.used['_patch']=b.used.get('_patch',0)+1
            if i%3==0: a=r.uniform(-20,20)+(90 if x1-x0>z1-z0 else 0); b.add([r.uniform(x0+3,x1-3),R0+.002,r.uniform(z0+4,z1-4)],[.14,.03,r.uniform(5,11)],'dark','Block',turn3(0,a,0),'TarLine',nc=1,noq=1,hx='#2c2d2f')
def stopline(b,x,z,way,w=11): 
    """a white line where cars wait. (x, z) the middle of the road, way the driving direction"""
    if way[1]: s=-way[1]; b.box(*sorted((x+s*.7,x+s*w)),R0-.05,R0+.03,z-.5+way[1]*1.2,z+.5+way[1]*1.2,'line','StopLine',nc=1,noq=1)
    else: s=way[0]; b.box(x-.5+way[0]*1.2,x+.5+way[0]*1.2,R0-.05,R0+.03,*sorted((z+s*(.7 if abs(z+92)>1 else 3.4),z+s*(w if abs(z+92)>1 else 17.3))),'line','StopLine',nc=1,noq=1)
def arrow(b,x,z,turn,kind='on'):
    """an arrow on the road for the driver. -Z is forward"""
    with b.at(x,R0,z,turn=turn): b.box(-.22,.22,-.05,.028,-1.6,3,'line','RoadArrow',nc=1,noq=1); b.tri((-1.0,.028,-1.5),(1.0,.028,-1.5),(0,.028,-3.6),'line',.05,'RoadArrow')
def roadsign(b,kind):
    n=dict(nc=1); b.cyl(0,.12,0,.62,.24,'concrete',name='SignFoot',**n); b.cyl(0,4.6,0,.2,9.2,'zinc',name='SignPole',**n)
    def disc(st,d,z,y=8.2): b.cyl(0,y,z,d,.06,st,'z','SignPlate',**n)
    if kind=='speed': disc('red',2.3,-.17); disc('whiteboard',1.78,-.2); b.sign(0,8.2,-.24,1.5,1.0,'40',st='whiteboard',color='#1d1f22',d=.02)
    elif kind=='stop': [b.add([0,8.2,-.17],[2.3,.955,.07],'red','Block',turn3(0,0,45*i),'SignPlate',**n) for i in range(4)]; b.sign(0,8.2,-.225,2.0,.8,'STOP',st='red',color='#ffffff',d=.02)
    elif kind=='park': b.box(-1.05,1.05,7.1,9.2,-.2,-.12,'blue','SignPlate',**n); b.sign(0,8.15,-.23,1.6,1.7,'P',st='blue',color='#ffffff',d=.03)
    elif kind=='cross':
        b.box(-1.1,1.1,7.05,9.25,-.2,-.12,'blue','SignPlate',**n); b.tri((-.92,7.25,-.215),(.92,7.25,-.215),(0,9.05,-.215),'whiteboard',.03,'SignPlate'); b.cyl(0,8.2,-.24,.26,.03,'dark','z','SignMan',**n); b.box(-.1,.1,7.75,8.05,-.255,-.225,'dark','SignMan',**n); [b.beam((0,7.78,-.24),(s*.24,7.4,-.24),.1,.03,'dark','SignMan',up=(0,0,1),**n) for s in(-1,1)]
    elif kind=='children': b.add([0,8.3,-.17],[1.75,1.75,.07],'yellow','Block',turn3(0,0,45),'SignPlate',**n); b.sign(0,8.3,-.225,1.9,.62,'SCHOOL',st='yellow',color='#1d1f22',d=.02); b.sign(0,6.75,-.2,1.9,.6,'20',st='whiteboard',color='#1d1f22',d=.05)
def hydrant(b):
    n=dict(nc=1); b.cyl(0,.1,0,1.0,.2,'red',name='Hydrant',**n); b.cyl(0,.95,0,.62,1.6,'red',name='Hydrant',**n); b.ball(0,1.78,0,.66,'red',name='Hydrant',**n); b.cyl(0,2.12,0,.2,.22,'steel',name='Hydrant',**n); b.cyl(0,1.65,0,.78,.12,'red',name='Hydrant',**n); b.cyl(0,1.2,0,.34,1.06,'steel','x','HydrantCap',**n); b.cyl(0,1.2,-.36,.42,.2,'steel','z','HydrantCap',**n)
def cabinet(b):
    n=dict(nc=1); b.box(-1.5,1.5,0,.25,-.65,.65,'concrete','PowerFoot',**n); b.box(-1.4,1.4,.25,3.6,-.55,.55,'trim_grey','PowerBox',hx='#8f978f'); b.box(-1.5,1.5,3.6,3.72,-.65,.65,'trim_grey','PowerTop',**n,hx='#7d857d'); b.box(-.02,.02,.35,3.5,-.57,-.55,'dark','PowerGap',**n); [b.box(s*.12,s*.2,1.7,2.3,-.62,-.55,'dark','PowerHandle',**n) for s in(-1,1)]; [b.box(-1.1,-.35,.6+.16*i,.66+.16*i,-.58,-.55,'dark','PowerVent',**n) for i in range(4)]; b.tri((.45,2.6,-.57),(1.05,2.6,-.57),(.75,3.12,-.57),'yellow',.03,'PowerSign')
def postbox(b):
    n=dict(nc=1); b.box(-.8,.8,0,.3,-.7,.7,'dark','PostFoot',**n); b.box(-.9,.9,.3,3.6,-.8,.8,'yellow','PostBox',hx='#e2a92c'); b.cyl(0,3.6,0,1.6,1.8,'yellow','x','PostTop',**n,hx='#e2a92c'); b.box(-.62,.62,3.25,3.42,-.85,-.78,'dark','PostSlot',**n); b.box(-.7,.7,3.45,3.55,-.98,-.78,'yellow','PostLip',**n,hx='#c8921f'); b.sign(0,2.35,-.83,1.5,.62,'POST',st='navyp',color='#ffffff',d=.05); b.box(-.55,.55,1.0,1.75,-.84,-.8,'whiteboard','PostTimes',**n)
def bollards(b,k=3):
    for i in range(k): b.cyl(0,1.2,3*i-1.5*(k-1),.55,2.4,'dark',name='Bollard',nc=1); b.cyl(0,2.4,3*i-1.5*(k-1),.66,.14,'dark',name='BollardTop',nc=1); b.cyl(0,2.0,3*i-1.5*(k-1),.58,.2,'whiteboard',name='BollardRing',nc=1)
def meter(b): b.cyl(0,1.9,0,.2,3.8,'zinc',name='MeterPole',nc=1); b.box(-.42,.42,3.8,5.0,-.32,.32,'dark','Meter',nc=1); b.cyl(0,5.0,0,.64,.84,'dark','x','MeterTop',nc=1); b.box(-.28,.28,4.5,4.9,-.35,-.31,'neon_blue','MeterScreen',nc=1,hx='#bfe3ff'); b.box(-.05,.05,4.1,4.35,-.35,-.31,'steel','MeterSlot',nc=1)
def bike(b,c='blue'):
    """a bicycle that leans a little on its stand, along Z"""
    n=dict(nc=1,noq=1); h=dict(blue='#2f6fb3',red='#c23b34',green='#3d8a5f',cream='#e8dcc0',black='#2b2d31')[c]; r=1.12
    for z in(-1.75,1.75):
        for i in range(10): a,q=i*math.pi/5,(i+1)*math.pi/5; b.rod((0,r+r*math.cos(a),z+r*math.sin(a)),(0,r+r*math.cos(q),z+r*math.sin(q)),.15,'tyre','BikeTyre',**n)
        [b.beam((0,r+r*.94*math.cos(a),z+r*.94*math.sin(a)),(0,r-r*.94*math.cos(a),z-r*.94*math.sin(a)),.035,.035,'steel','BikeSpoke',**n) for a in(.3,.3+math.pi/3,.3+2*math.pi/3)]; b.cyl(0,r,z,.24,.3,'steel','x','BikeHub',**n)
    F=lambda p,q,d=.14:b.rod(p,q,d,'steel','BikeFrame',**n,hx=h); crank,seat,head,fork=(0,1.05,.2),(0,2.75,.75),(0,2.75,-1.15),(0,2.3,-1.25)
    F(crank,seat); F(seat,head); F(crank,fork); F(crank,(0,r,1.75),.1); F((0,2.55,.7),(0,r,1.75),.09); F(head,(0,r,-1.75),.11); b.rod(seat,(0,3.05,.86),.09,'steel','BikePost',**n); b.oval(0,3.12,.95,.5,.2,.95,'black','BikeSaddle'); b.rod(head,(0,3.35,-1.02),.1,'steel','BikePost',**n)
    [b.rod((0,3.35,-1.02),(s*.8,3.42,-.8),.1,'dark','BikeBar',**n) for s in(-1,1)]; b.cyl(0,1.05,.2,.62,.07,'steel','x','BikeCog',**n); b.rod((-.26,1.05,.2),(-.26,.55,.45),.08,'steel','BikePedal',**n); b.rod((.26,1.05,.2),(.26,1.55,-.05),.08,'steel','BikePedal',**n)
def bikerack(b,cs=('blue','red')):
    """along the kerb, bikes across"""
    for i in range(3): x=-2.6+2.6*i; b.rod((x,0,-.9),(x,2.5,-.9),.16,'steel','RackBar',nc=1); b.rod((x,2.5,-.9),(x,2.5,.9),.16,'steel','RackBar',nc=1); b.rod((x,2.5,.9),(x,0,.9),.16,'steel','RackBar',nc=1)
    for i,c in enumerate(cs):
        with b.at(-1.95+2.6*i,0,.1,turn=4-7*i): bike(b,c)
ADS=dict(splash=('SPLASH BAY','Slides for the whole family','aqua','#ffffff'),mall=('BAY MALL','Games, sweets, bowling','coral','#ffffff'),air=('DREAM AIR','Fly over the two cities','navyp','#ffffff'),needle=('SKY NEEDLE','Touch the clouds','purple','#ffffff'),drive=('DREAM DRIVE','Find your car','dark','#ffd75e'),paws=('HAPPY PAWS','Say hello to the camels','green','#ffffff'))
def poster(b,ad):
    """a big advertisement on two legs, for places that only exist in this game"""
    t,s,st,c=ADS[ad]; n=dict(nc=1)
    with b.group('Billboard'):
        for x in(-6,6): b.box(x-.35,x+.35,0,9,-.35,.35,'zinc_dark','BoardLeg'); b.box(x-.8,x+.8,-.1,.3,-.8,.8,'concrete','BoardFoot',**n)
        b.box(-10,10,8,18,-.3,.3,'dark','Board',nc=1); b.box(-10.3,10.3,17.9,18.3,-.5,.5,'zinc_dark','BoardFrame',**n); b.box(-10.3,10.3,7.7,8.1,-.5,.5,'zinc_dark','BoardFrame',**n); [b.box(*sorted((q*9.9,q*10.3)),8.1,17.9,-.5,.5,'zinc_dark','BoardFrame',**n) for q in(-1,1)]
        b.box(-9.9,9.9,8.1,17.9,-.36,-.3,st,'BoardPicture',**n); b.sign(0,15.2,-.42,17,2.8,t,st=st,color=c,d=.06); b.sign(0,9.6,-.42,15,1.3,s,st=st,color=c,d=.06); f=-.42
        T=lambda p,q,r,k:b.tri((*p,f),(*q,f),(*r,f),k,.04,'BoardPicture')
        if ad=='splash': [T((-9+4.5*i,10.6),(-4.5+4.5*i,10.6),(-6.75+4.5*i,13),('blue','whiteboard')[i%2]) for i in range(4)]; b.cyl(7,12.6,f,2.2,.05,'yellow','z','BoardPicture',**n)
        elif ad=='air': T((-8,10.8),(8,12),(-6.5,12.2),'whiteboard'); T((-1.5,11.5),(2.5,11.8),(-2.5,13.4),'aqua'); T((-7.4,11.6),(-5.6,11.9),(-8,13.4),'aqua')
        elif ad=='needle': T((-1.1,10.5),(1.1,10.5),(0,13.6),'whiteboard'); b.box(-2.4,2.4,12.2,12.8,f-.04,f+.02,'aqua','BoardPicture',**n); [b.cyl(x,y,f,d,.05,'whiteboard','z','BoardPicture',**n) for x,y,d in((-6,12,1.6),(-5,11.7,1.2),(6,12.6,1.5),(7,12.3,1.1))]
        elif ad=='drive': b.box(-4,4,11,12,f-.04,f+.02,'red','BoardPicture',**n); T((-2.6,12),(2.4,12),(-1.2,13.2),'red'); T((2.4,12),(-1.2,13.2),(1.2,13.2),'red'); [b.cyl(x,11,f-.05,1.3,.05,'grey','z','BoardPicture',**n) for x in(-2.5,2.5)]
        else: [b.cyl(x,y,f,d,.05,k,'z','BoardPicture',**n) for x,y,d,k in((-6,11.8,2.2,'yellow'),(-2,12.2,1.7,'pink'),(2,11.7,2.1,'aqua'),(6,12.1,1.8,'yellow'))]
        [b.rod((x,18.2,-.4),(x,18.8,-1.6),.12,'zinc_dark','BoardLampArm',**n) for x in(-6,0,6)]; [b.box(x-.7,x+.7,18.6,18.85,-1.9,-1.4,'neon_white','BoardLamp',**n,tag='DreamNight') for x in(-6,0,6)]
def puddle(b,r,x,z,y,d=6.):
    """dry it cannot be seen; the weather script fills it when it rains"""
    a=r.uniform(0,180)
    for i in range(r.choice((1,2,2))): w=d*r.uniform(.6,1.); b.oval(x+r.uniform(-.3,.3)*d*(i>0),y+.012,z+r.uniform(-.3,.3)*d*(i>0),w,.05,w*r.uniform(.45,.75),'mirror','Puddle',R=turn3(0,a+r.uniform(-25,25),0),hx='#5e6a72',tr=1,tag='DreamPuddle',noq=1)
def weatherface(b,w,y0,y1,z=0,use=True):
    """the picture of a weather board: sun, cloud, rain. press E on it to choose"""
    h=y1-y0; y=y0+h*.48; q=min(1,w/9*1.02); b.box(-w/2,w/2,y0,y1,z-.08,z,'navyp','WeatherBoard',nc=1,**(dict(use='weather',ua=dict(Title='Weather')) if use else {})); f=z-.09
    for i in range(3): x=-w/2+w*(i+.5)/3; b.box(x-w*.145,x+w*.145,y-.95*q,y+1.05*q,f-.02,f,('sky','teal','blue')[i],'DayCard',nc=1)
    X=-w/3; b.cyl(X,y,f-.04,1.25*q,.05,'petal_yellow','z','WeatherSun',nc=1); [b.beam((X+.76*q*math.cos(a),y+.76*q*math.sin(a),f-.04),(X+1.0*q*math.cos(a),y+1.0*q*math.sin(a),f-.04),.13*q,.04,'petal_yellow','WeatherSun',up=(0,0,1),nc=1) for a in[i*math.pi/4 for i in range(8)]]
    [b.cyl(x*q,y+u*q,f-.05-.01*i,d*q,.05,'whiteboard','z','WeatherCloud',nc=1) for i,(x,u,d) in enumerate(((-.6,.05,.95),(.02,.3,1.25),(.68,.05,1.0)))]; b.box(-.75*q,.85*q,y-.42*q,y+.02,f-.09,f-.04,'whiteboard','WeatherCloud',nc=1)
    X=w/3; [b.cyl(X+x*q,y+u*q,f-.05-.01*i,d*q,.05,'lightgrey','z','WeatherCloud',nc=1) for i,(x,u,d) in enumerate(((-.42,.42,.7),(.05,.56,.86),(.5,.42,.7)))]; b.box(X-.55*q,X+.6*q,y+.1*q,y+.42*q,f-.09,f-.04,'lightgrey','WeatherCloud',nc=1)
    [b.beam((X-.45*q+.3*i*q,y-.02,f-.05),(X-.62*q+.3*i*q,y-.72*q,f-.05),.09,.04,'aqua','WeatherRain',up=(0,0,1),nc=1) for i in range(4)]
    b.sign(0,y1-.48*q,f,w-1,.74*q,'WEATHER TODAY',st='navyp',color='#ffffff',d=.05); b.sign(0,y0+.42*q,f,w-1.6,.56*q,'Press E to change it',st='navyp',color='#8fd3ff',d=.05)
def weatherboard(b,w=9,h=5):
    """choose the weather, from both sides. the middle of the foot is the origin"""
    with b.group('WeatherBoard'):
        for x in(-w/2+.6,w/2-.6): b.box(x-.2,x+.2,0,h+3.2,-.2,.2,'zinc_dark','BoardLeg',nc=1); b.box(x-.6,x+.6,0,.16,-.6,.6,'zinc_dark','BoardFoot',nc=1)
        b.box(-w/2,w/2,3,3+h,-.3,.3,'dark','WeatherFrame',nc=1); b.box(-w/2-.15,w/2+.15,3+h,3.16+h,-.75,.75,'zinc_dark','BoardRoof',nc=1)
        for f in 'FB':
            with b.at(0,0,0,face=f): weatherface(b,w-.5,3.25,2.75+h,-.29,f=='F')
class Free:
    """tells where something small can stand: not in a way where people walk, not on top of something else"""
    def __init__(s,b,own):
        s.b=b; s.solid=[]; s.ways=[]
        if os.path.exists('out/city.json'):
            for p in json.load(open('out/city.json'))['parts']:
                if p['b'] not in own: s.look(p)
        for p in b.parts: s.look(p)
    def look(s,p):
        import numpy as np
        w=(p.get('ua') or {}).get('Path') if p.get('use')=='npc' else None
        if w: v=[[float(q) for q in t.split(',')] for t in w.split('|')]; v=[(q[0],q[-1]) for q in v]; s.ways+=list(zip(v,v[1:]))
        c=p['c']; e=[sum(abs(p['R'][i][k])*p['s'][k] for k in range(3))/2 for i in range(3)]
        if c[1]+e[1]>.12 and c[1]-e[1]<11 and e[0]<40 and e[2]<40: s.solid.append((c[0]-e[0],c[0]+e[0],c[2]-e[2],c[2]+e[2]))
    def ok(s,x,z,w,d,way=2.4):
        if any(a<x+w/2 and c>x-w/2 and e<z+d/2 and f>z-d/2 for a,c,e,f in s.solid): return False
        for (x0,z0),(x1,z1) in s.ways:
            L=max(1e-6,(x1-x0)**2+(z1-z0)**2); t=max(0,min(1,((x-x0)*(x1-x0)+(z-z0)*(z1-z0))/L)); dx,dz=abs(x-x0-t*(x1-x0)),abs(z-z0-t*(z1-z0))
            if dx<w/2+way and dz<d/2+way: return False
        s.solid.append((x-w/2,x+w/2,z-d/2,z+d/2)); return True
def sides(b,lines,own,r,roads=()):
    """things on the pavement next to the kerb. lines: (axis, place, from, to, way the front looks)"""
    f=Free(b,own); f.solid+=[(x0+2,x1-2,z0+2,z1-2) for x0,x1,z0,z1 in roads]      # nothing on a road, and the corners stay open for cars that turn
    f.solid+=[(max(p[0],q[0])-11,min(p[1],q[1])+11,max(p[2],q[2])-11,min(p[3],q[3])+11) for i,p in enumerate(roads) for q in roads[i+1:] if p[0]<=q[1] and p[1]>=q[0] and p[2]<=q[3] and p[3]>=q[2]]
    K=[('speed',roadsign,('speed',),1.4,1.4),('hydrant',hydrant,(),1.6,1.6),('post',postbox,(),2.4,2.4),('bikes',bikerack,(('blue','red'),),8,5),('cross',roadsign,('cross',),1.4,1.4),('bollards',bollards,(3,),1.4,8),('power',cabinet,(),3.6,1.8),('park',roadsign,('park',),1.4,1.4),('bikes',bikerack,(('green','cream'),),8,5),('hydrant',hydrant,(),1.6,1.6)]; k=0; done=0
    for ax,p,a,c,face in lines:
        u=a+r.uniform(6,16)
        while u<c-4:
            n,fn,args,w,d=K[k%len(K)]; x,z=(p,u) if ax=='x' else (u,p); W,D=(d,w) if ax=='x' else (w,d)
            if n=='bikes': W,D=(5,8) if ax=='x' else (8,5)
            if n=='bollards': W,D=(1.4,8) if ax=='x' else (8,1.4)
            if f.ok(x,z,W+.6,D+.6):
                with b.group('Kerbside'):
                    with b.at(x,-.1,z,face=face) if n!='bollards' or ax=='x' else b.at(x,-.1,z,turn=90): fn(b,*args)
                k+=1; done+=1; u+=r.uniform(20,34)
            else: u+=5
    return done
