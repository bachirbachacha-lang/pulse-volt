"""Street kit for the towns of the big world. A town is a set of its own. Its coordinates are the ones of the world, heights count from the floor of its flat place:
roads -.6, pavements and squares -.1, floors 0. The grass between the streets is real ground (World.luau) and the trees are put up around every player (Growth.luau), so they are
no parts of the file: both come out of out/towns/<name>.json (read by worldfile.py)."""
from common import *
from streets import Ground, signal
import roadside as S, json, os, random
R0=-.6
N=dict(nc=1,noq=1)
class Town:
    def __init__(s,b,name,pad,walk=12,road='asphalt',pave='paving',seed=5):
        s.b=b; s.name=name; s.pad=pad; s.g=Ground(b); s.st=[]; s.yards=[]; s.squares=[]; s.green=[]; s.wild=[]; s.walk=walk; s.road=road; s.pave=pave; s.r=random.Random(seed); s.keep=[]; s.routes=[]; s.stops=[]; s.places=[]; s.deep=[]; s.holes=[]; s.snow=[]
    def street(s,ax,c,w,a0,a1,main=False,lines=True,walk=None): s.st.append(dict(ax=ax,c=c,w=w,a0=a0,a1=a1,main=main,lines=lines,walk=s.walk if walk is None else walk))
    def yard(s,*r): s.yards.append(r)
    def square(s,x0,x1,z0,z1,st='paving',name='Plaza'): s.squares.append(((x0,x1,z0,z1),st,name))
    def lawn(s,x0,x1,z0,z1): s.green.append((x0,x1,z0,z1))
    def plant(s,kind,x,z,turn=None,y=None): s.wild.append((kind,round(x,1),round(z,1),round(s.r.uniform(0,6.28) if turn is None else turn,2),y))
    def rect(s,q,o=0,e=0): a=(q['a0']-e,q['a1']+e,q['c']-q['w']/2-o,q['c']+q['w']/2+o); return a if q['ax']=='x' else (a[2],a[3],a[0],a[1])
    def crossings(s):
        L=[]
        for p in s.st:
            if p['ax']!='x': continue
            for q in s.st:
                if q['ax']!='z': continue
                hp,hq=p['w']/2,q['w']/2
                if p['a0']-1<=q['c']+hq and p['a1']+1>=q['c']-hq and q['a0']-1<=p['c']+hp and q['a1']+1>=p['c']-hp:
                    L.append(dict(x=q['c'],z=p['c'],hx=hq,hz=hp,W=p['a0']<q['c']-hq-6,E=p['a1']>q['c']+hq+6,N=q['a0']<p['c']-hp-6,S=q['a1']>p['c']+hp+6,p=p,q=q))
        return L
    def ends(s,q):
        """which ends of a street lie on the edge of the town, where the highway goes on"""
        e=s.pad[:2] if q['ax']=='x' else s.pad[2:]; return abs(q['a0']-e[0])<2,abs(q['a1']-e[1])<2
    def build(s,trees=48,lamps=48,signals=True,zebras=True,kerb=True,lampfn=None,tree=('Oak1','Oak2','Oak3'),puddles=True):
        b=s.b; g=s.g; X=s.crossings(); r=s.r
        with b.group('Roads'):
            for q in s.st: g.put(s.rect(q),s.road,'Road',R0)
            for q in s.yards: g.put(q,'asphalt','CarPark',R0)
        with b.group('Squares'):
            for q,st,n in s.squares: g.put(q,st,n)
        with b.group('Pavements'):
            for q in s.st:
                a,c=s.ends(q); w=q['walk']; R=list(s.rect(q,w))
                if w<=0: continue
                i=0 if q['ax']=='x' else 2; R[i]-=0 if a else w; R[i+1]+=0 if c else w; g.put((max(R[0],s.pad[0]),min(R[1],s.pad[1]),max(R[2],s.pad[2]),min(R[3],s.pad[3])),s.pave,'Pavement')
        L=lambda x0,x1,z0,z1,n='RoadLine':b.box(x0,x1,R0-.02,R0+.045,z0,z1,'line',n,nc=1,noq=1)
        def along(q,a0,a1,o0,o1,n='RoadLine'): L(a0,a1,q['c']+o0,q['c']+o1,n) if q['ax']=='x' else L(q['c']+o0,q['c']+o1,a0,a1,n)
        near=lambda q,a,m:any((c['p'] is q and abs(a-c['x'])<c['hx']+m) or (c['q'] is q and abs(a-c['z'])<c['hz']+m) for c in X)
        with b.group('RoadLines'):
            for q in s.st:
                if not q['lines']: continue
                n=int((q['a1']-q['a0'])/22); u=(q['a1']-q['a0'])/n
                for i in range(n):
                    a=q['a0']+u*(i+.5)
                    if near(q,a,17): continue
                    if q['main']: [along(q,a-4,a+4,o-.2,o+.2) for o in(-13,13)]
                    else: along(q,a-4,a+4,-.2,.2)
            if zebras:
                for c in X:
                    for k,on in(('W',c['W']),('E',c['E']),('N',c['N']),('S',c['S'])):
                        if not on: continue
                        h=c['hz'] if k in 'WE' else c['hx']; m=int((2*h-1)/3.4); u=(2*h-3.4*m+1.7)/2
                        for i in range(m):
                            t=-h+u+3.4*i; lo,hi=((-1,1)[k in 'ES']*((c['hx'] if k in 'WE' else c['hz'])+d) for d in(2.5,11)); lo,hi=min(lo,hi),max(lo,hi)
                            if k in 'WE': L(c['x']+lo,c['x']+hi,c['z']+t,c['z']+t+1.7,'Zebra')
                            else: L(c['x']+t,c['x']+t+1.7,c['z']+lo,c['z']+hi,'Zebra')
                        d=(c['hx'] if k in 'WE' else c['hz'])+13.5
                        if k=='W': L(c['x']-d-.5,c['x']-d+.5,c['z']+.6,c['z']+h-.6,'StopLine')
                        elif k=='E': L(c['x']+d-.5,c['x']+d+.5,c['z']-h+.6,c['z']-.6,'StopLine')
                        elif k=='N': L(c['x']-h+.6,c['x']-.6,c['z']-d-.5,c['z']-d+.5,'StopLine')
                        else: L(c['x']+.6,c['x']+h-.6,c['z']+d-.5,c['z']+d+.5,'StopLine')
        with b.group('Median'):
            for q in s.st:
                if not q['main']: continue
                cuts=sorted([(c['x']-c['hx']-14,c['x']+c['hx']+14) for c in X if c['p'] is q]+[(c['z']-c['hz']-14,c['z']+c['hz']+14) for c in X if c['q'] is q]); a=q['a0']+10; seg=[]
                for u,v in cuts+[(q['a1']-10,1e9)]:
                    if u-a>24: seg.append((a,u))
                    a=max(a,v)
                for u,v in seg:
                    with (b.at(0,0,q['c']) if q['ax']=='x' else b.at(q['c'],0,0,turn=-90)):          # turn -90: local x runs along the street
                        if q['ax']=='z': pass
                        b.box(u,v,R0,0,-3.2,3.2,'concrete','MedianKerb',hx='#c4bfb5'); b.box(u+.5,v-.5,0,.07,-2.7,2.7,'grass','MedianGrass',nc=1)
                    n=max(1,int((v-u)/26)); 
                    for i in range(n): a=u+(v-u)*(i+.5)/n; s.plant('Palm%d'%(1+i%2),*((a,q['c']) if q['ax']=='x' else (q['c'],a)))
                    for i in range(max(1,n//3)):
                        a=u+(v-u)*(i+.5)/max(1,n//3)+13
                        if a<v-6:
                            with (b.at(a,.05,q['c']) if q['ax']=='x' else b.at(q['c'],.05,a,'R')): flowerbed(b,9,3,('petal_red','petal_yellow','petal_pink'))
        if signals:
            with b.group('TrafficLights'):
                for c in X:
                    if not(c['p']['main'] and c['q']['main']): continue
                    x,z,hx,hz=c['x'],c['z'],c['hx'],c['hz']
                    if c['N']: P(b,x-hx-3,z-hz-15,'F',signal,0,y=-.1); s.stops.append((x,z-hz-15,(0,1),0))
                    if c['S']: P(b,x+hx+3,z+hz+15,'B',signal,0,y=-.1); s.stops.append((x,z+hz+15,(0,-1),0))
                    if c['E']: P(b,x+hx+15,z-hz-3,'R',signal,1,y=-.1); s.stops.append((x+hx+15,z,(-1,0),1))
                    if c['W']: P(b,x-hx-15,z+hz+3,'L',signal,1,y=-.1); s.stops.append((x-hx-15,z,(1,0),1))
        if kerb:
            rects=[s.rect(q) for q in s.st]+list(s.yards); skip=[]
            for q in s.st:
                a,c=s.ends(q)
                for on,v in((a,q['a0']),(c,q['a1'])):
                    if on: skip.append((q['ax'],v,q['c']-q['w']/2,q['c']+q['w']/2))
            with b.group('Kerbs'): S.kerbs(b,rects,skip=skip)
        with b.group('Verges'):                                       # the narrow strip between a kerb and the real ground
            own=[s.rect(q,max(q['walk'],0)) for q in s.st]+list(s.yards)+[q for q,_,_ in s.squares]; e=6.4
            for q in list(s.yards)+[s.rect(q) for q in s.st if q['walk']<6]:
                R=[max(q[0]-e,s.pad[0]),min(q[1]+e,s.pad[1]),max(q[2]-e,s.pad[2]),min(q[3]+e,s.pad[3])]
                for u in b.cut(R,own): b.box(u[0],u[1],-1.3,-.42,u[2],u[3],'snow' if s.snow else 'grass','Verge')
                own.append(tuple(R))
        with b.group('RoadDetail'):
            S.patches(b,[s.rect(q) for q in s.st],r,7000)
            for q in s.st:
                for i in range(int((q['a1']-q['a0'])/190)): a=q['a0']+95+190*i+r.uniform(-20,20); o=r.choice((-1,1))*q['w']*.22; S.manhole(b,*((a,q['c']+o) if q['ax']=='x' else (q['c']+o,a)))
                for i in range(int((q['a1']-q['a0'])/110)):
                    a=q['a0']+60+110*i
                    if near(q,a,16): continue
                    for sd in(-1,1): o=sd*(q['w']/2-.6); S.drain(b,*((a,q['c']+o) if q['ax']=='x' else (q['c']+o,a)),'z' if q['ax']=='x' else 'x')
        if puddles:
            with b.group('Puddles'):
                for q in s.st:
                    for i in range(int((q['a1']-q['a0'])/130)): a=r.uniform(q['a0']+8,q['a1']-8); o=r.uniform(-.42,.42)*q['w']; o=o if not q['main'] or abs(o)>5 else 9; S.puddle(b,r,*((a,q['c']+o) if q['ax']=='x' else (q['c']+o,a)),R0,r.uniform(3.5,8))
        # lamps and trees in turn along the kerb. keep: places that must stay free (x0,x1,z0,z1)
        free=lambda x,z:not any(k[0]<x<k[1] and k[2]<z<k[3] for k in s.keep)
        with b.group('Lamps'):
            for q in s.st:
                if q['walk']<=0: continue
                for sd in(-1,1):
                    o=sd*(q['w']/2+2.2); n=int((q['a1']-q['a0'])/24); k=0
                    for i in range(n):
                        a=q['a0']+24*(i+.5)+(12 if sd>0 else 0)
                        if a>q['a1']-3 or near(q,a,17): continue
                        x,z=(a,q['c']+o) if q['ax']=='x' else (q['c']+o,a)
                        if not free(x,z): continue
                        k+=1
                        if lamps and k%round(lamps/24*2)==0: P(b,x,z,('B' if sd<0 else 'F') if q['ax']=='x' else ('R' if sd<0 else 'L'),lampfn or streetlamp,y=-.1)
                        elif trees and k%2==1: s.plant(tree[r.randrange(len(tree))],x+(0 if q['ax']=='x' else sd*.8),z+(sd*.8 if q['ax']=='x' else 0),y=-.1); pit(b,x+(0 if q['ax']=='x' else sd*.8),z+(sd*.8 if q['ax']=='x' else 0))
        s.save()
    def save(s):
        cut=[]
        for q in [s.rect(q) for q in s.st]+list(s.yards)+s.deep: cut.append((math.floor((q[0]-2)/4)*4,math.ceil((q[1]+2)/4)*4,math.floor((q[2]-2)/4)*4,math.ceil((q[3]+2)/4)*4))
        green=[r for l in s.green for r in s.b.cut([math.ceil(l[0]/4)*4,math.floor(l[1]/4)*4,math.ceil(l[2]/4)*4,math.floor(l[3]/4)*4],cut)]
        white=[(*r,s.pad[4]-.32,6) for l in s.snow for r in s.b.cut([math.floor(l[0]/4)*4,math.ceil(l[1]/4)*4,math.floor(l[2]/4)*4,math.ceil(l[3]/4)*4],cut)]
        os.makedirs('out/towns',exist_ok=True); json.dump(dict(name=s.name,pad=s.pad,y=s.pad[4],green=green,holes=white+s.holes,wild=s.wild,routes=s.routes,stops=s.stops,places=s.places),open(f'out/towns/{s.name}.json','w'))
def pit(b,x,z): b.box(x-2,x+2,-.14,-.07,z-2,z+2,'dark','TreeGrate',nc=1,noq=1,hx='#55524c',mat='DiamondPlate'); b.cyl(x,-.1,z,2.6,.1,'soil',name='TreeSoil',**N)
def modernlamp(b):
    """a tall street lamp with a flat head, light on at night"""
    b.cyl(0,.25,0,.9,.5,'dark',name='LampFoot',nc=1); b.cyl(0,8.5,0,.34,17,'zinc_dark',name='LampPost'); b.beam((0,16.6,.1),(0,17.5,-6.2),.28,.22,'zinc_dark','LampArm',nc=1); b.box(-.55,.55,17.25,17.5,-8.4,-5.4,'zinc_dark','LampHead',nc=1); b.box(-.45,.45,17.17,17.25,-8.3,-5.5,'neon_white','LampGlow',nc=1,tag='DreamNight',light=[44,1.1])
def welcome(b,text,sub,w=30,st='stone_dark',c='#ffffff'):
    """a stone at the edge of the town with its name"""
    with b.group('TownSign'): b.box(-w/2,w/2,-.6,7,-1,1,st,'TownStone'); b.box(-w/2-.6,w/2+.6,7,7.6,-1.4,1.4,'concrete','TownStoneTop'); b.box(-w/2-1.5,w/2+1.5,-.6,.7,-2.4,2.4,'concrete','TownStoneFoot'); b.sign(0,4.4,-1.05,w-3,3,text,st='dark',color=c,d=.1); b.sign(0,1.9,-1.05,w-6,1.3,sub,st='dark',color='#d8d2c4',d=.1); [P(b,s*(w/2-3),-3.6,'F',bush,.8) for s in(-1,1)]
# ---------------------------------------------------------------- houses in a row
def rowhouse(b,w,d,n,wall='brick',trim='stone',k=0,shop=None,name='SHOP',c='teal',seed=1,sc='#ffffff',roof='concrete',deep=None,backdoor=False):
    """one house of a street front. a real shop on the ground, n floors of flats above it (lit at night, not to walk in). origin: the middle of the front line. the front looks to -Z, the house stands behind it"""
    r=random.Random(seed); F=12.; H=13.4+F*n; x0,x1=-w/2,w/2; cols=max(2,round(w/8.5)); u=w/cols
    with b.group('RowHouse'):
        # ground floor
        with b.group('Shop'):
            m=max(6,w-7); b.ext('x',.45,x0,x1,[(x0+4.2,5,9.4,'glass',dict(hinge=-1)),((x0+7.4+x1-1)/2,x1-1-x0-7.4,10.4,'win',dict(sill=1.4,div=max(2,round((w-9)/6))))],-1,sto=wall,sti='wall',fr='black'); b.ext('z',x0+.45,.9,d-.9,(),-1,sto=wall); b.ext('z',x1-.45,.9,d-.9,(),1,sto=wall); b.ext('x',d-.45,x0,x1,[(x1-6,4.6,8.6,'door',dict(st='zinc_dark'))] if backdoor else (),1,sto=wall)
            b.box(x0+.4,x1-.4,11.5,13.3,-.5,.1,'dark' if c=='dark' else c,'ShopBoard',nc=1); b.sign(0,12.4,-.55,min(w-3,len(name)*1.5+2),1.5,name,st='dark' if c=='dark' else c,color=sc,d=.08); [b.rod((x,13.6,-.2),(x,13.9,-1.6),.12,'dark','SignLampArm',**N) for x in(x0+w*.25,x1-w*.25)]; [b.box(x-.6,x+.6,13.7,13.95,-2.1,-1.5,'neon_white','SignLamp',tag='DreamNight',**N) for x in(x0+w*.25,x1-w*.25)]
            if shop: shop(b,w-1.8,d-1.8)
        # the flats: dark glass behind piers and bands
        with b.group('Flats'):
            b.box(x0,x1,13.0,13.9,0,d,trim,'FloorBand')
            for z,s in((.62,-1),(d-.62,1)):
                b.box(x0+.3,x1-.3,13.9,H-1.2,z-.12,z+.12,'tower_dark' if 'tower_dark' in STY else 'glass_ext','TowerGlass')
                pw=(1.5,2.3,1.,1.9)[k%4]
                for i in range(cols+1): a=x0+u*i; q=(max(x0,a-pw/2-(pw/2 if i in(0,cols) else 0)),min(x1,a+pw/2+(pw/2 if i in(0,cols) else 0))); b.box(q[0],q[1],13.9,H,*sorted((z+s*.62,z-s*.2)),wall,'Pier')
                for f in range(n+1):
                    y=13.9+F*f; lo,hi=(y-.05,y+(2.6 if k%4!=2 else 1.3)) if f<n else (H-1.6,H); b.box(x0+.02,x1-.02,lo,hi,*sorted((z+s*.5,z-s*.23)),wall if k%4!=2 else trim,'Spandrel')
                    if f<n and s<0: b.box(x0,x1,hi,hi+.22,z+s*.78,z+s*.1,trim,'WindowSill',nc=1)
                if s<0:
                    for i in range(cols): a=x0+u*(i+.5); b.box(a-.13,a+.13,13.9,H-1.4,z-.32,z-.05,'whiteboard' if k%2 else 'dark','WindowBar',**N)
                for q in r.sample(range(n*cols),min(n*cols,max(2,n*cols//5))):
                    f,i=divmod(q,cols); a=x0+u*(i+.5); b.box(a-u/2+pw/2+.1,a+u/2-pw/2-.1,16.6+F*f,13.8+F*f+F-.4,z-s*.5-.1,z-s*.5+.1,'neon','FlatLight',tag='DreamNight',hx=r.choice(('#ffd9a0','#ffe6c0','#fff0d8','#ffcf8a')),**N)
                if s<0 and k%4 in(1,3):
                    for f in range(n):
                        for i in range(cols):
                            if (i+f*(k%4==1))%2: continue
                            a=x0+u*(i+.5); y=13.9+F*f; b.box(a-u/2+.5,a+u/2-.5,y-.35,y,-4.2,.1,'whiteboard' if k%4==1 else trim,'Balcony'); b.box(a-u/2+.5,a+u/2-.5,y,y+3.2,-4.2,-4.05,'glass_rail' if k%4==1 else 'dark','BalconyRail',nc=1,**({} if k%4==1 else dict(mat='DiamondPlate',tr=.35))); [b.box(a+q*(u/2-.58)-.08,a+q*(u/2-.58)+.08,y,y+3.2,-4.1,.0,'glass_rail' if k%4==1 else 'dark','BalconyRail',nc=1) for q in(-1,1)]
                            if r.random()<.5: b.oval(a+r.uniform(-1.5,1.5),y+3.2,-3.9,2.2,1.4,1.1,'leaf','BalconyPlant',hx=r.choice(('#5c8a4c','#7a9e58','#c86a7a')),noq=1)
            for x in(x0,x1): b.box(*sorted((x,x-(1 if x>0 else -1)*.9)),13.9,H,.9,d-.9,wall,'SideWall')
            b.box(x0+.9,x1-.9,13.9,H-1.2,d*.3,d*.7,'char','FlatCore',mat='SmoothPlastic',hx='#4b4a48')
            b.box(x0-.35,x1+.35,H,H+.7,-.55,d+.4,trim,'Cornice2'); b.box(x0+.6,x1-.6,H+.68,H+.82,.6,d-.6,roof,'RoofDeck'); [b.box(*q,H+.7,H+2.6,*z,wall,'Parapet') for q,z in(((x0,x1),(0,.6)),((x0,x1),(d-.6,d)),((x0,x0+.6),(.6,d-.6)),((x1-.6,x1),(.6,d-.6)))]
            t=r.random()
            if t<.5:
                with b.at(r.uniform(-w/5,w/5),H+.8,d*.55): acunit(b)
            if t>.3: b.box(-3,3,H+.8,H+8,d*.62,d*.62+6,wall,'StairHouse'); b.box(-1.6,1.6,H+.85,H+6.8,d*.62-.08,d*.62+.02,'zinc_dark','RoofDoor',nc=1)
def row(b,x,z,f,L,d=34):
    """houses next to each other. L: dicts for rowhouse. (x, z) the middle of the whole front line"""
    W=sum(q['w'] for q in L); a=-W/2
    with b.at(x,0,z,f):
        for i,q in enumerate(L): q=dict(q); w=q.pop('w'); P(b,a+w/2,0,'F',rowhouse,w,q.pop('d',d),**q); a+=w
    return W
