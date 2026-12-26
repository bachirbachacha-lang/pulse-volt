"""python3 pictures.py [render] [city|bay] : the pictures for the owner -> ../pictures/*.jpg, ../DreamCity_AllInOne.jpg and ../DreamBay_AllInOne.jpg"""
import os,sys,subprocess,collections
from PIL import Image,ImageDraw,ImageFont
from shots import SHEET,SHEET2
sys.path.insert(0,'test')
OUT='/home/user/dream-city/'; F='/tmp/claude-0/s/049003155446/scratchpad/fonts/Montserrat.ttf'
def font(px,w=700):
    f=ImageFont.truetype(F,px)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def screens(kind):
    im=Image.new('RGB',(960,540),'#10131c')
    def put(f,x,y,w,h,box=None):
        a=Image.open(f'out/screens/{f}.png').convert('RGB'); a=a.crop(box) if box else a; k=min(w/a.width,h/a.height); a=a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS); im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
    if kind=='tv':
        # all ten shows, and two of the computer programs
        L=['tv_1_4','tv_2_21','tv_3_4','tv_4_21','tv_5_21','tv_6_4','tv_7_4','tv_8_21','tv_9_21','tv_10_4','pc_1_33s','pc_3_33s']
        for i,f in enumerate(L): put(f,8+(i%4)*238,64+(i//4)*142,230,134)
    else:
        # only the window of the game, without the empty screen around it
        B=(578,126,1984,1252)
        put('game_3',10,20,624,500,B); put('game_1',644,20,306,245,B); put('game_2',644,275,306,245,B)
    return im
def bay_screens():
    im=Image.new('RGB',(960,540),'#10131c')
    for f,x,y,w,h in(('trips_1',16,16,456,120),('trips_4',16,152,456,246),('radar_1',16,412,190,112),('bowl_1',488,16,456,186),('flights_3',488,218,300,204),('match_1',222,412,250,112),('laps_1',804,218,140,204),('flights_1',488,436,456,90)):
        a=Image.open(f'out/screens/{f}.png').convert('RGB'); k=min(w/a.width,h/a.height); a=a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS); im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
    return im
def picture(job): b,L=job; subprocess.run([sys.executable,'render.py',b,L,'960','540','36'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env=dict(os.environ,ONE='1')); print(b,L,flush=True)
def sheet(title,small,L,out,mark):
    W,H,T,C=800,450,56,4; R=-(-len(L)//C); top=150
    S=Image.new('RGB',(W*C+20*(C+1),top+R*(H+T+20)+20),'#f7f4ee'); d=ImageDraw.Draw(S); d.text((30,34),title,font=font(84,800),fill='#1d2a3d'); d.text((70+d.textlength(title,font=font(84,800)),66),small,font=font(38,500),fill='#6b7280')
    for i,(b,s,words) in enumerate(L):
        a=(bay_screens() if s=='bay' else screens(s)) if b=='screens' else Image.open(f'shots/{b}_{s}.png').convert('RGB')
        a.save(OUT+f"pictures/{mark}{i+1:02d} {words.replace(':','')}.jpg",quality=92); a=a.resize((W,H),Image.LANCZOS); x,y=20+(i%C)*(W+20),top+(i//C)*(H+T+20); S.paste(a,(x,y)); d.text((x+6,y+H+6),words,font=font(32,600),fill='#1d2a3d')
    S.save(OUT+out,quality=90); print(out,S.size,os.path.getsize(OUT+out)//1024,'KB')
if __name__=='__main__':
    L={'city':SHEET,'bay':SHEET2}; which=[k for k in L if k in sys.argv] or list(L)
    if 'render' in sys.argv:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(4) as ex: list(ex.map(picture,[(b,s) for k in which for b,s,_ in L[k] if b!='screens']))
    os.makedirs(OUT+'pictures',exist_ok=True); note='for Dream Builders. Computer pictures, not Roblox screenshots.'
    if 'city' in which: sheet('Dream City',note,SHEET,'DreamCity_AllInOne.jpg','City ')
    if 'bay' in which: sheet('Dream Bay',note,SHEET2,'DreamBay_AllInOne.jpg','Bay ')
