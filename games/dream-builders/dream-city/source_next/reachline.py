"""python3 reachline.py <set> x0 z0 x1 z1 : the levels along a line, + where a player gets, and the first parts that are in the way"""
import sys,io,contextlib,runpy
f=sys.argv[1]; a=[float(v) for v in sys.argv[2:6]]; sys.argv=['check.py',f]
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('check.py',run_name='line')
X0,Z0,RES,levels,seen,cols=[g[k] for k in('X0','Z0','RES','levels','seen','cols')]
S={}
for i,j,y in seen: S.setdefault((i,j),[]).append(round(float(y),1))
n=max(1,int(max(abs(a[2]-a[0]),abs(a[3]-a[1]))/RES))
for k in range(n+1):
    x=a[0]+(a[2]-a[0])*k/n; z=a[1]+(a[3]-a[1])*k/n; i=int((x-X0)/RES); j=int((z-Z0)/RES)
    if not(0<=i<len(cols) and 0<=j<len(cols[0])): continue
    L=[round(float(v),1) for v in levels(i,j)]; got=S.get((i,j),[])
    if not got or k%4==0: print(round(x,1),round(z,1),'levels',L[:8],'reached',got[:6],'solid',[(round(float(u),1),round(float(v),1)) for u,v in sorted(cols[i][j])][:7])
