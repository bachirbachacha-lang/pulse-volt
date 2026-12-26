"""Things for big entrance halls: columns, a chandelier, light coves, a flower table, a wave sculpture, rope posts, a leaflet stand, long curtains."""
from common import *
from kit import tint,turn3
def column(b,h=13,d=1.9,st='marble',trim='brass'):
    with b.group('HallColumn'):
        b.box(-d*.78,d*.78,0,.5,-d*.78,d*.78,'marble_dark','ColumnFoot'); b.cyl(0,.68,0,d*1.38,.36,st,name='ColumnBase',nc=1); b.cyl(0,.95,0,d*1.16,.18,trim,name='ColumnRing',nc=1); b.cyl(0,h/2,0,d,h,st,name='Column')
        b.cyl(0,h-1.5,0,d*1.12,.16,trim,name='ColumnRing',nc=1); b.cyl(0,h-1.05,0,d*1.2,.5,st,name='ColumnHead',nc=1); b.box(-d*.8,d*.8,h-.8,h,-d*.8,d*.8,st,'ColumnHead',nc=1); b.cyl(0,h-.82,0,d*1.5,.05,'neon',name='ColumnGlow',nc=1)
        for i in range(8): a=math.pi*i/4+math.pi/8; b.box(d*.505*math.cos(a)-.05,d*.505*math.cos(a)+.05,1.1,h-1.7,d*.505*math.sin(a)-.05,d*.505*math.sin(a)+.05,trim,'ColumnLine',nc=1,noq=1)
def chandelier(b,y=13,drop=2.2,d=6.4,light=(30,1.1)):
    """two brass rings with candles and glass drops, hung from the ceiling at height y"""
    with b.group('Chandelier'):
        b.cyl(0,y-.1,0,1.7,.2,'brass',name='CeilingRose',nc=1); b.rod((0,y-.2,0),(0,y-drop-.4,0),.16,'brass','ChandelierPole',nc=1); b.ball(0,y-drop-.5,0,.8,'brass',name='ChandelierBall',nc=1,light=list(light))
        for k,(r,h,n) in enumerate(((d/2,y-drop,16),(d*.29,y-drop-.95,8))):
            for i in range(n):
                a,c=2*math.pi*i/n,2*math.pi*(i+1)/n; b.beam((r*math.cos(a),h,r*math.sin(a)),(r*math.cos(c),h,r*math.sin(c)),.16,.3,'brass','ChandelierRing',nc=1,noq=1)
                x,z=(r+.06)*math.cos((a+c)/2),(r+.06)*math.sin((a+c)/2); b.cyl(x,h+.32,z,.17,.36,'linen',name='Candle',nc=1,noq=1); b.oval(x,h+.64,z,.2,.36,.2,'neon','CandleLight',noq=1); b.oval(x,h-.42,z,.2,.52,.2,'glass','GlassDrop',noq=1)
            for i in range(4): a=math.pi/2*i+math.pi/4; b.rod((0,y-drop+.9 if k==0 else y-drop-.4,0),(r*math.cos(a),h+.1,r*math.sin(a)),.08,'brass','ChandelierArm',nc=1,noq=1)
        b.oval(0,y-drop-1.7,0,.5,.8,.5,'glass','GlassDrop',noq=1)
def cove(b,x0,x1,z0,z1,y):
    """a sunk frame in the ceiling with a soft line of light"""
    with b.group('CeilingCove'):
        for a in(('x',z0,x0,x1),('x',z1,x0,x1)): b.box(a[2]-.6,a[3]+.6,y-.55,y,a[1]-.6,a[1]+.6,'ceiling','CoveFrame',nc=1)
        for a in((x0,),(x1,)): b.box(a[0]-.6,a[0]+.6,y-.54,y,z0+.6,z1-.6,'ceiling','CoveFrame',nc=1)
        b.box(x0+.6,x1-.6,y-.4,y-.28,z0+.6,z0+.72,'neon','CoveLight',nc=1); b.box(x0+.6,x1-.6,y-.4,y-.28,z1-.72,z1-.6,'neon','CoveLight',nc=1); b.box(x0+.6,x0+.72,y-.4,y-.28,z0+.72,z1-.72,'neon','CoveLight',nc=1); b.box(x1-.72,x1-.6,y-.4,y-.28,z0+.72,z1-.72,'neon','CoveLight',nc=1)
def flowertable(b,c=('petal_pink','petal_white','coral'),d=4.4):
    """round marble table with a very big bunch of flowers"""
    r=random.Random(11)
    with b.group('FlowerTable'):
        b.cyl(0,.15,0,d*.6,.3,'brass',name='TableFoot'); b.cyl(0,1.4,0,.7,2.3,'brass',name='TableLeg'); b.cyl(0,2.7,0,d,.3,'marble_dark',name='TableTop'); b.cyl(0,2.52,0,d*.96,.08,'brass',name='TableRing',nc=1)
        b.oval(0,3.7,0,1.6,1.9,1.6,'petal_white','Vase'); b.cyl(0,4.5,0,.9,.5,'petal_white',name='Vase',nc=1); b.cyl(0,3.7,0,1.63,.12,'brass',name='VaseRing',nc=1)
        for i in range(26):
            a=i*2.4; q=.25+1.45*math.sqrt(i/26); y=6.7-.62*q*q+r.uniform(-.2,.2); x,z=q*math.cos(a),q*math.sin(a)
            if i%3==0: b.rod((x*.2,4.6,z*.2),(x,y,z),.07,'green','FlowerStem',nc=1,noq=1)
            b.oval(x,y,z,.72,.58,.72,c[i%3],'FlowerHead',noq=1,R=turn3(r.uniform(-20,20),0,r.uniform(-20,20))); b.ball(x*1.03,y+.22,z*1.03,.22,'petal_yellow',name='FlowerEye',nc=1,noq=1)
        for i in range(14): a=i*2.4+1; q=1.25+.5*(i%2); b.oval(q*math.cos(a),5.2+.5*(i%3),q*math.sin(a),.9,.3,.5,('leaf','leaf2','leaf3')[i%3],'FlowerLeaf',noq=1,R=turn3(0,math.degrees(-a),r.uniform(10,50)))
        for x,z in((1.4,-.9),(-1.5,.7)): b.box(x-.5,x+.5,2.85,2.95,z-.35,z+.35,('navy','aqua')[x>0],'Magazine',nc=1)
def wave(b,c=('sky','aqua','teal')):
    """a sculpture of the sea: glass-blue arcs on a marble block"""
    with b.group('WaveSculpture'):
        b.box(-3,3,0,1.6,-1.4,1.4,'marble_dark','Plinth'); b.box(-3.1,3.1,1.6,1.75,-1.5,1.5,'brass','PlinthEdge',nc=1); b.box(-2.6,2.6,1.75,1.82,-1.1,1.1,'neon','PlinthGlow',nc=1,light=[14,.7]); b.box(-1.2,1.2,.6,1.1,-1.46,-1.4,'brass','PlinthName',nc=1)
        for k in range(5):
            R=1.3+.42*k; z=(k-2)*.42; n=9; P=[(-1.5+R*.1+R*math.cos(math.pi*(1-i/n*.82)),1.8+R*1.12*math.sin(math.pi*(1-i/n*.82)),z) for i in range(n+1)]
            for i,(p,q) in enumerate(zip(P,P[1:])): b.beam(p,q,.3,.5-.03*i,c[k%3],'WaveArc',up=(0,0,1),nc=1,noq=1)
            b.ball(*P[-1],.42,'whiteboard',name='WaveFoam',nc=1,noq=1)
def ropeline(b,pts,c='carpet_red'):
    """brass posts with a red rope that hangs between them"""
    with b.group('RopeLine'):
        for x,z in pts: b.cyl(x,.08,z,1.1,.16,'brass',name='RopeFoot',nc=1); b.cyl(x,1.7,z,.2,3.2,'brass',name='RopePost'); b.ball(x,3.4,z,.4,'brass',name='RopeKnob',nc=1)
        for (x0,z0),(x1,z1) in zip(pts,pts[1:]):
            P=[(x0+(x1-x0)*t,3-3.4*t*(1-t),z0+(z1-z0)*t) for t in(0,.2,.4,.6,.8,1)]; [b.rod(p,q,.22,c,'RopeBit',nc=1,noq=1) for p,q in zip(P,P[1:])]
def leaflets(b):
    """a stand full of leaflets"""
    with b.group('LeafletStand'):
        b.box(-1.5,1.5,0,.2,-.8,.2,'walnut','StandFoot'); b.box(-1.5,1.5,.2,6,-.1,.1,'walnut','StandBack')
        for j in range(4):
            y=1.3+1.15*j; b.box(-1.5,1.5,y-.08,y,-.5,-.1,'walnut','StandShelf',nc=1); b.box(-1.5,1.5,y,y+.35,-.52,-.46,'glass','StandLip',nc=1)
            for i in range(4): b.box(-1.4+.72*i,-.8+.72*i,y,y+.86,-.4,-.3,('aqua','coral','mustard','navy','green','petal_pink','sky')[(i*3+j)%7],'Leaflet',nc=1,noq=1)
        b.sign(0,5.75,-.1,2.8,.5,'WHAT TO SEE',st='navyp',color='#ffffff',d=.05)
def longcurtain(b,w,h=11,c='linen'):
    """one side curtain that hangs in soft folds, with a tie"""
    n=max(3,round(w/.42))
    with b.group('LongCurtain'):
        for i in range(n): x=-w/2+w*(i+.5)/n; b.cyl(x,h/2+.05,-.25-.12*(i%2),w/n*1.5,h-.1,c,name='CurtainFold',nc=1,noq=1)
        b.box(-w/2-.05,w/2+.05,3.9,4.2,-.62,-.02,'brass','CurtainTie',nc=1)
def ringlamp(b,y=13,rings=((3.4,2.2),(2.5,3.0),(1.6,3.8)),light=(30,1.1)):
    """modern lamp: three glowing rings on thin wires, one inside the other. y is the ceiling"""
    with b.group('RingLamp'):
        b.cyl(0,y-.08,0,2.2,.16,'dark',name='LampRose',nc=1); b.ball(0,y-.3,0,.3,'dark',name='LampRose',nc=1,light=list(light))
        for k,(r,q) in enumerate(rings):
            n=max(10,round(r*6)); ox=.35*(k-1)
            for i in range(n):
                a,c=2*math.pi*i/n,2*math.pi*(i+1)/n; p,s=(ox+r*math.cos(a),y-q,r*math.sin(a)),(ox+r*math.cos(c),y-q,r*math.sin(c)); b.beam(p,s,.2,.26,'dark','LampRing',nc=1,noq=1); b.beam([p[0],p[1]-.16,p[2]],[s[0],s[1]-.16,s[2]],.14,.08,'neon','LampGlow',nc=1,noq=1)
            for i in range(3): a=2*math.pi*i/3+k*.5; b.rod((ox+r*math.cos(a),y-q+.1,r*math.sin(a)),(ox*.5+.25*math.cos(a),y-.1,.25*math.sin(a)),.04,'dark','LampWire',nc=1,noq=1)
def greenwall(b,w=12,h=9,y=1.2):
    """a wall of living plants in a frame"""
    r=random.Random(21); C=('#4f7d3c','#6a9a48','#3f6b38','#86a94e','#5d8f52')
    with b.group('GreenWall'):
        b.box(-w/2,w/2,y,y+h,-.25,0,'soil','PlantWall',nc=1); b.box(-w/2-.2,w/2+.2,y+h,y+h+.2,-.5,0,'walnut','WallFrame',nc=1); b.box(-w/2-.2,w/2+.2,y-.2,y,-.7,0,'walnut','WallFrame',nc=1); [b.box(s*w/2-(.2 if s<0 else 0),s*w/2+(.2 if s>0 else 0),y,y+h,-.5,0,'walnut','WallFrame',nc=1) for s in(-1,1)]
        nx,ny=round(w/1.5),round(h/1.3)
        for i in range(nx):
            for j in range(ny):
                x=-w/2+w*(i+.5)/nx+r.uniform(-.25,.25); v=y+h*(j+.5)/ny+r.uniform(-.2,.2); k=int(2.2*math.sin(i*.9+1)+j*.8)%5; b.oval(x,v,-.42-r.uniform(0,.15),r.uniform(1.5,2.0),r.uniform(1.1,1.6),r.uniform(.45,.8),'leaf','PlantPad',hx=C[k],noq=1,R=turn3(r.uniform(-12,12),0,r.uniform(-30,30)))
                if (i*3+j*5)%7==0: b.oval(x+.3,v+.2,-.85,.34,.34,.24,('petal_white','petal_pink','petal_yellow')[(i+j)%3],'PlantFlower',noq=1)
