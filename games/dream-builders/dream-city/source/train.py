"""The Sky Train: a high rail from Dream City to the sea, with three stations. World coordinates. The train floor and all platforms are 16 studs up."""
from bayprops import *
import trip
Z,H=-132,16; STOPS=((268,'City Station'),(632,'Bay Mall'),(840,'The Pier')); XA,XB=229,884
ROUTE=[(0,0,0,0,9),(70,0,0,40),(294,0,0,40),(364,0,0,0,9),(434,0,0,40),(502,0,0,40),(572,0,0,0,9)]
def rail_(b):
    with b.group('Rail'):
        b.box(XA,XB,11.4,14.3,Z-1.1,Z+1.1,'whiteboard','RailBeam'); [b.box(XA,XB,14.3,14.5,Z+s*.7-.2,Z+s*.7+.2,'steel','RailTrack',nc=1) for s in(-1,1)]
        for x in(XA,XB): b.box(x-1,x+1,11.35,17.4,Z-2,Z+2,'coral','RailEnd')
        xs=[230,306,350,394,438,470,514,556,594,670,714,750,793,878]
        for x in xs: b.box(x-1.5,x+1.5,-.4,1,Z-2.1,Z+2.1,'stone','PostFoot'); b.cyl(x,6,Z,2.4,10.4,'whiteboard',name='RailPost'); b.box(x-1.4,x+1.4,10.6,11.4,Z-1.7,Z+1.7,'aqua','PostCap')
def station(b,name,k,bridge=False):
    """origin under the rail. platform on the -Z side; stairs, lift and escalator behind it"""
    W=40; gap=[(-39.6,-34.4),(-6.6,2.6),(34.4,39.6)]
    if bridge: gap[1:1+1]=[(-6.6,2.6),(3.2,18.8)]
    with b.group('Station'+str(k)):
        with b.at(0,H,0):
            b.room('Platform',-W,W,-17,-5.6,'terrazzo'); b.box(-W,W,-1.3,-.1,-17,-5.4,'white','PlatformBase'); b.box(-W,W,0,.03,-7.2,-6.2,'yellow','PlatformLine',nc=1); b.box(-W,W,-1.6,-1.3,-17,-5.6,'aqua','PlatformTrim',nc=1)
            for u,v in((-W+.2,-27),(-21,-3),(3,21),(27,W-.2)): b.rail('x',-5.75,u,v,3.2,top='aqua')   # open where the three doors stop
            for s in(-1,1): b.rail('z',s*(W-.16),-17,-5.9,3.4,top='aqua')
            q=-W+.2
            for u,v in gap: (b.rail('x',-17,q,u,3.4,top='aqua') if u-q>.5 else None); q=v
            (b.rail('x',-17,q,W-.2,3.4,top='aqua') if W-.2-q>.5 else None)
            for n,x0,x1 in(('StairTop',-W,-34.4),('MoverTop',34.4,W)):
                b.room(n,x0,x1,-22.7,-17,'terrazzo',rec=False); b.box(x0,x1,-1.3,-.1,-22.7,-17,'white','PlatformBase'); e=x0+.16 if x0<0 else x1-.16; b.rail('z',e,-22.7,-17.1,3.4,top='aqua'); b.rail('x',-22.54,x0+.2,x1-.2,3.4,top='aqua')
            for x in(-36,-18,8 if not bridge else 20,26,36): b.box(x-.35,x+.35,0,11.4,-16.6,-15.9,'whiteboard','RoofPost'); b.slope(x-.3,x+.3,-16.3,8.2,-10.6,11.3,.4,'whiteboard','RoofArm',nc=1)
            b.slope(-W-2,W+2,-19.5,11.2,-3.8,13,.5,'whiteboard','StationRoof'); b.slope(-W-2,W+2,-19.4,10.9,-3.9,12.7,.12,'aqua','RoofUnder',nc=1); [b.cyl(x,10.7,-11,1.4,.2,'neon_white',name='StationLamp',nc=1,light=[24,1],tag='DreamNight') for x in(-26,0,26)]
            P(b,-27,-15.6,'F',parkbench); P(b,29,-15.6,'F',parkbench); P(b,-13,-15.6,'F',parkbench)
            for x in(-13,29):
                for f,z in(('F',-15.84),('B',-16.66)): P(b,x,z,f,lambda q:q.sign(0,7.6,0,11,1.7,name.upper(),st='navyp',color='#ffffff',d=.2))
            for x in(-24,0,24):
                with b.group('TicketPost'): b.box(x-.6,x+.6,0,3.6,-8.7,-8,'aqua','Post'); b.box(x-.75,x+.75,3.6,4.7,-8.8,-7.9,'whiteboard','TicketButton',use='board',ua=dict(Trip='SkyTrain',Stop=k,What='Sky Train',Do='Get on the train')); b.box(x-.5,x+.5,3.85,4.45,-8.88,-8.8,'neon_teal','TicketLight',nc=1)
            b.spot(-1,1,.1,.5,-12,-10,'TripExit',tag='DreamExit',ua=dict(Trip='SkyTrain',Stop=k,Name=name))
            b.box(-5,5,8,10.6,-10.7,-10.5,'screen','NextTrain',nc=1,use='screen',ua=dict(Kind='trips',Trip='SkyTrain',Stop=k)); [b.box(x-.08,x+.08,10.6,12,-10.7,-10.5,'dark','ScreenRod',nc=1) for x in(-4,4)]
            P(b,-34,-15.55,'F',planter,4) if k==2 else P(b,-33.5,-15.6,'F',vending)
        with b.at(-12,0,-22.6,turn=-90): b.stairs(5.4,16,1.4,1,'terrazzo','LR',top='aqua')
        with b.at(8.8,0,-19.9,turn=90): escalator(b,4.6,H,True,25.6)
        for l in(1,2):
            with b.at(-2,(l-1)*H,-17.3,turn=180): lift(b,l,2,'Station'+str(k),names=('S','P'),H=H if l==1 else 11.5,wall='glass_ext')
        with b.at(-2,H+10.5,-17.3,turn=180): b.box(-4.8,4.8,0,.5,-.4,8.9,'aqua','LiftRoof')
        for x in(-36,-18,18,36): b.cyl(x,(H-1.4)/2,-11.3,1.8,H-1.2,'whiteboard',name='PlatformPost')
        with b.group('StationSign'),b.at(0,0,13,'B'): [b.box(x-.2,x+.2,-.1,9.4,-.2,.2,'dark','Post') for x in(-3.4,3.4)]; b.box(-3.2,3.2,5,9.4,-.15,.15,'aqua','Board'); b.sign(0,7.2,-.16,6.2,4,'SKY TRAIN\n'+name,st='aqua',color='#ffffff',d=.05)
        if bridge:
            with b.at(0,H,0): b.room('Bridge',3.2,18.8,-30,-17,'terrazzo'); b.box(3.2,18.8,-1.3,-.1,-30,-17,'white','PlatformBase'); [b.rail('z',x,-29.8,-17.1,3.4,top='aqua') for x in(3.33,18.67)]
def benchrow(b,x,z,f,n,c):
    with b.at(x,0,z,f):
        w=n*2.2; b.box(-w/2,w/2,0,1.7,-1.7,-.1,'whiteboard','TrainBench',nc=1); b.box(-w/2,w/2,1.7,2,-1.8,-.1,c,'TrainBench',nc=1); b.box(-w/2,w/2,2,4.4,-.45,0,c,'TrainBench',nc=1)
        for i in range(n): b.box(-w/2+2.2*i+.2,-w/2+2.2*(i+1)-.2,1.9,2.1,-1.7,-.2,'dark','TripSeat',seat=1,nc=1,tr=1)
def traincar(b,end,c='aqua'):
    """origin: middle of the floor, front looks along -Z. end: -1 front car, 1 last car, 0 between"""
    L=11.4; W=4.4
    with b.group('TripCar'):
        b.box(-W+.2,W-.2,-1,-.02,-L+.06,L-.06,'dark','TripBase',nc=1); b.box(-W+.2,W-.2,-.02,.05,-L+.06,L-.06,'carpet_teal','TrainFloor',nc=1)
        z0=-L+(2.4 if end<0 else 0); z1=L-(2.4 if end>0 else 0)
        for s in(-1,1):
            for u,v in((z0,-2),(2,z1)): b.box(s*(W-.3),s*W,-2.4,3,u,v,'paint_white','TrainSide',nc=1); b.box(s*(W-.22),s*(W-.1),3,7.8,u,v,'carglass','TrainGlass',nc=1); b.box(s*W,s*(W+.05),1.7,2.5,u,v,c,'TrainStripe',nc=1)
            b.box(s*(W-.24),s*(W-.12),.1,7.8,-1.95,-.05,'carglass','TrainDoor',nc=1); b.box(s*(W-.24),s*(W-.12),.1,7.8,.05,1.95,'carglass','TrainDoor',nc=1); b.box(s*(W-.3),s*W,-2.4,.1,-2,2,c,'TrainSide',nc=1); b.box(s*(W-.3),s*W,7.8,9,z0,z1,'paint_white','TrainSide',nc=1)
            for z in(-2.1,2.1,(z0+-2)/2,(z1+2)/2): b.box(s*(W-.32),s*(W+.03),3,7.8,z-.16,z+.16,'paint_white','TrainPost',nc=1)
            b.box(s*1.3,s*W-s*.35,-3.6,-1,z0,z1,'dark','TrainSkirt',nc=1)
        b.box(-W+.1,W-.1,9,9.35,z0,z1,'paint_white','TrainRoof',nc=1); b.box(-W+1,W-1,9.35,9.7,z0+1,z1-1,c,'TrainRoof',nc=1); b.box(-.5,.5,8.75,8.9,z0+1,z1-1,'neon_white','TrainLight',nc=1,light=[16,.7],tag='DreamNight')
        for q,z in((-1,z0),(1,z1)):
            if end==q:                                                              # nose with a big window
                b.box(-W+.1,W-.1,-1.4,3,min(z,z+q*2.4),max(z,z+q*2.4),'paint_white','TrainNose',nc=1); b.box(-W+.06,W-.06,1.7,2.5,min(z+q*.06,z+q*2.45),max(z+q*.06,z+q*2.45),c,'TrainStripe',nc=1); b.slope(-W+.3,W-.3,z+q*2.3,3,z,9.1,.16,'carglass','TrainGlass',nc=1); b.box(-W+.6,W-.6,.6,1.2,z+q*2.42-.05,z+q*2.42+.05,'neon_white','TrainLamp',nc=1)
            else: b.box(-W+.06,W-.06,-.9,9,z-.12,z+.12,'paint_white','TrainEnd',nc=1)
        for z in(-6,6): benchrow(b,-.05,z,'L',3,c); benchrow(b,.05,z,'R',3,c)
def train(b):
    b.start=(268,-168)
    with b.group('Ground'): b.box(200,910,-1,-.1,-176,-100,'paving','TestGround')
    rail_(b)
    for k,(x,n) in enumerate(STOPS):
        with b.at(x,0,Z): station(b,n,k+1,k==1)
