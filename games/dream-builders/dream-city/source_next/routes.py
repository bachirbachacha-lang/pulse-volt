"""python3 routes.py [name ...] : drives every long ride along its whole route and looks whether any part of it goes through the city.
The same sums as src/client/Trips.luau. Lists what is hit, and what is closer than MARGIN."""
import json,math,re,sys,collections,numpy as np, trip
P=json.load(open('out/city.json'))['parts']; SH=[p['sh'] for p in P]
C=np.array([p['c'] for p in P],float); H=np.array([p['s'] for p in P],float)/2; R=np.array([p['R'] for p in P],float)
E=np.einsum('nij,nj->ni',np.abs(R),H); LO=C-E; HI=C+E
SOFT=dict(train=6,plane=16,heli=10,boat=10,rings=4,camel=5,animal=3); SOFT.update({k:float(v) for k,v in re.findall(r'\n\t(\w+) = \{ soft = ([\d.]+)',open('src/client/Trips.luau').read())}); G=16
SKIP={'WaterBlock','Sea','CloudPuff','AirStep','AirLanding','AirRail','AirPost','FenceBlock'}   # the last ones go down into the ground before the plane leaves
solid=[i for i,p in enumerate(P) if p.get('tr')!=1 and p.get('use')!='water' and p['n'] not in SKIP and '/TripCar' not in p['path']]
grid=collections.defaultdict(list)
for i in solid:
    if np.prod((HI[i]-LO[i])//G+1)>4000: big=grid['big']; big.append(i); continue
    for x in range(int(LO[i,0]//G),int(HI[i,0]//G)+1):
        for z in range(int(LO[i,2]//G),int(HI[i,2]//G)+1): grid[(x,z)].append(i)
def norm(v): return np.array(v,float)/max(1e-9,np.linalg.norm(v))
def frame(at,way):
    """CFrame.lookAt as a matrix with columns right, up, back"""
    b=-norm(way); r=norm(np.cross([0,1,0],b)); return np.array(at,float),np.stack([r,np.cross(b,r),b],1)
def sat(c1,h1,R1,c2,h2,R2,m):
    """which of the boxes 1 (n) touch which of the boxes 2 (k)? m is added all round"""
    h1=h1+m; T=c2[None]-c1[:,None]; M=np.einsum('nij,kil->nkjl',R1,R2); t=np.einsum('nij,nki->nkj',R1,T); A=np.abs(M)+1e-7
    ok=np.ones(T.shape[:2],bool)
    for i in range(3): ok&=np.abs(t[...,i])<=h1[:,None,i]+np.einsum('kl,nkl->nk',h2,A[:,:,i,:])
    t2=np.einsum('nkj,nkjl->nkl',t,M)
    for l in range(3): ok&=np.abs(t2[...,l])<=h2[None,:,l]+np.einsum('nj,nkj->nk',h1,A[:,:,:,l])
    if not ok.any(): return ok
    for i in range(3):
        for l in range(3):
            i1,i2=(i+1)%3,(i+2)%3; l1,l2=(l+1)%3,(l+2)%3
            ok&=np.abs(t[...,i2]*M[...,i1,l]-t[...,i1]*M[...,i2,l])<=h1[:,None,i1]*A[...,i2,l]+h1[:,None,i2]*A[...,i1,l]+h2[None,:,l1]*A[...,i,l2]+h2[None,:,l2]*A[...,i,l1]
    return ok
AX=np.array([v/np.linalg.norm(v) for v in np.array([(x,y,z) for x in range(-3,4) for y in range(-3,4) for z in range(-3,4) if (x,y,z)>(0,0,0)],float)])
def reach(i,h,R,A):
    """how far a round or a square part goes in the directions A"""
    if SH[i]=='Ball': return np.full(len(A),h.min())
    q=np.abs(A@R)
    if SH[i]=='Cylinder': return q[:,0]*h[0]+min(h[1],h[2])*np.sqrt(np.maximum(0,1-q[:,0]**2))
    return q@h
def really(i,h1,c1,R1,j,m):
    """round parts are not boxes: looks again from many sides"""
    if SH[i] not in('Ball','Cylinder') and SH[j] not in('Ball','Cylinder'): return True
    t=C[j]-c1; A=[AX,R1.T,R[j].T]
    for u,v in((t,R[j][:,0]),(t,R1[:,0])):
        w=u-(u@v)*v
        if np.linalg.norm(w)>1e-6: A.append(w[None]/np.linalg.norm(w))
    if np.linalg.norm(t)>1e-6: A.append(t[None]/np.linalg.norm(t))
    A=np.concatenate(A); return not (np.abs(A@t)>reach(i,h1,R1,A)+reach(j,H[j],R[j],A)+m).any()
def ride(k,p,margin,step):
    u=p['ua']; path=p['path']; name=path.split('/')[-1]; T=trip.Trip([tuple(float(v) for v in q.split(',')) for q in u['Path'].split('|')],u.get('Loop',False),u.get('Back',False))
    c0=C[k]; kind=u.get('Vehicle','animal'); level=u.get('Flat') is True; spread=u.get('Spread',0) or 0
    face=(lambda d:norm(T.soft(d))) if level else (lambda d:norm(T.flat(d)))
    start,ahead=np.array(T.at(0)),face(0); groups=collections.defaultdict(list)
    for i,q in enumerate(P):
        if q['b']==p['b'] and q['path'].startswith(path+'/TripCar') and (q.get('tr')!=1 or q['n']=='TripBase'): groups[q['path'][len(path)+1:].split('/')[0]+str(q.get('car',''))].append(i)
    # several cars have the same path: every TripBase begins a new one
    cars=[]
    for L in groups.values():
        for i in sorted(L):
            if P[i]['n']=='TripBase': cars.append([])
            cars[-1].append(i)
    seen=collections.OrderedDict(); near=collections.OrderedDict(); n=0
    for L in cars:
        base=L[0]; home=C[base]-c0; nose=R[base]@np.array([0,0,-1.]); wrong=0
        if spread>0: along=-(P[base].get('ua') or {}).get('Car',0)*spread; at,way=np.array(T.at(along)),face(along)
        else:
            along=float((home-start)@ahead); at,way=start+ahead*along,ahead
            if kind in('boat','heli'):
                nose=norm(nose*[1,0,1]); real=ahead if level else norm(np.array(T.look(0,SOFT[kind]))*[1,0,1]); wrong=math.atan2(real[2]*nose[0]-real[0]*nose[2],real@nose); way,along,at=nose,0,start
        o,B=frame(at,way); lc=(C[L]-c0-o)@B; lR=np.einsum('ji,njk->nik',B,R[L]); lh=np.where(np.array([P[i].get('tr')==1 for i in L])[:,None],.01,H[L])
        for d in np.arange(0,T.length*(1 if T.loop else 1)+1e-6,step):
            q=d+along; at=np.array(T.at(q)); way=face(q) if level else np.array(T.look(q,SOFT[kind])); o,B=frame(at,way)
            if wrong:
                f=min(1,max(0,min(d,T.length-d)/45)); a=wrong*(1-f*f*(3-2*f)); B=B@np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
            wc=lc@B.T+o+c0; wR=np.einsum('ij,njk->nik',B,lR); e=np.einsum('nij,nj->ni',np.abs(wR),lh)+margin; lo,hi=(wc-e).min(0),(wc+e).max(0)
            cand={i for x in range(int(lo[0]//G),int(hi[0]//G)+1) for z in range(int(lo[2]//G),int(hi[2]//G)+1) for i in grid.get((x,z),())}|set(grid.get('big',()))
            cand=np.array([i for i in cand if (LO[i]<hi).all() and (HI[i]>lo).all()],int); n+=1
            if not len(cand): continue
            for m,store in((0,seen),(margin,near)):
                hit=sat(wc,lh,wR,C[cand],H[cand],R[cand],m)
                for a,b in zip(*np.nonzero(hit)):
                    i=cand[b]
                    if not really(L[a],lh[a],wc[a],wR[a],i,m): continue
                    key=(P[i]['b'],P[i]['path'].split('/')[-1],P[i]['n']); s=store.setdefault(key,[0,round(float(d)),P[L[a]]['n'],tuple(int(v) for v in np.round(wc[a]))]); s[0]+=1
    print(f'{name}: {len(cars)} cars, {T.length:.0f} studs, {n} looks: hits {len(seen)}, closer than {margin}: {len([1 for k in near if k not in seen])}')
    for t,s in(('HIT ',seen),('near',{k:v for k,v in near.items() if k not in seen})): [print('  ',t,'/'.join(k),'x%d first at %d by %s near %s'%tuple(v)) for k,v in list(s.items())[:40 if t=='HIT ' else 6]]
    return len(seen)
if __name__=='__main__':
    want=sys.argv[1:]; bad=0
    for k,p in enumerate(P):
        if p.get('use')=='trip' and (not want or p['path'].split('/')[-1] in want):
            v=p['ua'].get('Vehicle','animal'); bad+=ride(k,p,{'heli':6,'plane':6}.get(v,.3),{'heli':4,'plane':6,'boat':4,'train':4}.get(v,3))
    print('ROUTES WITH HITS' if bad else 'all routes free',bad)
