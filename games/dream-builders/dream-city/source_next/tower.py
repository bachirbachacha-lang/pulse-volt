"""Dream Tower: ground lobby, amenity floor, 5 apartment floors, sky penthouses, two-floor grand penthouse with roof pool."""
import sys
from kit import *
from furniture import *
b=Kit(); H=14; NL=10
E=.3                     # half an inside wall
PAL=[dict(floor='oak',sofa='cream',acc='cognac',wood='walnut',feat='wall_warm',rug='sand',kit='wall_warm',bed='sand'),
     dict(floor='walnut_floor',sofa='char',acc='mustard',wood='oakw',feat='wall_navy',rug='cream',kit='white',bed='navy'),
     dict(floor='ash',sofa='sage',acc='clay',wood='oakw',feat='wall_sage',rug='cream',kit='wall_sage',bed='sage'),
     dict(floor='oak',sofa='sand',acc='navy',wood='charwood',feat='wall_clay',rug='linen',kit='wall_dark',bed='blush')]
GRAND=dict(floor='marble',sofa='cream',acc='cognac',wood='walnut',feat='marble_dark',rug='sand',kit='wall_dark',bed='cream')

def P(x,z,f,fn,*a,y=0,**k):
    with b.at(x,y,z,f): fn(b,*a,**k)

def yoga(x,z,c,l=6):
    with b.group('Yoga'), b.at(x,0,z): b.box(-1.2,1.2,0,.12,-l/2,l/2,c,'YogaMat',nc=1,use='sit',ua=dict(Say='Yoga')); b.seat(-.9,.9,-.05,.1,.2,1.8,c,'MatSeat',notouch=1,nc=1)
# ---------------------------------------------------------------- outside walls
def side(face):
    """frame whose X runs along that side as seen from inside the plan, outside is -Z"""
    return {'F':dict(z=-35,face='F'),'B':dict(z=35,face='B'),'L':dict(x=-55,face='L'),'R':dict(x=55,face='R')}[face]
def loc(face,a,c): 
    f={'F':1,'B':-1,'L':-1,'R':1}[face]; return tuple(sorted((a*f,c*f)))
def facade(face,segs,h=13):
    """segs: (from,to,kind[,door centre,door width]) in world X (front, back) or world Z (left, right)"""
    with b.group('Facade_'+face), b.at(**side(face)):
        for s in segs:
            a,c=loc(face,s[0],s[1]); k=s[2]; dr=None
            if k=='solid': b.box(a,c,0,h,-1,0,'stone','OuterWall'); continue
            g='frost' if k=='frost' else 'glass_ext'
            ops=[]
            if len(s)>3: m=sum(loc(face,s[3],s[3]))/2; dr=(m,s[4]); ops=[(m-s[4]/2-.12,m+s[4]/2+.12,-1,9.3)]
            for r in b.cut([a,c,.35,h-.4],ops): b.box(r[0],r[1],r[2],r[3],-.6,-.35,g,'Window')
            for r in b.cut([a,c,0,.35],ops): b.box(r[0],r[1],0,.35,-.8,-.15,'bronze','Frame')
            b.box(a,c,h-.4,h,-.8,-.15,'bronze','Frame')
            n=max(1,round((c-a)/7)); u=(c-a)/n
            for i in range(n+1):
                x=a+u*i
                if dr and abs(x-dr[0])<dr[1]/2+.1: continue
                x=min(max(x,a+.15),c-.15); b.box(x-.15,x+.15,.35,h-.4,-.85,-.1,'bronze','Mullion')
            if dr:
                b.box(dr[0]-dr[1]/2,dr[0]+dr[1]/2,9,9.3,-.85,-.1,'bronze','Frame')
                for q in(-1,1): b.box(dr[0]+q*dr[1]/2-.12,dr[0]+q*dr[1]/2+.12,0,9,-.85,-.1,'bronze','Frame')
                with b.at(0,0,-.1): b.door('x',.1,dr[0],dr[1],9,'slide',swing=(s[5] if len(s)>5 else 1)*{'F':1,'B':-1,'L':-1,'R':1}[face])
def corners(h=13):
    for x in(-1,1):
        for z in(-1,1): b.box(x*55,x*56.2,0,h,z*35,z*36.2,'stone','Corner')
def band(x0,x1,z0,z1,top=0,t=1.2,out=1.6,skip=()):
    """stone line round a floor edge"""
    a,c,d,e=x0-out,x1+out,z0-out,z1+out
    for n,r in(('F',(a,c,d,z0)),('B',(a,c,z1,e)),('L',(a,x0,z0,z1)),('R',(x1,c,z0,z1))):
        if n in skip: continue
        b.box(r[0],r[1],top-t,top-.02,r[2],r[3],'stone','FloorBand')
def slab(holes=(),x0=-56,x1=56,z0=-36,z1=36,ceil='ceiling'):
    for r in b.cut([x0,x1,z0,z1],list(holes)): b.box(r[0],r[1],-1,-.1,r[2],r[3],ceil,'Slab')
def balcony(face,a,c,dep=6):
    with b.group('Balcony'), b.at(**side(face)):
        a,c=loc(face,a,c); b.box(a,c,-1.2,-.02,-2.6-dep,-2.6,'stone','BalconyFloor'); b.box(a+.3,c-.3,-.02,.04,-2.6-dep+.4,-1,'ash','Decking')
        z=-2.6-dep
        b.box(a,c,-.02,3.3,z+.05,z+.25,'glass_rail','Rail'); b.box(a-.02,c+.02,3.3,3.5,z,z+.32,'bronze','Handrail')
        for s,q in((a,1),(c,-1)): b.box(s+q*.05,s+q*.25,-.02,3.3,z+.25,-1.05,'glass_rail','Rail'); b.box(s,s+q*.32,3.3,3.5,z+.32,-1.05,'bronze','Handrail')

# ---------------------------------------------------------------- lifts, stairs
STAIR=(-10,5.5,13.3,23.7)
def core(l,label=True):
    with b.group('Core'):
        b.wall('x',4,-18,18,[(-4.5,5,8.5),(4.5,5,8.5),(14,4.4,8.5,'door',dict(st='charwood',hinge=1))],st='marble' if l in(1,8,9,10) else 'wall_warm')
        b.wall('z',-18,4,24,st='wall'); b.wall('z',18,4,24,st='wall')
        b.wall('x',24,-18,18,[(14,4.4,8.5,'door',dict(st='charwood'))] if l==1 else [],st='wall')
        b.wall('z',-10,4.3,23.7); b.wall('z',10,4.3,13); b.box(-9.7,9.7,0,13,12.2,13.2,'wall','Wall')
        b.room('Stair landing',9.7,17.7,4,23.7,'terrazzo'); b.room('Stairs',5.5,9.7,13.2,23.7,'terrazzo',rec=False)
        b.downlight(14,14,b=.7); b.sign(14,10,3.7,3,1,'STAIRS')
        if l<NL:
            with b.group('Stairs'):
                b.box(-5,5.5,0,14 if l<NL-1 else 14,18.2,18.8,'wall','StairSpine')
                for i in range(7):
                    x=5.5-1.5*i; b.box(x-1.5,x,i,i+1,13.2,18.2,'terrazzo','Step'); x=-5+1.5*i; b.box(x,x+1.5,7+i,8+i-(.1 if i==6 else 0),18.8,23.7,'terrazzo','Step')
                b.box(-9.7,-5,6,7,13.2,23.7,'terrazzo','HalfLanding'); b.cyl(-9.6,12,18.5,1,.1,'neon_white','x',nc=1,light=[16,.7])
        else: b.box(5.3,5.6,-.1,3.5,13.2,18.8,'glass_rail','Rail'); 
        for i,x in enumerate((-4.5,4.5)):
            with b.group(f'Lift{i+1}_L{l:02d}'):
                b.room('Lift cabin',x-4.1,x+4.1,4,12.2,'marble_dark',rec=False)
                b.box(x-4.2,x+4.2,9.2,9.5,4.3,12.2,'white','CabinCeiling'); b.box(x-3,x+3,9.1,9.2,6,10.5,'neon_white','CabinLight',nc=1,light=[14,.9])
                b.box(x-4.1,x+4.1,0,9.2,12,12.2,'walnut','CabinBack'); b.box(x-3.2,x+3.2,3,8.4,11.93,12,'mirror','CabinMirror',nc=1); b.box(x-3.6,x+3.6,2.8,2.95,11.6,11.8,'brass','CabinRail',nc=1)
                for q in(-1,1): b.box(x+q*4,x+q*4.2,0,9.2,4.3,12,'walnut','CabinSide')
                b.box(x-3.8,x+3.8,.02,4,5,11.5,'white','CabinZone',tr=1,nc=1,zone=[i+1,l],noq=1,bank='Tower')
                for q in(-1,1): b.box(x+(0 if q>0 else -2.55),x+(2.55 if q>0 else 0),.03,8.45,4.36,4.5,'brass','LiftDoor',door='lift',slide=q*2.4,lift=[i+1,l],nc=0,bank='Tower')
                b.sign(x,9.3,3.7,2.4,.9,'L' if l==1 else str(l),d=.12)
                b.box(x+3,x+3.5,3.6,4.6,3.55,3.7,'brass','CallButton',nc=1,call=[i+1,l],bank='Tower')
                for k in range(NL):
                    with b.at(x+3.98,0,6.1+.95*(k%2),'L'): b.box(-.36,.36,2.6+.85*(k//2),3.3+.85*(k//2),-.1,0,'brass','FloorButton',nc=1,button=[i+1,l,k+1],bank='Tower',text='L' if k==0 else str(k+1),tc='#1d1a17')
def lifthall(l,st='marble',rug=True):
    b.room('Lift hall',-18,18,-4,4,st)
    for x in(-12,0,12): b.downlight(x,0,b=.8)
    if rug: b.box(-15,15,0,.06,-2,2,'carpet_grey','Runner',nc=1)

# ---------------------------------------------------------------- apartments
def baths(*r): 
    for x0,x1,z0,z1,n in r: b.room(n,x0,x1,z0,z1,'terrazzo')
def apt_front(p,num):
    """2 bedrooms, 2 bathrooms, balcony to the street. X -55..0, Z -35..-4"""
    f=p['floor']; w=p['wood']
    b.room('Living room',-28,0,-35,-17,f); b.room('Kitchen',-12,0,-17,-4,f); b.room('Hallway',-41,-12,-17,-12,f); b.room('Entry',-18,-12,-12,-4,f)
    b.room('Master bedroom',-55,-41,-35,-12,'carpet_cream'); b.room('Bedroom 2',-41,-28,-35,-17,'carpet_cream'); baths((-55,-41,-12,-4,'Master bathroom'),(-28,-18,-12,-4,'Bathroom')); b.room('Laundry',-41,-28,-12,-4,'tile')
    b.wall('x',-12,-55,-18,[(-45,4,8.5,'door',dict(st=w)),(-34.5,4,8.5,'door',dict(st=w)),(-23,4,8.5,'door',dict(st=w,hinge=1))])
    b.wall('x',-17,-41,-28,[(-34.5,4,8.5,'door',dict(st=w,swing=-1))]); b.wall('z',-41,-35,-4.3,[(-14.5,4,8.5,'door',dict(st=w))]); b.wall('z',-28,-35,-17); b.wall('z',-28,-12,-4.3); b.wall('z',-18,-12,-4.3); b.wall('z',-12,-12,-4.3)
    # living
    P(-28+E,-26,'R',tv,8,wood=w,panel=p['feat']); P(-12.6,-26,'L',lsofa,10,8,p['sofa'],p['acc']); P(-20.2,-25,'R',coffee); P(-19.6,-25.5,'F',rug,11,11,p['rug'],p['acc'])
    P(-26.2,-33,'F',plant,5.5); P(-5.6,-25,'L',dining,2,p['sofa'],'marble' if w!='walnut' else 'walnut'); P(-5.6,-25,'F',pendant,1,2.4,5.6); P(-.5,-20.5,'L',art,4,3,(p['acc'],'brass','linen'))
    for x,z in((-21,-26),(-8,-32),(-6,-9)): b.downlight(x,z)
    P(-19,-14.5,'F',pendant,1,2,2.2)
    # kitchen
    P(-6.1,-4.3,'F',kitchen,11,p['kit'],'marble',w); P(-6,-12.2,'F',island,6.6,3,'marble',w,p['sofa']); P(-6,-12.2,'F',pendant,3,2,5)
    P(-12-E,-8.3,'L',console,4,w)
    # bedrooms
    P(-41-E,-25,'L',bed,6.4,p['bed'],p['acc'],w); P(-41-E,-20.4,'L',night,w); P(-41-E,-29.6,'L',night,w,False); P(-51.4,-12-E,'F',wardrobe,6.6,w); P(-47,-25,'F',rug,10,12,'cream',p['rug']); P(-52.6,-33,'F',plant,5); P(-54.6,-24,'R',curtain,20,p['rug']); b.downlight(-49,-25); P(-52.8,-28,'R',armchair,p['sofa'])
    P(-41+E,-26,'R',bed,5.2,p['bed'],p['acc'],w); P(-41+E,-22,'R',night,w); P(-28-E,-25,'L',wardrobe,8,w); P(-34.5,-34.6,'B',desk,5,w); b.downlight(-33.5,-27)
    P(-28-E,-31.8,'L',lambda k:k.box(-1.2,1.2,1,8,-.12,0,'mirror','Mirror')); P(-41-E,-33.2,'L',art,2.6,3.4,(p['acc'],'brass','linen'));
    # bathrooms
    P(-52.6,-8.2,'L',tub); P(-47.6,-4.3,'F',vanity,5,2,w); P(-43.1,-4.3,'F',shower,3.4,3.4); P(-49.6,-12+E,'B',toilet); P(-41-E,-9.9,'L',towel); b.downlight(-48.5,-8.5)
    P(-26,-4.3,'F',shower,3.3,4,False,True); P(-22.3,-4.3,'F',vanity,3.4,1,w); P(-19.4,-4.3,'F',toilet); P(-18-E,-9.8,'L',towel); b.downlight(-23,-8.5)
    P(-37.5,-4.3,'F',washer); P(-31.5,-4.3,'F',wardrobe,5,'white','white'); b.downlight(-34.5,-8.2,b=.6)
def apt_rear(p,num):
    """2 bedrooms, study, 2 bathrooms, side balcony. X -55..-18 for Z -4..24 and X -55..0 for Z 24..35"""
    f=p['floor']; w=p['wood']
    b.room('Living room',-55,-30,-4,16,f); b.room('Entry',-30,-18,-4,4,f); b.room('Kitchen',-30,-18,4,14,f); b.room('Study',-30,-18,14,24,f); b.room('Hallway',-36,-30,16,24,f); b.room('Back hallway',-36,-15,24,28.5,f)
    b.room('Master bedroom',-55,-36,16,35,'carpet_cream'); b.room('Bedroom 2',-15,0,24,35,'carpet_cream'); baths((-36,-27,28.5,35,'Master bathroom'),(-27,-15,28.5,35,'Bathroom'))
    b.wall('x',16,-55,-36); b.wall('z',-36,16,35,[(20,4,8.5,'door',dict(st=w)),(32,3.6,8.5,'door',dict(st=w))]); b.wall('z',-30,14,24,[(19,4,8.5,'door',dict(st=w))]); b.wall('x',14,-30,-18.3); b.wall('x',4,-30,-18.3); b.wall('x',24,-30,-18.3)
    b.wall('x',28.5,-36,-15,[(-20.4,4,8.5,'door',dict(st=w))]); b.wall('z',-27,28.5,35); b.wall('z',-15,24.3,35,[(26.4,3.6,8.5,'door',dict(st=w,swing=-1))])
    P(-47,-4+E,'B',tv,9,wood=w,panel=p['feat']); P(-47,9.8,'F',lsofa,11,8,p['sofa'],p['acc']); P(-48.5,3.4,'F',coffee); P(-47.5,3.6,'F',rug,14,11,p['rug'],p['acc']); P(-53,-2.4,'F',plant,5.5)
    P(-36.7,7,'L',dining,2,p['sofa'],'marble' if w!='walnut' else 'walnut'); P(-36.7,7,'F',pendant,1,2,5.6); P(-24,4-E,'F',console,4,w); P(-24.5,-4+E,'B',art,5,3,(p['acc'],'brass','linen'))
    for x,z in((-47,5),(-26,0),(-26,9),(-33,22),(-24,26.3)): b.downlight(x,z)
    P(-18-E,9,'L',kitchen,9.2,p['kit'],'marble',w); P(-25.6,9,'L',island,4.6,2,'marble',w,p['sofa']); P(-25.6,9,'L',pendant,2,2.4,5)
    P(-23.5,24-E,'F',books,8,8,w); P(-22,14+E,'B',desk,5,w); b.downlight(-24,19); P(-18-E,20.8,'L',armchair,p['acc'])
    P(-47,16+E,'B',bed,6.4,p['bed'],p['acc'],w); P(-51.6,16+E,'B',night,w); P(-42.4,16+E,'B',night,w,False); P(-36-E,26,'L',wardrobe,7,w); P(-47,22,'F',rug,12,10,'cream',p['rug']); P(-53,33,'F',plant,5); P(-46,34.7,'F',curtain,16,p['rug']); b.downlight(-46,27); P(-52,29,'R',armchair,p['sofa'])
    P(-33.2,28.5+E,'B',vanity,3.6,1,w); P(-29,28.5+E,'B',shower,3.3,3.4); P(-31,34.7,'F',toilet); b.downlight(-31.5,32,b=.7)
    P(-25.2,31.8,'L',tub,5.6); P(-15-E,32,'L',vanity,4,1,w); P(-19.8,34.7,'F',toilet); P(-22.6,34.7,'F',towel); b.downlight(-20.5,32,b=.7)
    P(0-.5,30,'L',bed,5.2,p['bed'],p['acc'],w); P(-.5,26.2,'L',night,w); P(-6.5,24+E,'B',wardrobe,7,w); P(-14.7,32,'R',art,3,3,(p['acc'],'brass','linen')); b.downlight(-9,30)
def balcony_set(cx,cz,face,p):
    with b.at(cx,0,cz,face):
        for s in(-1,1): P(s*4.5,.0,'F',armchair,p['sofa'])
        b.cyl(0,.9,-1.3,2,1.8,'marble_dark'); 
def typical(l):
    y=(l-1)*H
    with b.group(f'Level_{l:02d}'), b.at(0,y,0):
        slab([STAIR]); band(-56,56,-36,36); corners(); core(l); lifthall(l,'marble')
        doors=lambda s:dict(st='walnut',hinge=1)
        b.wall('x',-4,-55,55,[(-15,4.4,8.5,'door',dict(st='walnut')),(15,4.4,8.5,'door',dict(st='walnut',hinge=1))])
        for s in(-1,1): b.wall('z',s*18,-4,4,[(0,4.4,8.5,'door',dict(st='walnut'))])
        b.wall('z',0,-35,-4.3,t=1); b.wall('z',0,24.3,35,t=1)
        for k,(x,z,f) in enumerate(((-11.4,-3.7,'B'),(11.4,-3.7,'B'),(-17.7,3.2,'R'),(17.7,3.2,'L'))):
            with b.at(x,6,z,f): b.sign(0,0,0,1.6,.9,f'{l}0{k+1}')
        for x in(-6,6): P(x,-3.7,'B',art,3.4,3)
        for s,(n,fn,i) in {-1:('01',apt_front,0),1:('02',apt_front,1)}.items():
            with b.group(f'Apartment_{l}{n}'), b.at(0,0,0,mirror=s>0):
                p=PAL[(l+i*2)%4]; fn(p,l); balcony('F',-27,-1.5); balcony_set(-19,-38,'F',p); P(-3,-42,'F',planter,2.4,1.6)
        for s,(n,fn,i) in {-1:('03',apt_rear,1),1:('04',apt_rear,3)}.items():
            with b.group(f'Apartment_{l}{n}'), b.at(0,0,0,mirror=s>0):
                p=PAL[(l+i*2+(i==3))%4]; fn(p,l)
                balcony('L',-3,15); balcony_set(-58,1.5,'L',p)
        facade('F',[(-55,-41,'glass'),(-41,-28,'glass'),(-28,0,'glass',-6.2,5.5,-1),(0,28,'glass',6.2,5.5),(28,41,'glass'),(41,55,'glass')])
        facade('B',[(-55,-36,'glass'),(-36,-15,'frost'),(-15,0,'glass'),(0,15,'glass'),(15,36,'frost'),(36,55,'glass')])
        for f in 'LR': facade(f,[(-35,-12,'glass'),(-12,-4,'frost'),(-4,16,'glass',13,4.6,-1),(16,35,'glass')])

# ---------------------------------------------------------------- level 8: two sky penthouses
def sky(p,num):
    f='marble'; w=p['wood']
    b.room('Grand living room',-40,0,-35,-12,p['floor']); b.room('Kitchen',-18,0,-12,-4,p['floor']); b.room('Gallery',-36,-18,-12,-4,p['floor']); b.room('Entry',-30,-18,-4,4,f); b.room('Library',-55,-40,-35,-12,p['floor'])
    b.room('Hallway',-36,-30,-4,14,p['floor']); b.room('Bedroom 2',-55,-36,-12,2,'carpet_cream'); baths((-55,-36,2,14,'Bathroom 2'),(-30,-18,4,10,'Powder room'),(-30,0,24,35,'Spa bathroom')); b.room('Walk-in closet',-30,-18,10,24,'carpet_cream'); b.room('Master suite',-55,-30,14,35,'carpet_cream')
    b.wall('z',-40,-35,-12,[(-20,5,9)]); b.wall('x',-12,-55,-40); b.wall('z',-36,-12,14,[(-8,4,8.5,'door',dict(st=w)),(8,4,8.5,'door',dict(st=w))]); b.wall('x',2,-55,-36)
    b.wall('x',14,-55,-30,[(-33,4,8.5,'door',dict(st=w))]); b.wall('z',-30,4,35,[(7,4,8.5,'door',dict(st=w)),(18,4,8.5,'door',dict(st=w)),(29.5,4,8.5,'door',dict(st=w))]); b.wall('x',4,-30,-18.3); b.wall('x',10,-30,-18.3); b.wall('x',24,-30,-18.3)
    b.wall('x',-4,-30,0,[(-24,8,10)]) 
    P(-.5,-24,'L',fireplace,10); P(-14,-24,'R',lsofa,12,8,p['sofa'],p['acc']); P(-8.6,-23,'R',coffee,5,3); P(-9,-24,'F',rug,15,16,p['rug'],p['acc']); P(-2.4,-32.6,'F',plant,6.5); P(-3,-15.5,'L',armchair,p['acc'])
    P(-31,-24,'L',dining,4,p['sofa'],'marble_dark'); P(-31,-24,'L',pendant,4,2.6,5); P(-38.6,-33,'F',plant,6); P(-22,-12.8,'F',lamp)
    for x,z in((-10,-20),(-20,-30),(-24,-8),(-24,0),(-33,5)): b.downlight(x,z)
    P(-8.5,-4.3,'F',kitchen,15,p['kit'],'marble_dark',w); P(-8.5,-12.6,'F',island,9,4,'marble_dark',w,p['sofa']); P(-8.5,-12.6,'F',pendant,3,2.8,5)
    P(-54.6,-24,'R',desk,6,w); P(-47.5,-12-E,'F',books,13,10,w); P(-44,-32,'B',armchair,'leather'); P(-50,-32,'B',armchair,'leather'); P(-47,-24,'F',rug,8,10,'cognac','navy'); b.downlight(-47,-22)
    P(-24,4-E,'F',console,4,w);
    P(-46,-12+E,'B',bed,6,p['bed'],p['acc'],w); P(-50.2,-12+E,'B',night,w); P(-41.8,-12+E,'B',night,w); P(-46,2-E,'F',wardrobe,9,w); b.downlight(-46,-3); P(-54.6,-5,'R',curtain,12,p['rug'])
    P(-52.4,8,'L',tub); P(-45,2+E,'B',vanity,6,2,w); P(-39,14-E,'F',toilet); P(-43.4,14-E,'F',shower,4,4); b.downlight(-45,8)
    P(-22,4+E,'B',vanity,3.6,1,w); P(-18-E,8.2,'L',toilet); b.downlight(-24,7,b=.7)
    P(-24,10+E,'B',wardrobe,11,w); P(-24,24-E,'F',wardrobe,11,w); P(-24,17,'F',lambda k:k.box(-1.8,1.8,0,1.6,-1,1,p['sofa'],'Ottoman')); P(-18-E,17,'L',lambda k:k.box(-1.5,1.5,1,9,-.12,0,'mirror','Mirror')); b.downlight(-24,17)
    P(-44,14+E,'B',bed,7,p['bed'],p['acc'],w); P(-49,14+E,'B',night,w); P(-39,14+E,'B',night,w); P(-44,20.5,'F',rug,14,11,'cream',p['rug']); P(-52,30,'R',armchair,p['sofa']); P(-46,34.6,'F',sofa,7,p['sofa'],p['acc']); P(-33,32.5,'F',plant,6); P(-54.6,24,'R',curtain,18,p['rug']); b.downlight(-44,26); P(-44,24,'F',pendant,1,1,3)
    P(-14,30.2,'F',tub,6.4,3.2); P(-24,24+E,'B',vanity,7,2,w); P(-3,34.7,'F',shower,5,5,True,False); P(-7.6,24+E,'B',toilet); P(-27.5,33,'F',plant,5)
    with b.group('Sauna'), b.at(-2.8,0,24.6):
        b.box(-2.6,2.3,0,1.6,0,1.8,'oakw','SaunaBench'); b.box(-2.6,2.3,0,9,-.2,0,'oakw'); b.box(-2.8,-2.6,0,9,-.2,4.4,'oakw'); b.box(-2.6,-.9,0,9,4.2,4.4,'glass'); b.box(1.3,2.3,0,9,4.2,4.4,'glass'); b.box(-2.8,2.3,9,9.3,-.2,4.4,'oakw')
    for x in(-23,-11): b.downlight(x,30)
def level8():
    l=8
    with b.group('Level_08'), b.at(0,(l-1)*H,0):
        slab([STAIR]); band(-56,56,-36,36); corners(); core(l); lifthall(l,'marble')
        for s in(-1,1): b.wall('z',s*18,-4,4,[(0,5,9,'door',dict(st='charwood'))])
        b.wall('z',0,-35,-4.3,t=1); b.wall('z',0,24.3,35,t=1)
        for x,f,k in((-17.7,'R',1),(17.7,'L',2)):
            with b.at(x,6,3.2,f): b.sign(0,0,0,1.6,.9,f'PH{k}')
        P(0,-3.7,'B',art,8,4)
        for s,pp in((-1,PAL[0]),(1,PAL[1])):
            with b.group(f'SkyPenthouse_{1 if s<0 else 2}'), b.at(0,0,0,mirror=s>0): sky(pp,0); balcony('F',-38,-2.5); balcony('L',15,34); balcony_set(-28,-38,'F',pp); balcony_set(-12,-38,'F',pp); P(-58.4,24,'L',lounger); P(-58.4,29,'L',lounger)
        facade('F',[(-55,-40,'glass'),(-40,0,'glass',-20,7),(0,40,'glass',20,7),(40,55,'glass')]); facade('B',[(-55,-30,'glass'),(-30,0,'frost'),(0,30,'frost'),(30,55,'glass')])
        for f in 'LR': facade(f,[(-35,-12,'glass'),(-12,2,'glass'),(2,14,'frost'),(14,35,'glass',18.5,4.6)])

# ---------------------------------------------------------------- levels 9 and 10: the grand penthouse
VOID=(-20,20,-35.5,-10); PST=(18.3,24.6,8,24)
def level9():
    p=GRAND; w='walnut'
    with b.group('Level_09'), b.at(0,8*H,0):
        slab([STAIR]); band(-56,56,-36,36); corners(); core(9)
        with b.group('GrandPenthouse_Main'):
            b.room('Foyer',-18,18,-4,4,'marble'); b.room('Great room',-30,30,-35,-4,'marble'); b.room('Dining room',-55,-30,-35,-12,'walnut_floor'); b.room('Chef kitchen',-55,-30,-12,6,'marble'); b.room('Cinema',30,55,-35,-12,'carpet_navy'); b.room('Juice bar and games room',30,55,-12,6,'walnut_floor')
            b.room('West hall',-30,-18,-4,24,'marble'); b.room('East hall',18,30,-4,24,'marble'); b.room('Rear hall',-30,30,24,28.4,'marble'); b.room('Guest suite',-55,-30,6,35,'carpet_cream'); b.room('Office',30,55,6,35,'walnut_floor')
            baths((-30,-14,28.4,35,'Guest bathroom'),(-14,-3,28.4,35,'Powder room')); b.room('Arcade room',-3,13,28.4,35,'carpet_navy'); b.room('Laundry',13,30,28.4,35,'tile')
            # walls
            b.wall('z',-30,-35,35,[(-23,14,11),(-3,10,10),(14,4.4,8.5,'door',dict(st=w))],st='wall_warm'); b.wall('z',30,-35,35,[(-23,5,9,'door',dict(st=w)),(-3,10,10),(14,4.4,8.5,'door',dict(st=w))],st='wall_warm')
            b.wall('x',-12,-55,-30,[(-42,14,11)]); b.wall('x',-12,30,55); b.wall('x',6,-55,-30); b.wall('x',6,30,55)
            b.wall('x',28.4,-30,30,[(-8.5,4,8.5,'door',dict(st=w)),(5,5,9,'glass'),(21,4,8.5,'door',dict(st=w)),(-22,4,8.5,'door',dict(st=w))]); 
            for x in(-14,-3,13): b.wall('z',x,28.4,35)
            for x in(-12,12): b.box(x-1,x+1,0,12.99,-11,-9,'marble','Column')
            # great room, two floors high
            P(21,-12.6,'F',sculpture); P(-21,-12.6,'F',sculpture); P(30-E,-31.6,'L',slats,6,12); P(30-E,-9.8,'L',art,3,4); P(-13.5,-30.4,'F',side_table); P(13.5,-29.6,'F',side_table); P(-24,-22,'F',lambda k:[armchair(k,'cognac')]); P(-24,-29.5,'B',lambda k:[armchair(k,'cognac')]); P(-24,-25.7,'F',rug,8,12,'cognac','sand'); P(-9,-22,'R',lsofa,13,9,'cream','cognac')
            P(9,-22,'L',sofa,12,'cream','cognac'); P(0,-22,'L',coffee,6.4,3.4); P(0,-22,'F',rug,24,18,'sand','cream')
            P(-3,-12.6,'F',armchair,'cognac'); P(3,-12.6,'F',armchair,'cognac'); P(24,-27,'R',piano); P(-30+E,-9.8,'R',art,3,4); P(-26,-32,'F',plant,8); P(27,-32.6,'F',plant,7); P(-16,-32.4,'F',plant,7); P(16,-32.4,'F',plant,7)
            with b.group('Chandelier'):
                b.cyl(0,20.5,-22,.12,12,'brass',nc=1)
                for r,y,n in((5,14.4,12),(3.4,12.6,9),(1.8,11,6)):
                    for i in range(n): a=2*math.pi*i/n; b.box(r*math.cos(a)-.12,r*math.cos(a)+.12,y-.8,y+.8,-22+r*math.sin(a)-.12,-22+r*math.sin(a)+.12,'neon',nc=1)
                    b.cyl(0,y+.9,-22,r*2+.5,.12,'brass',nc=1)
                b.ball(0,12.6,-22,1.2,'neon',nc=1,light=[44,1.3])
            for x,z in((-25,-20),(25,-20),(-8,0),(8,0),(-24,10),(24,-2),(-20,26),(0,26),(22,26)): b.downlight(x,z)
            # dining and kitchen
            P(-42.5,-24,'F',dining,5,'cream','walnut'); P(-42.5,-24,'F',pendant,5,2.6,3.5,11.85); P(-52.6,-33,'F',plant,6.5); P(-30-E,-32.6,'L',art,3,4); P(-42.5,-24,'F',rug,18,12,'sand','cognac'); P(-54.6,-22,'R',console,7,w)
            P(-43,6-E,'F',kitchen,20,'wall_dark','marble',w); P(-43,-3.4,'F',island,13,5,'marble','walnut','leather'); P(-43,-3.4,'F',pendant,4,3,3.9,11.85); b.downlight(-50,-3,11.85); b.downlight(-36,-3,11.85)
            # cinema
            with b.group('Cinema'):
                with b.at(55-.6,0,-23.5,'L'): b.box(-8,8,2.6,11.4,-.35,-.1,'black'); b.box(-7.8,7.8,2.8,11.2,-.42,-.35,'screen','Screen',use='tv',ua=dict(Kind='cinema')); b.box(-9,9,.4,1.8,-1.6,0,'charwood')
                for r,(x,h) in enumerate(((44,0),(37.4,1))):
                    if h: b.box(33,38.4,0,1,-32.5,-14.5,'carpet_navy','Riser')
                    for i in range(4):
                        with b.at(x-1,h,-29.7+i*4.1,'R'): armchair(b,'navy')
                b.box(33,55,12.6,12.75,-34.4,-34.2,'neon_blue','Glow',nc=1); b.downlight(36,-23,b=.6); b.downlight(48,-23,b=.5)
            # bar and games
            P(43,6-E,'F',juicebar,12,4); P(42,-7.6,'F',pooltable) ; P(42,-7.6,'F',pendant,2,3,5.4); P(52.6,-10,'F',plant,6)
            b.box(-54.9,-33,11.85,12.05,-30.5,-12.4,'ceiling','DropCeiling'); b.box(-54.9,-33,11.85,12.05,-11.6,5.6,'ceiling','DropCeiling')
            # guest suite
            P(-45,6+E,'B',bed,7,'sand','cognac',w); P(-50,6+E,'B',night,w); P(-40,6+E,'B',night,w); P(-45,12.5,'F',rug,14,11,'cream','sand'); P(-30-E,25,'L',wardrobe,10,w); P(-54.6,20,'R',curtain,24,'sand'); P(-52,26,'R',armchair,'cream'); P(-46,34.6,'F',sofa,8,'cream','cognac'); b.downlight(-44,20); P(-33,32,'F',plant,6)
            P(-22,34.7,'F',vanity,6,2,w); P(-16.4,34.7,'F',shower,4,3.3,True,False); P(-28,34.7,'F',toilet); b.downlight(-22,31.6); P(-30+E,31.2,'R',towel)
            P(-10.6,34.7,'F',vanity,4,1,w); P(-5,34.7,'F',toilet); b.downlight(-8.5,31.4)
            # arcade
            for q,x in enumerate((-.9,2.3,7.7,10.9)): P(x,34.8,'F',arcade,q+1)
            b.box(-2.7,12.7,12.3,12.45,34.5,34.7,'neon_purple','Glow',nc=1); b.box(3.9,6.1,0,2.4,33.6,34.8,'walnut','Cabinet'); b.sign(5,8,34.9,3,1,'PLAY',st='dark',color='#ffd75e')
            b.downlight(5,31,b=.7); P(22,34.7,'F',washer,3); P(16,34.7,'F',wardrobe,5,'white','white'); b.downlight(21,31.5,b=.6)
            # office
            P(55-.5,20,'L',books,14,11,w); P(43,6+E,'B',books,16,11,w); 
            with b.group('ExecutiveDesk'), b.at(43,0,20): b.box(-4,4,2.35,2.6,-1.6,1.6,'walnut'); b.box(-3.8,-2.4,0,2.35,-1.4,1.4,'walnut'); b.box(2.4,3.8,0,2.35,-1.4,1.4,'walnut'); b.box(-1.4,1.4,3,4.6,-.25,-.1,'black'); b.box(-.15,.15,2.6,3,-.4,-.25,'black')
            with b.group('ExecutivePC'), b.at(43,0,20,'B'): b.box(-1.35,1.35,3.05,4.55,-.32,-.25,'screen','Screen',use='tv',ua=dict(Kind='pc'))
            P(43,23.6,'F',chair,'leather','black'); P(40.5,16.4,'B',chair,'leather'); P(45.5,16.4,'B',chair,'leather'); P(43,20,'F',rug,14,12,'navy','sand'); P(42,34.6,'F',sofa,8,'leather','cream'); P(52.6,33,'F',plant,6); b.downlight(43,20); b.downlight(43,29)
            # private stair
            with b.group('PrivateStair'):
                for i in range(14): b.box(18.4,24.2,i+.5,i+1-(.1 if i==13 else 0),4.3+1.4*i,4.3+1.4*(i+1)+.1,'marble','Step')
                for i in range(7): b.box(24.2,24.4,2*i,2*i+4.4,4.3+2.8*i,4.3+2.8*(i+1),'glass_rail','Rail')
        facade('F',[(-55,-30,'glass'),(-30,30,'glass'),(30,55,'solid')]); facade('B',[(-55,-30,'glass'),(-30,-3,'frost'),(-3,30,'solid'),(30,55,'glass')])
        facade('L',[(-35,-12,'glass'),(-12,6,'glass'),(6,35,'glass')]); facade('R',[(-35,-12,'solid'),(-12,6,'glass'),(6,35,'glass')])
def level10():
    w='walnut'
    with b.group('Level_10'), b.at(0,9*H,0):
        slab([STAIR,VOID,PST]); band(-56,56,-36,36); core(10)
        with b.group('GrandPenthouse_Upper'):
            b.room('Upper gallery',-22,30,-10,4,'walnut_floor'); b.room('West passage',-22,-18,4,24,'walnut_floor'); b.room('East passage',18,30,4,24,'walnut_floor',holes=[PST]); b.room('Rear hall',-22,30,24,28.4,'walnut_floor')
            b.room('Master suite',30,55,-35,-4,'carpet_cream'); baths((30,55,-4,14,'Master spa bathroom'),(14,30,28.4,35,'Family bathroom')); b.room('Walk-in closet',20,30,-35,-10,'carpet_cream'); b.room('Kids bedroom',30,55,14,35,'carpet_cream'); b.room('Yoga room',-4,14,28.4,35,'ash'); b.room('Study',-22,-4,28.4,35,'walnut_floor')
            # void rail and walls
            b.box(-20,20,-.1,3.4,-10.1,-9.9,'glass_rail','Rail'); b.box(-20,20,3.4,3.6,-10.2,-9.8,'brass','Handrail'); b.box(-20.3,-19.7,0,13,-35,-9.7,'wall','Wall') ; b.wall('z',20,-35,-9.7)
            b.box(-22,-20.3,-.1,0,-35,-10,'walnut_floor','Ledge')
            b.wall('x',-10,20,30); b.wall('z',30,-35,35,[(-7,4.4,8.5,'door',dict(st=w)),(-22,4,8.5,'door',dict(st=w)),(26.2,3.8,8.5,'door',dict(st=w))])
            b.wall('x',-4,30.3,55,[(38,4.4,8.5,'door',dict(st=w))]); b.wall('x',14,30.3,55); b.wall('x',28.4,-22,30,[(-13,4,8.5,'door',dict(st=w)),(5,5,9,'glass'),(22,4,8.5,'door',dict(st=w))])
            for x in(-4,14): b.wall('z',x,28.4,35)
            b.box(24.5,24.7,-.1,3.4,8,24,'glass_rail','Rail'); b.box(24.45,24.75,3.4,3.6,8,24,'brass','Handrail'); b.box(18.3,24.7,-.1,3.4,7.8,8,'glass_rail','Rail')
            for x,z in((-14,-4),(0,-6),(14,-4),(27,-4),(27,14),(-20,14),(-14,26),(4,26),(20,26)): b.downlight(x,z)
            P(27,-9.6,'B',console,3.6,w); P(-20.6,20,'F',plant,5)
            # master suite
            P(43,-4-E,'F',bed,7.6,'cream','cognac','walnut'); P(48.2,-4-E,'F',night,w)
            P(43,-10.5,'F',rug,16,12,'sand','cream'); P(43,-27,'F',lambda k:(sofa(k,9,'cream','cognac'))); P(43,-32,'F',coffee); P(52.4,-32.8,'F',plant,6.5); P(33,-32.8,'F',plant,6.5); P(54.6,-20,'L',curtain,26,'sand',11.3); b.downlight(38,-12); b.downlight(48,-24); P(43,-19,'F',pendant,1,1,3); P(30+E,-15,'R',art,5,4)
            P(20+E,-24,'R',wardrobe,18,w); P(26,-10-E,'F',lambda k:k.box(-1.6,1.6,.5,9,-.12,0,'mirror','Mirror')); P(26.2,-24,'F',lambda k:k.box(-1.1,1.1,0,3,-5,5,'marble','Dresser')); b.downlight(26,-22)
            # spa
            P(48.4,4,'L',tub,7,3.6); P(43,14-E,'F',vanity,8,2,w); P(34,14-E,'F',shower,6,5); P(52.6,14-E,'F',toilet); P(52.6,-1.2,'F',plant,5); P(30+E,4,'R',towel); b.downlight(36,4); b.downlight(46,6)
            # family bathroom, kids, yoga, study
            P(17,31.9,'L',tub,5.6); P(26,34.7,'F',vanity,5,2,w); P(21,34.7,'F',toilet); b.downlight(22,31.5)
            for z,c in((18.4,'sage'),(25.6,'clay')) : P(55-.6,z,'L',bed,4.2,c,'mustard','oakw')
            P(54.4,22,'L',night,'oakw'); P(43,14+E,'B',books,9,6,'oakw'); P(42,34.6,'F',desk,6,'oakw'); P(41,24,'F',rug,12,10,'blush','sage'); P(33.4,16.6,'F',plant,4); b.downlight(42,24)
            for x in(-.5,3.5,7.5): yoga(x+1.1,32.2,('sage','blush','navy')[int(x/4+.2)%3],4.4)
            P(11.6,33,'F',plant,5); b.downlight(5,31.6)
            P(-7.6,34.7,'F',desk,5.6,w); P(-22+.6,31.6,'R',books,5,8,w); b.downlight(-13,31.4)
        # inside/outside line at X=-22
        with b.group('TerraceWall'), b.at(-22,0,0,'L'):
            for a,c in((-35,-28.4),(-28.4,-24),(-24,-4),(-4,10),(10,35)):
                door=(a,c)==(-4,10); ops=[(0,6,-1,9)] if door else []
                for r in b.cut([a,c,.35,12.6],ops): b.box(r[0],r[1],r[2],r[3],-.6,-.35,'glass_ext','Window')
                for r in b.cut([a,c,0,.35],ops): b.box(r[0],r[1],0,.35,-.8,-.15,'bronze','Frame')
                b.box(a,c,12.6,13,-.8,-.15,'bronze','Frame'); n=max(1,round((c-a)/7))
                for i in range(n+1):
                    x=min(max(a+(c-a)*i/n,a+.15),c-.15)
                    if not(door and 0<x<6): b.box(x-.15,x+.15,.35,12.6,-.85,-.1,'bronze','Mullion')
            b.box(0,6,9,9.3,-.85,-.1,'bronze','Frame'); b.door('x',0,3,6,9,'slide')
        b.box(-23,-22,0,13,-36.2,-35,'stone','Corner'); b.box(-23,-22,0,13,35,36.2,'stone','Corner')
        for z in(-1,1): b.box(55,56.2,0,13,z*35,z*36.2,'stone','Corner')
        facade('F',[(-22,20,'glass'),(20,30,'frost'),(30,55,'glass')]); facade('B',[(-22,14,'glass'),(14,30,'frost'),(30,55,'glass')]); facade('R',[(-35,-4,'glass'),(-4,14,'frost'),(14,35,'glass')])
        terrace()
    with b.group('Roof'), b.at(0,10*H,0):
        slab(x0=-23); band(-22.5,56,-36,36,top=.9,t=2.1); b.box(-22.5,56,-.1,.1,-36,36,'concrete','RoofDeck')
        for f in((-20,54,-35.6,-35.2),(-20,54,35.2,35.6)): 
            for i in range(19): b.box(f[0]+i*4.1,f[0]+i*4.1+.5,.1,9,f[2]-.4,f[3]+.4,'bronze','CrownFin')
        for i in range(17): b.box(55.2,56,.1,9,-34+i*4.25-.25,-34+i*4.25+.25,'bronze','CrownFin')
        b.box(-21,55,8.4,8.8,-36.4,-34.8,'bronze','CrownRing'); b.box(-21,55,8.4,8.8,34.8,36.4,'bronze','CrownRing'); b.box(54.8,56.4,8.4,8.8,-34.8,34.8,'bronze','CrownRing')
        b.box(-20,54,.1,7,-31,31,'wall_dark','PlantRoom'); b.box(-20.2,54.2,7,7.4,-31.2,31.2,'neon','CrownGlow',nc=1)
        with b.at(17,4.2,-36.5): b.sign(0,0,0,38,5.4,'DREAM TOWER',st='black',color='#ffe3b5',d=.3)
def terrace():
    with b.group('RoofTerrace'):
        b.room('Roof terrace',-55.4,-22.8,-35.4,35.4,'ash')
        for n,(a,c,d,e) in dict(F=(-55.6,-23,-35.7,-35.5),B=(-55.6,-23,35.5,35.7),L=(-55.8,-55.6,-35.7,35.7)).items():
            b.box(a,c,0,3.6,d,e,'glass_rail','Rail'); b.box(a-.05,c,3.6,3.8,d-.08,e+.08,'bronze','Handrail')
        with b.group('Pool'):
            x0,x1,z0,z1=-52,-36,-28,8; T=6.3                         # world: water 124..132, x and z on multiples of 4
            b.box(x0-1,x1+1,-.1,.02,z0-1,z1+1,'pool_tile','PoolFoot',nc=1); b.water(x0,x1,-2,6,z0,z1)
            for a,c in((x0-1,x0),(x1,x1+1)): b.box(a,c,0,T-.3,z0-1,z1,'glass_rail','PoolGlass'); b.box(a-.1,c+.1,T-.3,T,z0-1.1,z1,'marble','PoolRim')
            b.box(x0,x1,0,T-.3,z0-1,z0,'glass_rail','PoolGlass'); b.box(x0+.1,x1-.1,T-.3,T,z0-1.1,z0+.1,'marble','PoolRim')
            b.box(x0-1,x1+1,0,T,z1,z1+5.4,'marble','PoolDeck'); b.box(x0+1,x0+2.4,.1,T-1.2,z1-2.1,z1,'pool_tile','PoolStepsIn')
            for i in range(3): b.box(x1-8,x1-2,0,T-1.4*(i+1),z1-1.6*(i+1),z1-1.6*i,'pool_tile','PoolStepsIn')
            for i in range(6): b.box(x1+1+1.3*i,x1+1+1.3*(i+1),0,T-1.05*(i+1),z1+.2,z1+5.2,'marble','PoolSteps')
            b.rail('x',z1+5.2,x0-1,x1+1,3.2,T); b.rail('z',x0-.8,z1+.1,z1+5,3.2,T)
            for z in(-22,-10,2): b.box(x1-.12,x1-.02,1.2,1.5,z-1.5,z+1.5,'neon_blue','PoolLight',nc=1,light=[22,1])
        for z in(-28,-23.4,-18.8): P(-26.4,z,'L',lounger)
        P(-29,-32.6,'F',parasol)
        P(-46,23,'F',hottub)
        with b.group('OutdoorLounge'):
            P(-31,33.4,'F',lsofa,12,8,'linen','cognac'); P(-32.6,27,'F',firepit)
        with b.group('OutdoorKitchen'), b.at(-46,0,34.6): b.box(-6,6,0,3,-2.4,0,'stone_dark'); b.box(-6.1,6.1,3,3.2,-2.5,0,'marble_dark'); b.box(-2,1.4,3.2,4.2,-2.1,-.3,'steel','Grill',use='cook',ua=dict(Dishes='Burger|Grilled corn|Kebab',What='Grill')); b.box(2.6,4.6,3.2,3.24,-1.9,-.6,'steel','Sink',nc=1); tap(b,3.6,3.2,-.35,1.1,.85,3.24)
        for z in(-33.6,): P(-46,z,'F',planter,16,1.8)
        P(-54,31.4,'L',planter,6,1.6); P(-24,20,'L',planter,6,1.6)

# ---------------------------------------------------------------- levels 1 and 2
def level1():
    with b.group('Level_01_Lobby'):
        b.box(-55.5,55.5,-1,-.1,-35.5,35.5,'concrete','Slab'); corners(27); core(1)
        b.room('Lobby',-55,55,-35,-4,'marble'); b.room('Lift hall',-18,18,-4,4,'marble'); [b.downlight(x,0) for x in(-12,0,12)]; b.room('West lounge',-55,-18,-4,4,'marble'); b.room('East lounge',18,55,-4,4,'marble')
        b.room('Mail and parcel room',-55,-36,4,24,'terrazzo'); b.room('Management office',-36,-18,4,24,'carpet_grey'); baths((18,36,4,24,'Womens restroom'),(36,55,4,24,'Mens restroom')); b.room('Bike store',-55,-18,24,35,'rubber'); b.room('Service hall',-18,18,24,35,'concrete'); b.room('Storage',18,55,24,35,'concrete')
        W=dict(st='walnut')
        b.wall('x',4,-55,-18,[(-45,5,9),(-27,4.4,8.5,'glass')],st='wall_warm'); b.wall('x',4,18,55,[(27,4.4,8.5,'door',W),(45,4.4,8.5,'door',W)],st='wall_warm')
        b.wall('z',-36,4,24); b.wall('z',36,4,24); b.wall('x',24,-55,-18,[(-45,5,8.5,'door',dict(st='steel'))]); b.wall('x',24,18,55); b.wall('z',-18,24,35,[(29.5,5,8.5,'door',dict(st='steel'))]); b.wall('z',18,24,35,[(29.5,5,8.5,'door',dict(st='steel'))])
        # reception
        with b.group('Reception'), b.at(-34,0,-14.5,'R'):
            b.box(-7,7,.2,3.6,-1.4,0,'walnut','Desk'); b.box(-7.2,7.2,3.6,3.85,-1.8,.8,'marble_dark'); b.box(-6.8,6.8,.05,.2,-1.3,-.1,'neon','Glow',nc=1); b.box(-7,-5.6,.2,3.6,0,4,'walnut'); 
            for x in(-2.6,2.6):
                b.box(x-1.1,x+1.1,4.2,5.6,.2,.35,'black'); b.box(x-.15,x+.15,3.85,4.2,.2,.35,'black'); P(x,4.4,'F',chair,'leather_dark')
                with b.group('ReceptionPC'), b.at(x,0,.3,'B'): b.box(-1.05,1.05,4.25,5.55,-.12,-.05,'screen','Screen',use='tv',ua=dict(Kind='pc'))
            b.box(-9,9,0,20,7.6,8,'marble_green','FeatureWall'); b.sign(0,12,7.6,14,3,'DREAM TOWER',st='brass',color='#1d1a17',d=.2); b.box(-9,9,20,20.3,7.4,8,'neon','Glow',nc=1)
        # seating
        P(18,-20,'F',rug,22,16,'sand','cognac'); P(10.6,-20,'R',sofa,9,'cream','cognac'); P(25.4,-20,'L',sofa,9,'cream','cognac'); P(18,-20,'L',coffee,5,3); P(18,-13.2,'F',armchair,'cognac'); P(-18,-26,'F',rug,14,12,'sand','navy'); P(-18,-21,'F',sofa,8,'navy','cream'); P(-18,-27.4,'F',coffee); P(-8,-33.4,'F',plant,8); P(8,-33.4,'F',plant,8); P(-52,-32,'F',plant,9); P(52,-32,'F',plant,9); P(32,-7,'F',plant,7)
        # water wall and cafe
        with b.group('WaterWall'), b.at(0,0,-4.4): 
            for s in(-1,1): b.box(s*8,s*16,0,1.2,-3,0,'marble_dark'); b.box(s*8.4,s*15.6,1.2,1.25,-2.7,-.4,'water',nc=1); b.box(s*8.4,s*15.6,1.2,12,-.35,-.25,'water_clear',nc=1); [b.box(s*(8.7+.75*i),s*(9.2+.75*i),1.2,12,-.25,-.2,'stone_dark',nc=1) for i in range(9)]; b.box(s*8,s*16,1.2,12.4,-.2,0,'marble_dark')
        with b.group('Cafe'):
            P(54.4,-18,'L',juicebar,16,5)
            for z in(-30,-9): 
                with b.at(38,0,z): b.cyl(0,2.4,0,2.6,.15,'marble'); b.cyl(0,1.2,0,.3,2.3,'brass'); P(0,2.7,'F',chair,'cognac'); P(0,-2.7,'B',chair,'cognac')
        with b.group('LobbyChandelier'):
            for i in range(26):
                a=i*2.4; r=1.2+i*.27; b.cyl(r*math.cos(a),26.9-(5+(i*37%9))/2,-20+r*math.sin(a),.05,5+(i*37%9),'brass',nc=1); b.ball(r*math.cos(a),26.5-(5+(i*37%9)),-20+r*math.sin(a),.9,'neon',nc=1,**(dict(light=[40,1]) if i in(0,12) else {}))
        for x in(-44,-24,24,44): b.downlight(x,0)
        P(0,-24,'F',rug,14,14,'cream','sand')
        with b.group('CentrePiece'), b.at(0,0,-24): b.cyl(0,1.2,0,6,2.4,'marble_dark',name='Table'); b.cyl(0,3,0,1.4,1.2,'brass',nc=1); b.ball(0,5,0,3.6,'leaf',nc=1); b.ball(1.3,4.4,.5,2.2,'leaf2',nc=1); b.ball(-1.3,4.5,-.4,2.3,'leaf2',nc=1)
        P(-52.6,-8,'R',sculpture); P(-52.6,-24,'R',sculpture)
        for x in(-46,46): b.downlight(x,-22,27,30,1)
        P(-36,3.6,'F',sofa,7,'char','mustard'); P(36,3.6,'F',sofa,7,'char','mustard')
        # mail, office
        for x,f in((-54.6,'R'),):
            with b.group('Mailboxes'), b.at(x,0,14,f):
                b.box(-8,8,2,8.4,-1.2,0,'bronze')
                for i in range(10):
                    for j in range(4): b.box(-7.7+i*1.55,-6.3+i*1.55,2.3+j*1.5,3.6+j*1.5,-1.28,-1.2,'brass','Mailbox',nc=1,**(dict(use='mail') if (i,j) in((2,2),(7,2)) else {}))
        P(-37,14,'L',lambda k:[k.box(-6,6,y,y+.25,-2.4,0,'steel','Shelf') for y in(.5,3,5.5)]+[k.box(x,x+1.8,y,y+1.4,-2.1,-.3,'sand','Parcel') for x,y in((-5,.75),(-2,.75),(2.4,.75),(-4,3.25),(0,3.25),(3,5.75),(-3,5.75))]) ; b.downlight(-46,14)
        P(-27,18,'F',lambda k:desk(k,6,'walnut')); P(-19,14,'L',books,8,8); b.downlight(-27,14)
        # restrooms
        for x0,x1 in((18,36),(36,55)):
            for i in range(3):
                x=x0+3+i*4.6
                with b.group('Stall'): P(x,24-E,'F',toilet); b.box(x+2.2,x+2.4,.6,8,18.5,23.7,'charwood','Partition'); b.box(x-2.2,x-1.6,.6,8,18.4,18.6,'charwood'); b.box(x+1.6,x+2.2,.6,8,18.4,18.6,'charwood')
            P(x0+E if x0==18 else 55-.4,11.5,'R' if x0==18 else 'L',vanity,9,3); b.downlight((x0+x1)/2,9); b.downlight((x0+x1)/2,18,b=.6); P(x1-1.7 if x0==18 else x0+1.7,6.4,'F',plant,4.5)
        with b.at(21.5,7.5,3.7): b.sign(0,0,0,4.4,1.1,'WOMEN',d=.12)
        with b.at(50.5,7.5,3.7): b.sign(0,0,0,3.4,1.1,'MEN',d=.12)
        with b.at(-39.4,7.5,3.7): b.sign(0,0,0,3.6,1.1,'MAIL',d=.12)
        # bikes, storage
        for i in range(8):
            with b.group('Bike'), b.at(-52+i*3.6,0,31): 
                for z in(-1.5,1.5): b.cyl(0,1.25,z,2.4,.15,'black','x',nc=1)
                b.box(-.08,.08,1.9,2.1,-1.3,1.2,('book1','book2','mustard')[i%3],nc=1); b.box(-.3,.3,2.6,2.8,.6,1.3,'black',nc=1); b.box(-.8,.8,2.9,3,-1.4,-1.25,'steel',nc=1)
        for i in range(9): b.box(20+i*3.8,23.4+i*3.8,0,8,31.6,34.7,'steel','Locker'); b.box(20.2+i*3.8,23.2+i*3.8,.2,7.8,31.5,31.6,'wall_dark','LockerDoor',nc=1)
        for x in(-36,0,36): b.downlight(x,28,b=.7)
        # tall glass front, double doors
        with b.group('Facade'), b.at(0,0,-35):
            for a,c in((-55,-41.5),(-41.5,-27.5),(-27.5,-13.5),(-13.5,-6),(6,13.5),(13.5,27.5),(27.5,41.5),(41.5,55)):
                b.box(a,c,.5,26.4,-.6,-.35,'glass_ext','Window'); b.box(a,c,0,.5,-.8,-.15,'bronze','Frame'); b.box(a,c,26.4,27,-.8,-.15,'bronze','Frame'); b.box(a,c,12.9,13.3,-.8,-.15,'bronze','Frame')
                for x in(a,(a+c)/2): x=max(x,-54.8); b.box(x-.15,x+.15,.5,26.4,-.85,-.1,'bronze','Mullion')
            b.box(-6,6,11,26.4,-.6,-.35,'glass_ext','Window'); b.box(-6,6,26.4,27,-.8,-.15,'bronze','Frame'); b.box(-6,6,10.4,11,-1.2,.2,'bronze','DoorHead')
            for s in(-1,1):
                b.box(s*5.7,s*6.1,0,26.4,-1,0,'bronze','DoorPost'); b.box(s*.02,s*5.7,.05,10.35,-.55,-.35,'glass','EntranceDoor',door='auto',slide=s*5.4,nc=0)
        for f in 'LR':
            with b.group('Facade_'+f), b.at(**side(f)):
                for a,c,k in((-35,-20,'g'),(-20,-4,'g'),(-4,4,'g'),(4,24,'g' if f=='L' else 'f'),(24,35,'s')):
                    q=sorted((a,c)) if f=='R' else sorted((-a,-c))
                    if k=='s': b.box(q[0],q[1],0,13,-1,0,'stone','OuterWall')
                    else:
                        b.box(q[0]+.3,q[1],.5,12.6,-.6,-.35,'frost' if k=='f' else 'glass_ext','Window'); b.box(q[0],q[1],0,.5,-.8,-.15,'bronze','Frame'); b.box(q[0],q[1],12.6,13,-.8,-.15,'bronze','Frame'); b.box(q[0],q[0]+.3,.5,12.6,-.85,-.1,'bronze','Mullion')
        b.box(-55,-3,0,13,35,36,'stone','OuterWall'); b.box(3,55,0,13,35,36,'stone','OuterWall'); b.box(-3,3,9,13,35,36,'stone','OuterWall'); b.door('x',35.5,0,6,9,'door',st='steel')
def level2():
    void=(-40,40,-35.5,-9)
    with b.group('Level_02_Amenities'), b.at(0,H,0):
        slab([STAIR,void]); core(2)
        b.room('Lift hall',-18,18,-4,4,'walnut_floor'); [b.downlight(x,0) for x in(-12,0,12)]; b.room('Gallery',-40,40,-9,-4,'walnut_floor'); b.room('Library',-55,-40,-35,4,'walnut_floor'); b.room('Kids club',40,55,-35,4,'carpet_cream'); b.room('West gallery',-40,-18,-4,4,'walnut_floor'); b.room('East gallery',18,40,-4,4,'walnut_floor')
        b.room('Gym',-55,-18,4,35,'rubber'); b.room('Residents lounge',18,55,4,35,'walnut_floor'); baths((-18,0,24,35,'Gym changing room'),(0,18,24,35,'Lounge restroom'))
        b.box(-40,40,-.1,3.4,-9.1,-8.9,'glass_rail','Rail'); b.box(-40,40,3.4,3.6,-9.2,-8.8,'brass','Handrail')
        for s in(-1,1): b.box(s*40-.1,s*40+.1,-.1,3.4,-35,-9.1,'glass_rail','Rail'); b.box(s*40-.2,s*40+.2,3.4,3.6,-35,-9.2,'brass','Handrail')
        b.wall('x',4,-55,-18,[(-30,6,9,'glass')],st='wall_warm'); b.wall('x',4,18,55,[(30,6,9)],st='wall_warm'); b.wall('z',0,24.3,35)
        b.wall('z',-18,24,35,[(29.5,4.4,8.5,'door',dict(st='walnut'))]); b.wall('z',18,24,35,[(29.5,4.4,8.5,'door',dict(st='walnut'))])
        with b.at(-36.5,7,3.7): b.sign(0,0,0,4,1.3,'GYM',d=.12)
        with b.at(37.5,7,3.7): b.sign(0,0,0,6,1.3,'LOUNGE',d=.12)
        # gym
        for i in range(5): P(-50+i*4.2,34.2,'F',treadmill)
        P(-18-E,12,'L',dumbbells,10); P(-26,12.6,'F',bench); P(-33,12.6,'F',bench); b.box(-52,-36,.6,9,4.3,4.42,'mirror','GymMirror',nc=1)
        for i in range(3): yoga(-50.7+i*4,12,('sage','blush','navy')[i])
        for x,z in((-45,12),(-28,12),(-45,27),(-28,27)): b.downlight(x,z)
        # changing room
        P(-13.6,34.7,'F',shower,4,4); P(-9,34.7,'F',shower,4,4); P(-4,34.7,'F',toilet); P(-6,24+E,'B',vanity,7,2); P(-14.6,24+E,'B',lambda k:[k.box(-2+i*1.4,-.7+i*1.4,0,7,-1.6,0,'walnut','Locker') for i in range(3)]); b.downlight(-9,29.5)
        P(14,34.7,'F',toilet); P(9.6,34.7,'F',toilet); b.box(11.6,11.8,.6,8,29.5,34.7,'charwood','Partition'); P(6,24+E,'B',vanity,7,2); b.downlight(9,29.5)
        # lounge
        P(43,34.4,'F',lsofa,12,9,'cream','cognac'); P(41.4,28,'F',coffee,5); P(42,28,'F',rug,18,14,'sand','cognac'); P(47,4+E,'B',juicebar,12,4); P(27,18,'L',pooltable); P(27,18,'L',pendant,2,3,5.4); P(24,34.4,'F',sofa,8,'navy','cream'); P(24,29,'F',coffee); P(33,33,'F',plant,6)
        for x,z in((27,10),(42,16),(27,28),(46,28)): b.downlight(x,z)
        # library and kids
        P(-54.6,-22,'R',books,20,11); P(-47,-33.6,'B',armchair,'leather'); P(-47,-12,'F',armchair,'leather'); P(-46,-23,'L',lambda k:dining(k,3,'leather','walnut')); P(-54.6,-3,'R',books,8,8); b.downlight(-47,-22); b.downlight(-47,-2)
        for i,(x,z,c) in enumerate(((45,-30,'clay'),(49.5,-27,'sage'),(46,-24.4,'mustard'),(50.4,-31.5,'navy'))): b.box(x-1,x+1,0,1.5,z-1,z+1,c,'SoftBlock')
        P(47.5,-14,'F',rug,12,12,'blush','sage'); P(54.4,-14,'L',books,10,5,'oakw'); b.box(44,51,0,3.6,-4.4,-1.4,'oakw','PlayHouse'); b.downlight(47,-24); b.downlight(47,-6)
        for x in(-30,30): P(x,-2,'F',plant,5); b.downlight(x,0)
        for f in 'LR': facade(f,[(-35,4,'glass'),(4,35,'glass')])
        facade('B',[(-55,-18,'glass'),(-18,18,'frost'),(18,55,'glass')])
        band(-56,56,-36,36,skip=('F',))

# ---------------------------------------------------------------- outside
def outside():
    with b.group('Street_front'):
        # colonnade and canopy
        for x in(-56,-42,-28,-14,14,28,42,56): b.cyl(x,13.4,-40.6,2.6,26.8,'stone',name='Column'); b.cyl(x,.4,-40.6,3.6,.8,'stone_dark',name='ColumnFoot')
        b.box(-59,59,26.8,28.2,-43.4,-37.65,'stone','Portico'); b.box(-58.6,58.6,26.6,26.8,-43,-42.7,'neon','PorticoGlow',nc=1)
        b.box(-9,9,12,12.8,-50,-37.7,'bronze','Canopy'); b.box(-8.6,8.6,11.9,12,-49.6,-38,'neon_white','CanopyLight',nc=1,light=[26,1]); 
        for x in(-8,8): b.box(x-.3,x+.3,0,12,-49.5,-48.9,'bronze','CanopyPost')
        with b.at(0,14.4,-50.02): b.sign(0,0,.5,17,2.6,'DREAM TOWER',color='#ffe3b5',d=.4)
def fins():
    with b.group('BronzeFins'):
        for x,top in((-55.5,126),(-41,126),(-28,96),(0,96),(28,96),(41,126),(55.5,140)): b.box(x-.25,x+.25,28.4,top,-38.3,-37.65,'bronze','Fin')
        for x in(-55.5,-36,-15,0,15,36,55.5): b.box(x-.25,x+.25,14.2,126 if x<-22 else 140,37.65,38.3,'bronze','Fin')
        for s in(-1,1):
            for z,top in((-35.5,126),(-23.5,126),(-12,126),(35.5,126)): b.box(s*57.65,s*58.3,14.2 if z>30 else 28.4,top if s<0 else 140,z-.25,z+.25,'bronze','Fin')
def site():
    with b.group('Site'):
        b.box(-108,108,-1.1,-.1,36,76,'grass','Garden'); b.box(-108,-56,-1.1,-.1,-36,36,'grass','Garden'); b.box(56,108,-1.1,-.1,-36,36,'grass','Garden')
        [b.box(q[0],q[1],-1.1,-.1,q[2],q[3],'paving','Plaza') for q in b.cut([-108,108,-74,-36],[(22.5,45.5,-74,-69),(-45.5,-22.5,-74,-69)])]; [b.box(s*22.5,s*45.5,-1.1,-.6,-74,-69,'asphalt','CarPark') for s in(-1,1)]; b.box(-56,56,-1.1,-.12,-36,36,'concrete','Foundation')
        b.box(-4,4,-.1,-.04,-74,-36,'marble_dark','EntrancePath',nc=1)
        for s in(-1,1):
            for x in(22,44,70,92): P(s*x,-62,'F',tree,15,1.0)
            P(s*33,-54,'F',planter,16,3); P(s*24,-54,'F',lambda k:(k.box(-3,3,1.2,1.5,-1,1,'oakw','Bench'),k.box(-2.6,-2.2,0,1.2,-.8,.8,'stone_dark'),k.box(2.2,2.6,0,1.2,-.8,.8,'stone_dark')))
            for x in(12,56,80): b.cyl(s*x,5,-71,.35,10,'black',name='LampPost',nc=1); b.ball(s*x,10.4,-71,1.6,'neon_white',name='StreetLight',nc=1,light=[26,.9],tag='DreamNight')
            for z in(-20,0,20): P(s*84,z,'F',tree,17,1.2)
            P(s*70,52,'F',tree,18,1.3); P(s*40,58,'F',tree,15,1.1)
        for n,x in (('W',-30),('E',30)):
            with b.group('Fountain'+n), b.at(x,0,-64): 
                b.box(-8,8,0,1.4,-3,-2.5,'marble_dark'); b.box(-8,8,0,1.4,2.5,3,'marble_dark'); b.box(-8,-7.5,0,1.4,-2.5,2.5,'marble_dark'); b.box(7.5,8,0,1.4,-2.5,2.5,'marble_dark'); b.box(-7.5,7.5,0,1.1,-2.5,2.5,'water',nc=1)
                for i in range(5): b.cyl(-5+2.5*i,2.2,0,.25,2.6,'water_clear',nc=1); b.ball(-5+2.5*i,3.6,0,.7,'water_clear',nc=1)
def build():
    level1(); level2()
    b.lite=.42; b.cornice=False
    for l in range(3,8): typical(l)
    b.lite=0; b.cornice=True
    level8(); level9(); level10(); outside(); fins()
    site(); b.box(-6,6,-.1,.15,-70,-66,'marble','SpawnPad',spawn=1,face=1)
def tower(k):
    global b
    b=k; b.start=(0,-60); b.bank='Tower'; build()
if __name__=='__main__':
    build(); b.finish(); b.dump('out/tower.json'); print(b.warn)
    from collections import Counter
    c=Counter(p['path'].split('/')[0] for p in b.parts); print(len(b.parts),dict(c)); print('rooms',len(b.rooms),'doors',b.ndoor,'lights',sum('light' in p for p in b.parts),'seats',sum('seat' in p for p in b.parts))
