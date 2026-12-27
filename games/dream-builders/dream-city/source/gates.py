"""Entrance gates that look built, not like boxes: posts with feet and caps, framed signs, lamps.
Every gate stands around its own middle: the way through runs along Z, the posts stand left and right, y 0 is the ground."""
from common import *
from kit import tint,turn3
def both(b,z,fn):
    for t in(0,180):
        with b.at(turn=t),b.at(0,0,-z): fn(b)
def board(b,w,h,y,text,st,color,edge='whiteboard',size=.86,lamps=0,lamp='neon'):
    """a framed sign on the front (-Z) side, with a row of small lamps over it"""
    b.box(-w/2,w/2,y-h/2,y+h/2,-.3,0,st,'GateBoard',nc=1); b.sign(0,y,-.3,w-.7,h*size,text,st=st,color=color,d=.05)
    for v in(-1,1): b.box(-w/2-.12,w/2+.12,y+v*h/2-.14,y+v*h/2+.14,-.42,.02,edge,'BoardEdge',nc=1); b.box(v*w/2-.14,v*w/2+.14,y-h/2,y+h/2,-.42,.02,edge,'BoardEdge',nc=1)
    for i in range(lamps): x=-w/2+w*(i+.5)/lamps; b.rod((x,y+h/2+.1,-.1),(x,y+h/2+.62,-1.1),.1,'dark','LampArm',nc=1); b.box(x-.32,x+.32,y+h/2+.44,y+h/2+.66,-1.5,-.98,'dark','LampHood',nc=1); b.box(x-.26,x+.26,y+h/2+.38,y+h/2+.44,-1.44,-1.02,lamp,'SignLight',nc=1,tag='DreamNight',**(dict(light=[13,.6]) if i%2==lamps//2%2 else {}))
def truss(b,p,q,w,st='steel',step=2.5,name='Truss'):
    """a square steel truss from p to q: four tubes with a zigzag between them"""
    v=[a-c for a,c in zip(q,p)]; L=math.sqrt(sum(a*a for a in v)); up=abs(v[1])>L*.9; X=(1,0,0) if up else (0,1,0); Z=(0,0,1)
    C=[tuple(X[i]*s*w/2+Z[i]*t*w/2 for i in range(3)) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]; n=max(1,round(L/step)); at_=lambda t,c:[p[i]+v[i]*t+c[i] for i in range(3)]
    for c in C: b.rod(at_(0,c),at_(1,c),.24,st,name,nc=1)
    for k in range(4):
        a,c=C[k],C[(k+1)%4]
        for i in range(n): b.rod(at_(i/n,a if i%2 else c),at_((i+1)/n,c if i%2 else a),.13,st,name+'Bar',nc=1,noq=1)
def raceway(b,w=24.8,h=15,text='BAY KARTS'):
    """start arch over a kart track: steel truss, foam around the feet, start lamps, checked flag"""
    for s in(-1,1):
        x=s*w/2; b.box(x-.7,x+.7,0,h-1.6,-.7,.7,'steel','ArchPost',tr=1,noq=1); truss(b,(x,.3,0),(x,h-1.6,0),1.3); b.box(x-1.3,x+1.3,0,.3,-1.3,1.3,'dark','ArchFoot',nc=1); [b.cyl(x+i*1.05,.36,j*1.05,.26,.12,'steel',name='Bolt',nc=1,noq=1) for i in(-1,1) for j in(-1,1)]
        for i in range(4): b.box(x-.95,x+.95,.3+1.1*i,1.4+1.1*i,-.95,.95,('red','whiteboard')[i%2],'ArchFoam',nc=1)
        b.rod((x,h,0),(x,h+4.6,0),.14,'steel','FlagPole',nc=1); [b.box(x+.08+.62*i,x+.08+.62*(i+1),h+2.6+.62*j,h+2.6+.62*(j+1),-.05,.05,('dark','whiteboard')[(i+j)%2],'CheckFlag',nc=1,noq=1) for i in range(4) for j in range(3)]
    truss(b,(-w/2-.7,h-.8,0),(w/2+.7,h-.8,0),1.5)
    def side(k):
        board(k,w-7,3.4,h-.8,text,'coral','#ffffff','whiteboard',lamps=4)
        for s in(-1,1): [k.box(s*(w/2-3.3+.8*i)-.4,s*(w/2-3.3+.8*i)+.4,h-2.4+.8*j,h-1.6+.8*j,-.2,0,('dark','whiteboard')[(i+j)%2],'CheckPanel',nc=1,noq=1) for i in range(4) for j in range(4)]
    both(b,.8,side)
    with b.at(0,0,0): b.box(-4.4,4.4,h-4,h-2.75,-.5,.5,'dark','StartLight',nc=1); [b.rod((x,h-2.8,0),(x,h-1.5,0),.14,'steel','LightHanger',nc=1) for x in(-3.6,3.6)]
    both(b,.5,lambda k:[(k.cyl(-3.4+1.7*i,h-3.36,-.06,.86,.12,('neon_red','neon_red','neon_amber','neon_green','neon_green')[i],'z','StartLamp',nc=1),k.box(-3.4+1.7*i-.5,-3.4+1.7*i+.5,h-2.98,h-2.86,-.5,0,'dark','LampHood',nc=1,noq=1)) for i in range(5)])
def farmyard(b,w=8.8,h=10.6,text='LITTLE FARM'):
    """two rough tree posts, a log across, a plank sign on chains, lanterns, a wheel and milk cans"""
    r=random.Random(5)
    for s in(-1,1):
        x=s*(w/2+.1); b.cyl(x,h/2,0,1.15,h,'trunk',name='FarmPost'); b.cyl(x,h+.06,0,1.2,.14,'straw',name='PostEnd',nc=1)
        for i in range(7): a=math.radians(51*i+20*s); q=r.uniform(.8,1.15); b.ball(x+.82*math.cos(a),.2,.82*math.sin(a),q,'rock',name='FootStone',nc=1,hx=tint('#8d877c',r.uniform(.85,1.1)))
        b.rod((x,h-2.6,0),(x-s*1.9,h-.75,0),.42,'trunk','FarmBrace',nc=1); [b.cyl(x,y,0,1.27,.34,'rope',name='RopeRing',nc=1,noq=1) for y in(h-1.5,h-1.84)]
        b.rod((x+s*.5,7.3,-.3),(x+s*1.5,7.5,-.5),.14,'dark','LanternArm',nc=1); b.box(x+s*1.45-.3,x+s*1.45+.3,6.2,7.1,-.8,-.2,'lamp_amber','Lantern',nc=1,light=[14,.7],tag='DreamNight'); b.box(x+s*1.45-.38,x+s*1.45+.38,7.1,7.28,-.88,-.12,'dark','LanternTop',nc=1); b.box(x+s*1.45-.38,x+s*1.45+.38,6.06,6.2,-.88,-.12,'dark','LanternFoot',nc=1)
    b.rod((-w/2-1.9,h-.5,0),(w/2+1.9,h-.5,0),.95,'trunk','FarmBeam',nc=1); [b.cyl(s*(w/2+1.93),h-.5,0,.8,.08,'straw','x','BeamEnd',nc=1) for s in(-1,1)]
    def side(k):
        for i in range(3): j=r.uniform(-.14,.14); k.box(-w/2+.75+j,w/2-.75+j,h-3.9+.78*i,h-3.16+.78*i,-.12,.0,'red','SignPlank',nc=1,hx=tint('#a8402f',(.92,1.04,.98)[i]))
        k.sign(0,h-2.76,-.12,w-1.9,1.7,text,st='red',color='#fff6e0',d=.03)
    both(b,.12,side); [b.rod((s*(w/2-1.2),h-1.6,0),(s*(w/2-1.2),h-.9,0),.1,'dark','Chain',nc=1) for s in(-1,1)]
    with b.at(w/2+1.5,0,-1.1),b.group('Wheel_'):                                             # an old cart wheel against the post
        R=1.7; n=12
        for i in range(n): a,c=2*math.pi*i/n,2*math.pi*(i+1)/n; b.beam((R*math.cos(a),R+R*math.sin(a),.12*math.sin(a)),(R*math.cos(c),R+R*math.sin(c),.12*math.sin(c)),.24,.26,'trunk','CartRim',up=(math.cos((a+c)/2),math.sin((a+c)/2),0),nc=1)
        for i in range(6): a=math.pi*2*i/6; b.rod((0,R,0),((R-.1)*math.cos(a),R+(R-.1)*math.sin(a),0),.15,'straw','CartSpoke',nc=1,hx='#b08a55')
        b.cyl(0,R,0,.6,.5,'trunk','z','CartHub',nc=1)
    for x,z,d in((-w/2-1.5,-.7,1.05),(-w/2-2.6,.2,.9)): b.cyl(x,d*.85,z,d,d*1.7,'steel',name='MilkCan',nc=1); b.cyl(x,d*1.86,z,d*.62,d*.34,'steel',name='MilkCan',nc=1); b.cyl(x,d*2.08,z,d*.76,d*.14,'steel',name='MilkCan',nc=1)
def splash(b,w=19.2,h=13.4,text='SPLASH BAY'):
    """water park: round blue columns with rings, rolling waves behind the sign, drops, surfboards"""
    for s in(-1,1):
        x=s*w/2; b.box(x-1.7,x+1.7,0,.9,-1.7,1.7,'whiteboard','GateFoot'); b.cyl(x,.9+h/2,0,2.4,h,'aqua',name='GatePost'); [b.cyl(x,y,0,2.62,.34,c,name='PostRing',nc=1) for y,c in((1.2,'whiteboard'),(4.2,'whiteboard'),(4.62,'coral'),(8.2,'whiteboard'),(8.62,'petal_yellow'),(h+.7,'whiteboard'))]
        b.ball(x,h+2.4,0,2.9,'sky',name='WaterDrop',nc=1,hx='#58b9e8'); b.oval(x,h+3.9,0,1.5,3.0,1.5,'sky','WaterDrop',hx='#58b9e8'); b.oval(x-.62,h+2.9,-1.05,.5,.8,.4,'white','DropShine')
        for k,(q,c,l) in enumerate(((2.35,'coral',7.6),(3.5,'petal_yellow',6.8))):                                    # surfboards lean against the hedge side of the post
            R=turn3(-6,0,s*(7+4*k)); b.oval(x+s*q,l/2,-1.3-.3*k,1.5,l,.26,c,'Surfboard',R=R); b.oval(x+s*q,l/2,-1.43-.3*k,.26,l*.92,.1,'whiteboard','BoardStripe',R=R)
    b.rod((-w/2,h-3.6,0),(w/2,h-3.6,0),.7,'whiteboard','GateBeam',nc=1); b.rod((-w/2,h+.2,0),(w/2,h+.2,0),.7,'whiteboard','GateBeam',nc=1)
    n=6; u=(w-2.6)/n
    for i in range(n): x=-w/2+1.3+u*(i+.5); b.cyl(x,h+.35,0,u*1.18,.5,('sky','aqua')[i%2],'z','GateWave',nc=1); b.cyl(x+u*.16,h+.75,-.02,u*.62,.56,'whiteboard','z','WaveFoam',nc=1); b.cyl(x+u*.05,h+.42,0,u*.62,.64,('sky','aqua')[i%2],'z','GateWave',nc=1)
    both(b,.42,lambda k:board(k,w-3.4,3.6,h-1.7,text,'aqua','#ffffff','whiteboard',lamps=4))
    for x,y,d in((-5.2,h+3.1,.5),(-2.2,h+3.7,.7),(1.4,h+3.2,.45),(4.6,h+3.9,.6),(6.4,h+3.2,.4)): b.ball(x,y,0,d,'sky',name='Drop',nc=1,noq=1,hx='#7ccaf0')
def seaside(b,w=24,h=14,text='THE  PIER',c='aqua',tc='#ffffff',wheel=True):
    """white timber gate of a pier: panelled posts, brackets, bulbs, life rings, a ship's wheel on top"""
    p=1.2 if w>20 else .7
    for s in(-1,1):
        x=s*w/2; b.box(x-p*1.3,x+p*1.3,0,1.1,-p*1.3,p*1.3,'whiteboard','GateFoot'); b.box(x-p,x+p,1.1,h,-p,p,'whiteboard','GatePost'); b.box(x-p*1.12,x+p*1.12,1.1,1.3,-p*1.12,p*1.12,c,'PostTrim',nc=1); b.box(x-p*1.12,x+p*1.12,h-3.4,h-3.15,-p*1.12,p*1.12,c,'PostTrim',nc=1); b.box(x-p*1.35,x+p*1.35,h,h+.4,-p*1.35,p*1.35,'whiteboard','PostCap',nc=1); b.box(x-p*1.05,x+p*1.05,h+.4,h+.7,-p*1.05,p*1.05,c,'PostCap',nc=1)
        b.cyl(x,h+.85,0,p*.9,.3,'brass',name='LampRing',nc=1); b.ball(x,h+.95+p*.8,0,p*1.7,'neon_white',name='GateLamp',nc=1,light=[20,1],tag='DreamNight')
        for q in(-1,1): b.box(x-p*.62,x+p*.62,1.9,h-4,q*(p+.02)-.03,q*(p+.02)+.03,'whiteboard','PostPanel',nc=1,noq=1,hx='#e4eaec')
        P=[(x-s*(p+2.6*math.sin(a)),h-1.6-2.4*math.cos(a)) for a in[math.pi/2*i/4 for i in range(5)]]
        for (x0,y0),(x1,y1) in zip(P,P[1:]): b.beam((x0,y0,0),(x1,y1,0),.36,.36,c,'GateBracket',up=(0,0,1),nc=1)
        if w>20:
            for q in(-1,1):                                                                   # a life ring on each side of the post
                n=12
                for i in range(n): a,d=2*math.pi*i/n,2*math.pi*(i+1)/n; b.beam((x+.86*math.cos(a),6+.86*math.sin(a),q*(p+.22)),(x+.86*math.cos(d),6+.86*math.sin(d),q*(p+.22)),.3,.42,('coral','whiteboard')[i//3%2],'LifeRing',up=(math.cos((a+d)/2),math.sin((a+d)/2),0),nc=1,noq=1)
    b.box(-w/2+p,w/2-p,h-3.1,h-.5,-.3,.3,'whiteboard','GateBeam',nc=1); b.box(-w/2+p,w/2-p,h-.5,h-.15,-.62,.62,'whiteboard','GateMoulding',nc=1); b.box(-w/2+p,w/2-p,h-3.35,h-3.1,-.5,.5,'whiteboard','GateMoulding',nc=1)
    n=round(w/2.2)
    def side(k): k.box(-w/2+p+.5,w/2-p-.5,h-2.8,h-.8,-.14,0,c,'GateBoard',nc=1); k.sign(0,h-1.8,-.14,min(w*.7,16),1.8,text,st=c,color=tc,d=.04); [k.ball(-w/2+p+.9+(w-2*p-1.8)*i/(n-1),h-.32,-.38,.34,'neon_amber',name='FairyLight',nc=1,noq=1,tag='DreamNight') for i in range(n)]
    both(b,.3,side)
    if wheel:
        y=h+1.9; n=12; [b.beam((1.5*math.cos(a),y+1.5*math.sin(a),0),(1.5*math.cos(a+math.pi/6),y+1.5*math.sin(a+math.pi/6),0),.3,.3,'walnut','ShipWheel',up=(math.cos(a+math.pi/12),math.sin(a+math.pi/12),0),nc=1,noq=1) for a in[math.pi/6*i for i in range(n)]]
        for i in range(4): a=math.pi/4*i; b.rod((-2.1*math.cos(a),y-2.1*math.sin(a),0),(2.1*math.cos(a),y+2.1*math.sin(a),0),.18,'walnut','ShipWheel',nc=1,noq=1)
        b.cyl(0,y,0,.7,.5,'brass','z','WheelHub',nc=1)
def funfair(b,w=18.4,h=13,text='SUNNY FAIR'):
    """striped columns, an arch full of lamps, a sun, little flags"""
    for s in(-1,1):
        x=s*w/2; b.box(x-1.7,x+1.7,0,1,-1.7,1.7,'petal_yellow','GateFoot'); b.box(x-1.5,x+1.5,1,1.3,-1.5,1.5,'red','FootTrim',nc=1); n=8; u=(h-1.3)/n
        b.cyl(x,1.3+(h-1.3)/2,0,2.1,h-1.3,'petal_white',name='GatePost'); [b.cyl(x,1.3+u*(2*i+1.5),0,2.2,u,'red',name='PostStripe',nc=1) for i in range(n//2)]
        b.cyl(x,h+.2,0,2.7,.4,'gold',name='PostCap',nc=1); b.ball(x,h+1.3,0,2,'gold',name='GateBall',nc=1); b.rod((x,h+2.2,0),(x,h+5.4,0),.14,'gold','FlagPole',nc=1); b.shape([x,h+3.7,0],[s,0,0],[0,1,0],[(0,0),(2.4,.8)],[(0,1.6),(2.4,.8)],.08,'petal_yellow','Pennant',noq=1)
    n=12; cy=h-3.2; rx,ry=w/2-.6,6.4; pt=lambda t,f:(-f*rx*math.cos(math.pi*t),cy+f*ry*math.sin(math.pi*t),0)
    for i in range(n): p,q=pt(i/n,1),pt((i+1)/n,1); m=pt((i+.5)/n,1); b.beam(p,q,1.1,.75,('red','petal_yellow')[i%2],'GateArch',up=(m[0]/rx,(m[1]-cy)/ry,0),nc=1)
    for z in(-.62,.62): [b.ball(*pt((i+.5)/14,1)[:2],z,.4,'neon_amber',name='FairyLight',nc=1,noq=1,tag='DreamNight',**(dict(light=[16,.7]) if i%5==2 and z<0 else {})) for i in range(14)]
    both(b,.42,lambda k:board(k,14.4,2.9,h-1.3,text,'petal_white','#cf4a3d','red'))
    y=cy+ry+.5
    b.cyl(0,y+.9,0,3.4,.5,'petal_yellow','z','GateSun',nc=1); [b.beam((1.95*math.cos(a),y+.9+1.95*math.sin(a),0),(2.9*math.cos(a),y+.9+2.9*math.sin(a),0),.34,.5,'gold','SunRay',up=(0,0,1),nc=1,noq=1) for a in[math.pi*i/8 for i in range(9)]]
def wildlife(b,w=20,h=15,text='HAPPY PAWS\nANIMAL PARK'):
    """animal park: timber posts on stone, a carved beam, leaves and paw prints"""
    r=random.Random(9)
    for s in(-1,1):
        x=s*w/2; b.box(x-1.9,x+1.9,0,2.6,-1.9,1.9,'sandstone','GateFoot'); b.box(x-2.1,x+2.1,2.6,3,-2.1,2.1,'stone','FootCap',nc=1)
        [b.box(x-1.94,x+1.94,y,y+.08,-1.94,1.94,'stone_dark','StoneJoint',nc=1,noq=1) for y in(.86,1.72)]
        b.box(x-1.15,x+1.15,3,h,-1.15,1.15,'oakw','GatePost'); [b.box(x-1.28,x+1.28,y,y+.3,-1.28,1.28,'walnut','PostBand',nc=1) for y in(3.4,h-5.6,h-.6)]
        b.box(x-1.6,x+1.6,h,h+.35,-1.6,1.6,'walnut','PostCap',nc=1); b.box(x-1.2,x+1.2,h+.35,h+.6,-1.2,1.2,'walnut','PostCap',nc=1); b.box(x-.75,x+.75,h+.6,h+2.3,-.75,.75,'lamp_amber','GateLamp',nc=1,light=[20,.9],tag='DreamNight'); b.box(x-.95,x+.95,h+2.3,h+2.55,-.95,.95,'walnut','LampTop',nc=1); [b.box(x+i*.78-.08,x+i*.78+.08,h+.6,h+2.3,j*.78-.08,j*.78+.08,'walnut','LampBar',nc=1,noq=1) for i in(-1,1) for j in(-1,1)]
        for q in(-1,1):                                                                      # three paw prints climb up every post
            for i,(dx,y) in enumerate(((-.35,5),(.35,6.6),(-.35,8.2))):
                z=q*1.17; b.oval(x+dx,y,z,.62,.52,.1,'walnut','PawPrint',noq=1); [b.oval(x+dx+u,y+v,z,.22,.28,.1,'walnut','PawPrint',noq=1) for u,v in((-.32,.3),(0,.45),(.32,.3))]
        for i in range(16): a=i*2.4; y=3.2+(h-4.4)*i/16; b.oval(x+1.2*math.cos(a)*1.05,y,1.2*math.sin(a)*1.05,r.uniform(.7,1.1),r.uniform(.5,.8),r.uniform(.7,1.1),('leaf','leaf2','leaf3')[i%3],'VineLeaf',noq=1)
    b.rod((-w/2,h-.9,0),(w/2,h-.9,0),1.0,'trunk','GateBeam',nc=1); [b.rod((s*(w/2-1),h-4.6,0),(s*(w/2-3.8),h-1.2,0),.5,'trunk','GateBrace',nc=1) for s in(-1,1)]
    both(b,.5,lambda k:board(k,w-5.2,4.1,h-3.4,text,'mint','#2c3e5c','walnut',lamps=3)); [b.rod((s*(w/2-4),h-1.5,0),(s*(w/2-4),h-.7,0),.12,'dark','Chain',nc=1) for s in(-1,1)]
    y=h+1.2; b.oval(0,y,0,3.2,2.7,1.5,'fur_brown','Paw'); [b.oval(u,y+v,0,1.05,1.35,1.1,'fur_brown','PawToe') for u,v in((-1.75,1.1),(-.65,1.95),(.65,1.95),(1.75,1.1))]
