"""Writes src/shared/Places.luau: the city map that the Map button and the travel script read."""
import json
P=json.load(open('out/city.json'))['parts']; M=json.load(open('out/map.json'))
SHORT={'Dream Tower':'TOWER','Sunrise School':'SCHOOL','Skyline Offices':'OFFICES','Rose Hall':'ROSE HALL','Fresh Basket':'MARKET','Cloud Cup':'CLOUD CUP','Sunny Clinic':'CLINIC','Fire Station':'FIRE','City Patrol':'PATROL','Starlight Cinema':'CINEMA',
'Bean and Dream':'COFFEE','Golden Crumb':'BAKERY','Slice of the Moon':'PIZZA','Story Nook':'BOOKS','Thread and Thimble':'CLOTHES','Toy Rocket':'TOYS','Petal Street':'FLOWERS','Scoops':'ICE CREAM','Palm Villa':'VILLA','Courtyard House':'HOUSE','Family House':'HOUSE','Garden Cottage':'COTTAGE','Garden Villa':'VILLA','Pine Cabin':'CABIN','Town Houses':'HOMES','Brick House':'HOUSE'}
COLOUR={'Dream Tower':'#f0c060','Sunrise School':'#ffb454','Skyline Offices':'#8fb8de','Rose Hall':'#f7b6c8','Starlight Cinema':'#c9a3e6','Sunny Clinic':'#a8e0d1','Fire Station':'#ff8a75','City Patrol':'#8fa9e8','Fresh Basket':'#a6d98c','Cloud Cup':'#cfe3f5'}
def hi(q): 
    e=[sum(abs(q['R'][i][j])*q['s'][j]/2 for j in range(3)) for i in range(3)]; return q['c'][0]-e[0],q['c'][0]+e[0],q['c'][2]-e[2],q['c'][2]+e[2]
L=[]
def line(name,short,x,z,dx,dz,b,c): L.append(f'\t\t{{ name = "{name}", short = "{short}", x = {x:g}, z = {z:g}, doorX = {dx:g}, doorZ = {dz:g}, x0 = {b[0]:g}, x1 = {b[1]:g}, z0 = {b[2]:g}, z1 = {b[3]:g}, colour = "{c}" }},')
for m in M:
    if m['file']=='streets': continue
    e=[hi(q) for q in P if q['b']==m['id'] and q['n'] in('OuterWall','Slab')]
    b=[round(f(v[i] for v in e)) for i,f in enumerate((min,max,min,max))]
    cx,cz=(b[0]+b[1])/2,(b[2]+b[3])/2
    line(m['name'],SHORT[m['name']],cx,cz,m['door'][0],m['door'][1],b,COLOUR.get(m['name'],'#ffd9a0' if -260<m['z']<-100 else '#f3e2c4'))
line('Old Town Square','SQUARE',0,-183,0,-122,(-28,28,-216,-150),'#e6d7bd')
line('Sunset Park','PARK',-215,206,-126,122,(-292,-150,232,296),'#8fce7a')
line('Sunny Fair','FAIR',220,206,126,122,(190,300,216,290),'#ffc9de')
G=[('Road','#6d7077'),('CarPark','#8b8e94'),('OldTownPaving','#dcd2c0'),('TownSquare','#cfc5b2')]
R=[]
for n,c in G:
    for q in P:
        if q['b']=='Streets' and q['n']==n:
            a=[round(v) for v in hi(q)]; R.append((n,a,c))
order={'OldTownPaving':0,'TownSquare':1,'CarPark':2,'Road':3}; R.sort(key=lambda r:order[r[0]])
ground=['\t\t{ x0 = -302, x1 = -106, z0 = 113, z1 = 304, colour = "#a5d68b" },','\t\t{ x0 = 106, x1 = 310, z0 = 113, z1 = 296, colour = "#b7dd96" },']
ground+=[f'\t\t{{ x0 = {a[0]}, x1 = {a[1]}, z0 = {a[2]}, z1 = {a[3]}, colour = "{c}" }},' for n,a,c in R]
for q in P:
    if q['n']=='PoolWater' and q['b']!='DreamTower':
        a=[round(v) for v in hi(q)]; ground.append(f'\t\t{{ x0 = {a[0]}, x1 = {a[1]}, z0 = {a[2]}, z1 = {a[3]}, colour = "#6cc4e6", round = true }},')
T='''--!strict
-- DREAM CITY: the city map. Made by places_lua.py from the real buildings, so the map and the city always agree.
-- x and z are studs in the world. door is the spot where a traveller arrives.
export type Place = { name: string, short: string, x: number, z: number, doorX: number, doorZ: number, x0: number, x1: number, z0: number, z1: number, colour: string }
export type Ground = { x0: number, x1: number, z0: number, z1: number, colour: string, round: boolean? }

return {
	edge = { x0 = -304, x1 = 312, z0 = -592, z1 = 304 },
	list = {
%s
	} :: { Place },
	ground = {
%s
	} :: { Ground },
}
'''%('\n'.join(L),'\n'.join(ground))
open('src/shared/Places.luau','w').write(T); print(len(L),'places',len(ground),'ground')
