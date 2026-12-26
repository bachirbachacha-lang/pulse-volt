"""python3 test/draw.py tv [columns] : makes one picture sheet out of out/test/draw_tv.json. Only for looking at the screens without Roblox."""
import json, sys, math, os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageChops
F='/tmp/claude-0/s/049003155446/scratchpad/fonts/'; K=2
@lru_cache(None)
def font(name,px):
    n,wg=('SourceCodePro',500) if name=='Code' else ('Merriweather',400) if name=='Merriweather' else ('Montserrat',{'GothamBold':700,'GothamMedium':500,'GothamBlack':900,'Gotham':400}.get(name,600))
    f=ImageFont.truetype(F+n+'.ttf',max(1,int(px)))
    try:
        ax=f.get_variation_axes(); f.set_variation_by_axes([wg if (a.get('name') or b'') in(b'Weight','Weight') else a['default'] for a in ax])
    except Exception as e: pass
    return f
def wrapped(text,f,w,wrap):
    out=[]
    for line in text.split('\n'):
        if not wrap: out.append(line); continue
        cur=''
        for word in line.split(' '):
            t=(cur+' '+word) if cur else word
            if f.getlength(t)<=w or not cur: cur=t
            else: out.append(cur); cur=word
        out.append(cur)
    return out
def fit(o,w,h):
    if not o['scaled']: s=o['size']*K; f=font(o['font'],s*.82); return f,s,wrapped(o['text'],f,w,o['wrap'])
    lo,hi=int((o.get('least') or 1)*K),int(min(o['most'],100)*K); best=None
    while lo<=hi:
        m=(lo+hi)//2; f=font(o['font'],m*.82); L=wrapped(o['text'],f,w,o['wrap'])
        if len(L)*m<=h+1 and max(f.getlength(l) for l in L)<=w+.5: best=(f,m,L); lo=m+1
        else: hi=m-1
    if best: return best
    m=max(1,int((o.get('least') or 1)*K)); f=font(o['font'],m*.82); o['small']=1; return f,m,wrapped(o['text'],f,w,o['wrap'])
def over(im,layer): im.alpha_composite(layer)
def shape(size,box,r):
    m=Image.new('L',size,0); d=ImageDraw.Draw(m); x,y,w,h=box
    if w<=0 or h<=0: return m
    q=[x,y,x+w-1,y+h-1]
    if w<1.5 or h<1.5: d.rectangle([x,y,x+max(w,1)-1,y+max(h,1)-1],fill=255)
    elif r>0: d.rounded_rectangle(q,radius=min(r,w/2,h/2),fill=255)
    else: d.rectangle(q,fill=255)
    return m
small=[]
def paint(im,o,ox,oy,fade=1):
    x,y,w,h=[(v)*K for v in(o['x']-ox,o['y']-oy,o['w'],o['h'])]
    if o.get('r'):
        lay=Image.new('RGBA',im.size,(0,0,0,0)); body(lay,o,x,y,w,h,ox,oy,fade); lay=lay.rotate(-o['r'],resample=Image.BICUBIC,center=(x+w/2,y+h/2)); over(im,lay)
    else: body(im,o,x,y,w,h,ox,oy,fade)
def body(im,o,x,y,w,h,ox,oy,fade):
    if 'bg' in o and w>0 and h>0 and x<im.width and y<im.height and x+w>0 and y+h>0:
        a=(1-o['bt'])*fade
        if a>0.003 or o.get('stroke'):
            # work only in the part that is touched
            x0,y0,x1,y1=[int(v) for v in(max(0,x-8),max(0,y-8),min(im.width,x+w+9),min(im.height,y+h+9))]
            if x1>x0 and y1>y0:
                sz=(x1-x0,y1-y0); m=shape(sz,(x-x0,y-y0,w,h),o.get('round',0)*K)
                if a>0.003:
                    g=o.get('grad')
                    if g:
                        n=256; ln=Image.new('RGBA',(n,1)); ks=g['keys']; tr=g['tr'] or [[0,0],[1,0]]
                        def at(ks,u):
                            for p,q in zip(ks,ks[1:]):
                                if u<=q[0]+1e-9:
                                    v=(u-p[0])/max(1e-9,q[0]-p[0]); return [i+(j-i)*v for i,j in zip(p[1],q[1])] if isinstance(p[1],list) else p[1]+(q[1]-p[1])*v
                            return ks[-1][1]
                        for i in range(n):
                            c=at(ks,i/(n-1)); t=at(tr,i/(n-1)); ln.putpixel((i,0),tuple(int(v*b/255) for v,b in zip(c,o['bg']))+(int(255*(1-t)),))
                        W2=int(max(w,h)*1.5)+4; big=ln.resize((max(1,int(w)) if g['r']%180==0 else W2, max(1,int(h)) if g['r']%180==0 else W2))
                        if g['r']==90: gr=ln.rotate(-90,expand=True).resize((max(1,int(w+1)),max(1,int(h+1))))
                        elif g['r']%360==0: gr=ln.resize((max(1,int(w+1)),max(1,int(h+1))))
                        else: gr=big.rotate(-g['r'],resample=Image.BICUBIC); cx,cy=gr.width/2,gr.height/2; gr=gr.crop((int(cx-w/2),int(cy-h/2),int(cx-w/2)+int(w)+1,int(cy-h/2)+int(h)+1))
                        lay=Image.new('RGBA',sz,(0,0,0,0)); lay.paste(gr,(int(x-x0),int(y-y0)))
                        lay.putalpha(ImageChops.multiply(lay.getchannel('A'),m).point(lambda v:int(v*a)))
                    else: lay=Image.new('RGBA',sz,tuple(o['bg'])+(0,)); lay.putalpha(m.point(lambda v:int(v*a)))
                    im.alpha_composite(lay,(x0,y0))
                if o.get('stroke') and 'text' not in o:
                    t,c,tt=o['stroke'][:3]; lay=Image.new('RGBA',sz,(0,0,0,0)); q=[x-x0-t*K/2,y-y0-t*K/2,x-x0+w+t*K/2,y-y0+h+t*K/2]; ImageDraw.Draw(lay).rounded_rectangle(q,radius=o.get('round',0)*K+t*K/2,outline=tuple(c)+(int(255*(1-tt)),),width=max(1,int(t*K))); im.alpha_composite(lay,(x0,y0))
    if o.get('text') and w>2 and h>2 and o['tt']<1:
        f,s,L=fit(o,w,h)
        if s/K<7: small.append((o['text'][:30],round(s/K,1)))
        a=int(255*(1-o['tt'])*fade); th=len(L)*s; ty=y+{'Top':0,'Center':(h-th)/2,'Bottom':h-th}[o['ay']]
        d=Image.new('RGBA',im.size,(0,0,0,0)); D=ImageDraw.Draw(d)
        for i,l in enumerate(L):
            lw=f.getlength(l); tx=x+{'Left':0,'Center':(w-lw)/2,'Right':w-lw}[o['ax']]; st=o.get('stroke')
            D.text((tx,ty+i*s+s/2),l,font=f,fill=tuple(o['tc'])+(a,),anchor='lm',stroke_width=int(st[0]*K) if st else 0,stroke_fill=tuple(st[1])+(a,) if st else None)
        over(im,d)
    if o['k']:
        kids=sorted(o['k'],key=lambda c:c.get('z',1))
        if o.get('clip') or 'bg' not in o:
            lay=im.copy()
            for c in kids: paint(lay,c,ox,oy,fade)
            m=shape(im.size,(x,y,w,h),o.get('round',0)*K if o.get('clip') else 0); im.paste(lay,(0,0),m)
        else:
            for c in kids: paint(im,c,ox,oy,fade)
def draw(p):
    im=Image.new('RGBA',(int(p['w']*K),int(p['h']*K)),(38,60,84,255) if 'ui' in p['name'] or 'game' in p['name'] else (0,0,0,255)); paint(im,p['tree'],p['x'],p['y']); return im.convert('RGB')
if __name__=='__main__':
    what=sys.argv[1]; cols=int(sys.argv[2]) if len(sys.argv)>2 else 4; W=int(sys.argv[3]) if len(sys.argv)>3 else 480; pick=sys.argv[4] if len(sys.argv)>4 else ''
    P=[p for p in json.load(open(f'out/test/draw_{what}.json')) if pick in p['name']]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: ims=list(ex.map(draw,P))
    cells=[]
    for p,im in zip(P,ims):
        im=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS); c=Image.new('RGB',(W,im.height+22),(255,255,255)); c.paste(im,(0,22)); ImageDraw.Draw(c).text((4,3),p['name'],fill=(0,0,0),font=font('GothamBold',14)); cells.append(c)
    rows=[cells[i:i+cols] for i in range(0,len(cells),cols)]; H=sum(max(c.height for c in r)+8 for r in rows); S=Image.new('RGB',((W+8)*cols,H),(255,255,255)); y=0
    for r in rows:
        for i,c in enumerate(r): S.paste(c,(i*(W+8),y))
        y+=max(c.height for c in r)+8
    S.save(f'out/test/{what}{pick}.png'); print(S.size,len(cells))
