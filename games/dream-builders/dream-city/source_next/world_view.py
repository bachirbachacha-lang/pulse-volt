"""python3 world_view.py : the huge world from above as a picture (out/world.png), with hills, colours, roads and names"""
import sys,numpy as np, world as w
from PIL import Image,ImageDraw,ImageFont
COL={0:(222,192,146),1:(196,156,112),2:(176,140,98),3:(118,150,74),4:(78,112,62),5:(128,120,110),6:(240,244,250),7:(188,112,74),8:(150,130,96),9:(150,112,74),10:(236,216,170),11:(96,150,170),12:(168,164,154)}
GROW={1:(52,84,52),2:(74,112,54),9:(222,190,92),10:(122,128,60),11:(116,140,72),13:(240,200,48),14:(168,136,204),15:(92,130,58),16:(112,160,70)}
def picture(H,k,zoom=2,labels=True,roads=(),pads=(),level=w.SEA,core=None,mix=None):
    z=np.asarray(H,float); gx=np.gradient(z,16,axis=0); gz=np.gradient(z,16,axis=1); L=np.array([-.55,.72,-.45]); L=L/np.linalg.norm(L); n=np.stack([-gx,np.ones_like(z),-gz],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); sh=np.clip((n@L),0,1)
    c=np.zeros(z.shape+(3,)); 
    for i,v in COL.items(): c[k==i]=v
    if mix is not None:
        for i,v in GROW.items(): c[mix==i]=v
    c=c*(.45+.75*sh[...,None]); wet=z<level; dp=np.clip((level-z)/11,0,1)[...,None]; c=np.where(wet[...,None],np.array([92,196,206])*(1-dp)+np.array([28,110,160])*dp,c)
    im=Image.fromarray(np.clip(c,0,255).astype(np.uint8).transpose(1,0,2)).resize((z.shape[0]*zoom,z.shape[1]*zoom),Image.BICUBIC); d=ImageDraw.Draw(im); T=lambda x,y:((x-w.W[0])/16*zoom,(y-w.W[2])/16*zoom)
    for n_,wd,P in roads: d.line([T(*p) for p in w.soft(P,40)],fill=(60,62,68),width=max(2,round(wd/16*zoom)))
    for p in pads: d.rectangle([*T(p[1],p[3]),*T(p[2],p[4])],outline=(200,40,40),width=2)
    if labels:
        for p in pads: d.text(T(p[1]+10,p[3]+10),p[0],fill=(160,0,0))
    d.rectangle([*T(-306,-594),*T(314,306)],outline=(0,0,0),width=2); d.rectangle([*T(314,-602),*T(906,442)],outline=(0,0,0),width=2); return im
if __name__=='__main__':
    q=np.load(sys.argv[1]); picture(q['H'],q['k'],2,True,w.ROADS,w.PADS).save(sys.argv[2])
