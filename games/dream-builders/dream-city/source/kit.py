"""Small building kit: axis-aligned parts with a transform stack. Units are studs, Y up, front of the tower is -Z."""
import math, json
from contextlib import contextmanager
STY = {}
def sty(name, hexc, mat, tr=0.0, refl=0.0): STY[name] = dict(hex=hexc, mat=mat, tr=tr, refl=refl)
for a in [
 ('wall','#f1ece3','SmoothPlastic'),('wall_warm','#ddd0bc','SmoothPlastic'),('wall_dark','#57504a','SmoothPlastic'),('wall_sage','#a9b39c','SmoothPlastic'),('wall_navy','#3d4c63','SmoothPlastic'),('wall_clay','#c39a80','SmoothPlastic'),
 ('ceiling','#faf8f4','SmoothPlastic'),('concrete','#b9b4ab','Concrete'),('stone','#e8e2d6','Limestone'),('stone_dark','#6e6862','Slate'),
 ('bronze','#7d5f3e','Metal'),('brass','#b8935a','Metal'),('black','#2b2a2a','Metal'),('steel','#b9bdc0','Metal'),('white','#fafafa','SmoothPlastic'),
 ('glass','#cfe6e6','Glass',.65),('glass_ext','#b5d0da','Glass',.6),('glass_rail','#d5ebee','Glass',.72),('frost','#eef4f4','Glass',.18),('mirror','#dfe9ec','Glass',.0,.45),
 ('oak','#c8a678','WoodPlanks'),('walnut_floor','#7c573c','WoodPlanks'),('ash','#d9c7a8','WoodPlanks'),('walnut','#6d4a33','Wood'),('oakw','#c39f70','Wood'),('charwood','#3f3935','Wood'),
 ('marble','#f3f0ec','Marble'),('marble_dark','#3a3735','Marble'),('marble_green','#3f5a4c','Marble'),('tile','#d9d6d0','SmoothPlastic'),('tile_dark','#77736d','Slate'),('terrazzo','#d8d2c8','Granite'),
 ('carpet_cream','#dcd2c1','Carpet'),('carpet_grey','#9b9894','Carpet'),('carpet_navy','#44536b','Carpet'),('rubber','#3b3d3f','Rubber'),
 ('cream','#ece5d9','Fabric'),('sand','#cfc0a6','Fabric'),('char','#55524f','Fabric'),('sage','#8b9a7c','Fabric'),('navy','#33445e','Fabric'),('cognac','#a9683c','Fabric'),('clay','#b9714f','Fabric'),('blush','#d8b3a2','Fabric'),('linen','#f6f3ee','Fabric'),('mustard','#c99a3f','Fabric'),
 ('leather','#8a5a3c','Leather'),('leather_dark','#3a322e','Leather'),
 ('neon','#ffe3b5','Neon'),('neon_white','#fff6e6','Neon'),('neon_blue','#8fd3ff','Neon'),('screen','#141519','SmoothPlastic',0,.12),
 ('water','#7fd0de','Glass',.45),('water_clear','#cfeef2','Glass',.6),('slat','#8a6446','Wood'),('pool_tile','#8fd0d8','SmoothPlastic'),('leaf','#4f7d45','LeafyGrass'),('leaf2','#6b9455','LeafyGrass'),('trunk','#6b4d36','Wood'),('soil','#4a3a2d','Ground'),
 ('grass','#78a35a','Grass'),('asphalt','#4c4d50','Asphalt'),('paving','#cbc5b9','Pavement'),('line','#f2f0e8','SmoothPlastic'),('book1','#8c3f36','SmoothPlastic'),('book2','#3f5a6e','SmoothPlastic'),('book3','#c7a45b','SmoothPlastic'),('green_felt','#2f7a55','Fabric'),

 ('brick','#a5604a','Brick'),('brick_sand','#cbb08c','Brick'),('brick_white','#e9e4da','Brick'),('brick_grey','#8b8a88','Brick'),('plaster_sand','#e3cfa9','Plaster'),('plaster_white','#f5f1e8','Plaster'),('plaster_pink','#e5b3a6','Plaster'),('plaster_blue','#9fbfd0','Plaster'),('plaster_yellow','#eccd86','Plaster'),('plaster_green','#a9c3a1','Plaster'),('plaster_terra','#cf8a68','Plaster'),('plaster_lilac','#c3b4d3','Plaster'),
 ('roof_tile','#b3573c','ClayRoofTiles'),('roof_dark','#4b4a4f','RoofShingles'),('roof_brown','#77543f','RoofShingles'),('roof_blue','#4d6a80','RoofShingles'),('cobble','#a8a096','Cobblestone'),('sand_floor','#dcc79b','Sand'),('sandstone','#dcc08e','Sandstone'),('ctile','#e8ecec','CeramicTiles'),('ctile_blue','#8fb8c6','CeramicTiles'),('ctile_mint','#b5d3c4','CeramicTiles'),('ctile_check','#c9b7a0','CeramicTiles'),
 ('red','#cf4a3d','SmoothPlastic'),('orange','#ee8a3c','SmoothPlastic'),('yellow','#f4c542','SmoothPlastic'),('green','#5aa469','SmoothPlastic'),('teal','#3a9a98','SmoothPlastic'),('blue','#3f7fc4','SmoothPlastic'),('navyp','#2c3e5c','SmoothPlastic'),('purple','#8465b5','SmoothPlastic'),('pink','#ee9ab4','SmoothPlastic'),('mint','#b8e0cf','SmoothPlastic'),('creamp','#f6ead2','SmoothPlastic'),('brown','#7a5238','SmoothPlastic'),('grey','#8d9196','SmoothPlastic'),('lightgrey','#cfd3d6','SmoothPlastic'),('dark','#2f3237','SmoothPlastic'),('choc','#5a3826','SmoothPlastic'),('bread','#d79a55','SmoothPlastic'),('lime','#9ccc4a','SmoothPlastic'),
 ('blackboard','#2f4a3f','SmoothPlastic'),('whiteboard','#fcfdfd','SmoothPlastic',0,.05),('cork','#c89a62','Cardboard'),('card','#c9a372','Cardboard'),('gymfloor','#d8a566','WoodPlanks'),('court','#c86f4c','Concrete'),('court_blue','#4d86ab','Concrete'),('turf','#5f9c4d','Grass'),('rubber_red','#b8584a','Rubber'),('rubber_blue','#4f86b5','Rubber'),('rubber_green','#6aa564','Rubber'),
 ('neon_red','#ff5a4d','Neon'),('neon_green','#6dff8f','Neon'),('neon_amber','#ffc24d','Neon'),('neon_pink','#ff8fc8','Neon'),('neon_purple','#b48cff','Neon'),
 ('carpet_red','#a6433f','Carpet'),('carpet_teal','#4d8583','Carpet'),('carpet_green','#7c9a76','Carpet'),('petal_pink','#f3b9c9','SmoothPlastic'),('petal_white','#fffaf5','SmoothPlastic'),('petal_red','#d9485a','SmoothPlastic'),('petal_yellow','#ffd75e','SmoothPlastic'),('petal_blue','#7f9fe0','SmoothPlastic'),('leaf3','#86a86a','LeafyGrass'),
 ('paint_red','#b93432','SmoothPlastic',0,.12),('paint_blue','#2f62a8','SmoothPlastic',0,.12),('paint_white','#f1f3f4','SmoothPlastic',0,.12),('paint_black','#25272b','SmoothPlastic',0,.15),('paint_yellow','#f2bd35','SmoothPlastic',0,.1),('paint_green','#4b7f62','SmoothPlastic',0,.12),('paint_silver','#b4babf','SmoothPlastic',0,.18),('tyre','#1f2022','Rubber'),('carglass','#23303a','Glass',.35,.2),('gold','#e0b04a','Metal'),('water_deep','#4aa9c9','Glass',.4),
 ('sea','#2f97b8','SmoothPlastic',0,.08),('sea_floor','#58b3c4','Sand'),('beach_sand','#ecd9ac','Sand'),('deck','#b98d5f','WoodPlanks'),('deck_grey','#a7a196','WoodPlanks'),('ice','#e3f3fa','Ice'),('snow','#f7fbff','Snow'),('rock','#8a8279','Rock'),('straw','#d9b96a','Fabric'),('runway','#5b5d62','Asphalt'),('sky','#8cc7e8','SmoothPlastic'),('coral','#f0806a','SmoothPlastic'),('aqua','#59c3cf','SmoothPlastic'),('rope','#d8c49a','Fabric'),('fur_brown','#a9744a','Fabric'),('fur_grey','#9b9a9c','Fabric'),('fur_white','#f3efe6','Fabric'),('fur_black','#34302e','Fabric'),('fur_gold','#d6a044','Fabric'),('fur_sand','#cfae7d','Fabric'),('fur_pink','#f29aa8','Fabric'),('moon','#b9b7b3','Slate'),('moon_dark','#8f8d8a','Slate'),('neon_teal','#58f0e0','Neon'),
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
AX={'x':I3,'y':[[0,-1,0],[1,0,0],[0,0,1]],'z':[[0,0,-1],[0,1,0],[1,0,0]]}
S=[[-1,0,0],[0,1,0],[0,0,1]]

class Kit:
    def __init__(s): s.parts=[]; s.rooms=[]; s.M=I3; s.t=[0,0,0]; s.path=[]; s.ndoor=0; s.used={}; s.ceil=13; s.opens=[]; s.bank='Main'; s.start=(0,-60); s.warn=[]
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
        p=dict(c=[round(v,4) for v in w],s=[round(v,4) for v in size],R=[[round(v,6)+0.0 for v in q] for q in r],st=st,sh=shape,n=name,path='/'.join(s.path)); p.update(k); s.parts.append(p); return p
    def box(s,x0,x1,y0,y1,z0,z1,st,name='Part',**k):
        x0,x1=sorted((x0,x1)); z0,z1=sorted((z0,z1)); y0,y1=sorted((y0,y1))
        return s.add([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],[x1-x0,y1-y0,z1-z0],st,name=name,**k)
    def cyl(s,x,y,z,d,l,st,axis='y',name='Part',**k): return s.add([x,y,z],[l,d,d],st,'Cylinder',AX[axis],name,**k)
    def ball(s,x,y,z,d,st,name='Part',**k): return s.add([x,y,z],[d,d,d],st,'Ball',I3,name,**k)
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
        for o in ops: s.open(ax,p,o[0],o[1],t)
        for r in s.cut([a0,a1,y0,y1],hs):
            if ax=='x': s.box(r[0],r[1],r[2],r[3],p-t/2,p+t/2,st,name)
            else: s.box(p-t/2,p+t/2,r[2],r[3],r[0],r[1],st,name)
        for o in ops:
            k=o[3] if len(o)>3 else 'arch'
            if k!='arch': s.door(ax,p,o[0],o[1],o[2],k,**(o[4] if len(o)>4 else {}))
    def door(s,ax,p,c,w,h,kind='door',st='walnut',hinge=-1,swing=1):
        s.ndoor+=1; g=.08; n=f'Door{s.ndoor:03d}'
        with s.group(n):
            with (s.at(c,0,p) if ax=='x' else s.at(p,0,c,'L')):
                if kind=='slide':
                    s.box(-w/2+g,w/2-g,.05,h-g,-.12,.12,'glass',n+'_Leaf',door='slide',slide=swing*w*.92,root=1,nc=0); 
                    s.box(w/2-.5,w/2-.35,2.6,5,-.3,.3,'black',n+'_Handle',weld=1,nc=1); return
                s.box(-w/2+g,w/2-g,.05,h-g,-.14,.14,'glass' if kind=='glass' else st,n+'_Leaf',door='hinge',hinge=hinge*(w/2-g),swing=swing,root=1)
                x=-hinge*(w/2-.55); s.box(x-.1,x+.1,3.1,4.3 if kind=='glass' else 3.5,-.42,.42,'brass',n+'_Handle',weld=1,nc=1)
    def downlight(s,x,z,y=None,r=20,b=.8,lit=True):
        y=s.ceil if y is None else y
        k=dict(light=[r,b]) if lit else {}
        s.cyl(x,y-.06,z,1.3,.12,'neon_white',name='Downlight',nc=1,**k)
    def pt(s,x,y,z): return [a+b for a,b in zip(s.t,mv(s.M,[x,y,z]))]
    def open(s,ax,p,c,w,t=.6):
        a=s.pt(c,0,p) if ax=='x' else s.pt(p,0,c); d=mv(s.M,[1,0,0] if ax=='x' else [0,0,1]); s.opens.append(dict(c=a,along=d,w=w,t=t))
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
            s.box(x0-en,x1+en,y+h+t*.75,y+h+t*1.35,m-.45,m+.45,st,'Ridge')
    def win(s,ax,p,c,w,y0,y1,out=-1,div=2,fr='white',gl='glass_ext',t=.9,sill=True):
        with (s.at(c,0,p) if ax=='x' else s.at(p,0,c,'L')):
            s.box(-w/2+.2,w/2-.2,y0+.2,y1-.2,-.06,.06,gl,'Window')
            s.box(-w/2,w/2,y0,y0+.25,-.28,.28,fr,'Frame'); s.box(-w/2,w/2,y1-.25,y1,-.28,.28,fr,'Frame')
            for q in(-1,1): s.box(q*(w/2-.25),q*w/2,y0+.25,y1-.25,-.28,.28,fr,'Frame')
            for i in range(1,div): x=-w/2+w*i/div; s.box(x-.09,x+.09,y0+.25,y1-.25,-.18,.18,fr,'Mullion')
            if sill: s.box(-w/2-.3,w/2+.3,y0-.3,y0,out*.1,out*(t/2+.4),fr,'Sill')
    def ext(s,ax,p,a0,a1,ops=(),out=-1,y0=0,y1=None,sto='brick',sti='wall',fr='white',t=.9,ti=.3):
        """outside wall with two skins. ops: (centre,width,top,kind,opts); win opts: sill, div, gl"""
        y1=s.ceil if y1 is None else y1; hs=[]
        for o in ops:
            k=o[3] if len(o)>3 else 'arch'; q=dict(o[4]) if len(o)>4 else {}
            hs.append((o[0]-o[1]/2,o[0]+o[1]/2,q.get('sill',2.6) if k=='win' else -1,o[2]))
            if k!='win': s.open(ax,p,o[0],o[1],t)
        for lo,hi,st in((p+out*t/2,p+out*(ti-t/2),sto),(p+out*(ti-t/2),p-out*t/2,sti)):
            for r in s.cut([a0,a1,y0,y1],hs):
                if ax=='x': s.box(r[0],r[1],r[2],r[3],lo,hi,st,'OuterWall')
                else: s.box(lo,hi,r[2],r[3],r[0],r[1],st,'OuterWall')
        for o in ops:
            k=o[3] if len(o)>3 else 'arch'; q=dict(o[4]) if len(o)>4 else {}
            if k=='win': s.win(ax,p,o[0],o[1],q.pop('sill',2.6),o[2],out,q.get('div',max(1,round(o[1]/3))),q.get('fr',fr),q.get('gl','glass_ext'),t)
            elif k!='arch':
                s.door(ax,p,o[0],o[1],o[2],k,**q); w=o[1]/2
                with (s.at(o[0],0,p) if ax=='x' else s.at(p,0,o[0],'L')):
                    for e in(-1,1): s.box(e*(w-.06),e*(w+.35),0,o[2]+.35,out*(t/2-.05),out*(t/2+.12),fr,'DoorFrame')
                    s.box(-w+.06,w-.06,o[2]-.02,o[2]+.35,out*(t/2-.05),out*(t/2+.12),fr,'DoorFrame')
    def shell(s,x0,x1,z0,z1,F=(),B=(),L=(),R=(),t=.9,**k):
        """four outside walls, centre lines given; front and back cover the corners"""
        h=t/2; s.ext('x',z0,x0-h,x1+h,F,-1,t=t,**k); s.ext('x',z1,x0-h,x1+h,B,1,t=t,**k); s.ext('z',x0,z0+h,z1-h,L,-1,t=t,**k); s.ext('z',x1,z0+h,z1-h,R,1,t=t,**k)
    def slab(s,x0,x1,z0,z1,holes=(),top=0,t=.9,st='ceiling',name='Slab'):
        for r in s.cut([x0,x1,z0,z1],list(holes)): s.box(r[0],r[1],top-.1-t,top-.1,r[2],r[3],st,name)
    def rail(s,ax,p,a0,a1,h=3.4,y=0,gl='glass_rail',top='bronze'):
        for lo,hi,u,v,st,n in((y-.1,y+h,.1,0,gl,'Rail'),(y+h,y+h+.2,.2,.05,top,'Handrail')):
            if ax=='x': s.box(a0-v,a1+v,lo,hi,p-u,p+u,st,n)
            else: s.box(p-u,p+u,lo,hi,a0-v,a1+v,st,n)
    def stairs(s,w,n,run=1.4,rise=1,st='oak',rails='LR',gl='glass_rail',top='brass',under=None):
        """climbs towards +Z from z=0, x from 0 to w"""
        with s.group('Stairs'):
            for i in range(n): s.box(0,w,max(0,rise*i-.1) if i else 0,rise*(i+1)-(.1 if i==n-1 else 0),run*i,run*(i+1)+(.15 if i<n-1 else 0),st,'Step')
            for q in rails:
                x=-.1 if q=='L' else w+.1; m=max(2,round(n/3)); u=n/m
                for i in range(m): s.box(x-.08,x+.08,rise*u*i,rise*u*(i+1)+3.4,run*u*i,run*u*(i+1),gl,'Rail')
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
