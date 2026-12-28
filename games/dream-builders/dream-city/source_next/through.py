"""python3 through.py <set>: solid looking things that a player walks straight through (parts without collision that are big and not see-through)"""
import sys
sys.argv=[sys.argv[0],sys.argv[1]]
src=open('/home/user/dream-city/source/check.py').read()
exec(src[:src.index("at=collections.defaultdict(set)\nINROOM")])
import numpy as np
SOFT=('Curtain','Drape','Cloth','Leaf','Leaves','Water','Foam','Rug','Carpet','Mat','Glow','Light','Beam','Smoke','Steam','Flame','Hedge','Bush','Grass','Shade','Canopy','Banner','Flag','Tent')
S=np.array([(X0+i*RES,y,Z0+j*RES) for i,j,y in seen])
hit={}
for p in P:
    if not p.get('nc') or p.get('tr') or any(w in p['n'] for w in SOFT): continue
    s=p['s']; big=sorted(s)
    if big[1]<3.2: continue
    R=np.array(p['R'],float).reshape(3,3) if p.get('R') is not None else np.eye(3); c=np.array(p['c'])
    n=0
    for up in(1.6,3.,4.2):
        q=(S+[0,up,0]-c)@R; m=np.all(np.abs(q)<np.array(s)/2+[.02,.02,.02],axis=1); n=max(n,int(m.sum()))
    if n>2: hit.setdefault((p.get('path','').split('/')[-1],p['n'],p.get('st')),[]).append((n,[round(v,1) for v in p['c']],[round(v,1) for v in s]))
for k,v in sorted(hit.items(),key=lambda t:-sum(x[0] for x in t[1]))[:12]: print(NAME,k,len(v),'parts, for example',v[0])
