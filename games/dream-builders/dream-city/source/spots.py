"""python3 spots.py : for everything usable, the places on the floor where a player can really stand next to it. out/spots.json is read by the game test."""
import json, runpy, sys, io, contextlib, collections, os
from concurrent.futures import ProcessPoolExecutor
from kit import yaw, mv, FACE
from city import PL, SKIP
R=14.5
def pick(c,near):
    near.sort(key=lambda q:(q[0]-c[0])**2+(q[1]-c[1])**2+(q[2]-c[2])**2); out=[]
    for q in near:
        # up to 32 places on each floor, so a thing under a ceiling is not only seen from the room above it
        if sum(abs(q[1]-o[1])<=2 for o in out)<32 and all((q[0]-o[0])**2+(q[2]-o[2])**2>1.4**2 or abs(q[1]-o[1])>2 for o in out): out.append(q)
    return out
def wanted(p): return 'use' in p or ('door' in p and p['door']!='lift') or 'call' in p or 'button' in p or 'seat' in p
def one(a):
    f,n,x,z,w=a; Q=yaw(FACE[w]); sys.argv=['check.py',f]
    with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('check.py',run_name='spots')
    X0,Z0,RES=g['X0'],g['Z0'],g['RES']; C=collections.defaultdict(list)
    for i,j,y in g['seen']: q=(X0+i*RES,y+3,Z0+j*RES); C[(int(q[0]//4),int(q[1]//4),int(q[2]//4))].append(q)
    out=[]
    for p in g['P']:
        if p['n'] in SKIP or not wanted(p): continue
        c=p['c']; k=[int(v//4) for v in c]; near=[q for a in range(-4,5) for b in range(-4,5) for e in range(-4,5) for q in C.get((k[0]+a,k[1]+b,k[2]+e),()) if (q[0]-c[0])**2+(q[1]-c[1])**2+(q[2]-c[2])**2<=R*R]
        T=lambda v:[round(s+t,3) for s,t in zip(mv(Q,v),(x,0,z))]
        out.append(dict(n=p['n'],c=T(c),use=p.get('use'),spots=[T(q) for q in pick(c,near)]))
    return n,out
def streets(_):
    with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('citycheck.py',run_name='spots')
    P,C,T,pts,top,gx,gz=[g[k] for k in('P','C','T','pts','g','gx','gz')]; out=[]
    for i,p in enumerate(P):
        if p['b']!='Streets' or not wanted(p): continue
        near=[]
        for j in T.query_ball_point([C[i,0],C[i,2]],R):
            a,b=pts[j]; q=(float(gx[a]),float(top[a][b])+3,float(gz[b]))
            if sum((u-v)**2 for u,v in zip(q,C[i]))<=R*R: near.append(q)
        out.append(dict(n=p['n'],c=[round(float(v),3) for v in C[i]],use=p.get('use'),spots=[[round(v,3) for v in q] for q in pick(C[i],near)]))
    return 'Streets',out
if __name__=='__main__':
    sys.path.insert(0,'.')
    with ProcessPoolExecutor(4) as ex:
        jobs=[ex.submit(streets,0)]+[ex.submit(one,a) for a in PL if a[0]!='streets']
        res=dict(j.result() for j in jobs)
    json.dump(res,open('out/spots.json','w'),separators=(',',':'))
    for n,L in res.items(): print(n,len(L),'without a spot',collections.Counter((o['use'] or o['n']) for o in L if not o['spots']).most_common(8))
