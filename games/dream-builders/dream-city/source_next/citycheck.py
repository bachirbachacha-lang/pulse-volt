"""City check: ground has no holes or doubled surfaces, no building stands in another, every door and every street thing can be walked to."""
import json, numpy as np, collections, sys
from streets import X0,X1,Z0,Z1,BAY
from city import OUTSIDE
X1,Z0,Z1=1240,min(Z0,BAY[2]),max(Z1,BAY[3])        # both cities and the pier
D=json.load(open('out/city.json')); M=json.load(open('out/map.json'))
P=[p for p in D['parts'] if X0-90<p['c'][0]<1500 and Z0-90<p['c'][2]<Z1+90 or p['s'][0]>400]      # the two old cities, not the big world around them
C=np.array([p['c'] for p in P]); S=np.array([p['s'] for p in P]); R=np.abs(np.array([p['R'] for p in P])); E=np.einsum('nij,nj->ni',R,S)/2; LO=C-E; HI=C+E
B=[p['b'] for p in P]; nc=np.array([bool(p.get('nc')) for p in P]); door=np.array(['door' in p for p in P]); rot=np.array([not np.allclose(np.sort(r,axis=None)[-3:],1,atol=1e-3) for r in R]); sh=[p['sh'] for p in P]
W,H=int(X1-X0),int(Z1-Z0); gx=X0+.5+np.arange(W); gz=Z0+.5+np.arange(H)
def cell(i,g=-1e-6):
    a=max(0,int(np.ceil(LO[i,0]-g-X0-.5))); b=max(0,min(W,int(np.floor(HI[i,0]+g-X0-.5))+1)); c=max(0,int(np.ceil(LO[i,2]-g-Z0-.5))); d=max(0,min(H,int(np.floor(HI[i,2]+g-Z0-.5))+1)); return slice(a,b),slice(c,d)
# 0 a lift only goes up and down in its own shaft
shaft=collections.defaultdict(set)
for i,p in enumerate(P):
    if 'zone' in p: shaft[(p.get('bank'),p['zone'][0])].add((p['b'],round(C[i,0]),round(C[i,2])))
twice={k:v for k,v in shaft.items() if len(v)>1}; print('lifts',len(shaft),'with the same name in two places',len(twice),twice or '')
# 1 ground
cnt=np.zeros((W,H),int); top=np.full((W,H),-9.); same=collections.Counter(); owner=np.full((W,H),-1)
G=[i for i in range(len(P)) if not nc[i] and not door[i] and sh[i]=='Block' and not rot[i] and -.7<HI[i,1]<-.05 and S[i,1]>=.9]
for i in G:
    s=cell(i); o=owner[s]; dup=(np.abs(top[s]-HI[i,1])<.01)
    if dup.any(): same[(P[i]['b']+':'+P[i]['n']+':'+P[i]['st'],P[o[dup][0]]['b']+':'+P[o[dup][0]]['n']+':'+P[o[dup][0]]['st'],tuple(np.round(C[i],0)))]+=int(dup.sum())
    cnt[s]+=1; top[s]=np.maximum(top[s],HI[i,1]); owner[s]=np.where(HI[i,1]>=top[s]-1e-9,i,o)
hole=cnt==0
for i in range(len(P)):                                              # .02 more, because many edges lie exactly in the middle of a cell
    if not nc[i] and LO[i,1]<.2 and HI[i,1]>-17 and hole[cell(i,.02)].any(): hole[cell(i,.02)]&=False
SEAX=1026; hole[int(SEAX-X0):]=False                                 # out at sea there is only the sea floor
print('ground cells without a floor',int(hole.sum()),[ (int(gx[a]),int(gz[b])) for a,b in list(zip(*np.nonzero(hole)))[:6]]); print('doubled surfaces',len(same)); [print('   ',k,v) for k,v in same.most_common(12)]
# 2 buildings inside each other
grid=collections.defaultdict(list); hits=collections.Counter(); ex={}
for i in range(len(P)):
    if P[i]['n'] in('Sand','Dune','FarWall','BeachSand','BeachSlope','SeaFloor','FarSea') or P[i].get('use')=='water' or P[i].get('tr')==1 or HI[i,1]<=.05: continue
    for a in range(int(LO[i,0]//16),int(HI[i,0]//16)+1):
        for b in range(int(LO[i,2]//16),int(HI[i,2]//16)+1): grid[(a,b)].append(i)
for L in grid.values():
    names={B[i] for i in L}
    if len(names)<2: continue
    L=np.array(L); lo,hi=LO[L],HI[L]; bn=np.array([B[i] for i in L])
    for n in sorted(names):
        I=np.nonzero(bn==n)[0]; J=np.nonzero(bn>n)[0]
        for i in I:
            ok=((lo[J]<hi[i]-.05)&(hi[J]>lo[i]+.05)).all(1)
            for j in J[ok]:
                a,b=L[i],L[j]; k=(B[a],B[b],P[a]['n'],P[b]['n']); hits[k]+=1; ex.setdefault(k,[round(float(v),1) for v in (np.maximum(LO[a],LO[b])+np.minimum(HI[a],HI[b]))/2])
print('things from two places in one spot',len(hits)); [print('   ',k,v,ex[k]) for k,v in hits.most_common(40)]
# 3 walking outside
g=top.copy()
for i in range(len(P)):                                             # low steps and floors you can walk on
    if not nc[i] and not door[i] and not rot[i] and -.05<=HI[i,1]<=1.4 and LO[i,1]<.3 and sh[i]!='Ball': s=cell(i,.3); g[s]=np.maximum(g[s],HI[i,1])
bl=np.zeros((W,H),bool)
for i in range(len(P)):
    if nc[i] or door[i] or sh[i]=='Truss' or LO[i,1]>7 or HI[i,1]<1 or P[i]['n']=='Dune': continue
    s=cell(i,.9)
    if rot[i]:                                                      # turned parts: use their real outline
        q=np.array(P[i]['R']); xx,zz=np.meshgrid(gx[s[0]],gz[s[1]],indexing='ij'); l=np.stack([xx-C[i,0],np.zeros_like(xx),zz-C[i,2]],-1)@q
        if abs(q[1][1])>.99: m=(np.abs(l[...,0])<S[i,0]/2+.9)&(np.abs(l[...,2])<S[i,2]/2+.9)
        else: continue
    else: m=True
    bl[s]|=(HI[i,1]>g[s]+1.75)&(LO[i,1]<g[s]+5.1)&m
from scipy import ndimage
free=~bl&(g>-5); lab,n=ndimage.label(free); s0=lab[int(0-X0),int(-60-Z0)]; ok=lab==s0; print('open ground',int(free.sum()),'reached',int(ok.sum()))
pts=np.argwhere(ok); from scipy.spatial import cKDTree
T=cKDTree(np.stack([gx[pts[:,0]],gz[pts[:,1]]],1))
for m in M:
    d,_=T.query(m['door']); 
    if d>2.5: print('   cannot walk to',m['name'],m['door'],round(float(d),1))
far=[]; n=0
for i,p in enumerate(P):
    if p['b'] in OUTSIDE and ('use' in p or 'seat' in p) and p.get('use') not in('water','npc','clock','screen','wheel','carousel','train','duck') and 'Car' not in p['path'].split('/')[1:2] and '/Cars/' not in p['path'] and 'Cabin' not in p['path'] and 'Horse' not in p['path'] and 'TrainCar' not in p['path']:
        n+=1; d,j=T.query([C[i,0],C[i,2]]); y=g[pts[j][0],pts[j][1]]+3; dd=(d*d+(C[i,1]-y)**2)**.5
        if dd>9: far.append((p.get('use','seat'),p['path'],[round(float(v),1) for v in C[i]],round(float(dd),1)))
    if p.get('use')=='npc':
        d,_=T.query([C[i,0],C[i,2]])
        if d>1.6 and p['b'] in OUTSIDE: far.append(('npc',p['ua']['Name'],[round(float(v),1) for v in C[i]],round(float(d),1)))
        if 'Path' in p['ua']:
            q=[tuple(map(float,v.split(','))) for v in p['ua']['Path'].split('|')]
            for u,v in zip(q,q[1:]+q[:1]):
                k=int(max(abs(u[0]-v[0]),abs(u[1]-v[1])))+1; bad=[1 for t in np.linspace(0,1,k) if T.query([u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t])[0]>1.2]
                if bad and u!=v: far.append(('walker',p['ua']['Name'],u,v,len(bad)))
print('street things',n,'out of reach',len(far)); [print('   ',f) for f in far[:40]]
for p in P:
    if p.get('use')=='water':
        i=P.index(p); v=[LO[i,0],HI[i,0],LO[i,1],HI[i,1],LO[i,2],HI[i,2]]; print('water',p['b'],[round(float(q),2) for q in v],'on the grid' if all(abs(q/4-round(q/4))<1e-6 for q in v) else 'OFF GRID')
import os
if os.environ.get('MAP'):
    x0,x1,z0,z1=map(int,os.environ['MAP'].split(','))
    for z in range(z1-1,z0-1,-2): print('%5d '%z+''.join('#' if ok[int(x-X0),int(z-Z0)] else ('?' if free[int(x-X0),int(z-Z0)] else '.') for x in range(x0,x1,2)))
# LINES="x,z,x,z;…" : how many steps of each straight walk are blocked
if os.environ.get('LINES'):
    for t in os.environ['LINES'].split(';'):
        a=list(map(float,t.split(','))); k=int(max(abs(a[0]-a[2]),abs(a[1]-a[3])))+1; print('line',t,sum(1 for q in np.linspace(0,1,k) if T.query([a[0]+(a[2]-a[0])*q,a[1]+(a[3]-a[1])*q])[0]>1.2),'of',k)
