"""Puts every building on the map. out/map.json = where each one stands (read by the exporter), out/city.json = everything in one list (checks and pictures)."""
import json, sys, land
from kit import yaw, mm, mv, FACE
PL=[ # file, name on the map, x, z, way the front looks
 ('tower','Dream Tower',0,0,'F'),('school','Sunrise School',0,172,'F'),('office','Skyline Offices',-200,0,'R'),('rosehall','Rose Hall',168,0,'L'),
 ('supermarket','Fresh Basket',-212,-152,'R'),('drivethrough','Cloud Cup',-180,-244,'R'),('clinic','Sunny Clinic',180,-152,'L'),('firestation','Fire Station',180,-224,'L'),('patrol','City Patrol',176,-292,'L'),('cinema','Starlight Cinema',0,-256,'B'),
 ('coffeeshop','Bean and Dream',-60,-128,'R'),('bakery','Golden Crumb',-60,-162,'R'),('pizzeria','Slice of the Moon',-60,-195,'R'),('bookshop','Story Nook',-60,-228,'R'),
 ('clothes','Thread and Thimble',60,-127,'L'),('toyshop','Toy Rocket',60,-160,'L'),('florist','Petal Street',60,-192,'L'),('icecream','Scoops',60,-224,'L'),
 ('villa','Palm Villa',-72,-464,'F'),('courtyard','Courtyard House',0,-464,'F'),('family','Family House',72,-464,'F'),('cottage','Garden Cottage',-72,-492,'B'),('villa2','Garden Villa',0,-492,'B'),('cabin','Pine Cabin',72,-492,'B'),
 ('townrow','Town Houses',-144,-412,'R'),('family2','Brick House',144,-412,'L'),('camp','Desert Camp',-470,-120,'F'),('streets','Streets',0,0,'F'),
 # the second city by the sea
 ('bay','Dream Bay',0,0,'F'),('train','Sky Train Line',0,0,'F'),('bayrides','Bay Rides',0,0,'F'),('pier','The Pier',0,0,'F'),('boardwalk','Boardwalk',0,0,'F'),('lighthouse','Lighthouse',1216,-92,'L'),('island','Treasure Island',1420,-560,'F'),
 ('airport','Dream Bay Airport',600,178,'F'),('mall','Bay Mall',632,-162,'B'),('hotel','Sea Breeze Hotel',804,-256,'L'),('stadium','Dream Bay Stadium',632,-442,'F'),('karts','Bay Karts',402,-240,'F'),('waterpark','Splash Bay',840,36,'F'),('animalpark','Happy Paws',400,44,'F'),
 ('needle','Sky Needle',560,-25,'F'),('showroom','Dream Drive',706,-25,'F'),('beachhouse','Blue Beach House',790,-420,'L'),('beachhouse2','Yellow Beach House',790,-500,'L'),('bayvilla','Bay Villa',552,120,'B'),('baycourt','Bay Courtyard',632,120,'B'),('bayfamily','Bay Family House',713,120,'B'),
 # the big world around them
 ('highway','Highways',0,0,'F'),('horizon','Horizon',0,0,'F'),('rides','WorldRides',0,0,'F')]
# the towns of the big world. Every module has its list of sets (SETS: file, name, x, z, way, height of the floor) and says what its region is called (REGION)
import importlib
TOWNFILES=('skycity','souk','valley','port','speedway','peak','hills','fuel','wonder','isle')
REGIONS=[r for m in TOWNFILES for r in getattr(importlib.import_module(m),'REGIONS',[importlib.import_module(m)])]
BIGWORLD=[q for m in REGIONS for q in m.SETS]
PL+=[q[:5] for q in BIGWORLD]
STREETS=[m.SETS[0][1].replace(' ','') for m in REGIONS]                    # the first set of every town is its ground
OUTSIDE=('Streets','DreamBay','Highways','Horizon',*STREETS)                       # ground and street things, not buildings
NOPLACE=('Streets','DreamBay','SkyTrainLine','BayRides','WorldRides','Highways','Horizon',*STREETS)   # nothing you travel to
UP={'island':-4,'camp':-.3,**{q[0]:q[5] for q in BIGWORLD}}                                     # stands at sea level
SKIP=('TestGround',)
WET=('Road','Pavement','CarPark','Forecourt','ParkPath','FairPath','OldTownPaving','TownSquare','Promenade','PierSquare','CitySquare','Court','PlayGround','BandstandSquare','BeachPath','Driveway','Terrace','Plaza','StadiumGround','MallSquare','AirportSquare','NeedleGround','Apron','Runway','Taxiway','Track','KartPaddock','PierDeck','ParkFloor','Foundation','ParkPath2','QuayFloor','SoukStreet','BoardwalkDeck')
def ground(p,base=0):
    """what the scripts must know about the ground: the pieces that get real ground on top, and the ones that get wet in the rain"""
    top=p['c'][1]+p['s'][1]/2-base; w='lawn' if land.is_lawn(p) else 'desert' if p['n']=='Sand' and p['s'][0]*p['s'][2]>4000 else 'beach' if p['n'] in('BeachSand','BeachSlope') else None
    if w and 'tag' not in p and 'use' not in p: p['tag']='DreamGround'; p['ua']=dict(p.get('ua') or {},Ground=w)
    if p['n'] in WET and p['sh']=='Block' and p['s'][0]*p['s'][2]>30 and top<3 and p['s'][1]<6 and p['R'][1][1]>.99: p['wet']=1
def main():
    st={}; P=[]; R=[]; M=[]; sw=0
    for f,n,x,z,w in PL:
        d=json.load(open(f'out/{f}.json')); st.update(d['styles']); Q=yaw(FACE[w]); t=(x,UP.get(f,0),z); g=n.replace(' ','')
        go=[a+b for a,b in zip(mv(Q,[d['start'][0],0,d['start'][1]]),t)]; k=0
        for p in d['parts']:
            if p['n'] in SKIP: continue
            q=dict(p); q['c']=[round(a+b,4) for a,b in zip(mv(Q,p['c']),t)]; q['R']=[[round(v,6)+0.0 for v in r] for r in mm(Q,p['R'])]; q['path']=g+('/'+p['path'] if p['path'] else ''); q['b']=g
            if 'room' in q: q['room']+=sw; k=max(k,q['room'])
            ground(q,UP.get(f,0)); P.append(q)
        sw=max(sw,k)
        for r in d['rooms']:
            a=mv(Q,[r['x'][0],0,r['z'][0]]); c=mv(Q,[r['x'][1],0,r['z'][1]]); R.append(dict(r,n=g+'/'+r['n'],y=r['y']+t[1],x=sorted((a[0]+x,c[0]+x)),z=sorted((a[2]+z,c[2]+z))))
        M.append(dict(file=f,name=n,id=g,x=x,z=z,way=w,door=[round(go[0],2),round(go[2],2)],parts=sum(p['n'] not in SKIP for p in d['parts'])))
    json.dump(dict(styles=st,parts=P,rooms=R,start=[0,-60]),open('out/city.json','w')); json.dump(M,open('out/map.json','w'),indent=0)
    # one file for each building, so a picture only has to read what it sees
    import os,shutil,numpy as np; shutil.rmtree('out/parts',ignore_errors=True); os.makedirs('out/parts'); G={}; I={}
    for p in P: G.setdefault(p['b'],[]).append(p)
    for g,L in G.items():
        c=np.array([p['c'] for p in L]); e=(np.abs(np.array([p['R'] for p in L]))@np.array([p['s'] for p in L])[:,:,None])[:,:,0]/2; I[g]=[(c-e).min(0).tolist(),(c+e).max(0).tolist(),len(L)]; json.dump(L,open(f'out/parts/{g}.json','w'))
    json.dump(dict(styles=st,index=I),open('out/parts/index.json','w'))
    print('parts',len(P),'rooms',len(R),'seats',sum('seat' in p for p in P),'doors',sum('root' in p for p in P),'usable',sum('use' in p for p in P),'lamps',sum('light' in p for p in P)); return P
if __name__=='__main__': main()
