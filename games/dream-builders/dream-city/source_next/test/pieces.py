"""python3 test/pieces.py : the list of all tests on the pieces, one a line: <piece> <play|late|use> <story or Building:share/shares>"""
import json,collections,math
P=json.load(open('out/city.json'))['parts']; C=json.load(open('out/cuts.json')); U=collections.Counter(p['b'] for p in P if p.get('use') and p['use'] not in('trip',))
new=dict(fuel='fuelSunny fuelPine fuelBreeze',park='wonder wheel rideComet rideSkyDrop',peak='rideCableCar rideCableCar2 sledge',hills='boatsLake rideBalloonRide sledge',port='boatsPort boatsIsland ridePortFerry',souk='rideFlyingCarpet',speedway='speedway')
for k,v in new.items():
    for s in v.split(): print(k,'play',s,k if s=='sledge' else '')
old=dict(city='pool lifts two day home people school cars1 cars2 cars3 party cheat cheat2 weather_wet weather_dry folk fire camp boards',bay='lifts people cars1 cars2 cars3 rides airport animals mall sea slides sport claw bowling tickets boards folk rideSkyTrain rideDreamPlane rideSkyTour rideTourBoat rideLazyRiver rideCamelRide')
both={s for s in old['city'].split() if s in old['bay'].split()}
def use(k):
    for b in C[k]:
        if b=='WorldRides' or (b=='Streets' and k!='city') or not U[b]: continue
        n=max(1,math.ceil(U[b]/110)); [print(k,'use',f'{b}:{i+1}/{n}') for i in range(n)]
for k in('skyline','souk','valley','port','speedway','peak','hills','fuel','park'): use(k); [print(k,'play',s,k) for s in('people','lifts') if s=='people' or k=='skyline']
for k,v in old.items(): [print(k,'play',s,k if s in both else '') for s in v.split()]
for s in 'rides sea slides mall animals tickets sport'.split(): print('bay late',s)
print('city late party'); use('bay'); use('city')
