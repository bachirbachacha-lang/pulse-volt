"""Writes src/shared/Places.luau: the map of both cities that the Map button, the travel script and the boats read."""
import json
P=json.load(open('out/city.json'))['parts']; M=json.load(open('out/map.json')); OFB={}
for q in P: OFB.setdefault(q['b'],[]).append(q)
from city import NOPLACE,REGIONS,UP
CITY=[('Dream City',(-304,312,-592,304)),('Dream Bay',(318,1478,-624,452))]   # name, x0,x1,z0,z1 of the picture
SEA=(975,3480,-3990,3990)                                                    # how far the boats go
SHORT={'Desert Camp':'CAMP','Dream Tower':'TOWER','Sunrise School':'SCHOOL','Skyline Offices':'OFFICES','Rose Hall':'ROSE HALL','Fresh Basket':'MARKET','Cloud Cup':'CLOUD CUP','Sunny Clinic':'CLINIC','Fire Station':'FIRE','City Patrol':'PATROL','Starlight Cinema':'CINEMA',
'Bean and Dream':'COFFEE','Golden Crumb':'BAKERY','Slice of the Moon':'PIZZA','Story Nook':'BOOKS','Thread and Thimble':'CLOTHES','Toy Rocket':'TOYS','Petal Street':'FLOWERS','Scoops':'ICE CREAM','Palm Villa':'VILLA','Courtyard House':'HOUSE','Family House':'HOUSE','Garden Cottage':'COTTAGE','Garden Villa':'VILLA','Pine Cabin':'CABIN','Town Houses':'HOMES','Brick House':'HOUSE',
'The Pier':'PIER','Boardwalk':'BOARDWALK','Lighthouse':'LIGHT','Treasure Island':'ISLAND','Dream Bay Airport':'AIRPORT','Bay Mall':'MALL','Sea Breeze Hotel':'HOTEL','Dream Bay Stadium':'STADIUM','Bay Karts':'KARTS','Splash Bay':'WATER PARK','Happy Paws':'ANIMALS','Sky Needle':'SKY NEEDLE','Dream Drive':'CARS','Blue Beach House':'HOUSE','Yellow Beach House':'HOUSE','Bay Villa':'VILLA','Bay Courtyard':'HOUSE','Bay Family House':'HOUSE'}
COLOUR={'Desert Camp':'#f0cf96','Dream Tower':'#f0c060','Sunrise School':'#ffb454','Skyline Offices':'#8fb8de','Rose Hall':'#f7b6c8','Starlight Cinema':'#c9a3e6','Sunny Clinic':'#a8e0d1','Fire Station':'#ff8a75','City Patrol':'#8fa9e8','Fresh Basket':'#a6d98c','Cloud Cup':'#cfe3f5',
'The Pier':'#d9b88a','Boardwalk':'#e3b57a','Lighthouse':'#ff8a75','Treasure Island':'#f3d98b','Dream Bay Airport':'#9fd0f0','Bay Mall':'#f7b6c8','Sea Breeze Hotel':'#ffd9a0','Dream Bay Stadium':'#a6d98c','Bay Karts':'#ff9f6b','Splash Bay':'#8fe0ea','Happy Paws':'#c6e08a','Sky Needle':'#c9a3e6','Dream Drive':'#8fa9e8','Bay Villa':'#f3e2c4','Bay Courtyard':'#f3e2c4','Bay Family House':'#f3e2c4','Blue Beach House':'#a9cdf0','Yellow Beach House':'#f7e08a'}
# places without outer walls: their square on the map
BOX={'Desert Camp':(-303,-243,-146,-74),'The Pier':(906,1186,-104,-28),'Boardwalk':(922,986,-80,343),'Lighthouse':(1186,1252,-125,-58),'Treasure Island':(1348,1466,-606,-514),'Dream Bay Stadium':(510,754,-534,-350),'Bay Karts':(330,474,-330,-150),'Splash Bay':(790,890,-50,120),'Happy Paws':(330,474,-62,150)}
# where you arrive, when the checking spot of the building lies on a road
DOOR={'Desert Camp':(-412,-117.5),'Scoops':(45,-226),'Splash Bay':(787,36),'Happy Paws':(476.6,44),'Sky Needle':(560,-70.5),'Boardwalk':(963,-16)}
def ext(q): return [(q['c'][i]-e,q['c'][i]+e) for i in range(3) for e in(sum(abs(q['R'][i][j])*q['s'][j]/2 for j in range(3)),)]
def hi(q): e=ext(q); return *e[0],*e[2]
CELL=32; HARD={}                                                             # the solid parts by squares of 32 studs, so a place only looks at what is close
for q in P:
    if q.get('nc')==1 or 'root' in q or q['n']=='Dune': continue
    e=ext(q)
    for i in range(int((e[0][0]-2)//CELL),int((e[0][1]+2)//CELL)+1):
        for j in range(int((e[2][0]-2)//CELL),int((e[2][1]+2)//CELL)+1): HARD.setdefault((i,j),[]).append((e,q))
def ground_at(x,z,base=0):
    """the height of the ground, and whether a person has room there"""
    near=HARD.get((int(x//CELL),int(z//CELL)),[])
    y=max([e[1][1] for e,q in near if e[0][0]<=x<=e[0][1] and e[2][0]<=z<=e[2][1] and base-6<e[1][1]<base+1.5] or [base-.32])
    bad=[(q['b'],q['n']) for e,q in near if e[0][0]<x+1.4 and e[0][1]>x-1.4 and e[2][0]<z+1.4 and e[2][1]>z-1.4 and e[1][1]>y+1 and e[1][0]<y+6]
    return y,bad
L=[]; warn=[]
def line(city,name,short,dx,dz,b,c,base=0):
    y,bad=ground_at(dx,dz,base)
    if bad: warn.append((name,bad))
    if abs(y+.1)<.02: y=0
    L.append(f'\t\t{{ city = {city}, name = "{name}", short = "{short}", x = {(b[0]+b[1])/2:g}, z = {(b[2]+b[3])/2:g}, doorX = {dx:g}, doorY = {y:.4g}, doorZ = {dz:g}, x0 = {b[0]:g}, x1 = {b[1]:g}, z0 = {b[2]:g}, z1 = {b[3]:g}, colour = "{c}" }},')
bay=False
def extra(n):
    if n==1:
        line(1,'Old Town Square','SQUARE',0,-122,(-28,28,-216,-150),'#e6d7bd'); line(1,'Sunset Park','PARK',-126,122,(-292,-150,232,296),'#8fce7a'); line(1,'Sunny Fair','FAIR',126,122,(190,300,216,290),'#ffc9de'); line(1,'Train to Dream Bay','TRAIN',268,-168,(228,308,-158,-136),'#b9e3dc')
    else:
        line(2,'Dream Bay Beach','BEACH',899,-292,(906,956,-420,-130),'#ffe7a8'); line(2,'Boat Harbour','BOATS',1047,-62,(1026,1080,-22,42),'#9fd0f0'); line(2,'Mall Station','TRAIN',632,-168.5,(592,672,-158,-136),'#b9e3dc'); line(2,'Pier Station','TRAIN',840,-168,(800,880,-158,-136),'#b9e3dc')
OF={q[1]:i for i,r in enumerate(REGIONS) for q in r.SETS}                                # which region of the big world a building belongs to
for m in M:
    if m['name'] in OF: continue
    if m['id'] in NOPLACE or m['file']=='streets':
        if m['file']=='bay': extra(1); bay=True
        continue
    n=m['name']; e=[hi(q) for q in OFB[m['id']] if q['n'] in('OuterWall','Slab')]
    b=BOX.get(n) or [round(f(v[i] for v in e)) for i,f in enumerate((min,max,min,max))]
    line(2 if bay else 1,n,SHORT[n],*DOOR.get(n,m['door']),b,COLOUR.get(n,'#ffd9a0' if -260<m['z']<-100 else '#f3e2c4'))
extra(2)
import os
for i,r in enumerate(REGIONS):
    k=3+i; g=r.REGION; CITY.append((g['name'],tuple(g['edge'])))
    for m in M:
        if OF.get(m['name'])!=i or m['id'] in NOPLACE: continue
        e=[hi(q) for q in OFB[m['id']] if q['n'] in('OuterWall','Slab','PodiumRoof')]; n=m['name']
        if not e and n not in getattr(r,'BOX',{}): e=[hi(q) for q in OFB[m['id']] if q.get('nc')!=1]; print('   no outer walls, its square comes from everything solid:',n)
        b=getattr(r,'BOX',{}).get(n) or [round(f(v[j] for v in e)) for j,f in enumerate((min,max,min,max))]
        line(k,n,r.SHORT[n],*getattr(r,'DOOR',{}).get(n,m['door']),b,getattr(r,'COLOUR',{}).get(n,'#f3e2c4'),g['y'] if n in getattr(r,'DOOR',{}) else UP[m['file']])
    f='out/towns/%s.json'%r.TOWN
    if os.path.exists(f):
        for n,short,x,z,b,c in json.load(open(f))['places']: line(k,n,short,x,z,b,c,g['y'])
G=[('Road','#6d7077'),('CarPark','#8b8e94'),('OldTownPaving','#dcd2c0'),('TownSquare','#cfc5b2'),('Promenade','#eadcc0'),('PierSquare','#dcd2c0'),('CitySquare','#dcd2c0'),('Apron','#b9bcc0'),('Runway','#5d6066'),('Taxiway','#8b8e94'),('AirportSquare','#dcd2c0'),('StadiumGround','#dcd2c0'),('Pontoon','#c9a878'),('PontoonArm','#c9a878'),('Plaza','#dcd2c0'),('ParkPath2','#e6d7bd'),('SoukStreet','#e0cda8'),('QuayFloor','#b9bcc0'),('ViewSquare','#dcd2c0')]
order={n:i for i,n in enumerate(('OldTownPaving','TownSquare','Promenade','PierSquare','CitySquare','AirportSquare','StadiumGround','CarPark','Apron','Taxiway','Runway','Plaza','ParkPath2','SoukStreet','QuayFloor','ViewSquare','Road','Pontoon','PontoonArm'))}
R=[]; TOWNS={r.SETS[0][1].replace(' ',''):3+i for i,r in enumerate(REGIONS)}
for n,c in G:
    for q in P:
        if (q['b'] in('Streets','DreamBay','DreamBayAirport','ThePier') or q['b'] in TOWNS) and q['n']==n: R.append((n,[round(v) for v in hi(q)],c,TOWNS.get(q['b'],0)))
R.sort(key=lambda r:order[r[0]])
ground=[(1,(-302,-106,113,304),'#a5d68b',0),(1,(106,310,113,296),'#b7dd96',0),(2,(952,1478,-624,452),'#5cbfdf',0),(2,(906,952,-624,452),'#f3e0b0',0)]
for i,r in enumerate(REGIONS):
    ground.append((3+i,tuple(r.REGION['edge']),r.REGION['ground'],0)); ground+=[(3+i,tuple(q),'#5cbfdf',0) for q in getattr(r,'WATER',())]
ground+=[(t or (2 if a[0]>=312 else 1),a,c,0) for n,a,c,t in R]
for q in P:
    if q['n']=='PoolWater' and q['b'] not in('DreamTower','SplashBay','HappyPaws','SeaBreezeHotel') and max(q['s'])<140 and q['c'][2]>-600 and q['c'][2]<450 and q['c'][0]>-310: a=[round(v) for v in hi(q)]; ground.append((2 if a[0]>=312 else 1,a,'#6cc4e6',1))
ground.append((1,(228,312,-133,-131),'#4aa59b',0)); ground.append((2,(318,885,-134,-130),'#4aa59b',0))
g=[f'\t\t{{ city = {k}, x0 = {a[0]}, x1 = {a[1]}, z0 = {a[2]}, z1 = {a[3]}, colour = "{c}"{", round = true" if r else ""} }},' for k,a,c,r in ground]
CC={'Dream City':'#f0c060','Dream Bay':'#8fe0ea',**{r.REGION['name']:r.REGION['colour'] for r in REGIONS}}
T='''--!strict
-- DREAM CITY: the map of all the towns. Made by places_lua.py from the real buildings, so the map and the city always agree.
-- x and z are studs in the world. door is the spot where a traveller arrives.
export type Edge = { x0: number, x1: number, z0: number, z1: number }
export type City = { name: string, colour: string, edge: Edge }
export type Place = { city: number, name: string, short: string, x: number, z: number, doorX: number, doorY: number, doorZ: number, x0: number, x1: number, z0: number, z1: number, colour: string }
export type Ground = { city: number, x0: number, x1: number, z0: number, z1: number, colour: string, round: boolean? }

return {
	cities = {
%s
	} :: { City },
	-- how far out the boats go
	sea = { x0 = %d, x1 = %d, z0 = %d, z1 = %d } :: Edge,
	list = {
%s
	} :: { Place },
	ground = {
%s
	} :: { Ground },
}
'''%('\n'.join(f'\t\t{{ name = "{n}", colour = "{CC[n]}", edge = {{ x0 = {e[0]}, x1 = {e[1]}, z0 = {e[2]}, z1 = {e[3]} }} }},' for n,e in CITY),*SEA,'\n'.join(L),'\n'.join(g))
open('src/shared/Places.luau','w').write(T); print(len(L),'places',len(g),'ground','NO ROOM' if warn else 'all doors free',warn)
