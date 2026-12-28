"""Walk test: can a 5-stud character (2 wide) get from the street to every room? Also flags flickering faces."""
import json, numpy as np, sys, collections, bisect
NAME=sys.argv[1]; d=json.load(open(f'out/{NAME}.json')); P=d['parts']; RES=.5; HW=.95; TALL=5.2; STEP=1.7
def ext(p):
    R=np.abs(np.array(p['R'])); return R@np.array(p['s'])/2
SX,SZ=d['start']; B_=[(np.array(p['c'])-ext(p),np.array(p['c'])+ext(p)) for p in P if p['n'] not in('Ground',)]
X0,Z0=[float(np.floor(min(min(lo[a] for lo,hi in B_),s)-2)) for a,s in((0,SX),(2,SZ))]; X1,Z1=[float(np.ceil(max(max(hi[a] for lo,hi in B_),s)+2)) for a,s in((0,SX),(2,SZ))]
if NAME=='tower': X0,X1,Z0,Z1=-66,66,-76,40
nx=int((X1-X0)/RES)+1; nz=int((Z1-Z0)/RES)+1
cols=[[[] for _ in range(nz)] for _ in range(nx)]
solid=[p for p in P if not p.get('nc') and 'door' not in p and p['sh']!='Truss']
for p in solid:
    c=np.array(p['c']); e=ext(p); 
    i0=max(0,int(np.ceil((c[0]-e[0]-HW-X0)/RES))); i1=min(nx-1,int(np.floor((c[0]+e[0]+HW-X0)/RES))); j0=max(0,int(np.ceil((c[2]-e[2]-HW-Z0)/RES))); j1=min(nz-1,int(np.floor((c[2]+e[2]+HW-Z0)/RES)))
    iv=(c[1]-e[1],c[1]+e[1]); R=np.array(p['R']); W=p['sh']=='Wedge' and R[1][1]>.9; T=p['sh']=='Block' and .05<abs(R[1][2])<.95; Y=p['sh']=='Block' and R[1][1]>.999 and .02<abs(R[0][0])<.98
    for i in range(i0,i1+1):
        row=cols[i]
        for j in range(j0,j1+1):
            if Y:                                                     # turned on the spot: its real outline
                u=abs((X0+i*RES-c[0])*R[0][0]+(Z0+j*RES-c[2])*R[2][0]); w=abs((X0+i*RES-c[0])*R[0][2]+(Z0+j*RES-c[2])*R[2][2])
                if u<p['s'][0]/2+HW and w<p['s'][2]/2+HW: row[j].append(iv)
            elif W:                                                     # sloping top
                v=R.T@np.array([X0+i*RES-c[0],0,Z0+j*RES-c[2]]); f=min(1,max(0,(v[2]+HW*.5)/p['s'][2]+.5)); row[j].append((iv[0],iv[0]+f*(iv[1]-iv[0])))
            elif T:
                n=R[:,1]; y=c[1]-(n[0]*(X0+i*RES-c[0])+n[2]*(Z0+j*RES-c[2]))/n[1]; h=p['s'][1]/2/abs(n[1]); row[j].append((max(iv[0],y-h-.3),min(iv[1],y+h+.3)))
            else: row[j].append(iv)
if not any(p['n'] in('Ground','TestGround') for p in P) or NAME=='sk_blocks':   # a building without its own ground: the pavement of the town lies around it (not under its rooms)
    for i in range(nx):
        for j in range(nz):
            x,z=X0+i*RES,Z0+j*RES
            if not any(r['x'][0]<x<r['x'][1] and r['z'][0]<z<r['z'][1] for r in d['rooms']): cols[i][j].append((-.6,-.1))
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
start=(int((SX-X0)/RES),int((SZ-Z0)/RES)); g=[h for h in levels(*start) if -1.5<h<2]
if not g: print(NAME,'start is blocked',levels(*start)); sys.exit()
q=collections.deque([(*start,max(g))]); seen={q[0]}
# lifts take you to the same spot on every level
Z=collections.defaultdict(list)
for p in P:
    if 'zone' in p: Z[(p.get('bank'),p['zone'][0])].append(p)
LIFTS=set()
for L in Z.values():
    for p in L:
        e=ext(p)
        LIFTS|={(i,j) for i in range(int((p['c'][0]-e[0]-X0)/RES)-1,int((p['c'][0]+e[0]-X0)/RES)+2) for j in range(int((p['c'][2]-e[2]-Z0)/RES)-1,int((p['c'][2]+e[2]-Z0)/RES)+2)}
while q:
    i,j,y=q.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        u,v=i+a,j+b
        if not(0<=u<nx and 0<=v<nz): continue
        best=None
        for h in levels(u,v):
            if h<=y+STEP and (best is None or h>best): best=h
        if best is None or y-best>4: continue
        k=(u,v,best)
        if k in seen: continue
        # headroom while stepping
        t=y if y>best else best; C=cols[u][v]
        if len(C)>1 and any(lo<t+TALL-.1 and hi>t+.02 for lo,hi in C): continue
        seen.add(k); q.append(k)
    if (i,j) not in LIFTS: continue
    for L in Z.values():
        for p in L:
            e=ext(p)
            if abs(X0+i*RES-p['c'][0])<e[0] and abs(Z0+j*RES-p['c'][2])<e[2] and abs(y-(p['c'][1]-e[1]))<.4:
                for o in L:                                             # the lift brings you to the same place in the other cabin, also when its shaft stands somewhere else up there
                    u,v=i+round((o['c'][0]-p['c'][0])/RES),j+round((o['c'][2]-p['c'][2])/RES)
                    if not(0<=u<nx and 0<=v<nz): continue
                    m=[h for h in levels(u,v) if abs(h-(o['c'][1]-ext(o)[1]))<.4]
                    if m and (u,v,m[0]) not in seen: seen.add((u,v,m[0])); q.append((u,v,m[0]))
                L.clear()
at=collections.defaultdict(set)
INROOM=np.zeros((nx+2,nz+2),bool)
for r in d['rooms']: INROOM[max(0,int((r['x'][0]-X0)/RES)-1):int((r['x'][1]-X0)/RES)+3,max(0,int((r['z'][0]-Z0)/RES)-1):int((r['z'][1]-Z0)/RES)+3]=True
INROOM=INROOM.tolist()
for i,j,y in seen:
    if INROOM[i][j]: at[(i,j)].add(round(float(y),1))
bad=[];tot=0
for r in d['rooms']:
    free=hit=0
    for i in range(int((r['x'][0]-X0)/RES)+1,int((r['x'][1]-X0)/RES)):
        for j in range(int((r['z'][0]-Z0)/RES)+1,int((r['z'][1]-Z0)/RES)):
            if any(abs(h-r['y'])<.2 for h in levels(i,j)):
                free+=1; hit+=any(abs(h-r['y'])<.25 for h in at[(i,j)])
    tot+=1; f=hit/max(free,1); r['reach']=f; share=free*RES*RES/r['area']
    if f<.8 or share<.12: bad.append((r['n'],round(f,2),'open floor %.0f%%'%(100*share)))
import os
ROOMMAP=os.environ.get('ROOM')
if ROOMMAP:
    for r in d['rooms']:
        if r['n'].endswith(ROOMMAP):
            print(r['n'],r['x'],r['z'])
            for j in range(int((r['z'][0]-Z0)/RES),int((r['z'][1]-Z0)/RES)+1):
                print('%6.1f '%(Z0+j*RES)+''.join(('#' if any(abs(h-r['y'])<.25 for h in at[(i,j)]) else '?') if any(abs(h-r['y'])<.2 for h in levels(i,j)) else '.' for i in range(int((r['x'][0]-X0)/RES),int((r['x'][1]-X0)/RES)+1)))
            break
print(NAME,'parts',len(P),'rooms',tot,'problem rooms',len(bad)); 
for x in bad: print('  ',x)
# ---- reach: a player must be able to stand within reach of everything usable
far=[]; nu=0
C8=collections.defaultdict(list)
for i,j,y in seen: C8[(int((X0+i*RES)//4),int((Z0+j*RES)//4))].append((X0+i*RES,y+3,Z0+j*RES))
for p in P:
    if 'use' in p and p['use'] not in('water','npc','clock','light','screen','disco','houselight','train','score','radar','jet','bucket','trip','bagbelt','beam','escalator','airstairs'):
        lim=max(9.5 if p['use'] in('switch','pool','cook') else 9,p.get('ua',{}).get('Reach',0)); nb=max(4,int(lim//4)+2)
        nu+=1; x,y,z=p['c']; m=99; e=ext(p); a,b=int(x//4),int(z//4)
        for i in range(a-nb,a+nb+1):
            for j in range(b-nb,b+nb+1):
                for q in C8.get((i,j),()): m=min(m,((q[0]-x)**2+(q[1]-y)**2+(q[2]-z)**2)**.5)
        if m>lim: far.append((p['use'],p['path'],[round(v,1) for v in p['c']],round(m,1)))
print('   usable things',nu,'out of reach',len(far))
for f in far[:25]: print('     ',f)
# ---- grid check for swimming water
for p in P:
    if p.get('use')=='water':
        e=ext(p); v=[p['c'][i]+s*e[i] for i in(0,1,2) for s in(-1,1)]; print('   water',[round(q,2) for q in v],'on the 4-stud grid' if all(abs(q/4-round(q/4))<1e-6 for q in v) else 'OFF GRID')
# ---- flicker: same-direction faces on one plane, different look, overlapping
if len(sys.argv)>2:
    planes=collections.defaultdict(list); St=d['styles']
    for n,p in enumerate(P):
        if p['sh']!='Block' or p.get('tr')==1 or p['n'] in('PoolWater',): continue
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
                if w>.05 and h>.05 and w*h>.03 and (P[A[4]]['st'],P[A[4]].get('hx'))!=(P[C[4]]['st'],P[C[4]].get('hx')):
                    m=[0,0,0]; o=[k for k in range(3) if k!=a]; m[a]=q/200+s*.02; m[o[0]]=max(A[0],C[0])+w/2; m[o[1]]=max(A[2],C[2])+h/2
                    if any((B[n][0]<=np.array(m)).all() and (B[n][1]>=np.array(m)).all() for n in grid[tuple(int(v//8) for v in m)]): continue
                    pa,pc=P[A[4]],P[C[4]]; lv=pa['path'].split('/')[0]
                    k=tuple(sorted((pa['n']+':'+pa['st'],pc['n']+':'+pc['st'])))+('xyz'[a]+'-+'[s>0],); cnt[k]+=1; ex.setdefault(k,(pa['path'],[round(v,1) for v in m],round(w*h,2)))
    print('flicker kinds',len(cnt),'total',sum(cnt.values()))
    for k,v in cnt.most_common(60): print(v,k,ex[k])

