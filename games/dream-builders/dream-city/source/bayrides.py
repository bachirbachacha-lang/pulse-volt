"""Everything of Dream Bay that travels a long way by itself: Sky Train, Dream Air plane, island boat, dolphins, gulls, camels. World coordinates.
Each one has a TripCentre (where the route starts) and TripCar models with a TripBase that looks where it travels. The scripts do the moving."""
from bayprops import *
import trip
from craft import tseat,crewman,plane,tourboat,dolphin,gull,heli
from train import traincar, ROUTE as RAIL, STOPS, Z as RAILZ, H as RAILH
r45=lambda cx,cz,r,a,b,n:[(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cz+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
# --- routes in the world: x,y,z,speed[,wait]
GATE=(640,-.1,270)
AIR=[(640,0,270,0,24),(560,0,270,22),(440,0,270,24)]+[(x,0,z,17) for x,z in r45(410,312,42,-90,-270,4)]+[(480,0,354,40),(740,0,354,98),(800,3,354,102),(870,18,354,104),(970,50,354,104),(1110,100,350,104),(1270,142,325,104),(1420,165,240,104),(1500,176,90,104),(1510,182,-100,104),(1450,188,-310,104),(1310,194,-490,104),(1080,200,-600,104),(800,206,-620,104),(500,212,-560,104),(200,218,-470,104),(-90,222,-410,104),(-310,214,-300,104),(-430,196,-110,104),(-450,170,100,104),(-370,138,270,104),(-210,102,346,102),(-30,66,354,100),(140,36,354,98),(290,14,354,94),(385,2.6,354,90),(430,0,354,86),(735,0,354,20)]+[(x,0,z,15) for x,z in r45(752,312,42,90,-90,4)]+[(690,0,270,18)]
SAY='3:Welcome aboard Dream Air! Sit back, we leave soon.|26:Here we go! Look out of the window.|50:Below us: the sea, the lighthouse and Treasure Island.|64:Dream Bay is on your left.|78:And there is Dream City with the Dream Tower!|100:We land in a moment.|118:Welcome back! Jump to get off.'
SEAT=(1120,-4,-114)
BOAT=[(1120,0,-114,0,14),(1168,0,-126,13),(1232,0,-190,26),(1318,0,-330,30),(1330,0,-480,30),(1345,0,-610,28),(1430,0,-672,28),(1518,0,-590,28),(1540,0,-430,30),(1590,0,-200,32),(1640,0,40,32),(1672,0,280,32),(1650,0,430,28),(1555,0,480,28),(1440,0,430,30),(1370,0,270,32),(1310,0,80,32),(1290,0,-90,28),(1235,0,-178,22),(1136,0,-206,16),(1060,0,-198,12),(1026,0,-168,9),(1036,0,-134,8),(1064,0,-119,8),(1094,0,-114.4,8)]
BSAY='3:Welcome on the Sea Star! We go to the islands.|24:Can you see the dolphins?|36:Treasure Island! Come back with your own boat to visit it.|74:Look back: the whole city, seen from the sea.|126:We are nearly back at the pier.'
DOLPHIN=[]
for i in range(6):
    a=2*math.pi*i/6; a2=a+math.pi/6; DOLPHIN+= [(1300+62*math.cos(a),-6.8,-214+46*math.sin(a),24),(1300+62*math.cos(a2),1.6,-214+46*math.sin(a2),24)]
GULLS=[(1010,34,-60,20),(1080,40,-150,20),(1156,46,-140,20),(1158,38,-24,20),(1080,32,20,20)]
def centre(b,x,y,z,path,**ua): b.at;
def start(b,at,P,sea=False,**ua):
    with b.at(*at): b.spot(-.2,.2,0,.4,-.2,.2,'TripCentre',use='trip',ua=dict(Path=trip.text([(round(p[0]-at[0],2),round(p[1]-(at[1] if sea else 0),2),round(p[2]-at[2],2),*p[3:]) for p in P]),**ua))
PAD=(846,.5,275)
HELI=[(846,.5,275,0,16),(846,18,275,9),(836,36,262,16),(770,64,246,30),(670,88,204,40),(560,104,122,40),(500,112,40,38),(488,114,-30,38),(500,110,-120,40),(546,102,-230,40),(596,98,-340,40),(650,94,-450,40),(740,86,-540,40),(850,76,-555,40),(948,66,-480,40),(985,58,-350,40),(1008,54,-215,40),(1080,68,-190,40),(1180,92,-186,38),(1276,100,-130,36),(1290,98,-40,38),(1230,90,40,40),(1120,74,90,40),(1010,60,130,38),(936,50,190,34),(898,42,236,24),(880,34,268,15),(862,27,280,10),(848,21,277,8),(846,12,275,7)]
HSAY='3:Welcome to the Sky Tour! Up we go in a moment.|32:Look, the Sky Needle!|44:Under us: the stadium.|57:The beach is full of people today.|68:Hello, lighthouse!|86:Back to the helipad. Jump to get off.'
def rides(b):
    b.start=(640,250)
    with b.group('SkyTrain'):
        at=(STOPS[0][0],RAILH,RAILZ); start(b,at,[(p[0]+at[0],p[1],p[2]+at[2],*p[3:]) for p in RAIL],Back=True,Title='Sky Train',Names='|'.join(n for _,n in STOPS),Vehicle='train')
        for i,e in((0,-1),(1,0),(2,1)):
            with b.at(at[0]+24-24*i,at[1],at[2],'R'): traincar(b,e,('aqua','coral','aqua')[i])
    with b.group('DreamPlane'):
        start(b,GATE,AIR,Loop=True,Title='Dream Air',Names='Dream Bay Airport',Say=SAY,Bank=75,Vehicle='plane')
        with b.at(*GATE,'L'): plane(b)
    with b.group('SkyTour'):
        start(b,PAD,HELI,sea=True,Loop=True,Title='Sky Tour',Names='Helipad',Say=HSAY,Flat=True,Bank=9,Vehicle='heli')
        T=trip.Trip(HELI,loop=True); d=T.soft(0)
        with b.at(*PAD,turn=math.degrees(math.atan2(-d[0],-d[2]))): heli(b)
    with b.group('TourBoat'):
        start(b,SEAT,BOAT,Loop=True,Title='Sea Star',Names='The Pier',Say=BSAY,Bank=-6,Vehicle='boat')
        with b.at(*SEAT,'R'): tourboat(b)
    for n,P,K,mk in(('Dolphins',DOLPHIN,3,dolphin),('Gulls',GULLS,4,gull)):
        T=trip.Trip(P,loop=True)
        with b.group(n):
            p=P[0]; at=(round(p[0],2),p[1],round(p[2],2)); S=9 if n=='Dolphins' else round(T.length/K,2); start(b,at,P,sea=True,Loop=True,Vehicle='animal',Bank=0 if n=='Dolphins' else 40,Spread=S)
            for i in range(K):                                                             # every one at its own place along the route
                q=T.at(-S*i); d=T.flat(-S*i); o=(i-(K-1)/2)*4.2 if n=='Dolphins' else 0
                with b.at(q[0]+o*d[2],q[1]+(0 if n=='Dolphins' else 2.5*(i%2)),q[2]-o*d[0],turn=math.degrees(math.atan2(-d[0],-d[2]))): mk(b,i)
