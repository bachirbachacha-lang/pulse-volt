"""python3 pictures.py [render] : the pictures for the owner -> ../pictures/*.jpg and ../DreamCity_AllInOne.jpg"""
import os,sys,subprocess,collections
from PIL import Image,ImageDraw,ImageFont
from shots import SHEET
sys.path.insert(0,'test')
OUT='/home/user/dream-city/'; F='/tmp/claude-0/s/049003155446/scratchpad/fonts/Montserrat.ttf'
def font(px,w=700):
    f=ImageFont.truetype(F,px)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def screens(kind):
    if kind=='tv': L=[f'out/screens/tv_{i}_{t}.png' for i,t in((1,4),(2,21),(3,4),(4,21),(5,21),(7,4),(8,21),(9,21),(10,4))]; c,r=3,3
    else: L=['out/screens/game_1.png','out/screens/game_2.png','out/screens/game_3.png']; c,r=3,1
    im=Image.new('RGB',(960,540),'#10131c'); w=(960-10*(c+1))//c
    for i,f in enumerate(L):
        a=Image.open(f).convert('RGB'); h=int(a.height*w/a.width); h=min(h,(540-10*(r+1))//r); a=a.resize((int(a.width*h/a.height),h),Image.LANCZOS); x=10+(i%c)*(w+10)+(w-a.width)//2; y=(540-(r*h+10*(r-1)))//2+(i//c)*(h+10); im.paste(a,(x,y))
    return im
if __name__=='__main__':
    if 'render' in sys.argv:
        by=collections.OrderedDict()
        for b,s,_ in SHEET:
            if b!='screens': by.setdefault(b,[]).append(s)
        for b,L in by.items():
            subprocess.run([sys.executable,'render.py',b,','.join(L),'960','540','36'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); print(b,L,flush=True)
    os.makedirs(OUT+'pictures',exist_ok=True); W,H,T,C=800,450,56,4; n=len(SHEET); R=-(-n//C); top=150
    S=Image.new('RGB',(W*C+20*(C+1),top+R*(H+T+20)+20),'#f7f4ee'); d=ImageDraw.Draw(S); d.text((30,34),'Dream City',font=font(84,800),fill='#1d2a3d'); d.text((560,66),'for Dream Builders. Computer pictures, not Roblox screenshots.',font=font(38,500),fill='#6b7280')
    for i,(b,s,words) in enumerate(SHEET):
        a=screens(s) if b=='screens' else Image.open(f'shots/{b}_{s}.png').convert('RGB')
        a.save(OUT+f"pictures/{i+1:02d} {words.replace(':','')}.jpg",quality=92); a=a.resize((W,H),Image.LANCZOS); x,y=20+(i%C)*(W+20),top+(i//C)*(H+T+20); S.paste(a,(x,y)); d.text((x+6,y+H+6),words,font=font(32,600),fill='#1d2a3d')
    S.save(OUT+'DreamCity_AllInOne.jpg',quality=90); print(S.size,os.path.getsize(OUT+'DreamCity_AllInOne.jpg')//1024,'KB')
