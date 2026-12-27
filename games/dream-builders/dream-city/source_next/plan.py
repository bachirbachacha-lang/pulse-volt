"""Looks at a region of the big world from above and finds buildings that stand in each other or on a street.
python3 plan.py valley [souk ...]  ->  out/plan_<town>.png  (1 stud = 2 dots)"""
import json, sys, importlib, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit import yaw, mm, mv, FACE
def regions(m): m=importlib.import_module(m); return getattr(m,'REGIONS',[m])
def load(q):
    f,n,x,z,w,h=q[:6]; d=json.load(open(f'out/{f}.json')); Q=yaw(FACE[w]); C=np.array([p['c'] for p in d['parts']]); C=C@np.array(Q).T+np.array([x,h,z]); R=np.array(Q)@np.array([p['R'] for p in d['parts']]); S=np.array([p['s'] for p in d['parts']])
    return d,C,R,S
def poly(c,R,s):
    """the outline of a part from above"""
    ax=[(R[0][i]*s[i]/2,R[2][i]*s[i]/2) for i in range(3)]; ax.sort(key=lambda a:-(a[0]**2+a[1]**2)); u,v=ax[0],ax[1]
    return [(c[0]+a*u[0]+b*v[0],c[2]+a*u[1]+b*v[1]) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
def look(r,K=2):
    g=r.REGION; x0,x1,z0,z1=g['edge']; W,H=int((x1-x0)*K),int((z1-z0)*K); im=Image.new('RGB',(W,H),'#9ccb80'); D=ImageDraw.Draw(im); T=[]; occ={}; road=np.zeros((int(x1-x0),int(z1-z0)),bool); names=[]
    town='out/towns/%s.json'%r.TOWN
    if os.path.exists(town):
        t=json.load(open(town))
        for q in t['green']: D.rectangle([((q[0]-x0)*K),((q[2]-z0)*K),((q[1]-x0)*K),((q[3]-z0)*K)],fill='#8fc873')
        for q in t['holes']: D.rectangle([((q[0]-x0)*K),((q[2]-z0)*K),((q[1]-x0)*K),((q[3]-z0)*K)],fill='#c8b070' if q[4]>-3 else '#5fb0d8')
    for q in getattr(r,'WATER',()): D.rectangle([((q[0]-x0)*K),((q[2]-z0)*K),((q[1]-x0)*K),((q[3]-z0)*K)],fill='#5fb0d8')
    for i,q in enumerate(r.SETS):
        d,C,R,S=load(q); st=d['styles']; e=(np.abs(R)@S[:,:,None])[:,:,0]/2; grid=np.zeros_like(road)
        for j,p in enumerate(d['parts']):
            if p.get('tr',0)>=1 or p['n']=='TestGround': continue
            y=C[j][1]+e[j][1]-q[5]; lo=C[j][1]-e[j][1]-q[5]; hx=p.get('hx') or st[p['st']]['hex']; T.append((y,poly(C[j],R[j],S[j]),hx))
            a,b,c,f=int(C[j][0]-e[j][0]-x0+.4),int(C[j][0]+e[j][0]-x0+.6),int(C[j][2]-e[j][2]-z0+.4),int(C[j][2]+e[j][2]-z0+.6); a,c=max(a,0),max(c,0)
            if b<=a or f<=c: continue
            if i==0 and p['n']=='Road': road[a:b,c:f]=1
            if y>1.2 and lo<7 and p.get('nc')!=1 and p['sh']!='Oval' and abs(R[j][1][1])>.98 and (abs(R[j][0][0])>.98 or abs(R[j][0][2])>.98): grid[a:b,c:f]=1
        occ[q[1]]=grid; names.append((q[1],q[2],q[3]))
    T.sort(key=lambda t:t[0])
    for y,P,c in T: D.polygon([((x-x0)*K,(z-z0)*K) for x,z in P],fill=c)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ImageFont.load_default()
    for n,x,z in names[1:]: D.text(((x-x0)*K,(z-z0)*K),n,fill='#ffffff',stroke_width=3,stroke_fill='#000000',anchor='mm',font=f)
    im.save(f'out/plan_{r.TOWN}.png'); bad=0
    L=list(occ.items())
    for i,(n,a) in enumerate(L):
        for m,b in L[i+1:]:
            o=a&b
            if o.sum()>6: w=np.argwhere(o); lo,hi=w.min(0),w.max(0); print('  STANDS IN EACH OTHER',n,'/',m,int(o.sum()),'studs at x',lo[0]+x0,hi[0]+x0,'z',lo[1]+z0,hi[1]+z0); bad+=1
        o=a&road
        if i and o.sum()>2: w=np.argwhere(o); lo,hi=w.min(0),w.max(0); print('  ON THE ROAD',n,int(o.sum()),'studs at x',lo[0]+x0,hi[0]+x0,'z',lo[1]+z0,hi[1]+z0); bad+=1
    for n,a in L[1:]:
        if a.any(): w=np.argwhere(a); lo,hi=w.min(0),w.max(0); print('  %-24s x %d..%d z %d..%d'%(n,lo[0]+x0,hi[0]+x0,lo[1]+z0,hi[1]+z0))
        if a[[0,-1]].any() or a[:,[0,-1]].any(): print('  OVER THE EDGE',n)
    print(r.TOWN,im.size,'problems',bad)
if __name__=='__main__':
    for m in sys.argv[1:]:
        for r in regions(m): look(r)
