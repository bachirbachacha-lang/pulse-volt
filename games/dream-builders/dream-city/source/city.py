"""Puts every building on the map. out/map.json = where each one stands (read by the exporter), out/city.json = everything in one list (checks and pictures)."""
import json, sys
from kit import yaw, mm, mv, FACE
PL=[ # file, name on the map, x, z, way the front looks
 ('tower','Dream Tower',0,0,'F'),('school','Sunrise School',0,172,'F'),('office','Skyline Offices',-200,0,'R'),('rosehall','Rose Hall',168,0,'L'),
 ('supermarket','Fresh Basket',-212,-152,'R'),('drivethrough','Cloud Cup',-180,-244,'R'),('clinic','Sunny Clinic',180,-152,'L'),('firestation','Fire Station',180,-224,'L'),('patrol','City Patrol',176,-292,'L'),('cinema','Starlight Cinema',0,-256,'B'),
 ('coffeeshop','Bean and Dream',-60,-128,'R'),('bakery','Golden Crumb',-60,-162,'R'),('pizzeria','Slice of the Moon',-60,-195,'R'),('bookshop','Story Nook',-60,-228,'R'),
 ('clothes','Thread and Thimble',60,-127,'L'),('toyshop','Toy Rocket',60,-160,'L'),('florist','Petal Street',60,-192,'L'),('icecream','Scoops',60,-224,'L'),
 ('villa','Palm Villa',-72,-464,'F'),('courtyard','Courtyard House',0,-464,'F'),('family','Family House',72,-464,'F'),('cottage','Garden Cottage',-72,-492,'B'),('villa2','Garden Villa',0,-492,'B'),('cabin','Pine Cabin',72,-492,'B'),
 ('townrow','Town Houses',-144,-412,'R'),('family2','Brick House',144,-412,'L'),('streets','Streets',0,0,'F')]
SKIP=('TestGround',)
def main():
    st={}; P=[]; R=[]; M=[]; sw=0
    for f,n,x,z,w in PL:
        d=json.load(open(f'out/{f}.json')); st.update(d['styles']); Q=yaw(FACE[w]); t=(x,0,z); g=n.replace(' ','')
        go=[a+b for a,b in zip(mv(Q,[d['start'][0],0,d['start'][1]]),t)]; k=0
        for p in d['parts']:
            if p['n'] in SKIP: continue
            q=dict(p); q['c']=[round(a+b,4) for a,b in zip(mv(Q,p['c']),t)]; q['R']=[[round(v,6)+0.0 for v in r] for r in mm(Q,p['R'])]; q['path']=g+('/'+p['path'] if p['path'] else ''); q['b']=g
            if 'room' in q: q['room']+=sw; k=max(k,q['room'])
            P.append(q)
        sw=max(sw,k)
        for r in d['rooms']:
            a=mv(Q,[r['x'][0],0,r['z'][0]]); c=mv(Q,[r['x'][1],0,r['z'][1]]); R.append(dict(r,n=g+'/'+r['n'],x=sorted((a[0]+x,c[0]+x)),z=sorted((a[2]+z,c[2]+z))))
        M.append(dict(file=f,name=n,id=g,x=x,z=z,way=w,door=[round(go[0],2),round(go[2],2)],parts=sum(p['n'] not in SKIP for p in d['parts'])))
    json.dump(dict(styles=st,parts=P,rooms=R,start=[0,-60]),open('out/city.json','w')); json.dump(M,open('out/map.json','w'),indent=0)
    print('parts',len(P),'rooms',len(R),'seats',sum('seat' in p for p in P),'doors',sum('root' in p for p in P),'usable',sum('use' in p for p in P),'lamps',sum('light' in p for p in P)); return P
if __name__=='__main__': main()
