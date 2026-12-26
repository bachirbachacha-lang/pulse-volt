"""The animals: round bodies, legs with knees and hooves, real faces. An animal stands on y 0 and looks along -Z.
The scripts read: AnimalBody (use 'animal' or 'pet', with Kind, Name, Likes, Neck, Roam), AnimalHead and AnimalTail (they move), LegA and LegB (they walk; all pieces of one leg turn together around the top)."""
from common import *
from kit import STY,turn3,tint,unit,cross,cols
HD,TL='AnimalHead','AnimalTail'; N=dict(nc=1,noq=1)
def body(b,x0,x1,y0,y1,z0,z1,st,kind,name,likes,neck,roam=0,reach=12,use='animal',**k): b.box(x0,x1,y0,y1,z0,z1,st,'AnimalBody',nc=1,tr=1,use=use,ua=dict(Kind=kind,Name=name,Likes=likes,NeckY=neck[0],NeckZ=neck[1],Roam=roam,Reach=reach,What=f'{name} the {kind.lower()}',**k))
class Fur:
    """draws with one scale and one main colour"""
    def __init__(a,b,st,hx=None,s=1.): a.b,a.st,a.hx,a.s=b,st,hx or STY[st]['hex'],s
    def k(a,st,f):
        g=st or a.st; h=STY[st]['hex'] if st else a.hx; k=dict(hx=tint(h,f)) if f!=1 or h!=STY[g]['hex'] else {}
        if STY[g].get('mat')=='Fabric': k['mat']='SmoothPlastic'                       # round meshes show no cloth, so no piece of a coat does
        return g,k
    def o(a,x,y,z,w,h,d,name='Fur',st=None,f=1.,R=None):
        s=a.s; t,k=a.k(st,f); a.b.oval(x*s,y*s,z*s,w*s,h*s,d*s,t,name,**({'R':turn3(*R)} if R else {}),noq=1,**k)
    def two(a,x,y,z,w,h,d,name='Fur',st=None,f=1.,R=None):
        for q in(-1,1): a.o(q*x,y,z,w,h,d,name,st,f,(R[0],q*R[1],q*R[2]) if R else None)
    def r(a,p,q,d,name='Fur',st=None,f=1.): s=a.s; t,k=a.k(st,f); a.b.rod([v*s for v in p],[v*s for v in q],d*s,t,name,**N,**k)
    def ball(a,x,y,z,d,name='Fur',st=None,f=1.): s=a.s; t,k=a.k(st,f); a.b.ball(x*s,y*s,z*s,d*s,t,name=name,**N,**k)
    def line(a,P,D,name='Fur',st=None,f=1.):
        """a bent round thing: bars with balls in the bends. D one thickness per point"""
        for i,(p,q) in enumerate(zip(P,P[1:])): a.r(p,q,(D[i]+D[i+1])/2,name,st,f)
        for p,d in zip(P[1:-1],D[1:-1]): a.ball(*p,d*1.03,name,st,f)
    def eyes(a,x,y,z,d=.3,st='black',name=HD):
        for q in(-1,1): a.ball(q*x,y,z,d,name,st); a.ball(q*(x+.12*d),y+.2*d,z-.36*d,d*.34,name,'whiteboard')
    def patch(a,c,r,az,el,w,h,st='fur_brown',name='Spot',f=1.,t=.3):
        """a flat spot that lies on an egg shape (c centre, r half sizes)"""
        u,e=math.radians(az),math.radians(el); p=(r[0]*math.sin(u)*math.cos(e),r[1]*math.sin(e),-r[2]*math.cos(u)*math.cos(e)); n=unit([p[i]/r[i]**2 for i in range(3)]); X=unit(cross((0,1,0),n)); Y=cross(n,X); s=a.s; g,k=a.k(st,f)
        a.b.oval(*[(c[i]+p[i]-n[i]*t*.16)*s for i in range(3)],w*s,h*s,t*s,g,name,R=cols(X,Y,n),noq=1,**k)
    def leg(a,x,z,top,d,front,name,hoof='dark',f=1.,bend=.1,paw=None,thigh=1.):
        """shoulder or thigh, knee, shin and a hoof (or a soft paw)"""
        kz=z-(.03 if front else -bend)*top; ky=top*(.48 if front else .52); fz=z+(0 if front else .02)*top; h=.11*top if not paw else .0
        a.o(x,top*.84,z+(0 if front else .03)*top,d*1.75*thigh,top*.62,d*2.5*thigh,name,None,f); a.r((x,top*.85,z),(x,ky,kz),d*1.15,name,None,f); a.ball(x,ky,kz,d*1.12,name,None,f)
        a.r((x,ky,kz),(x,.07*top+h*.5,fz),d*.82,name,None,f)
        if paw: a.o(x,paw*.42,fz-paw*.35,d*1.35,paw*.84,paw*2.1,name,None,f)
        else: a.b.cyl(x*a.s,h*.62*a.s,fz*a.s,d*1.12*a.s,h*1.24*a.s,hoof,name=name,**N)
    def legs(a,x,zf,zb,top,d,**k):
        for s in(-1,1):
            for z,fr in((zf,True),(zb,False)): a.leg(s*x,z,top,d,fr,'LegA' if s*(-1 if fr else 1)>0 else 'LegB',**k)
def giraffe(b,name='Zaza',roam=2,reach=20):
    with b.group('Animal'):
        body(b,-1.6,1.6,7.4,11,-3.2,3,'fur_gold','Giraffe',name,'Leaves',(10.6,-2.4),roam,reach); a=Fur(b,'fur_gold','#dcae62'); sp='fur_brown'
        a.o(0,9.35,0,2.9,3.7,6.6,R=(6,0,0)); a.o(0,9.7,-1.7,3.0,4.3,3.6); a.o(0,9.0,1.8,2.8,3.4,3.4); a.legs(.92,-2.1,2.3,8.6,.58,bend=.07)
        for s in(-1,1):
            for az,el,w,h in((60,8,1.2,1.3),(78,30,1.1,1.0),(83,-6,1.15,1.2),(97,16,1.25,1.2),(104,-22,1.0,.9),(66,-26,1.0,1.0),(112,38,1.1,.9),(120,4,1.2,1.2),(140,20,1.1,1.1),(90,50,1.0,.8)): a.patch((0,9.35,0),(1.47,1.9,3.35),s*az,el,w,h,sp)
            for q,z in((.95,-2.1),(.95,2.4)): a.o(s*(q+.36),7.2,z,.3,.9,.7,'LegA' if (s<0)==(z<0) else 'LegB',sp); a.o(s*(q+.28),5.9,z,.24,.7,.5,'LegA' if (s<0)==(z<0) else 'LegB',sp)
        P=[(0,10.4,-2.3),(0,13.2,-3.35),(0,16.2,-4.05),(0,18.9,-4.7)]; a.line(P,[2.3,1.75,1.35,1.15],HD); a.o(0,10.9,-2.5,2.1,3.4,2.3,HD,R=(20,0,0))
        for s in(-1,1):
            for t,d,w in((.1,.98,1.0),(.28,.9,.9),(.45,.78,.85),(.62,.68,.75),(.78,.62,.6)): i=min(2,int(t*3)); u=t*3-i; p=[m+(n-m)*u for m,n in zip(P[i],P[i+1])]; a.o(s*d*.93,p[1]+(.25 if s>0 else -.2),p[2],.24,w*1.15,w,HD,sp,R=(18,0,0))
        b.beam((0,11.9,-1.75),(0,19.5,-4.0),.16,.55,'fur_brown',HD,mat='SmoothPlastic',**N); a.o(0,19.35,-5.0,1.25,1.4,2.0,HD); a.o(0,18.95,-6.25,.86,.86,1.75,HD,'fur_sand'); a.o(0,18.6,-6.2,.7,.4,1.5,HD,'fur_sand',.9); a.two(.2,19.12,-6.98,.14,.12,.12,HD,'dark')
        for s in(-1,1): a.r((s*.33,19.8,-4.8),(s*.38,20.8,-4.55),.2,HD); a.ball(s*.38,20.85,-4.54,.34,HD,'fur_black')
        a.two(1.0,19.75,-4.45,1.0,.42,.3,HD,R=(0,18,14)); a.two(1.02,19.75,-4.55,.7,.26,.2,HD,'fur_pink',R=(0,18,14)); a.eyes(.55,19.55,-5.45,.36); a.line([(0,10,3.2),(0,8.4,3.75),(0,6.7,3.8)],[.24,.18,.14],TL); a.o(0,6.2,3.8,.34,1.2,.34,TL,'fur_black')
def elephant(b,name='Momo',s=1,roam=2,reach=20):
    with b.group('Animal'):
        S=lambda *q:[v*s for v in q]; g='#93918f'; a=Fur(b,'fur_grey',g,s); body(b,*S(-3,3,3.6,9.4,-4.4,4.4),'fur_grey','Elephant',name,'Banana',(7.6*s,-4.2*s),roam,reach,Spray=True)
        a.o(0,6.6,.5,6.0,6.2,9.0); a.o(0,6.35,2.7,5.3,5.8,4.6); a.o(0,6.9,-2.2,5.2,5.6,4.4); a.two(1.2,9.0,1.0,2.2,1.0,5.5,f=.96)
        for q in(-1,1):
            for z,n in((-2.7,'LegA' if q<0 else 'LegB'),(3.0,'LegB' if q<0 else 'LegA')): a.b.cyl(q*1.75*s,2.4*s,z*s,1.85*s,4.8*s,'fur_grey',name=n,hx=tint(g,.97),mat='SmoothPlastic',**N); a.o(q*1.75,4.6,z,2.3,3.2,2.6,n); a.b.cyl(q*1.75*s,.4*s,z*s,2.1*s,.8*s,'fur_grey',name=n,hx=tint(g,.92),mat='SmoothPlastic',**N); [a.o(q*1.75+u,.34,z-.98+abs(u)*.2,.46,.56,.3,n,'creamp') for u in(-.52,0,.52)]
            a.o(q*3.15,7.9,-4.5,.42,4.9,3.9,HD,None,.95,(8,q*38,q*7)); a.o(q*3.22,7.85,-4.68,.3,4.2,3.2,HD,'fur_pink',.88,(8,q*38,q*7)); a.line([(q*.95,6.6,-7.2),(q*1.25,5.6,-8.4),(q*1.2,5.45,-9.5)],[.42,.36,.24],HD,'creamp'); a.o(q*1.2,5.46,-9.55,.24,.24,.3,HD,'creamp')
        a.o(0,8.35,-5.6,4.0,4.3,4.0,HD); a.two(.8,9.75,-5.55,2.1,1.8,2.5,HD); a.two(1.05,7.3,-6.5,1.8,2.2,2.0,HD); a.o(0,6.2,-6.5,1.5,.9,1.6,HD,None,.92)
        T=[(0,8.1,-7.0),(0,6.6,-8.25),(0,5.0,-8.75),(0,3.5,-8.85),(0,2.2,-9.05),(0,1.35,-9.7),(0,1.45,-10.4)]; a.line(T,[2.3,1.85,1.5,1.25,1.05,.9,.78],HD); [a.r([p+(q-p)*.46 for p,q in zip(T[i],T[i+1])],[p+(q-p)*.54 for p,q in zip(T[i],T[i+1])],((1.85+2.3)/2,1.7,1.4,1.17,1.0)[i]*1.03,HD,None,.86) for i in range(5)]; a.two(.16,1.47,-10.75,.16,.2,.1,HD,'dark')
        a.eyes(1.72,8.55,-6.95,.4); a.two(1.72,8.82,-6.92,.5,.26,.56,HD,None,.9); a.line([(0,7.8,4.7),(0,6.2,5.3),(0,4.6,5.35)],[.34,.24,.18],TL); a.o(0,4.1,5.35,.3,1.0,.3,TL,'fur_black')
def zebra(b,name='Ziggy',roam=2.4,reach=16,st='fur_white',st2='fur_black',kind='Zebra'):
    Z=kind=='Zebra'
    with b.group('Animal'):
        body(b,-1.25,1.25,3.4,6,-2.6,2.6,st,kind,name,'Apple',(5.6,-2.3),roam,reach); a=Fur(b,st); a.o(0,4.85,0,2.55,2.55,6.2); a.legs(.66,-1.95,2.0,4.9,.5)
        a.r((0,5.2,-2.0),(0,7.7,-3.45),1.45,HD); a.o(0,5.35,-2.15,1.75,2.4,2.0,HD,R=(30,0,0)); a.o(0,7.95,-3.75,1.05,1.35,1.55,HD); a.r((0,7.95,-3.95),(0,7.15,-5.35),.82,HD); a.o(0,7.35,-4.4,.86,1.1,1.6,HD,R=(-28,0,0)); a.o(0,7.05,-5.55,.78,.78,.95,HD,st2 if Z else None,1. if Z else .8); a.two(.2,7.15,-5.98,.15,.14,.12,HD,'dark')
        for t,u in enumerate((.1,.3,.5,.7,.9)): p=(0,6.05+2.5*u,-1.75-1.35*u); a.o(p[0],p[1],p[2],.26,.95,.8,HD,st2,R=(30,0,0))
        a.o(0,8.62,-4.05,.3,.5,.85,HD,st2); a.two(.36,8.85,-3.5,.3,.95,.32,HD,R=(8,0,-10)); a.two(.37,8.83,-3.6,.18,.66,.2,HD,'dark' if Z else 'fur_pink',R=(8,0,-10)); a.eyes(.46,8.1,-4.2,.27)
        if Z:
            for z in(-2.2,-1.65,-1.1,-.55,0,.55,1.1,1.65,2.2): b.cyl(0,4.85,z,2.55*math.sqrt(1-(z/3.1)**2)+.05,.2,st2,'z','Stripe',mat='SmoothPlastic',**N)
            for u in(.3,.5,.7,.9): p=[(0,5.2+2.5*v,-2.0-1.45*v) for v in(u-.045,u+.045)]; a.r(*p,1.5,HD,st2)
            for s in(-1,1):
                for z,fr in((-1.95,1),(2.0,0)):
                    n='LegA' if (s<0)==(z<0) else 'LegB'; [a.o(s*.98,y,z+.06,.24,.16,.9,n,st2,R=(0,0,s*8)) for y in(3.6,4.1,4.6)]; [a.b.cyl(s*.66,y,z+(-.04 if fr else .3-.35*abs(y-2.5)),.5,.13,st2,name=n,mat='SmoothPlastic',**N) for y in(1.1,1.6,2.9)]
            for u in(.3,.6): a.r((0,7.95-.8*u,-3.95-1.4*u),(0,7.95-.8*(u+.07),-3.95-1.4*(u+.07)),.87,HD,st2)
        else: a.o(0,4.2,0,2.2,1.6,4.6,f=.9); a.two(.5,7.0,-2.6,.3,1.7,.9,HD,st2,R=(30,0,0))
        a.line([(0,5.6,2.9),(0,4.7,3.4),(0,3.9,3.4)],[.26,.2,.18],TL,st2 if not Z else None); a.o(0,3.3,3.4,.38 if Z else .5,1.5,.4,TL,st2)
def lion(b,name='Leo',mane=True,s=1,roam=0,reach=20):
    with b.group('Animal'):
        S=lambda *q:[v*s for v in q]; a=Fur(b,'fur_gold','#d2a254',s); body(b,*S(-1.3,1.3,1.9,4.2,-2.4,2.6),'fur_gold','Lion',name,'Meatballs',(3.8*s,-2*s),roam,reach,Roar=True)
        a.o(0,3.15,.1,2.0,2.2,5.2); a.o(0,3.3,-1.5,2.2,2.5,2.5); a.o(0,3.15,1.75,2.1,2.2,2.3); a.o(0,2.45,.1,1.5,1.2,3.8,'Belly','fur_sand'); a.legs(.6,-1.85,1.95,2.9,.6,paw=.5,bend=.12)
        a.r((0,3.6,-1.9),(0,4.7,-2.9),1.7,HD); a.o(0,4.95,-3.3,1.7,1.65,1.75,HD); a.two(.3,4.55,-4.15,.72,.62,.85,HD,'fur_sand'); a.o(0,4.28,-4.0,.62,.42,.8,HD,'fur_sand',.94); a.o(0,4.95,-4.05,.62,.5,1.0,HD,R=(-18,0,0)); a.o(0,4.86,-4.6,.44,.26,.22,HD,'dark'); a.two(.66,5.68,-2.95,.55,.55,.28,HD); a.two(.66,5.66,-3.04,.36,.36,.2,HD,'fur_pink')
        a.eyes(.4,5.2,-4.0,.28); [a.o(q*.4,5.36,-4.0,.4,.16,.3,HD,None,.86,(0,0,q*-14)) for q in(-1,1)]
        if mane:
            for i in range(14): u=2*math.pi*i/14+.1; a.o(1.28*math.sin(u),4.85+1.3*math.cos(u),-2.75+.12*(i%2),1.15,1.5,1.3,HD,'fur_brown',(1.,.84,.92)[i%3],(0,0,-math.degrees(u)))
            for i in range(10): u=2*math.pi*i/10; a.o(1.3*math.sin(u),4.35+1.45*math.cos(u),-1.9,1.35,1.8,1.4,HD,'fur_brown',(.78,.88)[i%2],(0,0,-math.degrees(u)))
            a.o(0,3.1,-2.75,1.8,2.2,1.4,HD,'fur_brown',.85)
        a.line([(0,3.7,2.6),(0,3.1,3.6),(0,1.9,4.2),(0,1.7,5.0),(0,2.3,5.5)],[.34,.28,.24,.22,.2],TL); a.o(0,2.65,5.65,.42,.85,.42,TL,'fur_brown',.85)
def penguin(b,name='Pip',s=1,roam=2,use='animal'):
    with b.group('Animal'):
        S=lambda *q:[v*s for v in q]; a=Fur(b,'fur_black',None,s); body(b,*S(-.75,.75,.3,2.6,-.6,.6),'fur_black','Penguin',name,'Fresh fish',(2.6*s,0),roam,14,Waddle=True,use=use)
        a.o(0,1.5,0,1.75,2.75,1.55); a.o(0,1.4,-.2,1.42,2.4,1.32,'Belly','fur_white'); a.o(0,2.35,-.28,.95,.8,.75,'Belly','petal_yellow'); a.o(0,2.95,0,1.12,1.12,1.15,HD); a.two(.36,2.88,-.14,.42,.5,.62,HD,'petal_yellow'); a.o(0,2.98,-.72,.24,.17,.66,HD,'dark'); a.o(0,2.9,-.68,.2,.12,.55,HD,'orange'); a.eyes(.33,3.15,-.42,.17)
        for q in(-1,1): a.o(q*.93,1.65,0,.22,1.75,.72,'Flipper',R=(0,0,q*12)); n='LegA' if q<0 else 'LegB'; a.o(q*.36,.16,-.05,.5,.32,.6,n); [a.o(q*.36+u,.07,-.42,.16,.14,.55,n,'orange',R=(0,-u*70,0)) for u in(-.15,0,.15)]
        a.o(0,.42,.72,.42,.2,.7,TL,R=(28,0,0))
def flamingo(b,name='Rosa',roam=0):
    with b.group('Animal'):
        body(b,-.6,.6,3,4.2,-.9,1,'fur_pink','Flamingo',name,'Fresh fish',(3.9,-.7),roam,14); a=Fur(b,'fur_pink','#f3a0ad'); a.o(0,3.7,.1,1.35,1.4,2.4,R=(8,0,0)); a.two(.52,3.78,.3,.42,1.0,2.1,'Feathers',None,.92,(10,0,-8)); a.two(.5,3.6,1.0,.3,.5,1.2,'Feathers','petal_red',R=(14,0,0)); a.o(0,3.55,1.35,.5,.32,1.0,TL,'fur_pink',.9)
        P=[(0,3.9,-.8),(0,4.35,-1.45),(0,5.1,-1.55),(0,5.75,-1.05),(0,6.3,-.85),(0,6.72,-1.1)]; a.line(P,[.55,.42,.36,.33,.32,.32],HD); a.o(0,6.78,-1.28,.5,.5,.78,HD); a.r((0,6.72,-1.55),(0,6.5,-1.95),.27,HD,'creamp'); a.r((0,6.52,-1.92),(0,6.2,-2.0),.22,HD,'black'); a.o(0,6.52,-1.94,.27,.25,.25,HD,'black'); a.eyes(.21,6.86,-1.38,.13,'petal_yellow')
        for q,n in((-.27,'LegA'),(.27,'LegB')): a.r((q,3.3,.1),(q,1.75,.25),.13,n,'coral'); a.ball(q,1.72,.25,.22,n,'coral'); a.r((q,1.72,.25),(q,.08,.05),.11,n,'coral'); b.tri((q,.05,.15),(q-.26,.05,-.45),(q+.26,.05,-.45),'coral',.07,n,noq=1)
def monkey(b,name='Coco',hop=True,st='fur_brown',use='animal',s=1,reach=14):
    with b.group('Animal'):
        S=lambda *q:[v*s for v in q]; a=Fur(b,st,None,s); body(b,*S(-.65,.65,.9,2.6,-.45,.45),st,'Monkey',name,'Banana',(2.6*s,0),0,reach,Hop=hop,use=use); a.o(0,1.7,.05,1.35,2.0,1.15); a.o(0,1.62,-.18,1.0,1.55,.85,'Belly','fur_sand')
        a.o(0,3.2,0,1.42,1.42,1.35,HD); a.two(.27,3.36,-.46,.62,.66,.5,HD,'fur_sand'); a.o(0,2.96,-.6,.85,.6,.55,HD,'fur_sand'); a.o(0,2.86,-.83,.5,.07,.14,HD,'dark'); a.two(.08,3.1,-.86,.07,.07,.07,HD,'dark'); a.two(.76,3.24,.02,.3,.66,.56,HD); a.two(.82,3.24,-.06,.22,.46,.4,HD,'fur_sand'); a.o(0,3.92,-.1,.5,.4,.5,HD); a.eyes(.24,3.4,-.68,.2)
        for q in(-1,1):
            n='LegA' if q<0 else 'LegB'; a.line([(q*.56,2.35,0),(q*1.02,1.65,-.15),(q*.74,1.0,-.7)],[.42,.34,.28],'Arm'); a.o(q*.7,.92,-.8,.34,.3,.42,'Arm','fur_sand'); a.line([(q*.42,1.0,.05),(q*.8,.95,-.7),(q*.6,.22,-.45)],[.55,.42,.3],n); a.o(q*.6,.12,-.7,.36,.24,.9,n,'fur_sand')
        a.line([(0,.95,.5),(0,.6,1.2),(0,.95,1.9),(0,1.8,2.2),(0,2.5,1.95),(0,2.55,1.5)],[.24,.2,.19,.18,.17,.16],TL)
def sheep(b,name='Wooly',roam=2.4,st='fur_white'):
    with b.group('Animal'):
        body(b,-1,1,1.3,2.9,-1.5,1.5,st,'Sheep',name,'Carrot',(2.6,-1.4),roam,9); a=Fur(b,st); f='fur_black' if st!='fur_black' else 'fur_grey'; a.o(0,2.35,0,2.0,1.8,3.2,'Wool')
        for i in range(30):
            y=1-2*(i+.5)/30; u=i*2.39996; r=math.sqrt(1-y*y)
            if y<-.72: continue
            a.ball(1.0*r*math.cos(u),2.4+.84*y,1.5*r*math.sin(u),.74+.16*(i%3),'Wool',None,(1.,.95,.975)[i%3])
        a.o(0,2.85,-2.05,.85,1.15,1.25,HD,f,R=(24,0,0)); a.o(0,2.55,-2.5,.6,.6,.7,HD,f); a.two(.13,2.62,-2.82,.1,.08,.08,HD,'fur_pink'); a.two(.68,3.0,-1.85,.8,.26,.36,HD,f,1,(0,12,-16)); [a.ball(x,y,z,d,HD) for x,y,z,d in((0,3.5,-1.85,.7),(-.35,3.35,-1.7,.6),(.35,3.35,-1.7,.6),(0,3.3,-1.45,.8),(-.1,3.28,-2.15,.45))]; a.eyes(.33,2.98,-2.4,.2,'black' if f!='fur_black' else 'whiteboard'); f=='fur_black' and a.two(.36,2.98,-2.5,.1,.12,.08,HD,'black'); a.ball(0,2.4,1.75,.6,TL); a.o(0,2.1,1.9,.4,.7,.4,TL)
        g=Fur(b,f); g.legs(.55,-1.0,1.0,1.75,.3,bend=.05)
def goat(b,name='Billy',roam=2.6,st='fur_sand'):
    with b.group('Animal'):
        body(b,-.75,.75,1.7,3.1,-1.5,1.5,st,'Goat',name,'Apple',(3,-1.3),roam,9); a=Fur(b,st); a.o(0,2.55,0,1.45,1.6,3.3); a.o(0,2.6,-1.0,1.35,1.7,1.4); a.o(0,3.25,.1,.4,.4,2.6,'Fur',None,.82); a.legs(.45,-1.1,1.15,2.4,.32); a.r((0,2.8,-1.3),(0,3.95,-1.9),.75,HD); a.o(0,4.2,-2.05,.78,.85,1.05,HD); a.o(0,3.95,-2.6,.5,.52,.85,HD,R=(-24,0,0)); a.o(0,3.82,-2.9,.42,.36,.4,HD,'fur_white'); a.two(.1,3.9,-3.08,.07,.07,.06,HD,'dark'); a.o(0,3.35,-2.72,.24,.75,.26,HD,'fur_white' if st!='fur_white' else 'fur_grey')
        for q in(-1,1): a.line([(q*.2,4.5,-1.9),(q*.27,5.1,-1.65),(q*.36,5.4,-1.15),(q*.44,5.3,-.75)],[.24,.2,.16,.1],HD,'fur_grey'); a.o(q*.62,4.2,-1.8,.75,.24,.34,HD,None,.92,(0,q*10,-q*22))
        a.eyes(.33,4.32,-2.35,.18,'petal_yellow'); a.two(.40,4.33,-2.44,.05,.08,.1,HD,'black'); a.o(0,3.2,1.65,.26,.6,.3,TL,'fur_white' if st!='fur_white' else None,R=(24,0,0))
def cow(b,name='Daisy',roam=0):
    with b.group('Animal'):
        body(b,-1.5,1.5,2.4,5.2,-2.8,2.8,'fur_white','Cow',name,'Apple',(4.8,-2.5),roam,11); a=Fur(b,'fur_white'); a.o(0,3.95,0,3.0,3.1,6.4); a.o(0,4.05,-1.7,2.8,3.0,2.6); a.o(0,4.15,1.8,2.9,2.9,2.7); a.legs(.92,-1.95,2.1,3.4,.6)
        for az,el,w,h in((70,20,1.6,1.5),(100,-8,1.5,1.2),(125,30,1.4,1.3),(-62,2,1.5,1.4),(-95,28,1.9,1.4),(-128,-4,1.5,1.4),(95,62,1.5,1.2)): a.patch((0,3.95,0),(1.52,1.57,3.2),az,el,w,h,'fur_black',t=.42)
        a.r((0,4.3,-2.3),(0,5.0,-3.3),1.7,HD); a.o(0,5.15,-3.5,1.4,1.5,1.7,HD); a.o(0,4.75,-4.15,1.05,1.05,1.3,HD); a.o(0,4.5,-4.6,1.15,.85,.75,HD,'fur_pink'); a.two(.25,4.62,-4.93,.17,.2,.1,HD,'dark'); a.o(0,4.28,-4.85,.6,.06,.2,HD,'dark'); a.two(.52,5.5,-3.75,.62,.8,.75,HD,'fur_black'); a.eyes(.55,5.35,-4.05,.27); a.two(1.12,5.45,-3.2,1.05,.42,.5,HD,'fur_black',R=(0,10,-12)); [a.line([(q*.45,5.75,-3.3),(q*.75,6.15,-3.3),(q*.7,6.55,-3.4)],[.28,.22,.13],HD,'creamp') for q in(-1,1)]; a.o(0,5.95,-3.55,.6,.35,.6,HD,'fur_black')
        a.o(0,2.5,1.3,1.4,1.1,1.6,'Udder','fur_pink'); [b.cyl(x,1.95,z,.2,.4,'fur_pink',name='Udder',**N) for x in(-.32,.32) for z in(1.0,1.6)]; a.r((0,4.35,-2.75),(0,4.55,-3.05),1.82,HD,'cognac'); b.cyl(0,3.5,-3.25,.66,.7,'gold',name=HD,**N); a.ball(0,3.1,-3.25,.22,HD,'dark'); a.line([(0,5.1,3.0),(0,4.2,3.4),(0,2.6,3.4)],[.26,.18,.15],TL); a.o(0,2.1,3.4,.34,1.0,.34,TL,'fur_black')
def rabbit(b,name='Hoppy',st='fur_white',use='animal',roam=1.6):
    with b.group('Animal'):
        body(b,-.5,.5,.25,1.1,-.6,.7,st,'Bunny',name,'Carrot',(1.2,-.5),roam,8,Hop=True,use=use); a=Fur(b,st); w='fur_white'; a.o(0,.75,.2,1.05,1.15,1.5); a.o(0,.75,-.35,.8,.9,.8,'Fur',w); a.o(0,1.45,-.6,.86,.82,.95,HD); a.two(.16,1.32,-1.0,.32,.28,.3,HD,w); a.o(0,1.44,-1.12,.14,.1,.1,HD,'petal_pink'); a.eyes(.33,1.58,-.88,.18)
        for q in(-1,1): n='LegA' if q<0 else 'LegB'; a.o(q*.2,2.2,-.48,.27,1.2,.17,HD,R=(-10,0,-q*9)); a.o(q*.2,2.17,-.55,.15,.92,.1,HD,'petal_pink',R=(-10,0,-q*9)); a.o(q*.44,.55,.42,.42,.85,.95,'Fur',None,.96); a.o(q*.4,.12,.15,.28,.24,.95,n); a.o(q*.24,.3,-.6,.22,.6,.26,n); a.o(q*.24,.07,-.7,.24,.14,.4,n)
        a.ball(0,.72,.98,.48,TL,w)
def chicken(b,name='Kiki',roam=2,st='fur_white'):
    with b.group('Animal'):
        body(b,-.45,.45,.7,1.5,-.5,.6,st,'Chicken',name,'Corn',(1.4,-.4),roam,8,Peck=True); a=Fur(b,st); a.o(0,1.15,.12,.95,1.0,1.4,'Feathers',R=(12,0,0)); a.o(0,1.5,-.35,.6,1.0,.6,HD,R=(18,0,0)); a.o(0,2.0,-.52,.52,.52,.55,HD); [a.o(0,2.27+(.06 if i==1 else 0),-.68+.18*i,.1,.28,.2,HD,'red') for i in range(3)]; a.two(.07,1.72,-.78,.1,.22,.12,HD,'red'); a.o(0,1.97,-.86,.16,.14,.38,HD,'orange'); a.eyes(.2,2.08,-.66,.11)
        a.two(.45,1.2,.15,.22,.7,1.05,'Feathers',None,.93,(14,0,0)); [a.o(q*.12,1.75,.85,.14,.95,.42,TL,None,(.95,.88)[q!=0],(26+6*abs(q),0,-q*10)) for q in(-1,0,1)]
        for q in(-1,1): n='LegA' if q<0 else 'LegB'; a.o(q*.2,.72,.1,.3,.4,.36,n); a.r((q*.2,.6,.08),(q*.2,.05,.0),.08,n,'orange'); [a.r((q*.2,.04,.0),(q*.2+u,.04,-.26),.06,n,'orange') for u in(-.12,0,.12)]
def tortoise(b,name='Turbo',roam=1.5):
    with b.group('Animal'):
        body(b,-1.1,1.1,.4,1.2,-1.4,1.4,'leaf3','Tortoise',name,'Carrot',(.9,-1.3),roam,9,Slow=True); a=Fur(b,'fur_sand','#8d9a5e'); a.o(0,.95,0,2.3,1.75,2.8,'Shell','brown',.9); a.o(0,.72,0,2.55,.42,3.05,'Shell','fur_brown',.86); a.o(0,.6,0,2.0,.4,2.6,'Shell','fur_sand')
        c,r=(0,.95,0),(1.15,.875,1.4); [a.patch(c,r,az,el,w,h,'fur_brown','Shell',1.12,.2) for az,el,w,h in([(0,89,.72,.8),(0,52,.62,.6),(180,52,.62,.6)]+[(s*q,38,.66,.62) for s in(-1,1) for q in(55,90,125)]+[(q,16,.5,.36) for q in range(20,361,40)])]
        a.r((0,.75,-1.2),(0,1.0,-1.75),.42,HD); a.o(0,1.08,-1.95,.58,.55,.8,HD); a.o(0,.98,-2.33,.3,.06,.12,HD,'dark'); a.eyes(.23,1.2,-2.12,.14)
        for s in(-1,1):
            for z,fr in((-.95,1),(.95,0)): n='LegA' if (s<0)==(z<0) else 'LegB'; a.o(s*.85,.42,z,.62,.8,.7,n); a.b.cyl(s*.95,.16,z,.5,.32,'fur_sand',name=n,hx='#7f8b54',**N); [a.ball(s*.95+u,.07,z-.24,.13,n,'creamp') for u in(-.13,.0,.13)]
        a.o(0,.5,1.5,.18,.18,.6,TL,R=(-18,0,0))
def puppy(b,name='Biscuit',st='fur_gold',st2='fur_brown',use='pet',kind='Puppy'):
    cat=kind=='Kitten'
    with b.group('Animal'):
        body(b,-.45,.45,.75,1.55,-.9,.9,st,kind,name,'Milk' if cat else 'Snack',(1.5,-.8),0,8,use=use); a=Fur(b,st); w='fur_white'; a.o(0,1.12,.08,.84,.88,1.85); a.o(0,1.12,-.62,.78,.88,.75,'Fur',w if not cat else None); a.legs(.26,-.6,.68,.98,.22,paw=.17); a.o(0,1.45,-.8,.6,.75,.6,HD)
        a.o(0,1.98,-1.1,.98,.92,.9,HD); (a.two(.13,1.78,-1.5,.28,.24,.26,HD,w),a.o(0,1.9,-1.6,.13,.09,.09,HD,'petal_pink'),a.o(0,1.66,-1.45,.26,.16,.24,HD,w)) if cat else (a.o(0,1.8,-1.52,.52,.42,.62,HD,w),a.o(0,1.95,-1.8,.2,.15,.14,HD,'black'),a.o(0,1.62,-1.62,.2,.1,.3,HD,'petal_red')); a.eyes(.25,2.08,-1.46,.21,'black' if not cat else 'lime'); cat and a.two(.28,2.08,-1.565,.06,.15,.05,HD,'black')
        for q in(-1,1):
            if cat: b.tri((q*.12,2.3,-1.02),(q*.46,2.18,-1.02),(q*.36,2.78,-1.06),st,.14,HD,noq=1); b.tri((q*.19,2.32,-1.1),(q*.41,2.25,-1.1),(q*.345,2.62,-1.12),'petal_pink',.05,HD,noq=1)
            else: a.o(q*.52,1.98,-1.02,.2,.85,.46,HD,st2,1,(0,0,q*12)); a.o(q*.44,2.32,-1.02,.32,.26,.42,HD,st2)
        if cat: [a.o(0,1.5,z,.5,.14,.16,'Fur',st2,.9) for z in(-.35,0,.35,.7)]; [a.o(x,2.38,-1.26,.07,.14,.3,HD,st2,.9) for x in(-.15,0,.15)]; a.line([(0,1.3,.92),(0,1.5,1.4),(0,2.0,1.65),(0,2.5,1.55)],[.18,.17,.16,.14],TL); a.o(0,2.55,1.53,.16,.3,.16,TL,st2)
        else: a.o(0,1.5,.2,.6,.24,.95,'Fur',st2); a.line([(0,1.35,.92),(0,1.75,1.3),(0,2.15,1.35)],[.24,.2,.15],TL); a.ball(0,2.18,1.35,.2,TL,w)
        a.r((0,1.45,-.78),(0,1.53,-.86),.80,HD,'coral' if cat else 'aqua'); b.cyl(0,1.2,-1.14,.2,.05,'gold','z',HD,**N)
def parrot(b,name='Kiwi',st='lime',use='pet'):
    with b.group('Animal'):
        body(b,-.35,.35,.4,1.4,-.3,.35,st,'Parrot',name,'Apple',(1.4,0),0,8,Hop=True,use=use); a=Fur(b,st); a.o(0,.98,.04,.68,1.3,.74,R=(-10,0,0)); a.o(0,.95,-.12,.5,1.0,.55,'Belly','petal_yellow',R=(-10,0,0)); a.o(0,1.72,-.06,.64,.64,.66,HD,'petal_red'); a.two(.2,1.74,-.26,.2,.26,.2,HD,'whiteboard'); a.o(0,1.72,-.42,.22,.26,.3,HD,'creamp'); a.o(0,1.58,-.5,.15,.26,.15,HD,'dark'); a.eyes(.25,1.8,-.3,.12); [a.o(0,2.08+.05*i,.0+.12*i,.1,.32,.14,HD,'petal_red',1.1,(24+14*i,0,0)) for i in range(3)]
        for q in(-1,1): n='LegA' if q<0 else 'LegB'; a.o(q*.36,1.0,.1,.18,1.1,.6,n,'petal_blue',R=(-12,0,q*4)); a.o(q*.38,.72,.22,.14,.75,.4,n,None,.85,(-12,0,q*4)); a.r((q*.15,.42,-.02),(q*.15,.1,-.04),.09,'Foot','dark'); [a.r((q*.15,.07,-.04),(q*.15+u,.07,-.22),.06,'Foot','dark') for u in(-.06,.06)]
        [a.o(q*.1,.12,.5+.06*abs(q),.15,1.3,.1,TL,('petal_blue','petal_red','petal_blue')[q+1],1,(-28,0,q*5)) for q in(-1,0,1)]
def camel(b,c='carpet_red',c2='gold',i=0):
    """a camel to ride on, a TripCar"""
    with b.group('TripCar'):
        b.box(-1.4,1.4,5.2,8,-3.1,3.1,'fur_sand','TripBase',nc=1,tr=1,ua=dict(Car=i,Walk=True)); a=Fur(b,'fur_sand','#c9a470'); a.o(0,6.6,0,2.7,2.9,6.6); a.o(0,6.6,-1.8,2.5,3.1,2.8); a.o(0,6.5,1.9,2.5,2.8,2.8); a.legs(.82,-2.1,2.2,6.3,.56,paw=.5); a.o(0,8.3,1.55,2.0,2.7,2.3,'Hump'); a.o(0,9.4,1.55,1.0,.6,1.2,'Hump',None,.82)
        P=[(0,6.7,-2.7),(0,6.2,-4.0),(0,6.9,-5.0),(0,8.6,-5.35),(0,10.2,-5.45)]; a.line(P,[1.9,1.5,1.3,1.1,1.0],'CamelNeck'); a.o(0,5.6,-3.8,.6,1.2,1.7,'CamelNeck',None,.8); a.o(0,10.55,-5.75,1.1,1.25,1.7,'CamelHead'); a.o(0,10.3,-6.8,.82,.86,1.7,'CamelHead'); a.o(0,10.0,-7.35,.74,.56,.7,'CamelHead',None,.92); a.two(.18,10.35,-7.6,.15,.1,.1,'CamelHead','dark'); a.o(0,9.95,-7.62,.5,.05,.12,'CamelHead','dark'); a.two(.55,11.15,-5.4,.28,.5,.3,'CamelHead',R=(0,0,-24)); a.eyes(.47,10.75,-6.25,.28,'black','Eye'); a.two(.5,10.93,-6.25,.34,.14,.4,'CamelHead',None,.78); a.o(0,11.15,-5.5,.6,.4,.8,'CamelHead',None,.8)
        for k in range(8):                                                           # the blanket lies around the back
            u0,u1=[math.radians(-84+21*q) for q in(k,k+1)]; p,q=[(1.42*math.sin(u),6.6+1.53*math.cos(u)) for u in(u0,u1)]; b.quad((*p,-1.95),(*q,-1.95),(*q,.62),(*p,.62),c,.1,'Blanket',noq=1); (k in(0,7)) or b.quad((p[0]*1.03,6.6+(p[1]-6.6)*1.04,-1.6),(q[0]*1.03,6.6+(q[1]-6.6)*1.04,-1.6),(q[0]*1.03,6.6+(q[1]-6.6)*1.04,-1.35),(p[0]*1.03,6.6+(p[1]-6.6)*1.04,-1.35),c2,.06,'BlanketEdge',noq=1)
        for s in(-1,1): b.box(s*1.38,s*1.5,6.5,6.78,-2.0,.66,c2,'BlanketEdge',**N); [b.oval(s*1.45,6.25,-1.85+.47*j,.16,.5,.16,(c2,c)[j%2],'Tassel',noq=1) for j in range(6)]
        b.box(-.85,.85,8.02,8.5,-1.7,.05,'cognac','Saddle',nc=1); b.cyl(0,8.45,-.85,1.5,1.5,'cognac','z','Saddle',nc=1) if False else None; b.oval(0,8.5,-.85,1.7,.5,1.8,'cognac','Saddle'); b.slope(-.8,.8,.0,8.3,.35,9.7,.24,'cognac','Saddle',nc=1); b.rod((0,8.4,-1.65),(0,9.1,-1.8),.2,'oakw','SaddleHorn',nc=1); b.rod((-.4,9.1,-1.8),(.4,9.1,-1.8),.18,'oakw','SaddleHorn',nc=1); b.box(-.7,.7,8.62,8.82,-1.6,-.3,'dark','TripSeat',seat=1,nc=1,tr=1,notouch=1)
        a.line([(0,7.2,3.1),(0,6.2,3.5),(0,5.0,3.5)],[.26,.2,.16],'CamelTail'); a.o(0,4.6,3.5,.34,.9,.34,'CamelTail','fur_brown'); a.r((0,10.28,-6.62),(0,10.28,-6.82),.98,'Halter',c); a.r((0,10.5,-5.15),(0,10.7,-5.05),1.24,'Halter',c); [b.rod((s*.46,10.3,-6.72),(s*.56,10.6,-5.12),.1,c,'Halter',**N) for s in(-1,1)]; [b.rod((s*.48,10.2,-6.7),(s*.5,8.9,-1.9),.07,'rope','Rein',**N) for s in(-1,1)]
def swimmer(b,i):
    """a penguin under water: lies flat, looks along -Z"""
    with b.group('TripCar'):
        b.box(-.5,.5,-.5,.5,-1.2,1.2,'fur_black','TripBase',nc=1,tr=1,ua=dict(Car=i)); a=Fur(b,'fur_black'); a.o(0,0,0,1.3,1.2,2.9); a.o(0,-.14,0,1.08,1.02,2.5,'Belly','fur_white'); a.o(0,.05,-1.55,.95,.9,1.1,'SwimHead'); a.two(.3,0,-1.55,.36,.42,.6,'SwimHead','petal_yellow'); a.o(0,.02,-2.25,.2,.15,.62,'SwimBeak','dark'); a.eyes(.27,.18,-1.95,.15,'black','SwimHead')
        for s in(-1,1): a.o(s*1.05,0,-.2,1.5,.16,.62,'Flipper',R=(0,s*-22,0)); a.o(s*.25,-.1,1.6,.3,.12,.8,'SwimFoot','orange')
def petcamel(b,name='Sahra',c='carpet_teal',tone=1.,roam=0):
    """a camel without a saddle, to pet and feed. The same camel as the one to ride on"""
    with b.group('Animal'):
        n=len(b.parts); base='/'.join(b.path) if hasattr(b,'path') and isinstance(b.path,list) else None; camel(b,c,'cream'); keep=[]
        for p in b.parts[n:]:
            if p['n'] in('TripBase','TripSeat','Saddle','SaddleHorn','Rein','Blanket','BlanketEdge','Tassel','Hump'): continue
            p['n']={'CamelNeck':HD,'CamelHead':HD,'Eye':HD,'Halter':HD,'CamelTail':TL}.get(p['n'],p['n']); p['path']=p['path'].rsplit('/TripCar',1)[0]
            if tone!=1 and p.get('st','').startswith('fur') : p['hx']=tint(p.get('hx') or STY[p['st']]['hex'],tone)
            keep.append(p)
        b.parts[n:]=keep; a=Fur(b,'fur_sand',tint('#c9a470',tone)); a.o(0,7.55,1.0,2.3,2.7,4.9,'Hump'); a.o(0,8.35,1.15,1.75,2.3,3.1,'Hump'); a.o(0,9.0,1.2,1.15,1.35,1.8,'Hump',None,.9); a.o(0,5.35,-2.3,2.0,1.4,2.2,'Fur',None,.9)
        body(b,-1.4,1.4,5.2,8,-3.1,3.1,'fur_sand','Camel',name,'Dates',(8.6,-5.2),roam,16)
def falcon(b,name='Saqr'):
    """a falcon on its perch; origin the foot of the perch, looks along -Z"""
    b.cyl(0,.1,0,1.5,.2,'oakw',name='PerchFoot',nc=1); b.cyl(0,1.8,0,.2,3.4,'oakw',name='PerchPost',nc=1); b.cyl(0,3.55,0,.62,.5,'green',name='PerchTop',nc=1); b.cyl(0,3.32,0,.70,.1,'brass',name='PerchRing',nc=1)
    with b.at(0,3.8,0),b.group('Animal'):
        body(b,-.4,.4,0,1.9,-.4,.6,'fur_brown','Falcon',name,'Meat',(1.5,0),0,9,Hop=True); a=Fur(b,'fur_brown','#6f5440')
        a.o(0,.86,.08,.72,1.35,.8,R=(-14,0,0)); a.o(0,.84,-.16,.56,1.12,.56,'Belly','fur_white',.96,(-14,0,0)); [a.o(u,.5+.22*j,-.43+.05*j,.07,.12,.05,'Belly','fur_brown',.8) for j in range(4) for u in(-.16,0,.16)]
        a.o(0,1.66,-.1,.58,.56,.62,HD); a.o(0,1.56,-.27,.4,.34,.36,HD,'fur_white'); a.two(.17,1.60,-.36,.1,.26,.08,HD,'fur_black'); a.o(0,1.6,-.42,.13,.13,.22,HD,'petal_yellow'); a.o(0,1.53,-.51,.09,.17,.11,HD,'dark'); a.eyes(.19,1.73,-.33,.13)
        for q in(-1,1):
            m='LegA' if q<0 else 'LegB'; a.o(q*.37,.92,.16,.2,1.15,.66,m,None,.9,(-16,0,q*5)); a.o(q*.38,.5,.38,.13,.85,.36,m,None,.66,(-24,0,q*4)); a.o(q*.17,.26,-.02,.26,.42,.3,'Foot','fur_white'); a.r((q*.17,.12,-.04),(q*.17,.0,-.06),.1,'Foot','petal_yellow'); [a.r((q*.17,.02,-.05),(q*.17+u,.0,-.27),.06,'Foot','petal_yellow') for u in(-.09,0,.09)]; a.r((q*.17,.1,-.04),(q*.15,-.35,-.14),.04,'Foot','cognac')
        [a.o(.08*q,.16,.62+.03*abs(q),.18,1.0,.07,TL,None,(.8,.95,.8)[q+1],(-34,0,q*4)) for q in(-1,0,1)]
