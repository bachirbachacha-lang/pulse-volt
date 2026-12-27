"""python3 test/earth.py : is the land in the game the same as in the plan? Compares out/earth.txt (written by test/earth.luau) with out/world.npz and draws it"""
import numpy as np, sys; sys.path.insert(0,'.')
import world as w, world_view as v
from scipy import ndimage
q=np.load('out/world.npz'); r=np.loadtxt('out/earth.txt'); X,Z,h,k,g=r.T; n=int(round(len(X)**.5)); core=w.core(X,Z)
B=ndimage.spline_filter if False else None
soft=ndimage.convolve1d(ndimage.convolve1d(q['H'].astype(float),[.125,.75,.125],axis=0,mode='nearest'),[.125,.75,.125],axis=1,mode='nearest')   # what the soft curve makes of the points
plan=w.sample(soft,X,Z); d=h-plan; far=(core<=0)&~((X>=904)&(X<1700)&(Z>-1300)&(Z<1000)); road=(g==0)&far&(plan>-4)
print('places',len(X),'middle mistake',round(float(np.median(abs(d[far]))),3),'biggest',round(float(abs(d[far]).max()),2)); print('on roads and in towns: middle',round(float(np.median(abs(d[road]))),3),'biggest',round(float(abs(d[road]).max()),2),'of',int(road.sum()))
H=h.reshape(n,n); K=k.reshape(n,n).astype(int); im=v.picture(np.kron(H,np.ones((2,2)))[:513,:513],np.kron(K,np.ones((2,2),int))[:513,:513],2,False,mix=None); im.save('out/earth.png')
