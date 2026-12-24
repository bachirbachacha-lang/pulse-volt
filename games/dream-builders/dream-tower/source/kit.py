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
    def __init__(s): s.parts=[]; s.rooms=[]; s.M=I3; s.t=[0,0,0]; s.path=[]; s.ndoor=0; s.used={}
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
    def wall(s,ax,p,a0,a1,ops=(),t=.6,st='wall',y0=0,y1=13,name='Wall'):
        """ops: (centre,width,height[,kind[,opts]]) ; kind: arch | door | glass"""
        hs=[(o[0]-o[1]/2,o[0]+o[1]/2,-1,o[2]) for o in ops]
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
    def downlight(s,x,z,y=13,r=20,b=.8,lit=True):
        k=dict(light=[r,b]) if lit else {}
        s.cyl(x,y-.06,z,1.3,.12,'neon_white',name='Downlight',nc=1,**k)
    def dump(s,f): json.dump(dict(styles=STY,parts=s.parts,rooms=s.rooms),open(f,'w'))
