"""The streets for the cars that drive by themselves. Every route is a closed loop in the lane next to the pavement on the right, so the loops never cross.
python3 roads.py : writes src/shared/Routes.luau and checks that a car fits everywhere (out/city.json)."""
import math, json, sys, numpy as np
# corner points (x, z, radius). Right hand traffic: inside loops turn right, the long loop goes around both cities
R=8; T=15
ROUTES=[
 ('Tower',[(-121.5,-83,R),(121.5,-83,R),(121.5,89.5,R),(-121.5,89.5,R)]),
 ('Old Town',[(-121.5,-341.5,R),(121.5,-341.5,R),(121.5,-101,R),(-121.5,-101,R)]),
 ('Palm Lane',[(-121.5,-474,R),(121.5,-474,R),(121.5,-350.5,R),(-121.5,-350.5,R)]),
 ('Sky Needle',[(496.5,-83,R),(767.5,-83,R),(767.5,133.5,R),(496.5,133.5,R)]),
 ('Mall',[(496.5,-327.5,R),(767.5,-327.5,R),(767.5,-101,R),(496.5,-101,R)]),
 ('Stadium',[(496.5,-547.5,R),(767.5,-547.5,R),(767.5,-336.5,R),(496.5,-336.5,R)]),
 ('Big Loop',[(130.5,98.5,T),(130.5,-83,R),(487.5,-83,R),(487.5,142.5,T),(776.5,142.5,T),(776.5,-556.5,T),(487.5,-556.5,T),(487.5,-101,R),(130.5,-101,R),(130.5,-482,T),(-130.5,-482,T),(-130.5,98.5,T)]),
]
# traffic lights: where the front of a car stops (x, z), the way it drives, and the phase of the light
STOPS=[]
for x in(-1,1):
    for zc,hw,south in((-92,18,-46),(-346,12,-331)):
        STOPS+=[(x*126,south,(0,-1),0),(x*126,zc-hw-3,(0,1),0)]
    for z in(-92,-346): STOPS.append((x*111,z,(x,0),1))
STOPS+=[(159.5,-92,(-1,0),1)]
for x in(492,772): STOPS+=[(x,-52,(0,-1),0),(x,-132,(0,1),0)]
STOPS+=[(457.5,-92,(1,0),1),(526.5,-92,(-1,0),1),(737.5,-92,(1,0),1)]
HIGH={}                                                               # the height of the floor for the streets in the towns of the big world
import glob
for f_ in sorted(glob.glob('out/towns/*.json')):
    d_=json.load(open(f_)); STOPS+=[(x,z,tuple(w),ph) for x,z,w,ph in d_['stops']]
    for n_,p_ in d_['routes']: ROUTES.append((n_,[tuple(q) for q in p_])); HIGH[n_]=d_['y']
class Route:
    def __init__(s,name,pts):
        s.name=name; s.seg=[]; n=len(pts); P=[np.array(p[:2],float) for p in pts]; cut=[]
        for i in range(n):
            a,b,c=P[i-1],P[i],P[(i+1)%n]; u=(b-a)/np.linalg.norm(b-a); v=(c-b)/np.linalg.norm(c-b); r=pts[i][2]; cut.append((b-u*r,b+v*r,u,v,r))
        for i in range(n):
            e=cut[i-1][1]; q,w,u,v,r=cut[i]; L=np.linalg.norm(q-e); s.seg.append(('line',e,u,L)); turn=u[0]*v[1]-u[1]*v[0]; s.seg.append(('arc',q+v*r,(u,v),r*math.pi/2,r,turn))
        s.at=[0]
        for g in s.seg: s.at.append(s.at[-1]+g[3])
        s.length=s.at[-1]
    def pos(s,d):
        d%=s.length; i=max(0,np.searchsorted(s.at,d,'right')-1); g=s.seg[min(i,len(s.seg)-1)]; t=d-s.at[i]
        if g[0]=='line': return g[1]+g[2]*t,g[2]
        u,v=g[2]; a=t/g[4]; return g[1]-v*g[4]*math.cos(a)+u*g[4]*math.sin(a),u*math.cos(a)+v*math.sin(a)
    def car(s,d,wb=10.8):
        a,_=s.pos(d+wb/2); b,_=s.pos(d-wb/2); h=a-b; return (a+b)/2,h/np.linalg.norm(h)
    def stops(s):
        """(distance along the route, phase)"""
        o=[]
        for x,z,w,ph in STOPS:
            for i,g in enumerate(s.seg):
                if g[0]!='line' or g[2]@np.array(w)<.99: continue
                q=np.array([x,z],float)-g[1]; t=q@g[2]; off=abs(q[0]*g[2][1]-q[1]*g[2][0]); side=q[0]*g[2][1]-q[1]*g[2][0]
                if -2<t<g[3] and off<19: o.append((round(s.at[i]+t,2),ph))
        return sorted(set(o))
ALL=[Route(n,p) for n,p in ROUTES]
CARS={'Tower':2,'Old Town':3,'Palm Lane':2,'Sky Needle':2,'Mall':3,'Stadium':2,'Big Loop':8}
cars=lambda r:CARS.get(r.name) or max(2,round(r.length/420))
def write():
    f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
    o='--!strict\n-- DREAM CITY: the streets for the cars that drive by themselves. Made by roads.py.\n-- corners: x, z and how wide the turn is. stops: how far along the route the front of a car waits for a traffic light, and which light it is.\nreturn {\n'
    for r,(n,p) in zip(ALL,ROUTES): o+='\t{\n\t\tname = "%s",\n\t\ty = %s,\n\t\tcars = %d,\n\t\tcorners = { %s },\n\t\tstops = { %s },\n\t},\n'%(n,f(HIGH.get(n,0)),cars(r),', '.join('{ %s, %s, %s }'%tuple(map(f,q)) for q in p),', '.join('{ %s, %d }'%(f(a),b) for a,b in r.stops()))
    open('src/shared/Routes.luau','w').write(o+'}\n')
def check(P,w=8.4,L=17,wb=10.8,ignore=('Streets/Cars','DreamBay/Cars')):
    """drives a box along every route and tells what stands in the way"""
    S=[]
    for p in P:
        if p.get('nc')==1 and p.get('use')!='npc' or p.get('tr')==1 and p['n']!='Chassis' : continue
        e=np.abs(np.array(p['R']))@np.array(p['s'])/2; c=np.array(p['c'])
        if c[1]-e[1]>20: continue
        S.append((c[0]-e[0],c[0]+e[0],c[2]-e[2],c[2]+e[2],c[1]-e[1],c[1]+e[1],p))
    B=np.array([s[:6] for s in S]); hit={}
    for r in ALL:
        for d in np.arange(0,r.length,2.):
            c,h=r.car(d,wb); n=np.array([-h[1],h[0]]); near=np.nonzero((B[:,0]<c[0]+14)&(B[:,1]>c[0]-14)&(B[:,2]<c[1]+14)&(B[:,3]>c[1]-14)&(B[:,5]>HIGH.get(r.name,0)-.35)&(B[:,4]<HIGH.get(r.name,0)+9))[0]
            for i in near:
                x0,x1,z0,z1=B[i][:4]; m=np.array([(x0+x1)/2,(z0+z1)/2])-c; ex,ez=(x1-x0)/2,(z1-z0)/2
                if abs(m@h)<L/2+ex*abs(h[0])+ez*abs(h[1]) and abs(m@n)<w/2+ex*abs(n[0])+ez*abs(n[1]) and abs(m[0])<ex+L/2*abs(h[0])+w/2*abs(n[0]) and abs(m[1])<ez+L/2*abs(h[1])+w/2*abs(n[1]): hit.setdefault((r.name,S[i][6]['b'],S[i][6]['path'].split('/',1)[-1][:50],S[i][6]['n']),[]).append((round(float(d)),[round(float(v),1) for v in c]))
    return hit
def drive_in(P):
    """cars on their way, for the pictures of the city"""
    import kit
    T=json.load(open('out/traffic.json')); C=['#f2f2f0','#20242b','#8f969e','#a3262c','#2b4a7d','#c9ccd0','#5f6b58','#d9cdb6','#b9612f']; n=0
    for r,k in [(r,cars(r)) for r in ALL]:
        for i in range(k):
            inf=T['info'][(n*3+1)%len(T['info'])]; c,h=r.car(r.length*(i+.37)/k,inf['wheelbase']); Q=[[-h[1],0,-h[0]],[0,1,0],[h[0],0,-h[1]]]; col=C[(n*5+2)%len(C)]; n+=1
            for p in T['parts']:
                if p['path']!='TrafficCars/'+inf['name']: continue
                q=dict(p); m=kit.mv(Q,p['c']); q['c']=[m[0]+c[0],m[1]-.6+HIGH.get(r.name,0),m[2]+c[1]]; q['R']=kit.mm(Q,p['R']); q['path']='Traffic/Car#%d'%n; q['b']='Traffic'
                if p['n']=='Paint': q['hx']=col
                P.append(q)
if __name__=='__main__':
    write(); print({r.name:(round(r.length),r.stops()) for r in ALL}); H=check(json.load(open('out/city.json'))['parts']); print('in the way:',len(H))
    for k,v in list(H.items())[:40]: print(k,len(v),v[0])
