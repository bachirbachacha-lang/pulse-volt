"""python3 npcfloor.py : does every person stand on something? Looks for the floor right under each one: parts first, then the ground of the big world"""
import json,collections,numpy as np
from bits import wh
P=json.load(open('out/city.json'))['parts']; G=collections.defaultdict(list)
for i,p in enumerate(P):
    if p.get('nc') or p['sh']=='Truss': continue
    h=np.abs(np.array(p['R']).reshape(3,3))@np.array(p['s'])/2; c=p['c']
    if max(h[0],h[2])>1500: continue
    for a in range(int((c[0]-h[0])//32),int((c[0]+h[0])//32)+1):
        for b in range(int((c[2]-h[2])//32),int((c[2]+h[2])//32)+1): G[a,b].append(i)
def floor(x,y,z):
    best=None
    for i in G.get((int(x//32),int(z//32)),()):
        p=P[i]; R=np.array(p['R']).reshape(3,3); s=np.array(p['s'])/2; o=np.array([x,y+3,z])-p['c']; d=R.T@np.array([0,-1.,0]); q=R.T@o; t0,t1=-1e9,1e9
        for k in range(3):
            if abs(d[k])<1e-9:
                if abs(q[k])>s[k]: t0=1e9; break
            else:
                a,b=(-s[k]-q[k])/d[k],(s[k]-q[k])/d[k]; t0=max(t0,min(a,b)); t1=min(t1,max(a,b))
        if t0<=t1 and t1>0 and (best is None or max(t0,0)<best[0]): best=(max(t0,0),p['n'],p['b'])
    return best
bad=0; n=0
for p in P:
    if p.get('use')!='npc': continue
    n+=1; x,y,z=p['c']; y-=.05; f=floor(x,y,z); g=float(wh(x,z)); a=p['ua']
    top=(y+3-f[0]) if f else -99
    if g>top: top,f=g,(0,'ground','')
    if abs(top-y)>.16 and a.get('Pose','stand') not in('sit',): bad+=1; print(p['b'],a['Name'],a.get('Pose'),[round(v,1) for v in(x,y,z)],'floor',round(top,2),f and f[1])
print('people',n,'not on the floor',bad)
