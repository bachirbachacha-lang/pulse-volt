"""python3 flicker.py name : faces of different looks on the same plane (they would flicker in the game)"""
import json, numpy as np, sys, collections
d=json.load(open(f'out/{sys.argv[1]}.json')); P=d['parts']; sys.argv.append('f')
def ext(p):
    R=np.abs(np.array(p['R'])); return R@np.array(p['s'])/2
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
            for s in((1,) if a==1 and (c[1]-e[1])<.2 else (-1,1)): planes[(a,s,round((c[a]+s*e[a])*200))].append((c[o[0]]-e[o[0]],c[o[0]]+e[o[0]],c[o[1]]-e[o[1]],c[o[1]]+e[o[1]],n))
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
                    k=tuple(sorted((pa['n']+':'+pa['st'],pc['n']+':'+pc['st'])))+('xyz'[a]+'-+'[s>0],); cnt[k]+=1; ex.setdefault(k,(pa['path'],[round(float(v),1) for v in m],round(float(w*h),2)))
    print('flicker kinds',len(cnt),'total',sum(cnt.values()))
    for k,v in cnt.most_common(60): print(v,k,ex[k])

