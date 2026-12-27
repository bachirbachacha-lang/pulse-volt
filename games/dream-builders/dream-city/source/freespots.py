"""free places for parked cars: flat ground in the open, near a wanted place, not on a driving lane. python3 freespots.py"""
import json, numpy as np, sys
P=json.load(open('out/city.json'))['parts']
X0,Z0,NX,NZ=-306,-602,1220,1050; occ=np.zeros((NX,NZ),bool); flat=np.zeros((NX,NZ),np.int8)
for p in P:
    if '/Cars/' in p['path'] and p['b'] in('Streets','DreamBay'): continue
    e=np.abs(np.array(p['R']))@np.array(p['s'])/2; c=p['c']; a,b,q,r=[int(round(v)) for v in(c[0]-e[0]-X0,c[0]+e[0]-X0,c[2]-e[2]-Z0,c[2]+e[2]-Z0)]
    a,q=max(a,0),max(q,0); top=c[1]+e[1]; lo=c[1]-e[1]
    if p['n'] in('Road','Pavement','CarPark','Forecourt','OldTownPaving','TownSquare','Promenade','PierSquare','CitySquare','Plaza','StadiumGround','MallSquare','AirportSquare','NeedleGround','Terrace','Driveway','KartPaddock','FairPath'):
        if -.7<top<.05: flat[a:b,q:r]=1 if top<-.4 else 2
        continue
    if top>-.05 and lo<9 and not(p.get('nc') and p['s'][1]<.3): occ[max(0,a-1):b+1,max(0,q-1):r+1]=True
    if (p.get('ua') or {}).get('Path'):
        w=[[float(v) for v in t.split(',')] for t in p['ua']['Path'].split('|')]; w=[(v[0],v[-1]) for v in w]
        for (x,z),(u,v) in zip(w,w[1:]): occ[int(min(x,u)-X0-2):int(max(x,u)-X0+3),int(min(z,v)-Z0-2):int(max(z,v)-Z0+3)]=True
lane=np.zeros_like(occ)
for x0,x1,z0,z1 in [(-138,-114,-486,106),(114,138,-486,106),(-114,114,82,106),(-114,114,-110,-74),(-114,114,-358,-334),(-114,114,-486,-470),(138,760,-110,-74),(480,504,-564,150),(760,784,-564,150),(504,760,-344,-320),(504,760,-564,-540),(504,760,126,150)]: lane[x0-X0:x1-X0,z0-Z0:z1-Z0]=True
bad=occ|lane|(flat==0); I=np.zeros((NX+1,NZ+1),int); I[1:,1:]=bad.cumsum(0).cumsum(1)
def free(cx,cz,w,d):
    a,b,q,r=int(cx-w/2-X0),int(cx+w/2-X0),int(cz-d/2-Z0),int(cz+d/2-Z0)
    return a>=0 and q>=0 and b<NX and r<NZ and I[b,r]-I[a,r]-I[b,q]+I[a,q]==0
for n,x,z,L in(('tower red',34,-79.5,20),('tower taxi',-34,-79.5,20),('school bus',30,87.5,33),('city bus',-120,-20,33),('bay taxi',540,-79.5,20),('bay suv',700,-104.5,20),('hatch',776.5,-60,17),('sports',767.5,-200,20),('pickup',487.5,-250,21),('hatch2',560,-326,17),('suv2',640,-546,20),('bay bus',497,20,33),('airport taxi',590,144.5,20),('airport taxi 2',660,144.5,20)):
    F=[]
    for w,d,t in((L,10,'R/L'),(10,L,'F/B')):
        for dx in range(-90,91,2):
            for dz in range(-90,91,2):
                if free(x+dx,z+dz,w,d): F.append((abs(dx)+abs(dz),x+dx,z+dz,t,int(flat[int(x+dx-X0),int(z+dz-Z0)])))
    F.sort(); out=[]
    for f in F:
        if all(abs(f[1]-o[1])+abs(f[2]-o[2])>14 for o in out): out.append(f)
        if len(out)>5: break
    print(n,out)
