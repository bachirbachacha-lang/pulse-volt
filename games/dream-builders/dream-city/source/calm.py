"""Two faces of different looks on exactly the same plane flicker in the game. calm() finds them and lifts the smaller one a hair's breadth (run.py does it for every building)."""
import collections, numpy as np
def ext(p): return np.abs(np.array(p['R']))@np.array(p['s'])/2
def faces(P,St):
    """pairs (part, part, axis, side, overlap area, a point in front of it)"""
    planes=collections.defaultdict(list); out=[]
    for n,p in enumerate(P):
        if p['sh']!='Block' or p.get('tr')==1 or p['n'] in('PoolWater',): continue
        if not np.allclose(np.abs(np.array(p['R'])).max(0),1): continue
        c=np.array(p['c']); e=ext(p)
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            for s in((1,) if a==1 and (c[1]-e[1])<.2 else (-1,1)): planes[(a,s,round((c[a]+s*e[a])*200))].append((c[o[0]]-e[o[0]],c[o[0]]+e[o[0]],c[o[1]]-e[o[1]],c[o[1]]+e[o[1]],n))
    B=[(np.array(p['c'])-ext(p),np.array(p['c'])+ext(p)) for p in P]; grid=collections.defaultdict(list)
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
                    m=[0,0,0]; o=[k for k in range(3) if k!=a]; m[a]=q/200+s*.02; m[o[0]]=max(A[0],C[0])+w/2; m[o[1]]=max(A[2],C[2])+h/2; m=np.array(m)
                    if any((B[n][0]<=m).all() and (B[n][1]>=m).all() for n in grid[tuple(int(v//8) for v in m)]): continue
                    out.append((A[4],C[4],a,s,float(w*h),m))
    return out
FIXED=('use','door','root','seat','weld','tag','wet','car')
def calm(P,St):
    """returns (how many it lifted, how many are left)"""
    n=0
    for turn in range(3):
        F=faces(P,St); todo=0; done=set()
        for i,j,a,s,area,m in F:
            free=[k for k in(i,j) if not any(w in P[k] for w in FIXED)]
            if not free: continue
            k=min(free,key=lambda k:(k in done,0 if P[k].get('nc') else 1,float(np.prod(ext(P[k])))/max(ext(P[k])[a],1e-3)))
            if (k,a,s) in done: continue
            p=P[k]; d=(.03 if area>6 else .014)*(1+turn); q=int(np.argmax(np.abs(np.array(p['R'])[a]))); p['s']=list(p['s']); p['c']=list(p['c']); p['s'][q]=round(p['s'][q]+d,4); p['c'][a]=round(p['c'][a]+s*d/2,4); done|={k,(k,a,s)}; todo+=1
        n+=todo
        if not todo: break
    return n,len(faces(P,St)) if n else len(F)
