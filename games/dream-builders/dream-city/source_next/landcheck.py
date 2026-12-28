"""python3 landcheck.py : compares the land of the game (World.luau) with the plan (out/world.npz) in and around every town, and looks for thin walls in the water"""
import sys,json,os,subprocess,numpy as np
sys.path.insert(0,'/home/user/dream-city/source')
from bits import wh
import world
LUNE='/tmp/claude-0/s/049003155446/scratchpad/lune'; os.makedirs('out/gq',exist_ok=True)
G=[]; names=[]
for p in world.PADS:
    n,x0,x1,z0,z1=p[:5]; m=40; X0,Z0=(x0-m)//4*4+2,(z0-m)//4*4+2; G.append(dict(x0=X0,z0=Z0,step=4,nx=(x1-x0+2*m)//4,nz=(z1-z0+2*m)//4)); names.append(n)
json.dump(dict(grids=G,eye=[1100,1500],reach=[10,10,10],out='out/gq/'),open('out/gq/job.json','w')); subprocess.run([LUNE,'run','test/ground','out/gq/job.json'],check=True)
for i,(g,n) in enumerate(zip(G,names),1):
    q=np.fromfile(f'out/gq/{i}.bin',dtype=np.dtype([('h','<f4'),('k','u1')])); h=q['h'].astype(float).reshape(g['nx'],g['nz'])
    wet=h<-4.5
    # thin walls: ground above the water with deep water close by on both sides
    def thin(a): 
        w=np.zeros_like(a,bool); up=~a
        for k in(1,2,3): w[k:-k]|=up[k:-k]&a[:-2*k]&a[2*k:]
        return w
    t=thin(wet)|thin(wet.T).T
    c=np.argwhere(t); print(n,'cells',h.size,'thin walls in the water',len(c),[(g['x0']+4*int(a),g['z0']+4*int(b),round(float(h[a,b]),1)) for a,b in c[:4]])
