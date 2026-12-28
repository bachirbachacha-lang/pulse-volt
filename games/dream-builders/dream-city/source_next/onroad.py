"""python3 onroad.py : things that stand on a highway (rocks, fences, trees ...)"""
import json,math,numpy as np
from scipy.spatial import cKDTree
import highway; WAYS=highway.load(); P=json.load(open('out/city.json'))['parts']; Q=[]; I=[]
for w in WAYS:
    for a in np.arange(0,w.T,2.): (x,y,z),d=w.at(a); Q.append((x,z,y,w.half(a),a)); I.append(w.name)
Q=np.array(Q); T=cKDTree(Q[:,:2])
K=[i for i,p in enumerate(P) if (p.get('path') or '').split('/')[0] not in('Highways','WorldEdge','Horizon','WorldRides') and p['n'] not in('Sand','FarWall','Sea')]; C=np.array([P[i]['c'] for i in K],float); S=np.array([P[i]['s'] for i in K],float); R=np.abs(np.array([P[i]['R'] for i in K],float)); E=np.einsum('nij,nj->ni',R,S/2); r=np.minimum(E[:,0],E[:,2])
d,j=T.query(C[:,[0,2]]); hit=(d<Q[j,3]+r*.6-1)&(C[:,1]+E[:,1]>Q[j,2]+.12)&(C[:,1]-E[:,1]<Q[j,2]+13); seen={}
for k in np.where(hit)[0]: p=P[K[k]]; seen.setdefault((I[j[k]],'/'.join((p.get('path') or '').split('/')[:2]),p['n']),[]).append(('at',int(Q[j[k],4]),[round(v,1) for v in p['c']],'off',round(float(d[k]),1),'nc' if p.get('nc') else 'SOLID'))
for k,v in sorted(seen.items()): print(*k,len(v),v[0])
print('THINGS ON THE ROADS',len(seen))
