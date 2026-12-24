"""Original furniture. Origin: floor, middle of the back edge. The front looks along -Z, so things reach from z=0 to negative z."""
import math
def tap(b,x,y,z,h=1.0,reach=.85,top=3.09):
    """tap with a hidden stream that runs when used. y: base, z: back edge"""
    b.cyl(x,y+h/2,z,.14,h,'brass',name='Tap',nc=1,use='tap'); b.box(x-.07,x+.07,y+h-.04,y+h+.08,z-reach,z+.07,'brass','Spout',nc=1)
    b.cyl(x,(y+h+top)/2,z-reach+.08,.13,y+h-top,'water_clear',name='Stream',nc=1,noq=1,tr=1)
def lie(b,w): return dict(use='bed',ua=dict(Wide=w>=6))
def sofa(b,w=8,c='cream',a='cognac',base='brass'):
    with b.group('Sofa'):
        b.box(-w/2+.2,w/2-.2,0,.3,-2.9,-.2,base); b.box(-w/2,w/2,.3,1,-3.1,0,c); b.box(-w/2,w/2,1,2.8,-.7,0,c)
        for s in(-1,1): b.box(s*(w/2-.6),s*w/2,1,2.15,-3.1,-.7,c)
        n=max(1,round((w-1.2)/3)); u=(w-1.2)/n
        for i in range(n):
            x=-w/2+.6+u*i; b.seat(x+.04,x+u-.04,1,1.55,-3.16,-.7,c); b.box(x+.08,x+u-.08,1.55,3,-1.25,-.65,c,'Cushion')
        with b.at(-w/2+1.5,2.05,-1.55,turn=12): b.box(-.65,.65,-.5,.8,-.18,.18,a,'Pillow',nc=1)
def lsofa(b,w=11,d=8,c='cream',a='cognac'):
    """same idea as the Dream Builders sofa set: low, brass plinth, return on +X"""
    with b.group('CornerSofa'):
        b.box(-w/2+.2,w/2-.2,0,.25,-3,-.2,'brass'); b.box(w/2-3.2,w/2-.2,0,.25,-d+.2,-3,'brass')
        b.box(-w/2,w/2,.25,.95,-3.2,0,c); b.box(w/2-3.4,w/2,.25,.95,-d,-3.2,c)
        b.box(-w/2,w/2,.95,2.1,-.6,0,c); b.box(w/2-.6,w/2,.95,2.1,-d+2.6,-.6,c); b.box(-w/2,-w/2+.6,.95,2.1,-3.2,-.6,c)
        x0=-w/2+.6; x1=w/2-3.4; u=(x1-x0)/2
        for i in range(2): b.seat(x0+u*i+.04,x0+u*(i+1)-.04,.95,1.5,-3.26,-.6,c); b.box(x0+u*i+.1,x0+u*(i+1)-.1,1.5,2.9,-1.2,-.55,c,'Cushion')
        b.box(x1+.04,w/2-.6,.95,1.5,-3.2,-.6,c,'Cushion')
        with b.at(w/2,0,-(3.2+d-2.6)/2,'L'): b.seat(-(d-5.8)/2+.04,(d-5.8)/2-.04,.95,1.5,-3.46,-.6,c); b.box(-(d-5.8)/2+.1,(d-5.8)/2-.1,1.5,2.9,-1.2,-.55,c,'Cushion')
        with b.at(w/2,0,-d+1.3,'L'): b.seat(-1.3,1.26,.95,1.5,-3.46,-.05,c)
        for x,z,t in((-w/2+1.6,-1.6,14),(w/2-1.6,-4.4,-75)):
            with b.at(x,2.05,z,turn=t): b.box(-.65,.65,-.5,.8,-.18,.18,a,'Pillow',nc=1)
def armchair(b,c='cream'):
    with b.group('Armchair'):
        b.cyl(0,.2,-1.4,2.2,.4,'brass'); b.box(-1.5,1.5,.4,1,-2.8,0,c); b.seat(-.95,.95,1,1.5,-2.85,-.6,c); b.box(-1.5,1.5,1,3,-.6,0,c)
        for s in(-1,1): b.box(s*1,s*1.5,1,2.1,-2.8,-.6,c)
def coffee(b,w=4.4,d=2.6):
    with b.group('CoffeeTable'):
        b.cyl(-w*.24,.6,0,1.3,1.2,'marble_dark'); b.cyl(w*.24,.6,0,.9,1.2,'brass'); b.box(-w/2+d/4,w/2-d/4,1.2,1.32,-d/2,d/2,'glass'); 
        for s in(-1,1): b.box(s*(w/2-d/4),s*w/2,1.2,1.32,-d/2+.45,d/2-.45,'glass')
        b.box(-.5,.4,1.32,1.45,-.4,.3,'book2',nc=1); b.box(-.4,.3,1.45,1.56,-.35,.25,'book3',nc=1)
def rug(b,w,d,st='cream',edge='sand'):
    b.box(-w/2,w/2,0,.05,-d/2,d/2,edge,'Rug',nc=1); b.box(-w/2+.5,w/2-.5,.05,.08,-d/2+.5,d/2-.5,st,'Rug',nc=1)
def tv(b,w=9,wood='walnut',panel='wall_dark'):
    with b.group('TV'):
        b.box(-w/2-1,w/2+1,0,10,-.15,0,panel,'Panel'); b.box(-w/2,w/2,.6,1.9,-1.7,-.15,wood,'Cabinet'); b.box(-w/2,w/2,.5,.6,-1.65,-.15,'neon','Glow',nc=1)
        b.box(-3.6,3.6,3.2,7.3,-.4,-.15,'black'); b.box(-3.5,3.5,3.3,7.2,-.45,-.4,'screen','Screen',use='tv',ua=dict(Kind='tv')); 
        b.cyl(w/2-.8,2.3,-.95,.5,.8,'marble',nc=1); b.ball(w/2-.8,3,-.95,1,'leaf',nc=1); b.box(-w/2+.4,-w/2+1.4,1.9,2.1,-1.3,-.5,'book1',nc=1)
def bed(b,w=6.4,c='sand',a='cognac',head='walnut'):
    with b.group('Bed'):
        b.box(-w/2-.4,w/2+.4,0,4.4,-.4,0,head,'Headboard'); b.box(-w/2+.1,w/2-.1,0,.3,-6.9,-.6,'black'); b.box(-w/2,w/2,.3,1.1,-7.2,-.4,c); b.box(-w/2+.1,w/2-.1,1.1,1.85,-7.1,-.4,'linen','Mattress',**lie(b,w))
        b.box(-w/2-.04,w/2+.04,.9,2,-7.26,-2.9,'linen','Duvet'); b.box(-w/2-.08,w/2+.08,.88,2.06,-6.9,-4.9,a,'Throw')
        for s in(-1,1): b.box(s*.25,s*(w/2-.3),1.85,2.45,-2.3,-.75,'linen','Pillow'); b.box(s*.5,s*(w/2-.7),1.85,2.75,-2.75,-2.35,a,'Pillow')
def night(b,wood='walnut',lit=True):
    with b.group('Nightstand'):
        b.box(-.9,.9,.4,1.7,-1.7,0,wood); b.box(-.8,.8,0,.4,-1.5,-.2,'black'); b.cyl(0,2.1,-.8,.22,.8,'brass',nc=1); b.cyl(0,2.95,-.8,1.1,.9,'neon',name='Shade',nc=1,use='lamp',**(dict(light=[12,.6]) if lit else {}))
def wardrobe(b,w=8,wood='walnut',front='wall_warm'):
    with b.group('Wardrobe'):
        b.box(-w/2,w/2,0,9,-1.9,0,wood); n=max(2,round(w/2)); u=w/n
        for i in range(n):
            b.box(-w/2+u*i+.05,-w/2+u*(i+1)-.05,.3,8.8,-2.02,-1.9,front,'Door'); x=-w/2+u*(i+1)-.3 if i%2==0 else -w/2+u*i+.3; b.box(x-.06,x+.06,3.6,5,-2.15,-2.02,'brass','WardrobeHandle',nc=1,**(dict(use='wardrobe') if i==0 else {}))
def desk(b,w=5,wood='walnut'):
    with b.group('Desk'):
        b.box(-w/2,w/2,2.35,2.55,-2.4,0,wood); b.box(-w/2,-w/2+.2,0,2.35,-2.3,-.1,'black'); b.box(w/2-1.3,w/2,0,2.35,-2.2,-.1,wood); b.box(-1.2,1.2,3,4.5,-.6,-.45,'screen','Screen',use='tv',ua=dict(Kind='pc')); b.box(-.15,.15,2.55,3,-.6,-.4,'black'); b.box(-.8,.8,2.55,2.62,-1.7,-1.2,'white',nc=1)
        with b.at(0,0,-4.2,'B'): chair(b,'leather_dark','black')
def chair(b,c='cream',leg='black'):
    with b.group('Chair'):
        b.seat(-.85,.85,1.3,1.6,-1.8,-.1,c); b.box(-.85,.85,1.6,3.3,-.35,-.05,c)
        for s in(-1,1): b.box(s*.6,s*.78,0,1.3,-1.65,-.2,leg)
def dining(b,n=3,c='cream',top='marble',leg='brass',step=2.5):
    """n chairs a side, long side along X, origin at the centre"""
    w=n*step+.6
    with b.group('Dining'):
        b.box(-w/2,w/2,2.35,2.55,-1.6,1.6,top); 
        for s in(-1,1): b.box(s*(w/2-1.4),s*(w/2-1),0,2.35,-1,1,leg)
        b.cyl(0,2.85,0,.6,.6,'marble_dark',nc=1); b.ball(0,3.5,0,1.1,'leaf2',nc=1)
        for i in range(n):
            x=(i-(n-1)/2)*step
            with b.at(x,0,2.9): chair(b,c)
            with b.at(x,0,-2.9,'B'): chair(b,c)
def pendant(b,n=3,step=2.4,drop=5.2,y=None,ax='x'):
    y=b.ceil if y is None else y
    with b.group('Pendants'):
        for i in range(n):
            o=(i-(n-1)/2)*step; x,z=(o,0) if ax=='x' else (0,o)
            b.cyl(x,y-drop/2,z,.08,drop,'black',nc=1); b.ball(x,y-drop-.4,z,1.1,'neon',name='PendantLamp',nc=1,**(dict(light=[16,.7]) if i==n//2 else {}))
def kitchen(b,w=11,front='wall_warm',top='marble',wood='walnut'):
    with b.group('Kitchen'):
        L=-w/2; f=L+3.1                                           # fridge on the left
        b.box(L,f,0,8.5,-2.3,0,front,'FridgeHousing'); b.box(L+.15,f-.15,.3,8.2,-2.45,-2.3,'steel','Fridge',use='fridge'); b.box(f-.5,f-.35,3,6,-2.62,-2.45,'black','FridgeHandle',nc=1)
        b.box(f,w/2,.35,2.8,-2.1,0,front,'Cabinets'); b.box(f,w/2,0,.35,-1.8,0,'black'); b.box(f,w/2,2.8,3.05,-2.3,0,top,'Worktop')
        b.box(f,w/2,3.05,5.2,-.12,0,top,'Splashback'); b.box(f,w/2,5.2,8.5,-1.2,0,wood,'WallUnits'); b.box(f+.1,w/2-.1,5.1,5.2,-1,-.2,'neon','Glow',nc=1)
        n=round((w/2-f)/2); u=(w/2-f)/n
        for i in range(n): b.box(f+u*i+.05,f+u*(i+1)-.05,.4,2.7,-2.2,-2.1,front,'Door'); b.box(f+u*i+.3,f+u*(i+1)-.3,2.45,2.53,-2.3,-2.2,'brass',nc=1); b.box(f+u*i+.05,f+u*(i+1)-.05,5.3,8.4,-1.28,-1.2,wood,'Door')
        h=f+u*(n-1)+u/2; b.box(h-1.1,h+1.1,3.05,3.1,-2,-.4,'screen','Hob',nc=1,use='cook'); b.cyl(h-.45,3.42,-1.45,.95,.6,'steel',name='Pot',nc=1); b.box(h-.5,h-.4,3.5,3.6,-2.6,-1.9,'black','PotHandle',nc=1); b.box(h-1,h+1,.8,2.2,-2.26,-2.2,'black','Oven',nc=1)
        k=f+u*.5+.3; b.box(k-.9,k+.9,3.05,3.09,-1.8,-.5,'steel','Sink',nc=1); tap(b,k,3.05,-.35,1.1)
def island(b,w=7,n=3,top='marble',body='walnut',c='cream'):
    """origin at the centre, stools on the front"""
    with b.group('Island'):
        b.box(-w/2+.2,w/2-.2,.2,2.85,-.9,1.1,body); b.box(-w/2+.4,w/2-.4,0,.2,-.7,.9,'black'); b.box(-w/2,w/2,2.85,3.1,-1.5,1.3,top)
        for i in range(n):
            x=(i-(n-1)/2)*(w/n)
            with b.group('Stool'): b.cyl(x,.05,-2.3,1.1,.1,'brass'); b.cyl(x,1,-2.3,.2,1.9,'brass',nc=1); _stool(b,x,c)
def _stool(b,x,c):
    with b.at(x,0,-2.3,'B'): b.seat(-.65,.65,1.95,2.25,-.65,.65,c); b.box(-.65,.65,2.25,3.1,.5,.65,c)
def toilet(b):
    with b.group('Toilet'):
        b.box(-.8,.8,1.2,2.9,-.7,0,'white'); b.box(-.45,.45,0,1.1,-2,-.5,'white'); b.seat(-.75,.75,1.1,1.4,-2.35,-.7,'white'); b.box(-.72,.72,1.4,2.8,-.86,-.72,'white','Lid'); b.box(-.25,.25,2.9,2.98,-.5,-.2,'steel','Flush',nc=1,use='toilet')
def vanity(b,w=4,n=1,wood='walnut',top='marble'):
    with b.group('Vanity'):
        b.box(-w/2,w/2,1.2,2.6,-1.9,0,wood); b.box(-w/2-.05,w/2+.05,2.6,2.8,-2,0,top); b.box(-w/2+.2,w/2-.2,1.1,1.2,-1.7,-.2,'neon','Glow',nc=1)
        for i in range(n):
            x=(i-(n-1)/2)*(w/n); b.box(x-.85,x+.85,2.8,3.15,-1.65,-.55,'white','Basin'); b.box(x-.7,x+.7,3.15,3.17,-1.5,-.7,'steel',nc=1); tap(b,x,2.8,-.3,.95,.65,3.17)
        b.box(-w/2,w/2,3.9,7.9,-.12,0,'mirror','Mirror'); b.box(-w/2,w/2,7.95,8.15,-.3,0,'neon_white','MirrorLight',nc=1,light=[14,.7])
def shower(b,w=3.4,d=3.4,left=True,right=True):
    """back against a wall, way in at the front"""
    with b.group('Shower'):
        b.box(-w/2,w/2,0,.12,-d,0,'marble_dark','Tray'); b.box(-w/2,w/2,.12,9,-.12,0,'tile_dark','ShowerWall'); b.cyl(0,8.2,-1.1,1.3,.1,'brass',name='ShowerHead',nc=1,use='shower'); b.box(-.06,.06,8.2,8.32,-1.1,-.1,'brass',nc=1); b.box(-.15,.15,3.6,4.2,-.25,-.12,'brass',nc=1)
        for s,o in((-1,left),(1,right)):
            if o: b.box(s*(w/2-.1),s*w/2,.12,7.5,-d,-.12,'glass','Screen')
def tub(b,l=5.8,w=2.8):
    """origin at the centre, long side along X"""
    with b.group('Bathtub'):
        b.box(-l/2,l/2,0,.5,-w/2,w/2,'white')
        for s in(-1,1): b.box(-l/2,l/2,.5,1.9,s*(w/2-.25),s*w/2,'white'); b.box(s*(l/2-.3),s*l/2,.5,1.9,-w/2+.25,w/2-.25,'white')
        b.box(-l/2+.3,l/2-.3,.5,1.45,-w/2+.25,w/2-.25,'water_clear','Water',nc=1); b.cyl(0,1.5,w/2+.35,.16,3,'brass',name='BathTap',nc=1,use='bath'); b.box(-.08,.08,2.9,3.02,w/2-.6,w/2+.4,'brass','Spout',nc=1); b.cyl(0,2.1,w/2-.5,.15,1.6,'water_clear',name='Stream',nc=1,noq=1,tr=1)
        for i,(x,z,d) in enumerate(((l*.28,.2,.8),(l*.18,-.4,.6),(l*.34,-.45,.55),(-.2,.35,.5))): b.ball(x,1.42,z*w/2.8,d,'white',name='Foam',nc=1,noq=1)
        with b.at(-l/2+1.55,0,0,'R'): b.seat(-.8,.8,.5,.62,-.8,.8,'white','BathSeat',notouch=1)
def towel(b,c='linen'):
    b.box(-1,1,4.4,4.5,-.3,-.2,'brass','TowelRail',nc=1); b.box(-.7,.7,2.6,4.55,-.38,-.15,c,'Towel',nc=1)
def plant(b,h=4.5,pot='marble'):
    with b.group('Plant'):
        b.cyl(0,.7,0,1.5,1.4,pot); b.cyl(0,1.42,0,1.3,.06,'soil',nc=1); b.cyl(0,1.4+(h-2.6)/2,0,.25,h-2.6,'trunk',nc=1)
        for x,y,z,d,l in((0,0,0,2,'leaf'),(.55,-.7,.3,1.4,'leaf2'),(-.5,-.6,-.35,1.5,'leaf2')): b.ball(x,h-.8+y,z,d,l,nc=1)
def lamp(b):
    with b.group('FloorLamp'): b.cyl(0,.08,0,1.3,.16,'brass'); b.cyl(0,2.9,0,.14,5.6,'brass',nc=1); b.cyl(0,6.1,0,1.7,1.2,'neon',name='Shade',nc=1,use='lamp',light=[16,.7])
def art(b,w=4,h=3,c=('navy','cognac','cream'),y=6):
    with b.group('Art'):
        b.box(-w/2,w/2,y-h/2,y+h/2,-.16,0,'black','Frame',nc=1); b.box(-w/2+.15,w/2-.15,y-h/2+.15,y+h/2-.15,-.2,-.16,c[2],nc=1)
        b.box(-w/2+.5,w*.1,y-h*.3,y+h*.2,-.24,-.2,c[0],nc=1); b.cyl(w*.2,y+.1,-.22,h*.45,.08,c[1],'z',nc=1)
def curtain(b,w,c='linen',h=None):
    h=b.ceil-.6 if h is None else h
    with b.group('Curtains'):
        for s in(-1,1): b.box(s*(w/2-1.3),s*w/2,.15,h,-.35,0,c,'CurtainL' if s<0 else 'CurtainR',nc=1,noq=1)
        b.box(-w/2,w/2,h,h+.15,-.25,-.1,'brass','CurtainRail',nc=1,use='curtain',ua=dict(Wide=w))
def books(b,w=6,h=8,wood='walnut'):
    with b.group('Bookcase'):
        for s in(-1,1): b.box(s*(w/2-.2),s*w/2,0,h,-1.3,0,wood)
        b.box(-w/2+.2,w/2-.2,0,h,-.12,0,wood,'BookBack',use='read'); n=round(h/2)
        for i in range(n+1): y=min(h-.2,i*h/n); b.box(-w/2+.2,w/2-.2,y,y+.2,-1.3,-.12,wood)
        for i in range(n):
            y=i*h/n+.2; x=-w/2+.4
            for k,(u,c,q) in enumerate(((1.3,'book1',1.1),(.9,'book3',.9),(1.2,'book2',1.2))):
                x2=x+u+(i%2)*.4
                if x2<w/2-.3: b.box(x,x2,y,y+q,-1.1,-.3,c,'Books',nc=1)
                x=x2+.25+.5*((i+k)%2)
def washer(b,n=2):
    with b.group('Laundry'):
        for i in range(n):
            x=(i-(n-1)/2)*2.3; b.box(x-1.1,x+1.1,0,2.9,-2.1,0,'white'); b.cyl(x,1.4,-2.12,1.5,.1,'screen','z','Drum',nc=1,use='washer'); b.box(x-.5,x+.5,1.2,1.5,-2.2,-2.17,('sage','blush','navy')[i%3],'Cloth',nc=1); b.box(x-.15,x+.35,1.5,1.85,-2.2,-2.17,'mustard','Cloth',nc=1); b.box(x-.9,x+.9,2.4,2.7,-2.14,-2.1,'steel',nc=1)
        b.box(-n*1.15,n*1.15,2.9,3.1,-2.2,0,'oakw')
def console(b,w=4,wood='walnut'):
    with b.group('Console'):
        b.box(-w/2,w/2,2.5,2.7,-1,0,wood); 
        for s in(-1,1): b.box(s*(w/2-.4),s*(w/2-.2),0,2.5,-.9,-.1,'brass')
        b.cyl(0,6,-.08,3,.12,'mirror','z',nc=1); b.cyl(-w/2+.8,3.1,-.5,.5,.8,'marble',nc=1); b.ball(-w/2+.8,3.8,-.5,.9,'leaf',nc=1)
def fireplace(b,w=9,h=13):
    with b.group('Fireplace'):
        b.box(-w/2,w/2,0,1.2,-2,0,'marble_dark'); b.box(-w/2,w/2,3.6,h,-2,0,'marble'); 
        for s in(-1,1): b.box(s*(w/2-1),s*w/2,1.2,3.6,-2,0,'marble')
        b.box(-w/2+1,w/2-1,1.2,3.6,-.3,0,'black'); b.box(-w/2+1.4,w/2-1.4,1.2,1.5,-1.4,-.7,'stone_dark'); b.box(-w/2+1.6,w/2-1.6,1.5,2.4,-1.15,-.95,'neon_amber','Flame',nc=1,light=[18,1],use='fire')
def lounger(b,c='linen'):
    with b.group('Lounger'):
        b.box(-1.2,1.2,.5,.8,-6,0,'oakw'); b.seat(-1.1,1.1,.8,1.15,-5.9,-2,c); b.box(-1.1,1.1,.8,2.2,-2,-.3,c)
        for z in(-5.4,-.8): b.box(-1,1,0,.5,z-.15,z+.15,'oakw')
def parasol(b,c='linen'):
    with b.group('Parasol'): b.cyl(0,.15,0,2,.3,'concrete'); b.cyl(0,4.5,0,.25,8.6,'oakw',nc=1); b.cyl(0,8.6,0,8,.25,c,nc=1); b.cyl(0,8.85,0,4,.25,c,nc=1)
def tree(b,h=14,s=1):
    with b.group('Tree'):
        b.cyl(0,h*.28,0,.9*s,h*.56,'trunk')
        for x,y,z,d,l in((0,.72,0,7,'leaf'),(2,.6,1,5,'leaf2'),(-1.9,.62,-1,5.2,'leaf2'),(.4,.9,-.6,4.6,'leaf')): b.ball(x*s,h*y,z*s,d*s,l,nc=1)
def planter(b,w,d=2,h=1.6,st='stone'):
    with b.group('Planter'):
        b.box(-w/2,w/2,0,h,-d/2,d/2,st); b.box(-w/2+.2,w/2-.2,h,h+1.3,-d/2+.2,d/2-.2,'leaf','Hedge',nc=1)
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
            with b.group('Stool'): b.cyl(x,.05,-7.6,1.1,.1,'brass'); b.cyl(x,1,-7.6,.2,1.9,'brass',nc=1)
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
def firepit(k): k.cyl(0,.7,0,3.6,1.4,'stone_dark'); k.cyl(0,1.5,0,2.2,.2,'neon_amber',name='Flame',nc=1,light=[22,1],use='fire')
def hottub(k):
    '''square tub, four seats facing in, warm bubbly water'''
    with k.group('HotTub'):
        for s in(-1,1): k.box(s*4.2,s*5,0,3,-5,5,'charwood','TubWall'); k.box(-4.2,4.2,0,3,s*4.2,s*5,'charwood','TubWall'); k.box(s*4,s*5.15,3,3.2,-5.15,5.15,'marble','Rim'); k.box(-4,4,3,3.2,s*4,s*5.15,'marble','Rim')
        k.box(-4.2,4.2,0,.3,-4.2,4.2,'ctile_blue','TubFloor')
        for q,f in((( 0,3.1),'F'),((0,-3.1),'B'),((3.1,0),'L'),((-3.1,0),'R')):
            with k.at(q[0],0,q[1],f): k.box(-1.7,1.7,.3,1.1,-.9,1.1,'ctile_blue','Bench'); k.seat(-.9,.9,1.1,1.2,-.9,.9,'ctile_blue','TubSeat',notouch=1)
        k.box(-4.2,4.2,.32,2.55,-4.2,4.2,'water','HotTubWater',nc=1,light=[16,1]); k.box(-.9,.9,3.2,3.4,4.3,4.9,'steel','TubPanel',nc=1,use='hottub')
        for i in range(2): k.box(5,6.2+1.2*(1-i),1*i,1*(i+1),-2,2,'oakw','Step')
