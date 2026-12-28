"""python3 roadcheck.py [road ...] : drives along every road of the world in three lanes and looks for steps a car cannot climb, and for holes"""
import json,math,sys,collections,numpy as np
import highway; WAY={w.name:w for w in highway.load()}
d=json.load(open('out/world.json')); P=json.load(open('out/city.json'))['parts']; STEP=.5; G=8
I=[i for i,p in enumerate(P) if not p.get('nc') and 'Chassis' not in p['n'] and '/Car' not in (p.get('path') or '') and '/Trip' not in (p.get('path') or '') and p.get('use')!='water']
C=np.array([P[i]['c'] for i in I],float); H=np.array([P[i]['s'] for i in I],float)/2; R=np.array([P[i]['R'] for i in I],float); E=np.einsum('nij,nj->ni',np.abs(R),H); W=np.array([P[i]['sh']=='Wedge' for i in I])
grid=collections.defaultdict(list)
for k in range(len(I)):
    x0,x1=int((C[k,0]-E[k,0])//G),int((C[k,0]+E[k,0])//G); z0,z1=int((C[k,2]-E[k,2])//G),int((C[k,2]+E[k,2])//G)
    for x in range(x0,x1+1):
        for z in range(z0,z1+1): grid[(x,z)].append(k)
grid={k:np.array(v) for k,v in grid.items()}
def top(x,z,y0,up=5.5,down=9.):
    """the highest surface under a point that is `up` above the road, and which part it is"""
    L=grid.get((int(x//G),int(z//G)))
    if L is None: return None,None
    o=np.array([x,y0+up,z])-C[L]; r=R[L]; l=np.einsum('nij,ni->nj',r,o); v=-r[:,1,:]; h=H[L]     # in the axes of the part
    with np.errstate(divide='ignore',invalid='ignore'):
        a=(-h-l)/v; b=(h-l)/v
    par=np.abs(v)<1e-9; lo=np.where(par,np.where(np.abs(l)<=h,-1e9,1e9),np.minimum(a,b)); hi=np.where(par,np.where(np.abs(l)<=h,1e9,-1e9),np.maximum(a,b)); t0=lo.max(1); t1=hi.min(1); w=W[L]
    if w.any():                                                        # a wedge: full height at the back (+z), nothing at the front
        sy,sz=h[:,1],h[:,2]; # inside where y/sy <= z/sz
        f0=l[:,1]/sy-l[:,2]/sz; f1=v[:,1]/sy-v[:,2]/sz; q=-f0/np.where(np.abs(f1)<1e-9,1e-9,f1); t0=np.where(w&(f1<0),np.maximum(t0,q),t0); t1=np.where(w&(f1>0),np.minimum(t1,q),t1)
    ok=(t1>=t0)&(t1>0)&(t0<up+down)
    if not ok.any(): return None,None
    i=int(np.argmin(np.where(ok,np.maximum(t0,0),1e9))); return y0+up-max(0,float(t0[i])),L[i]
want=sys.argv[1:]; total=0
for w in d['roads']:
    if want and w['name'] not in want: continue
    Q=w['P']; a=[0]
    for p,q in zip(Q,Q[1:]): a.append(a[-1]+math.hypot(q[0]-p[0],q[2]-p[2]))
    bad=[]; lanes=(-14,-6,6,14) if w['w']>40 else (-6,0,6)
    for off in lanes:
        last=None
        for s in np.arange(-6,a[-1]+6,STEP):
            i=min(max(int(np.searchsorted(a,s,'right'))-1,0),len(Q)-2); t=(s-a[i])/(a[i+1]-a[i]); p,q=Q[i],Q[i+1]; L=a[i+1]-a[i]; u=((q[0]-p[0])/L,(q[2]-p[2])/L); x=p[0]+(q[0]-p[0])*t-u[1]*off; z=p[2]+(q[2]-p[2])*t+u[0]*off; y=p[1]+(q[1]-p[1])*min(max(t,0),1); y+=0; 
            if abs(off)+2.5>WAY[w['name']].half(min(max(s,0),a[-1])): last=None; continue                 # the road is not that wide here
            g,k=top(x,z,y)
            if g is None: bad.append((off,round(float(s)),'hole',0,round(x),round(z),'')); last=None; continue
            if last is not None and abs(g-last)>.45: bad.append((off,round(float(s)),'step',round(g-last,2),round(x),round(z),P[I[k]]['path'].split('/')[0]+'/'+P[I[k]]['n']))
            last=g
    # one line for every place
    bad.sort(key=lambda q:q[1]); groups=[]
    for q in bad:
        if groups and q[1]-groups[-1][-1][1]<12: groups[-1].append(q)
        else: groups.append([q])
    total+=len(groups); print(w['name'],round(a[-1]),'studs:',len(groups),'bad places')
    for g in groups[:14]: m=max(g,key=lambda q:abs(q[3])); print('    at',g[0][1],'-',g[-1][1],'n',len(g),'lanes',sorted({q[0] for q in g}),'worst',m)
print('BAD PLACES',total)
