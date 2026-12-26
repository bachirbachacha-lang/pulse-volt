"""Original furniture. Origin: floor, middle of the back edge. The front looks along -Z, so things reach from z=0 to negative z."""
import math
from nature import *
from kit import STY, turn3, tint
def tap(b,x,y,z,h=1.0,reach=.85,top=3.09):
    """tap with a hidden stream that runs when used. y: base, z: back edge"""
    b.cyl(x,y+h/2,z,.14,h,'brass',name='Tap',nc=1,use='tap'); b.box(x-.07,x+.07,y+h-.04,y+h+.08,z-reach,z+.07,'brass','Spout',nc=1)
    b.cyl(x,(y+h+top)/2,z-reach+.08,.13,y+h-top,'water_clear',name='Stream',nc=1,noq=1,tr=1)
def lie(b,w): return dict(use='bed',ua=dict(Wide=w>=6))
def roll(b,x0,x1,y,z,d,st,name='Roll',**k): b.cyl((x0+x1)/2,y,z,d,abs(x1-x0),st,'x',name,nc=1,**k)
def cushion(b,x0,x1,y0,y1,z0,z1,st,name='Cushion',puff=.08,**k):
    """seat cushion: round front edge (z0), a little higher in the middle"""
    t=y1-y0; b.box(x0,x1,y0,y1,z0+t/2,z1,st,name,**k); roll(b,x0,x1,(y0+y1)/2,z0+t/2,t,st)
    if puff: b.oval((x0+x1)/2,y1-.02,(z0+z1)/2-.02,(x1-x0)*.97,puff*2,(z1-z0)*.94,st,'Puff')
def backrest(b,x0,x1,y0,y1,z0,z1,st,name='Cushion',puff=.10,**k):
    """upright cushion: round top edge, fuller in front (z0)"""
    t=z1-z0; b.box(x0,x1,y0,y1-t/2,z0,z1,st,name,**k); roll(b,x0,x1,y1-t/2,(z0+z1)/2,t,st)
    if puff: b.oval((x0+x1)/2,(y0+y1)/2-.04,z0+.02,(x1-x0)*.96,(y1-y0)*.90,puff*2,st,'Puff')
def pillow(b,x,y,z,w=1.3,h=1.3,st='cognac',turn=0,lean=14,t=.46):
    """a stuffed pillow with four pointed corners"""
    with b.at(x,y,z,turn=turn): R=turn3(lean,0,0); b.add([0,0,0],[w,h,.13],st,R=R,name='Pillow',nc=1); b.oval(0,0,0,w*.99,h*.99,t,st,'Pillow',R=R)
def feet(b,x0,x1,z0,z1,h,st='black',d=.2,splay=.0,y=0):
    for x,u in((x0,-1),(x1,1)):
        for z,v in((z0,-1),(z1,1)): b.rod((x+u*splay,y,z+v*splay),(x,y+h,z),d,st,'Leg',nc=1)
def sofa(b,w=8,c='cream',a='cognac',base='brass'):
    r=luck(b,11)
    with b.group('Sofa'):
        feet(b,-w/2+.4,w/2-.4,-2.75,-.35,.46,base,.2); b.box(-w/2+.06,w/2-.06,.42,1,-3.0,-.04,c,'Base'); b.box(-w/2+.5,w/2-.5,1,2.52,-.6,-.02,c,'Back'); roll(b,-w/2+.5,w/2-.5,2.52,-.31,.58,c)
        for s in(-1,1): x=s*(w/2-.31); b.box(s*(w/2-.62),s*w/2,.42,1.9,-3.08,0,c,'Arm'); b.cyl(x,1.9,-1.54,.66,3.14,c,'z','ArmTop',nc=1)
        n=max(1,round((w-1.2)/3)); u=(w-1.24)/n
        for i in range(n): x=-w/2+.62+u*i; cushion(b,x+.03,x+u-.03,1,1.55,-3.16,-.62,c,'Seat',seat=1); backrest(b,x+.06,x+u-.06,1.55,2.98,-1.2,-.62,c)
        pillow(b,-w/2+1.45,2.12,-1.55,1.3,1.3,a,14); pillow(b,w/2-1.4,2.06,-1.5,1.15,1.15,'linen' if a!='linen' else 'sage',-18)
        if r.random()<.5: s=r.choice((-1,1)); x=s*(w/2-.31); b.box(x-.36,x+.36,1.0,2.26,-2.55,-1.5,a,'Blanket',nc=1); b.box(x-.38,x+.38,2.2,2.29,-2.55,-1.5,a,'Blanket',nc=1)
def lsofa(b,w=11,d=8,c='cream',a='cognac'):
    """same idea as the Dream Builders sofa set: low, brass plinth, return on +X"""
    with b.group('CornerSofa'):
        b.box(-w/2+.2,w/2-.2,0,.25,-3,-.2,'brass'); b.box(w/2-3.2,w/2-.2,0,.25,-d+.2,-3,'brass')
        b.box(-w/2,w/2,.25,.95,-3.2,0,c,'Base'); b.box(w/2-3.4,w/2,.25,.95,-d,-3.2,c,'Base')
        b.box(-w/2,w/2,.95,1.84,-.58,0,c,'Back'); roll(b,-w/2,w/2,1.84,-.29,.58,c); b.box(w/2-.58,w/2,.95,1.84,-d+2.6,-.58,c,'Back'); b.cyl(w/2-.29,1.84,(-d+2.6-.3)/2,.58,d-2.9,c,'z','Roll',nc=1); b.box(-w/2,-w/2+.58,.95,1.84,-3.2,-.58,c,'Arm'); b.cyl(-w/2+.29,1.84,-1.75,.58,2.9,c,'z','ArmTop',nc=1)
        x0=-w/2+.6; x1=w/2-3.4; u=(x1-x0)/2
        for i in range(2): cushion(b,x0+u*i+.03,x0+u*(i+1)-.03,.95,1.5,-3.28,-.6,c,'Seat',seat=1); backrest(b,x0+u*i+.08,x0+u*(i+1)-.08,1.5,2.9,-1.16,-.56,c)
        b.box(x1+.04,w/2-.6,.95,1.5,-3.2,-.6,c,'Cushion'); b.oval((x1+w/2-.56)/2,1.48,-1.9,(w/2-.6-x1)*.95,.16,2.45,c,'Puff')
        with b.at(w/2,0,-(3.2+d-2.6)/2,'L'): cushion(b,-(d-5.8)/2+.03,(d-5.8)/2-.03,.95,1.5,-3.48,-.6,c,'Seat',seat=1); backrest(b,-(d-5.8)/2+.08,(d-5.8)/2-.08,1.5,2.9,-1.16,-.56,c)
        with b.at(w/2,0,-d+1.3,'L'): cushion(b,-1.3,1.26,.95,1.5,-3.48,-.05,c,'Seat',seat=1)
        pillow(b,-w/2+1.6,2.05,-1.62,1.3,1.3,a,16); pillow(b,-w/2+2.7,1.98,-1.66,1.1,1.1,'linen',-6); pillow(b,w/2-1.62,2.05,-4.4,1.3,1.3,a,-72)
        b.box(w/2-3.42,w/2-.9,1.5,1.58,-d+.5,-d+1.9,'linen','Blanket',nc=1); b.box(w/2-3.53,w/2-3.42,.62,1.58,-d+.5,-d+1.9,'linen','Blanket',nc=1)
def armchair(b,c='cream'):
    with b.group('Armchair'):
        b.cyl(0,.05,-1.4,2.1,.1,'brass',name='Foot'); b.cyl(0,.28,-1.4,.4,.4,'brass',name='Stem',nc=1); b.box(-1.45,1.45,.45,1,-2.72,-.04,c,'Base'); cushion(b,-.93,.93,1,1.5,-2.92,-.58,c,'Seat',seat=1)
        b.box(-1.0,1.0,1,2.72,-.56,-.02,c,'Back'); roll(b,-1.0,1.0,2.72,-.29,.56,c); backrest(b,-.88,.88,1.5,2.72,-.98,-.54,c)
        for s in(-1,1): b.box(s*.96,s*1.5,.45,1.9,-2.78,-.02,c,'Arm'); b.cyl(s*1.23,1.9,-1.4,.56,2.78,c,'z','ArmTop',nc=1)
def coffee(b,w=4.4,d=2.6):
    r=luck(b,12)
    with b.group('CoffeeTable'):
        b.cyl(-w*.24,.6,0,1.3,1.2,'marble_dark'); b.cyl(w*.24,.6,0,.9,1.2,'brass'); b.box(-w/2+d/4,w/2-d/4,1.2,1.32,-d/2,d/2,'glass')
        for s in(-1,1): b.box(s*(w/2-d/4),s*w/2,1.2,1.32,-d/2+.45,d/2-.45,'glass')
        for i,(bk,q) in enumerate((('book2',0),('book3',9),('linen',-6))):
            with b.at(-.45,1.32+.1*i,-.1,turn=q+r.uniform(-4,4)): b.box(-.46+.03*i,.46-.03*i,0,.1,-.34+.02*i,.34-.02*i,bk,'Book',nc=1); b.box(-.44+.03*i,.47-.03*i,.02,.08,-.33+.02*i,.33-.02*i,'linen','Pages',nc=1)
        b.cyl(.75,1.36,.1,1.05,.07,'walnut',name='TrayPlate',nc=1); b.cyl(.62,1.52,-.02,.26,.26,'white',name='Mug',nc=1); b.cyl(.62,1.653,-.02,.21,.01,'choc',name='Coffee',nc=1); b.cyl(1.0,1.5,.22,.24,.22,'linen',name='Candle',nc=1); b.box(-.1,.12,1.32,1.37,.5,1.0,'dark','Remote',nc=1)
def rug(b,w,d,st='cream',edge='sand'):
    b.box(-w/2,w/2,0,.05,-d/2,d/2,edge,'Rug',nc=1); b.box(-w/2+.5,w/2-.5,.05,.08,-d/2+.5,d/2-.5,st,'Rug',nc=1)
    if w>5 and d>4: h=tint(STY[st]['hex'],.86); [b.box(x0,x1,.08,.095,z0,z1,st,'RugLine',nc=1,hx=h) for x0,x1,z0,z1 in((-w/2+1.1,w/2-1.1,-d/2+1.1,-d/2+1.25),(-w/2+1.1,w/2-1.1,d/2-1.25,d/2-1.1),(-w/2+1.1,-w/2+1.25,-d/2+1.25,d/2-1.25),(w/2-1.25,w/2-1.1,-d/2+1.25,d/2-1.25))]
def tv(b,w=9,wood='walnut',panel='wall_dark'):
    with b.group('TV'):
        b.box(-w/2-1,w/2+1,0,10,-.15,0,panel,'Panel'); b.box(-w/2,w/2,.62,1.9,-1.62,-.15,wood,'Cabinet'); b.box(-w/2-.06,w/2+.06,1.9,2.0,-1.72,-.15,wood,'CabinetTop'); b.box(-w/2+.1,w/2-.1,.5,.62,-1.5,-.15,'neon','Glow',nc=1); n=max(2,round(w/2.4)); u=w/n
        for i in range(n): x=-w/2+u*i; b.box(x+.05,x+u-.05,.68,1.84,-1.70,-1.62,wood,'CabinetDoor',nc=1,hx=tint(STY[wood]['hex'],1.1)); b.box(x+u/2-.3,x+u/2+.3,1.66,1.71,-1.76,-1.70,'brass','CabinetHandle',nc=1)
        b.box(-3.62,3.62,3.2,7.32,-.38,-.15,'black','TVFrame'); b.box(-3.5,3.5,3.3,7.2,-.45,-.38,'screen','Screen',use='tv',ua=dict(Kind='tv')); b.box(-.35,.35,3.10,3.2,-.40,-.24,'steel','TVFoot',nc=1)
        b.box(-1.9,1.9,2.0,2.24,-1.1,-.7,'dark','SoundBar',nc=1); b.box(2.2,3.1,2.0,2.14,-1.2,-.5,'dark','TVBox',nc=1); b.box(2.75,2.85,2.05,2.09,-1.21,-1.2,'neon_green','PowerLight',nc=1)
        with b.at(w/2-.55,2.0,-.9): b.cyl(0,.26,0,.5,.52,'marble',name='Pot',nc=1); r=luck(b,13); [leaf(b,(0,.48,0),(math.cos(i*2.4)*.42,.48+.62*(.7+.3*(i%3)),math.sin(i*2.4)*.42),.2,tint('#4f8147',r.uniform(.85,1.2)),roll=i) for i in range(8)]
        for i,(q,h) in enumerate((('book1',.62),('book2',.74),('book3',.58),('sage',.68))): b.box(-w/2+.35+.19*i,-w/2+.52+.19*i,2.0,2.0+h,-1.25,-.55,q,'Book',nc=1)
def bed(b,w=6.4,c='sand',a='cognac',head='walnut'):
    r=luck(b,14); soft=STY[head]['mat'] in('Fabric','Leather'); n=max(2,round(w/1.7)); u=(w+.6)/n
    with b.group('Bed'):
        b.box(-w/2-.4,w/2+.4,0,4.4,-.3,0,head,'Headboard')
        for i in range(n): x=-w/2-.3+u*i; b.box(x+.04,x+u-.04,1.9,4.3,-.42,-.3,c if not soft else head,'HeadPanel',nc=1); b.oval(x+u/2,3.1,-.42,u*.9,2.3,.16,c if not soft else head,'HeadPanel')
        feet(b,-w/2+.35,w/2-.35,-6.8,-.9,.36,'black',.22); b.box(-w/2,w/2,.34,1.1,-7.2,-.4,c,'BedBase'); b.box(-w/2+.1,w/2-.1,1.1,1.85,-7.1,-.4,'linen','Mattress',**lie(b,w))
        b.box(-w/2-.04,w/2+.04,1.0,1.92,-7.24,-2.95,'linen','Duvet'); b.oval(0,1.9,-5.0,w*.98,.34,4.4,'linen','DuvetPuff')
        for s in(-1,1): b.cyl(s*(w/2-.02),1.72,-5.1,.42,4.25,'linen','z','DuvetEdge',nc=1)
        roll(b,-w/2,w/2,1.72,-7.12,.42,'linen'); b.box(-w/2-.08,w/2+.08,1.92,2.04,-3.7,-2.9,'linen','DuvetFold',nc=1,hx='#e9e4da'); roll(b,-w/2-.08,w/2+.08,1.96,-2.95,.2,'linen')
        b.box(-w/2-.12,w/2+.12,1.02,2.02,-6.75,-5.15,a,'Throw',nc=1); b.oval(0,2.0,-5.95,w*1.0,.32,1.62,a,'Throw'); [b.box(-w/2+.1+i*(w-.4)/9,-w/2+.2+i*(w-.4)/9,.8,1.02,-7.29,-7.26,a,'Fringe',nc=1) for i in range(0)]
        for s in(-1,1): x=s*(w/4+.02); b.oval(x,2.12,-1.35,w/2-.45,.62,1.35,'linen','Pillow',R=turn3(-16,0,0)); b.add([x,2.10,-1.35],[w/2-.5,.16,1.28],'linen',R=turn3(-16,0,0),name='Pillow',nc=1); pillow(b,x,2.55,-2.02,min(1.7,w/2-.9),1.25,a,0,-24)
        pillow(b,r.uniform(-.2,.2),2.42,-2.55,1.25,.95,c if c!='linen' else 'sage',0,-30,.4)
def night(b,wood='walnut',lit=True):
    r=luck(b,15)
    with b.group('Nightstand'):
        b.box(-.9,.9,.42,1.6,-1.62,0,wood); b.box(-.95,.95,1.6,1.7,-1.72,0,wood,'Top'); feet(b,-.72,.72,-1.45,-.2,.44,'black',.13)
        for y in(.50,1.06): b.box(-.82,.82,y,y+.48,-1.68,-1.62,wood,'Drawer',nc=1,hx=tint(STY[wood]['hex'],1.12)); b.cyl(0,y+.25,-1.73,.13,.1,'brass','z','Knob',nc=1)
        b.cyl(0,1.75,-.6,.62,.1,'brass',name='LampFoot',nc=1); b.cyl(0,2.12,-.6,.1,.7,'brass',name='LampStem',nc=1); b.cyl(0,2.88,-.6,1.08,.86,'neon',name='Shade',nc=1,use='lamp',**(dict(light=[12,.6]) if lit else {})); b.cyl(0,3.34,-.6,.2,.08,'brass',name='LampCap',nc=1)
        k=r.randrange(3)
        if k!=1: b.box(-.72,-.2,1.7,1.8,-1.5,-.85,r.choice(('book1','book2','book3')),'Book',nc=1); b.box(-.70,-.19,1.715,1.785,-1.49,-.86,'linen','Pages',nc=1)
        if k!=2: b.cyl(.55,1.86,-1.3,.24,.32,'glass',name='WaterGlass',nc=1); b.cyl(.55,1.82,-1.3,.2,.2,'water_clear',name='WaterInGlass',nc=1)
        else: b.box(.25,.75,1.7,2.0,-1.4,-1.1,'dark','AlarmClock',nc=1); b.box(.29,.71,1.76,1.94,-1.41,-1.4,'neon_red','AlarmClock',nc=1)
def wardrobe(b,w=8,wood='walnut',front='wall_warm'):
    with b.group('Wardrobe'):
        b.box(-w/2,w/2,.0,.28,-1.8,0,'black','Plinth'); b.box(-w/2,w/2,.28,8.9,-1.9,0,wood); b.box(-w/2-.12,w/2+.12,8.9,9.12,-2.14,0,wood,'WardrobeTop'); n=max(2,round(w/2)); u=w/n; h=tint(STY[front]['hex'],.90)
        for i in range(n):
            x0,x1=-w/2+u*i+.04,-w/2+u*(i+1)-.04; b.box(x0,x1,.32,8.84,-2.02,-1.9,front,'Door'); x=x1-.24 if i%2==0 else x0+.24
            for y0,y1 in((.7,3.5),(3.8,8.46)): b.box(x0+.32,x1-.32,y0,y1,-2.05,-2.02,front,'DoorPanel',nc=1,hx=h); b.box(x0+.42,x1-.42,y0+.1,y1-.1,-2.07,-2.05,front,'DoorPanel',nc=1)
            b.cyl(x,4.3,-2.2,.1,1.4,'brass',name='WardrobeHandle',nc=1,**(dict(use='wardrobe') if i==0 else {}))
def monitor(b,x=0,y=2.55,z=-.55,w=2.4,h=1.5,**k):
    """computer screen on its stand, with keyboard and mouse in front"""
    b.box(x-w/2-.05,x+w/2+.05,y+.42,y+.52+h,z-.02,z+.1,'dark','ScreenBack',nc=1); b.box(x-w/2,x+w/2,y+.5,y+.47+h,z-.06,z-.02,'screen','Screen',**k); b.rod((x,y+.02,z+.16),(x,y+.75,z+.12),.13,'steel','ScreenStand',nc=1); b.box(x-.45,x+.45,y,y+.05,z-.2,z+.36,'steel','ScreenFoot',nc=1)
def keyboard(b,x=0,y=2.55,z=-1.55):
    b.box(x-.82,x+.82,y,y+.06,z-.28,z+.28,'dark','Keyboard',nc=1); [b.box(x-.76,x+.76,y+.06,y+.085,z-.22+.12*i,z-.13+.12*i,'grey','Keys',nc=1) for i in range(4)]; b.oval(x+1.15,y+.06,z,.2,.14,.32,'dark','Mouse')
def desk(b,w=5,wood='walnut'):
    r=luck(b,16)
    with b.group('Desk'):
        b.box(-w/2,w/2,2.35,2.55,-2.4,0,wood); feet(b,-w/2+.16,-w/2+.17,-2.2,-.2,2.36,'black',.14); b.box(w/2-1.3,w/2,.0,2.35,-2.2,-.1,wood)
        for i,y in enumerate((.1,.85,1.6)): b.box(w/2-1.25,w/2-.05,y,y+.7,-2.26,-2.2,wood,'Drawer',nc=1,hx=tint(STY[wood]['hex'],1.12)); b.box(w/2-.95,w/2-.35,y+.52,y+.57,-2.33,-2.26,'brass','DrawerHandle',nc=1)
        monitor(b,0,2.55,-.55,use='tv',ua=dict(Kind='pc')); keyboard(b); x=-w/2+.55; b.cyl(x,2.72,-.6,.3,.34,'cognac',name='PenCup',nc=1); [b.rod((x+.05*q,2.7,-.6),(x+.12*q,3.12,-.6+.06*q),.05,('red','blue','yellow')[q+1],'Pencil',nc=1) for q in(-1,0,1)]
        b.cyl(w/2-.5,2.7,-1.6,.28,.3,'white',name='Mug',nc=1); b.box(-w/2+.3,-w/2+1.0,2.55,2.6,-1.9,-1.0,'white','Papers',nc=1); b.cyl(w/2-.55,2.6,-.5,.5,.08,'black',name='LampFoot',nc=1); b.rod((w/2-.55,2.6,-.5),(w/2-.35,3.7,-.4),.07,'black','LampArm',nc=1); b.rod((w/2-.35,3.7,-.4),(w/2-.85,4.2,-.8),.07,'black','LampArm',nc=1); b.cyl(w/2-.9,4.12,-.85,.42,.24,'black',name='LampHead',nc=1)
        with b.at(0,0,-4.2,'B'): chair(b,'leather_dark','black')
def chair(b,c='cream',leg='black'):
    with b.group('Chair'):
        cushion(b,-.82,.82,1.32,1.62,-1.85,-.1,c,'Seat',.05,seat=1); b.box(-.78,.78,1.62,3.02,-.30,-.06,c,'Back'); roll(b,-.78,.78,3.02,-.18,.24,c)
        for s in(-1,1): b.rod((s*.80,0,-1.78),(s*.62,1.36,-1.5),.15,leg,'Leg',nc=1); b.rod((s*.80,0,.02),(s*.62,1.36,-.26),.15,leg,'Leg',nc=1)
def place(b,x,z,face=0):
    """plate, folded napkin and a glass"""
    with b.at(x,2.55,z,turn=face): b.cyl(0,.025,0,1.0,.05,'white',name='Plate',nc=1); b.cyl(0,.06,0,.66,.03,'whiteboard',name='Plate',nc=1); b.box(-.78,-.56,0,.05,-.3,.3,'linen','Napkin',nc=1); b.cyl(.62,.17,.36,.26,.34,'glass',name='Glass',nc=1)
def dining(b,n=3,c='cream',top='marble',leg='brass',step=2.5):
    """n chairs a side, long side along X, origin at the centre"""
    w=n*step+.6
    with b.group('Dining'):
        b.box(-w/2,w/2,2.38,2.55,-1.6,1.6,top); b.box(-w/2+.16,w/2-.16,2.26,2.38,-1.44,1.44,top,'TopEdge',nc=1)
        for s in(-1,1): b.box(s*(w/2-1.4),s*(w/2-1),0,2.3,-1,1,leg); b.box(s*(w/2-1.65),s*(w/2-.75),0,.1,-1.2,1.2,leg,'TableFoot',nc=1)
        b.box(-w/2+.5,w/2-.5,2.55,2.565,-.42,.42,'linen','Runner',nc=1); b.cyl(0,2.86,0,.42,.6,'marble_dark',name='Vase',nc=1); r=luck(b,17); [(b.rod((0,3.1,0),(math.cos(i*1.26)*.34,3.7+.12*(i%2),math.sin(i*1.26)*.34),.04,'green','Stem',nc=1),bloom(b,r,math.cos(i*1.26)*.36,3.76+.12*(i%2),math.sin(i*1.26)*.36,.36,('petal_white','petal_pink')[i%2])) for i in range(5)]
        for i in range(n):
            x=(i-(n-1)/2)*step; place(b,x,1.0,180); place(b,x,-1.0,0)
            with b.at(x,0,2.9): chair(b,c)
            with b.at(x,0,-2.9,'B'): chair(b,c)
def pendant(b,n=3,step=2.4,drop=5.2,y=None,ax='x'):
    y=b.ceil if y is None else y
    with b.group('Pendants'):
        for i in range(n):
            o=(i-(n-1)/2)*step; x,z=(o,0) if ax=='x' else (0,o)
            b.cyl(x,y-.09,z,.62,.18,'black',name='CeilingRose',nc=1); b.cyl(x,y-drop/2,z,.06,drop,'black',name='Cable',nc=1); b.cyl(x,y-drop+.12,z,.34,.3,'brass',name='LampCap',nc=1); b.ball(x,y-drop-.4,z,1.1,'neon',name='PendantLamp',nc=1,**(dict(light=[16,.7]) if i==n//2 else {}))
def kitchen(b,w=11,front='wall_warm',top='marble',wood='walnut'):
    r=luck(b,18)
    with b.group('Kitchen'):
        L=-w/2; f=L+3.1; hf=tint(STY[front]['hex'],.90)                                           # fridge on the left
        b.box(L,f,0,8.5,-2.3,0,front,'FridgeHousing'); b.box(L+.15,f-.15,.3,8.2,-2.45,-2.3,'steel','Fridge',use='fridge'); b.box(L+.15,f-.15,3.05,3.1,-2.47,-2.4,'dark','FridgeGap',nc=1); b.cyl(f-.42,5.0,-2.68,.12,2.6,'steel',name='FridgeHandle',nc=1); b.cyl(f-.42,2.1,-2.68,.12,1.3,'steel',name='FridgeBar',nc=1); b.box(L+.75,L+1.75,4.6,5.7,-2.48,-2.45,'dark','IceTap',nc=1); b.box(L+.9,L+1.6,5.35,5.6,-2.5,-2.48,'neon_blue','IceTap',nc=1)
        for i,(q,y) in enumerate((('petal_yellow',6.6),('white',6.4),('petal_pink',6.9))): b.box(L+1.95+.02*i,L+2.35,y,y+.36,-2.475-.016*i,-2.45,q,'Note',nc=1)
        b.box(f,w/2,.35,2.8,-2.1,0,front,'Cabinets'); b.box(f,w/2,0,.35,-1.8,0,'black'); b.box(f,w/2,2.8,3.05,-2.32,0,top,'Worktop'); b.box(f,w/2,3.05,5.2,-.12,0,top,'Splashback'); b.box(f,w/2,5.2,8.5,-1.2,0,wood,'WallUnits'); b.box(f+.1,w/2-.1,5.1,5.2,-1,-.2,'neon','Glow',nc=1); b.box(f-.02,w/2+.02,8.5,8.68,-1.36,0,wood,'UnitsTop',nc=1)
        n=round((w/2-f)/2); u=(w/2-f)/n; h=f+u*(n-1)+u/2
        for i in range(n):
            x0,x1=f+u*i+.05,f+u*(i+1)-.05; k=i==n-1
            if not k: b.box(x0,x1,.4,2.04,-2.2,-2.1,front,'Door'); b.box(x0+.2,x1-.2,.6,1.84,-2.23,-2.2,front,'DoorPanel',nc=1,hx=hf); b.box(x0,x1,2.1,2.74,-2.2,-2.1,front,'Drawer',nc=1); b.box(x0+.35,x1-.35,2.42,2.5,-2.3,-2.2,'brass','DrawerHandle',nc=1); b.box(x0+.35,x1-.35,1.90,1.98,-2.3,-2.2,'brass','DoorHandle',nc=1)
            if k: b.box(x0,x1,.4,2.74,-2.2,-2.1,'steel','OvenFront',nc=1)
            b.box(x0,x1,5.3,8.4,-1.28,-1.2,wood,'Door'); b.box(x0+.22,x1-.22,5.55,8.15,-1.31,-1.28,wood,'DoorPanel',nc=1,hx=tint(STY[wood]['hex'],1.12)); b.box((x1-.14) if i%2==0 else (x0+.06),(x1-.06) if i%2==0 else (x0+.14),5.4,6.2,-1.38,-1.28,'brass','DoorHandle',nc=1)
        b.box(h-1.1,h+1.1,3.05,3.1,-2,-.4,'screen','Hob',nc=1,use='cook'); [b.cyl(h+q*.48,3.105,z,.62,.012,'grey',name='HobRing',nc=1) for q,z in((-1,-1.5),(1,-1.5),(-1,-.85),(1,-.85))]; b.cyl(h-.45,3.42,-1.45,.95,.6,'steel',name='Pot',nc=1); b.cyl(h-.45,3.74,-1.45,.99,.05,'steel',name='PotLid',nc=1); b.ball(h-.45,3.81,-1.45,.16,'black',name='PotKnob',nc=1); b.box(h-.5,h-.4,3.5,3.6,-2.6,-1.9,'black','PotHandle',nc=1)
        b.box(h-1,h+1,.75,2.0,-2.26,-2.2,'black','Oven',nc=1); b.box(h-.78,h+.78,.92,1.78,-2.28,-2.26,'carglass','OvenGlass',nc=1); b.cyl(h,2.12,-2.38,.1,1.8,'steel','x','OvenHandle',nc=1); [b.cyl(h-.75+.5*q,2.45,-2.25,.24,.1,'dark','z','Knob',nc=1) for q in range(4)]
        b.wedge(h-1.05,h+1.05,4.72,5.15,-1.5,-.1,'steel','B','Hood',nc=1); b.box(h-1.05,h+1.05,4.6,4.72,-1.5,-.1,'steel','Hood',nc=1)
        k=f+u*.5+.3; b.box(k-.95,k+.95,3.05,3.09,-1.85,-.45,'steel','Sink',nc=1); b.box(k-.78,k+.78,3.09,3.1,-1.7,-.6,'zinc_dark','SinkBowl',nc=1); tap(b,k,3.05,-.35,1.1)
        x=f+.42; b.cyl(x,3.38,-.62,.52,.62,'steel',name='Kettle',nc=1); b.cyl(x,3.74,-.62,.3,.1,'black',name='KettleLid',nc=1); b.box(x-.38,x-.30,3.3,3.72,-.68,-.56,'black','KettleHandle',nc=1)
        if n>2: x=f+u*1.9; b.box(x-.42,x+.42,3.05,3.58,-.85,-.3,r.choice(('red','teal','creamp','steel')),'Toaster',nc=1); [b.box(x-.3,x+.3,3.575,3.6,z,z+.08,'dark','ToasterSlot',nc=1) for z in(-.72,-.52)]; x+=.95; b.cyl(x,3.33,-.5,.38,.54,'plaster_white',name='SpoonJar',nc=1); [b.rod((x,3.4,-.5),(x+.16*q,4.1,-.5+.05*q),.07,'oakw','Spoon',nc=1) for q in(-1,0,1)]
        b.box(h-2.0,h-1.75,3.05,3.95,-.28,-.14,'oakw','CuttingBoard',nc=1) if n>1 else None
def island(b,w=7,n=3,top='marble',body='walnut',c='cream'):
    """origin at the centre, stools on the front"""
    with b.group('Island'):
        b.box(-w/2+.2,w/2-.2,.2,2.85,-.9,1.1,body); b.box(-w/2+.4,w/2-.4,0,.2,-.7,.9,'black'); b.box(-w/2,w/2,2.85,3.1,-1.5,1.3,top); m=max(2,round(w/2)); u=(w-.5)/m; hx=tint(STY[body]['hex'],1.12)
        for i in range(m): x=-w/2+.25+u*i; b.box(x+.05,x+u-.05,.3,2.75,1.1,1.17,body,'Door',nc=1,hx=hx); b.box(x+u-.28,x+u-.2,1.6,2.4,1.17,1.26,'brass','DoorHandle',nc=1); b.box(x+.08,x+u-.08,.4,2.7,-.96,-.9,body,'IslandPanel',nc=1,hx=hx)
        b.cyl(-w*.28,3.2,.1,1.15,.2,'oakw',name='FruitBowl',nc=1); [b.ball(-w*.28+math.cos(i*1.6)*.27,3.4+(.18 if i==4 else 0),.1+math.sin(i*1.6)*.27*(i<4),.36,q,name='Fruit',nc=1) for i,q in enumerate(('red','orange','lime','yellow','red'))]
        for i in range(n):
            x=(i-(n-1)/2)*(w/n)
            with b.group('Stool'): stoolbase(b,x,-2.3); _stool(b,x,c)
def stoolbase(b,x,z,h=1.95): b.cyl(x,.04,z,1.15,.08,'brass',name='Foot'); b.cyl(x,h/2,z,.17,h-.1,'brass',name='Stem',nc=1); [b.cyl(x,.72,z,.86,.07,'brass',name='FootRing',nc=1)]
def _stool(b,x,c):
    with b.at(x,0,-2.3,'B'): b.seat(-.55,.55,1.93,2.2,-.55,.55,c); b.cyl(0,2.09,0,1.36,.28,c,name='StoolTop',nc=1); b.box(-.58,.58,2.4,3.0,.5,.64,c,'StoolBack'); roll(b,-.58,.58,3.0,.57,.15,c); [b.rod((s*.42,2.1,.5),(s*.42,2.7,.6),.09,'brass','StoolBar',nc=1) for s in(-1,1)]
def toilet(b):
    with b.group('Toilet'):
        b.box(-.78,.78,1.25,2.78,-.66,0,'white','Tank'); b.box(-.85,.85,2.78,2.92,-.74,0,'white','TankLid'); b.cyl(0,2.94,-.36,.32,.06,'steel',name='Flush',nc=1,use='toilet'); b.box(-.42,.42,0,1.0,-1.95,-.3,'white','Pedestal'); b.cyl(0,.5,-1.75,.84,1.0,'white',name='Pedestal',nc=1); b.oval(0,1.02,-1.45,1.42,.95,1.95,'white','Bowl')
        b.seat(-.62,.62,1.1,1.38,-2.2,-.74,'white',tr=1); b.oval(0,1.30,-1.5,1.52,.22,1.86,'white','SeatRing'); b.oval(0,1.385,-1.52,1.0,.08,1.28,'water_clear','BowlWater'); b.box(-.6,.6,1.3,2.2,-.82,-.70,'white','Lid'); b.oval(0,2.2,-.76,1.2,.95,.13,'white','LidTop'); b.cyl(.98,1.9,-.12,.36,.4,'white','x','PaperRoll',nc=1); b.box(.92,1.22,2.08,2.14,-.2,0,'steel','RollHolder',nc=1)
def vanity(b,w=4,n=1,wood='walnut',top='marble'):
    r=luck(b,19)
    with b.group('Vanity'):
        b.box(-w/2,w/2,1.2,2.6,-1.86,0,wood); b.box(-w/2-.05,w/2+.05,2.6,2.8,-2,0,top); b.box(-w/2+.2,w/2-.2,1.1,1.2,-1.7,-.2,'neon','Glow',nc=1); m=max(2,round(w/2)); u=w/m
        for i in range(m): b.box(-w/2+u*i+.05,-w/2+u*(i+1)-.05,1.26,2.54,-1.94,-1.86,wood,'Drawer',nc=1,hx=tint(STY[wood]['hex'],1.12)); b.box(-w/2+u*(i+.5)-.35,-w/2+u*(i+.5)+.35,2.34,2.40,-2.02,-1.94,'brass','DrawerHandle',nc=1)
        for i in range(n):
            x=(i-(n-1)/2)*(w/n); b.box(x-.62,x+.62,2.8,3.12,-1.5,-.62,'white','Basin'); b.oval(x,3.0,-1.08,1.75,.52,1.26,'white','BasinBowl'); b.cyl(x,3.175,-1.08,1.0,.03,'lightgrey',name='BasinIn',nc=1); b.cyl(x,3.195,-1.08,.14,.02,'steel',name='Drain',nc=1); tap(b,x,2.8,-.3,.95,.65,3.17); [b.cyl(x+q*.34,2.92,-.3,.13,.26,'brass',name='TapKnob',nc=1) for q in(-1,1)]
        x=w/2-.36; b.cyl(x,2.98,-.7,.24,.36,r.choice(('sage','blush','linen')),name='Soap',nc=1); b.cyl(x,3.2,-.7,.08,.1,'brass',name='SoapPump',nc=1); b.cyl(-x,2.95,-.55,.26,.3,'glass',name='BrushCup',nc=1); b.rod((-x,2.86,-.55),(-x+.08,3.4,-.52),.05,'teal','Brush',nc=1); b.rod((-x,2.86,-.55),(-x-.09,3.38,-.6),.05,'coral','Brush',nc=1)
        b.box(-w/2-.08,w/2+.08,3.84,7.96,-.10,0,'brass','MirrorFrame',nc=1); b.box(-w/2,w/2,3.92,7.88,-.14,-.02,'mirror','Mirror'); b.box(-w/2+.2,w/2-.2,8.05,8.2,-.34,-.1,'neon_white','MirrorLight',nc=1,light=[14,.7]); b.box(-w/2+.1,w/2-.1,8.2,8.27,-.4,0,'brass','LightHolder',nc=1)
def shower(b,w=3.4,d=3.4,left=True,right=True):
    """back against a wall, way in at the front"""
    with b.group('Shower'):
        b.box(-w/2,w/2,0,.12,-d,0,'marble_dark','Tray'); b.cyl(0,.125,-d/2,.4,.02,'steel',name='Drain',nc=1); b.box(-w/2,w/2,.12,9,-.12,0,'tile_dark','ShowerWall'); b.cyl(0,8.2,-1.1,1.3,.1,'brass',name='ShowerHead',nc=1,use='shower'); b.cyl(0,8.26,-.6,.12,1.0,'brass','z','ShowerArm',nc=1); b.cyl(0,6.2,-.24,.1,4.2,'brass',name='ShowerRail',nc=1)
        b.box(-.42,.42,3.7,3.95,-.3,-.12,'brass','Mixer',nc=1); [b.cyl(q*.44,3.82,-.28,.28,.2,'brass','x','MixerKnob',nc=1) for q in(-1,1)]; b.rod((.0,5.4,-.26),(.02,5.9,-.55),.12,'brass','HandShower',nc=1); b.cyl(.02,5.95,-.58,.4,.09,'brass',name='HandShower',nc=1); b.rod((0,3.8,-.26),(.22,4.4,-.34),.06,'steel','Hose',nc=1); b.rod((.22,4.4,-.34),(0,5.4,-.26),.06,'steel','Hose',nc=1)
        x=w/2-.62; b.box(x-.42,x+.42,4.2,4.26,-.6,-.12,'glass','ShowerShelf',nc=1); [b.cyl(x-.24+.24*i,4.26+h/2,-.34,.17,h,c,name='Bottle',nc=1) for i,(h,c) in enumerate(((.5,'teal'),(.42,'blush'),(.56,'linen')))]
        for s,o in((-1,left),(1,right)):
            if o: b.box(s*(w/2-.1),s*w/2,.12,7.5,-d,-.12,'glass','Screen'); b.box(s*(w/2-.13),s*(w/2+.03),7.5,7.62,-d,-.12,'black','ScreenRail',nc=1); b.box(s*(w/2-.13),s*(w/2+.03),.1,7.5,-d-.06,-d+.06,'black','ScreenPost',nc=1)
def tub(b,l=5.8,w=2.8):
    """origin at the centre, long side along X; a free-standing tub with round ends"""
    with b.group('Bathtub'):
        r=w/2; a=l/2-r; b.box(-a,a,0,.5,-r+.12,r-.12,'white','TubFoot')
        for s in(-1,1):
            b.box(-a,a,.5,1.86,s*(r-.22),s*r,'white','TubSide'); b.cyl(0,1.9,s*(r-.1),.3,2*a+.02,'white','x','TubRim',nc=1); b.cyl(s*a,.25,0,w-.24,.5,'white',name='TubFoot')
            for i in range(8):
                q=math.radians(-78.75+22.5*i); x,z=s*(a+math.cos(q)*(r-.11)),math.sin(q)*(r-.11); R=turn3(0,math.degrees(math.atan2(math.cos(q)*s,math.sin(q))),0); b.add([x,1.18,z],[2*r*math.tan(math.radians(11.25))+.02,1.36,.22],'white',R=R,name='TubEnd'); b.add([x*1.0,1.9,z],[2*r*math.tan(math.radians(11.25))+.06,.3,.3],'white','Cylinder',R,'TubRim',nc=1)
        b.box(-a-r*.62,a+r*.62,.5,1.45,-r+.24,r-.24,'water_clear','Water',nc=1); b.cyl(0,1.5,w/2+.35,.16,3,'brass',name='BathTap',nc=1,use='bath'); b.box(-.08,.08,2.9,3.02,w/2-.6,w/2+.4,'brass','Spout',nc=1); [b.cyl(q*.34,2.2,w/2+.35,.2,.24,'brass','x','TapKnob',nc=1) for q in(-1,1)]; b.cyl(0,2.1,w/2-.5,.15,1.6,'water_clear',name='Stream',nc=1,noq=1,tr=1)
        for i,(x,z,d) in enumerate(((l*.28,.2,.8),(l*.18,-.4,.6),(l*.34,-.45,.55),(-.2,.35,.5))): b.ball(x*.86,1.42,z*w/2.8,d,'white',name='Foam',nc=1,noq=1)
        with b.at(-l/2+1.55,0,0,'R'): b.seat(-.8,.8,.5,.62,-.8,.8,'white','BathSeat',notouch=1)
def towel(b,c='linen'):
    b.cyl(0,4.46,-.26,.1,2.1,'brass','x','TowelRail',nc=1); [b.cyl(s*.95,4.46,-.13,.16,.26,'brass','z','RailFoot',nc=1) for s in(-1,1)]; b.box(-.7,.7,2.6,4.46,-.38,-.32,c,'Towel',nc=1); b.box(-.7,.7,3.0,4.46,-.2,-.14,c,'Towel',nc=1); b.cyl(0,4.46,-.26,.24,1.4,c,'x','Towel',nc=1); b.box(-.705,.705,2.85,3.02,-.39,-.31,c,'TowelBand',nc=1,hx=tint(STY[c]['hex'],.8))
def lamp(b):
    with b.group('FloorLamp'): b.cyl(0,.06,0,1.3,.12,'brass',name='LampFoot'); b.cyl(0,.18,0,.4,.14,'brass',nc=1); b.cyl(0,2.9,0,.12,5.5,'brass',name='LampStem',nc=1); b.cyl(0,6.1,0,1.75,1.2,'neon',name='Shade',nc=1,use='lamp',light=[16,.7]); b.cyl(0,6.73,0,.24,.1,'brass',name='LampCap',nc=1); b.rod((.3,5.0,0),(.3,5.5,0),.04,'brass','PullCord',nc=1); b.ball(.3,4.96,0,.12,'brass',name='PullCord',nc=1)
def art(b,w=4,h=3,c=('navy','cognac','cream'),y=6):
    """framed picture with a paper edge; six different original pictures"""
    r=luck(b,20); k=r.randrange(6); q=lambda x0,x1,y0,y1,z,st,**o: b.box(max(-w/2+.42,x0),min(w/2-.42,x1),y+max(-h/2+.42,y0),y+min(h/2-.42,y1),z-.02,z,st,'Paint',nc=1,**o)
    with b.group('Art'):
        fr=r.choice(('black','oakw','brass','walnut')); [b.box(x0,x1,y0,y1,-.2,0,fr,'Frame',nc=1) for x0,x1,y0,y1 in((-w/2,w/2,y+h/2-.14,y+h/2),(-w/2,w/2,y-h/2,y-h/2+.14),(-w/2,-w/2+.14,y-h/2+.14,y+h/2-.14),(w/2-.14,w/2,y-h/2+.14,y+h/2-.14))]
        b.box(-w/2+.14,w/2-.14,y-h/2+.14,y+h/2-.14,-.1,0,'white','Paper',nc=1); q(-w/2,w/2,-h/2,h/2,-.1,c[2]); W,H=w/2-.42,h/2-.42
        if k==0: q(-w/2,w/2,-h/2,-H*.25,-.12,c[0]); b.cyl(W*.4,y+H*.35,-.13,min(W,H)*.7,.02,c[1],'z','Paint',nc=1); q(-w/2,w/2,-H*.25,-H*.12,-.13,c[1],hx=tint(STY[c[1]]['hex'],1.25))
        elif k==1: [b.tri((-W+i*W*.62,y-H,-.12-.005*i),(-W+i*W*.62+W*.9,y-H,-.12-.005*i),(-W+i*W*.62+W*.42,y+H*(.55-.25*(i%2)),-.12-.005*i),c[i%2],.02,'Paint',hx=tint(STY[c[i%2]]['hex'],1+.15*i)) for i in range(3)]; b.cyl(W*.55,y+H*.6,-.115,H*.4,.02,'mustard','z','Paint',nc=1)
        elif k==2: [q(-W+W*2/5*i+.03,-W+W*2/5*(i+1)-.03,-H,H*(r.uniform(-.4,.9)),-.12,c[i%2],hx=tint(STY[c[i%2]]['hex'],r.uniform(.8,1.35))) for i in range(5)]
        elif k==3: [b.cyl(W*u,y+H*v,-.12-.004*i,min(W,H)*d,.02,st,'z','Paint',nc=1) for i,(u,v,d,st) in enumerate(((-.35,.1,1.3,c[0]),(.3,-.15,1.1,c[1]),(.05,.45,.7,'mustard')))]; q(-W,W,-H*.72,-H*.66,-.14,'black')
        elif k==4: q(-W*.12,W*.0,-H,H*.3,-.12,'green'); [b.oval(W*u,y+H*v,-.13,W*.5,H*.3,.03,'leaf2' if 0 else 'green','Paint',R=turn3(0,0,a),hx=tint('#5d8a5a',1+.1*i)) for i,(u,v,a) in enumerate(((.25,-.1,35),(-.38,.05,-35),(.22,.3,40),(-.3,.45,-30),(-.05,.68,85)))]; q(-W*.4,W*.28,-H,-H*.62,-.135,c[1])
        else: q(-W,0,0,H,-.12,c[0]); q(0,W,-H,0,-.12,c[1]); b.cyl(0,y,-.13,min(W,H)*.9,.02,'white','z','Paint',nc=1); b.cyl(0,y,-.14,min(W,H)*.45,.02,'black','z','Paint',nc=1)
def curtain(b,w,c='linen',h=None):
    """two curtains with folds; the scripts close them (every fold moves with its curtain)"""
    h=b.ceil-.6 if h is None else h
    with b.group('Curtains'):
        for s in(-1,1):
            m='CurtainL' if s<0 else 'CurtainR'; b.box(s*(w/2-1.3),s*w/2,.12,h,-.24,-.10,c,m,nc=1,noq=1)
            for i in range(5): b.cyl(s*(w/2-.13-.26*i),(h+.12)/2,-.2-(.05 if i%2 else 0),.27,h-.12,c,name='FoldL' if s<0 else 'FoldR',nc=1,noq=1,hx=tint(STY[c]['hex'],(1.,.95)[i%2]))
            b.ball(s*(w/2+.12),h+.08,-.17,.26,'brass',name='RailEnd',nc=1)
        b.box(-w/2,w/2,h,h+.15,-.25,-.1,'brass','CurtainRail',nc=1,use='curtain',ua=dict(Wide=w))
def books(b,w=6,h=8,wood='walnut'):
    r=luck(b,21); C=('book1','book2','book3','sage','navyp','creamp','teal','brown','coral','purple')
    with b.group('Bookcase'):
        for s in(-1,1): b.box(s*(w/2-.2),s*w/2,0,h,-1.3,0,wood)
        b.box(-w/2+.2,w/2-.2,0,h,-.12,0,wood,'BookBack',use='read'); n=round(h/2); b.box(-w/2-.08,w/2+.08,h,h+.14,-1.4,0,wood,'CaseTop',nc=1)
        for i in range(n+1): y=min(h-.2,i*h/n); b.box(-w/2+.2,w/2-.2,y,y+.2,-1.3,-.12,wood)
        for i in range(n):
            y=i*h/n+.2; x=-w/2+.26; T=h/n-.35; k=0
            while x<w/2-.75:
                q=r.random()
                if q<.13: x+=.12; b.cyl(x+.26,y+.22,-.72,.44,.44,r.choice(('marble','plaster_terra','teal')),name='Pot',nc=1); b.ball(x+.26,y+.62,-.72,.56,'leaf',name='ShelfPlant',nc=1); x+=.62
                elif q<.24 and x<w/2-1.5: [b.box(x+.04*j,x+.96-.03*j,y+.15*j,y+.15*j+.14,-1.05,-.35,r.choice(C),'Books',nc=1) for j in range(3)]; x+=1.08
                else:
                    m=r.choice((1,2,2,3)); t=r.uniform(.34,.50); g=T*r.uniform(.66,.94); st=r.choice(C); x2=min(w/2-.24,x+t*m/1.6)
                    b.box(x,x2,y,y+g,-1.1+r.uniform(-.06,.1),-.3,st,'Books',nc=1,hx=tint(STY[st]['hex'],r.uniform(.85,1.15))); x=x2+.015; k+=1
                    if k%6==0: x+=r.uniform(.05,.4)
def washer(b,n=2):
    with b.group('Laundry'):
        for i in range(n):
            x=(i-(n-1)/2)*2.3; b.box(x-1.1,x+1.1,.08,2.9,-2.1,0,'white'); b.cyl(x,1.4,-2.10,1.86,.08,'lightgrey','z','DoorRing',nc=1); b.cyl(x,1.4,-2.12,1.5,.1,'screen','z','Drum',nc=1,use='washer'); b.box(x-.5,x+.5,1.2,1.5,-2.2,-2.17,('sage','blush','navy')[i%3],'Cloth',nc=1); b.box(x-.15,x+.35,1.5,1.85,-2.2,-2.17,'mustard','Cloth',nc=1)
            b.box(x-1.04,x+1.04,2.42,2.86,-2.14,-2.1,'lightgrey','Controls',nc=1); b.cyl(x+.1,2.64,-2.2,.28,.12,'steel','z','Knob',nc=1); b.box(x+.45,x+.9,2.54,2.74,-2.16,-2.14,'neon_blue','Display',nc=1); b.box(x-.96,x-.3,2.5,2.78,-2.16,-2.14,'white','SoapDrawer',nc=1); b.box(x+.76,x+.88,1.25,1.55,-2.22,-2.12,'steel','DoorHandle',nc=1)
        b.box(-n*1.15,n*1.15,2.9,3.1,-2.2,0,'oakw'); b.box(-n*1.15+.2,-n*1.15+1.3,3.1,3.8,-1.7,-.5,'straw','Basket',nc=1); b.oval(-n*1.15+.75,3.82,-1.1,1.0,.4,1.1,'linen','Washing'); b.cyl(n*1.15-.5,3.42,-.7,.4,.64,'blue',name='Detergent',nc=1); b.cyl(n*1.15-.5,3.8,-.7,.2,.14,'white',name='Detergent',nc=1)
def console(b,w=4,wood='walnut'):
    with b.group('Console'):
        b.box(-w/2,w/2,2.55,2.7,-1,0,wood); b.box(-w/2+.1,w/2-.1,2.12,2.55,-.94,-.05,wood,'DrawerBox',nc=1); [b.box(s*.06,s*(w/2-.16),2.17,2.5,-.99,-.94,wood,'Drawer',nc=1,hx=tint(STY[wood]['hex'],1.12)) or b.cyl(s*(w/4),2.34,-1.03,.1,.1,'brass','z','Knob',nc=1) for s in(-1,1)]
        for s in(-1,1): b.box(s*(w/2-.32),s*(w/2-.2),0,2.55,-.9,-.78,'brass','Leg'); b.box(s*(w/2-.32),s*(w/2-.2),0,2.55,-.22,-.1,'brass','Leg'); b.box(s*(w/2-.32),s*(w/2-.2),.3,.4,-.78,-.22,'brass','LegBar',nc=1)
        b.cyl(0,6,-.05,3.24,.1,'brass','z','MirrorFrame',nc=1); b.cyl(0,6,-.08,3,.12,'mirror','z','Mirror',nc=1); b.box(-.1,.95,2.7,2.76,-.8,-.25,'cognac','KeyTray',nc=1); b.cyl(.3,2.79,-.5,.2,.03,'gold',name='Keys',nc=1)
        with b.at(-w/2+.75,2.7,-.5): b.cyl(0,.3,0,.42,.6,'marble',name='Vase',nc=1); r=luck(b,22); [(b.rod((0,.5,0),(math.cos(i*1.26)*.36,1.35+.2*(i%2),math.sin(i*1.26)*.3),.04,'green','Stem',nc=1),bloom(b,r,math.cos(i*1.26)*.38,1.4+.2*(i%2),math.sin(i*1.26)*.32,.38,'petal_white',eye=i%2==0)) for i in range(5)]
def flame(b,x,y,z,w,h,use=True,light=(18,1)):
    """a fire: pointed tongues of light over glowing coals. The scripts light them, put them out and let them flicker"""
    r=luck(b,24); n=max(3,round(w/.5)); b.box(x-w/2,x+w/2,y,y+h*.7,z-.1,z+.1,'neon_amber','Flame',nc=1,noq=1,tr=1,light=list(light),ua=dict(Look='tongues'),**(dict(use='fire') if use else {}))
    for i in range(n):
        big=i%2==0; u=x-w/2+w*(i+.5)/n; q=h*(r.uniform(.95,1.3) if big else r.uniform(.5,.75))*(1.1-.5*abs(2*(i+.5)/n-1)); d=min(.5,w/n*1.05)*(1 if big else .8); dz=r.uniform(-.1,.1)+(.0 if big else -.24); lean=r.uniform(-9,9)
        for k,(c,hx,f,g,tr) in enumerate((('neon_amber','#ff7614',1.,1.,.3),('neon_amber','#ffb02e',.66,.7,0),('neon','#fff0b4',.36,.44,0))[:3 if big else 2]):        # outside, middle, heart
            H=q*f; R=turn3(r.uniform(-5,5),0,lean); up=[R[j][1] for j in range(3)]
            for m,hh,ww in(((.22,.44,1.),(.46,.6,.64),(.78,.5,.25)),((.34,.68,1.),(.7,.6,.36)),((.5,1.,1.),))[k]:                                      # wide at the foot, a thin point at the top
                b.oval(u+up[0]*H*m,y-.06+H*m,z+dz-(d*.2*k*(1 if w>2 or i%4<2 else -1))+up[2]*H*m,d*g*ww,H*hh,d*.78*g*ww,c,'FlameTongue',R=R,noq=1,hx=hx,**(dict(tr=tr) if tr else {}))
    for i in range(max(4,n)): b.ball(x-w/2+w*(i+.5)/max(4,n)+r.uniform(-.1,.1),y-.08,z+r.uniform(-.3,.3),r.uniform(.2,.34),('dark','neon_red','dark')[i%3],name='Coal',nc=1,noq=1,**(dict(hx='#ff5a1f') if i%3==1 else {}))
def fireplace(b,w=9,h=13):
    with b.group('Fireplace'):
        b.box(-w/2,w/2,0,1.2,-2,0,'marble_dark'); b.box(-w/2,w/2,3.6,h,-2,0,'marble')
        for s in(-1,1): b.box(s*(w/2-1),s*w/2,1.2,3.6,-2,0,'marble')
        b.box(-w/2+1,w/2-1,1.2,3.6,-.3,0,'brick_grey','FireBack',hx='#4a4644'); b.box(-w/2+1,w/2-1,1.2,1.26,-1.9,-.3,'stone_dark','FireFloor',nc=1); b.box(-w/2-.3,w/2+.3,4.5,4.8,-2.5,-1.98,'walnut','Mantel',nc=1); b.box(-w/2+.9,w/2-.9,3.5,3.62,-2.05,-1.95,'black','FireTrim',nc=1); [b.box(s*(w/2-1.05),s*(w/2-.93),1.2,3.6,-2.05,-1.95,'black','FireTrim',nc=1) for s in(-1,1)]
        for i in range(3): b.rod((-w/2+1.9+.1*i,1.45+.12*(i%2),-1.35+.3*i),(w/2-1.9-.2*i,1.5+.16*(i==1),-1.25+.25*i),.36,'trunk','Log',nc=1)
        flame(b,0,1.55,-1.05,w-3.4,1.35); [b.cyl(x,4.8+q/2,-2.2,.26,q,'linen',name='Candle',nc=1) for x,q in((-w*.3,.6),(-w*.24,.85),(-w*.18,.5))]
        for i in range(4): b.cyl(w/2+.55+.4*(i%2),.22+.36*(i//2),-1.0,.4,1.8,'trunk','z','FireWood',nc=1)
def lounger(b,c='linen'):
    r=luck(b,23)
    with b.group('Lounger'):
        for s in(-1,1): b.box(s*1.02,s*1.2,.56,.78,-6,0,'oakw','LoungerSide')
        [b.box(-1.02,1.02,.62,.74,z,z+.42,'oakw','LoungerSlat',nc=1) for z in(-5.9,-5.2,-4.5,-3.8,-3.1,-2.4)]; b.seat(-1.0,1.0,.8,1.15,-5.85,-2,c); roll(b,-1.0,1.0,.975,-5.85,.35,c); [b.box(-1.01,1.01,1.15,1.17,z,z+.05,c,'Seam',nc=1,hx=tint(STY[c]['hex'],.86)) for z in(-4.9,-3.9,-2.9)]
        b.slope(-1.0,1.0,-2.02,1.0,-.35,2.15,.32,c,'LoungerBack'); b.slope(-1.1,1.1,-2.0,.78,-.2,1.98,.1,'oakw','BackBoard',nc=1); b.oval(0,2.1,-.72,1.6,.4,.7,c,'HeadPillow',R=turn3(-34,0,0)); b.rod((0,.6,-.3),(0,1.8,-.45),.12,'oakw','BackProp',nc=1)
        for z in(-5.4,-.8): b.box(-1.1,1.1,0,.56,z-.12,z+.12,'oakw','LoungerLeg')
        if r.random()<.45: st=r.choice(('coral','teal','petal_yellow','blue')); b.box(-1.03,1.03,1.16,1.2,-4.6,-3.0,st,'BeachTowel',nc=1); b.box(-1.03,1.03,1.2,1.21,-4.3,-4.1,'white','BeachTowel',nc=1)
def parasol(b,c='linen'):
    with b.group('Parasol'):
        b.cyl(0,.15,0,2,.3,'concrete'); b.cyl(0,.4,0,.5,.3,'steel',nc=1); b.cyl(0,4.6,0,.22,8.9,'oakw',name='ParasolPole',nc=1); R=4.3; y0,y1=7.75,9.0
        for i in range(8):
            a0,a1=i*math.pi/4,(i+1)*math.pi/4; p,q=(R*math.cos(a0),y0,R*math.sin(a0)),(R*math.cos(a1),y0,R*math.sin(a1)); h=STY[c]['hex'] if i%2==0 else tint(STY[c]['hex'],.88); b.tri((0,y1,0),p,q,c,.07,'ParasolTop',hx=h); b.quad(p,q,(q[0],y0-.4,q[2]),(p[0],y0-.4,p[2]),c,.06,'ParasolEdge',hx=h); b.rod((0,8.1,0),(p[0]*.96,y0+.04,p[2]*.96),.07,'oakw','ParasolRib',nc=1)
        b.ball(0,9.1,0,.3,'oakw',name='ParasolKnob',nc=1)
def treadmill(b):
    with b.group('Treadmill'):
        b.box(-1.2,1.2,.2,.6,-5.4,0,'black'); b.box(-.9,.9,.6,.65,-5.2,-.6,'rubber','Belt',use='belt',ua=dict(Speed=0)); 
        for s in(-1,1): b.box(s*1,s*1.2,.6,4,-.6,-.3,'steel'); b.box(s*1,s*1.2,3,3.2,-2.4,-.6,'steel',nc=1)
        b.box(-1.2,1.2,4,5.1,-.55,-.3,'screen','Screen',tag='DreamScreen',ua=dict(Kind='gym'))
def bench(b):
    with b.group('WeightBench'):
        b.box(-.7,.7,1.2,1.6,-4.4,-.4,'leather_dark','Pad',use='weights'); b.box(-.4,.4,0,1.2,-4,-3.6,'black'); b.box(-.4,.4,0,1.2,-1,-.6,'black')
        for s in(-1,1): b.box(s*1.3,s*1.5,0,3.6,-.4,-.2,'black'); b.cyl(s*2.1,3.7,-.3,1.8,.35,'rubber','x','Plate',nc=1)
        b.cyl(0,3.7,-.3,.18,5.4,'steel','x','Bar',nc=1)
def dumbbells(b,w=7):
    with b.group('Dumbbells'):
        for y in(.8,2.2): 
            b.box(-w/2,w/2,y,y+.15,-1.4,-.2,'black')
            for i in range(int(w/1.4)): x=-w/2+.8+i*1.4; b.cyl(x,y+.42,-.8,.55,1.1,'rubber','z',nc=1)
        b.box(-w/2,w/2,3,3.15,-1.4,-.2,'black','Rack',use='take',ua=dict(Item='Dumbbell'))
        for s in(-1,1): b.box(s*(w/2-.2),s*w/2,0,3,-1.4,-.2,'black')
def pooltable(b):
    with b.group('PoolTable'):
        b.box(-4.2,4.2,1.6,2.6,-2.3,2.3,'walnut','Table'); b.box(-3.8,3.8,2.6,2.63,-1.9,1.9,'green_felt','Felt',nc=1,use='pool')
        for s in(-1,1): b.box(-4.2,4.2,2.6,2.86,s*1.9,s*2.3,'walnut','Rail'); b.box(s*3.8,s*4.2,2.6,2.86,-1.9,1.9,'walnut','Rail')
        for x in(-3.68,0,3.68):
            for z in(-1.78,1.78): b.cyl(x,2.635,z,.5,.05,'black',name='Pocket',nc=1)
        for x in(-3.6,3.6):
            for z in(-1.8,1.8): b.box(x-.3,x+.3,0,1.6,z-.3,z+.3,'walnut')
        b.ball(-2.2,2.76,0,.26,'white',name='Ball00',nc=1,noq=1); n=0; C=('yellow','blue','red','purple','orange','green','choc','dark','teal','pink')
        for r in range(4):
            for i in range(r+1): n+=1; b.ball(1.7+r*.232,2.76,(i-r/2)*.268,.26,C[n-1],name=f'Ball{n:02d}',nc=1,noq=1)
def coffeemachine(b,items='Coffee|Hot chocolate|Green tea',y=3.45):
    """stands on a counter: origin is the back edge, top of the counter at y"""
    with b.group('CoffeeMachine'):
        b.box(-1.2,1.2,y,y+1.5,-1.1,-.12,'steel','Body'); b.box(-1.25,1.25,y+1.5,y+1.65,-1.15,.05,'black'); b.box(-1,1,y+.15,y+.25,-1.55,-1.1,'black','Tray',nc=1); b.box(-1.1,1.1,y+1.1,y+1.35,-1.2,-1.1,'red','Badge',nc=1)
        for x in(-.5,.5): b.cyl(x,y+.95,-1.3,.3,.22,'black',name='Spout',nc=1)
        b.cyl(-.5,y+.42,-1.33,.32,.34,'white',name='Cup',nc=1,use='order',ua=dict(Items=items,What='Coffee machine')); b.cyl(-.5,y+.7,-1.33,.08,.3,'choc',name='Stream',nc=1,noq=1,tr=1)
        for i in range(4): b.cyl(-.75+.5*i,y+1.8,-.5,.34,.3,'white',name='CupStack',nc=1)
def juicer(b,items='Orange juice|Mango juice|Berry smoothie',y=3.45):
    with b.group('JuiceMachine'):
        for i,c in enumerate(('orange','yellow','petal_red')):
            x=(i-1)*.95; b.box(x-.38,x+.38,y,y+.5,-.95,-.05,'steel','Base',nc=1); b.box(x-.34,x+.34,y+.5,y+1.4,-.9,-.1,c,'Juice',nc=1); b.box(x-.38,x+.38,y+1.4,y+1.55,-.95,-.05,'black','Lid',nc=1); b.box(x-.06,x+.06,y+.25,y+.35,-1.15,-.95,'black','JuiceTap',nc=1,**(dict(use='order',ua=dict(Items=items,What='Fresh juice')) if i==1 else {}))
def juicebar(b,w=10,n=4,juice=True):
    """fruit, cups and plants on the wall; counter in front. No alcohol anywhere."""
    with b.group('JuiceBar'):
        b.box(-w/2,w/2,0,3,-1.2,0,'walnut'); b.box(-w/2,w/2,3,3.15,-1.3,0,'marble_dark'); b.box(-w/2,w/2,3.15,9,-.1,0,'ctile_mint','Tiles')
        for r,y in enumerate((5,7)):
            b.box(-w/2,w/2,y,y+.12,-.9,-.1,'oakw','Shelf',nc=1); b.box(-w/2,w/2,y-.06,y,-.3,-.1,'neon','Glow',nc=1)
            for i in range(int(w/1.3)):
                x=-w/2+.8+i*1.3; k=(i+r)%4
                if k==0: b.ball(x-.18,y+.36,-.5,.48,'orange',name='Fruit',nc=1); b.ball(x+.25,y+.34,-.45,.44,'lime',name='Fruit',nc=1)
                elif k==1: b.cyl(x-.2,y+.32,-.5,.36,.4,'white',name='Mug',nc=1); b.cyl(x+.28,y+.32,-.5,.36,.4,'white',name='Mug',nc=1)
                elif k==2: b.box(x-.3,x+.3,y+.12,y+.62,-.8,-.2,('teal','petal_yellow')[r],'TeaBox',nc=1)
                else: b.cyl(x,y+.27,-.5,.4,.3,'plaster_terra',name='Pot',nc=1); b.ball(x,y+.68,-.5,.66,'leaf2',name='Herb',nc=1)
        with b.at(-w/2+1.6,0,-.1): coffeemachine(b,y=3.15)
        if juice:
            with b.at(w/2-1.7,0,-.1): juicer(b,y=3.15)
        b.box(-w/2,w/2,.2,3.2,-6.2,-4.8,'walnut'); b.box(-w/2-.2,w/2+.2,3.2,3.45,-6.6,-4.6,'marble_dark'); b.box(-w/2,w/2,3,3.1,-6.3,-6.2,'neon','Glow',nc=1)
        for i,c in enumerate(('orange','lime','petal_red','yellow')): b.ball(-w*.2+(i%2)*.5+.1*(i//2),3.72+.3*(i//2),-5.5+(i//2)*.1,.5,c,name='Fruit',nc=1)
        for i in range(n):
            x=(i-(n-1)/2)*(w/n)
            with b.group('Stool'): stoolbase(b,x,-7.6)
            with b.at(0,0,-5.3): _stool(b,x,'leather')
def pianokeys(b,x0,x1,y,z0,z1):
    """15 white keys you can click, two octaves from C"""
    W=(0,2,4,5,7,9,11); u=(x1-x0)/15
    for i in range(15):
        n=W[i%7]+12*(i//7); b.box(x0+u*i+.015,x0+u*(i+1)-.015,y,y+.16,z0,z1,'whiteboard','Key',nc=1,use='note',ua=dict(N=n-7))
        if i%7 in(0,1,3,4,5) and i<14: b.box(x0+u*(i+1)-u*.28,x0+u*(i+1)+u*.28,y+.16,y+.24,z0+(z1-z0)*.4,z1,'dark','BlackKey',nc=1,use='note',ua=dict(N=n-6))
def piano(b):
    with b.group('Piano'):
        b.box(-2.6,2.6,2,3.2,-2.6,3.6,'black'); b.box(-2.6,2.6,2.1,2.5,-3.6,-2.6,'black'); pianokeys(b,-2.4,2.4,2.5,-3.5,-2.62)
        b.box(-1.1,1.1,3.2,4.1,-2.2,-2.1,'black','MusicStand',nc=1,use='song'); b.box(-.7,.7,3.25,4,-2.25,-2.2,'white','Sheet',nc=1)
        for x,z in((-2.1,-2.1),(2.1,-2.1),(0,3)): b.cyl(x,1,z,.4,2,'brass')
        with b.at(0,0,-6.6,'B'): b.seat(-1.4,1.4,1.2,1.6,-1.8,-.4,'leather_dark'); b.box(-1.2,1.2,0,1.2,-1.4,-.8,'black')
def arcade(b,g=1):
    """tall game cabinet, plays a small original game"""
    c=('purple','teal','red','blue')[(g-1)%4]; name=('STAR CATCH','CLOUD HOP','BLOCK POP')[(g-1)%3]
    with b.group('Arcade'):
        b.box(-1.3,1.3,0,3.1,-2.4,-.1,c,'Cabinet'); b.box(-1.3,1.3,3.1,7.4,-1.1,-.1,c,'Cabinet')
        for s in(-1,1): b.box(s*1.3,s*1.45,0,7.6,-2.5,0,'dark','Side')
        b.box(-1.1,1.1,3.7,5.9,-1.2,-1.1,'screen','Screen',use='arcade',tag='DreamScreen',ua=dict(Kind='arcade',Game=(g-1)%3+1)); b.box(-1.3,1.3,3.1,3.3,-2.4,-1.1,'dark','Panel')
        b.cyl(-.6,3.55,-1.8,.12,.5,'black',name='Stick',nc=1); b.ball(-.6,3.85,-1.8,.32,'red',name='Stick',nc=1)
        for i,q in enumerate(('yellow','green','blue')): b.cyl(.1+.4*i,3.33,-1.8,.28,.1,q,name='Button',nc=1)
        b.sign(0,6.75,-1.1,2.4,.8,name,st='neon_amber',color='#3a1d5c',d=.12)
def slats(b,w=10,h=11,y0=.0,panel='charwood'):
    """wood slat wall panel"""
    with b.group('SlatWall'):
        b.box(-w/2,w/2,y0,y0+h,-.12,0,panel,'Panel'); n=int(w/.8)
        for i in range(n): x=-w/2+.4+i*(w-.8)/(n-1); b.box(x-.2,x+.2,y0+.05,y0+h-.05,-.4,-.12,'slat','Slat',nc=1)
def side_table(b,lit=True):
    with b.group('SideTable'): b.cyl(0,.9,0,1.5,1.8,'marble_dark'); b.cyl(0,2.2,0,.2,.8,'brass',nc=1); b.cyl(0,3,0,1.2,.9,'neon',name='Shade',nc=1,use='lamp',**(dict(light=[14,.6]) if lit else {}))
def sculpture(b):
    with b.group('Sculpture'):
        b.box(-1,1,0,2.8,-1,1,'marble_dark','Plinth'); 
        for i in range(5):
            with b.at(0,3.3+i*.75,0,turn=i*32): b.box(-.9+.1*i,.9-.1*i,-.32,.32,-.25,.25,'brass',nc=1)
def firepit(k):
    with k.group('FirePit'):
        for i in range(10): 
            with k.at(turn=36*i): k.box(-.62,.62,0,1.3+.08*(i%2),1.3,1.95,'rock','PitStone',hx=tint('#8a8279',(.9,1.08,1.)[i%3]))
        k.cyl(0,.5,0,2.8,1.0,'soil',name='Ash'); [k.rod((math.cos(a)*1.0,1.05,math.sin(a)*1.0),(-math.cos(a)*.5,1.5,-math.sin(a)*.5),.32,'trunk','Log',nc=1) for a in(.3,2.4,4.5)]; flame(k,0,1.2,0,1.5,1.7,light=(22,1))
def hottub(k):
    '''square tub, four seats facing in, warm bubbly water'''
    with k.group('HotTub'):
        for s in(-1,1): k.box(s*4.2,s*5,0,3,-5,5,'charwood','TubWall'); k.box(-4.2,4.2,0,3,s*4.2,s*5,'charwood','TubWall'); k.box(s*4,s*5.15,3,3.2,-5.15,5.15,'marble','Rim'); k.box(-4,4,3,3.2,s*4,s*5.15,'marble','Rim')
        k.box(-4.2,4.2,0,.3,-4.2,4.2,'ctile_blue','TubFloor')
        for q,f in((( 0,3.1),'F'),((0,-3.1),'B'),((3.1,0),'L'),((-3.1,0),'R')):
            with k.at(q[0],0,q[1],f): k.box(-1.7,1.7,.3,1.1,-.9,1.1,'ctile_blue','Bench'); k.seat(-.9,.9,1.1,1.2,-.9,.9,'ctile_blue','TubSeat',notouch=1)
        k.box(-4.2,4.2,.32,2.55,-4.2,4.2,'water','HotTubWater',nc=1,light=[16,1]); k.box(-.9,.9,3.2,3.4,4.3,4.9,'steel','TubPanel',nc=1,use='hottub')
        for i in range(2): k.box(5,6.2+1.2*(1-i),1*i,1*(i+1),-2,2,'oakw','Step')
def cabintrim(b,NL,st='steel',hx='#a9b0b6',edge='#8d949b'):
    """everything in a lift cabin that is only for the eye; origin the middle of the door, the cabin is behind it (z .3 to 8.2)"""
    N=dict(nc=1); F=lambda x0,x1,y0,y1,z0,z1,s,n,t=.1,**k:[b.box(a,c,d,e,z0,z1,s,n,**N,**k) for a,c,d,e in((x0-t,x1+t,y1,y1+t),(x0-t,x1+t,y0-t,y0),(x0-t,x0,y0,y1),(x1,x1+t,y0,y1))]
    [b.box(x0,x1,9.05,9.2,z0,z1,'steel','LightFrame',**N) for x0,x1,z0,z1 in((-3.15,3.15,1.85,2),(-3.15,3.15,6.5,6.65),(-3.15,-3,2,6.5),(3,3.15,2,6.5))]
    F(-3.2,3.2,3.4,8.4,7.86,8,st,'MirrorEdge',hx=edge); b.box(-3.9,3.9,0,.4,7.94,8,'dark','CabinSkirting',**N)
    b.cyl(0,2.9,7.72,.16,7.6,'steel','x','HandRail',**N); [b.box(x-.05,x+.05,2.82,2.98,7.72,8,'steel','HandRail',**N) for x in(-3.3,0,3.3)]; b.cyl(-3.76,2.9,4.4,.16,6.0,'steel','z','HandRail',**N); [b.box(-4,-3.76,2.82,2.98,z-.05,z+.05,'steel','HandRail',**N) for z in(1.8,4.4,7)]
    [b.box(min(q*3.97,q*4),max(q*3.97,q*4),y0,y1,z0,z0+2.2,st,'CabinPanel',hx=hx,**N) for q in(-1,1) for z0 in(.75,3.15,5.55) for y0,y1 in((.5,2.6),(3.2,8.8)) if q<0 or z0>4]
    b.box(-2.55,2.55,.0,.05,-.1,.55,'steel','DoorTrack',**N); F(-1.2,1.2,8.85,9.75,-.36,-.28,'brass','LiftSignFrame',.08); b.box(2.92,3.58,3.4,4.8,-.36,-.3,'steel','CallPlate',**N); b.cyl(3.25,4.1,-.46,.26,.03,'neon_white','z','CallLight',**N)
    b.box(3.95,4,2.3,3.55+.85*((NL-1)//2),1.6,3.55,'dark','ButtonPlate',**N)
