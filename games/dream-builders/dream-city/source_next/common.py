from props import *
E=.3
def P(b,x,z,f,fn,*a,y=0,**k):
    with b.at(x,y,z,f): fn(b,*a,**k)
def wins(a,c,n,w,sill=3,top=10.6,**k): return [(a+(c-a)*(i+.5)/n,w,top,'win',dict(sill=sill,**k)) for i in range(n)]
def lot(b,x0,x1,z0,z1,st,holes=(),name='Lot',top=-.1):
    for r in b.cut([x0,x1,z0,z1],list(holes)): b.box(r[0],r[1],top-1,top,r[2],r[3],st,name)
def switchback(b,x0,x1,z0,H=14,run=1.4,land=5.5,st='terrazzo'):
    """two flights with a half landing; arrives at z0 on the floor above. returns the hole for that floor"""
    n=H//2; w=(x1-x0)/2-.3; zb=z0+n*run
    with b.at(x0,0,z0): b.stairs(w,n,run,1,st,'R')
    b.box(x0,x1,n-1,n,zb,zb+land,st,'HalfLanding')
    with b.at(x1,n,zb,'B'): b.stairs(w,n,run,1,st,'R')
    b.rail('x',z0,x0,x0+w+.35,y=H); return (x0,x1,z0,zb+land)
def flatroof(b,x0,x1,z0,z1,y,wall='stone',deck='concrete',h=1.8,cope='stone',holes=(),gaps=()):
    """gaps: (x0,x1,z0,z1) places where the low wall is left open, for stairs"""
    with b.group('Roof'):
        for r in b.cut([x0+.6,x1-.6,z0+.6,z1-.6],list(holes)): b.box(r[0],r[1],y-1,y,r[2],r[3],deck,'RoofDeck')
        for a in((x0,x1,z0,z0+.6),(x0,x1,z1-.6,z1),(x0,x0+.6,z0+.6,z1-.6),(x1-.6,x1,z0+.6,z1-.6)):
            for r in b.cut(list(a),list(gaps)): b.box(r[0],r[1],y-1,y+h,r[2],r[3],wall,'Parapet')
            for g in gaps:
                q=[max(a[0],g[0]),min(a[1],g[1]),max(a[2],g[2]),min(a[3],g[3])]
                if q[0]<q[1] and q[2]<q[3]: b.box(q[0],q[1],y-1,y,q[2],q[3],deck,'RoofDeck')
        for a in((x0-.2,x1+.2,z0-.2,z0+.8),(x0-.2,x1+.2,z1-.8,z1+.2),(x0-.2,x0+.8,z0+.8,z1-.8),(x1-.8,x1+.2,z0+.8,z1-.8)):
            for r in b.cut(list(a),list(gaps)): b.box(r[0],r[1],y+h,y+h+.3,r[2],r[3],cope,'Coping')
        if b.fine and x1-x0>8 and z1-z0>8 and not gaps:             # moulding under the edge
            for lo,hi,o,st in((y+h-.42,y+h,.16,cope),(y-1.02,y-.72,.12,cope)):
                for a in((x0-o,x1+o,z0-o,z0+.05),(x0-o,x1+o,z1-.05,z1+o),(x0-o,x0+.05,z0+.05,z1-.05),(x1-.05,x1+o,z0+.05,z1-.05)): b.box(a[0],a[1],lo,hi,a[2],a[3],st,'RoofMoulding',nc=1,noq=1)
def awning(b,w,y=9.6,d=3.6,c=('red','whiteboard'),drop=1.5):
    """striped awning, back edge on the wall"""
    with b.group('Awning'):
        n=max(3,int(w/1.6)); n+=1-n%2; u=w/n
        for i in range(n): b.slope(-w/2+u*i,-w/2+u*(i+1),0,y,-d,y-drop,.14,c[i%2],'AwningStripe',nc=1); b.box(-w/2+u*i,-w/2+u*(i+1),y-drop-.6,y-drop+.02,-d-.05,-d+.05,c[i%2],'AwningFringe',nc=1)
def acunit(b): 
    with b.group('AirCon'): b.box(-2,2,0,2.6,-1.6,1.6,'lightgrey','Unit'); b.cyl(0,2.65,0,2.4,.1,'dark',name='Fan',nc=1)
def sofaset(b,c='cream',a='cognac',w=8): sofa(b,w,c,a); P(b,0,-5.4,'F',coffee)
def filler(b,x0,x1,z0,z1,y0,y1,st,t=.9,sides='FBLR'):
    """closes the gap between two floors on the outside. wall centre lines given"""
    h=t/2; g=h+.03
    for s,a in(('F',(x0-h,x1+h,z0-h,z0+g)),('B',(x0-h,x1+h,z1-g,z1+h)),('L',(x0-h,x0+g,z0+g,z1-g)),('R',(x1-g,x1+h,z0+g,z1-g))):
        if s in sides: b.box(a[0],a[1],y0,y1,a[2],a[3],st,'FloorEdge')
