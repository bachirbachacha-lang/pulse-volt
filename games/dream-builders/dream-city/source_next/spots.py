"""python3 spots.py : for everything usable, the places on the floor where a player can really stand next to it. out/spots.json is read by the game test."""
import json, runpy, sys, io, contextlib, collections, os, hashlib
from concurrent.futures import ProcessPoolExecutor
from kit import yaw, mv, FACE
from city import PL, SKIP, UP, OUTSIDE
R=14.5; OUT=('Streets','DreamBay','BayRides')   # places without a floor of their own, in the two old cities
WIDE=tuple(n for n in OUTSIDE if n not in OUT and n!='Horizon')+('WorldRides','CargoShipDreamStar','HarbourCranes')          # the same in the big world: here the land itself is the floor
def pick(c,near):
    near.sort(key=lambda q:(q[0]-c[0])**2+(q[1]-c[1])**2+(q[2]-c[2])**2); out=[]
    for q in near:
        # up to 32 places on each floor, so a thing under a ceiling is not only seen from the room above it
        if sum(abs(q[1]-o[1])<=2 for o in out)<32 and all((q[0]-o[0])**2+(q[2]-o[2])**2>1.4**2 or abs(q[1]-o[1])>2 for o in out): out.append(q)
    return out
def wanted(p): return 'use' in p or ('door' in p and p['door']!='lift') or 'call' in p or 'button' in p or 'seat' in p
def known(a):
    """a building that has not changed keeps its answer from the last time (out/spots/)"""
    h=hashlib.sha256(repr((a,UP.get(a[0],0))).encode())
    import inspect
    for f in('out/'+a[0]+'.json','check.py'): h.update(open(f,'rb').read())
    for f in(fresh,pick,wanted): h.update(inspect.getsource(f).encode())
    os.makedirs('out/spots',exist_ok=True); return f'out/spots/{a[0]}_{h.hexdigest()[:16]}.json'
def one(a):
    k=known(a)
    if os.path.exists(k): return tuple(json.load(open(k)))
    r=fresh(a); [os.remove('out/spots/'+o) for o in os.listdir('out/spots') if o.rsplit('_',1)[0]==a[0]]; json.dump(r,open(k,'w')); return r
def fresh(a):
    f,n,x,z,w=a; Q=yaw(FACE[w]); sys.argv=['check.py',f]
    said=io.StringIO()
    try:
        with contextlib.redirect_stdout(said): g=runpy.run_path('check.py',run_name='spots')
    except SystemExit: raise RuntimeError(f'{n} ({f}): '+said.getvalue().strip()[-300:]) from None      # check.py stops when the start of the walk is blocked
    X0,Z0,RES=g['X0'],g['Z0'],g['RES']; C=collections.defaultdict(list)
    for i,j,y in g['seen']: q=(X0+i*RES,y+3,Z0+j*RES); C[(int(q[0]//4),int(q[1]//4),int(q[2]//4))].append(q)
    out=[]
    for p in g['P']:
        if p['n'] in SKIP or not wanted(p): continue
        c=p['c']; k=[int(v//4) for v in c]; near=[q for a in range(-4,5) for b in range(-4,5) for e in range(-4,5) for q in C.get((k[0]+a,k[1]+b,k[2]+e),()) if (q[0]-c[0])**2+(q[1]-c[1])**2+(q[2]-c[2])**2<=R*R]
        T=lambda v:[round(s+t,3) for s,t in zip(mv(Q,v),(x,UP.get(f,0),z))]
        out.append(dict(n=p['n'],c=T(c),use=p.get('use'),spots=[T(q) for q in pick(c,near)]))
    return n,out
def streets(_):
    said=io.StringIO()
    try:
        with contextlib.redirect_stdout(said): g=runpy.run_path('citycheck.py',run_name='spots')
    except SystemExit: raise RuntimeError('citycheck.py stopped: '+said.getvalue().strip()[-300:]) from None
    P,C,T,pts,top,gx,gz=[g[k] for k in('P','C','T','pts','g','gx','gz')]; out={n:[] for n in OUT}
    for i,p in enumerate(P):
        if p['b'] not in OUT or not wanted(p): continue
        near=[]
        for j in T.query_ball_point([C[i,0],C[i,2]],R):
            a,b=pts[j]; q=(float(gx[a]),float(top[a][b])+3,float(gz[b]))
            if sum((u-v)**2 for u,v in zip(q,C[i]))<=R*R: near.append(q)
        out[p['b']].append(dict(n=p['n'],c=[round(float(v),3) for v in C[i]],use=p.get('use'),spots=[[round(v,3) for v in q] for q in pick(C[i],near)]))
    return out
# --- the big world: around every thing a small piece of floor is looked at ------------------------------------------------------
def landheight():
    """the height of the land at any place, with the lawns and holes of the towns"""
    import glob, numpy as np
    from bits import wh
    T=[json.load(open(f)) for f in glob.glob('out/towns/*.json')]
    def at(x,z):
        for t in T:
            q=t['pad']
            if q[0]<=x<=q[1] and q[2]<=z<=q[3]:
                y=q[4]-.9
                for g in t['green']:
                    if g[0]<=x<=g[1] and g[2]<=z<=g[3]: y=q[4]-.32
                for h in t['holes']:
                    if h[0]<=x<=h[1] and h[2]<=z<=h[3]: y=h[4]
                return y
        return float(wh(x,z))
    return at
def look(p,near,at,reach,step=1.0,HW=.95,TALL=5.2,UPSTEP=1.7,ladders=()):
    """places to stand around p that can be walked to from the edge of the piece"""
    import numpy as np, collections
    c=p['c']; n=int(reach/step); gx=c[0]+step*np.arange(-n,n+1); gz=c[2]+step*np.arange(-n,n+1); m=2*n+1; cols=[[None]*m for _ in range(m)]
    for i in range(m):
        for j in range(m): cols[i][j]=[(-99.,at(gx[i],gz[j]))]
    for lo,hi,q in near:
        i0=max(0,int(np.ceil((lo[0]-HW-gx[0])/step))); i1=min(m-1,int(np.floor((hi[0]+HW-gx[0])/step))); j0=max(0,int(np.ceil((lo[2]-HW-gz[0])/step))); j1=min(m-1,int(np.floor((hi[2]+HW-gz[0])/step)))
        if i1<i0 or j1<j0: continue
        r=q['R']; s=q['s']; o=q['c']; W=q['sh']=='Wedge' and r[1][1]>.9; T=q['sh']=='Block' and .05<abs(r[1][2])<.95; Y=q['sh'] in('Block','Cylinder') and r[1][1]>.999 and .02<abs(r[0][0])<.98
        for i in range(i0,i1+1):
            for j in range(j0,j1+1):
                dx,dz=gx[i]-o[0],gz[j]-o[2]
                if Y:
                    if abs(dx*r[0][0]+dz*r[2][0])<s[0]/2+HW and abs(dx*r[0][2]+dz*r[2][2])<s[2]/2+HW: cols[i][j].append((lo[1],hi[1]))
                elif W: f=min(1,max(0,((r[0][2]*dx+r[2][2]*dz)+HW*.5)/s[2]+.5)); cols[i][j].append((lo[1],lo[1]+f*(hi[1]-lo[1])))
                elif T: y=o[1]-(r[0][1]*dx+r[2][1]*dz)/r[1][1]; h=s[1]/2/abs(r[1][1]); cols[i][j].append((max(lo[1],y-h-.3),min(hi[1],y+h+.3)))
                elif q['sh']=='Cylinder' and abs(r[1][0])>.99 and dx*dx+dz*dz>(s[1]/2+HW)**2: continue          # a standing post is round
                else: cols[i][j].append((lo[1],hi[1]))
    lev=[[None]*m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            L=[]; top=None
            for a,b in sorted(cols[i][j]):
                if top is not None and a-top>=TALL: L.append(top)
                top=b if top is None else max(top,b)
            L.append(top); lev[i][j]=L
    seen=set(); q=collections.deque()
    for i in range(m):
        for j in range(m):
            if i in(0,m-1) or j in(0,m-1):
                y=lev[i][j][0]
                if y<at(gx[i],gz[j])+1.2: seen.add((i,j,y)); q.append((i,j,y))
    def climb(i,j,y):
        for x,z,y0,y1 in ladders:                                             # up or down a ladder: every floor next to it
            if (gx[i]-x)**2+(gz[j]-z)**2>6.8 or not(y0-2.5<=y<=y1+1): continue
            for u in range(max(0,int((x-gx[0]-3)/step)),min(m,int((x-gx[0]+3)/step)+2)):
                for v in range(max(0,int((z-gz[0]-3)/step)),min(m,int((z-gz[0]+3)/step)+2)):
                    if (gx[u]-x)**2+(gz[v]-z)**2>9: continue
                    for h in lev[u][v]:
                        if y0-2.5<=h<=y1+.6 and (u,v,h) not in seen: seen.add((u,v,h)); q.append((u,v,h))
    while q:
        i,j,y=q.popleft(); climb(i,j,y)
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            u,v=i+a,j+b
            if not(0<=u<m and 0<=v<m): continue
            best=None
            for h in lev[u][v]:
                if h<=y+UPSTEP and (best is None or h>best): best=h
            if best is None or y-best>4 or (u,v,best) in seen: continue
            t=max(y,best)
            if any(lo<t+TALL-.1 and hi>t+.02 for lo,hi in cols[u][v]): continue
            seen.add((u,v,best)); q.append((u,v,best))
    return [(float(gx[i]),float(y)+3,float(gz[j])) for i,j,y in seen]
W_={}
def prepare():
    import numpy as np
    P=json.load(open('out/city.json'))['parts']; at=landheight(); C=collections.defaultdict(list); rows=[]; L=[]
    for p in P:
        if p['b'] in WIDE and wanted(p) and p['n'] not in SKIP: rows.append(p)
    box=[(min(p['c'][0] for p in rows)-60,max(p['c'][0] for p in rows)+60)]
    for p in P:
        if p['sh']=='Truss' and p['b'] in WIDE: L.append((p['c'][0],p['c'][2],p['c'][1]-p['s'][1]/2,p['c'][1]+p['s'][1]/2))
        if p.get('nc') or 'door' in p or p['sh']=='Truss': continue
        r=p['R']; s=p['s']; e=[sum(abs(r[k][i])*s[i] for i in range(3))/2 for k in range(3)]; c=p['c']; lo=[c[k]-e[k] for k in range(3)]; hi=[c[k]+e[k] for k in range(3)]
        if max(e[0],e[2])>1500: continue
        for a in range(int((lo[0]-1)//24),int((hi[0]+1)//24)+1):
            for b in range(int((lo[2]-1)//24),int((hi[2]+1)//24)+1): C[(a,b)].append((lo,hi,p))
    W_.update(C=C,at=at,rows=rows,L=L)
def wide(share):
    out=[]; C,at=W_['C'],W_['at']
    for p in W_['rows'][share[0]::share[1]]:
        c=p['c']; got=[]
        for reach in((15,34) if p['b'] not in('CargoShipDreamStar','HarbourCranes','LakeCamp','CanyonView') else (15,34,80,150)):
            near={}
            for a in range(int((c[0]-reach-1)//24),int((c[0]+reach+1)//24)+1):
                for b in range(int((c[2]-reach-1)//24),int((c[2]+reach+1)//24)+1):
                    for q in C.get((a,b),()):
                        if q[0][1]<c[1]+24 and q[1][1]>c[1]-60: near[id(q[2])]=q
            new=[q for q in look(p,list(near.values()),at,reach,ladders=[t for t in W_['L'] if abs(t[0]-c[0])<reach+3 and abs(t[1]-c[2])<reach+3]) if (q[0]-c[0])**2+(q[1]-c[1])**2+(q[2]-c[2])**2<=R*R]
            got=new or got
            if any((q[0]-c[0])**2+(q[1]-c[1])**2+(q[2]-c[2])**2<=49 for q in got): break          # near enough to use it
        out.append((p['b'],dict(n=p['n'],c=[round(float(v),3) for v in c],use=p.get('use'),spots=[[round(v,3) for v in q] for q in pick(c,got)])))
    return out
if __name__=='__main__':
    sys.path.insert(0,'.'); prepare(); J=int(os.environ.get('JOBS','4'))
    with ProcessPoolExecutor(J) as ex:
        far=[ex.submit(wide,(k,16)) for k in range(16)]; outside=ex.submit(streets,0); jobs=[ex.submit(one,a) for a in PL if a[1].replace(' ','') not in OUT+WIDE+('Horizon',)]
        res={}; bad=[]
        for j in jobs+[outside]:
            try: r=j.result(); res.update(r if isinstance(r,dict) else dict([r]))
            except Exception as e: bad.append(str(e)[:400])
        for q in bad: print('PROBLEM',q)
        for j in far:
            for n,o in j.result(): res.setdefault(n,[]).append(o)
    json.dump(res,open('out/spots.json','w'),separators=(',',':'))
    for n,L in res.items(): print(n,len(L),'without a spot',collections.Counter((o['use'] or o['n']) for o in L if not o['spots']).most_common(8))
