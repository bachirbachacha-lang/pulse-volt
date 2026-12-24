"""Walk test: can a 5-stud character (2 wide) get from the street to every room? Also flags flickering faces."""
import json, numpy as np, sys, collections, bisect
d=json.load(open('tower.json')); P=d['parts']; RES=.5; HW=.95; TALL=5.2; STEP=1.7
def ext(p):
    R=np.abs(np.array(p['R'])); return R@np.array(p['s'])/2
X0,X1,Z0,Z1=-66,66,-76,40; nx=int((X1-X0)/RES)+1; nz=int((Z1-Z0)/RES)+1
cols=[[[] for _ in range(nz)] for _ in range(nx)]
solid=[p for p in P if not p.get('nc') and 'door' not in p]
for p in solid:
    c=np.array(p['c']); e=ext(p); 
    i0=max(0,int(np.ceil((c[0]-e[0]-HW-X0)/RES))); i1=min(nx-1,int(np.floor((c[0]+e[0]+HW-X0)/RES))); j0=max(0,int(np.ceil((c[2]-e[2]-HW-Z0)/RES))); j1=min(nz-1,int(np.floor((c[2]+e[2]+HW-Z0)/RES)))
    iv=(c[1]-e[1],c[1]+e[1])
    for i in range(i0,i1+1):
        row=cols[i]
        for j in range(j0,j1+1): row[j].append(iv)
stand=[[None]*nz for _ in range(nx)]
def levels(i,j):
    s=stand[i][j]
    if s is None:
        iv=sorted(cols[i][j]); s=[]; top=-9
        for a,b in iv:
            if top>-9 and a-top>=TALL: s.append(top)
            top=max(top,b)
        if top>-9: s.append(top)
        stand[i][j]=s
    return s
start=(int((0-X0)/RES),int((-60-Z0)/RES)); q=collections.deque([(*start,levels(*start)[0])]); seen={q[0]}
while q:
    i,j,y=q.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        u,v=i+a,j+b
        if not(0<=u<nx and 0<=v<nz): continue
        best=None
        for h in levels(u,v):
            if h<=y+STEP and (best is None or h>best): best=h
        if best is None or y-best>4: continue
        # headroom while stepping
        if any(lo<max(y,best)+TALL-.1 and hi>max(y,best)+.02 for lo,hi in cols[u][v]): continue
        k=(u,v,best)
        if k not in seen: seen.add(k); q.append(k)
at=collections.defaultdict(set)
for i,j,y in seen: at[(i,j)].add(round(y,1))
bad=[];tot=0
for r in d['rooms']:
    free=hit=0
    for i in range(int((r['x'][0]-X0)/RES)+1,int((r['x'][1]-X0)/RES)):
        for j in range(int((r['z'][0]-Z0)/RES)+1,int((r['z'][1]-Z0)/RES)):
            if any(abs(h-r['y'])<.2 for h in levels(i,j)):
                free+=1; hit+=any(abs(h-r['y'])<.25 for h in at[(i,j)])
    tot+=1; f=hit/max(free,1); r['reach']=f; share=free*RES*RES/r['area']
    if f<.8 or share<.12: bad.append((r['n'],round(f,2),'open floor %.0f%%'%(100*share)))
print('rooms',tot,'problem rooms',len(bad)); 
for x in bad: print('  ',x)
# ---- flicker: same-direction faces on one plane, different look, overlapping
if len(sys.argv)>1:
    planes=collections.defaultdict(list); St=d['styles']
    for n,p in enumerate(P):
        if p['sh']!='Block' or p.get('tr')==1: continue
        R=np.array(p['R']); 
        if not np.allclose(np.abs(R).max(0),1): continue
        c=np.array(p['c']);e=ext(p)
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            for s in(-1,1): planes[(a,s,round((c[a]+s*e[a])*200))].append((c[o[0]]-e[o[0]],c[o[0]]+e[o[0]],c[o[1]]-e[o[1]],c[o[1]]+e[o[1]],n))
    B=[ (np.array(p['c'])-ext(p),np.array(p['c'])+ext(p)) for p in P]
    cnt=collections.Counter(); ex={}
    grid=collections.defaultdict(list)
    for n,(lo,hi) in enumerate(B):
        if P[n]['sh']!='Block' or St[P[n]['st']]['tr']>0: continue
        for i in range(int(lo[0]//8),int(hi[0]//8)+1):
            for j in range(int(lo[1]//8),int(hi[1]//8)+1):
                for k in range(int(lo[2]//8),int(hi[2]//8)+1): grid[(i,j,k)].append(n)
    for (a,s,q),L in planes.items():
        L.sort()
        for i,A in enumerate(L):
            for C in L[i+1:]:
                if C[0]>=A[1]-.03: break
                w=min(A[1],C[1])-max(A[0],C[0]); h=min(A[3],C[3])-max(A[2],C[2])
                if w>.05 and h>.05 and w*h>.03 and P[A[4]]['st']!=P[C[4]]['st']:
                    m=[0,0,0]; o=[k for k in range(3) if k!=a]; m[a]=q/200+s*.02; m[o[0]]=max(A[0],C[0])+w/2; m[o[1]]=max(A[2],C[2])+h/2
                    if any((B[n][0]<=np.array(m)).all() and (B[n][1]>=np.array(m)).all() for n in grid[tuple(int(v//8) for v in m)]): continue
                    pa,pc=P[A[4]],P[C[4]]; lv=pa['path'].split('/')[0]
                    k=tuple(sorted((pa['n']+':'+pa['st'],pc['n']+':'+pc['st'])))+('xyz'[a]+'-+'[s>0],); cnt[k]+=1; ex.setdefault(k,(pa['path'],[round(v,1) for v in m],round(w*h,2)))
    print('flicker kinds',len(cnt),'total',sum(cnt.values()))
    for k,v in cnt.most_common(60): print(v,k,ex[k])
json.dump(d['rooms'],open('rooms_checked.json','w'))
