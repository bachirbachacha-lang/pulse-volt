"""python3 hidden.py [name] : parts that nobody can ever see, because they sit completely inside a solid part. hidden(parts) returns their numbers"""
import json, sys, collections, numpy as np
from kit import STY
KEEP=('use','ua','seat','weld','tag','light','text','room')
def hidden(P,skip=()):
    n=len(P); C=np.array([p['c'] for p in P],float); S=np.array([p['s'] for p in P],float)/2; R=np.array([p['R'] for p in P],float); E=np.einsum('nij,nj->ni',np.abs(R),S); lo,hi=C-E,C+E
    solid=[i for i,p in enumerate(P) if p['sh']=='Block' and not p.get('tr') and not STY.get(p.get('st'),{}).get('tr',0) and min(p['s'])>.12 and not p.get('tag') and p['n'] not in skip and not p.get('weld')]
    cell=6.; grid=collections.defaultdict(list)
    for i,p in enumerate(P):
        if any(p.get(k) is not None for k in KEEP): continue
        grid[tuple((C[i]//cell).astype(int))].append(i)
    out={}; sg=np.array([[a,b,c] for a in(-1,1) for b in(-1,1) for c in(-1,1)],float)
    for j in solid:
        a,b=(lo[j]//cell).astype(int),(hi[j]//cell).astype(int); cand=[]
        if np.prod(b-a+1)>4000: continue
        for x in range(a[0],b[0]+1):
            for y in range(a[1],b[1]+1):
                for z in range(a[2],b[2]+1): cand+=grid.get((x,y,z),())
        if not cand: continue
        k=np.array(cand); k=k[(k!=j)]; k=k[np.all((lo[k]>=lo[j]-.001)&(hi[k]<=hi[j]+.001),axis=1)]
        for i in k:
            if i in out: continue
            q=C[i]+(sg*S[i])@R[i].T; v=(q-C[j])@R[j]                                       # the corners, seen from the solid part
            if np.all(np.abs(v)<=S[j]-.004) and np.prod(S[i])<np.prod(S[j]): out[int(i)]=j
    return out
if __name__=='__main__':
    P=json.load(open(f"out/{sys.argv[1] if len(sys.argv)>1 else 'city'}.json"))['parts']; h=hidden(P); print(len(P),len(h)); c=collections.Counter((P[i]['n'],P[j]['n']) for i,j in h.items()); [print(v,k) for k,v in c.most_common(45)]
