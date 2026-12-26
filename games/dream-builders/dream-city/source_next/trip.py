"""Long rides (train, tour boat, plane, camels): the same sums as src/shared/RideMath.luau, so routes can be checked and drawn here.
A route is "x,y,z,speed[,wait]|..." measured from the TripCentre part. loop: ends where it started. back: goes there and back again."""
import math
def text(points): return '|'.join(','.join(f'{v:g}' for v in p) for p in points)
def spline(a,b,c,d,u):
    """a smooth curve from b to c (Catmull-Rom, centripetal, so it never makes loops)"""
    def k(t,p,q): return t+max(1e-4,math.dist(p,q))**.5
    t0=0; t1=k(t0,a,b); t2=k(t1,b,c); t3=k(t2,c,d); t=t1+(t2-t1)*u
    def mix(p,q,s,e): return [p[i]*(e-t)/(e-s)+q[i]*(t-s)/(e-s) for i in range(3)]
    A1,A2,A3=mix(a,b,t0,t1),mix(b,c,t1,t2),mix(c,d,t2,t3); B1,B2=mix(A1,A2,t0,t2),mix(A2,A3,t1,t3); return mix(B1,B2,t1,t2)
class Trip:
    def __init__(s,points,loop=False,back=False):
        P=[tuple(p[:3]) for p in points]; V=[p[3] for p in points]; W=[p[4] if len(p)>4 else 0 for p in points]
        if loop: P.append(P[0]); V.append(V[0]); W.append(0)
        n=len(P); s.pos=[P[0]]; s.far=[0.0]; mark=[0.0]
        for i in range(n-1):
            b,c=P[i],P[i+1]; a=P[i-1] if i>0 else (P[n-2] if loop else tuple(2*b[k]-c[k] for k in range(3))); d=P[i+2] if i+2<n else (P[1] if loop else tuple(2*c[k]-b[k] for k in range(3)))
            m=max(8,math.ceil(math.dist(b,c)/3))
            for j in range(1,m+1):
                q=spline(a,b,c,d,j/m); s.far.append(s.far[-1]+math.dist(s.pos[-1],q)); s.pos.append(tuple(q))
            mark.append(s.far[-1])
        s.length=mark[-1]; s.legs=[]; s.stops=[]; t=0; s.mark=mark
        for i in range(n):
            if W[i]>0: s.stops.append((mark[i],t,t+W[i])); t+=W[i]
            if i<n-1:
                L=mark[i+1]-mark[i]; T=2*L/max(2,V[i]+V[i+1]); s.legs.append((t,t+T,mark[i],V[i],(V[i+1]-V[i])/T)); t+=T
        s.half=t; s.back=back; s.period=2*t if back else t; s.loop=loop
    def studs(s,t):
        u=t%s.period
        if u>s.half: u=2*s.half-u
        for a,b,at,v,g in s.legs:
            if u<a: return at
            if u<b: d=u-a; return at+v*d+g*d*d/2
        return s.length
    def at(s,d):
        if s.loop: d%=s.length
        import bisect
        i=min(len(s.far)-2,max(0,bisect.bisect_right(s.far,d)-1)); f=(d-s.far[i])/max(1e-9,s.far[i+1]-s.far[i]); return [s.pos[i][k]+(s.pos[i+1][k]-s.pos[i][k])*f for k in range(3)]
    def look(s,d,e=3): a,b=s.at(d-e),s.at(d+e); L=max(1e-9,math.dist(a,b)); return [(b[k]-a[k])/L for k in range(3)]
    def soft(s,d):
        """the direction of the helicopter: a mix of short and long looks, so it turns softly"""
        x=z=0
        for e in(10,20,30,45): a,b=s.at(d-e),s.at(d+e); x+=(b[0]-a[0])/e; z+=(b[2]-a[2])/e
        L=math.hypot(x,z); return [x/L,0,z/L] if L>1e-3 else [0,0,-1]
    def flat(s,d):
        """the direction seen from above, also while a helicopter goes straight up"""
        for e in(6,12,24,40):
            a,b=s.at(d-e),s.at(d+e); x,z=b[0]-a[0],b[2]-a[2]; L=math.hypot(x,z)
            if L>e*.3: return [x/L,0,z/L]
        return [0,0,-1]
