"""Cars, a van, a bus and a fire engine. Original shapes, no makes, blank plates. Origin: middle, on the road, front looks along -Z.
The game scripts read: Chassis (the solid box that drives), Wheel_xx + Hub_xx, DriverSeat, SteeringWheel, HeadLight, Beacon, BodyLow (its colour is the paint)."""
from kit import *
from kit import STY,turn3,tint,unit,sub
def wheel(b,k,x,z,r=1.35,w=.95,hub='paint_silver',style=0):
    """tyre with round shoulders, rim, spokes and a cap. styles: 0 five spokes, 1 ten thin spokes, 2 steel wheel with holes"""
    s=1 if x>0 else -1; H='Hub_'+k; f=x+s*w/2; n=dict(nc=1,noq=1)
    b.cyl(x,r,z,2*r,w*.80,'tyre','x','Wheel_'+k,nc=1); b.cyl(x,r,z,1.88*r,w,'tyre','x',H,**n); b.cyl(f,r,z,1.40*r,.05,hub,'x',H,**n); b.cyl(f+s*.015,r,z,1.24*r,.05,'dark','x',H,**n)
    def spoke(a,wide,l0,l1,st=hub,d=.07): c,q=math.cos(a),math.sin(a); m=(l0+l1)/2*r; b.add([f+s*.045,r+m*c,z+m*q],[d,(l1-l0)*r,wide*r],st,'Block',[[1,0,0],[0,c,-q],[0,q,c]],H,**n)
    if style==2: [b.cyl(f+s*.03,r+.42*r*math.cos(i*1.0472),z+.42*r*math.sin(i*1.0472),.2*r,.05,'black','x',H,**n) for i in range(6)]; b.cyl(f+s*.02,r,z,1.1*r,.05,hub,'x',H,**n)
    else: [spoke(i*2*math.pi/(5 if style==0 else 10),.17 if style==0 else .07,.10,.66) for i in range(5 if style==0 else 10)]
    b.cyl(f+s*.06,r,z,.30*r,.09,hub if style!=2 else 'dark','x',H,**n)
def carseat(b,x,z,y,st,driver=False,plain=False):
    n=dict(nc=1); b.box(x-.80,x+.80,y-.35,y,z-.80,z+.95,st,'SeatCushion',**n); b.slope(x-.74,x+.74,z+.95,y-.2,z+1.45,y+2.5,.34,st,'SeatBack',**n); b.box(x-.45,x+.45,y+2.55,y+3.1,z+1.36,z+1.62,st,'HeadRest',**n)
    b.cyl(x,y-.17,z-.82,.35,1.62,st,'x','SeatFront',**n)
    if not plain:
        for s in(-1,1): b.rod((x+s*.80,y-.06,z-.80),(x+s*.80,y-.06,z+.95),.32,st,'SeatSide',**n); b.rod((x+s*.78,y+.05,z+.93),(x+s*.74,y+2.2,z+1.35),.30,st,'SeatSide',**n)
        b.cyl(x,y+2.52,z+1.46,.32,1.5,st,'x','SeatTop',**n)
    b.box(x-.9,x+.9,y-.02,y+.18,z-.9,z+.9,'dark','DriverSeat' if driver else 'Seat',seat='drive' if driver else 1,nc=1,tr=1)
def wheelhand(b,x,y,z):
    """steering wheel: a ring of eight pieces that leans towards the driver"""
    n=dict(nc=1,noq=1); t=math.radians(22); V=(0,math.cos(t),math.sin(t)); R=.62; at=lambda a,q=R:(x+q*math.cos(a),y+q*math.sin(a)*V[1],z+q*math.sin(a)*V[2])
    b.cyl(x,y,z,.40,.12,'dark','z','SteeringWheel',nc=1)
    for i in range(8): b.rod(at(i*math.pi/4),at((i+1)*math.pi/4),.13,'dark','WheelRim',**n)
    b.rod(at(.15),at(math.pi-.15),.12,'dark','WheelSpoke',**n); b.rod(at(-math.pi/2),(x,y,z),.12,'dark','WheelSpoke',**n); b.rod((x,y,z),(x,y-.45,z-.95),.18,'dark','Column',**n)
def chassis(b,w,l,y0,y1,title,top,wb): b.box(-w/2,w/2,y0,y1,-l/2,l/2,'dark','Chassis',tr=1,tag='DreamCar',ua=dict(Title=title,TopSpeed=top,Wheelbase=wb))
def arch(zw,r,a,y0,n=6):
    """the hole over a wheel, as points (z,y): straight up, half round, straight down"""
    return [(zw-a,y0)]+[(zw-a*math.cos(math.pi*i/n),r+a*math.sin(math.pi*i/n)) for i in range(n+1)]+[(zw+a,y0)]
def lips(b,h,zw,r,a,y0,st,d=.16,n=6):
    """the edge around the wheel hole"""
    P=arch(zw,r,a,y0,n)
    for s in(-1,1): [b.rod((s*(h-.01),p[1],p[0]),(s*(h-.01),q[1],q[0]),d,st,'ArchLip',nc=1,noq=1) for p,q in zip(P,P[1:])]
def side(b,s,h,z0,z1,y0,y1,holes,paint,name='BodyLow',t=.14,top=None):
    """one flat side with wheel holes. holes: (z, r, a)"""
    lo=[(z0,y0)]
    for zw,r,a in holes: lo+=arch(zw,r,a,y0)
    b.shape([s*h,0,0],[0,0,1],[0,1,0],lo+[(z1,y0)],top or [(z0,y1),(z1,y1)],t,paint,name,s)
def facet(b,p,q,y0,y1,st,name,t=.14,out=0,**k):
    """upright face over the line p-q seen from above (points (x,z)); out moves it outwards. Front corners and back corners"""
    dx,dz=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dz); nx,nz=-dz/L,dx/L
    if nx*(p[0]+q[0])/2+nz*(p[1]+q[1])/2<0: nx,nz=-nx,-nz
    X=[dx/L,0,dz/L]; Z=[nx,0,nz]; m=out-t/2
    from kit import cols,cross
    Y=cross(Z,X); return b.add([(p[0]+q[0])/2+nx*m,(y0+y1)/2,(p[1]+q[1])/2+nz*m],[L,y1-y0,t],st,'Block',cols(X,Y,Z),name,nc=1,**k)
def plate(b,y,z,s): b.box(-.98,.98,y-.30,y+.30,z,z+s*.05,'dark','PlateFrame',nc=1,noq=1); b.box(-.92,.92,y-.24,y+.24,z,z+s*.07,'whiteboard','Plate',nc=1,noq=1)
def lamp(b,x,y,z,w,h,back=False):
    """a lamp in a dark housing with a bright strip"""
    n=dict(nc=1,noq=1); d=1 if back else -1
    for q in(-1,1): b.cyl(x+q*w*.27,y,z,h*1.5,.10,'paint_silver','z','LampRing',**n); b.cyl(x+q*w*.27,y,z+d*.02,h*1.12,.10,'neon_white','z','LampDisc',**n)
    b.box(x-w*.32,x+w*.32,y-h*.2,y+h*.2,z-d*.03,z+d*.05,'neon_white','HeadLight',nc=1)
def lights(b,W,zf,zr,yf,yr,s=.55):
    """simple lamps for the big vehicles: dark glass, two round lamps, a bright strip, an orange blinker"""
    n=dict(nc=1,noq=1)
    for q in(-1,1):
        x=q*(W/2-1.15); b.box(x-.86,x+.86,yf-.42,yf+.42,zf-.05,zf+.12,'paint_black','LampGlass',**n); b.box(x-q*.38-.34,x-q*.38+.34,yf-.24,yf+.24,zf-.09,zf+.05,'neon_white','HeadLight',nc=1); b.cyl(x+q*.42,yf,zf-.07,.46,.05,'neon_white','z','LampRing',**n); b.box(x-.80,x+.80,yf-.40,yf-.32,zf-.08,zf,'neon','DayLight',**n); b.box(x+q*.72,x+q*.90,yf-.2,yf+.34,zf-.08,zf,'neon_amber','Blinker',**n)
        b.box(x-.55,x+.75*1,yr-.85,yr+.55,zr-.1,zr+.05,'paint_black','LampGlass',**n) if q>0 else b.box(x-.75,x+.55,yr-.85,yr+.55,zr-.1,zr+.05,'paint_black','LampGlass',**n); b.box(x-.36,x+.36,yr+.02,yr+.42,zr-.05,zr+.09,'neon_red','TailLight',nc=1); b.box(x-.36,x+.36,yr-.34,yr-.06,zr,zr+.08,'neon_amber','Blinker',**n); b.box(x-.36,x+.36,yr-.70,yr-.42,zr,zr+.08,'white','BackLight',**n)
    plate(b,yf-1.1,zf-.02,-1); plate(b,yr-1.1,zr+.02,1)
CARS=dict(   # length, width, wheel radius, arch, crease, belt height, roof height, screen foot/top z, back glass top/foot z, half width of the roof, seats rows, top speed, title, lamps, wheels, tail
 saloon=(17,7.4,1.4,1.6,3.12,3.95,6.3,-3.5,-.8,3.1,5.7,2.72,(-.3,3.0),85,'City Saloon','slim',0,'boot'),
 suv=(16.8,7.9,1.6,1.84,3.58,4.6,7.2,-4.0,-2.0,6.7,7.9,3.02,(-1,2.4),78,'Family Camel','twin',0,'hatch'),
 sports=(16.8,7.7,1.48,1.66,3.22,3.62,5.75,-3.0,.2,2.7,6.7,2.45,(.9,),120,'Sandfox Sport','slant',1,'boot'),
 hatch=(13.8,7.1,1.36,1.55,3.0,3.95,6.4,-3.5,-1.4,4.9,6.4,2.62,(-.5,2.6),76,'Little Sparrow','round',0,'hatch'),
 pickup=(18.6,7.9,1.6,1.84,3.58,4.5,7.0,-4.0,-2.0,2.35,2.95,3.0,(-.6,),80,'Desert Pickup','bar',2,'bed'))
def car(b,kind='saloon',paint='paint_blue',seats='cognac',extra=None):
    L,W,r,a,yc,HB,HR,wf,wt,gt,gf,ht,rows,top,title,lampkind,rim,tail=CARS[kind]; h=W/2; l=L/2; zf,zr=-l+2.95,l-3.05; y0=.88 if kind in('saloon','sports','hatch') else 1.15; name={'taxi':'City Taxi','patrol':'Patrol Car','doctor':'Clinic Car'}.get(extra,title); clad='dark' if kind in('suv','pickup') else paint
    n=dict(nc=1,noq=1); ybm=yc-1.02; low=kind=='sports'
    if tail=='hatch': gf=l-.5
    with b.group('Car'):
        chassis(b,W-.3,L-.6,y0,3.3,name,top,zr-zf); b.box(-h+1.3,h-1.3,y0-.1,yc-.25,-l+.7,l-.7,'dark','Under',nc=1); [b.box(s*(h-1.35),s*(h-.2),yc-.12,yc-.03,z-a,z+a,'dark','WheelRoof',**n) for s in(-1,1) for z in(zf,zr)]
        # the lines around the car, seen from above: K at the crease (widest), E the edge of bonnet, belt and boot
        K0,K1,K2=(h-1.5,-l+.12),(h-.42,-l+.6),(h,-l+1.28); R0,R1,R2=(h-1.35,l-.1),(h-.40,l-.5),(h,l-1.2); yn=yc+(HB-yc)*(.62 if not low else .75); bz=gf-.1 if tail=='boot' else l-1.2 if tail=='hatch' else gf+.2
        for s in(-1,1):
            side(b,s,h,K2[1],R2[1],y0,yc,((zf,r,a),(zr,r,a)),paint); p=lambda q,y:(s*q[0],y,q[1])
            E1=(s*(h-.66),yn,-l+1.05); E3=(s*(h-.34),HB,wf+.25); E4=(s*(h-.34),HB,bz); E5=(s*(h-.34),HB,R2[1]); E6=(s*(h-1.35),HB-.05,l-.32); k3,k4=(s*h,yc,wf+.25),(s*h,yc,bz)
            q=dict(t=.12,name='BodyMid',side=0,nc=1); b.tri(p(K0,yc),p(K1,yc),E1,paint,**q); b.tri(p(K1,yc),p(K2,yc),E1,paint,**q); b.tri(p(K2,yc),k3,E3,paint,**q); b.tri(p(K2,yc),E3,E1,paint,**q)
            if tail!='bed':
                b.quad(k3,k4 if tail=='boot' else p(R2,yc),E4 if tail=='boot' else E5,E3,paint,**q)
                if tail=='boot': b.quad(k4,p(R2,yc),E5,E4,paint,**q)
                b.tri(p(R2,yc),p(R1,yc),E5,paint,**q); b.quad(p(R1,yc),p(R0,yc),E6,E5,paint,**q)
            else: b.quad(k3,p(R2,yc),E5,E3,paint,**q); b.quad(p(R2,yc),p(R1,yc),(s*(h-.40),HB,l-.62),E5,paint,**q)
            # corners of the bumpers, the lip and the sill
            facet(b,(s*K1[0],K1[1]),(s*K2[0],K2[1]),y0,yc,paint,'Bumper'); facet(b,(s*K0[0],K0[1]),(s*K1[0],K1[1]),y0,ybm,paint,'Bumper',out=.05); facet(b,(s*K0[0],K0[1]),(s*K1[0],K1[1]),ybm,yc,'paint_black','LampGlass'); facet(b,(s*R1[0],R1[1]),(s*R2[0],R2[1]),y0,yc,paint,'Bumper'); facet(b,(s*R0[0],R0[1]),(s*R1[0],R1[1]),y0,yc-.62,paint,'Bumper',out=.05); facet(b,(s*R0[0],R0[1]),(s*R1[0],R1[1]),yc-.62,yc,'lamp_red','TailLamp'); facet(b,(s*R0[0],R0[1]),(s*R1[0],R1[1]),yc-.34,yc-.22,'neon_red','TailLight',t=.05,out=.03)
            facet(b,(s*K0[0],K0[1]),(s*K1[0],K1[1]),y0-.16,y0+.1,'dark','Lip',out=.12); facet(b,(s*K1[0],K1[1]),(s*K2[0],K2[1]),y0-.16,y0+.1,'dark','Lip',out=.08)
            b.box(s*(h-.3),s*(h+.05),y0-.14,y0+.28,zf+a+.02,zr-a-.02,'dark' if kind!='saloon' else paint,'Sill',nc=1); b.box(s*(h-.2),s*(h+.035),y0+.62,y0+.72,zf+a+.35,zr-a-.3,paint,'DoorLine2',**n)
            # doors: gaps, handles, a filler cap
            for z in ((wf+.55,(wt+gt)/2+.25,min(gf-1.0,zr-a+.55)) if len(rows)>1 else (wf+.55,min(gt+.35,zr-a+.3))): b.box(s*(h-.03),s*(h+.012),y0+.32 if z<zr-a-.1 else yc-.25,yc+.02,z-.022,z+.022,'black','DoorGap',**n); b.beam((s*(h+.004),yc,z),(s*(h-.336),HB,z),.04,.03,'black','DoorGap',up=(0,0,1),**n)
            for z in (((wt+gt)/2-.35,gt+.0) if len(rows)>1 else (gt-.3,)): b.box(s*(h-.10),s*(h+.02),yc+.22,yc+.38,z-.42,z+.42,'paint_silver' if kind!='sports' else 'paint_black','Handle',**n)
            # mirror
            zz=wf+1.0; b.rod((s*(h-.4),HB+.05,zz),(s*(h+.12),HB+.26,zz),.12,'dark','MirrorArm',**n); b.oval(s*(h+.28),HB+.36,zz-.05,.72,.46,.44,paint,'Mirror'); b.box(s*(h+.02),s*(h+.54),HB+.20,HB+.52,zz+.14,zz+.19,'mirror','MirrorGlass',**n)
        b.cyl(-h+.06,yc+.40,zr-.2,.5,.1,paint,'x','FuelCap',**n) if tail!='bed' else None
        for zw in(zf,zr): lips(b,h,zw,r,a,y0,clad,.26 if clad=='dark' else .13)
        # front
        x0=K0[0]; z=-l+.12; b.box(-x0,x0,y0,ybm,z-.05,z+.12,paint,'Bumper',nc=1); b.box(-x0-.02,x0+.02,y0-.16,y0+.1,z-.12,z+.1,'dark','Lip',nc=1); b.box(-x0,x0,ybm,yc,z,z+.14,'paint_black','Grille',nc=1); g=1.25 if lampkind!='bar' else 1.7
        b.box(-1.55,1.55,y0+.14,ybm-.22,z-.07,z,'black','Intake',**n); [b.box(-1.5,1.5,y,y+.05,z-.10,z-.05,'dark','IntakeBar',**n) for y in(y0+.30,y0+.50)]
        [b.box(-g,g,ybm+.18+i*.25,ybm+.24+i*.25,z-.05,z+.02,'paint_silver' if i==2 else 'steel','GrilleBar',**n) for i in range(3)]; plate(b,y0+.62 if not low else y0+.5,z-.09,-1)
        for s in(-1,1):                                                   # head lamps, each kind its own look
            ym=(ybm+yc)/2+.05; dx,dz=K1[0]-K0[0],K1[1]-K0[1]; ang=math.degrees(math.atan2(dz,dx))
            if lampkind=='round': c_=(s*(h-1.55),ym,z-.02); b.cyl(c_[0],ym,z-.05,.92,.12,'paint_silver','z','LampRing',**n); b.cyl(c_[0],ym,z-.08,.76,.12,'neon_white','z','LampDisc',**n); b.box(c_[0]-.25,c_[0]+.25,ym-.25,ym+.25,z-.12,z-.06,'neon_white','HeadLight',nc=1)
            else:
                lamp(b,s*(x0-.46),ym+.04,z-.02,.84,.26 if lampkind!='slim' else .21); b.box(s*(x0-.90),s*(x0-.05),ybm+.10,ybm+.17,z-.05,z,'neon','DayLight',**n)
            facet(b,(s*(K0[0]+.12),K0[1]+.053),(s*(K1[0]-.16),K1[1]-.071),ym-.0,ym+.08,'neon_white','LampSide',t=.05,out=.02); facet(b,(s*(K0[0]+.05),K0[1]+.022),(s*(K1[0]-.06),K1[1]-.027),ybm+.10,ybm+.18,'neon','DayLight',t=.05,out=.025); facet(b,(s*(K1[0]+.05),K1[1]+.08),(s*(K1[0]+.24),K1[1]+.39),ym-.12,ym+.10,'lamp_amber','Blinker',t=.05,out=.02)
            b.box(s*1.75,s*(x0-.05),y0+.25,y0+.62,z-.075,z-.02,'black','FogHole',**n); b.cyl(s*(1.95),y0+.44,z-.08,.26,.05,'neon','z','FogLamp',**n)
        # bonnet with gaps
        b.deck(-l+.12,yc,K0[0],-l+1.05,yn,h-.66,paint,.12,'Bonnet',nc=1); b.deck(-l+1.05,yn,h-.66,wf+.25,HB,h-.34,paint,.12,'Bonnet',nc=1)
        [b.rod((s*(h-.80),yn+.005,-l+1.08),(s*(h-.55),HB+.005,wf+.1),.035,'black','BonnetGap',**n) for s in(-1,1)]; [b.rod((s*1.25,yn+.0,-l+1.2),(s*1.5,HB+.0,wf-.2),.09,paint,'BonnetFold',**n) for s in(-1,1)]; b.box(-ht+.1,ht-.1,HB-.02,HB+.05,wf-.05,wf+.35,'dark','Cowl',**n)
        if low: [b.box(s*.55,s*1.05,HB-.14,HB+.03,-l+3.6,-l+4.4,'black','BonnetVent',**n) for s in(-1,1)]
        # cabin: planes that lean inwards
        yr=HR-.18; xb=h-.42; Lv=math.hypot(xb-ht,yr-HB); ge=gf if tail!='hatch' else l-1.2; gw=ge-(1.15 if tail=='boot' else .75 if tail=='hatch' else .3)
        for s in(-1,1):
            O=[s*xb,HB,0]; U=[0,0,1]; V=[s*(ht-xb)/Lv,(yr-HB)/Lv,0]; at_=lambda u,v:[O[0]+V[0]*v,O[1]+V[1]*v,u]; f=.24
            b.shape(O,U,V,[(wf+.72,.05),(gw,.05)],[(wf+.72,.05),(wt+.24,Lv-f),(gt-.30,Lv-f),(gw,.05)] if gw>gt-.3 else [(wf+.72,.05),(wt+.24,Lv-f),(gw,Lv-f)],.07,'carglass','SideGlass',s)
            b.beam((s*(xb-.04),HB-.05,wf+.22),(s*(ht-.04),yr,wt),.24,.26,paint,'Pillar',nc=1); b.rod((s*(ht-.05),yr,wt-.02),(s*(ht-.05),yr,gt+.02),.34,paint,'RoofRail',nc=1)
            if tail=='boot': b.quad(at_(gw,0),at_(gf+.05,0),at_(gt,Lv),at_(gt-.36,Lv-.05),paint,.16,'Pillar',-s)
            elif tail=='hatch': b.quad(at_(gw,0),at_(ge,0),at_(gt,Lv),at_(gt-.36,Lv-.05),paint,.16,'Pillar',-s); b.tri((s*xb,HB-.02,ge),(s*(h-1.0),HB-.02,gf+.02),(s*(ht-.05),yr,gt),paint,.16,'Pillar')
            else: b.quad(at_(gw,0),at_(gf,0),at_(gt+.02,Lv),at_(gw,Lv),paint,.16,'Pillar',-s)
            if len(rows)>1: zm=(wt+gt)/2+.25; b.shape(O,U,V,[(zm-.13,0),(zm+.13,0)],[(zm-.13,Lv-.1),(zm+.13,Lv-.1)],.12,'paint_black','DoorPost',s); zq=gt-.15; tail!='boot' and b.shape(O,U,V,[(zq-1.05,0),(zq-.90,0)],[(zq-1.05,Lv-.1),(zq-.90,Lv-.1)],.11,'paint_black','DoorPost',s)
            b.shape([O[0]+s*.03,O[1],0],U,V,[(wf+.55,-.03),(gw+.12,-.03)],[(wf+.55,.06),(gw+.12,.06)],.07,'steel' if kind!='sports' else 'dark','BeltTrim',s)
        b.deck(wf+.2,HB-.02,xb-.06,wt,yr+.02,ht-.10,'carglass',.09,'WindScreen',nc=1); fw=xb-.10 if tail=='boot' else h-1.05 if tail=='hatch' else ht+.1; b.deck(gt,yr+.02,ht-.10,gf,HB-.02,fw,'carglass',.09,'BackGlass',nc=1)
        q=(gt-wt)*.16+.2; b.deck(wt-.03,yr+.04,ht-.02,wt+q,HR,ht-.02,paint,.12,'Roof',nc=1); b.box(-ht+.02,ht-.02,HR-.12,HR,wt+q,gt-q,paint,'Roof',nc=1); b.deck(gt-q,HR,ht-.02,gt+.03,yr+.04,ht-.02,paint,.12,'Roof',nc=1)
        d=unit([0,yr-HB,wt-wf]); [b.rod((x,HB+.10+d[1]*.1,wf+.18),(x+1.35,HB+.16+d[1]*.35,wf+.02+d[2]*.62),.06,'black','Wiper',**n) for x in(-2.0,-.1)]; b.box(-.42,.42,yr-.55,yr-.28,wt+.05,wt+.16,'dark','InsideMirror',**n)
        # the back
        z=l-.1; w=R0[0]; b.box(-w,w,y0,yc-.62,z-.12,z+.05,paint,'Bumper',nc=1); b.box(-w,w,yc-.62,yc,z-.14,z,'paint_black','BackPanel',nc=1); b.box(-w,w,yc-.34,yc-.22,z-.05,z+.035,'neon_red','TailStrip',**n); [b.box(s*(w-.7),s*w,yc-.56,yc-.04,z-.05,z+.02,'lamp_red','TailLamp',nc=1) for s in(-1,1)]; [b.box(s*(w-.98),s*(w-.76),yc-.5,yc-.1,z-.05,z+.02,'lamp_amber','Blinker',**n) for s in(-1,1)]
        b.box(-w+.5,w-.5,y0-.12,y0+.34,z-.2,z+.09,'dark','Diffuser',nc=1); plate(b,y0+.72,z+.05,1); [b.cyl(s*1.75,y0+.1,z,.34,.3,'steel','z','Exhaust',**n) for s in(-1,1)]; [b.box(x-.03,x+.03,y0-.12,y0+.3,z+.06,z+.16,'black','Fin',**n) for x in(-.9,-.3,.3,.9)]
        if tail!='bed': b.quad((-w,yc,z-.02),(w,yc,z-.02),(w,HB-.05,l-.32),(-w,HB-.05,l-.32),paint,.12,'BootBack')
        if tail=='boot':
            b.deck(gf-.12,HB,h-.34,R2[1],HB,h-.34,paint,.12,'Boot',nc=1); b.deck(R2[1],HB,h-.34,l-.32,HB-.05,w,paint,.12,'Boot',nc=1); [b.box(s*(h-.72)-.018,s*(h-.72)+.018,HB-.02,HB+.008,gf+.1,l-.9,'black','BootGap',**n) for s in(-1,1)]
            if low: b.slope(-h+.55,h-.55,l-1.5,HB+.62,l-.35,HB+.86,.12,'paint_black','Spoiler',nc=1); [b.box(s*1.9-.06,s*1.9+.06,HB-.03,HB+.70,l-1.05,l-.65,'dark','SpoilerLeg',nc=1) for s in(-1,1)]; [b.box(s*(h-.62),s*(h-.50),HB+.45,HB+.95,l-1.55,l-.3,'paint_black','SpoilerEnd',nc=1) for s in(-1,1)]
            else: b.box(-w+.1,w-.1,HB-.04,HB+.07,l-.52,l-.30,paint,'BootLip',nc=1)
        if tail=='hatch': b.deck(R2[1],HB-.03,xb,gf+.1,HB-.05,h-1.0,paint,.12,'BackEdge',nc=1); b.box(-ht+.15,ht-.15,yr+.02,yr+.16,gt-.25,gt+.75,paint,'RoofSpoiler',nc=1); b.box(-.9,.9,yr-.02,yr+.03,gt+.70,gt+.77,'neon_red','BrakeLight',**n); b.rod((-.1,HB+.12,gf-.1),(1.0,HB+.42,gf-.32),.05,'black','Wiper',**n)
        if tail=='bed':
            u,v=gf+.2,l-.62; b.box(-h+.45,h-.45,yc-.1,yc+.05,u,v,'dark','BedFloor',nc=1); [b.box(s*(h-.62),s*(h-.32),yc,HB+.06,u,v,paint,'BedSide',nc=1) for s in(-1,1)]; [b.box(s*(h-.66),s*(h-.26),HB+.04,HB+.12,u,v+.1,'dark','BedRail',nc=1) for s in(-1,1)]; b.box(-h+.45,h-.45,yc,HB+.04,l-.66,l-.42,paint,'TailGate',nc=1); b.box(-.6,.6,HB-.42,HB-.26,l-.43,l-.39,'dark','GateHandle',**n); b.box(-h+.5,h-.5,yc,HB+.06,u,u+.2,paint,'BedFront',nc=1); [b.box(-h+.6+i*.62,-h+.8+i*.62,yc+.04,yc+.09,u+.2,v,'black','BedRib',**n) for i in range(11)]
            [b.rod((s*(ht-.1),HB,u+.25),(s*(ht-.25),HR-.1,u+.35),.2,'dark','RollBar',nc=1) for s in(-1,1)]; b.rod((-ht+.25,HR-.1,u+.35),(ht-.25,HR-.1,u+.35),.2,'dark','RollBar',nc=1)
        # inside
        b.box(-h+.5,h-.5,1.5,1.62,wf,min(gf,l-1)-.4,'dark','CarFloor',nc=1); b.box(-h+.6,h-.6,2.3,HB-.22,wf+.25,wf+1.15,'dark','Dash',nc=1); b.cyl(0,HB-.24,wf+1.0,.36,W-1.3,'dark','x','DashTop',**n); b.box(-.55,.55,HB-.45,HB+.05,wf+1.14,wf+1.2,'neon_blue','CarScreen',**n,hx='#bfe3ff'); b.box(-.42,.42,1.62,2.5,wf+1.1,rows[0]+.9,'dark','Console',nc=1); yseat=2.15 if kind!='sports' else 1.75
        for i,z in enumerate(rows):
            for s in(-1,1): carseat(b,s*1.55,z,yseat,seats,i==0 and s<0,i>0)
        wheelhand(b,-1.55,yseat+1.35,rows[0]-1.75)
        for k,x,z in(('FL',-h+.45,zf),('FR',h-.45,zf),('RL',-h+.45,zr),('RR',h-.45,zr)): wheel(b,k,x,z,r,.95,'paint_silver',rim)
        if kind=='suv': [(b.cyl(s*(ht-.42),HR+.24,(wt+gt)/2,.12,gt-wt-2.2,'paint_silver','z','RoofBar',**n),[b.box(s*(ht-.42)-.05,s*(ht-.42)+.05,HR-.02,HR+.22,z-.1,z+.1,'dark','RoofBarFoot',**n) for z in(wt+1.4,gt-1.4)]) for s in(-1,1)]
        if kind!='pickup': b.oval(0,HR+.10,gt-.9,.16,.24,.55,paint,'Aerial')
        if extra=='taxi': b.box(-1.3,1.3,HR+.08,HR+.75,.6,1.4,'neon_amber','TaxiSign',nc=1); b.box(-1.0,1.0,HR,HR+.1,.7,1.3,'dark','TaxiFoot',**n); b.sign(0,HR+.42,.59,2.4,.55,'TAXI',st='yellow',color='#2b2a2a',d=.04); [b.box(s*(h+.0),s*(h+.03),yc-.42+.17*(i%2),yc-.25+.17*(i%2),zf+a+.4+.34*i,zf+a+.74+.34*i,'dark','TaxiCheck',**n) for s in(-1,1) for i in range(int((zr-zf-2*a-.8)/.34))]
        if extra=='patrol': b.box(-2,2,HR+.04,HR+.18,.3,1.3,'dark','LightBar',nc=1); [b.box(s*.75,s*1.95,HR+.18,HR+.58,.35,1.25,('neon_red','neon_blue')[s>0],'Beacon',nc=1) for s in(-1,1)]; b.box(-.7,.7,HR+.18,HR+.5,.4,1.2,'white','LightBar',**n); [b.box(s*(h+.0),s*(h+.03),yc-.95,yc-.35,zf+a+.3,zr-a-.25,'blue','PatrolStripe',**n) for s in(-1,1)]; [b.sign(0,0,0,1,1,'',st='blue') for _ in()]
        if extra=='doctor': b.box(-.35,.35,HR,HR+.05,.2,2.6,'teal','Plus',nc=1); b.box(-1.2,1.2,HR,HR+.04,1.05,1.75,'teal','Plus',nc=1); b.box(-1,1,HR+.02,HR+.44,-.5,.1,'neon_green','Beacon',nc=1); [b.box(s*(h+.0),s*(h+.03),yc-.9,yc-.55,zf+a+.3,zr-a-.25,'teal','ClinicStripe',**n) for s in(-1,1)]
def van(b,paint='paint_white',stripe='teal',text='FRESH BASKET',title='Delivery Van'):
    L,W,H=20,8.4,9.6; h=W/2; l=L/2; r=1.5; zf,zr=-l+3.2,l-3.6; a=1.76; y0=1.05; n=dict(nc=1,noq=1); f=-l+.3
    with b.group('Car'):
        chassis(b,W-.3,L-.6,1.1,3.6,title,66,zr-zf); b.box(-h+1.35,h-1.35,.95,3.2,-l+.8,l-.6,'dark','Under',nc=1); [b.box(s*(h-1.4),s*(h-.2),3.28,3.36,z-a,z+a,'dark','WheelRoof',**n) for s in(-1,1) for z in(zf,zr)]
        A,F,B=(-l+3.7,8.6),(-l+1.7,5.05),(-l+.9,4.35)                      # top and foot of the screen, front edge of the nose
        for s in(-1,1):
            side(b,s,h,-l+1.3,l-.2,y0,3.4,((zf,r,a),(zr,r,a)),paint); b.box(s*(h-.14),s*h,3.4,H-.5,-l+7,l-.2,paint,'Box',nc=1); b.shape([s*h,0,0],[0,0,1],[0,1,0],[(-l+1.3,3.4),(-l+7,3.4)],[(-l+1.3,4.5),(F[0]+.3,5.05),(-l+7,5.05)],.14,paint,'Door',s); b.shape([s*(h-.05),0,0],[0,0,1],[0,1,0],[(F[0]+1.0,5.1),(-l+6.6,5.1)],[(F[0]+1.0,5.7),(A[0]+.55,H-1.1),(-l+6.6,H-1.1)],.08,'carglass','SideGlass',s)
            b.beam((s*(h-.16),F[1]-.1,F[0]),(s*(h-.16),A[1],A[0]),.32,.34,paint,'Pillar',nc=1); b.box(s*(h-.2),s*h,5.05,H-.5,-l+6.6,-l+7,paint,'Pillar',nc=1); b.box(s*(h-.14),s*h,H-1.1,H-.5,A[0],-l+7,paint,'RoofSide',nc=1); b.rod((s*(h-.42),H-.42,A[0]+.3),(s*(h-.42),H-.42,l-.3),.84,paint,'RoofEdge',nc=1)
            facet(b,(s*(h-1.2),f),(s*(h-.35),f+.35),y0,4.35,paint,'Bumper'); facet(b,(s*(h-.35),f+.35),(s*h,-l+1.3),y0,4.4,paint,'Bumper'); b.quad((s*(h-1.2),4.35,f),(s*h,4.4,-l+1.3),(s*(h-.2),5.05,F[0]+.1),(s*(h-1.2),5.0,F[0]),paint,.14,'NoseSide')
            b.box(s*(h-.02),s*(h+.03),4.2,4.75,-l+7.2,l-.5,stripe,'Stripe',nc=1); [b.box(s*(h-.02),s*(h+.012),y0+.3 if q<2 else 3.4,5.0 if q<2 else 9.0,z-.025,z+.025,'black','DoorGap',**n) for q,z in enumerate((-l+3.0,-l+6.9,2.2,5.4))]; b.box(s*h,s*(h+.06),4.55,4.72,-l+5.9,-l+6.6,'dark','Handle',**n); b.box(s*h,s*(h+.05),5.2,5.34,-1.2,5.2,'dark','DoorTrack',**n)
            b.rod((s*(h-.2),5.4,-l+3.0),(s*(h+.4),5.7,-l+2.9),.12,'dark','MirrorArm',**n); b.box(s*(h+.18),s*(h+.72),5.3,6.6,-l+2.7,-l+2.95,'dark','Mirror',nc=1); b.box(s*(h+.23),s*(h+.67),5.4,6.5,-l+2.95,-l+2.98,'mirror','MirrorGlass',**n)
            with b.at(s*(h+.03),7.0,1.8,'R' if s>0 else 'L'): b.sign(0,0,0,9,1.8,text,st=stripe,color='#ffffff',d=.06)
            b.box(s*(h-.3),s*(h+.06),y0-.12,y0+.22,zf+a+.02,zr-a-.02,'dark','Sill',nc=1); lamp(b,s*(h-.62),3.55,f-.02+.18,.9,.62)
        for zw in(zf,zr): lips(b,h,zw,r,a,y0,'dark',.24)
        b.box(-h+1.2,h-1.2,y0,4.35,f,f+.14,paint,'Nose',nc=1); b.deck(f,4.35,h-1.2,F[0],5.02,h-1.2,paint,.14,'NoseTop',nc=1); b.box(-2.3,2.3,2.7,4.05,f-.05,f,'paint_black','Grille',nc=1); [b.box(-2.2,2.2,2.86+.27*i,2.94+.27*i,f-.09,f-.04,'steel','GrilleBar',**n) for i in range(5)]; b.box(-h+1.0,h-1.0,y0-.1,2.35,f-.16,f+.05,'dark','Bumper2',nc=1); plate(b,1.75,f-.17,-1)
        b.deck(F[0],F[1]-.05,h-.3,A[0],A[1],h-.3,'carglass',.1,'WindScreen',nc=1); [b.rod((x,F[1]+.08,F[0]-.02),(x+1.6,F[1]+.62,F[0]+.22),.07,'black','Wiper',**n) for x in(-2.4,-.1)]; b.deck(A[0]-.05,A[1]-.02,h-.42,A[0]+1.0,H,h-.42,paint,.14,'Roof',nc=1); b.box(-h+.42,h-.42,H-.14,H,A[0]+1.0,l-.2,paint,'Roof',nc=1); [b.box(-h+.6,h-.6,H,H+.06,z-.09,z+.09,paint,'RoofRib',**n) for z in(-3,-.4,2.2,4.8,7.4)]
        b.box(-h+.05,h-.05,y0,H-.42,l-.34,l-.2,paint,'BackDoor',nc=1); b.box(-.035,.035,y0+.3,H-.6,l-.21,l-.18,'black','DoorGap',**n); [b.box(s*.7,s*2.9,5.6,8.2,l-.22,l-.16,'carglass','BackGlass',nc=1) for s in(-1,1)]; [b.cyl(s*.35,4.9,l-.12,.12,1.4,'steel','y','DoorBar',**n) for s in(-1,1)]; [b.box(s*(h-.16),s*(h+.02),y,y+.4,l-.42,l-.12,'dark','Hinge',**n) for s in(-1,1) for y in(3.2,7.6)]; b.box(-h+.2,h-.2,y0-.15,y0+.45,l-.3,l+.08,'dark','Bumper2',nc=1)
        [(b.box(s*(h-.55),s*(h-.12),2.0,4.0,l-.21,l-.12,'neon_red','TailLight',nc=1),b.box(s*(h-.55),s*(h-.12),2.0,2.5,l-.2,l-.1,'neon_amber','Blinker',**n)) for s in(-1,1)]; plate(b,2.2,l-.18,1)
        b.box(-h+.4,h-.4,1.9,2.05,-l+2.4,-l+7,'dark','CarFloor',nc=1); b.box(-h+.4,h-.4,3,4.85,-l+2.2,-l+3.3,'dark','Dash',nc=1); b.box(-.6,.6,4.4,5.2,-l+3.3,-l+3.36,'neon_blue','CarScreen',**n,hx='#bfe3ff')
        for s in(-1,1): carseat(b,s*1.9,-l+5.4,2.7,'char',s<0)
        wheelhand(b,-1.9,4.4,-l+3.9)
        for k,x,z in(('FL',-h+.5,zf),('FR',h-.5,zf),('RL',-h+.5,zr),('RR',h-.5,zr)): wheel(b,k,x,z,r,.95,'paint_silver',2)
def bus(b,paint='teal',title='City Bus'):
    """walk in through the open door on the right, sit anywhere, or drive it"""
    L,W,H=34,9.6,11; h=W/2; l=L/2; r=1.7; zf,zr=-l+5.6,l-7; a=2.0; n=dict(nc=1,noq=1)
    with b.group('Car'):
        chassis(b,W-.4,L-.6,1.0,1.9,title,55,zr-zf); b.box(-h+1.5,h-1.5,.9,1.75,-l+.5,l-.5,'dark','Under',nc=1); b.box(-h+.15,h-.15,1.75,1.95,-l+.3,l-.3,'rubber','BusFloor',nc=1)
        dz=(-l+1,-l+3.45)                                                    # doorway on the right
        for s in(-1,1):
            z0=-l+.25; side(b,s,h,z0 if s<0 else dz[1],l-.25,.95,4.55,((zf,r,a),(zr,r,a)),paint); b.box(s*(h-.28),s*(h+.03),2.35,2.6,zf+a+.1,zr-a-.1,'whiteboard','BusLine',**n)
            b.box(s*(h-.13),s*(h-.05),4.55,9.05,z0+.15 if s<0 else dz[1]+.05,l-.4,'carglass','SideGlass',nc=1); b.box(s*(h-.22),s*h,9.05,H-.45,z0,l-.25,paint,'BodyTop',nc=1); b.rod((s*(h-.45),H-.45,z0+.1),(s*(h-.45),H-.45,l-.35),.9,'whiteboard','RoofEdge',nc=1); b.box(s*(h-.24),s*(h+.02),4.45,4.62,z0 if s<0 else dz[1],l-.25,'dark','GlassFrame',**n)
            for i in range(7): z=dz[1]+.12+i*(l-.55-dz[1]-.12)/6; b.box(s*(h-.24),s*(h-.01),4.55,9.05,z-.11,z+.11,'paint_black','Pillar',nc=1); (i<6 and b.box(s*(h-.15),s*(h-.02),8.0,8.08,z+.1,z+(l-.55-dz[1])/6-.1,'paint_black','GlassLine',**n))
            [b.box(s*(h-.02),s*(h+.012),1.3,3.9,z-.02,z+.02,'black','Hatch',**n) for z in(-3.2,.4,3.6)]
            b.rod((s*(h-.4),9.6,-l+.1),(s*(h+.45),9.3,-l-.75),.16,'dark','MirrorArm',**n); b.box(s*(h+.18),s*(h+.74),7.5,9.2,-l-.95,-l-.62,'dark','Mirror',nc=1); b.box(s*(h+.23),s*(h+.69),7.6,9.1,-l-.62,-l-.58,'mirror','MirrorGlass',**n)
            with b.at(s*(h+.02),9.8,2,'R' if s>0 else 'L'): b.sign(0,0,0,14,1.0,'CITY BUS',st='whiteboard',color='#2f6f6d',d=.04)
            facet(b,(s*(h-.95),-l),(s*h,-l+.55),.95 if s<0 else .95,4.4,paint,'Front'); facet(b,(s*(h-.95),-l),(s*h,-l+.55),4.4,9.1,'carglass','CornerGlass',t=.1); facet(b,(s*(h-.95),-l),(s*h,-l+.55),9.1,H-.3,paint,'Front')
        for zw in(zf,zr): lips(b,h,zw,r,a,.95,'dark',.2)
        for z in dz: b.box(h-.2,h-.02,1.0,9.05,z-.07,z+.07,'steel','DoorPost',nc=1)
        for z,t in((dz[0]+.1,-1),(dz[1]-.1,1)): b.box(h-1.2,h-.25,2.05,8.9,z-.04,z+.04,'carglass','DoorLeaf',nc=1); b.cyl(h-.45,5.4,z+t*-.12,.1,3.4,'yellow',name='DoorBar',**n)
        b.box(-h+.4,h-.4,H-.12,H+.03,-l+.35,l-.3,'whiteboard','Roof',nc=1); b.box(-2.2,2.2,H,H+.55,2,8,'whiteboard','RoofUnit',nc=1); [b.cyl(x,H+.56,5,1.5,.08,'dark',name='RoofFan',**n) for x in(-1.1,1.1)]; b.box(-1.4,1.4,H,H+.2,-9,-6.6,'whiteboard','RoofHatch',**n)
        q=h-.95; b.box(-q,q,.95,4.4,-l,-l+.16,paint,'Front',nc=1); b.box(-q,q,4.4,9.1,-l+.02,-l+.12,'carglass','WindScreen',nc=1); b.box(-q,q,9.1,H-.1,-l,-l+.2,'paint_black','Front2',nc=1); b.sign(0,9.95,-l,7,1.3,'1  OLD TOWN',st='black',color='#ffc24d',d=.06); b.box(-q,q,.85,1.5,-l-.1,-l+.1,'dark','Bumper',nc=1); [b.rod((x,4.55,-l-.05),(x+1.9,6.6,-l-.05),.09,'black','Wiper',**n) for x in(-2.9,.2)]; b.box(-2.4,2.4,3.4,4.1,-l-.03,-l,'paint_black','Grille',**n); [b.box(-2.3,2.3,3.5+.2*i,3.56+.2*i,-l-.06,-l-.02,'steel','GrilleBar',**n) for i in range(3)]
        b.box(-h+.25,h-.25,.95,4.6,l-.25,l,paint,'Back',nc=1); b.box(-h+.25,h-.25,4.6,9,l-.14,l-.02,'carglass','BackGlass',nc=1); b.box(-h+.25,h-.25,9,H-.3,l-.25,l,paint,'Back',nc=1); [b.box(-2.6,2.6,1.7+.26*i,1.82+.26*i,l-.02,l+.04,'dark','EngineGrille',**n) for i in range(7)]; b.box(-h+.3,h-.3,.85,1.35,l-.1,l+.12,'dark','Bumper',nc=1); lights(b,W-.7,-l,l,2.6,3.2)
        carseat(b,-2.6,-l+3.2,3,'char',True); wheelhand(b,-2.6,4.5,-l+1.5); b.box(-4.2,-1,1.95,3.7,-l+.3,-l+1.1,'dark','Dash',nc=1); b.box(-4.3,-.9,1.95,5.4,-l+4.9,-l+5.0,'carglass','DriverWall',nc=1); b.box(-.7,-.1,1.95,4.6,-l+1.2,-l+1.7,'grey','TicketBox',nc=1); b.box(-.65,-.15,4.6,5.0,-l+1.25,-l+1.35,'neon_blue','TicketScreen',**n)
        for i in range(6):
            for s in(-1,1):
                z=-l+8.4+3.9*i; b.box(s*1.0,s*4.5,2.75,2.9,z-.6,z+.7,'dark','SeatFrame',**n); b.box(s*1.3,s*1.45,1.95,2.8,z-.4,z+.4,'steel','SeatLeg',**n)
                for q in(0,1): x=s*(3.55-1.95*q); b.box(x-.88,x+.88,2.95,3.2,z-.85,z+.85,'navy','Seat',seat=1,nc=1); b.slope(x-.84,x+.84,z+.82,3.1,z+1.05,5.5,.22,'navy','SeatBack',nc=1); b.cyl(x,5.5,z+1.06,.26,1.68,'navy','x','SeatTop',**n); b.box(x-.6,x+.6,5.6,5.72,z+1.0,z+1.1,'yellow','SeatGrip',**n)
        for s in(-1,1): b.cyl(s*.9,8.6,1.5,.16,22,'yellow','z','HandRail',nc=1); [b.box(s*.9-.03,s*.9+.03,8.0,8.6,z-.2,z+.2,'dark','HandLoop',**n) for z in(-6,-2,2,6,10)]
        [b.cyl(.95*s,5.3,z,.14,6.6,'yellow',name='HandPole',**n) for s,z in((1,-8.6),(-1,-4.8),(1,3),(-1,7))]; [b.box(-h+.3,h-.3,9.6,9.7,z-.1,z+.1,'whiteboard','CeilingRib',**n) for z in(-10,0,10)]
        for z in(-8,2,12): b.box(-1.2,1.2,H-.33,H-.13,z-.4,z+.4,'neon_white','BusLight',nc=1,**(dict(light=[16,.7]) if z==2 else {}))
        for k,x,z in(('FL',-h+.6,zf),('FR',h-.6,zf),('RL',-h+.6,zr),('RR',h-.6,zr)): wheel(b,k,x,z,r,1.0,'paint_silver',2)
def fireengine(b):
    """big red fire engine with a ladder, bell and blue lamps"""
    L,W=24,8.8; h=W/2; l=L/2; r=1.7; zf,zr=-l+3.4,l-3.4; a=2.0; c='paint_red'; n=dict(nc=1,noq=1)
    with b.group('Car'):
        chassis(b,W-.3,L-.4,1.2,3.8,'Fire Engine',72,zr-zf); b.box(-h+1.35,h-1.35,1.1,3.6,-l+.6,l-.4,'dark','Under',nc=1); [b.box(s*(h-1.4),s*(h-.2),3.7,3.78,z-a,z+a,'dark','WheelRoof',**n) for s in(-1,1) for z in(zf,zr)]
        for s in(-1,1):
            side(b,s,h,-l+.6,l,1.2,3.8,((zf,r,a),(zr,r,a)),c); b.box(s*(h-.16),s*h,3.8,4.7,-l+.6,-l+7.4,c,'CabLow',nc=1); b.shape([s*(h-.04),0,0],[0,0,1],[0,1,0],[(-l+.75,4.75),(-l+7,4.75)],[(-l+.75,8.2),(-l+7,8.2)],.08,'carglass','SideGlass',s); [b.box(s*(h-.24),s*h,4.7,8.2,z-.14,z+.14,c,'Pillar',nc=1) for z in(-l+3.6,-l+7.1)]; b.box(s*(h-.2),s*h,8.2,8.55,-l+.6,-l+7.4,c,'CabTop',nc=1); b.rod((s*(h-.35),8.56,-l+.6),(s*(h-.35),8.56,-l+7.4),.7,c,'RoofEdge',nc=1)
            facet(b,(s*(h-.9),-l),(s*h,-l+.6),1.2,4.7,c,'Front'); facet(b,(s*(h-.9),-l),(s*h,-l+.6),4.7,8.2,'carglass','CornerGlass',t=.1); facet(b,(s*(h-.9),-l),(s*h,-l+.6),8.2,8.85,c,'Front')
            b.box(s*(h-.02),s*(h+.03),3.95,4.45,-l+.6,l,'paint_white','Stripe',nc=1); [b.box(s*(h-.02),s*(h+.012),1.4 if z>-l+5.6 else 3.9,8.2,z-.025,z+.025,'black','DoorGap',**n) for z in(-l+.95,-l+3.62,-l+6.9)]; [b.box(s*h,s*(h+.07),4.15,4.32,z,z+.7,'dark','Handle',**n) for z in(-l+2.7,-l+6.0)]; [b.cyl(s*(h+.12),6.2,z,.12,2.6,'steel',name='GrabBar',**n) for z in(-l+3.9,-l+7.3)]; b.box(s*(h-.5),s*(h+.35),1.0,1.16,-l+5.6,-l+7.2,'steel','StepPlate',nc=1)
            for i in range(3):
                z0=-l+8+5.2*i; b.box(s*(h-.02),s*(h+.03),4.75,8.25,z0-.12,z0+4.82,'dark','ShutterFrame',**n); [b.box(s*h,s*(h+.05+.02*(j%2)),4.85+.42*j,5.25+.42*j,z0,z0+4.7,'paint_silver','Shutter',nc=1) for j in range(8)]; b.box(s*(h+.04),s*(h+.12),4.95,5.1,z0+1.8,z0+2.9,'dark','ShutterBar',**n)
            b.rod((s*(h-.3),7.4,-l+.2),(s*(h+.4),7.7,-l-.35),.14,'dark','MirrorArm',**n); b.box(s*(h+.15),s*(h+.68),6.2,7.8,-l-.5,-l-.25,'dark','Mirror',nc=1)
        for zw in(zf,zr): lips(b,h,zw,r,a,1.2,'dark',.24)
        q=h-.9; b.box(-q,q,1.2,4.7,-l,-l+.16,c,'Front',nc=1); b.box(-q,q,4.7,8.2,-l+.02,-l+.12,'carglass','WindScreen',nc=1); b.box(-q,q,8.2,8.85,-l,-l+.2,c,'Front',nc=1); b.box(-h+.35,h-.35,8.75,8.91,-l+.3,-l+7.4,c,'CabRoof',nc=1); b.box(-h+.05,h-.05,3.8,8.9,-l+7.25,-l+7.4,c,'CabBack',nc=1); b.box(-h-.05,h+.05,1.0,1.9,-l-.35,-l+.2,'paint_white','Bumper',nc=1); [b.rod((x,4.85,-l-.05),(x+1.8,6.6,-l-.05),.08,'black','Wiper',**n) for x in(-2.7,.2)]; b.sign(0,4.35,-l,3.6,.62,'FIRE',st=c,color='#ffffff',d=.05); b.box(-1.6,1.6,2.2,3.7,-l-.05,-l,'paint_black','Grille',nc=1); [b.box(-1.5,1.5,2.35+.27*i,2.44+.27*i,-l-.09,-l-.04,'steel','GrilleBar',**n) for i in range(5)]
        b.box(-h+.12,h-.12,3.8,8.6,-l+7.4,l-.1,c,'Body',nc=1); [b.box(x0,x1,8.5,8.72,z0,z1,'steel','BodyEdge',**n) for x0,x1,z0,z1 in((-h,-h+.2,-l+7.4,l),(h-.2,h,-l+7.4,l),(-h,h,l-.2,l))]
        for s in(-1,1): b.slope(s*1.1-.12,s*1.1+.12,-l+5.6,9.8,l+.6,11.2,.3,'paint_silver','LadderRail',nc=1); b.slope(s*1.1-.08,s*1.1+.08,-l+5.6,10.5,l+.6,11.9,.14,'paint_silver','LadderRail',nc=1); [b.beam((s*1.1,9.85+.0665*(z+l-5.6),z),(s*1.1,10.55+.0665*(z+2+l-5.6),z+2),.08,.08,'paint_silver','LadderWeb',**n) for z in range(-6,11,2)]; b.box(s*1.3-s*.7,s*1.3+s*1.7,8.95,9.55,-l+1.4,-l+2.4,'neon_blue','Beacon',nc=1); b.box(s*1.3-s*.75,s*1.3+s*1.75,8.86,8.97,-l+1.35,-l+2.45,'dark','BeaconFoot',**n)
        for i in range(13): b.cyl(0,9.86+.095*i,-l+6.6+1.42*i,.16,2.1,'paint_silver','x','LadderRung',nc=1)
        b.cyl(0,9.1,-l+9.3,2.2,1.0,'dark',name='LadderTurn',nc=1); b.box(-1.6,1.6,8.6,9.6,-l+9,-l+9.6,'paint_silver','LadderRest',nc=1); b.box(-1.6,1.6,8.6,10.6,l-2,l-1.4,'paint_silver','LadderRest',nc=1); lights(b,W-.6,-l,l,2.9,3.2)
        for i in range(8): x=-h+.55+i*(W-1.1)/7; b.tri((x-.5,4.7,l+.0),(x+.1,4.7,l+.0),(x-.2,5.5,l+.0),'yellow',.05,'Chevron')
        b.box(-2.2,2.2,5.6,8.3,l-.12,l+.02,'dark','PumpPanel',nc=1); [b.cyl(-1.5+.75*i,7.6,l+.03,.5,.06,'whiteboard','z','Dial',**n) for i in range(5)]; [b.cyl(-1.35+.9*i,6.4,l+.12,.42,.3,'brass','z','HoseTap',**n) for i in range(4)]
        with b.at(0,4.35,l,'B'): b.sign(0,0,0,5,.7,'FIRE',st=c,color='#ffffff',d=.06)
        b.box(-h+.4,h-.4,2.3,2.45,-l+.2,-l+7,'dark','CarFloor',nc=1); b.box(-h+.4,h-.4,3.4,4.62,-l+.3,-l+1.2,'dark','Dash',nc=1)
        for i,z in enumerate((-l+2.9,-l+5.4)):
            for s in(-1,1): carseat(b,s*2,z,3.1,'char',i==0 and s<0,i>0)
        wheelhand(b,-2,4.6,-l+1.5)
        for k,x,z in(('FL',-h+.55,zf),('FR',h-.55,zf),('RL',-h+.55,zr),('RR',h-.55,zr)): wheel(b,k,x,z,r,1.0,'paint_silver',2)
def buggy(b,paint='paint_orange',name='Dune Buggy'):
    """an open buggy for the sand: a frame of steel tubes, four fat tyres, two seats, no doors"""
    n=dict(nc=1,noq=1); T='BuggyFrame'
    with b.group('Car'):
        chassis(b,5.6,11.6,1.35,3.7,name,78,8.8); b.box(-2.2,2.2,1.4,1.56,-4.6,3.4,'dark','CarFloor',nc=1)
        def tube(P,d=.24,st='dark',m=T): [b.rod(p,q,d,st,m,nc=1) for p,q in zip(P,P[1:])]; [b.ball(*p,d*1.05,st,name=m,**n) for p in P[1:-1]]
        for s in(-1,1):
            tube([(s*1.0,1.75,-6.0),(s*2.35,1.6,-2.9),(s*2.5,1.6,2.2),(s*1.6,1.9,5.6)]); tube([(s*.95,2.45,-5.9),(s*2.3,3.35,-2.5),(s*1.95,6.5,-.5),(s*1.9,6.55,2.5),(s*1.75,3.5,5.3),(s*1.6,1.9,5.6)]); tube([(s*2.3,3.35,-2.5),(s*2.55,3.0,.2),(s*2.45,3.6,2.6),(s*1.9,6.55,2.5)],.2); tube([(s*2.5,1.6,2.2),(s*2.45,3.6,2.6)],.2); tube([(s*1.92,4.9,-1.35),(s*1.2,6.5,-.5)],.16)
            b.quad((s*2.52,1.62,-2.7),(s*2.56,1.62,2.2),(s*2.5,2.9,2.0),(s*2.42,3.1,-2.2),paint,.1,'BodyLow'); b.quad((s*2.45,1.7,2.3),(s*1.75,1.9,5.2),(s*1.8,3.3,5.0),(s*2.42,3.4,2.6),paint,.1,'BodyMid'); b.tri((s*1.02,1.8,-5.9),(s*2.3,1.7,-3.0),(s*2.25,3.2,-2.7),paint,.09,'BodyMid'); b.tri((s*1.02,1.8,-5.9),(s*2.25,3.2,-2.7),(s*.98,2.4,-5.8),paint,.09,'BodyMid')
            for z,w in((-4.4,2.55),(4.4,2.45)):                             # arms and yellow springs
                [b.rod((s*1.5,y,z+u),(s*w,1.75,z),.16,'steel','BuggyArm',**n) for y,u in((1.75,-.7),(1.75,.7),(2.3,0))]; b.rod((s*1.75,3.2,z*.93),(s*w,1.9,z),.36,'yellow','BuggySpring',**n); [b.cyl(s*(1.75+(w-1.75)*t),3.2-1.3*t,z*(.93+.07*t),.46,.05,'yellow',name='BuggySpring',**n) for t in(.2,.4,.6,.8)]
            b.cyl(s*.62,2.62,-5.95,.9,.3,'dark','z','LampRing',**n); b.cyl(s*.62,2.62,-6.08,.74,.12,'neon_white','z','LampDisc',**n); b.box(s*.62-.22,s*.62+.22,2.4,2.84,-6.18,-6.1,'neon_white','HeadLight',nc=1); b.cyl(s*1.45,2.9,5.42,.5,.14,'neon_red','z','TailLight',nc=1)
            for z in(-4.4,4.4): [b.add([s*3.1,1.75+2.02*math.cos(a),z+2.02*math.sin(a)],[1.3,.1,.85],'dark',R=turn3(math.degrees(a),0,0),name="MudGuard",**n) for a in(-.75,-.3,.15,.6)]
        for P in([(-1.95,6.5,-.5),(1.95,6.5,-.5)],[(-1.9,6.55,2.5),(1.9,6.55,2.5)],[(-1.75,3.5,5.3),(1.75,3.5,5.3)],[(-2.3,3.35,-2.5),(2.3,3.35,-2.5)],[(-1.0,1.75,-6.0),(1.0,1.75,-6.0)],[(-.95,2.45,-5.9),(.95,2.45,-5.9)],[(-1.9,6.5,2.4),(1.7,3.5,5.2)]): tube(P,.2)
        b.quad((-.95,2.5,-5.9),(.95,2.5,-5.9),(2.25,3.4,-2.5),(-2.25,3.4,-2.5),paint,.1,'Bonnet'); b.quad((-.3,2.58,-5.7),(.3,2.58,-5.7),(.6,3.44,-2.6),(-.6,3.44,-2.6),'whiteboard',.09,'BonnetStripe'); b.box(-1.85,1.85,6.6,6.7,-.4,2.4,paint,'Roof',nc=1); b.box(-.3,.3,6.7,6.74,-.4,2.4,'whiteboard','RoofStripe',**n)
        b.box(-1.7,1.7,6.62,6.78,-.85,-.55,'dark','LightBar',nc=1); [(b.cyl(-1.2+.8*i,7.02,-.78,.62,.3,'dark','z','LampRing',**n),b.cyl(-1.2+.8*i,7.02,-.94,.5,.06,'neon_white','z','LampDisc',**n)) for i in range(4)]
        b.box(-2.1,2.1,2.7,3.3,-2.6,-2.0,'dark','Dash',nc=1); [b.cyl(-1.5+.6*i,3.1,-1.98,.44,.06,'whiteboard','z','Gauge',**n) for i in range(3)]; b.rod((1.4,3.2,-1.95),(2.0,3.2,-1.95),.1,'steel','GrabBar',**n)
        for s in(-1,1): carseat(b,s*1.12,.4,2.3,'char',s<0); [b.rod((s*1.12+u,5.0,1.75),(s*1.12+u*.8,2.5,.4),.09,'red','SeatBelt',**n) for u in(-.35,.35)]
        wheelhand(b,-1.12,3.7,-1.35); b.box(-.18,.18,1.56,2.3,-.4,.6,'dark','Console',nc=1); b.rod((0,2.3,.1),(0,2.9,0),.1,'steel','GearStick',**n); b.ball(0,2.95,0,.24,'black',name='GearStick',**n)
        b.box(-1.1,1.1,1.9,2.9,3.1,4.9,'lightgrey','BuggyEngine',nc=1); [b.box(-1.16,1.16,2.0+.17*k,2.07+.17*k,3.05,4.95,'steel','EngineFin',**n) for k in range(5)]; b.cyl(0,3.1,4.0,.8,.5,'dark',name='EngineTop',nc=1); [(b.rod((s*1.1,2.2,3.6),(s*1.5,2.4,5.0),.26,'steel','Exhaust',nc=1),b.rod((s*1.5,2.4,5.0),(s*1.3,3.0,6.2),.3,'steel','Exhaust',nc=1)) for s in(-1,1)]
        b.box(-1.3,1.3,3.55,3.65,3.0,5.2,'dark','Rack',nc=1); b.box(-1.2,-.1,3.65,4.6,3.3,4.9,'aqua','CoolBox',nc=1); b.box(-1.25,-.05,4.6,4.75,3.25,4.95,'whiteboard','CoolBox',nc=1); b.cyl(.65,3.95,4.1,.62,1.5,'cream','z','BlanketRoll',nc=1); [b.cyl(.65,3.95,z,.66,.1,'cognac','z','BlanketRoll',**n) for z in(3.7,4.5)]
        b.rod((1.9,2.6,5.2),(2.0,9.6,5.9),.07,'steel','Aerial',**n); b.tri((2.0,9.5,5.9),(2.0,8.3,5.78),(2.0,8.9,7.5),'orange',.05,'Flag')
        for k,x,z in(('FL',-3.1,-4.4),('FR',3.1,-4.4),('RL',-3.1,4.4),('RR',3.1,4.4)):
            wheel(b,k,x,z,1.75,1.25,'paint_silver',2)
            for i in range(14): a=i*2*math.pi/14; b.add([x+(.3 if i%2 else -.3),1.75+1.74*math.cos(a),z+1.74*math.sin(a)],[.62,.12,.34],'tyre',R=turn3(math.degrees(a),0,0),name='Hub_'+k,**n)
def show(b):
    b.box(-60,60,-1,0,-40,40,'asphalt','TestGround'); b.start=(0,-38)
    L=[lambda k:car(k,'saloon','paint_blue'),lambda k:car(k,'suv','paint_white','char'),lambda k:car(k,'sports','paint_red','char'),lambda k:car(k,'hatch','paint_yellow'),lambda k:car(k,'pickup','paint_green','char'),lambda k:car(k,'saloon','paint_yellow','char','taxi'),lambda k:car(k,'suv','paint_white','char','patrol'),lambda k:car(k,'hatch','paint_white','char','doctor')]
    for i,f in enumerate(L):
        with b.at(-44+12.4*i,0,-16): f(b)
    with b.at(-34,0,18): van(b)
    with b.at(-10,0,18): bus(b)
    with b.at(16,0,18): fireengine(b)
    with b.at(38,0,18,'B'): bus(b,'orange')
    with b.at(52,0,18): buggy(b)
