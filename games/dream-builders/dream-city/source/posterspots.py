"""places where an advertising board (21 wide, 19 high) is free on all sides and can be seen from the road. python3 posterspots.py"""
import json, numpy as np
P=[p for p in json.load(open('out/city.json'))['parts'] if 'Billboard' not in p['path'] and p['n'] not in('Puddle','Ground') and p.get('tag')!='DreamPuddle']
C=np.array([p['c'] for p in P]); H=np.array([np.abs(np.array(p['R']))@np.array(p['s'])/2 for p in P]); LO,HI=C-H,C+H
big=(HI[:,1]>.15)&(LO[:,1]<19)&(H[:,0]<150)&(H[:,2]<150); LO,HI=LO[big],HI[big]
def hit(x0,x1,y0,y1,z0,z1): return ((LO[:,0]<x1)&(HI[:,0]>x0)&(LO[:,1]<y1)&(HI[:,1]>y0)&(LO[:,2]<z1)&(HI[:,2]>z0)).any()
ROADS=[('x',-126,-486,106),('x',126,-486,106),('z',94,-114,114),('z',-346,-114,114),('z',-478,-114,114),('z',-92,130,760),('x',492,-564,150),('x',772,-564,150),('z',-332,504,760),('z',-552,504,760),('z',138,504,760)]
for ax,c,a,b in ROADS:
    out=[]
    for s in(-1,1):
        for d in range(20,46,2):
            p=c+s*d
            for u in range(int(a)+14,int(b)-13,4):
                w,q=11,2.4
                box=(p-q,p+q,.2,19,u-w,u+w) if ax=='x' else (u-w,u+w,.2,19,p-q,p+q)
                if hit(*box): continue
                e=c+s*16; lo,hi=min(e,p-s*q),max(e,p-s*q); see=(lo,hi,7.6,18.5,u-9,u+9) if ax=='x' else (u-9,u+9,7.6,18.5,lo,hi)
                if hit(*see): continue
                out.append((d,p,u,{('x',1):'L',('x',-1):'R',('z',1):'F',('z',-1):'B'}[(ax,s)]))
    out.sort(); best=[]
    for o in out:
        if all(abs(o[2]-k[2])>50 or o[3]!=k[3] for k in best): best.append(o)
    print(ax,c,[(o[1],o[2],o[3]) if ax=='x' else (o[2],o[1],o[3]) for o in best[:8]])
