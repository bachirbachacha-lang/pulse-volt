"""Cars, a van, a bus and a fire engine. Original shapes, no makes, blank plates. Origin: middle, on the road, front looks along -Z.
The game scripts read: Chassis (the solid box that drives), Wheel_xx + Hub_xx, DriverSeat."""
from kit import *
def wheel(b,k,x,z,r=1.35,w=.95,hub='paint_silver'):
    s=1 if x>0 else -1
    b.cyl(x,r,z,2*r,w,'tyre','x','Wheel_'+k,nc=1); b.cyl(x+s*(w/2+.02),r,z,1.25*r,.08,hub,'x','Hub_'+k,nc=1); b.cyl(x+s*(w/2+.07),r,z,.42*r,.06,'dark','x','Hub_'+k,nc=1)
    for i in range(3): 
        with b.at(x+s*(w/2+.075),r,z): b.add([0,0,0],[.05,1.1*r,.13*r],'dark','Block',[[1,0,0],[0,math.cos(i*math.pi/3),-math.sin(i*math.pi/3)],[0,math.sin(i*math.pi/3),math.cos(i*math.pi/3)]],'Hub_'+k,nc=1)
def carseat(b,x,z,y,st,driver=False):
    b.box(x-.95,x+.95,y-.35,y,z-.95,z+.95,st,'SeatCushion',nc=1); b.slope(x-.95,x+.95,z+.95,y-.2,z+1.45,y+2.5,.35,st,'SeatBack',nc=1); b.box(x-.45,x+.45,y+2.45,y+3.05,z+1.35,z+1.6,st,'HeadRest',nc=1)
    b.box(x-.9,x+.9,y-.02,y+.18,z-.9,z+.9,'dark','DriverSeat' if driver else 'Seat',seat='drive' if driver else 1,nc=1,tr=1)
def wheelhand(b,x,y,z): b.cyl(x,y,z,1.35,.16,'dark','z','SteeringWheel',nc=1); b.box(x-.08,x+.08,y-.5,y-.1,z-.9,z,'dark','Column',nc=1)
def chassis(b,w,l,y0,y1,title,top,wb): b.box(-w/2,w/2,y0,y1,-l/2,l/2,'dark','Chassis',tr=1,tag='DreamCar',ua=dict(Title=title,TopSpeed=top,Wheelbase=wb))
def lights(b,w,zf,zr,yf,yr,s=.55):
    for q in(-1,1): b.box(q*w/2-q*.31,q*w/2-q*1.75,yf-s/2,yf+s/2,zf-.07,zf+.1,'neon_white','HeadLight',nc=1); b.box(q*w/2-q*.2,q*w/2-q*1.7,yr-s/2,yr+s/2,zr-.1,zr+.07,'neon_red','TailLight',nc=1)
    b.box(-.9,.9,yf-1.35,yf-.85,zf-.09,zf+.05,'whiteboard','Plate',nc=1); b.box(-.9,.9,yr-1.2,yr-.7,zr-.05,zr+.09,'whiteboard','Plate',nc=1)
CARS=dict(   # length, width, bonnet height, roof height, windscreen foot/top z, back glass top/foot z, seats rows, top speed, title
 saloon=(17,7.4,3.95,6.35,-3.2,-.9,3.6,6.0,(-.3,3.0),85,'City Saloon'), suv=(16.6,7.8,4.5,7.2,-3.9,-2.2,6.9,7.7,(-1,2.4),78,'Family Explorer'),
 sports=(16.6,7.6,3.45,5.75,-2.7,.1,2.9,6.4,(.9,),120,'Falcon Sport'), hatch=(13.6,7,3.95,6.4,-3.1,-1.4,4.6,6.0,(-.5,2.6),76,'Little Sparrow'), pickup=(18.4,7.8,4.4,7.0,-3.9,-2.1,2.6,3.0,(-.6,),80,'Desert Pickup'))
def car(b,kind='saloon',paint='paint_blue',seats='cognac',extra=None):
    L,W,HB,HR,wf,wt,gt,gf,rows,top,title=CARS[kind]; h=W/2; l=L/2; r=1.45 if kind in('suv','pickup') else 1.3; zf,zr=-l+2.9,l-3.0; a=r+.32; y0=r*.75; ym=2*r+.28; name={'taxi':'City Taxi','patrol':'Patrol Car','doctor':'Clinic Car'}.get(extra,title)
    with b.group('Car'):
        chassis(b,W-.3,L-.6,y0,3.3,name,top,zr-zf)
        b.box(-h+1.25,h-1.25,y0+.1,ym-.02,-l+.6,l-.6,'dark','Under',nc=1)
        for u,v in((-l+.35,zf-a),(zf+a,zr-a),(zr+a,l-.35)): b.box(-h,h,y0,ym,u,v,paint,'BodyLow',nc=1)
        b.box(-h+.1,h-.1,y0-.05,y0+.75,-l,-l+.45,'dark','Bumper',nc=1); b.box(-h+.1,h-.1,y0-.05,y0+.75,l-.45,l,'dark','Bumper',nc=1); b.box(-h+1.9,h-1.9,y0+.95,HB-.75,-l+.28,-l+.36,'dark','Grille',nc=1)
        b.box(-h,h,ym,HB-.35,-l+.35,l-.35,paint,'BodyMid',nc=1); b.box(-h+.12,h-.12,HB-.35,HB,-l+1.1,wf+.5,paint,'Bonnet',nc=1); b.wedge(-h+.12,h-.12,HB-.35,HB,-l+.35,-l+1.1,paint,'B','BonnetNose',nc=1)
        for s in(-1,1): b.box(s*h-s*.02,s*h+s*.03,ym+.02,ym+.1,-l+1.4,l-1.4,'dark','Line',nc=1)
        lights(b,W,-l+.35,l-.35,HB-.85,HB-.65)
        # cabin: glass, pillars, roof
        back=gf
        [b.box(s*h-s*.12,s*h-s*.5,HB-.35,HB,wf+.5,back,paint,'Shoulder',nc=1) for s in(-1,1)]
        if kind in('saloon','sports'): b.box(-h+.12,h-.12,HB-.35,HB-.02,back,l-.8,paint,'Boot',nc=1); b.wedge(-h+.12,h-.12,HB-.35,HB-.02,l-.8,l-.35,paint,'F','BootEnd',nc=1)
        ht=h-.75; b.box(-ht,ht,HR-.28,HR,wt,gt,paint,'Roof',nc=1)
        def sl(x0,x1,za,ya,zb,yb,t,st,n): b.slope(x0,x1,za,ya,zb,yb,t,st,n,nc=1)
        sl(-ht+.05,ht-.05,wf,HB-.05,wt,HR-.16,.12,'carglass','WindScreen'); sl(-ht+.05,ht-.05,gt,HR-.16,gf,HB-.05,.12,'carglass','BackGlass')
        for s in(-1,1):
            for za,ya,zb,yb in((wf,HB-.05,wt,HR-.14),(gt,HR-.14,gf,HB-.05)): sl(s*(ht-.05)-.16,s*(ht-.05)+.16,za,ya,zb,yb,.26,paint,'Pillar')
            zm=(wt+gt)/2+.2; b.box(s*(ht-.02)-.05,s*(ht-.02)+.05,HB-.02,HR-.28,wt+.02,gt-.02,'carglass','SideGlass',nc=1); b.box(s*(ht)-.08,s*(ht)+.08,HB-.02,HR-.28,zm-.15,zm+.15,paint,'Pillar',nc=1)
            b.wedge(s*(ht-.02)-.04,s*(ht-.02)+.04,HB-.02,HR-.3,wf+.35,wt+.02,'carglass','B','SideGlass',nc=1); b.wedge(s*(ht-.02)-.04,s*(ht-.02)+.04,HB-.02,HR-.3,gt-.02,gf-.25,'carglass','F','SideGlass',nc=1)
            b.box(s*(h+.02),s*(h+.62),HB+.12,HB+.62,wf+.75,wf+1.1,paint,'Mirror',nc=1)
            for z in((wt+zm)/2+.7,(zm+gt)/2+.7)[:1 if len(rows)<2 else 2]: b.box(s*(h),s*(h+.08),HB-.85,HB-.68,z-.4,z+.4,'paint_silver','Handle',nc=1)
        # inside
        b.box(-h+.5,h-.5,1.5,1.62,wf,gf-.4,'dark','CarFloor',nc=1); b.box(-h+.5,h-.5,2.3,HB-.05,wf+.05,wf+1.1,'dark','Dash',nc=1); yseat=2.15 if kind!='sports' else 1.75
        for i,z in enumerate(rows):
            for s in(-1,1): carseat(b,s*1.55,z,yseat,seats,i==0 and s<0)
        wheelhand(b,-1.55,yseat+1.35,rows[0]-1.75)
        for k,x,z in(('FL',-h+.45,zf),('FR',h-.45,zf),('RL',-h+.45,zr),('RR',h-.45,zr)): wheel(b,k,x,z,r)
        if kind=='pickup':
            b.box(-h+.12,h-.12,ym,ym+.15,gf+.3,l-.4,'dark','BedFloor',nc=1); [b.box(s*h,s*(h-.4),HB-.35,HB+.35,gf+.2,l-.35,paint,'BedSide',nc=1) for s in(-1,1)]; b.box(-h,h,HB-.35,HB+.35,l-.75,l-.35,paint,'TailGate',nc=1)
        if kind=='sports': b.box(-h+.4,h-.4,HB+.75,HB+.9,l-1.5,l-.6,paint,'Spoiler',nc=1); [b.box(s*2.2-.1,s*2.2+.1,HB-.05,HB+.75,l-1.2,l-.9,'dark','SpoilerLeg',nc=1) for s in(-1,1)]
        if kind=='suv': [b.box(s*(ht-.35)-.08,s*(ht-.35)+.08,HR,HR+.25,wt+.6,gt-.8,'paint_silver','RoofRail',nc=1) for s in(-1,1)]
        if extra=='taxi': b.box(-1.3,1.3,HR,HR+.75,.6,1.5,'neon_amber','TaxiSign',nc=1); b.sign(0,HR+.38,.59,2.4,.6,'TAXI',st='yellow',color='#2b2a2a',d=.04); [b.box(s*(h+.01),s*(h+.05),HB-1.2,HB-.9,wf+1,gf-1,'dark','TaxiStripe',nc=1) for s in(-1,1)]
        if extra=='patrol': b.box(-2,2,HR,HR+.2,.3,1.3,'dark','LightBar',nc=1); [b.box(s*.3,s*1.9,HR+.2,HR+.65,.35,1.25,('neon_red','neon_blue')[s>0],'Beacon',nc=1) for s in(-1,1)]; [b.box(s*(h+.01),s*(h+.05),HB-1.3,HB-.75,wf+.8,gf-.8,'blue','PatrolStripe',nc=1) for s in(-1,1)]
        if extra=='doctor': b.box(-.35,.35,HR,HR+.06,.2,2.6,'teal','Plus',nc=1); b.box(-1.2,1.2,HR,HR+.05,1.05,1.75,'teal','Plus',nc=1); b.box(-1,1,HR,HR+.5,-.5,.1,'neon_green','Beacon',nc=1)
def van(b,paint='paint_white',stripe='teal',text='FRESH BASKET',title='Delivery Van'):
    L,W,H=20,8.4,9.6; h=W/2; l=L/2; r=1.5; zf,zr=-l+3.2,l-3.6; a=r+.3
    with b.group('Car'):
        chassis(b,W-.3,L-.6,1.1,3.6,title,66,zr-zf); b.box(-h+1.3,h-1.3,1.16,3.2,-l+.6,l-.5,'dark','Under',nc=1)
        for u,v in((-l+.3,zf-a),(zf+a,zr-a),(zr+a,l-.2)): b.box(-h,h,1.1,3.3,u,v,paint,'BodyLow',nc=1)
        b.box(-h,h,3.3,4.6,-l+.3,-l+3.4,paint,'Nose',nc=1); b.wedge(-h,h,4.6,5.2,-l+.3,-l+2.2,paint,'B','NoseTop',nc=1); b.slope(-h+.3,h-.3,-l+1.9,5.05,-l+3.9,8.6,.14,'carglass','WindScreen',nc=1); [b.slope(s*(h-.17)-.17,s*(h-.17)+.17,-l+1.9,5.05,-l+3.9,8.6,.3,paint,'Pillar',nc=1) for s in(-1,1)]
        b.box(-h,h,3.3,H,-l+7,l-.2,paint,'Box',nc=1); b.box(-h,h,H-.95,H,-l+3.8,-l+7,paint,'Roof',nc=1)
        for s in(-1,1):
            b.box(s*(h-.1),s*h,3.3,5,-l+3.4,-l+7,paint,'Door',nc=1); b.box(s*(h-.14),s*(h-.06),5,H-.95,-l+3.9,-l+7,'carglass','SideGlass',nc=1); b.box(s*h,s*(h+.05),4.2,5,-l+7.4,l-.6,stripe,'Stripe',nc=1); b.box(s*(h+.02),s*(h+.7),5.1,6.2,-l+3.2,-l+3.6,'dark','Mirror',nc=1)
            with b.at(s*(h+.05),6.9,1.8,'R' if s>0 else 'L'): b.sign(0,0,0,9,1.8,text,st=stripe,color='#ffffff',d=.06)
        lights(b,W,-l+.3,l-.2,3.9,4.2); b.box(-.06,.06,3.5,9.2,l-.2,l-.12,'dark','DoorLine',nc=1); b.box(-h+.4,h-.4,1.9,2.05,-l+3,-l+7,'dark','CarFloor',nc=1); b.box(-h+.4,h-.4,3,5,-l+2.6,-l+3.5,'dark','Dash',nc=1)
        for s in(-1,1): carseat(b,s*1.9,-l+5.4,2.7,'char',s<0)
        wheelhand(b,-1.9,4.4,-l+3.9)
        for k,x,z in(('FL',-h+.5,zf),('FR',h-.5,zf),('RL',-h+.5,zr),('RR',h-.5,zr)): wheel(b,k,x,z,r)
def bus(b,paint='teal',title='City Bus'):
    """walk in through the open door on the right, sit anywhere, or drive it"""
    L,W,H=34,9.6,11; h=W/2; l=L/2; r=1.7; zf,zr=-l+5.6,l-7; a=r+.35
    with b.group('Car'):
        chassis(b,W-.4,L-.6,1.0,1.9,title,55,zr-zf); b.box(-h+1.4,h-1.4,1,1.75,-l+.5,l-.5,'dark','Under',nc=1)
        b.box(-h+.15,h-.15,1.75,1.95,-l+.3,l-.3,'rubber','BusFloor',nc=1)
        dz=(-l+1,-l+3.7)                                                    # doorway on the right
        for s in(-1,1):
            seg=[(-l+.2,zf-a),(zf+a,zr-a),(zr+a,l-.2)] if s<0 else [(-l+.2,dz[0]),(zf+a,zr-a),(zr+a,l-.2)]
            for u,v in seg: b.box(s*(h-.25),s*h,1,3.75,u,v,paint,'BodyLow',nc=1)
            b.box(s*(h-.25),s*h,3.75,4.6,-l+.2 if s<0 else dz[1],l-.2,paint,'BodyMid',nc=1); b.box(s*(h-.2),s*(h-.1),4.6,9,-l+.4 if s<0 else dz[1]+.05,l-.4,'carglass','SideGlass',nc=1); b.box(s*(h-.25),s*h,9,H,-l+.2,l-.2,paint,'BodyTop',nc=1)
            for i in range(6): z=dz[1]+.15+i*(l-.6-dz[1]-.15)/5; b.box(s*(h-.27),s*(h-.02),4.6,9,z-.15,z+.15,paint,'Pillar',nc=1)
            b.box(s*(h+.02),s*(h+.8),6,7.4,-l-.3,-l,'dark','Mirror',nc=1)
            with b.at(s*(h+.02),10,2,'R' if s>0 else 'L'): b.sign(0,0,0,14,1.3,'CITY BUS',st='whiteboard',color='#2f6f6d',d=.04)
        b.box(h-.25,h,3.75,4.6,-l+.2,dz[0],paint,'BodyMid',nc=1); b.box(-h+.04,h-.04,H-.2,H+.06,-l+.04,l-.04,'whiteboard','Roof',nc=1); b.box(-h+.25,h-.25,1,4.4,-l,-l+.25,paint,'Front',nc=1); b.box(-h+.25,h-.25,4.4,9,-l+.02,-l+.14,'carglass','WindScreen',nc=1); b.box(-h+.25,h-.25,9,H,-l,-l+.25,paint,'Front',nc=1); b.sign(0,10,-l,7,1.3,'1  OLD TOWN',st='black',color='#ffc24d',d=.06)
        b.box(-h+.25,h-.25,1,4.6,l-.25,l,paint,'Back',nc=1); b.box(-h+.25,h-.25,4.6,9,l-.14,l-.02,'carglass','BackGlass',nc=1); b.box(-h+.25,h-.25,9,H,l-.25,l,paint,'Back',nc=1); lights(b,W,-l,l,2.6,2.8)
        carseat(b,-2.6,-l+3.2,3,'char',True); wheelhand(b,-2.6,4.5,-l+1.5); b.box(-4.2,-1,1.95,3.7,-l+.3,-l+1.1,'dark','Dash',nc=1)
        for i in range(6):
            for s in(-1,1):
                for q in(0,1): x=s*(3.55-1.95*q); z=-l+8.4+3.9*i; b.box(x-.85,x+.85,1.95,3,z-.7,z+.7,'dark','SeatLeg',nc=1); b.box(x-.88,x+.88,3,3.2,z-.85,z+.85,'navy','Seat',seat=1,nc=1); b.box(x-.88,x+.88,3.2,5.6,z+.8,z+1,'navy','SeatBack',nc=1)
        for s in(-1,1): b.cyl(s*.9,8.6,1.5,.16,22,'yellow','z','HandRail',nc=1)
        for z in(-8,2,12): b.box(-1.2,1.2,H-.33,H-.25,z-.4,z+.4,'neon_white','BusLight',nc=1,**(dict(light=[16,.7]) if z==2 else {}))
        for k,x,z in(('FL',-h+.6,zf),('FR',h-.6,zf),('RL',-h+.6,zr),('RR',h-.6,zr)): wheel(b,k,x,z,r)
def fireengine(b):
    """big red fire engine with a ladder, bell and blue lamps"""
    L,W=24,8.8; h=W/2; l=L/2; r=1.7; zf,zr=-l+3.4,l-3.4; a=r+.3; c='paint_red'
    with b.group('Car'):
        chassis(b,W-.3,L-.4,1.2,3.8,'Fire Engine',72,zr-zf); b.box(-h+1.3,h-1.3,1.2,3.6,-l+.5,l-.4,'dark','Under',nc=1)
        for u,v in((-l,zf-a),(zf+a,zr-a-3.8),(zr+a,l)): b.box(-h,h,1.3,3.8,u,v,c,'BodyLow',nc=1)
        b.box(-h,h,3.8,4.7,-l,-l+7,c,'CabLow',nc=1); b.box(-h,h,8.2,8.9,-l,-l+7,c,'CabRoof',nc=1); b.box(-h+.3,h-.3,4.7,8.2,-l+.05,-l+.17,'carglass','WindScreen',nc=1); b.box(-h,h,3.8,8.9,-l+7,-l+7.4,c,'CabBack',nc=1)
        for s in(-1,1): b.box(s*(h-.12),s*(h-.04),4.7,8.2,-l+.3,-l+7,'carglass','SideGlass',nc=1); [b.box(s*(h-.3),s*h,4.7,8.2,z-.15,z+.15,c,'Pillar',nc=1) for z in(-l+.16,-l+3.6)]
        b.box(-h,h,3.8,8.6,-l+7.4,l,c,'Body',nc=1); [b.box(s*h,s*(h+.05),3.9,4.5,-l,l,'paint_white','Stripe',nc=1) for s in(-1,1)]; [b.box(s*h,s*(h+.1),4.9,8.1,-l+8+5.2*i,-l+12.7+5.2*i,'paint_silver','Shutter',nc=1) for s in(-1,1) for i in range(3)]
        for s in(-1,1): b.slope(s*1.1-.12,s*1.1+.12,-l+5.6,9.8,l+.6,11.2,.3,'paint_silver','LadderRail',nc=1); b.box(s*1.3-s*.7,s*1.3+s*1.7,8.9,9.6,-l+1.4,-l+2.4,'neon_blue','Beacon',nc=1)
        for i in range(9): b.box(-1,1,9.86+.145*i,10.02+.145*i,-l+6.6+2*i,-l+6.8+2*i,'paint_silver','LadderRung',nc=1)
        b.box(-1.6,1.6,8.6,9.6,-l+9,-l+9.6,'paint_silver','LadderRest',nc=1); b.box(-1.6,1.6,8.6,10.6,l-2,l-1.4,'paint_silver','LadderRest',nc=1); lights(b,W,-l,l,3.3,3.3)
        with b.at(0,6.4,l,'B'): b.sign(0,0,0,6,1.6,'FIRE',st=c,color='#ffffff',d=.06)
        b.box(-h+.4,h-.4,2.3,2.45,-l+.2,-l+7,'dark','CarFloor',nc=1); b.box(-h+.4,h-.4,3.4,4.62,-l+.3,-l+1.2,'dark','Dash',nc=1)
        for i,z in enumerate((-l+2.9,-l+5.4)):
            for s in(-1,1): carseat(b,s*2,z,3.1,'char',i==0 and s<0)
        wheelhand(b,-2,4.6,-l+1.5)
        for k,x,z in(('FL',-h+.55,zf),('FR',h-.55,zf),('RL',-h+.55,zr),('RR',h-.55,zr)): wheel(b,k,x,z,r)
        for s in(-1,1): b.cyl(s*(h-.55),r,zr-3.7,2*r,1,'tyre','x','Tyre',nc=1); b.cyl(s*(h-.02),r,zr-3.7,1.2*r,.08,'paint_silver','x','TyreHub',nc=1)
def show(b):
    b.box(-60,60,-1,0,-40,40,'asphalt','TestGround'); b.start=(0,-38)
    L=[lambda k:car(k,'saloon','paint_blue'),lambda k:car(k,'suv','paint_white','char'),lambda k:car(k,'sports','paint_red','char'),lambda k:car(k,'hatch','paint_yellow'),lambda k:car(k,'pickup','paint_green','char'),lambda k:car(k,'saloon','paint_yellow','char','taxi'),lambda k:car(k,'suv','paint_white','char','patrol'),lambda k:car(k,'hatch','paint_white','char','doctor')]
    for i,f in enumerate(L):
        with b.at(-44+12.4*i,0,-16): f(b)
    with b.at(-34,0,18): van(b)
    with b.at(-10,0,18): bus(b)
    with b.at(16,0,18): fireengine(b)
    with b.at(38,0,18,'B'): bus(b,'orange')
