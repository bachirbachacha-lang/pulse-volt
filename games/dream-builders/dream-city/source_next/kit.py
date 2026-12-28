"""Small building kit: axis-aligned parts with a transform stack. Units are studs, Y up, front of the tower is -Z."""
import math, json
from contextlib import contextmanager
STY = {}
def sty(name, hexc, mat, tr=0.0, refl=0.0): STY[name] = dict(hex=hexc, mat=mat, tr=tr, refl=refl)
for a in [
 ('wall','#f1ece3','Plaster'),('wall_warm','#ddd0bc','Plaster'),('wall_dark','#57504a','Plaster'),('wall_sage','#a9b39c','Plaster'),('wall_navy','#3d4c63','Plaster'),('wall_clay','#c39a80','Plaster'),
 ('ceiling','#faf8f4','Plaster'),('concrete','#b9b4ab','Concrete'),('stone','#e8e2d6','Limestone'),('stone_dark','#6e6862','Slate'),
 ('bronze','#7d5f3e','Metal'),('brass','#b8935a','Metal'),('black','#2b2a2a','Metal'),('steel','#b9bdc0','Metal'),('white','#fafafa','SmoothPlastic'),
 ('glass','#cfe6e6','Glass',.65),('glass_ext','#b5d0da','Glass',.6),('glass_rail','#d5ebee','Glass',.72),('frost','#eef4f4','Glass',.18),('mirror','#dfe9ec','Glass',.0,.45),
 ('oak','#c8a678','WoodPlanks'),('walnut_floor','#7c573c','WoodPlanks'),('ash','#d9c7a8','WoodPlanks'),('walnut','#6d4a33','Wood'),('oakw','#c39f70','Wood'),('charwood','#3f3935','Wood'),
 ('marble','#f3f0ec','Marble'),('marble_dark','#3a3735','Marble'),('marble_green','#3f5a4c','Marble'),('tile','#d9d6d0','CeramicTiles'),('tile_dark','#77736d','Slate'),('terrazzo','#d8d2c8','Granite'),
 ('carpet_cream','#dcd2c1','Carpet'),('carpet_grey','#9b9894','Carpet'),('carpet_navy','#44536b','Carpet'),('rubber','#3b3d3f','Rubber'),
 ('cream','#ece5d9','Fabric'),('sand','#cfc0a6','Fabric'),('char','#55524f','Fabric'),('sage','#8b9a7c','Fabric'),('navy','#33445e','Fabric'),('cognac','#a9683c','Fabric'),('clay','#b9714f','Fabric'),('blush','#d8b3a2','Fabric'),('linen','#f6f3ee','Fabric'),('mustard','#c99a3f','Fabric'),
 ('leather','#8a5a3c','Leather'),('leather_dark','#3a322e','Leather'),
 ('neon','#ffe3b5','Neon'),('neon_white','#fff6e6','Neon'),('neon_blue','#8fd3ff','Neon'),('screen','#141519','SmoothPlastic',0,.12),
 ('water','#7fd0de','Glass',.45),('water_clear','#cfeef2','Glass',.6),('slat','#8a6446','Wood'),('pool_tile','#8fd0d8','CeramicTiles'),('leaf','#4f7d45','LeafyGrass'),('leaf2','#6b9455','LeafyGrass'),('trunk','#6b4d36','Wood'),('soil','#4a3a2d','Ground'),
 ('grass','#78a35a','Grass'),('asphalt','#4c4d50','Asphalt'),('paving','#cbc5b9','Pavement'),('line','#f2f0e8','SmoothPlastic'),('book1','#8c3f36','SmoothPlastic'),('book2','#3f5a6e','SmoothPlastic'),('book3','#c7a45b','SmoothPlastic'),('green_felt','#2f7a55','Fabric'),

 ('brick','#a5604a','Brick'),('brick_sand','#cbb08c','Brick'),('brick_white','#e9e4da','Brick'),('brick_grey','#8b8a88','Brick'),('plaster_sand','#e3cfa9','Plaster'),('plaster_white','#f5f1e8','Plaster'),('plaster_pink','#e5b3a6','Plaster'),('plaster_blue','#9fbfd0','Plaster'),('plaster_yellow','#eccd86','Plaster'),('plaster_green','#a9c3a1','Plaster'),('plaster_terra','#cf8a68','Plaster'),('plaster_lilac','#c3b4d3','Plaster'),
 ('roof_tile','#b3573c','ClayRoofTiles'),('roof_dark','#4b4a4f','RoofShingles'),('roof_brown','#77543f','RoofShingles'),('roof_blue','#4d6a80','RoofShingles'),('cobble','#a8a096','Cobblestone'),('sand_floor','#dcc79b','Sand'),('sandstone','#dcc08e','Sandstone'),('ctile','#e8ecec','CeramicTiles'),('ctile_blue','#8fb8c6','CeramicTiles'),('ctile_mint','#b5d3c4','CeramicTiles'),('ctile_check','#c9b7a0','CeramicTiles'),
 ('red','#cf4a3d','SmoothPlastic'),('orange','#ee8a3c','SmoothPlastic'),('yellow','#f4c542','SmoothPlastic'),('green','#5aa469','SmoothPlastic'),('teal','#3a9a98','SmoothPlastic'),('blue','#3f7fc4','SmoothPlastic'),('navyp','#2c3e5c','SmoothPlastic'),('purple','#8465b5','SmoothPlastic'),('pink','#ee9ab4','SmoothPlastic'),('mint','#b8e0cf','SmoothPlastic'),('creamp','#f6ead2','SmoothPlastic'),('brown','#7a5238','SmoothPlastic'),('grey','#8d9196','SmoothPlastic'),('lightgrey','#cfd3d6','SmoothPlastic'),('dark','#2f3237','SmoothPlastic'),('choc','#5a3826','SmoothPlastic'),('bread','#d79a55','SmoothPlastic'),('lime','#9ccc4a','SmoothPlastic'),
 ('blackboard','#2f4a3f','SmoothPlastic'),('whiteboard','#fcfdfd','SmoothPlastic',0,.05),('cork','#c89a62','Cardboard'),('card','#c9a372','Cardboard'),('gymfloor','#d8a566','WoodPlanks'),('court','#c86f4c','Concrete'),('court_blue','#4d86ab','Concrete'),('turf','#5f9c4d','Grass'),('rubber_red','#b8584a','Rubber'),('rubber_blue','#4f86b5','Rubber'),('rubber_green','#6aa564','Rubber'),
 ('neon_red','#ff5a4d','Neon'),('neon_green','#6dff8f','Neon'),('neon_amber','#ffc24d','Neon'),('neon_pink','#ff8fc8','Neon'),('neon_purple','#b48cff','Neon'),
 ('carpet_red','#a6433f','Carpet'),('carpet_teal','#4d8583','Carpet'),('carpet_green','#7c9a76','Carpet'),('petal_pink','#f3b9c9','SmoothPlastic'),('petal_white','#fffaf5','SmoothPlastic'),('petal_red','#d9485a','SmoothPlastic'),('petal_yellow','#ffd75e','SmoothPlastic'),('petal_blue','#7f9fe0','SmoothPlastic'),('leaf3','#86a86a','LeafyGrass'),
 ('paint_red','#b93432','SmoothPlastic',0,.12),('paint_blue','#2f62a8','SmoothPlastic',0,.12),('paint_white','#f1f3f4','SmoothPlastic',0,.12),('paint_black','#25272b','SmoothPlastic',0,.15),('paint_yellow','#f2bd35','SmoothPlastic',0,.1),('paint_orange','#dd7430','SmoothPlastic',0,.12),('paint_green','#4b7f62','SmoothPlastic',0,.12),('paint_silver','#b4babf','SmoothPlastic',0,.18),('tyre','#1f2022','Rubber'),('lamp_red','#8f1f1a','SmoothPlastic',0,.18),('lamp_amber','#d98a2b','SmoothPlastic',0,.15),('cabinglass','#9dbccb','Glass',.68,.12),('carglass','#2c3b46','Glass',.5,.2),('gold','#e0b04a','Metal'),('water_deep','#4aa9c9','Glass',.4),
 ('sea','#2f97b8','SmoothPlastic',0,.08),('sea_floor','#58b3c4','Sand'),('beach_sand','#ecd9ac','Sand'),('deck','#b98d5f','WoodPlanks'),('deck_grey','#a7a196','WoodPlanks'),('ice','#e3f3fa','Ice'),('snow','#f7fbff','Snow'),('rock','#8a8279','Rock'),('straw','#d9b96a','Fabric'),('runway','#5b5d62','Asphalt'),('sky','#8cc7e8','SmoothPlastic'),('coral','#f0806a','SmoothPlastic'),('aqua','#59c3cf','SmoothPlastic'),('rope','#d8c49a','Fabric'),('fur_brown','#a9744a','Fabric'),('fur_grey','#9b9a9c','Fabric'),('fur_white','#f3efe6','Fabric'),('fur_black','#34302e','Fabric'),('fur_gold','#d6a044','Fabric'),('fur_sand','#cfae7d','Fabric'),('fur_pink','#f29aa8','Fabric'),('moon','#b9b7b3','Slate'),('moon_dark','#8f8d8a','Slate'),('neon_teal','#58f0e0','Neon'),
 ('trim','#f6f3ea','SmoothPlastic'),('trim_dark','#4a3a2f','Wood'),('trim_grey','#8e9397','Metal'),('zinc','#a9b0b4','Metal'),('zinc_dark','#5d6266','Metal'),('lead','#6b6f73','Slate'),
]: sty(*a)

I3=[[1,0,0],[0,1,0],[0,0,1]]
def mm(a,b): return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def mv(a,v): return [sum(a[i][k]*v[k] for k in range(3)) for i in range(3)]
def yaw(deg):
    t=math.radians(deg); c,s=math.cos(t),math.sin(t)
    if abs(c)<1e-9:c=0.0
    if abs(s)<1e-9:s=0.0
    return [[c,0,s],[0,1,0],[-s,0,c]]
FACE={'F':0,'L':90,'B':180,'R':-90}          # direction the front of a thing looks: Front -Z, Back +Z, Left -X, Right +X
def sub(a,b): return [u-v for u,v in zip(a,b)]
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def unit(a): L=math.sqrt(sum(u*u for u in a)); return [u/L for u in a]
def dist2(a,b): return sum((u-v)**2 for u,v in zip(a,b))
def cols(X,Y,Z): return [[X[i],Y[i],Z[i]] for i in range(3)]
def turn3(rx=0,ry=0,rz=0):
    """turning by three angles in degrees (about X, then Y, then Z)"""
    a,b,c=map(math.radians,(rx,ry,rz)); X=[[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]; Z=[[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]; return mm(Z,mm(yaw(ry),X))
def tint(h,f,warm=0.):
    """a colour a bit lighter or darker (f 1.0 = the same), warm moves it to yellow"""
    r,g,b=[int(h[i:i+2],16) for i in(1,3,5)]; q=[r*(f+warm),g*(f+warm*.6),b*(f-warm)]; return '#%02x%02x%02x'%tuple(int(max(0,min(255,round(v)))) for v in q)
AX={'x':I3,'y':[[0,-1,0],[1,0,0],[0,0,1]],'z':[[0,0,-1],[0,1,0],[1,0,0]]}
S=[[-1,0,0],[0,1,0],[0,0,1]]

KEEP={'use','ua','light','seat','tag','text','door','hinge','slide','weld'}
class Kit:
    def __init__(s): s.parts=[]; s.rooms=[]; s.M=I3; s.t=[0,0,0]; s.path=[]; s.ndoor=0; s.used={}; s.ceil=13; s.opens=[]; s.bank='Main'; s.start=(0,-60); s.warn=[]; s.trim='trim'; s.fine=True; s.lite=0; s.cornice=True; s.course=True; s.windows=[]
    @contextmanager
    def at(s,x=0,y=0,z=0,face='F',mirror=False,turn=None):
        o=(s.M,s.t); s.t=[a+b for a,b in zip(s.t,mv(s.M,[x,y,z]))]
        s.M=mm(s.M,yaw(FACE[face] if turn is None else turn))
        if mirror: s.M=mm(s.M,S)
        yield; s.M,s.t=o
    @contextmanager
    def group(s,n):
        k='/'.join(s.path+[n]); i=s.used[k]=s.used.get(k,0)+1
        s.path.append(n if i==1 else f'{n}#{i}'); yield; s.path.pop()
    def _det(s): return s.M[0][0]*s.M[2][2]-s.M[0][2]*s.M[2][0]
    def add(s,c,size,st,shape='Block',R=I3,name='Part',**k):
        size=[max(d,.05) for d in size]; assert all(d>0 for d in size),(name,size,s.path); assert st in STY,st
        w=[a+b for a,b in zip(s.t,mv(s.M,c))]; r=mm(s.M,R)
        if s._det()<0:
            r=mm(r,S)
            for q in('hinge','slide'):
                if q in k: k[q]=-k[q]
        tiny=s.lite and k.get('nc') and max(size)<s.lite and not KEEP.intersection(k)            # rooms that come back many times leave the tiniest things out
        p=dict(c=[round(v,4) for v in w],s=[round(v,4) for v in size],R=[[round(v,6)+0.0 for v in q] for q in r],st=st,sh=shape,n=name,path='/'.join(s.path)); p.update(k)
        if not tiny: s.parts.append(p)
        return p
    def box(s,x0,x1,y0,y1,z0,z1,st,name='Part',**k):
        x0,x1=sorted((x0,x1)); z0,z1=sorted((z0,z1)); y0,y1=sorted((y0,y1))
        return s.add([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],[x1-x0,y1-y0,z1-z0],st,name=name,**k)
    def cyl(s,x,y,z,d,l,st,axis='y',name='Part',**k): return s.add([x,y,z],[l,d,d],st,'Cylinder',AX[axis],name,**k)
    def ball(s,x,y,z,d,st,name='Part',**k): return s.add([x,y,z],[d,d,d],st,'Ball',I3,name,**k)
    # ---- free directions
    def oval(s,x,y,z,w,h,d,st,name='Part',R=I3,**k):
        """egg shape: a round part that can be wider than it is tall (a block with a round mesh). It is only for looks, so it never blocks the way"""
        k.setdefault('nc',1); return s.add([x,y,z],[w,h,d],st,'Oval',R,name,**k)
    def rod(s,p,q,d,st,name='Part',**k):
        """round bar from point p to point q"""
        v=[b-a for a,b in zip(p,q)]; L=math.sqrt(sum(a*a for a in v)); X=[a/L for a in v]; h=[0,1,0] if abs(X[1])<.95 else [0,0,1]; Z=unit(cross(X,h)); Y=cross(Z,X)
        return s.add([(a+b)/2 for a,b in zip(p,q)],[L,d,d],st,'Cylinder',cols(X,Y,Z),name,**k)
    def beam(s,p,q,w,h,st,name='Part',up=(0,1,0),**k):
        """square bar from p to q, w wide and h high"""
        v=[b-a for a,b in zip(p,q)]; L=math.sqrt(sum(a*a for a in v)); Z=[a/L for a in v]; X=unit(cross(list(up),Z)); Y=cross(Z,X)
        return s.add([(a+b)/2 for a,b in zip(p,q)],[w,h,L],st,'Block',cols(X,Y,Z),name,**k)
    def tri(s,a,b,c,st,t=.06,name='Panel',side=0,**k):
        """flat triangle in any direction, made of one or two thin wedges. side: 1 or -1 moves the thickness to one side of the plane"""
        k.setdefault('nc',1); P=[list(map(float,q)) for q in(a,b,c)]; n=unit(cross(sub(P[1],P[0]),sub(P[2],P[0])))
        for i in range(3):                                               # a right angle: one wedge is enough
            A,B,C=P[i],P[(i+1)%3],P[(i+2)%3]; u=sub(B,A); v=sub(C,A); lu,lv=math.sqrt(dist2(A,B)),math.sqrt(dist2(A,C))
            if lu>.02 and lv>.02 and abs(sum(p*q for p,q in zip(u,v)))<.012*lu*lv:
                Y=[p/lu for p in u]; Z=[-p/lv for p in v]; X=unit(cross(Y,Z)); Y=cross(Z,X); return [s.add([(p+q)/2-side*t/2*o for p,q,o in zip(B,C,n)],[t,lu,lv],st,'Wedge',cols(X,Y,Z),name,**k)]
        i=max(range(3),key=lambda i:dist2(P[(i+1)%3],P[(i+2)%3])); A,B,C=P[i],P[(i+1)%3],P[(i+2)%3]; e=sub(C,B); f=sum(u*v for u,v in zip(sub(A,B),e))/sum(u*u for u in e); F=[u+f*v for u,v in zip(B,e)]; H=sub(A,F); h=math.sqrt(sum(u*u for u in H)); out=[]
        if h<.02: return out
        Y=[u/h for u in H]
        for Q in(B,C):
            w=math.sqrt(dist2(F,Q))
            if w<.02: continue
            Z=[u/w for u in sub(F,Q)]; X=cross(Y,Z); m=[(u+v)/2-side*t/2*o for u,v,o in zip(A,Q,n)]; out.append(s.add(m,[t,h,w],st,'Wedge',cols(X,Y,Z),name,**k))
        return out
    def quad(s,a,b,c,d,st,t=.06,name='Panel',side=0,**k):
        """four corners in a row around the edge. A true rectangle becomes one part, anything else two triangles"""
        P=[list(map(float,q)) for q in(a,b,c,d)]; u=sub(P[1],P[0]); v=sub(P[3],P[0]); w=sub(P[2],P[1]); lu,lv=[math.sqrt(sum(i*i for i in q)) for q in(u,v)]
        if lu>1e-6 and lv>1e-6 and max(abs(i-j) for i,j in zip(v,w))<.004*max(lu,lv) and abs(sum(i*j for i,j in zip(u,v)))<.004*lu*lv:
            X=[i/lu for i in u]; Z=[i/lv for i in v]; n=cross(X,Z); k.setdefault('nc',1); Y=cross(Z,X); return [s.add([sum(p[i] for p in P)/4-side*t/2*n[i] for i in range(3)],[lu,t,lv],st,'Block',cols(X,Y,Z),name,**k)]
        return s.tri(P[0],P[1],P[2],st,t,name,side,**k)+s.tri(P[0],P[2],P[3],st,t,name,side,**k)
    def shape(s,O,U,V,lo,hi,t,st,name='Panel',side=0,**k):
        """a flat panel of any outline, for car sides, windows, fins. O a corner in space, U along, V up (both length 1).
        lo and hi are the lower and the upper line as [(u,v),...]; it is cut into upright strips: blocks with wedges on the slanted ends"""
        k.setdefault('nc',1); n=unit(cross(U,V)); out=[]; at_=lambda u,v:[o+u*p+v*q for o,p,q in zip(O,U,V)]
        def on(L,u,first):
            for (a,p),(b_,q) in zip(L,L[1:]):
                if a-1e-6<=u<=b_+1e-6 and b_-a>1e-6 and not(first and abs(u-b_)<1e-6) and not(not first and abs(u-a)<1e-6): return p+(q-p)*(u-a)/(b_-a)
            return min(L,key=lambda w:abs(w[0]-u))[1]
        def three(p,q,r): out.extend(s.tri(at_(*p),at_(*q),at_(*r),st,t,name,-side,**k))
        us=[]
        for u in sorted(u for u,_ in list(lo)+list(hi)):
            if not us or u-us[-1]>.004: us.append(u)
        a0=max(lo[0][0],hi[0][0]); a1=min(lo[-1][0],hi[-1][0]); us=[u for u in us if a0-.004<=u<=a1+.004]
        for u0,u1 in zip(us,us[1:]):
            l0,h0=on(lo,u0,True),on(hi,u0,True); l1,h1=on(lo,u1,False),on(hi,u1,False); p,q=max(l0,l1),min(h0,h1)
            if p<q-.004 or (p<=q+.004 and (h0-l0<.01 or h1-l1<.01)):
                if q-p>.015: out.append(s.add([w+side*t/2*o for w,o in zip(at_((u0+u1)/2,(p+q)/2),n)],[u1-u0,q-p,t],st,'Block',cols(U,V,n),name,**k))
                if abs(l0-l1)>.015: three(*(((u0,l0),(u1,l1),(u0,l1)) if l0<l1 else ((u1,l1),(u1,l0),(u0,l0))))
                if abs(h0-h1)>.015: three(*(((u0,h0),(u1,h0),(u1,h1)) if h0<h1 else ((u0,h1),(u1,h1),(u0,h0))))
            else:
                if h1-l1>.01: three((u0,l0),(u1,l1),(u1,h1))
                if h0-l0>.01: three((u0,l0),(u1,h1),(u0,h0))
        return out
    def deck(s,z0,y0,w0,z1,y1,w1,st,t=.12,name='Deck',x=0,**k):
        """a flat sloping cover over the whole width, wider at one end: bonnet, screen, roof. w0 and w1 are half widths"""
        L=math.hypot(z1-z0,y1-y0); V=[0,(y1-y0)/L,(z1-z0)/L]; W=max(w0,w1); lo=[(-W,0),(W,0)]
        if abs(w0-w1)<.01: hi=[(-W,L),(W,L)]
        elif w0>w1: hi=[(-w0,0),(-w1,L),(w1,L),(w0,0)]
        else: lo=[(-w1,L),(-w0,0),(w0,0),(w1,L)]; hi=[(-w1,L),(w1,L)]
        return s.shape([x,y0,z0],[1,0,0],V,lo,hi,t,st,name,1 if z1>z0 else -1,**k)
    def skin(s,A,B,st,t=.1,name='Panel',side=0,**k):
        """a skin between two lines with the same number of points"""
        for (a,b_),(c,d) in zip(zip(A,A[1:]),zip(B,B[1:])):
            if dist2(a,b_)<1e-5: s.tri(a,d,c,st,t,name,side,**k)
            elif dist2(c,d)<1e-5: s.tri(a,b_,d,st,t,name,side,**k)
            elif dist2(a,c)<1e-5: s.tri(a,b_,d,st,t,name,side,**k)
            elif dist2(b_,d)<1e-5: s.tri(a,b_,c,st,t,name,side,**k)
            else: s.quad(a,b_,d,c,st,t,name,side,**k)
    def seat(s,x0,x1,y0,y1,z0,z1,st,name='Seat',**k): return s.box(x0,x1,y0,y1,z0,z1,st,name,seat=1,**k)
    def sign(s,x,y,z,w,h,text,st='black',color='#f4e3c0',name='Sign',d=.15): return s.box(x-w/2,x+w/2,y-h/2,y+h/2,z-d,z,st,name,text=text,tc=color,nc=1)
    # ---- rooms, walls, doors
    def cut(s,r,holes):
        a0,a1,b0,b1=r; A=sorted({a0,a1,*[min(max(h[i],a0),a1) for h in holes for i in(0,1)]}); out=[]
        for p,q in zip(A,A[1:]):
            if q-p<1e-6: continue
            m=(p+q)/2; cur=b0
            for h in sorted((h for h in holes if h[0]<m<h[1]),key=lambda h:h[2]):
                if h[2]>cur+1e-6: out.append([p,q,cur,min(h[2],b1)])
                cur=max(cur,h[3])
            if cur<b1-1e-6: out.append([p,q,cur,b1])
        i=0
        while i<len(out):                                      # merge neighbours
            for j in range(len(out)):
                a,b=out[i],out[j]
                if i!=j and abs(a[1]-b[0])<1e-6 and a[2]==b[2] and a[3]==b[3]: a[1]=b[1]; out.pop(j); i=-1; break
            i+=1
        return out
    def room(s,name,x0,x1,z0,z1,st,rec=True,holes=()):
        for r in s.cut([x0,x1,z0,z1],list(holes)): s.box(r[0],r[1],-.1,0,r[2],r[3],st,name+' floor')
        if rec:
            a=[u+v for u,v in zip(s.t,mv(s.M,[x0,0,z0]))]; b=[u+v for u,v in zip(s.t,mv(s.M,[x1,0,z1]))]
            s.rooms.append(dict(n='/'.join(s.path+[name]),x=sorted((a[0],b[0])),z=sorted((a[2],b[2])),y=a[1],area=abs((x1-x0)*(z1-z0))))
    def wall(s,ax,p,a0,a1,ops=(),t=.6,st='wall',y0=0,y1=None,name='Wall'):
        """ops: (centre,width,height[,kind[,opts]]) ; kind: arch | door | glass"""
        y1=s.ceil if y1 is None else y1
        hs=[(o[0]-o[1]/2,o[0]+o[1]/2,-1,o[2]) for o in ops]
        for o in ops: s.open(ax,p,o[0],o[1],t,o[2])
        for r in s.cut([a0,a1,y0,y1],hs):
            if ax=='x': s.box(r[0],r[1],r[2],r[3],p-t/2,p+t/2,st,name)
            else: s.box(p-t/2,p+t/2,r[2],r[3],r[0],r[1],st,name)
            if name=='Wall' and y1-y0>6 and r[1]-r[0]>.3:
                if r[2]<y0+.01: s.strip(ax,p-t/2-.07,p+t/2+.07,r[0]+.02,r[1]-.02,y0-.03,y0+.5,'Skirting')
                if s.cornice and r[3]>y1-.01 and r[3]-r[2]>.8: s.strip(ax,p-t/2-.13,p+t/2+.13,r[0]+.02,r[1]-.02,y1-.34,y1+.02,'Cornice')
        for o in ops:
            k=o[3] if len(o)>3 else 'arch'
            if name=='Wall' and o[2]<y1-.5: s.casing(ax,p,o[0],o[1],o[2],p-t/2-.1,p+t/2+.1)
            if k!='arch': s.door(ax,p,o[0],o[1],o[2],k,**(o[4] if len(o)>4 else {}))
    def strip(s,ax,lo,hi,a0,a1,y0,y1,name,st=None,**k):
        """a long thin piece along a wall that nobody can bump into: skirting, cornice, plinth"""
        if not s.fine: return
        st=st or s.trim; q=(a0,a1,y0,y1,lo,hi) if ax=='x' else (lo,hi,y0,y1,a0,a1); return s.box(*q,st,name,nc=1,noq=1,**k)
    def casing(s,ax,p,c,w,h,lo,hi,st=None,name='Casing',wide=.4,sill=True):
        """the frame around a doorway, on both sides of the wall, and the strip on the floor"""
        if not s.fine: return
        for q in(-1,1): s.strip(ax,lo,hi,c+q*(w/2-.03),c+q*(w/2+wide),-.04,h+.01,name,st)
        s.strip(ax,lo-.03,hi+.03,c-w/2-wide-.05,c+w/2+wide+.05,h-.03,h+wide,name,st)
        if sill and w<9: s.strip(ax,lo+.06,hi-.06,c-w/2+.03,c+w/2-.03,0,.035,'Threshold','brass')
    def door(s,ax,p,c,w,h,kind='door',st='walnut',hinge=-1,swing=1,frame='black'):
        s.ndoor+=1; g=.08; n=f'Door{s.ndoor:03d}'; W=dict(weld=1,nc=1); H=n+'_Handle'
        with s.group(n):
            with (s.at(c,0,p) if ax=='x' else s.at(p,0,c,'L')):
                if kind=='slide':
                    s.box(-w/2+g,w/2-g,.05,h-g,-.12,.12,'glass',n+'_Leaf',door='slide',slide=swing*w*.92,root=1,nc=0); a,b_=-w/2+g,w/2-g
                    for x0,x1,y0,y1 in((a-.01,b_+.01,h-g-.22,h-g+.01),(a-.01,b_+.01,.04,.42),(a-.01,a+.2,.42,h-g-.22),(b_-.2,b_+.01,.42,h-g-.22)): s.box(x0,x1,y0,y1,-.16,.16,frame,'DoorRail',**W)
                    s.box(w/2-.52,w/2-.38,2.6,5,-.3,.3,'steel',H,**W); return
                s.box(-w/2+g,w/2-g,.05,h-g,-.14,.14,'glass' if kind=='glass' else st,n+'_Leaf',door='hinge',hinge=hinge*(w/2-g),swing=swing,root=1); x=-hinge*(w/2-.55); a,b_=-w/2+g,w/2-g
                if kind=='glass':
                    for x0,x1,y0,y1 in((a-.01,b_+.01,h-g-.32,h-g+.01),(a-.01,b_+.01,.04,.75),(a-.01,a+.26,.75,h-g-.32),(b_-.26,b_+.01,.75,h-g-.32)): s.box(x0,x1,y0,y1,-.18,.18,frame,'DoorRail',**W)
                    x=-hinge*(w/2-.62)
                    for z in(-.42,.42): s.cyl(x,4.0,z,.13,2.2,'steel',name=H,**W)
                    for y in(3.2,4.8): s.cyl(x,y,0,.1,.84,'steel','z',name=H,**W)
                    return
                if STY[st]['mat']=='Metal': s.box(a+.12,b_-.12,.2,1.15,-.17,.17,'zinc','KickPlate',**W); s.box(a+.7,b_-.7,h*.62,h*.62+1.3,-.17,.17,'glass','DoorPane',**W) if w<5 else None
                else:
                    m=.52; hx=tint(STY[st]['hex'],.86)
                    for y0,y1 in((.75,h*.37),(h*.37+.55,h-g-.62)): s.box(a+m,b_-m,y0,y1,-.17,.17,st,'DoorPanel',hx=hx,**W); s.lite or s.box(a+m+.24,b_-m-.24,y0+.24,y1-.24,-.205,.205,st,'DoorPanel',**W)
                s.cyl(x,3.32,0,.42,.40,'brass','z',name=H,**W); s.cyl(x,3.32,0,.13,.78,'brass','z',name=H,**W)
                for z in(-.36,.36): s.box(x-.09,x+hinge*.72,3.26,3.39,z-.055,z+.055,'brass',H,**W)
    def downlight(s,x,z,y=None,r=20,b=.8,lit=True):
        y=s.ceil if y is None else y
        k=dict(light=[r,b]) if lit else {}
        s.cyl(x,y-.06,z,1.15,.12,'neon_white',name='Downlight',nc=1,**k); s.cyl(x,y-.045,z,1.55,.09,'trim',name='LightRing',nc=1,noq=1) if s.fine else None
    def pt(s,x,y,z): return [a+b for a,b in zip(s.t,mv(s.M,[x,y,z]))]
    def open(s,ax,p,c,w,t=.6,h=9):
        a=s.pt(c,0,p) if ax=='x' else s.pt(p,0,c); d=mv(s.M,[1,0,0] if ax=='x' else [0,0,1]); s.opens.append(dict(c=a,along=d,w=w,t=t,h=h))
    def wedge(s,x0,x1,y0,y1,z0,z1,st,up='B',name='Part',inv=False,**k):
        """slope that climbs towards up (B +Z, F -Z, R +X, L -X). inv: hangs from the top instead"""
        q={'B':0,'F':180,'R':90,'L':-90}[up]; sz=[abs(x1-x0),abs(y1-y0),abs(z1-z0)]
        if up in 'RL': sz=[sz[2],sz[1],sz[0]]
        R=yaw(q)
        if inv: R=mm(R,[[-1,0,0],[0,-1,0],[0,0,1]])
        return s.add([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],sz,st,'Wedge',R,name,**k)
    def truss(s,x,z,y0,y1,st='steel',**k):
        """a real climbable ladder, 2x2 studs"""
        return s.add([x,(y0+y1)/2,z],[2,y1-y0,2],st,'Truss',I3,'Ladder',**k)
    def slope(s,x0,x1,za,ya,zb,yb,t,st,name='Part',**k):
        """flat slab whose middle runs from (za,ya) to (zb,yb)"""
        dz,dy=zb-za,yb-ya; L=math.hypot(dz,dy); c,q=dz/L,-dy/L
        return s.add([(x0+x1)/2,(ya+yb)/2,(za+zb)/2],[abs(x1-x0),t,L],st,'Block',[[1,0,0],[0,c,-q],[0,q,c]],name,**k)
    def gable(s,x0,x1,z0,z1,y,h,st='roof_tile',wall='plaster_white',over=1.6,t=.7,ends=None):
        """pitched roof, ridge along X"""
        m=(z0+z1)/2; g=h/(m-z0); en=over if ends is None else ends
        with s.group('Roof'):
            for q in(-1,1):
                e=m+q*(m-z0+over); s.slope(x0-en,x1+en,e,y-over*g+t*.55,m,y+h+t*.55,t,st,'RoofSlope')
                for a in(x0,x1): s.wedge(a-.3,a+.3,y,y+h,m if q>0 else z0,z1 if q>0 else m,wall,'B' if q<0 else 'F','Gable')
            s.cyl(m*0+(x0+x1)/2,y+h+t*.86,m,min(1.,2*t),x1-x0+2*en+.1,st,'x','Ridge')
            if s.fine and t>=.5:                                                                  # a small roof (a hut, a kennel) has no gutters
                L=math.hypot(m-z0+over,h+over*g); c=(m-z0+over)/L
                for q in(-1,1):
                    e=m+q*(m-z0+over); ye=y-over*g+t*.55; s.box(x0-en,x1+en,ye-t*.62,ye+t*.30,e+q*.02,e+q*.16,'trim','Fascia',nc=1); s.cyl((x0+x1)/2,ye-.02,e+q*.38,.5,x1-x0+2*en,'zinc','x','Gutter',nc=1)
                    for a in(x0-en,x1+en): s.slope(a-.09,a+.09,e,ye-t*.30,m,y+h+t*.25,t*.92,'trim','BargeBoard',nc=1)
                    for a,k in((x0+.5,1),(x1-.5,-1)):
                        if (q<0)==(k>0): u=m+q*(m-z0+.62); s.rod((a,ye-.1,e+q*.38),(a,ye-1.5,u),.3,'zinc','DownPipe',nc=1); s.cyl(a,(ye-1.5)/2,u,.3,ye-1.5,'zinc',name='DownPipe',nc=1); [s.box(a-.24,a+.24,v,v+.12,u-q*.32,u+q*.18,'zinc_dark','PipeClip',nc=1) for v in(2,ye*.6)]
    def win(s,ax,p,c,w,y0,y1,out=-1,div=2,fr='white',gl='glass_ext',t=.9,sill=True,head=None):
        """head: 'stone' a lintel above it, 'round' a painted frame all around it, None: nothing on the outside"""
        with (s.at(c,0,p) if ax=='x' else s.at(p,0,c,'L')):
            s.windows.append(dict(M=s.M,t=list(s.t),w=w,y0=y0,y1=y1,o=out,f=t/2,n0=len(s.parts),path=list(s.path)))
            o=out; f=t/2; h=y1-y0; bar=.72 if h>4.6 else 0; yb=y0+h*bar
            s.box(-w/2+.2,w/2-.2,y0+.2,y1-.2,-.06,.06,gl,'Window')
            s.box(-w/2,w/2,y0,y0+.25,-.28,.28,fr,'Frame'); s.box(-w/2,w/2,y1-.25,y1,-.28,.28,fr,'Frame')
            for q in(-1,1): s.box(q*(w/2-.25),q*w/2,y0+.25,y1-.25,-.28,.28,fr,'Frame')
            for i in range(1,div): x=-w/2+w*i/div; s.box(x-.09,x+.09,y0+.25,y1-.25,-.18,.18,fr,'Mullion')
            if not s.fine:
                if sill: s.box(-w/2-.3,w/2+.3,y0-.3,y0,o*.1,o*(f+.4),fr,'Sill')
                return
            if bar: s.box(-w/2+.25,w/2-.25,yb-.08,yb+.08,-.17,.17,fr,'Transom',nc=1)
            x=(-w/2+w*(div//2)/div) if div>1 else w/2-.13; s.box(x-.06,x+.06,y0+h*.36,y0+h*.36+.55,-o*.18,-o*.40,'steel','WindowHandle',nc=1,noq=1)
            s.box(-w/2-.22,w/2+.22,y0-.14,y0+.03,-o*.2,-o*(f+.225),s.trim,'WindowBoard',nc=1,noq=1)
            if sill: s.box(-w/2-.3,w/2+.3,y0-.3,y0,o*.1,o*(f+.4),fr if head!='stone' else 'stone','Sill',nc=1)
            if head=='stone': s.box(-w/2-.42,w/2+.42,y1-.02,y1+.78,o*.12,o*(f+.1),'stone','Lintel',nc=1); s.box(-.32,.32,y1-.03,y1+.96,o*.12,o*(f+.17),'stone','KeyStone',nc=1)
            if head=='round':
                for q in(-1,1): s.box(q*(w/2-.02),q*(w/2+.36),y0,y1,o*.12,o*(f+.09),fr,'WindowTrim',nc=1)
                s.box(-w/2-.36,w/2+.36,y1-.02,y1+.42,o*.12,o*(f+.1),fr,'WindowTrim',nc=1); s.box(-w/2-.5,w/2+.5,y1+.42,y1+.56,o*.12,o*(f+.26),fr,'WindowTrim',nc=1)
    def ext(s,ax,p,a0,a1,ops=(),out=-1,y0=0,y1=None,sto='brick',sti='wall',fr='white',t=.9,ti=.3,head=None,base=None):
        """outside wall with two skins. ops: (centre,width,top,kind,opts); win opts: sill, div, gl"""
        y1=s.ceil if y1 is None else y1; hs=[]
        for o in ops:
            k=o[3] if len(o)>3 else 'arch'; q=dict(o[4]) if len(o)>4 else {}
            hs.append((o[0]-o[1]/2,o[0]+o[1]/2,q.get('sill',2.6) if k=='win' else -1,o[2]))
            if k!='win': s.open(ax,p,o[0],o[1],t,o[2])
        for lo,hi,st in((p+out*t/2,p+out*(ti-t/2),sto),(p+out*(ti-t/2),p-out*t/2,sti)):
            for r in s.cut([a0,a1,y0,y1],hs):
                if ax=='x': s.box(r[0],r[1],r[2],r[3],lo,hi,st,'OuterWall')
                else: s.box(lo,hi,r[2],r[3],r[0],r[1],st,'OuterWall')
        m=STY[sto]['mat']; head=head or ('stone' if m=='Brick' else 'round' if m=='Plaster' and fr!='black' else None); gy=s.pt(0,y0,0)[1]; f0,f1=p+out*t/2,p-out*t/2
        if s.fine and y1-y0>6:
            for r in s.cut([a0,a1,y0,y1],hs):
                if r[2]<y0+.01 and r[1]-r[0]>.3:
                    s.strip(ax,min(f1+out*.03,f1-out*.07),max(f1+out*.03,f1-out*.07),r[0]+.02,r[1]-.02,y0-.03,y0+.5,'Skirting')
                    if gy<1.6: s.strip(ax,min(f0,f0+out*.13),max(f0,f0+out*.13),r[0]-(.13 if r[0]<a0+.01 else 0),r[1]+(.13 if r[1]>a1-.01 else 0),y0-.1,y0+1.15,'Plinth',base or ('stone' if m=='Brick' else 'concrete'))
                    elif s.course: s.strip(ax,min(f0,f0+out*.09),max(f0,f0+out*.09),r[0]-(.09 if r[0]<a0+.01 else 0),r[1]+(.09 if r[1]>a1-.01 else 0),y0-.55,y0-.1,'StringCourse','stone' if m=='Brick' else fr if fr!='black' else 'concrete')
                if s.cornice and r[3]>y1-.01 and r[3]-r[2]>.8 and r[1]-r[0]>.3: s.strip(ax,min(f1+out*.03,f1-out*.13),max(f1+out*.03,f1-out*.13),r[0]+.02,r[1]-.02,y1-.34,y1+.02,'Cornice')
        for o in ops:
            k=o[3] if len(o)>3 else 'arch'; q=dict(o[4]) if len(o)>4 else {}
            if k!='win' and k!='arch' or k=='arch' and o[1]<14: s.casing(ax,p,o[0],o[1],o[2],p-t/2-(.12 if out<0 else .1),p+t/2+(.12 if out>0 else .1),fr,'DoorFrame')
            if k=='win': s.win(ax,p,o[0],o[1],q.pop('sill',2.6),o[2],out,q.get('div',max(1,round(o[1]/3))),q.get('fr',fr),q.get('gl','glass_ext'),t,head=q.get('head',head)); s.windows[-1].update(n1=len(s.parts),sti=sti)
            elif k!='arch':
                s.door(ax,p,o[0],o[1],o[2],k,**q)
    def shell(s,x0,x1,z0,z1,F=(),B=(),L=(),R=(),t=.9,**k):
        """four outside walls, centre lines given; front and back cover the corners"""
        h=t/2; s.ext('x',z0,x0-h,x1+h,F,-1,t=t,**k); s.ext('x',z1,x0-h,x1+h,B,1,t=t,**k); s.ext('z',x0,z0+h,z1-h,L,-1,t=t,**k); s.ext('z',x1,z0+h,z1-h,R,1,t=t,**k)
    def slab(s,x0,x1,z0,z1,holes=(),top=0,t=.9,st='ceiling',name='Slab'):
        for r in s.cut([x0,x1,z0,z1],list(holes)): s.box(r[0],r[1],top-.1-t,top-.1,r[2],r[3],st,name)
    def rail(s,ax,p,a0,a1,h=3.4,y=0,gl='glass_rail',top='bronze'):
        for lo,hi,u,v,st,n in((y-.1,y+h,.1,0,gl,'Rail'),(y+h,y+h+.2,.2,.05,top,'Handrail')):
            if ax=='x': s.box(a0-v,a1+v,lo,hi,p-u,p+u,st,n)
            else: s.box(p-u,p+u,lo,hi,a0-v,a1+v,st,n)
        if s.fine and a1-a0>1.5:
            s.strip(ax,p-.17,p+.17,a0-.02,a1+.02,y-.02,y+.24,'RailShoe',top); n=max(1,round((a1-a0)/5))
            for i in range(n+1): a=a0+.12+(a1-a0-.24)*i/n; s.strip(ax,p-.15,p+.15,a-.07,a+.07,y+.2,y+h,'RailPost',top)
    def stairs(s,w,n,run=1.4,rise=1,st='oak',rails='LR',gl='glass_rail',top='brass',under=None,low=0,high=0):
        """climbs towards +Z from z=0, x from 0 to w. low, high: so many steps at the bottom and at the top have no railing, so you can step on and off at the side"""
        with s.group('Stairs'):
            for i in range(n):
                s.box(0,w,max(0,rise*i-.1) if i else 0,rise*(i+1)-(.1 if i==n-1 else 0),run*i,run*(i+1)+(.15 if i<n-1 else 0),st,'Step')
                if s.fine: e=rise*(i+1)-(.1 if i==n-1 else 0); s.box(.02,w-.02,e-.13,e-.004,run*i-.11,run*i+.04,st,'Nosing',nc=1,noq=1,hx=tint(STY[st]['hex'],.80))
            for q in rails:
                x=-.1 if q=='L' else w+.1; n_=n-low-high; m=max(2,round(n_/3)); u=n_/m
                for i in range(m): s.box(x-.08,x+.08,rise*(low+u*i),rise*(low+u*(i+1))+3.4,run*(low+u*i),run*(low+u*(i+1)),gl,'Rail',**(dict(tr=1,noq=1) if s.fine else {}))
                if s.fine:                                          # what you see: a sloping glass panel between two posts, with a round handrail
                    L,H=run*n_,rise*n_; Z_,Y_=run*low,rise*low; a=(x,Y_+rise+.15,Z_+.1); c=(x,Y_+H+rise-.05,Z_+L-.1)
                    s.quad(a,c,(x,c[1]+3.05,c[2]),(x,a[1]+3.05,a[2]),gl,.12,'StairGlass'); s.rod((x,Y_+rise+3.36,Z_-.15),(x,Y_+H+rise+3.16,Z_+L+.1),.26,top,'StairRail',nc=1); s.beam((x,Y_+rise+.02,Z_+.05),(x,Y_+H+rise-.18,Z_+L-.05),.24,.2,top,'StairShoe',nc=1)
                    for k in range(3): z=.12+(L-.24)*k/2; y=Y_+rise+(H-.2)*z/L; s.box(x-.11,x+.11,y-.9,y+3.3,Z_+z-.09,Z_+z+.09,top,'StairPost',nc=1)
    def spot(s,x0,x1,y0,y1,z0,z1,name,**k): return s.box(x0,x1,y0,y1,z0,z1,'white',name,tr=1,nc=1,noq=1,**k)
    def water(s,x0,x1,y0,y1,z0,z1):
        """swimming water, filled with real Roblox water when the game starts. Edges must be multiples of 4."""
        return s.box(x0,x1,y0,y1,z0,z1,'water_deep','PoolWater',nc=1,noq=1,use='water')
    def finish(s):
        """give every room a light switch by its door"""
        G={}
        def cells(lo,hi): return [(i,j,k) for i in range(int(lo[0]//6),int(hi[0]//6)+1) for j in range(int(lo[1]//6),int(hi[1]//6)+1) for k in range(int(lo[2]//6),int(hi[2]//6)+1)]
        BB=[]
        for n,p in enumerate(s.parts):
            e=[sum(abs(p['R'][i][j])*p['s'][j]/2 for j in range(3)) for i in range(3)]; lo=[p['c'][i]-e[i] for i in range(3)]; hi=[p['c'][i]+e[i] for i in range(3)]; BB.append((lo,hi))
            if p.get('tr')==1: continue
            for c in cells(lo,hi): G.setdefault(c,[]).append(n)
        def hits(lo,hi): 
            out=set()
            for c in cells(lo,hi):
                for n in G.get(c,()):
                    if n not in out and all(BB[n][0][i]<hi[i]-1e-3 and BB[n][1][i]>lo[i]+1e-3 for i in range(3)): out.add(n)
            return out
        made=none=0
        for q,r in enumerate(s.rooms):
            L=[p for p in s.parts if 'light' in p and p['n'] in('Downlight','PendantLamp') and r['x'][0]<=p['c'][0]<=r['x'][1] and r['z'][0]<=p['c'][2]<=r['z'][1] and 3<p['c'][1]-r['y']<30 and 'room' not in p]
            if not L: continue
            for p in L: p['room']=q+1
            ok=False
            for o in s.opens:
                if ok: break
                a=o['along']; along=0 if abs(a[0])>.5 else 2; nr=2-along; c=o['c']
                if abs(c[1]-r['y'])>.5: continue
                R_=(r['x'],r['z']) if along==0 else (r['z'],r['x'])
                if not(R_[0][0]<c[along]<R_[0][1]): continue
                for side,edge in((1,R_[1][0]),(-1,R_[1][1])):
                    if abs(edge-c[nr])>.9 or ok: continue
                    for sg in(1,-1):
                        for off in(.8,1.4,2.2):
                            u=c[along]+sg*(o['w']/2+off); f=c[nr]+side*o['t']/2
                            if not(R_[0][0]+.6<u<R_[0][1]-.6): continue
                            lo=[0,0,0];hi=[0,0,0]; lo[1]=r['y']+3.9;hi[1]=r['y']+4.7; lo[along]=u-.3;hi[along]=u+.3; lo[nr]=min(f+side*.02,f+side*.7);hi[nr]=max(f+side*.02,f+side*.7)
                            if hits(lo,hi): continue
                            lo[nr]=min(f-side*.05,f-side*.2);hi[nr]=max(f-side*.05,f-side*.2)
                            if not any(s.parts[n]['n'] in('Wall','OuterWall') and BB[n][0][along]<u-.3 and BB[n][1][along]>u+.3 for n in hits(lo,hi)): continue
                            cc=[0,r['y']+4.3,0]; cc[along]=u; cc[nr]=f+side*.05; sz=[.12,.6,.12]; sz[along]=.42; sz[nr]=.1
                            s.parts.append(dict(c=[round(v,4) for v in cc],s=sz,R=[[1.0,0.0,0.0],[0.0,1.0,0.0],[0.0,0.0,1.0]],st='white',sh='Block',n='LightSwitch',path=r['n'].rsplit('/',1)[0] if '/' in r['n'] else '',nc=1,use='switch',room=q+1)); ok=True; break
                        if ok: break
            if not ok:                                            # open rooms without a door of their own: the free piece of wall that is closest to a door
                best=None; doors=[o['c'] for o in s.opens if abs(o['c'][1]-r['y'])<=.5]
                x0,x1,z0,z1=r['x'][0],r['x'][1],r['z'][0],r['z'][1]
                W=[n for n in hits([x0-.9,r['y']+3.9,z0-.9],[x1+.9,r['y']+4.7,z1+.9]) if s.parts[n]['n'] in('Wall','OuterWall','PartyWall') and s.parts[n]['sh']=='Block' and all(abs(abs(v)-round(abs(v)))<1e-6 for q3 in s.parts[n]['R'] for v in q3)]
                for n in W:
                    lo_,hi_=BB[n]
                    if lo_[1]>r['y']+3.8 or hi_[1]<r['y']+4.8: continue
                    nr=0 if hi_[0]-lo_[0]<hi_[2]-lo_[2] else 2; along=2-nr
                    if hi_[nr]-lo_[nr]>2: continue
                    for side in(1,-1):
                        f=hi_[nr] if side>0 else lo_[nr]
                        u=lo_[along]+.6
                        while u<hi_[along]-.6:
                            pt=[0,0,0]; pt[nr]=f+side*.4; pt[along]=u
                            if x0+.2<pt[0]<x1-.2 and z0+.2<pt[2]<z1-.2:
                                a=[0,r['y']+3.9,0]; c=[0,r['y']+4.7,0]; a[along]=u-.3; c[along]=u+.3; a[nr]=min(f+side*.02,f+side*.7); c[nr]=max(f+side*.02,f+side*.7)
                                a2=[0,r['y']+.5,0]; c2=[0,r['y']+5.2,0]; a2[along]=u-1; c2[along]=u+1; a2[nr]=min(f+side*.75,f+side*2.75); c2[nr]=max(f+side*.75,f+side*2.75)
                                k=min((math.dist((pt[0],pt[2]),(q3[0],q3[2])) for q3 in doors),default=0)
                                if (best is None or k<best[0]-1e-6) and not hits(a,c) and not any(not s.parts[m].get('nc') for m in hits(a2,c2)): best=(k,along,nr,u,f,side)
                            u+=.5
                if best:
                    _,along,nr,u,f,side=best; cc=[0,r['y']+4.3,0]; cc[along]=u; cc[nr]=f+side*.05; sz=[.12,.6,.12]; sz[along]=.42; sz[nr]=.1
                    s.parts.append(dict(c=[round(v,4) for v in cc],s=sz,R=[[1.0,0.0,0.0],[0.0,1.0,0.0],[0.0,0.0,1.0]],st='white',sh='Block',n='LightSwitch',path=r['n'].rsplit('/',1)[0] if '/' in r['n'] else '',nc=1,use='switch',room=q+1)); ok=True
                    s.warn.append(f"  switch for {r['n'].split('/')[-1]} {[round(v,1) for v in cc]}")
            made+=ok; none+=not ok
        s.warn.append(f'light switches {made}, rooms with lights but no free wall by the door {none}')
    def dump(s,f): json.dump(dict(styles=STY,parts=s.parts,rooms=s.rooms,start=s.start),open(f,'w'))
