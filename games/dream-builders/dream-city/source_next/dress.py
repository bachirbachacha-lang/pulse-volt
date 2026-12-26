"""Dress the rooms: pictures, posters, shelves, hooks, sockets, exit signs, smoke detectors and vents on free pieces of wall and ceiling.
Runs by itself for every building after everything else stands (run.py). It only uses wall that is really free, so nothing hangs in front of a window, a door or a cupboard."""
import math, random, zlib
from kit import *
from furniture import art, tint, turn3
N=dict(nc=1); NQ=dict(nc=1,noq=1)
WALLS=('Wall','OuterWall','PartyWall')
class Space:
    """finds quickly what stands in a box"""
    def __init__(s,parts): s.G={}; s.B=[]; s.P=[]; [s.add(p) for p in parts]
    def cells(s,lo,hi): return [(i,j,k) for i in range(int(lo[0]//5),int(hi[0]//5)+1) for j in range(int(lo[1]//5),int(hi[1]//5)+1) for k in range(int(lo[2]//5),int(hi[2]//5)+1)]
    def add(s,p):
        e=[sum(abs(p['R'][i][j])*p['s'][j]/2 for j in range(3)) for i in range(3)]; lo=[p['c'][i]-e[i] for i in range(3)]; hi=[p['c'][i]+e[i] for i in range(3)]
        n=len(s.P); s.P.append(p); s.B.append((lo,hi))
        if p.get('tr')==1: return
        for c in s.cells(lo,hi): s.G.setdefault(c,[]).append(n)
    def hits(s,lo,hi):
        out=set()
        for c in s.cells(lo,hi):
            for n in s.G.get(c,()):
                if n not in out and all(s.B[n][0][i]<hi[i]-1e-3 and s.B[n][1][i]>lo[i]+1e-3 for i in range(3)): out.add(n)
        return out
# ---- the things. Origin: on the wall, floor height, looking along -Z. w = how wide
def frame(b,x,y,w,h,st='black',paper='white',d=.1):
    b.box(x-w/2,x+w/2,y-h/2,y+h/2,-d,0,st,'Frame',**N); b.box(x-w/2+.12,x+w/2-.12,y-h/2+.12,y+h/2-.12,-d-.02,-d+.02,paper,'Paper',**NQ)
def disc(b,x,y,z,d,st,hx=None): b.cyl(x,y,z,d,.02,st,'z','Paint',**NQ,**(dict(hx=hx) if hx else {}))
def bar(b,x0,x1,y0,y1,z,st,hx=None): b.box(x0,x1,y0,y1,z-.01,z+.01,st,'Paint',**NQ,**(dict(hx=hx) if hx else {}))
def tri(b,p,q,r,z,st,hx=None): b.tri((*p,z),(*q,z),(*r,z),st,.02,'Paint',noq=1,**(dict(hx=hx) if hx else {}))
def drawings(b,r,w=6.4):
    """drawings of children on a string"""
    with b.group('Drawings'):
        b.box(-w/2,w/2,8.02,8.06,-.06,-.02,'oakw','DrawingLine',**NQ); n=int(w/1.55)
        for i in range(n):
            x=-w/2+.8+i*(w-1.6)/max(1,n-1); y=7.15+r.uniform(-.05,.05); a=r.uniform(-4,4); k=r.randrange(4); z=-.08
            with b.at(x,y,0): b.add([0,0,-.05],[1.3,1.6,.02],('whiteboard','petal_yellow','petal_pink','petal_blue')[i%4],R=turn3(0,0,a),name='Drawing',**N); b.box(-.05,.05,.72,.98,-.1,-.02,('red','blue','green')[i%3],'Peg',**NQ)
            c=('red','blue','green','purple','orange')[(i*2+k)%5]
            if k==0: bar(b,x-.32,x+.32,y-.4,y+.05,z,c); tri(b,(x-.42,y+.05),(x+.42,y+.05),(x,y+.45),z,'brown' if 'brown' in STY else 'cognac')
            elif k==1: disc(b,x,y+.1,z,.66,'yellow'); bar(b,x-.5,x+.5,y-.6,y-.42,z,'green')
            elif k==2: bar(b,x-.04,x+.04,y-.55,y+.0,z,'green'); disc(b,x,y+.18,z,.56,c); disc(b,x,y+.18,z-.02,.2,'yellow')
            else: disc(b,x,y+.22,z,.36,'cream'); bar(b,x-.2,x+.2,y-.42,y+.06,z,c); [bar(b,x+u-.05,x+u+.05,y-.66,y-.42,z,'navyp') for u in(-.12,.12)]
def poster(b,r,k,w=3.2,h=4.2,y=6.6,fr='black'):
    """a poster with an own drawing. k: which one"""
    t,s,c,bg=POST[k]; z=-.13; H=h/2-.12; W=w/2-.12
    with b.group('Poster'):
        frame(b,0,y,w,h,fr,bg); b.sign(0,y+H-.42,-.125,w-.4,.62,t,st=bg,color=c,d=.02); 
        if s: b.sign(0,y-H+.32,-.125,w-.4,.42,s,st=bg,color=c,d=.02)
        m=y-.02
        if k=='sun': disc(b,0,m,z,1.3,'yellow'); [b.add([.95*math.cos(a),m+.95*math.sin(a),z],[.36,.1,.02],'orange',R=turn3(0,0,math.degrees(a)),name='Paint',**NQ) for a in [i*math.pi/4 for i in range(8)]]
        elif k=='planets': disc(b,-W-.0+.55,m,z,1.1,'orange'); [disc(b,-.35+.5*i,m+(.3,-.35,.2,-.2)[i],z,(.24,.34,.52,.3)[i],('grey','blue','mustard','aqua')[i]) for i in range(4)]; bar(b,.25,1.05,m+.17,m+.23,z-.02,'sand')
        elif k=='abc': [(bar(b,-1.05+.72*i,-.42+.72*i,m-.35,m+.35,z,('red','blue','green')[i]),b.sign(-.735+.72*i,m,z-.015,.6,.6,'ABC'[i],st=('red','blue','green')[i],color='#ffffff',d=.01)) for i in range(3)]
        elif k=='count': [disc(b,-.85+.42*j,m+.55-.5*i,z,.3,('red','blue','green')[i]) for i in range(3) for j in range(i+2)]
        elif k=='book': tri(b,(-1.1,m-.5),(0,m-.7),(-1.1,m+.4),z,'blue'); bar(b,-1.05,-.03,m-.45,m+.45,z-.01,'whiteboard'); bar(b,.03,1.05,m-.45,m+.45,z-.01,'whiteboard'); bar(b,-1.15,1.15,m-.6,m-.45,z,'blue'); [bar(b,q*.54-.38,q*.54+.38,m+.2-.22*j,m+.26-.22*j,z-.025,'grey') for q in(-1,1) for j in range(3)]
        elif k=='heart': disc(b,-.33,m+.2,z,.78,'red'); disc(b,.33,m+.2,z,.78,'red'); tri(b,(-.68,m+.04),(.68,m+.04),(0,m-.75),z,'red')
        elif k=='hands': disc(b,0,m-.1,z,.9,'aqua'); tri(b,(-.4,m+.1),(.4,m+.1),(0,m+.85),z,'aqua'); [disc(b,q*.85,m+.1*q,z,.34,'whiteboard') for q in(-1,1)]
        elif k=='tooth': disc(b,-.28,m+.2,z,.76,'whiteboard'); disc(b,.28,m+.2,z,.76,'whiteboard'); bar(b,-.6,.6,m-.2,m+.2,z,'whiteboard'); [tri(b,(q*.6,m-.18),(q*.08,m-.18),(q*.42,m-.75),z,'whiteboard') for q in(-1,1)]; [disc(b,q*.24,m+.18,z-.02,.13,'dark') for q in(-1,1)]
        elif k=='water': bar(b,-.4,.4,m-.65,m+.45,z,'aqua'); bar(b,-.46,-.4,m-.7,m+.7,z-.01,'grey'); bar(b,.4,.46,m-.7,m+.7,z-.01,'grey'); bar(b,.1,.17,m-.3,m+.95,z-.02,'coral')
        elif k=='plan': [bar(b,-1.05,-1.05+(1.2,1.9,.8,1.5)[i],m+.55-.36*i,m+.75-.36*i,z,('teal','coral','mustard','navyp')[i]) for i in range(4)]
        elif k=='chart': [bar(b,-.95+.42*i,-.65+.42*i,m-.7,m-.7+(.5,.8,.7,1.2,1.5)[i],z,('teal','teal','teal','teal','coral')[i]) for i in range(5)]; bar(b,-1.1,1.15,m-.76,m-.7,z,'dark')
        elif k=='bug': b.oval(0,m,z,1.0,.8,.03,'green','Paint'); disc(b,.5,m+.1,z-.01,.42,'dark'); [b.add([-.3+.3*i,m+q*.5,z],[.05,.4,.02],'dark',R=turn3(0,0,q*(20-20*i)),name='Paint',**NQ) for i in range(3) for q in(-1,1)]
        elif k=='rocket': bar(b,-.26,.26,m-.5,m+.35,z,'whiteboard'); tri(b,(-.26,m+.35),(.26,m+.35),(0,m+.85),z,'red'); [tri(b,(q*.26,m-.5),(q*.58,m-.5),(q*.26,m-.05),z,'red') for q in(-1,1)]; disc(b,0,m+.1,z-.02,.24,'blue'); tri(b,(-.16,m-.5),(.16,m-.5),(0,m-.95),z,'orange')
        elif k=='cloud': [disc(b,-.45+.45*i,m+(0,.18,0)[i],z,(.7,.9,.7)[i],'whiteboard') for i in range(3)]; bar(b,-.6,.6,m-.33,m-.02,z,'whiteboard'); [bar(b,-.4+.4*i,-.33+.4*i,m-.85,m-.5,z,'yellow') for i in range(3)]
        elif k=='robot': bar(b,-.5,.5,m-.45,m+.35,z,'grey'); [disc(b,q*.22,m+.05,z-.02,.24,'neon_blue') for q in(-1,1)]; bar(b,-.24,.24,m-.28,m-.2,z-.02,'dark'); bar(b,-.03,.03,m+.35,m+.65,z,'dark'); disc(b,0,m+.7,z,.18,'red'); bar(b,-1.05,1.05,m-.85,m-.6,z,'green')
        elif k=='train': bar(b,-.9,.6,m-.35,m+.2,z,'blue'); bar(b,-.9,-.35,m+.2,m+.55,z,'blue'); [disc(b,-.65+.45*i,m-.42,z-.01,.34,'dark') for i in range(3)]; disc(b,.8,m+.62,z,.62,'petal_yellow'); tri(b,(.6,m-.35),(1.0,m-.35),(.6,m+.2),z,'blue')
        elif k=='island': bar(b,-W+.05,W-.05,m-.8,m-.35,z,'aqua'); b.oval(0,m-.38,z-.01,1.6,.5,.03,'sand','Paint'); bar(b,-.04,.04,m-.3,m+.45,z-.02,'cognac'); [b.oval(q*.28,m+.42,z-.03,.62,.2,.02,'green','Paint',R=turn3(0,0,-q*24)) for q in(-1,1)]; disc(b,-.8,m+.5,z,.4,'yellow')
        elif k=='moon': disc(b,0,m,z,1.4,'whiteboard'); [disc(b,u,m+v,z-.02,d,'grey') for u,v,d in((-.3,.25,.3),(.28,-.1,.4),(-.2,-.38,.2))]; [disc(b,u,m+v,z,.08,'yellow') for u,v in((-.95,.6),(1,.5),(.9,-.6),(-1,-.5))]
        elif k=='city': [bar(b,-1.05+.36*i,-.75+.36*i,m-.7,m-.7+(.8,1.3,.6,1.5,1.0,.7)[i],z,('navyp','teal','coral','navyp','mustard','teal')[i]) for i in range(6)]
        elif k=='cup': bar(b,-.45,.35,m-.4,m+.3,z,'whiteboard'); disc(b,.45,m-.02,z,.42,'whiteboard'); disc(b,.45,m-.02,z-.01,.22,'cognac'); bar(b,-.45,.35,m+.2,m+.3,z-.01,'cognac'); [bar(b,-.28+.25*i,-.22+.25*i,m+.45,m+.8,z,'grey') for i in range(3)]
        elif k=='star': [tri(b,(-.62,m-.3+.5*(q<0)),(.62,m-.3+.5*(q<0)),(0,m+.75*q+(.0 if q>0 else .1)),z-.005*(q<0),'yellow') for q in(1,-1)]
        elif k=='boots': [(bar(b,x,x+.42,m-.4,m+.6,z,'yellow'),bar(b,x,x+.75,m-.6,m-.3,z,'yellow'),bar(b,x,x+.75,m-.7,m-.58,z-.01,'dark')) for x in(-.95,.1)]
        elif k=='cat': disc(b,0,m-.05,z,1.1,'orange'); [tri(b,(q*.5,m+.2),(q*.12,m+.42),(q*.44,m+.78),z,'orange') for q in(-1,1)]; [disc(b,q*.22,m+.08,z-.02,.16,'dark') for q in(-1,1)]; disc(b,0,m-.14,z-.02,.12,'pink')
        elif k=='bread': b.oval(0,m,z,1.7,.8,.03,'cognac','Paint'); [b.add([-.4+.4*i,m+.05,z-.03],[.08,.5,.02],'sand',R=turn3(0,0,-25),name='Paint',**NQ) for i in range(3)]
        elif k=='flower': bar(b,-.04,.04,m-.8,m-.1,z,'green'); [disc(b,.36*math.cos(i*1.257),m+.2+.36*math.sin(i*1.257),z,.46,'petal_pink') for i in range(5)]; disc(b,0,m+.2,z-.02,.36,'yellow')
        elif k=='ball': disc(b,0,m,z,1.2,'whiteboard'); disc(b,0,m,z-.01,.4,'dark'); [disc(b,.48*math.cos(i*1.257),m+.48*math.sin(i*1.257),z-.01,.2,'dark') for i in range(5)]
POST={'sun':('HELLO SUN','Every day is a new page','#8a4b12','petal_yellow'),'planets':('OUR PLANETS','The Sun is a star','#ffffff','navyp'),'abc':('ABC','One letter at a time','#2c3e5c','whiteboard'),'count':('2  3  4','Can you count them?','#2c3e5c','whiteboard'),
 'book':('READ MORE','A book is a door','#2c3e5c','petal_yellow'),'heart':('BE KIND','It costs nothing','#a33040','petal_pink'),'hands':('WASH YOUR HANDS','20 seconds, please','#1f6f78','whiteboard'),'tooth':('BRUSH TWICE A DAY','Your teeth say thanks','#ffffff','teal'),'water':('DRINK WATER','Six glasses a day','#1f6f78','whiteboard'),
 'plan':('TEAM PLAN','This week','#2c3e5c','whiteboard'),'chart':('LOOK, IT GROWS','Smiles per day','#2c3e5c','whiteboard'),'bug':('BUG OF THE WEEK','Found it. Fixed it.','#2c3e5c','petal_yellow'),'rocket':('THINK BIG','Then build it','#ffffff','navyp'),
 'cloud':('THE LAST CLOUD','A film with weather','#ffffff','blue'),'robot':('ROBOT PICNIC','Bring your own oil','#2c3e5c','petal_yellow'),'train':('MOON TRAIN','Last stop: the stars','#ffffff','purple'),'island':('TREASURE ISLAND','Fly there today','#1f6f78','petal_yellow'),'moon':('THE MOON','Window seats only','#ffffff','navyp'),
 'city':('DREAM CITY','Our home','#2c3e5c','petal_blue'),'cup':('TAKE A BREAK','Tea fixes most things','#5a3420','petal_yellow'),'star':('YOU ARE A STAR','Really','#8a4b12','petal_yellow'),'boots':('CHECK YOUR BOOTS','Then slide','#8c2f26','whiteboard'),'cat':('LOST A CAT?','Ask at the desk','#2c3e5c','whiteboard'),
 'bread':('FRESH TODAY','Still warm','#5a3420','petal_yellow'),'flower':('SAY IT WITH FLOWERS','','#a33040','whiteboard'),'ball':('PLAY FAIR','Win or lose','#ffffff','green')}
def pictures(b,r,w=5.6):
    """three small pictures in a group"""
    C=(('navy','cognac','cream'),('teal','mustard','cream'),('clay','sage','linen'),('petal_blue','navyp','whiteboard'))[r.randrange(4)]; f=r.choice(('black','oakw','brass'))
    with b.group('Pictures'):
        for i,(x,y,q,h) in enumerate(((-1.75,6.9,1.7,2.2),(0,6.5,1.5,1.9),(1.7,6.95,1.6,2.1))):
            frame(b,x,y,q,h,f); bar(b,x-q/2+.3,x+q/2-.3,y-h/2+.3,y+h/2-.3,-.13,C[2]); k=(i+r.randrange(3))%3
            if k==0: disc(b,x,y+.15,-.145,q*.5,C[1]); bar(b,x-q/2+.3,x+q/2-.3,y-h/2+.3,y-h*.16,-.15,C[0])
            elif k==1: tri(b,(x-q/2+.3,y-h/2+.3),(x+q/2-.3,y-h/2+.3),(x+.05,y+h*.22),-.145,C[0]); disc(b,x+q*.16,y+h*.25,-.145,.26,C[1])
            else: [bar(b,x-q/2+.34+j*(q-.68)/3,x-q/2+.28+(j+1)*(q-.68)/3,y-h/2+.3,y-h/2+.3+(h-.6)*(.5,.85,.65)[j],-.145,C[j%2]) for j in range(3)]
def shelf(b,r,w=4.4,kind='home'):
    """a wall shelf with things on it"""
    with b.group('WallShelf'):
        wood=r.choice(('oakw','walnut')) if kind!='work' else 'steel'; b.box(-w/2,w/2,6.3,6.44,-.95,0,wood,'ShelfBoard',**N); [b.box(x-.05,x+.05,5.85,6.3,-.7,0,'black','ShelfBracket',**NQ) for x in(-w/2+.4,w/2-.4)]; x=-w/2+.3
        B=('book1','book2','book3','teal','mustard','navyp','coral')
        if kind=='work':
            for i in range(int((w-.4)/1.15)): b.box(-w/2+.25+1.15*i,-w/2+1.25+1.15*i,6.44,7.15+.12*(i%2),-.85,-.1,('card','blue','card','red')[i%4],'ShelfBox',**N); b.box(-w/2+.5+1.15*i,-w/2+1.0+1.15*i,6.65,6.85,-.87,-.85,'whiteboard','Label',**NQ)
            return
        for i in range(r.randrange(4,7)): t=r.uniform(.14,.24); h=r.uniform(.85,1.2); b.box(x,x+t,6.44,6.44+h,-.78,-.12,B[(i+r.randrange(7))%7],'Book',**NQ); x+=t+.015
        b.add([x+.2,6.44+.48,-.45],[.17,1.0,.62],B[r.randrange(7)],R=turn3(0,0,16),name='Book',**NQ); u=w/2-.65
        if r.random()<.6: b.cyl(u,6.66,-.48,.52,.44,'white',name='Pot',**NQ); [b.oval(u+.2*math.cos(a),7.05+.06*(i%2),-.48+.2*math.sin(a),.36,.7,.36,'leaf' if i%2 else 'leaf2','Leaf',R=turn3(14*math.sin(a),0,-14*math.cos(a))) for i,a in enumerate((.3,1.8,3.4,4.9))]
        else: b.cyl(u,6.8,-.48,.42,.72,'clay' if r.random()<.5 else 'teal',name='Vase',**NQ); b.cyl(u,7.22,-.48,.2,.24,'clay',name='Vase',**NQ)
        b.box(u-1.15,u-.6,6.44,7.1,-.42,-.34,'brass','Frame',**NQ); b.box(u-1.09,u-.66,6.5,7.04,-.44,-.42,'petal_blue','Photo',**NQ)
def roundmirror(b,r,w=2.6):
    with b.group('WallMirror'): b.cyl(0,6.6,-.05,w,.1,r.choice(('brass','black','oakw')),'z','Frame',**N); b.cyl(0,6.6,-.1,w-.24,.03,'mirror','z','Mirror',nc=1)
def sconce(b,r,w=1.2):
    with b.group('WallLamp'): b.box(-.16,.16,6.3,7.1,-.08,0,'brass','LampPlate',**N); b.box(-.05,.05,6.55,6.65,-.42,0,'brass','LampArm',**NQ); b.cyl(0,6.95,-.44,.5,.7,'linen',name='LampShade',**N); b.cyl(0,7.31,-.44,.36,.03,'neon',name='LampGlow',**NQ)
def coats(b,r,w=4,kid=False):
    """hooks with coats and bags"""
    y=4.6 if kid else 6.2; C=['navyp','coral','teal','mustard','grey','red']; r.shuffle(C)
    with b.group('CoatHooks'):
        b.box(-w/2,w/2,y-.16,y+.16,-.1,0,'oakw','HookBoard',**N); n=int(w/.8)
        for i in range(n):
            x=-w/2+.4+i*(w-.8)/max(1,n-1); b.rod((x,y,-.1),(x,y-.04,-.34),.07,'steel','Hook',**NQ); b.ball(x,y,-.36,.12,'steel',name='Hook',**NQ); k=r.random()
            if k<.36: c=C[i%6]; b.oval(x,y-1.05,-.3,.72,2.0,.42,c,'Coat',**{}); b.oval(x,y-.2,-.32,.4,.4,.34,c,'Coat',**{})
            elif k<.62: c=C[(i+2)%6]; b.box(x-.34,x+.34,y-1.35,y-.5,-.5,-.1,c,'SchoolBag' if kid else 'Bag2',**N); b.box(x-.25,x+.25,y-1.25,y-.9,-.56,-.5,c,'BagPocket',**NQ,hx=tint(STY[c]['hex'],.85)); [b.rod((x+q*.18,y-.5,-.25),(x,y-.02,-.3),.05,'dark','BagStrap',**NQ) for q in(-1,1)]
def plan(b,r,w=4.6):
    """whiteboard with a plan and sticky notes"""
    with b.group('PlanBoard'):
        frame(b,0,6.4,w,3,'steel','whiteboard',.08); b.box(-w/2+.3,w/2-.3,4.78,4.86,-.28,0,'steel','PenTray',**N); [b.box(-.5+.32*i,-.26+.32*i,4.86,4.92,-.2,-.14,('red','blue','green')[i],'Pen',**NQ) for i in range(3)]
        b.sign(-w/4,7.5,-.1,w*.42,.44,r.choice(('IDEAS','TO DO','NEXT WEEK','OUR PLAN')),st='whiteboard',color='#2f62a8',d=.01); [bar(b,-w/2+.35,-w/2+.35+(1.5,1.1,1.7,1.3)[i],6.95-.34*i,7.0-.34*i,-.105,('navyp','navyp','red','navyp')[i]) for i in range(4)]
        for i in range(6): b.add([.35+.62*(i%3),7.2-.75*(i//3),-.11],[.5,.5,.02],('petal_yellow','petal_pink','petal_blue','mint','petal_yellow','petal_pink')[(i+r.randrange(3))%6],R=turn3(0,0,r.uniform(-6,6)),name='StickyNote',**NQ)
def calendar(b,r,w=1.8):
    with b.group('Calendar'): b.box(-.8,.8,5.4,7.4,-.05,0,'whiteboard','Paper',**N); b.sign(0,7.1,-.05,1.6,.6,'DREAM DAYS',st='coral',color='#ffffff',d=.02); [bar(b,-.62+.32*i,-.4+.32*i,5.62+.34*j,5.84+.34*j,-.06,'petal_yellow' if (i,j)==(2,1) else 'grey',None if (i,j)==(2,1) else '#d9dcde') for i in range(5) for j in range(3)]; disc(b,0,7.46,-.03,.1,'dark')
def wallplant(b,r,w=1.8):
    with b.group('WallPlant'): b.box(-.7,.7,5.7,6.3,-.75,0,'white','Pot',**N); [b.oval(-.55+.28*i,6.55+.14*(i%2),-.4,.5,.9,.6,'leaf' if i%2 else 'leaf2','Leaf',R=turn3(-12,0,10*(2-i))) for i in range(5)]; [b.oval(-.45+.45*i,5.75-.2*(i%2),-.78,.22,1.0+.3*(i%2),.16,'leaf2','Leaf') for i in range(3)]
def tools(b,r,w=5):
    """a board with tools, every tool on its own nail"""
    with b.group('ToolBoard'):
        b.box(-w/2,w/2,4.6,8,-.1,0,'cork','ToolPanel',**N); z=-.16
        b.box(-w/2+.5,-w/2+.66,5.2,6.8,z-.06,z,'oakw','ToolHandle',**NQ); b.box(-w/2+.2,-w/2+.96,6.8,7.15,z-.1,z+.04,'steel','HammerHead',**NQ)
        for i in range(4): h=(1.9,1.6,1.35,1.1)[i]; x=-w/2+1.5+.38*i; b.box(x-.07,x+.07,7.4-h,7.4,z-.03,z,'steel','Spanner',**NQ); [b.cyl(x,y,z-.02,.3,.05,'steel','z','Spanner',**NQ) for y in(7.4,7.4-h)]
        for i in range(3): x=w/2-1.5+.42*i; b.cyl(x,7.1,z-.04,.2,.7,('red','blue','mustard')[i],name='ScrewdriverGrip',**NQ); b.cyl(x,6.4,z-.04,.07,.8,'steel',name='ScrewdriverBar',**NQ)
        b.cyl(w/2-1.0,5.35,z-.03,.9,.12,'orange','z','TapeRoll',**NQ); b.cyl(w/2-1.0,5.35,z-.06,.4,.12,'cork','z','TapeRoll',**NQ); b.box(-.9,.3,4.9,5.3,z-.12,z,'red','LevelTool',**NQ); b.box(-.45,-.15,5.0,5.2,z-.13,z-.11,'neon_green','LevelGlass',**NQ)
def extinguisher(b,r,w=1.4):
    with b.group('Extinguisher'): b.box(-.3,.3,1.6,3.0,-.1,0,'steel','Holder',**N); b.cyl(0,2.15,-.4,.56,1.6,'red',name='Bottle',**N); b.ball(0,2.95,-.4,.54,'red',name='Bottle',**NQ); b.box(-.1,.1,3.1,3.4,-.55,-.2,'dark','BottleHandle',**NQ); b.rod((.08,3.2,-.42),(.34,2.2,-.5),.09,'dark','BottleHose',**NQ); b.box(-.2,.2,1.9,2.5,-.69,-.66,'whiteboard','BottleLabel',**NQ); b.sign(0,4.4,-.0,.9,.9,'FIRE',st='red',color='#ffffff',d=.05)
def alarm(b,r,w=1.0):
    with b.group('FireButton'): b.box(-.28,.28,4.3,4.86,-.14,0,'red','AlarmBox',**N); b.box(-.17,.17,4.41,4.75,-.16,-.14,'whiteboard','AlarmGlass',**NQ); b.cyl(0,4.58,-.17,.16,.03,'dark','z','AlarmDot',**NQ); b.cyl(0,7.6,-.12,.6,.24,'red','z','AlarmBell',**N); b.cyl(0,7.6,-.27,.2,.06,'steel','z','AlarmBell',**NQ)
def dryer(b,r,w=1.8):
    with b.group('HandDryer'): b.box(-.6,.6,3.9,5.1,-.62,0,'whiteboard','Dryer',**N); b.cyl(0,5.1,-.31,.62,1.2,'whiteboard','x','Dryer',**NQ); b.box(-.4,.4,3.84,3.92,-.5,-.15,'dark','DryerMouth',**NQ); b.cyl(0,4.75,-.63,.2,.03,'neon_blue','z','DryerLight',**NQ)
def towels(b,r,w=2.4):
    with b.group('TowelRail'): c=r.choice(('linen','teal','petal_blue','blush')); b.rod((-1,5.1,-.3),(1,5.1,-.3),.1,'steel','TowelBar',**N); [b.rod((x,5.1,-.3),(x,5.1,0),.09,'steel','TowelArm',**NQ) for x in(-.95,.95)]; b.box(-.6,.6,3.6,5.16,-.4,-.35,c,'Towel',**N); b.box(-.6,.6,4.1,5.16,-.25,-.2,c,'Towel',**NQ); b.cyl(0,5.13,-.3,.2,1.2,c,'x','Towel',**NQ); b.box(-.61,.61,3.8,3.95,-.41,-.34,'whiteboard','TowelStripe',**NQ)
def bathshelf(b,r,w=2.4):
    with b.group('BathShelf'): b.box(-1,1,5.8,5.9,-.6,0,'glass_rail','ShelfBoard',**N); [b.box(x-.04,x+.04,5.7,5.8,-.5,0,'steel','ShelfBracket',**NQ) for x in(-.8,.8)]; [b.cyl(-.7+.42*i,5.9+h/2,-.3,.26,h,c,name='Bottle',**NQ) for i,(h,c) in enumerate(((.62,'teal'),(.45,'whiteboard'),(.7,'coral')))]; b.cyl(.72,6.0,-.3,.34,.2,'white',name='Cup',**NQ); [b.rod((.72,6.05,-.3),(.72+u,6.6,-.3+v),.05,c,'Toothbrush',**NQ) for u,v,c in((.1,.05,'red'),(-.08,.06,'blue'))]
def bunting(b,r,w=7):
    n=int(w/1.0); C=('red','yellow','aqua','green','petal_pink','purple')
    with b.group('Bunting'):
        P=[(-w/2+w*i/n,8.9-.55*math.sin(math.pi*i/n)) for i in range(n+1)]; [b.rod((x0,y0,-.06),(x1,y1,-.06),.04,'whiteboard','String',**NQ) for (x0,y0),(x1,y1) in zip(P,P[1:])]
        for i,((x0,y0),(x1,y1)) in enumerate(zip(P,P[1:])): m=(x0+x1)/2; b.tri((x0+.12,y0,-.07),(x1-.12,y1,-.07),(m,(y0+y1)/2-.85,-.07),C[i%6],.03,'Flag',noq=1)
def growth(b,r,w=1.8):
    """how tall are you?"""
    with b.group('HeightChart'): b.box(-.55,.55,1.4,8,-.06,0,'petal_yellow','ChartBoard',**N); [bar(b,-.55,-.55+(.5 if i%2 else .8),1.7+.6*i,1.76+.6*i,-.07,'navyp') for i in range(10)]; b.sign(0,7.72,-.06,1.05,.42,'SO TALL!',st='coral',color='#ffffff',d=.02); disc(b,.2,5.2,-.075,.5,'orange'); bar(b,.02,.38,2.4,5.0,-.07,'orange'); [disc(b,.2+.08*(-1)**i,2.8+.5*i,-.085,.14,'cognac') for i in range(5)]
def hosereel(b,r,w=2.8):
    with b.group('HoseReel'): b.box(-1.2,1.2,3.8,6.2,-.12,0,'red','ReelPlate',**N); b.cyl(0,5,-.42,2.1,.5,'red','z','Reel',**N); b.cyl(0,5,-.42,1.7,.56,'zinc_dark','z','ReelHose',**NQ); b.cyl(0,5,-.42,.8,.62,'red','z','ReelHub',**NQ); b.rod((.95,4.6,-.42),(1.05,3.4,-.42),.16,'zinc_dark','HoseEnd',**NQ); b.sign(0,6.7,0,1.8,.6,'HOSE',st='red',color='#ffffff',d=.05)
def gel(b,r,w=1.0):
    with b.group('HandGel'): b.box(-.22,.22,4.3,5.1,-.3,0,'whiteboard','GelBox',**N); b.box(-.14,.14,4.5,4.9,-.33,-.3,'aqua','GelWindow',**NQ); b.box(-.1,.1,4.2,4.3,-.26,-.1,'dark','GelTap',**NQ)
def ad(b,r,w=3.4,texts=('NEW IN',)):
    """a bright frame with a message"""
    c=r.choice(('coral','teal','navyp','purple','green')); t=r.choice(texts)
    with b.group('ShopPoster'): b.box(-w/2,w/2,5,8.2,-.14,0,'steel','Frame',**N); b.box(-w/2+.14,w/2-.14,5.14,8.06,-.18,-.14,c,'PosterFace',**NQ); b.sign(0,7.2,-.18,w-.6,1.0,t,st=c,color='#ffffff',d=.02); disc(b,0,5.95,-.19,1.1,'petal_yellow'); b.sign(0,5.95,-.2,.9,.5,r.choice(('WOW','YES','NEW')),st='petal_yellow',color='#2c3e5c',d=.01)
def bigbanner(b,r,w=5,texts=('GO SUNRISE!',)):
    with b.group('Banner'): c=r.choice(('teal','coral','navyp')); b.rod((-w/2-.2,10.6,-.2),(w/2+.2,10.6,-.2),.16,'oakw','BannerPole',**N); b.box(-w/2,w/2,6,10.6,-.24,-.16,c,'BannerCloth',**N); b.sign(0,9.2,-.24,w-.6,1.3,r.choice(texts),st=c,color='#ffffff',d=.02); disc(b,0,7.5,-.26,1.7,'petal_yellow'); disc(b,0,7.5,-.28,1.1,c)
def umbrellas(b,r):
    """a stand with umbrellas that you can take along; origin on the wall, floor height"""
    with b.group('UmbrellaStand'):
        b.box(-.78,.78,0,.12,-1.5,-.14,'black','StandFoot'); b.box(-.66,.66,.12,.16,-1.38,-.26,'steel','DripTray',**NQ)
        for s in(-1,1):
            for z in(-1.44,-.2): b.box(s*.72-.05,s*.72+.05,.12,2.1,z-.05,z+.05,'black','StandPost',**N)
            b.box(s*.72-.05,s*.72+.05,2.0,2.1,-1.4,-.24,'black','StandRail',**N); b.box(s*.72-.04,s*.72+.04,.95,1.03,-1.4,-.24,'black','StandRail',**NQ)
        for z in(-1.44,-.82,-.2): b.box(-.68,.68,2.0,2.1,z-.05,z+.05,'black','StandRail',**N)
        for z in(-1.44,-.2): b.box(-.68,.68,.95,1.03,z-.04,z+.04,'black','StandRail',**NQ)
        C=[('red','#c4503f'),('navyp','#26456e'),('teal','#2f6f62'),('mustard','#e0a63a'),('black','#26282c')]; k=r.randrange(5)
        for i,(x,z,ax,az) in enumerate(((-.36,-1.12,.07,.05),(.34,-1.1,-.05,.08),(-.32,-.5,.06,-.06),(.36,-.52,-.08,-.04))):
            c,hx=C[(k+i)%5]; p=(x,.18,z); q=(x+ax*2.6,2.75,z+az*2.6); at=lambda t:tuple(p[j]+(q[j]-p[j])*t for j in range(3))
            b.rod(at(.06),at(.42),.2,c,'Cloth',**NQ); b.rod(at(.38),at(.8),.3,c,'Cloth',hx=tint(hx,.93),**NQ); b.rod(at(.78),at(.86),.2,c,'Cloth',**NQ); b.rod(at(0),at(.08),.06,'steel','Tip',**NQ); b.rod(at(.84),at(1.12),.12,'walnut','Crook',**NQ)
            e=at(1.12); [b.ball(e[0]+.13*(1-math.cos(t*math.pi/4)),e[1]+.13*math.sin(t*math.pi/4),e[2],.13,'walnut',name='Crook',**NQ) for t in range(1,5)]
        b.box(-.8,.8,.1,2.9,-1.52,-.12,'white','UmbrellaBox',tr=1,nc=1,use='take',ua=dict(Item='Umbrella'))
def socket(b): b.box(-.3,.3,1.0,1.42,-.05,0,'white','Socket',**NQ); b.box(-.22,-.04,1.12,1.3,-.06,-.05,'grey','SocketHole',**NQ); b.box(.04,.22,1.12,1.3,-.06,-.05,'grey','SocketHole',**NQ)
# ---- which things hang in which room: (width, low, high, function)
def po(*ks,**k): return [(3.6,4.4,8.9,(lambda q:lambda b,r:poster(b,r,q,**k))(q)) for q in ks]
A=(4.6,4.3,8.4,lambda b,r:art(b,4.2,3.2,r.choice((('navy','cognac','cream'),('teal','mustard','cream'),('clay','sage','linen'),('sage','clay','cream'))),6.4)); A2=(3.4,4.3,8.4,lambda b,r:art(b,2.8,3.4,r.choice((('navy','cognac','cream'),('teal','mustard','cream'),('clay','sage','linen'))),6.4))
PI=(5.8,5.2,8.2,pictures); SH=(4.8,5.8,7.9,shelf); SW=(5.2,5.8,7.9,lambda b,r:shelf(b,r,4.8,'work')); MI=(3.2,5.1,8.1,roundmirror); SC=(1.6,5.8,7.6,sconce); CO=(4.6,3.6,6.6,coats); CK=(4.6,2.6,5.0,lambda b,r:coats(b,r,4,True)); DR=(6.8,6,8.3,drawings); PL=(5.2,4.6,8.1,plan); CA=(2.2,5.2,7.7,calendar); WP=(2.2,4.8,7.5,wallplant); TO=(5.6,4.4,8.2,tools); EX=(1.8,.3,5.1,extinguisher); AL=(1.4,4.1,8.1,alarm); DY=(2.2,3.7,5.6,dryer); TW=(2.8,3.4,5.4,towels); BS=(2.6,5.5,7,bathshelf); BU=(7.6,7.6,9.2,bunting); GR=(1.9,1.2,8.2,growth); HO=(3.2,3.2,7.2,hosereel); GE=(1.2,4,5.3,gel)
ad_=lambda *t:(3.8,4.8,8.4,lambda b,r:ad(b,r,3.4,t)); bb=lambda *t:(5.8,5.8,11,lambda b,r:bigbanner(b,r,5,t))
THEMES=[ # first match wins: (words in the room's name, words in the building's name or None, things)
 (('girls restroom','boys restroom','restroom','womens','mens'),None,po('hands')+[DY]),(('bath','ensuite'),None,[TW,BS,WP]),
 (('stair landing','stairs','screen one','screen two','platform','bridge','sky deck','roof garden','kart garage'),None,[AL]),
 (('maths','english','history','geography'),None,[DR]+po('abc','count','book','star','heart')+[SH]),(('science','space'),None,po('planets','rocket','moon')+[SW,DR]),(('art room',),None,[DR,BU]+po('flower','sun')),(('music',),None,po('star','heart')+[SH]),(('computer',),None,po('rocket','bug')+[PL]),(('library',),('school',),po('book','planets','heart')+[DR]),(('sports hall',),None,[bb('GO SUNRISE!','PLAY FAIR','TEAM SUN'),bb('RUN, JUMP, SMILE','WELL DONE!')]+po('ball','water')),(('canteen',),None,po('water','hands','bread')+[DR]),(('entrance hall','corridor'),('school',),[CK,DR,EX]+po('star','sun','heart')+[AL,CK,DR]+po('book','planets')),(('staff room','school office'),None,[PL,CA,SH]+po('cup')),
 (('kids','play'),None,[BU,DR,GR,SH]+po('sun','rocket')),
 (('garage','workshop','bike store','storage','store room','service hall','test lab','bike and mail','engine hall','gear room','mail','bag room','bakehouse','laundry','utility'),None,[SW,TO,EX,SW,CA]),(('ready room','bunk room','gym landing'),None,po('boots','water')+[PL,CO,A2]),
 (('waiting room','doctor','dentist','ward','hall'),('clinic',),po('hands','tooth','water','heart')+[GE,GR,CA]),(('help desk','control room','lost and found'),('patrol',),po('cat','city')+[PL,CA,AL]),
 (('gym','training'),None,po('water','star','ball')+[SC]),(('cinema lobby',),None,po('cloud','robot','train','cloud','robot','train')),(('boardroom','boss','hq','design floor','game studio','glass meeting','sound room','management','press','control room','news floor'),None,[PL]+po('plan','chart','bug','rocket')+[A,SH,CA,EX,AL]),
 (('changing',),None,po('ball','water')+[CO,CO]),(('fan shop',),None,po('ball')+[bb('OUR TEAM','DREAM BAY')]),
 (('coffee','cafe','breakfast','sky lounge'),None,po('cup')+[A,WP,SH,SC]),(('shop','supermarket','showroom','home dream','kick and splash','wobbly','gadget','sweet','hair and glow','pet shop'),None,[ad_('NEW IN','THANK YOU!','FRESH TODAY','LOOK HERE'),A2,ad_('JUST ARRIVED','PICK ONE!','OPEN 9 - 9'),WP,EX]),
 (('food court','bay bowl','star arcade','boing','front hall','mall hall','upper hall','gallery'),('mall',),[ad_('SALE TODAY','FOOD UPSTAIRS','ICE RINK OPEN','PLAY A GAME'),EX,AL,ad_('BOWL WITH US','HELLO!')]),
 (('check-in','departure','arrivals','gate hall','crew'),None,po('island','moon','city')+[EX,AL]),
 (('kitchen',),None,[CA,SH,A2]),(('bedroom','bed','room 2','room 3','room 4','flat'),None,[A,SH,MI,PI,SC]),(('living','lounge','majlis','family','great room','dining','study','reading','loft','library','stair gallery','gallery'),None,[A,PI,SH,SC,A2,MI,SC]),
 (('hall','landing','entry','lobby','corridor','hallway','foyer','ballroom','nook','kiosk'),None,[MI,A2,CO,SC,PI,EX]),
]
HOME=('villa','family','cottage','courtyard','townrow','cabin','beachhouse','baycourt','bayvilla','bayfamily')
def theme(room,house):
    q=room.lower(); h=house.lower()
    for words,where,things in THEMES:
        if any(w in q for w in words) and (where is None or any(w in h for w in where)): return things
    return []
COVER=('Board','Screen','TV','Mirror','LockerBody','ShelfBody','ToolPanel','Panel','TVPanel','WallPanel','ScreenBoard','Backdrop')
def blinds(b,sp):
    """a window with a television, a mirror or a board in front of it gets a closed blind outside and a plain wall inside"""
    gone=set(); n=0
    for w in b.windows:
        if 'sti' not in w or w['w']>17 or w['y0']<1: continue
        pt=lambda x,y,z:[a+c for a,c in zip(w['t'],mv(w['M'],[x,y,z]))]
        o,f=w['o'],w['f']; p,q=pt(-w['w']/2,w['y0'],-o*(f+.02)),pt(w['w']/2,w['y1'],-o*(f+1.15)); lo=[min(u) for u in zip(p,q)]; hi=[max(u) for u in zip(p,q)]; a=0 if abs(w['M'][0][0])>.5 else 2; full=w['w']*(w['y1']-w['y0']); hit=0
        for n_ in sp.hits(lo,hi):
            r=sp.P[n_]; l,h=sp.B[n_]
            if r['n'] in COVER or 'Board' in r['n'] and r['n'] not in('WindowBoard','FloorBoard','SkirtingBoard','HeadBoard'):
                u=min(h[a],hi[a])-max(l[a],lo[a]); v=min(h[1],hi[1])-max(l[1],lo[1]); own=(h[a]-l[a])*(h[1]-l[1])
                if u>.3 and v>.3 and own>(2.4 if r['n']=='Mirror' else 8) and (u*v>.2*full or u*v>.4*own): hit=1
        if not hit: continue
        n+=1; gone|={i for i in range(w['n0'],w['n1']) if b.parts[i]['n'] in('WindowHandle','WindowBoard')}; M,t,path=b.M,b.t,b.path; b.M,b.t,b.path=w['M'],w['t'],w['path']; k=len(b.parts)
        b.box(-w['w']/2,w['w']/2,w['y0'],w['y1'],-o*.286,-o*f,w['sti'],'OuterWall'); b.box(-w['w']/2+.25,w['w']/2-.25,w['y0']+.25,w['y1']-.25,-o*.10,-o*.14,'linen','Blind',nc=1,noq=1); b.M,b.t,b.path=M,t,path
    if gone: b.parts=[p for i,p in enumerate(b.parts) if i not in gone]
    # a mirror or a board on a glass wall: a solid panel between the two, from the floor up
    G=[(l,h) for q,(l,h) in zip(sp.P,sp.B) if q['n']=='Window' and STY[q['st']]['tr']>.3 and (h[1]-l[1])>9 and max(h[0]-l[0],h[2]-l[2])>4 and min(h[0]-l[0],h[2]-l[2])<.4]; done=[]
    for q,(l,h) in zip(sp.P,sp.B):
        if q['n'] not in('Mirror','Board') or 'Vanity' not in q['path'] and 'NoticeBoard' not in q['path'] and 'Console' not in q['path']: continue
        a=0 if h[0]-l[0]>h[2]-l[2] else 2; nr=2-a
        if (h[a]-l[a])*(h[1]-l[1])<2.4: continue
        for gl,gh in G:
            if gh[a]-gl[a]<gh[nr]-gl[nr] or min(h[a],gh[a])-max(l[a],gl[a])<.4 or min(h[1],gh[1])-max(l[1],gl[1])<1: continue
            gap,side=min((gl[nr]-h[nr],1),(l[nr]-gh[nr],-1),key=lambda t:abs(t[0])) ; back=h[nr] if side>0 else l[nr]
            if not .06<gap<1.6 or (q['path'],a) in done: continue
            R=[r['y'] for r in b.rooms if r['x'][0]-1<(l[0]+h[0])/2<r['x'][1]+1 and r['z'][0]-1<(l[2]+h[2])/2<r['z'][1]+1 and r['y']<l[1]]; y=max(R,default=l[1]-4); m0,m1=[0]*3,[0]*3; m0[1],m1[1]=y,h[1]+1.3; m0[a],m1[a]=l[a]-.7,h[a]+.7; m0[nr],m1[nr]=sorted((back+side*(gap-.02),back+side*.0))
            p=b.path; b.path=q['path'].split('/'); b.box(m0[0],m1[0],m0[1],m1[1],m0[2],m1[2],'marble' if q['n']=='Mirror' else 'walnut','BackPanel',nc=1,noq=1); b.path=p; done.append((q['path'],a)); n+=1; break
    return n
def dress(b,house):
    """returns how much was hung up"""
    n0=len(b.parts); closed=blinds(b,Space(b.parts)); sp=Space(b.parts); r=random.Random(zlib.crc32(house.encode())); done=dict(blinds=closed,things=0,sockets=0,detectors=0,exits=0); home=house.startswith(HOME); thin=house.startswith(('tower','hotel'))
    if thin: b.lite=.3
    doors=[]
    for o in b.opens:                                               # the room a door needs when it swings
        if o['w']>7: continue
        a=0 if abs(o['along'][0])>.5 else 2; lo=[0,o['c'][1],0]; hi=[0,o['c'][1]+9,0]; lo[a]=o['c'][a]-o['w']/2-.2; hi[a]=o['c'][a]+o['w']/2+.2; lo[2-a]=o['c'][2-a]-o['w']; hi[2-a]=o['c'][2-a]+o['w']; doors.append((lo,hi))
    def free(a,u,nr,f,side,y0,y1,w,dep):
        lo=[0,y0,0]; hi=[0,y1,0]; lo[a]=u-w/2; hi[a]=u+w/2; q=sorted((f+side*.02,f+side*dep)); lo[nr],hi[nr]=q
        if sp.hits(lo,hi): return False
        return not any(all(lo[i]<h[i] and hi[i]>l[i] for i in range(3)) for l,h in doors)
    for R in b.rooms:
        name=R['n'].split('/')[-1]; y=R['y']; X=(R['x'],R['z']); T=theme(name,house); area=R['area']; path=R['n'].split('/')[:-1]
        runs=[]; low=[]
        for a in(0,2):                                              # walls along x, then along z
            nr=2-a; A0,A1=X[0] if a==0 else X[1]; B0,B1=X[1] if a==0 else X[0]
            for edge,side in((B0,1),(B1,-1)):
                lo=[0,y+4.5,0]; hi=[0,y+4.9,0]; lo[a],hi[a]=A0+.1,A1-.1; lo[nr],hi[nr]=edge-.95,edge+.95; W=[]
                for n in sp.hits(lo,hi):
                    p=sp.P[n]; l,h=sp.B[n]
                    if p['n'] in WALLS and p['sh']=='Block' and STY[p['st']]['tr']<.05 and h[nr]-l[nr]<2 and h[a]-l[a]>1 and h[1]-l[1]>2: W.append((l[a],h[a],h[nr] if side>0 else l[nr],l[1],h[1]))
                u=A0+.35; cur=None
                while u<A1-.3:
                    F=[w for w in W if w[0]<=u-.12 and w[1]>=u+.12 and w[3]<=y+4.4 and w[4]>=y+8.6]
                    f=(max if side>0 else min)((w[2] for w in F),default=None)
                    ok=f is not None and free(a,u,nr,f,side,y+4.3,y+8.5,.24,.9)
                    if ok and cur and abs(cur[1]-f)<.01: cur[3]=u
                    else:
                        if cur: runs.append(cur)
                        cur=[a,f,u,u,side,nr] if ok else None
                    u+=.25
                if cur: runs.append(cur)
        def put(a,f,u,side,nr,fn):
            pos=[0,0,0]; pos[a]=u; pos[nr]=f; face={(0,-1):'F',(0,1):'B',(2,1):'R',(2,-1):'L'}[(a,side)]; o=b.path; b.path=list(path)+['WallThings'] if path else ['WallThings']; k=len(b.parts)
            with b.at(pos[0],y,pos[2],face): fn(b)
            b.path=o; [sp.add(p) for p in b.parts[k:]]
        # sockets low on the wall, in places you can see
        want=0 if any(w in name.lower() for w in('stair','platform','bridge','rest','bath','deck','garden')) else max(1,min(4,round(area/170))) if not thin else int(area>140)+int(area>700); c=0
        for a,f,u0,u1,side,nr in sorted(runs,key=lambda q:q[2]-q[3]):
            if c>=want: break
            for u in(u0+(u1-u0)*.18,u0+(u1-u0)*.8,u0+(u1-u0)*.5):
                if free(a,u,nr,f,side,y+.7,y+1.7,1.2,1.6): put(a,f,u,side,nr,socket); c+=1; done['sockets']+=1; break
        if T:
            limit=min(11,2+int(area/(110 if home or area<500 else 190))) if not thin else min(5,1+int(area/210)); c=0; order=list(T); i0=0; used=[]
            for a,f,u0,u1,side,nr in sorted(runs,key=lambda q:(q[2]-q[3],q[0],q[1])):
                L=u1-u0+.25
                if c>=limit or L<1.6: break
                n=max(1,min(4,round(L/(8.5 if area<900 else 11))))
                for i in range(n):
                    if c>=limit: break
                    u=u0-.12+L*(i+.5)/n; room=L/n
                    for j in range(len(order)):
                        w,l,h,fn=order[(i0+j)%len(order)]
                        if w+.5>room or not free(a,u,nr,f,side,y+l,y+h,w,1.0) or not covered(sp,a,u,nr,f,side,y+l,y+h,w): continue
                        put(a,f,u,side,nr,lambda k:fn(k,r)); i0+=j+1; c+=1; done['things']+=1; break
        # on the ceiling
        cx,cz=sum(R['x'])/2,sum(R['z'])/2
        if area>110 and not any(w in name.lower() for w in('roof garden','platform','bridge','deck','stair')):
            m=max(1,min(5,round(area/900))); 
            for i in range(m):
                for dx,dz in((1.7,1.3),(-2.1,1.9),(2.9,-2.3)):
                    x=(R['x'][0]+(R['x'][1]-R['x'][0])*(i+.5)/m)+dx if m>1 else cx+dx; z=cz+dz; H=[sp.B[n][0][1] for n in sp.hits([x-.3,y+7,z-.3],[x+.3,y+34,z+.3]) if sp.B[n][1][0]-sp.B[n][0][0]>2 and sp.B[n][1][2]-sp.B[n][0][2]>2 and STY[sp.P[n]['st']]['tr']<.05]
                    small=sp.hits([x-.5,y+7,z-.5],[x+.5,min(H,default=y+12)-.02,z+.5]) if H else {1}
                    if H and not small and y+8.5<min(H)<y+24:
                        t=min(H); o=b.path; b.path=(list(path)+['CeilingThings']) if path else ['CeilingThings']; k=len(b.parts); b.cyl(x,t-.09,z,.7,.18,'whiteboard',name='SmokeDetector',**NQ); b.cyl(x+.16,t-.19,z,.09,.03,'neon_red',name='DetectorLight',**NQ); done['detectors']+=1
                        if not home and area>260:
                            q=x+3.1
                            if not sp.hits([q-1.1,t-.6,z-1.1],[q+1.1,t-.02,z+1.1]) and all(any(abs(sp.B[n][0][1]-t)<.02 for n in sp.hits([q+u-.1,t-.1,z+v-.1],[q+u+.1,t+.2,z+v+.1])) for u in(-1,1) for v in(-1,1)): b.box(q-1,q+1,t-.08,t,z-1,z+1,'whiteboard','AirVent',**NQ); [b.box(q-.82,q+.82,t-.1,t-.08,z-.72+.36*j,z-.58+.36*j,'zinc_dark','VentSlot',**NQ) for j in range(5)]
                        b.path=o; [sp.add(p) for p in b.parts[k:]]; break
    if not home and not house.startswith(('tower','lighthouse','camp','beach')):      # green signs over the doors that lead outside
        for o in b.opens:
            a=0 if abs(o['along'][0])>.5 else 2; nr=2-a; c=o['c']; h=o.get('h',9)
            if o['w']>9: continue
            for side in(1,-1):
                f=c[nr]+side*o['t']/2; lo=[0,c[1]+h+.3,0]; hi=[0,c[1]+h+1,0]; lo[a],hi[a]=c[a]-1,c[a]+1; q=sorted((f-side*.02,f-side*.3)); lo[nr],hi[nr]=q
                back=[n for n in sp.hits(lo,hi) if sp.P[n]['n']=='OuterWall' and STY[sp.P[n]['st']]['tr']<.05]
                inside=[R for R in b.rooms if abs(R['y']-c[1])<.6 and R['x'][0]-.3<(c[0] if a==0 else f+side*1.2)<R['x'][1]+.3 and R['z'][0]-.3<(c[2] if a==2 else f+side*1.2)<R['z'][1]+.3]
                if back and inside and free(a,c[a],nr,f,side,c[1]+h+.45,c[1]+h+1.45,2.6,.5):
                    pos=[0,0,0]; pos[a]=c[a]; pos[nr]=f; face={(0,-1):'F',(0,1):'B',(2,1):'R',(2,-1):'L'}[(a,side)]; p=b.path; b.path=['ExitSigns']
                    with b.at(pos[0],c[1],pos[2],face): b.box(-1.15,1.15,h+.55,h+1.35,-.2,0,'whiteboard','ExitBox',**N); b.sign(0,h+.95,-.2,2.1,.66,'EXIT',st='green',color='#ffffff',d=.03)
                    b.path=p; done['exits']+=1
    if not house.startswith(('lighthouse','camp','stadium','karts','waterpark','animalpark','pier','island')):   # one umbrella stand next to a door that leads outside
        inside=lambda x,z,y:any(abs(R['y']-y)<.6 and R['x'][0]<x<R['x'][1] and R['z'][0]<z<R['z'][1] for R in b.rooms); best=None
        for o in b.opens:
            a=0 if abs(o['along'][0])>.5 else 2; nr=2-a; c=o['c']
            if abs(c[1])>1: continue
            for side in(1,-1):
                f=c[nr]+side*o['t']/2; at=lambda d:(c[0],f+side*d) if a==0 else (f+side*d,c[2])
                if not inside(*at(1.5),c[1]) or inside(*at(-o['t']-1.5),c[1]): continue
                for u in[c[a]+s*(o['w']/2+g) for g in(1.5,2.1,2.8,3.6,4.6,6) for s in(1,-1)]:
                    if free(a,u,nr,f+side*.1,side,c[1]+.1,c[1]+3,1.75,1.5) and free(a,u,nr,f+side*1.7,side,c[1]+.4,c[1]+5.5,2.4,2.8):
                        q=(round(c[2]/6) if nr==2 else round(c[2]/6)+3,-o['w'],abs(u-c[a])); best=min(best,(q,a,f,u,side,nr,c[1])) if best else (q,a,f,u,side,nr,c[1]); break
        if best:
            q,a,f,u,side,nr,y=best; pos=[0,0,0]; pos[a]=u; pos[nr]=f; face={(0,-1):'F',(0,1):'B',(2,1):'R',(2,-1):'L'}[(a,side)]; p=b.path; b.path=['Entrance']
            with b.at(pos[0],y,pos[2],face): umbrellas(b,r)
            b.path=p; done['umbrellas']=1
    b.lite=0; done['parts']=len(b.parts)-n0; return done
def covered(sp,a,u,nr,f,side,y0,y1,w):
    """is there solid wall behind the whole thing?"""
    for v in(u-w/2+.2,u,u+w/2-.2):
        for y in(y0+.2,(y0+y1)/2,y1-.2):
            lo=[0,y-.05,0]; hi=[0,y+.05,0]; lo[a],hi[a]=v-.05,v+.05; q=sorted((f-side*.05,f-side*.2)); lo[nr],hi[nr]=q
            if not any(sp.P[n]['n'] in WALLS for n in sp.hits(lo,hi)): return False
    return True
