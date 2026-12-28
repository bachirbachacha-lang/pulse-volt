"""The big world: highways, bridges, guard rails, signs and lamps between the towns. World coordinates. The ways come from world.py (out/world.json), so the ground in the game fits them exactly."""
from common import *
import world as W_, numpy as np, json, math, random
from kit import yaw, tint, unit
from roadside import roadsign
LABEL={'SkylineCity':'Skyline City','OldTown':'Amber Souq','DreamPort':'Dream Port','Speedway':'Speedway','Village':'Green Valley','Farm':'Sunny Farm','WonderPark':'Wonder Park','SkiBase':'Dream Peak','Observatory':'Star Hill','LakeCamp':'Blue Lake','CanyonView':'Red Canyon','Vineyard':'Grape Hill','city':'Dream City'}
def turn_to(dx,dz): return math.degrees(math.atan2(-dx,-dz))          # the front of a thing looks this way
def km(d): return '%.1f km'%max(.1,d/1800)
class Way:
    """one road: points, how far along they are, which way it runs there, how wide it is"""
    def __init__(s,r):
        s.name,s.w,s.P,s.bridge,s.ends=r['name'],r['w'],[tuple(p) for p in r['P']],r['bridge'],r['ends']; s.hold=r.get('hold',[0,0]); s.a=[0]
        for p,q in zip(s.P,s.P[1:]): s.a.append(s.a[-1]+math.hypot(q[0]-p[0],q[2]-p[2]))
        s.T=s.a[-1]; s.drive='Drive' in s.name; s.small=s.w<40; s.joins=[]
        s.dir=[]
        for i in range(len(s.P)):
            p,q=s.P[max(i-1,0)],s.P[min(i+1,len(s.P)-1)]; L=math.hypot(q[0]-p[0],q[2]-p[2]); s.dir.append(((q[0]-p[0])/L,(q[2]-p[2])/L))
    def town(s,k): return s.ends[k] in PAD or s.ends[k]=='city'
    def half(s,a):
        if s.drive: return 12.
        h=s.w/2
        for k,d in((0,a),(1,s.T-a)):
            if s.town(k): t=min(1,max(0,(d-8)/72)); h=min(h,12+(s.w/2-12)*t*t*(3-2*t))
        return h
    def at(s,a):
        a=min(max(a,0),s.T); i=min(max(int(np.searchsorted(s.a,a,'right'))-1,0),len(s.P)-2); t=(a-s.a[i])/(s.a[i+1]-s.a[i]); p,q=s.P[i],s.P[i+1]; d=[(1-t)*u+t*v for u,v in zip(s.dir[i],s.dir[i+1])]; L=math.hypot(*d); return tuple((1-t)*u+t*v for u,v in zip(p,q)),(d[0]/L,d[1]/L)
def load():
    global H,PAD,WAYS
    d=json.load(open('out/world.json')); PAD=d['pads']; H=np.load('out/world.npz')['H'].astype(float); WAYS=[Way(r) for r in d['roads']]; by={w.name:w for w in WAYS}
    for w in WAYS:                                                      # where roads meet
        for k in(0,1):
            if w.town(k): continue
            m=by[w.ends[k]]; p=w.P[0 if k==0 else -1]; i=min(range(len(m.P)),key=lambda i:math.hypot(m.P[i][0]-p[0],m.P[i][2]-p[2])); m.joins.append((m.a[i],w,k))
    for w in WAYS: w.joins.sort(key=lambda j:j[0])
    return WAYS
def ground(x,z): return float(W_.sample(H,[x],[z])[0])
def side(d): return (-d[1],d[0])                                        # to the right of the way
def cuts(w):
    """the road in pieces that are as long as they can be: straight and even ones are up to 64 studs long"""
    P,a=w.P,w.a; tight=[0,w.T]+[j[0] for j in w.joins]; out=[]; i=0
    def fits(i,j):
        if a[j]-a[i]>66 or len(set(w.bridge[i:j+1]))>1: return False
        if any(a[i]<t+(90 if t in(0,w.T) else 44) and a[j]>t-(90 if t in(0,w.T) else 44) for t in tight): return False
        p,q=P[i],P[j]
        for k in range(i+1,j):
            t=(a[k]-a[i])/(a[j]-a[i]); 
            if math.hypot(P[k][0]-p[0]-t*(q[0]-p[0]),P[k][2]-p[2]-t*(q[2]-p[2]))>.3 or abs(P[k][1]-p[1]-t*(q[1]-p[1]))>.07: return False
        return True
    while i<len(P)-1:
        j=i+1
        while j+1<len(P) and fits(i,j+1): j+=1
        out.append((i,j)); i=j
    return out
def strip(b,p,q,off,wide,up,st,name,over=0,thick=.05,**k):
    """a flat strip on the road from p to q, off to the right, `up` above it"""
    dx,dz=q[0]-p[0],q[2]-p[2]; L=math.hypot(dx,dz); dx/=L; dz/=L; r=(-dz,dx); sl=(q[1]-p[1])/L; A=(p[0]+r[0]*off-dx*over,p[1]+up-sl*over,p[2]+r[1]*off-dz*over); B=(q[0]+r[0]*off+dx*over,q[1]+up+sl*over,q[2]+r[1]*off+dz*over)
    n=(-sl*dx/math.hypot(1,sl),1/math.hypot(1,sl),-sl*dz/math.hypot(1,sl)); A=[u-thick/2*v for u,v in zip(A,n)]; B=[u-thick/2*v for u,v in zip(B,n)]
    return b.beam(A,B,wide,thick,st,name,**k)
def mouth(w,a,sd):
    """is there an opening for another road on this side. A lane that leaves at a slant needs a longer one, further along"""
    for t,o,k in w.joins:
        d=o.at(24)[1] if k==0 else tuple(-v for v in o.at(o.T-24)[1]); u=w.at(t)[1]; r=side(u); sn=d[0]*r[0]+d[1]*r[1]; cs=d[0]*u[0]+d[1]*u[1]; s_=1 if sn>0 else -1; sn=max(.45,abs(sn))
        if s_==sd and abs(a-t-w.half(t)*cs/sn)<(o.half(30) if not o.drive else 15)/sn+12: return True
    return False
def surface(b,w):
    C=cuts(w); n=len(C); line='line'
    for c,(i,j) in enumerate(C):
        p,q=w.P[i],w.P[j]; L=w.a[j]-w.a[i]; u=((q[0]-p[0])/L,(q[2]-p[2])/L); ext=.04
        for k in(c-1,c+1):
            if 0<=k<n: a,z=w.P[C[k][0]],w.P[C[k][1]]; M=math.hypot(z[0]-a[0],z[2]-a[2]); v=((z[0]-a[0])/M,(z[2]-a[2])/M); ext=max(ext,math.tan(math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1])))/2))
        h0,h1=w.half(w.a[i]),w.half(w.a[j]); lo=min(h0,h1); up=(-.05 if (not w.town(0) and w.a[i]<max(30,w.hold[0]) or not w.town(1) and w.a[j]>w.T-max(30,w.hold[1])) else 0)-(.015 if c%2 else 0)
        strip(b,p,q,0,2*lo,up,'asphalt','Road',ext*lo,1.)
        if abs(h0-h1)>.1:                                               # it gets wider: a flat wedge on both sides
            r=side(u)
            for s_ in(-1,1):
                g=lambda P_,h:(P_[0]+r[0]*h*s_,P_[1]+up,P_[2]+r[1]*h*s_); A,B=(g(p,lo),g(q,lo)); T=g(p,h0) if h0>h1 else g(q,h1); f=b.tri(A,B,T,'asphalt',1.,'Road',nc=0); n_=f[0]
                top=max(e['c'][1] for e in f); [e['c'].__setitem__(1,round(e['c'][1]+(p[1]+q[1])/2+up-.5-top,4)) for e in f]
        if not w.bridge[i]:                                             # gravel next to the road, it goes down into the land
            for s_ in(-1,1):
                m=(w.a[i]+w.a[j])/2; h=max(h0,h1)
                if mouth(w,m,s_) or (not w.town(0) and w.a[i]<max(w.joinhalf0,w.hold[0]-14)) or (not w.town(1) and w.a[j]>w.T-max(w.joinhalf1,w.hold[1]-14)): continue
                sh(b,p,q,s_,h,up,ext)
    # where the road comes to a town at a slant, a piece goes on under the first street, so there is no gap on one side
    for k in(0,1):
        if w.ends[k] not in PAD: continue
        q=PAD[w.ends[k]]; E=w.P[0 if k==0 else -1]; d=w.dir[0 if k==0 else -1]; d=(-d[0],-d[1]) if k==0 else d; gx=min(abs(E[0]-q[0]),abs(E[0]-q[1])); gz=min(abs(E[2]-q[2]),abs(E[2]-q[3])); c,s_=(abs(d[0]),abs(d[1])) if gx<gz else (abs(d[1]),abs(d[0])); h=w.half(0 if k==0 else w.T); g=h*s_/max(.3,c)
        if g>.5: strip(b,E,(E[0]+d[0]*(g+1),E[1],E[2]+d[1]*(g+1)),0,2*h,-.07,'asphalt','Road',.3,1.)
    # lines
    big=not w.small; e0=8 if w.town(0) else max(w.joinhalf0+3,w.hold[0]-11) if not w.drive else w.joinhalf0+3; e1=w.T-8 if w.town(1) else w.T-max(w.joinhalf1+3,w.hold[1]-11)
    for c,(i,j) in enumerate(C):
        a0,a1=max(w.a[i],e0),min(w.a[j],e1)
        if a1-a0<1: continue
        f=lambda a:tuple(u+(v-u)*(a-w.a[i])/(w.a[j]-w.a[i]) for u,v in zip(w.P[i],w.P[j])); p,q=f(a0),f(a1); h=min(w.half(a0),w.half(a1)); Y=.03
        for s_ in(-1,1):
            if not mouth(w,(a0+a1)/2,s_): strip(b,p,q,s_*(h-(2. if big else 1.4)),.4,Y,line,'RoadLine',.05,nc=1,noq=1)
        if any(abs((a0+a1)/2-t)<27 for t,_,_ in w.joins): continue
        if big and h>20: [strip(b,p,q,s_*.42,.34,Y,'yellow','RoadLine',.05,nc=1,noq=1,hx='#d9b24a') for s_ in(-1,1)]
        L=a1-a0; k=max(1,round(L/16)); g=L/k
        for m in range(k):
            A,B=f(a0+g*(m+.25)),f(a0+g*(m+.75))
            if big and h>20: [strip(b,A,B,s_*10.4,.34,Y,line,'RoadLine',nc=1,noq=1) for s_ in(-1,1)]
            elif not(big and h>20): strip(b,A,B,0,.34,Y,line,'RoadLine',nc=1,noq=1)
def sh(b,p,q,s_,h,up,ext):
    dx,dz=q[0]-p[0],q[2]-p[2]; L=math.hypot(dx,dz); dx/=L; dz/=L; r=(-dz*s_,dx*s_); wd=4.6; dr=.95
    A=(p[0]+r[0]*(h+wd/2-.3)-dx*ext*h,p[1]+up-.03-dr/2-.1,p[2]+r[1]*(h+wd/2-.3)-dz*ext*h); B=(q[0]+r[0]*(h+wd/2-.3)+dx*ext*h,q[1]+up-.03-dr/2-.1,q[2]+r[1]*(h+wd/2-.3)+dz*ext*h)
    n=unit([r[0]*dr/wd,1,r[1]*dr/wd]); b.beam(A,B,wd,.2,'sandstone','RoadShoulder',up=tuple(n),hx='#a99c86',mat='Ground')
def corners(b,w):
    """round corners where this road meets another one"""
    for k in(0,1):
        if w.town(k): continue
        m=next(o for o in WAYS if o.name==w.ends[k]); t=next(j[0] for j in m.joins if j[1] is w and j[2]==k); P0,dm=m.at(t); hm=m.half(t); hw=w.half(30); d=w.at(24)[1] if k==0 else w.at(w.T-24)[1]; d=d if k==0 else (-d[0],-d[1]); r=side(dm); s_=1 if d[0]*r[0]+d[1]*r[1]>0 else -1
        for e in(-1,1):                                                 # the two corners, before and behind
            u=(dm[0]*e,dm[1]*e); ed=side(d); o_=1 if ed[0]*u[0]+ed[1]*u[1]>0 else -1; E=(P0[0]+ed[0]*o_*hw,P0[2]+ed[1]*o_*hw); base=(P0[0]+r[0]*s_*hm,P0[2]+r[1]*s_*hm)
            det=dm[0]*(-d[1])-dm[1]*(-d[0]); x=((E[0]-base[0])*(-d[1])-(E[1]-base[1])*(-d[0]))/det; C=(base[0]+dm[0]*x,base[1]+dm[1]*x); c_=max(-1,min(1,u[0]*d[0]+u[1]*d[1])); phi=math.acos(c_); R=15.; tl=R/math.tan(phi/2)
            if tl>26: R*=26/tl; tl=26
            bis=unit([u[0]+d[0],0,u[1]+d[1]]); O=(C[0]+bis[0]*R/math.sin(phi/2),C[1]+bis[2]*R/math.sin(phi/2)); T1=(C[0]+u[0]*tl,C[1]+u[1]*tl); T2=(C[0]+d[0]*tl,C[1]+d[1]*tl); a1=math.atan2(T1[1]-O[1],T1[0]-O[0]); a2=math.atan2(T2[1]-O[1],T2[0]-O[0]); da=(a2-a1+math.pi)%(2*math.pi)-math.pi; K=4; A=[(O[0]+R*math.cos(a1+da*i/K),O[1]+R*math.sin(a1+da*i/K)) for i in range(K+1)]
            y1=m.at(t+x+e*tl)[0][1]; yc=m.at(t+x)[0][1]; sc=max(0,(C[0]-P0[0])*d[0]+(C[1]-P0[2])*d[1])+tl; y2=(w.at(sc) if k==0 else w.at(w.T-sc))[0][1]
            for i in range(K):
                p,q=A[i],A[i+1]; yp,yq=y1+(y2-y1)*i/K,y1+(y2-y1)*(i+1)/K
                f=b.tri((C[0],yc-.02,C[1]),(p[0],yp-.02,p[1]),(q[0],yq-.02,q[1]),'asphalt',1.,'Road',nc=0); [z['c'].__setitem__(1,round(z['c'][1]+drop(z),4)) for z in f]
def drop(z):
    """a tri is built around its plane; the road must lie under it: half its thickness down, whichever way it was turned"""
    return -.5*abs(z['R'][1][0])
def rails(b,w):
    """guard rails where the land falls away, walls on the bridges"""
    for s_ in(-1,1):
        need=[]
        for i,p in enumerate(w.P):
            r=side(w.dir[i]); h=w.half(w.a[i]); low=min(ground(p[0]+r[0]*s_*o,p[2]+r[1]*s_*o) for o in(h+14,h+24)); open_=mouth(w,w.a[i],s_) or w.a[i]<(34 if w.town(0) else w.joinhalf0+16) or w.a[i]>w.T-(34 if w.town(1) else w.joinhalf1+16); need.append(0 if open_ else 2 if w.bridge[i] else 1 if p[1]-low>5.5 else 0)
        for i in range(1,len(need)-1):
            if need[i]==0 and need[i-1] and need[i+1] and not mouth(w,w.a[i],s_): need[i]=1
        for i in range(len(w.P)-1):
            k=2 if need[i]==2 and need[i+1]==2 else 1 if need[i] and need[i+1] else 0
            if not k: continue
            p,q=w.P[i],w.P[i+1]; r0,r1=side(w.dir[i]),side(w.dir[i+1]); h0,h1=w.half(w.a[i]),w.half(w.a[i+1]); o=1.1 if k==2 else 1.6; f=lambda P_,r,h,y:(P_[0]+r[0]*s_*(h+o),P_[1]+y,P_[2]+r[1]*s_*(h+o))
            if k==2: b.beam(f(p,r0,h0,.9),f(q,r1,h1,.9),1.2,2.6,'concrete','BridgeWall'); b.beam(f(p,r0,h0,3.1),f(q,r1,h1,3.1),.3,.3,'zinc','BridgeRail',nc=1); a=f(p,r0,h0,0); b.box(a[0]-.14,a[0]+.14,a[1]+2.1,a[1]+3.1,a[2]-.14,a[2]+.14,'zinc','RailPost',nc=1)
            else: b.beam(f(p,r0,h0,2.1),f(q,r1,h1,2.1),.22,1.15,'zinc','GuardRail'); b.beam(f(p,r0,h0-.16,2.1),f(q,r1,h1-.16,2.1),.12,.34,'zinc_dark','GuardRailFold',nc=1,noq=1); a=f(p,r0,h0+.2,0); b.box(a[0]-.2,a[0]+.2,a[1]-1.2,a[1]+2.5,a[2]-.2,a[2]+.2,'zinc_dark','RailPost',nc=1)
def bridges(b,w):
    i=0; n=len(w.P)
    while i<n-1:
        if not(w.bridge[i] and w.bridge[i+1]): i+=1; continue
        j=i
        while j+1<n and w.bridge[j+1]: j+=1
        with b.group('Bridge'):
            for k in range(i,j):
                p,q=w.P[k],w.P[k+1]; h=w.half(w.a[k]); strip(b,p,q,0,2*h+3.4,-.98,'concrete','BridgeDeck',.6,1.3)
                for s_ in(-1,1): strip(b,p,q,s_*(h-4),2.4,-2.2,'concrete','BridgeGirder',.3,3.2)
            m=max(1,round((w.a[j]-w.a[i])/56))
            for k in range(m+1):
                (x,y,z),d=w.at(w.a[i]+(w.a[j]-w.a[i])*k/m); h=w.half(w.a[i]); g=ground(x,z); t=turn_to(*d)
                if y-g<7: 
                    with b.at(x,y,z,turn=t): b.box(-h-1.6,h+1.6,-9,-2.2,-2,2,'stone_dark','BridgeEnd')
                    continue
                with b.at(x,y,z,turn=t):
                    b.box(-h-1.2,h+1.2,-8.2,-5.4,-2.6,2.6,'concrete','PierCap')
                    for s_ in(-1,1): c=s_*(h-5); lo=min(ground(x+side(d)[0]*c,z+side(d)[1]*c),g)-y-8; b.cyl(c,(lo-8.2)/2,0,5.2,-8.2-lo,'concrete',name='Pier'); 
        i=j+1
def highlamp(b,h=26,arm=9):
    """tall street lamp for the highway"""
    n=dict(nc=1)
    with b.group('HighwayLamp'):
        b.cyl(0,.5,0,1.5,1.2,'concrete',name='Foot',**n); b.cyl(0,h*.3,0,.56,h*.6,'zinc',name='Pole',**n); b.cyl(0,h*.76,0,.42,h*.4,'zinc',name='Pole',**n); b.rod((0,h-1.4,0),(0,h+.3,-3),.26,'zinc','Arm',**n); b.rod((0,h+.3,-3),(0,h+.5,-arm+1),.26,'zinc','Arm',**n)
        b.box(-.6,.6,h+.3,h+.65,-arm-1.4,-arm+1.4,'zinc_dark','LampHead',**n); b.box(-.5,.5,h+.2,h+.3,-arm-1.2,-arm+1.2,'neon_white','StreetLight',nc=1,light=[60,1.6],tag='DreamNight')
def lamps(b,w):
    L=[]
    for k in(0,1):
        if w.town(k) and not w.drive: L+=[(12+k_*62) if k==0 else w.T-12-k_*62 for k_ in range(5)]
    for t,o,_ in w.joins: L+=[t-44,t+44]
    i=0
    while i<len(w.P):                                                   # bridges are lit from one end to the other
        if w.bridge[i]:
            j=i
            while j+1<len(w.P) and w.bridge[j+1]: j+=1
            m=max(1,round((w.a[j]-w.a[i])/84)); L+=[w.a[i]+(w.a[j]-w.a[i])*(k+.5)/m for k in range(m)]; i=j
        i+=1
    last=[]
    for n,a in enumerate(sorted(L)):
        if not 6<a<w.T-6 or any(abs(a-v)<34 for v in last): continue
        last.append(a); (x,y,z),d=w.at(a); s_=1 if len(last)%2 else -1
        if mouth(w,a,s_): s_=-s_
        if mouth(w,a,s_): continue
        r=side(d); h=w.half(a); i=int(np.searchsorted(w.a,a))-1; br=w.bridge[i] and w.bridge[i+1]; o=h+(1.1 if br else 4.6); P(b,0,0,'F',lambda b:None)
        with b.at(x+r[0]*s_*o,y+(1.6 if br else -.9),z+r[1]*s_*o,turn=turn_to(-r[0]*s_,-r[1]*s_)): highlamp(b,24 if br else 26,9 if w.w>40 else 6)
def arrow(b,x,y,k,s=.8,z=-.14):
    """an arrow made of three bars. seen by the driver: up, left or right"""
    n=dict(nc=1,noq=1)
    if k=='up': b.box(x-.14*s,x+.14*s,y-s,y+s*.8,z-.04,z,'whiteboard','SignArrow',**n); [b.beam((x,y+s,z-.02),(x+e*.62*s,y+.32*s,z-.02),.28*s,.04,'whiteboard','SignArrow',up=(0,0,1),**n) for e in(-1,1)]
    else:
        e=1 if k=='left' else -1; b.box(x-s*.9,x+s*.9,y-.14*s,y+.14*s,z-.04,z,'whiteboard','SignArrow',**n); [b.beam((x+e*s,y,z-.02),(x+e*.34*s,y+f*.62*s,z-.02),.28*s,.04,'whiteboard','SignArrow',up=(0,0,1),**n) for f in(-1,1)]
def board(b,rows,w=17,c='navyp',y0=8.,hx='#1f5a3c',post=True):
    """a direction sign: one row for every place. rows: arrow, name, how far"""
    n=dict(nc=1); rh=2.5; H_=rh*len(rows)+.9
    if post: [(b.box(s_*(w/2-2)-.25,s_*(w/2-2)+.25,-2,y0+H_-.4,.02,.52,'zinc','SignPost',**n),b.box(s_*(w/2-2)-.7,s_*(w/2-2)+.7,-.2,.35,-.4,.95,'concrete','SignFoot',**n)) for s_ in(-1,1)]
    b.box(-w/2,w/2,y0,y0+H_,-.02,.12,'whiteboard','SignPlate',**n); b.box(-w/2+.18,w/2-.18,y0+.18,y0+H_-.18,-.08,-.02,c,'SignPlate',hx=hx,**n)
    for i,(k,t,d) in enumerate(rows):
        y=y0+H_-.45-rh*(i+.5)
        if k: arrow(b,w/2-1.7,y,k)
        b.sign(-.6,y,-.09,w-6.2,1.75,t+(('   '+d) if d else ''),st=c,color='#ffffff',d=.03)['hx']=hx
def gantry(b,parts,half):
    """a frame over the whole road with signs on it. parts: (where, rows, wide)"""
    n=dict(nc=1); o=half+3.4
    for s_ in(-1,1): b.box(s_*o-.55,s_*o+.55,-1.4,25,-.55,.55,'zinc','GantryPost'); b.box(s_*o-1.4,s_*o+1.4,-1.4,.6,-1.4,1.4,'concrete','GantryFoot')
    for y in(20.2,23.6): b.box(-o,o,y-.3,y+.3,.1,.7,'zinc','GantryBeam',**n)
    k=max(4,round(2*o/6)); u=2*o/k; [b.beam((-o+u*i,20.2 if i%2 else 23.6,.4),(-o+u*(i+1),23.6 if i%2 else 20.2,.4),.3,.3,'zinc','GantryBrace',**n) for i in range(k)]
    for x,rows,wd in parts:
        with b.at(x,0,-.3): board(b,rows,wd,y0=22-.45-1.25*len(rows),post=False)
def welcome(b,name,small,hx='#2c3e5c'):
    """the sign at the entrance of a town, on a low stone wall with flowers"""
    from nature import flowerbed
    b.box(-9,9,-1.4,2.2,-.9,.9,'brick_sand','TownWall'); b.box(-9.3,9.3,2.2,2.6,-1.2,1.2,'stone','TownWallTop'); [b.box(s_*8.2-.7,s_*8.2+.7,2.6,8.6,-.7,.7,'brick_sand','TownPost') for s_ in(-1,1)]; [b.box(s_*8.2-1,s_*8.2+1,8.6,9.1,-1,1,'stone','TownPostTop') for s_ in(-1,1)]
    b.box(-7.5,7.5,3.1,8.3,-.3,.3,'walnut','TownBoard',nc=1); b.sign(0,6.5,-.31,14.2,2.6,name,st='walnut',color='#ffe9bd',d=.05); b.sign(0,4.2,-.31,14.2,1.3,small,st='walnut',color='#f6efe0',d=.05); P(b,0,-2.4,'F',flowerbed,15,2.4,('petal_red','petal_yellow','petal_white'),y=-.7)
SMALL={'SkylineCity':'The city of glass towers','OldTown':'Spices, gold and lanterns','DreamPort':'Ships from everywhere','Village':'Fresh air and good bread','city':'Welcome home','SkiBase':'Snow all year','WonderPark':'Hold on tight','Farm':'Eggs, milk and honey','Speedway':'Drive your fastest lap','LakeCamp':'Canoes and campfires','CanyonView':'Look, but do not climb','Observatory':'Closer to the stars','Vineyard':'Sweet grapes, fresh juice'}
def goal(w,k,seen=()):
    """the name of the place at this end of a road"""
    e=w.ends[k]
    if e in LABEL: return LABEL[e]
    if e in PAD: return 'FUEL'
    m=next(o for o in WAYS if o.name==e); return None
def ahead(w,a,way):
    """places in front of a driver on this road: name, how far, sorted by how far"""
    o=[]
    for t,m,k in w.joins:
        d=(t-a)*way
        if d>60:
            g=goal(m,1-k)
            if g and g!='FUEL': o.append((d+m.T,g))
    k=1 if way>0 else 0; d=(w.T-a) if way>0 else a; g=goal(w,k)
    if g: o.append((d,g))
    else:                                                               # the road ends at another road: go on to both sides
        m=next(q for q in WAYS if q.name==w.ends[k]); t=next(j[0] for j in m.joins if j[1] is w and j[2]==k); [o.append((d+(abs(t-e)),goal(m,s_))) for s_,e in((0,0),(1,m.T)) if goal(m,s_)]
    o.sort(); S=[]; [S.append(v) for v in o if v[1] not in [x[1] for x in S]]; return S
def signs(b,w):
    for t,m,k in w.joins:
        g=goal(m,1-k); d=m.dir[0] if k==0 else (-m.dir[-1][0],-m.dir[-1][1]); r=side(w.at(t)[1]); s_=1 if d[0]*r[0]+d[1]*r[1]>0 else -1
        for way in(1,-1):
            a=t-way*(130 if not w.small else 90)
            if not 40<a<w.T-40 or any(abs(a-q[0])<40 for q in w.joins): continue
            (x,y,z),dv=w.at(a); dv=(dv[0]*way,dv[1]*way); rr=side(dv); h=w.half(a); turn='right' if s_*way>0 else 'left'; fa=[(v[1],v[0]) for v in ahead(w,t+way*2,way) if v[1]!=g][:2]
            if g=='FUEL':
                if m.name in('Fuel Drive 2','Fuel Drive 4','Fuel Drive 6') and way>0 or m.name in('Fuel Drive 1','Fuel Drive 3','Fuel Drive 5') and way<0: continue
                with b.at(x+rr[0]*(h+9),y-.7,z+rr[1]*(h+9),turn=turn_to(-dv[0],-dv[1])): board(b,[(turn,'FUEL','200 m'),(None,'Cafe  Shop  Car wash','')],15,hx='#1f4f8f')
                continue
            if not g: g='Dream City' if m.name=='South Road' else {'Valley Road':'Green Valley','Vine Road':'Green Valley'}.get(m.name,'')
            far=m.T; rows=[(turn,g,km(far))]+[('up',n_,km(v)) for n_,v in fa]
            wide=w.w>40 and len(fa)>0 and h>20 and not w.bridge[int(np.searchsorted(w.a,a))-1]
            if wide and m.w>40:
                with b.at(x,y,z,turn=turn_to(-dv[0],-dv[1])): gantry(b,[(-11,[('up',n_,km(v)) for n_,v in fa],19)] if turn=='left' else [(-11 if turn=='right' else 11,rows,19)],h) if False else gantry(b,[(-11,rows,19)],h)
            else:
                with b.at(x+rr[0]*(h+10),y-.7,z+rr[1]*(h+10),turn=turn_to(-dv[0],-dv[1])): board(b,rows)
    for k in(0,1):
        if w.drive: continue
        way=1 if k==1 else -1; a=w.T-96 if k==1 else 96
        if w.town(k):
            (x,y,z),dv=w.at(a); dv=(dv[0]*way,dv[1]*way); rr=side(dv); e=w.ends[k]; o=w.half(a)+13
            with b.at(x+rr[0]*o,ground(x+rr[0]*o,z+rr[1]*o)+.3,z+rr[1]*o,turn=turn_to(-dv[0]+.35*rr[0],-dv[1]+.35*rr[1])): welcome(b,LABEL[e].upper(),SMALL[e])
            a=140 if k==0 else w.T-140; (x,y,z),dv=w.at(a); dv=(-dv[0]*way,-dv[1]*way); rr=side(dv); fa=ahead(w,a,-way)[:3]                      # leaving the town: what lies ahead
            if fa:
                with b.at(x+rr[0]*(w.half(a)+10),y-.7,z+rr[1]*(w.half(a)+10),turn=turn_to(-dv[0],-dv[1])): board(b,[('up',n_,km(v)) for v,n_ in fa])
        else:                                                           # the road ends at another road: left or right
            m=next(q for q in WAYS if q.name==w.ends[k]); t=next(j[0] for j in m.joins if j[1] is w and j[2]==k); a=w.T-80 if k==1 else 80; (x,y,z),dv=w.at(a); dv=(dv[0]*way,dv[1]*way); rr=side(dv); q=m.at(t)[1]; right=q if q[0]*rr[0]+q[1]*rr[1]>0 else (-q[0],-q[1]); wr=1 if right==q else -1; L=[(v,'right') for v in ahead(m,t,wr)[:1]]+[(v,'left') for v in ahead(m,t,-wr)[:1]]
            with b.at(x+rr[0]*(w.half(a)+10),y-.7,z+rr[1]*(w.half(a)+10),turn=turn_to(-dv[0],-dv[1])): board(b,[(kk,v[1],km(v[0])) for v,kk in L])
        if not w.drive:
            a=60 if k==0 else w.T-60; (x,y,z),dv=w.at(a); dv=(-dv[0]*way,-dv[1]*way); rr=side(dv)
            with b.at(x+rr[0]*(w.half(a)+3.4),y-.8,z+rr[1]*(w.half(a)+3.4),turn=turn_to(-dv[0],-dv[1])): roadsign(b,'speed')
def edge(b):
    """the end of the world: walls nobody sees, and behind them sea and far mountains, so the world never looks cut off"""
    x0,x1,z0,z1=W_.W; r=random.Random(7)
    with b.group('WorldEdge'):
        for a,c in((x0+64,1),(x1-64,-1)): [b.box(a-2,a+2,-60,1100,z0+2048*i,z0+2048*(i+1),'white','FarWall',tr=1) for i in range(4)]
        for a in(z0+64,z1-64): [b.box(x0+2048*i,x0+2048*(i+1),-60,1100,a-2,a+2,'white','FarWall',tr=1) for i in range(4)]
    with b.group('Horizon'):
        n=dict(nc=1,noq=1); q=2000.
        for i in range(3):
            for j in range(8): b.box(x1+q*i,x1+q*(i+1),-8,-4.3,-8000+q*j,-8000+q*(j+1),'sea','FarSea',**n)
        for i in range(2):                                             # the sea goes on to the north and the south in front of the coast
            for j in range(2): [b.box(1500+q*i,min(1500+q*(i+1),x1),-8,-4.3,s_*(4096+q*j),s_*(4096+q*(j+1)),'sea','FarSea',**n) for s_ in(-1,1)]
        for i in range(5):
            for j in range(2): [b.box(-8600+q*i,-8600+q*(i+1) if i<4 else 1500,-30,2,s_*(4096+q*j),s_*(4096+q*(j+1)),'leaf','FarLand',hx='#6f8a5a',**n) for s_ in(-1,1)]
        for j in range(5): [b.box(x0-q*(i+1),x0-q*i,-30,2,-4096+1638.4*j,-4096+1638.4*(j+1),'leaf','FarLand',hx='#6f8a5a',**n) for i in range(2)]
        # mountains far behind the land: each one is a pair of wedges, bluish because so much air is in between
        def far(x,z,turn,w,h,c):
            with b.at(x,0,z,turn=turn):
                for k in range(3):
                    q,f=(0,1.) if k==0 else (r.uniform(.22,.40)*w*(1 if k==1 else -1),r.uniform(.42,.74)); u=w*(.62 if k==0 else .5); [b.add([q+s_*u*.25,h*f/2-20,r.uniform(-160,160)],[r.uniform(500,900),h*f,u*.5],'rock','Wedge',yaw(90*s_),'FarMountain',hx=tint(c,r.uniform(.96,1.04)),**n) for s_ in(-1,1)]
        for i in range(17): far(-7200+520*i+r.uniform(-120,120),-6100+r.uniform(-500,500),r.uniform(-14,14),r.uniform(1300,1950),r.uniform(420,900),'#93a3b3')
        for i in range(15): far(-6900+r.uniform(-500,300),-4300+620*i+r.uniform(-120,120),90+r.uniform(-14,14),r.uniform(1300,1950),r.uniform(380,860),'#97a5b2')
        for i in range(13): far(-6600+560*i+r.uniform(-120,120),6200+r.uniform(-300,500),r.uniform(-14,14),r.uniform(1200,1900),r.uniform(260,560),'#98a8a6')
def highway(b):
    load(); b.start=(-420,150)
    for w in WAYS:
        w.joinhalf0=0 if w.town(0) else next(o for o in WAYS if o.name==w.ends[0]).w/2; w.joinhalf1=0 if w.town(1) else next(o for o in WAYS if o.name==w.ends[1]).w/2
    for w in WAYS:
        with b.group(w.name.replace(' ','')):
            with b.group('Surface'): surface(b,w); corners(b,w)
            with b.group('Rails'): rails(b,w)
            bridges(b,w)
            with b.group('Lamps'): lamps(b,w)
            with b.group('Signs'): signs(b,w)
if __name__=='__main__':
    from kit import Kit
    import collections; b=Kit(); highway(b); print(len(b.parts),collections.Counter(p['n'] for p in b.parts).most_common(40))
