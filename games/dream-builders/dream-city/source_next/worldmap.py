"""python3 worldmap.py : the huge world from straight above, with every building, road and field where it stands, and the names -> ../HugeWorld_Map.jpg"""
import json,sys,numpy as np,world as w,world_view as v
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pictures import font
Z=4; PX=16/Z                                                                    # one picture point is 4 studs
q=np.load('out/world.npz'); W=json.load(open('out/world.json'))
im=v.picture(q['H'],q['kind'],Z,False,[(r['name'],r['w'],[(p[0],p[2]) for p in r['P']]) for r in W['roads']],[],mix=q['mix'])
C=json.load(open('out/city.json')); st=C['styles']; T=lambda x,z:((x-w.W[0])/PX,(z-w.W[2])/PX)
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in(0,2,4))
S=4; big=im.resize((im.width*2,im.height*2),Image.BICUBIC); d=ImageDraw.Draw(big); PX/=2
P=[]
for p in C['parts']:
    s=p['s']; 
    if max(s[0],s[2])<2.4 and s[1]<4 or p.get('tr',0) and p['tr']>.6: continue
    a=st.get(p['st']); 
    if not a or p['b'] in('Horizon',) or (p.get('ua') or {}).get('Ground') in('desert','beach'): continue
    hx=p.get('hx') or a['hex']; R=p['R']; hy=sum(abs(R[1][i])*s[i] for i in range(3))/2; P.append((p['c'][1]+hy,p,hx))
P.sort(key=lambda t:t[0]); print(len(P),'parts drawn')

for y,p,hx in P:
    s=p['s']; R=p['R']; c=p['c']
    if p['sh'] in('Cylinder','Ball','Oval'):
        ex=sum(abs(R[0][i])*s[i] for i in range(3))/2; ez=sum(abs(R[2][i])*s[i] for i in range(3))/2; x0,z0=T(c[0]-ex,c[2]-ez); x1,z1=T(c[0]+ex,c[2]+ez); box=[x0,z0,x1,z1]; k=1
    else:
        up=max(range(3),key=lambda i:abs(R[1][i])); i,j=[t for t in range(3) if t!=up]; hi=[R[0][i]*s[i]/2,R[2][i]*s[i]/2]; hj=[R[0][j]*s[j]/2,R[2][j]*s[j]/2]; box=[T(c[0]+a*hi[0]+b*hj[0],c[2]+a*hi[1]+b*hj[1]) for a,b in((1,1),(1,-1),(-1,-1),(-1,1))]; k=0
    f=tuple(min(255,int(t*(.82+.18*min(1,max(0,y)/60)))) for t in rgb(hx))
    (d.ellipse if k else d.polygon)(box,fill=f)
im=big.resize(im.size,Image.LANCZOS); d=ImageDraw.Draw(im)
N=[('Dream City',-40,-690,46),('Dream Bay',650,500,46),('Skyline City',150,-2180,54),('Amber Souq',480,1000,46),('Dream Port',800,1950,40),('Dream Speedway',-1310,930,44),('Wonder Park',-330,1985,38),('Sunny Farm',-1500,1480,34),('Green Valley',-2290,2170,44),
('Dream Peak',-2830,-2930,46),('Snow Village',-2600,-1690,38),('Star Hill',-825,-2420,34),('Blue Lake',-1600,-1400,38),('Red Canyon',-2760,-600,46),('Canyon Bridge',-2330,90,30),('Grape Hill',-2860,1320,36),('Palm Island',2250,1850,46),('Desert Camp',-560,-265,30),
('Gas station',-930,-10,24),('Gas station',-1480,-2060,24),('Gas station',-520,1210,24),('Lighthouse',1290,-20,26),('Boardwalk',1240,150,26),('Treasure Island',1420,-660,26)]
for t,x,z,s in N:
    f=font(s,800); L=d.textlength(t,font=f); a,b=T2=((x-w.W[0])/(16/Z)-L/2,(z-w.W[2])/(16/Z)-s*.6); d.text((a,b),t,font=f,fill='white',stroke_width=max(2,s//11),stroke_fill='#1d2a3d')
top=110; O=Image.new('RGB',(im.width,im.height+top),'#f7f4ee'); O.paste(im,(0,top)); d=ImageDraw.Draw(O); d.text((28,18),'The huge world',font=font(64,800),fill='#1d2a3d'); d.text((60+d.textlength('The huge world',font=font(64,800)),44),'8,192 x 8,192 studs. Computer picture from above, version 3.',font=font(30,500),fill='#6b7280')
O.save('../HugeWorld_Map.jpg',quality=88); print(O.size)
