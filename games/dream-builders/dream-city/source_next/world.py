"""The shape of the huge world: python3 world.py makes out/world.npz (heights and kinds, one value every 16 studs) and a picture of it.
Everything big is drawn here once: coast, mountains, canyon, river, lake, islands, flat places for towns, and the highways.
The game gets the same numbers as text (worldfile.py), so the land in the pictures and in Roblox is the same."""
import math, json, sys, numpy as np
from scipy import ndimage
from scipy.interpolate import PchipInterpolator
import land
W=(-4608,3584,-4096,4096); S=16; NX=(W[1]-W[0])//S+1; NZ=(W[3]-W[2])//S+1; SEA=-4.
A=np.asarray; sm=land.smooth; no=land.noise
TOP=585.                                                                        # the highest peak
# kinds of ground
KIND=dict(sand=0,sandstone=1,track=2,meadow=3,forest=4,rock=5,snow=6,red=7,bank=8,soil=9,beach=10,bed=11,pad=12)
# what grows or lies there (made near every player by Wild.luau): 0 nothing (roads, towns, water, the cities), ...
MIX=dict(none=0,pines=1,mixed=2,meadow=3,desert=4,red=5,snowpines=6,stones=7,beach=8,wheat=9,vines=10,orchard=11,river=12,sunflowers=13,lavender=14,grove=15,greens=16)
# ------------------------------------------------------------------ the plan (x is east, z is south)
COAST=[(-4096,250),(-3500,620),(-2900,1120),(-2300,1240),(-1800,1040),(-1350,962),(-1200,956),(900,956),(1100,956),(1350,952),(1900,950),(2150,880),(2500,1010),(3000,860),(3500,380),(4096,-160)]
RIVER=[(-2040,-1700),(-2150,-1450),(-2290,-1130),(-2400,-760),(-2330,-380),(-2420,40),(-2330,470),(-2120,860),(-1880,1180),(-1760,1500),(-1420,1790),(-960,1960),(-420,2090),(60,2240),(480,2330),(1100,2440)]
LAKES=[(-1150,-1430,250,170,.35),(-2040,-1720,70,62,0.)]                      # x, z, half as wide, half as deep, turned
RIDGES=[([(-4608,-3500),(-4000,-3150),(-3350,-2950),(-2650,-2750),(-2050,-2950),(-1450,-3250),(-800,-3420),(-150,-3700),(200,-4000)],[430,520,560,640,540,430,330,250,150],820),
        ([(-2650,-2750),(-3000,-2250),(-3500,-1850),(-3950,-1300),(-4608,-900)],[640,470,430,380,330],620),
        ([(-1450,-3250),(-1250,-2750),(-1000,-2350),(-760,-2120)],[430,330,240,150],420),
        ([(-4608,1000),(-4180,1500),(-3960,2150),(-4080,2800),(-3700,3400),(-3500,4096)],[330,300,340,260,290,220],640)]
CANYON=(-2480,-60,900,980)                                                     # middle and half size of the red land
# flat places: name, x0, x1, z0, z1, level of the town (its floors; always a multiple of 4, so lawns fit the grid of the ground), how far it blends out
PADS=[('SkylineCity',-440,720,-2090,-1150,4,170),('OldTown',-460,200,770,1270,4,120),('DreamPort',520,1100,1270,1890,0,60),('Speedway',-1744,-876,230,860,4,130),
      ('Village',-2060,-1560,1900,2420,12,150),('Farm',-1420,-860,1290,1650,8,110),('WonderPark',-640,-40,1500,1920,4,110),
      ('SkiBase',-2760,-2420,-2010,-1790,20,120),('Observatory',-905,-745,-2330,-2190,112,110),('LakeCamp',-1180,-940,-1190,-1050,4,60),
      ('CanyonView',-2200,-2060,-280,-190,152,60),('Vineyard',-2940,-2780,1400,1540,36,90),
      ('FuelDesert',-1010,-850,40,160,8,60),('FuelForest',-1560,-1400,-1990,-1870,16,60),('FuelSouth',-600,-440,1300,1414,4,50),('PalmIsland',2120,2380,1370,1630,4,40)]
DEEP=.9                                                                 # the ground of a flat place lies this much under its floors: roads (-.6) and pavements (-.1) stand out of it
ISLANDS=[(2350,-1850,330,240,26,.2),(2010,-1560,120,90,9,.5),(2760,-1540,150,110,12,1.1),(2620,-2260,130,95,10,.3),(1930,-2150,90,70,8,0.),
         (2250,1500,300,300,3.2,0.),(3050,250,190,130,70,.4)]                    # x, z, half sizes, how high, turned
def winding(cx,cz,r0,r1,a0,a1,n):
    """a piece of a road that winds round a hill: from angle a0 to a1 (degrees, 0 is east, 90 is south), slowly further out"""
    return [(cx+(r0+(r1-r0)*k/n)*math.cos(math.radians(a0+(a1-a0)*k/n)),cz+(r0+(r1-r0)*k/n)*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
# highways: name, width, points (x,z)
ROADS=[('West Road',44,[(-306,94),(-360,97),(-520,120),(-760,176),(-1100,190),(-1500,196),(-1800,120),(-2050,20),(-2230,-10),(-2600,-10),(-2850,-120),(-3060,-420),(-3180,-850),(-3080,-1300),(-2900,-1620),(-2700,-1760),(-2440,-1770),(-2180,-1880),(-1850,-1930),(-1500,-1840),(-1150,-1790),(-820,-1740),(-440,-1620)]),
       ('North Road',44,[(126,-594),(126,-700),(126,-900),(126,-1150)]),
       ('Coast Road',44,[(772,-602),(772,-700),(800,-1000),(830,-1280),(800,-1500),(720,-1620)]),
       ('South Road',44,[(-420,105),(-440,240),(-430,470),(-300,640),(-130,770)]),
       ('Harbour Road',44,[(-130,1270),(-130,1400),(60,1490),(300,1530),(520,1560)]),
       ('Valley Road',44,[(-130,1400),(-300,1440),(-640,1440),(-720,1368),(-800,1280),(-900,1226),(-1030,1222),(-1160,1236),(-1320,1230),(-1450,1258),(-1540,1350),(-1600,1480),(-1660,1680),(-1800,1900)]),
       ('Vine Road',44,[(-2060,2160),(-2300,2140),(-2560,1960),(-2820,1700),(-3100,1450),(-3180,1000),(-3080,500),(-2960,120),(-2850,-120)]),
       ('Lake Lane',30,[(-1150,-1790),(-1060,-1700),(-800,-1560),(-790,-1300),(-940,-1120)]),
       ('Canyon Lane',30,[(-1640,170),(-1600,50),(-1560,-110),(-1590,-280),(-1700,-400),(-1850,-420),(-1950,-345),(-1990,-250),(-2060,-236)]),
       ('Star Hill Lane',30,[(-700,-1722),(-712,-1790),(-760,-1900),(-800,-2010)]+winding(-825,-2260,138,214,-12,-266,9)[::-1]+[(-745,-2246)]),
       # short drives from the road into the places next to it
       ('Speedway Drive',30,[(-1300,193),(-1300,234)]),('Fuel Drive 1',30,[(-976,184),(-976,156)]),('Fuel Drive 2',30,[(-884,181),(-884,156)]),('Fuel Drive 3',30,[(-1530,-1846),(-1530,-1874)]),('Fuel Drive 4',30,[(-1430,-1828),(-1430,-1874)]),
       ('Fuel Drive 5',30,[(-572,1440),(-572,1400)]),('Fuel Drive 6',30,[(-468,1440),(-468,1400)]),('Farm Drive',30,[(-1160,1240),(-1160,1294)]),('Park Drive',30,[(-340,1440),(-340,1504)]),('Ski Drive',30,[(-2580,-1766),(-2580,-1794)]),
       ('Vineyard Drive',30,[(-2998,1541),(-2972,1504),(-2936,1480)])]
def grid():
    x=W[0]+S*np.arange(NX); z=W[2]+S*np.arange(NZ); return np.meshgrid(x.astype(float),z.astype(float),indexing='ij')
def near(X,Z,P,H=None):
    """distance to a line of points, and the value H on the nearest place"""
    best=np.full(X.shape,1e9); val=np.zeros(X.shape); along=np.zeros(X.shape); run=0
    for k,((ax,az),(bx,bz)) in enumerate(zip(P,P[1:])):
        ux,uz=bx-ax,bz-az; L=ux*ux+uz*uz; t=np.clip(((X-ax)*ux+(Z-az)*uz)/L,0,1); d=np.sqrt((X-ax-t*ux)**2+(Z-az-t*uz)**2); m=d<best; best=np.where(m,d,best)
        if H is not None: val=np.where(m,H[k]+(H[k+1]-H[k])*t,val)
        along=np.where(m,run+t*math.sqrt(L),along); run+=math.sqrt(L)
    return best,val,along
def soft(P,step=32,closed=False):
    """a bendy line through the points, one point every few studs"""
    P=[tuple(map(float,p)) for p in P]; Q=[P[0]]
    for i in range(len(P)-1):
        p0=P[max(i-1,0)]; p1,p2=P[i],P[i+1]; p3=P[min(i+2,len(P)-1)]; n=max(1,round(math.dist(p1,p2)/step))
        for k in range(1,n+1):
            t=k/n; f=lambda a,b,c,d:.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); Q.append((f(p0[0],p1[0],p2[0],p3[0]),f(p0[1],p1[1],p2[1],p3[1])))
    return Q
def pn(x,z):
    """soft noise from 0 to 1 without any squares in it: every corner of the net pulls in its own direction"""
    x=A(x,float); z=A(z,float); x,z=x*.8290+z*.5592,z*.8290-x*.5592; i=np.floor(x); j=np.floor(z); fx=x-i; fz=z-j; u=fx**3*(fx*(fx*6-15)+10); v=fz**3*(fz*(fz*6-15)+10)
    def g(a,b): t=land.dice(a%4093,b%4093)*2*math.pi*7; return np.cos(t)*(x-a)+np.sin(t)*(z-b)
    a,b,c,d=g(i,j),g(i+1,j),g(i,j+1),g(i+1,j+1); n=(a+(b-a)*u)*(1-v)+(c+(d-c)*u)*v; return np.clip(.5+.78*n,0,1)
def ridged(x,z,f,o=5,seed=0):
    a=1.; s=0.; w=1.; t=0
    for i in range(o): n=(1-abs(2*pn(x*f+17.3*i+seed,z*f+9.1*i+seed*1.7)-1)*1.35).clip(0,1)**2; s=s+a*n*w; w=np.clip(n*1.6,0,1); t+=a; a*=.5; f*=2.03
    return s/t
def fbm(x,z,f,o=5,seed=0):
    a=1.; s=0.; t=0
    for i in range(o): s=s+a*pn(x*f+31.7*i+seed,z*f+11.9*i+seed*2.3); t+=a; a*=.5; f*=2.01
    return s/t
import numba as nb
@nb.njit(cache=True)
def grow(H,U,n,K,m,dt,talus,L):
    """mountains that rise slowly while rain cuts valleys into them: every step the land goes up, the water of all higher places runs over it and takes rock along
    (always worked out from the lowest place upwards, so it never gets unstable), and stones roll down where it is too steep"""
    X,Z=H.shape; N=X*Z; h=H.copy().ravel(); u_=U.ravel(); rec=np.zeros(N,np.int64); dist=np.zeros(N); di=(-1,1,0,0,-1,-1,1,1); dj=(0,0,-1,1,-1,1,-1,1)
    for it in range(n):
        for c in range(N): h[c]+=u_[c]*dt
        for i in range(X):
            for j in range(Z):
                c=i*Z+j; best=0.; r=c; dd=L
                for k in range(8):
                    a,b=i+di[k],j+dj[k]
                    if 0<=a<X and 0<=b<Z:
                        q=a*Z+b; l=L*(1.41421356 if k>3 else 1.); s=(h[c]-h[q])/l
                        if s>best: best=s; r=q; dd=l
                rec[c]=r; dist[c]=dd
        order=np.argsort(h); area=np.ones(N)*L*L
        for k in range(N-1,-1,-1):
            c=order[k]
            if rec[c]!=c: area[rec[c]]+=area[c]
        for k in range(N):
            c=order[k]; r=rec[c]
            if r==c or u_[c]<=0: continue
            f=K*dt*area[c]**m/dist[c]; h[c]=(h[c]+f*h[r])/(1+f)
        for i in range(1,X-1):
            for j in range(1,Z-1):
                c=i*Z+j
                if u_[c]<=0: continue
                for k in range(8):
                    q=(i+di[k])*Z+j+dj[k]; l=L*(1.41421356 if k>3 else 1.); e=h[c]-h[q]-talus*l
                    if e>0: h[c]-=e*.15; h[q]+=e*.15
    return h.reshape(X,Z)
def flow(H,L=16.):
    """how much rain comes through every place (for streams and gullies)"""
    return _flow(H,L)
@nb.njit(cache=True)
def _flow(H,L):
    X,Z=H.shape; N=X*Z; h=H.copy().ravel(); order=np.argsort(h); area=np.ones(N); di=(-1,1,0,0,-1,-1,1,1); dj=(0,0,-1,1,-1,1,-1,1)
    for u in range(N-1,-1,-1):
        c=order[u]; i,j=c//Z,c%Z; best=0.; r=c
        for k in range(8):
            a,b=i+di[k],j+dj[k]
            if 0<=a<X and 0<=b<Z:
                s=(h[c]-h[a*Z+b])/(1.41421356 if k>3 else 1.)
                if s>best: best=s; r=a*Z+b
        if r!=c: area[r]+=area[c]
    return area.reshape(X,Z)
def kept(H0,U):
    import hashlib,os
    k=hashlib.sha1(H0.tobytes()+U.tobytes()+b'170,.125,.40,2,1.15').hexdigest()[:16]; f='out/grow_%s.npy'%k
    if os.path.exists(f): return np.load(f)
    h=grow(H0,U,170,.125,.40,2.,1.15,float(S)); np.save(f,h); return h
def make():
    X,Z=grid(); out={}
    cz=PchipInterpolator([c[0] for c in COAST],[c[1] for c in COAST])(Z); wild=sm((np.maximum(-1200-Z,Z-900))/300); cz=cz+wild*(150*(fbm(X*0+3,Z,1/520,4,2)-.5)+60*(fbm(X*0+8,Z,1/130,3,5)-.5)); dc=cz-X          # studs from the sea
    # mountains
    M=np.zeros(X.shape)
    for P,h,w in RIDGES:
        Q=soft(P,60); d,v,_=near(X,Z,Q,list(np.interp(np.linspace(0,len(P)-1,len(Q)),range(len(P)),h))); bend=260*(fbm(X,Z,1/600,3,9)-.5); f=np.clip(1-(d+bend)/(w*1.05),0,1); M=np.maximum(M,v*sm(f*1.5))
    M=M*sm((dc-60)/300); r=np.random.default_rng(8); mt=kept(4+10*fbm(X,Z,1/160,5,63)+3*r.random(X.shape),M/640*4.); mt=np.maximum(0,(mt-14)*TOP/(mt.max()-14)); mask=sm(M/60)
    # the base: gentle land, higher far away from the sea
    base=3.5+26*sm((dc-500)/2600)*fbm(X,Z,1/900,3,21)+16*sm((dc-150)/900)*(fbm(X,Z,1/330,4,6)-.42); base=np.maximum(base,2.2)
    # green hills in the south west and at the north coast
    hills=sm((-X-600+240*(fbm(X,Z,1/400,3,31)-.5))/900)*sm((Z-1000)/600); base=base+hills*(74*np.maximum(0,fbm(X,Z,1/520,4,41)-.36)*1.7)
    # the red land: flat tops with steps
    cx,cz_,rx,rz=CANYON; q=np.sqrt(((X-cx)/rx)**2+((Z-cz_)/rz)**2)+.34*(fbm(X,Z,1/330,4,51)-.5); red=sm((1-q)/.24); t=red*(.35+1.25*fbm(X,Z,1/420,4,55)); lv=np.clip(t,0,1.06)*6; fl=np.floor(lv); stair=(fl+sm((lv-fl-.62)/.36))*25; H=base*(1-red)+red*np.maximum(base,stair+2)
    H=np.where(mask>0,H*(1-.6*mask)+mt*mask,H)+mask*4*(ridged(X,Z,1/70,3,61)-.4)
    # the river and the lakes: down to under the water, with soft banks in the meadows and steep ones in the red land
    P=soft(RIVER,40); d,_,al=near(X,Z,P); d=d+16*(fbm(X,Z,1/70,3,71)-.5); wide=30+16*sm(al/3000)+10*(no(al/260,0*al+3)-.5); bank=np.where(red>.4,46,170)-80*mask*(red<.4)
    v=(d-wide)/bank; H=np.where(v<1,np.minimum(H,-3.4+(H+3.4)*sm(v)),H); bed=-3.6-9.5*sm((wide-d)/(wide*.8)); H=np.where(d<wide,np.minimum(H,bed),H); river=d<wide+10
    for lx,lz,a,b,tn in LAKES:
        u=(X-lx)*math.cos(tn)+(Z-lz)*math.sin(tn); w=-(X-lx)*math.sin(tn)+(Z-lz)*math.cos(tn); q=np.sqrt((u/a)**2+(w/b)**2)+.22*(fbm(X,Z,1/110,3,81)-.5); v=(q-1)/(150/min(a,b)); H=np.where(v<1,np.minimum(H,-3.4+(H+3.4)*sm(v)),H); H=np.where(q<1,np.minimum(H,-3.6-11*sm((1-q)/.45)),H); river|=q<1.05
    # the coast: a beach, then the sea floor; cliffs where the mountains reach the sea
    steep=sm(M/140); beach=np.where(steep>.5,1,1); shore=sm(dc/(130-90*steep)); under=-4.4-11.4*sm((-dc)/(170-90*steep)); H=np.where(dc>0,-3.4+(H+3.4)*shore,under)
    kind=np.full(X.shape,KIND['meadow'])
    # what grows where: desert round the cities, meadows in the south, forest in the north
    n=fbm(X,Z,1/420,4,91)-.5; dry=sm((1750-np.sqrt(((X-120)/1.35)**2+((Z+60)/.86)**2)+640*n)/260); dry=np.maximum(dry,sm((2350-np.sqrt((X+2350)**2/1.0+((Z-60)/.9)**2)*1.9+520*n)/260)); dry=np.maximum(dry,sm((560-np.sqrt(((X+1300)/1.6)**2+((Z-480)/1.0)**2)+200*n)/160))
    wood=sm((-Z-1000+520*(fbm(X,Z,1/380,4,95)-.5))/220)*(1-dry); kind=np.where(wood>.5,KIND['forest'],kind); kind=np.where(dry>.5,KIND['sand'],kind)
    # dunes in the dry land
    u_,v_=X*.87+Z*.5,Z*.87-X*.5; bnd=26*no(v_/140+31,A(7.5)+0*v_); a=1-abs(2*no((u_+bnd)/118,v_/300)-1); dune=36*a*a*(.35+.65*no(X/260+3,Z/260+8)); H=H+dune*sm((dry-.4)/.5)*(1-red)*(1-mask)*sm((dc-120)/260)*(~river)*sm((d-wide-60)/160)
    return X,Z,H,kind,dict(dc=dc,red=red,mask=mask,river=river,dry=dry,wood=wood)
def islands(X,Z,H,kind):
    for x,z,a,b,h,t in ISLANDS:
        u=(X-x)*math.cos(t)+(Z-z)*math.sin(t); w=-(X-x)*math.sin(t)+(Z-z)*math.cos(t); q=np.sqrt((u/a)**2+(w/b)**2)+.3*(fbm(X,Z,1/120,4,x%97)-.5); f=sm((1-q)/.55); g=-15.8+(15.8-.8)*sm((1.55-q)/.55)+(h+.8)*f*(.6+.8*fbm(X,Z,1/80,3,7)); m=q<1.55; H=np.where(m,np.maximum(H,g),H); kind=np.where(m&(g>1.2),KIND['meadow'],np.where(m,KIND['beach'],kind))
    return H,kind

def core(X,Z):
    """how much the old land around the two cities counts here: 1 near them, 0 far away. The same sum is in World.luau"""
    far=np.minimum(land.outside(land.CITY,X,Z),land.outside(land.BAYR,X,Z)); camp=np.sqrt((X+470)**2+(Z+120)**2)-150; return sm((330-np.minimum(far,camp+60))/150)
def flat(X,Z,H,q):
    n,x0,x1,z0,z1,y,b=q; h=y-DEEP; dx=np.maximum(np.maximum(x0-X,X-x1),0); dz=np.maximum(np.maximum(z0-Z,Z-z1),0); d=np.sqrt(dx*dx+dz*dz); return np.where(d<b,h+(H-h)*sm((d-20)/(b-20)),H)
def sample(H,x,z): return ndimage.map_coordinates(H,[(A(x,float)-W[0])/S,(A(z,float)-W[2])/S],order=1,mode='nearest')
def profile(H,P,most=.085,even=False,ends=(None,None),calm=(),fix=({},{})):
    """how high a road runs: over the ground, but never too steep; over rivers and gorges it stays up (that is a bridge)"""
    x=[p[0] for p in P]; z=[p[1] for p in P]; g=sample(ndimage.gaussian_filter(H,1.2),x,z); y=np.maximum(g+.7,.6); y=ndimage.grey_closing(np.pad(y,30,mode='edge'),size=25)[30:-30]; L=np.hypot(np.diff(x),np.diff(z)); a=np.concatenate([[0],np.cumsum(L)]); T=a[-1]; y0=y[0] if ends[0] is None else ends[0]; y1=y[-1] if ends[1] is None else ends[1]
    if even: u=a/T; y=y0+(y1-y0)*(u-.06*np.sin(2*np.pi*u)); most=.19                       # the lanes up to the hill and the canyon climb all the way
    else:
        for _ in range(4):
            y=ndimage.gaussian_filter1d(np.pad(y,30,mode='edge'),3)[30:-30]
            for i,to in calm: t=sm((abs(a-a[i])-40)/70); y=(y[i] if to is None else to)*(1-t)+y*t
            y=np.minimum(y,np.minimum(y0+most*a,y1+most*(T-a))); y=np.maximum(y,np.maximum(y0-most*a,y1-most*(T-a)))   # never higher or lower than the ends allow
            for i in range(1,len(y)): y[i]=min(y[i],y[i-1]+most*L[i-1])
            for i in range(len(y)-2,-1,-1): y[i]=min(y[i],y[i+1]+most*L[i])
        for i,_ in calm: t=sm((abs(a-a[i])-30)/40); y=y[i]*(1-t)+y*t                        # level where another road joins
        t=np.clip(np.minimum(a,T-a)/40,0,1); y=np.where(a<T/2,y0,y1)*(1-sm(t))+y*sm(t); y[0]=y0; y[-1]=y1
    # as long as a side road lies on the main road it is exactly as high, after that it may go up or down, but not too steep
    for f,way in((fix[0],1),(fix[1],-1)):
        if not f: continue
        for i,v in f.items(): y[i]=v
        i=max(f) if way>0 else min(f); room=[k for k in range(len(y)) if (k>i if way>0 else k<i) and k not in fix[0] and k not in fix[1]]
        for k in (room if way>0 else room[::-1]): d=abs(a[k]-a[k-way]); y[k]=min(max(y[k],y[k-way]-most*d),y[k-way]+most*d)
    return y,g
def held(Q,w,e,out,back):
    """the points of a side road that still lie on the main road, and how high the main road is there"""
    m=next((r for r in out if r['name']==e[1]),None) if len(e)>2 else None
    if m is None: return {},0.
    M=[(p[0],p[2]) for p in m['P']]; Y=[p[1] for p in m['P']]; q=A(Q,float); d,v,al=near(q[:,0],q[:,1],M,Y); L=np.concatenate([[0],np.cumsum([math.dist(a,b) for a,b in zip(M,M[1:])])]); f={}; run=0.; n=len(Q); R=range(n-1,-1,-1) if back else range(n); last=None
    for i in R:
        if last is not None: run+=math.dist(Q[i],Q[last])
        j=min(max(int(np.searchsorted(L,al[i],'right'))-1,0),len(M)-2); u=(M[j+1][0]-M[j][0],M[j+1][1]-M[j][1]); i0,i1=max(i-1,0),min(i+1,n-1); s=(Q[i1][0]-Q[i0][0],Q[i1][1]-Q[i0][1]); c=abs(u[0]*s[0]+u[1]*s[1])/math.hypot(*u)/math.hypot(*s)
        f[i]=float(v[i]); last=i
        if d[i]-w/2*c>m['w']/2+1: break                                               # this one is the first point behind the edge of the main road
    return f,run+abs(Q[1][0]-Q[0][0])*0
def end(p,done,pads):
    """how high the end of a road is, and what is there"""
    x,z=p; 
    for (cx,cz) in((-306,94),(126,-594),(772,-602)):
        if math.hypot(x-cx,z-cz)<3: return -.6,'city'
    for n,q in pads.items():
        if q[0]-3<=x<=q[1]+3 and q[2]-3<=z<=q[3]+3: return q[4]-(.15 if n=='Farm' else .6),n                                          # the farm has a yard and no streets
    best=min(((math.hypot(x-a[0],z-a[2]),a[1],r['name'],a) for r in done for a in r['P']),default=(1e9,0,'')); assert best[0]<40,('this road ends nowhere',p,best); return best[1],best[2],(best[3][0],best[3][2])
def joins(n,Q,pads={}):
    """the points of a road where other roads begin or end. A short drive into a place: there the road is as high as the place"""
    o={}
    for m,_,P in ROADS:
        if m==n: continue
        for e in (P[0],P[-1]):
            d=[math.hypot(q[0]-e[0],q[1]-e[1]) for q in Q]; i=int(np.argmin(d))
            if d[i]<40 and 3<i<len(Q)-4:
                e_=P[-1] if e==P[0] else P[0]; to=next((q[4]-.6 for q in pads.values() if q[0]-3<=e_[0]<=q[1]+3 and q[2]-3<=e_[1]<=q[3]+3),None) if 'Drive' in m and math.dist(P[0],P[-1])<70 else None
                if o.get(i) is None: o[i]=to
    return sorted(o.items())
def roads(X,Z,H,pads):
    out=[]
    for n,w,P in ROADS:
        e0,e1=end(P[0],out,pads),end(P[-1],out,pads); P=[e0[2] if len(e0)>2 else P[0]]+list(P[1:-1])+[e1[2] if len(e1)>2 else P[-1]]; Q=soft(P,16); hw=24 if 'Drive' in n else w; f0,l0=held(Q,hw,e0,out,0); f1,l1=held(Q,hw,e1,out,1); y,g=profile(H,Q,.125 if w<40 else .085,n in('Star Hill Lane','Canyon Lane'),(e0[0],e1[0]),joins(n,Q,pads),(f0,f1)); under=np.array(g)<y-9; lab,k=ndimage.label(under)
        for c in range(1,k+1):
            if (lab==c).sum()<5 or n=='Star Hill Lane': under[lab==c]=False                 # a short hollow is filled up, and the lane round the hill lies on a wide bank
        under=ndimage.binary_dilation(under,iterations=1); d,hy,al=near(X,Z,Q,list(y)); _,br,_=near(X,Z,Q,list(under.astype(float))); half=w/2+12; b=np.clip(abs(H-hy)*1.5,48,190); t=sm((d-half)/b); new=(hy-.7)+(H-hy+.7)*t; keep=(br>.35)&(H<hy-5); H=np.where((d<half+b)&~keep,new,H)
        out.append(dict(name=n,w=w,P=[(round(float(p[0]),2),round(float(v),2),round(float(p[1]),2)) for p,v in zip(Q,y)],bridge=[bool(v) for v in under],ends=[e0[1],e1[1]],hold=[round(l0,1),round(l1,1)]))
    return H,out
# the sledge run from the top of Dream Peak down to the ski village: a smooth lane of snow in the mountain side
RUNS=[('Peak Run',26,[(-2790,-2708),(-2712,-2672),(-2640,-2604),(-2676,-2528),(-2790,-2500),(-2868,-2440),(-2852,-2362),(-2766,-2338),(-2676,-2310),(-2640,-2250),(-2690,-2186),(-2768,-2150),(-2780,-2090),(-2736,-2036),(-2706,-2000)])]
def runs(X,Z,H,kind,pads):
    out=[]
    for n,w,P in RUNS:
        Q=soft(P,12); x=[p[0] for p in Q]; z=[p[1] for p in Q]; g=sample(ndimage.gaussian_filter(H,1.2),x,z); a,c=pads['PeakTop'][4]-DEEP,pads['SkiBase'][4]-DEEP; ds=np.concatenate([[0],np.hypot(np.diff(x),np.diff(z))]); L=np.cumsum(ds); T=L[-1]
        y=ndimage.gaussian_filter1d(np.pad(np.asarray(g,float),40,mode='edge'),5)[40:-40]; u=L/T; line=a+(c-a)*u; y=.22*y+.78*line; y=np.where(L<T/2,a+(y-a)*sm(L/110),c+(y-c)*sm((T-L)/110))
        for i in range(1,len(y)): y[i]=min(y[i],y[i-1]-.12*ds[i])
        for i in range(len(y)-2,-1,-1): y[i]=max(y[i],y[i+1]+.12*ds[i+1])
        y=ndimage.gaussian_filter1d(np.pad(y,40,mode='edge'),2.4)[40:-40]; y[0],y[-1]=a,c
        d,hy,_=near(X,Z,Q,list(y)); half=w/2+8; t=sm((d-half)/46); new=hy+(H-hy)*t; keep=np.zeros(X.shape,bool)
        for q in('PeakTop','SkiBase'): q=pads[q]; keep|=(X>=q[0]-8)&(X<=q[1]+8)&(Z>=q[2]-8)&(Z<=q[3]+8)
        H=np.where((d<half+46)&~keep,new,H); out.append(dict(name=n,w=w,P=[(round(p[0],2),round(float(v),2),round(p[1],2)) for p,v in zip(Q,y)])); kind=np.where((d<w/2+26)&~keep,6,kind)
        steep=max((y[i-1]-y[i])/ds[i] for i in range(1,len(y))); print(n,'long',round(T),'steepest',round(steep,2),'flattest',round(min((y[i-1]-y[i])/ds[i] for i in range(1,len(y))),2))
    return H,kind,out
def build():
    X,Z,H,kind,o=make(); H,kind=islands(X,Z,H,kind); pads={}
    e=np.minimum(np.minimum(X-W[0],Z-W[2]),W[3]-Z); rim=sm((250-e)/230)*sm((o['dc']-40)/200); H=H+rim*(70+70*fbm(X,Z,1/300,3,111))*(1-.8*o['mask'])
    c=core(X,Z); old,ok=land.height(X,Z); inb=(X<904)&(Z>-1200)&(Z<900); near_=c*inb; H=H*(1-near_)+old*near_; kind=np.where(near_>.5,np.where(ok==1,1,0),kind)
    # the beach of the bay goes on softly to both sides
    e=np.maximum(np.maximum(-1200-Z,Z-900),0); m=(X>=880)&(X<=1040); b=1-sm((e-10)/220); H=np.where(m,H*(1-b)+land.beach(X,Z)*b,H); m=(X>1040)&(X<1240); H=np.where(m,H*(1-b)+np.minimum(H,-13.)*b,H)
    top=np.unravel_index(np.argmax(np.where(X<-1500,H,0)),H.shape); px,pz=float(X[top]),float(Z[top]); P=PADS+[('PeakTop',px-56,px+56,pz-48,pz+48,4*round((float(H[top])-16)/4),90)]
    for q in P: H=flat(X,Z,H,q); pads[q[0]]=list(q[1:6])
    # deep water along the quay of the port and in front of the landing of the palm island
    H=np.where((X>1016)&(X<1500)&(Z>1200)&(Z<1960),np.minimum(H,-16.),H); H=np.where((X>1740)&(X<1945)&(Z>1370)&(Z<1660),np.minimum(H,-12.),H)
    H,R=roads(X,Z,H,pads)
    H,kind,U=runs(X,Z,H,kind,pads)
    # rock where it is steep, snow high up, sand by the water
    gx,gz=np.gradient(H,S); sl=np.hypot(gx,gz); n=fbm(X,Z,1/160,4,101)-.5; kind=np.where((sl>.62+.5*n)&(H>14)&(o['red']<.3)&(kind!=0),5,kind); kind=np.where((sl>.62)&(kind==0)&(o['red']<.3)&(H>14),1,kind)
    q=pads['SkiBase']; dv=np.hypot(np.maximum(np.maximum(q[0]-X,X-q[1]),0),np.maximum(np.maximum(q[2]-Z,Z-q[3]),0)); du=np.minimum(dv,near(X,Z,[(p[0],p[2]) for p in U[0]['P']])[0]); winter=du+210*n<190+.25*np.clip(-1900-Z,0,400)
    snow=(H+110*n-70*np.clip(sl-.9,0,1)>345)|winter; kind=np.where(snow&(kind!=0),6,kind); kind=np.where((o['red']>.45)&(H>-3.5),7,kind); wet=ndimage.gaussian_filter(o['river'].astype(float),1.4)>.12; kind=np.where(wet&(H<3)&(kind!=7),8,kind); kind=np.where((H<1.6)&(o['dc']<210)&(o['dc']>-60)&(kind!=5),10,kind); kind=np.where(H<SEA,11,kind)
    for n_,q in pads.items(): kind=np.where((X>=q[0])&(X<=q[1])&(Z>=q[2])&(Z<=q[3])&(kind!=11),{'Village':3,'Farm':3,'Vineyard':3,'WonderPark':3,'LakeCamp':4,'SkylineCity':3,'PeakTop':6,'SkiBase':6,'Observatory':4,'CanyonView':7,'OldTown':0,'DreamPort':12,'Speedway':0,'FuelDesert':0,'FuelForest':4,'PalmIsland':3}.get(n_,3),kind)
    kind,mix=grows(X,Z,H,kind,pads,R,o,sl)
    m=np.full(X.shape,1e9)
    for u in U: m=np.minimum(m,near(X,Z,[(p[0],p[2]) for p in u['P']])[0]-u['w']/2)
    mix=np.where(m<22,0,mix); return X,Z,H,kind,mix,pads,R,o,U
FIELDS=[(-1440+210*i,-1250+210*i,2140+250*j,2370+250*j,('wheat','sunflowers','greens','lavender','orchard','wheat','lavender','sunflowers','orchard','greens','wheat')[(3*i+5*j)%11]) for i in range(6) for j in range(3)]+[(-3150+0,-2750,1500,1850,'vines'),(-3560,-3190,1520,1840,'vines'),(-3120,-2780,1880,2120,'vines'),(-2470,-2130,2280,2520,'wheat'),(-2470,-2130,2540,2760,'orchard'),(-840,-670,1470,1660,'sunflowers'),(-1390,-1190,1690,1740,'greens')]
def grows(X,Z,H,kind,pads,R,o,sl):
    """what grows where, and nothing on roads, in towns, in the water and in the two cities"""
    m=np.zeros(X.shape,int); K=KIND; g=fbm(X,Z,1/260,4,131); m=np.where(kind==K['meadow'],np.where(g>.585,MIX['grove'],MIX['meadow']),m); m=np.where(kind==K['forest'],np.where(g>.60,MIX['mixed'],MIX['pines']),m); m=np.where(np.isin(kind,(K['sand'],K['sandstone'])),MIX['desert'],m); m=np.where(kind==K['red'],MIX['red'],m); m=np.where(kind==K['rock'],MIX['stones'],m); m=np.where(kind==K['snow'],np.where(sl<.85,MIX['snowpines'],MIX['stones']),m); m=np.where(kind==K['bank'],MIX['river'],m); m=np.where(kind==K['beach'],MIX['beach'],m)
    far=np.full(X.shape,1e9); wide=np.zeros(X.shape)
    for r in R: d,_,_=near(X,Z,[(p[0],p[2]) for p in r['P']]); far=np.minimum(far,d-r['w']/2)
    for x0,x1,z0,z1,t in FIELDS:
        q=(X>=x0)&(X<=x1)&(Z>=z0)&(Z<=z1)&(kind==K['meadow'])&(H>1)&(sl<.4); m=np.where(q,MIX[t],m); kind=np.where(q&(t in('wheat','sunflowers','greens','lavender','vines')),K['soil'],kind)
    for n,q in pads.items(): m=np.where((X>=q[0]-14)&(X<=q[1]+14)&(Z>=q[2]-14)&(Z<=q[3]+14)&(n!='Vineyard'),0,m)
    c=core(X,Z); m=np.where((c>.5)&(X<1240)|(land.outside((-420,1000,-720,560),X,Z)<=0),0,m); m=np.where((far<16)|(H<SEA+.6)|(kind==K['pad']),0,m); return kind,m
if __name__=='__main__':
    X,Z,H,kind,mix,pads,R,o,U=build(); np.savez('out/world.npz',H=H.astype(np.float32),kind=kind.astype(np.uint8),mix=mix.astype(np.uint8)); json.dump(dict(pads=pads,roads=R,runs=U),open('out/world.json','w'))
    print('land',H.shape,'from',round(float(H.min()),1),'to',round(float(H.max()),1)); print({k:v for k,v in pads.items()})
    for r in R: y=[p[1] for p in r['P']]; print(r['name'],'long',round(sum(math.dist(a,b) for a,b in zip(r['P'],r['P'][1:]))),'from',round(min(y),1),'to',round(max(y),1),'steepest',round(max(abs(b[1]-a[1])/math.hypot(b[0]-a[0],b[2]-a[2]) for a,b in zip(r['P'],r['P'][1:])),3),'bridge pieces',sum(r['bridge']))
    import world_view as v; v.picture(H,kind,2,True,ROADS,[(k,*q) for k,q in pads.items()],mix=mix).save('out/world.png')
