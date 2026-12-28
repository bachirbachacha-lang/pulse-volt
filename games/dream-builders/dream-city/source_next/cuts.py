"""python3 cuts.py : which buildings belong together in the test pieces -> out/cuts.json (test/cut.luau makes the files)"""
import json,importlib,city
ID=lambda n:n.replace(' ','')
old=[ID(q[1]) for q in city.PL if q[0] not in('highway','horizon','rides') and q not in [r[:5] for r in city.BIGWORLD]]; k=old.index('DreamBay')
G={'city':old[:k],'bay':['Streets']+old[k:]}
R={m.SETS[0][1].replace(' ',''):[ID(s[1]) for s in m.SETS] for m in city.REGIONS}
def reg(*names): return [i for n in names for i in R[n]]
names=list(R); print({n:len(v) for n,v in R.items()})
if __name__=='__main__':
    want=dict(skyline=['SkylineStreets'],souk=['SouqStreets'],valley=['ValleyStreets','FarmLand'],port=['PortStreets','PalmIsland'],speedway=['RaceTrackandStands'],peak=['SnowVillage','MountainTop'],hills=['StarHill','LakeCamp','CanyonView','GrapeFarm'],fuel=['SunnyFuelStation','PineFuelStation','BreezeFuelStation'],park=['WonderPark'])
    left=[n for n in names if n not in [x for v in want.values() for x in v]]; print('in no piece:',left)
    for g,v in want.items(): G[g]=['Streets','WorldRides']+[i for n in v if n in R for i in R[n]]
    json.dump(G,open('out/cuts.json','w'),indent=0); print({k:len(v) for k,v in G.items()})
    I=json.load(open('out/parts/index.json'))['index']; A={'city':[],'bay':[]}
    for g,v in want.items():
        A[g]=[]
        for n in v:
            q=[I[i] for i in R[n] if i in I]; A[g].append([int(min(a[0][0] for a in q))-300,int(max(a[1][0] for a in q))+300,int(min(a[0][2] for a in q))-300,int(max(a[1][2] for a in q))+300])
    json.dump(A,open('out/cuts_area.json','w'),indent=0); print({k:len(v) for k,v in A.items()})
