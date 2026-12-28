"""python3 edges.py <set>: places high up where a player can walk off an edge and fall deep (no rail, no wall, no glass)"""
import sys
sys.argv=[sys.argv[0],sys.argv[1]]
src=open('/home/user/dream-city/source/check.py').read()
exec(src[:src.index("at=collections.defaultdict(set)\nINROOM")])
DEEP=9.; bad={}
for i,j,y in seen:
    if y<7 or (i,j) in LIFTS: continue
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        u,v=i+a,j+b
        if not(0<=u<nx and 0<=v<nz): continue
        C=cols[u][v]
        if any(lo<y+4.6 and hi>y+.3 for lo,hi in C): continue          # something stands there
        under=max([hi for lo,hi in C if hi<=y+.3],default=-.1)
        if y-under>DEEP: bad.setdefault(round(float(y)),[]).append((round(X0+i*RES,1),round(Z0+j*RES,1),round(float(y-under))))
for y in sorted(bad):
    L=bad[y]
    if len(L)>2: print(NAME,'height',y,len(L),'open places, x',min(q[0] for q in L),max(q[0] for q in L),'z',min(q[1] for q in L),max(q[1] for q in L),'falls',max(q[2] for q in L),L[:2])
