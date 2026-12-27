"""python3 roam.py : lets every animal walk to the edges of the place where it roams, looking every way, and lists what it walks through."""
import math,collections,numpy as np, routes as W
P,C,H,R,LO,HI=W.P,W.C,W.H,W.R,W.LO,W.HI
own=collections.defaultdict(list)
for i,p in enumerate(P):
    if p['b'] in('HappyPaws','YellowBeachHouse','BlueBeachHouse','BayVilla','SeaBreezeHotel','ThePier','TreasureIsland','DreamBay','DesertCamp') and p.get('tr')!=1: own[p['path']].append(i)
bad=0; seen=0
for k,p in enumerate(P):
    if p.get('use') not in('animal','pet') or 'Roam' not in p.get('ua',{}): continue
    seen+=1; L=[i for i in own[p['path']]]; roam=p['ua']['Roam']; home=C[k]; low=min(LO[i][1] for i in L)
    hits={}
    ways=[(0,0,0)] if roam==0 else [(roam*r*math.cos(a),roam*r*math.sin(a),h) for r in(.4,1) for a in np.arange(0,6.28,.785) for h in np.arange(0,6.28,.785)]
    e=max(np.linalg.norm((C[i]-home)*[1,0,1])+np.linalg.norm(H[i]) for i in L)+roam
    mine=set(L); cand={i for x in range(int((home[0]-e)//16),int((home[0]+e)//16)+1) for z in range(int((home[2]-e)//16),int((home[2]+e)//16)+1) for i in W.grid.get((x,z),())}
    cand=np.array([i for i in cand if i not in mine and LO[i][0]<home[0]+e and HI[i][0]>home[0]-e and LO[i][2]<home[2]+e and HI[i][2]>home[2]-e and HI[i][1]>low+.35 and LO[i][1]<max(HI[j][1] for j in L)-.05 and P[i].get('use') not in('animal','pet') and not P[i]['n'].startswith(('Animal','Leg','Fur','Wool','Feather','Mane','Shell'))],int)
    if not len(cand): continue
    lc=C[L]-home; lh=H[L]
    for x,z,h in ways:
        B=np.array([[math.cos(h),0,math.sin(h)],[0,1,0],[-math.sin(h),0,math.cos(h)]]); wc=lc@B.T+home+[x,.1,z]; wR=np.einsum('ij,njk->nik',B,R[L]); hit=W.sat(wc,lh,wR,C[cand],H[cand],R[cand],-.05)
        for a,b in zip(*np.nonzero(hit)):
            i=cand[b]
            if W.really(L[a],lh[a]-.05,wc[a],wR[a],i,0): hits[(P[i]['path'].split('/')[-1],P[i]['n'])]=hits.get((P[i]['path'].split('/')[-1],P[i]['n']),0)+1
    if hits: bad+=1; print(p['ua']['Kind'],p['ua']['Name'],'roam',roam,'at',[round(float(v),1) for v in home],dict(sorted(hits.items(),key=lambda t:-t[1])[:5]))
print('animals',seen,'that walk through something',bad)
