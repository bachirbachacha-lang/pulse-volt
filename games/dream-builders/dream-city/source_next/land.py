"""The land: python3 land.py reads out/city.json and writes out/land.json (which lawn cells get grass) and src/server/Lawns.luau (the same for the game).
The sums in dice, noise, height and beach are the ones of src/shared/Dunes.luau."""
import json, numpy as np
LOW=-.3; EDGE=(-1000,1030,-1200,900); CITY=(-306,314,-594,306); BAYR=(314,906,-602,442); FLAT=((-470,-120,74),); PONDS=((-500,-98,34,9.5),); TRACKS=((-302,-109,-410,-118,5),); BEACH=(904,1032,-1200,900); ISLES=((1560,360,86,40),(1240,420,48,20))
A=np.asarray
def dice(i,j):
    n=(i*73+j*179+100003)%4093; n=(n*n*7+n*131+37)%4093; n=(n*n*11+n*17+5)%4093; return n/4092
def smooth(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def noise(x,z):
    i=np.floor(x); j=np.floor(z); u=smooth(x-i); v=smooth(z-j); a,b,c,d=dice(i,j),dice(i+1,j),dice(i,j+1),dice(i+1,j+1); return (a+(b-a)*u)*(1-v)+(c+(d-c)*u)*v
def outside(r,x,z): dx=np.maximum(np.maximum(r[0]-x,0),x-r[1]); dz=np.maximum(np.maximum(r[2]-z,0),z-r[3]); return np.sqrt(dx*dx+dz*dz)
def toroad(x,z):
    """how far it is to the roads that leave the two cities: there are no rocky hills there"""
    w=np.where(x<0,abs(z-94+(306+x)*.16),1e9); s_=np.where(z>90,np.where(z<470,abs(x+435),abs(x+900-z)*.7),1e9); n=np.where(z<0,np.minimum(abs(x-126),abs(x-785)),1e9); return np.minimum(np.minimum(w,s_),n)
def height(x,z):
    """(height, kind) of the desert: 0 sand, 1 rock, 2 a track of hard earth"""
    x=A(x,float); z=A(z,float); far=np.minimum(outside(CITY,x,z),outside(BAYR,x,z)); op=smooth((far-6)/120)*smooth((896-x)/150)
    for fx,fz,r in FLAT: op=op*smooth((np.sqrt((x-fx)**2+(z-fz)**2)-r)/70)
    way=np.zeros(x.shape,bool); low=np.full(x.shape,LOW)
    for ax,az,cx,cz,r in TRACKS: ux,uz=cx-ax,cz-az; t=np.clip(((x-ax)*ux+(z-az)*uz)/(ux*ux+uz*uz),0,1); by=np.sqrt((x-ax-t*ux)**2+(z-az-t*uz)**2)-r; op=op*smooth(by/34); way=way|(by<0)
    for ax,az,r,dp in PONDS: low=low-dp*smooth((1-np.sqrt((x-ax)**2+(z-az)**2)/r)/.9)
    u,v=x*.87+z*.5,z*.87-x*.5; bend=26*noise(v/140+31,A(7.5)+0*v); a=1-abs(2*noise((u+bend)/118,v/300)-1); b=1-abs(2*noise((u+bend)/47+19,v/95+4)-1)
    sand=36*a*a*(.35+.65*noise(x/260+3,z/260+8))+7*b*b+1.6*noise(x/17,z/17)
    border=far+150*(noise(x/90+13,z/90+77)-.5)+60*(noise(x/31,z/31+5)-.5); hills=smooth((border-260)/110)*smooth((noise(x/165+50,z/165+20)-.5)/.09)*smooth((toroad(x,z)-80)/120); high=40+58*noise(x/110+5,z/110+60); w=high*hills/13; l=np.floor(w); rock=np.where(hills>0,13*(l+smooth((w-l-.55)/.45))+3*noise(x/21+9,z/21),0)
    return np.where(op<=0,low,LOW+op*(sand*(1-.8*hills)+rock)),np.where(way,2,(op*rock>3.5).astype(int))
def desert(x,z): return (x<BEACH[0])&~((x>-304)&(x<312)&(z>-592)&(z<304))&~((x>330)&(x<906)&(z>-600)&(z<440))&~((x>304)&(x<338)&(z>-116)&(z<-68))
def beach(x,z):
    x=A(x,float); z=A(z,float); w=.5*noise(x/13+70,z/19)+.35*noise(x/5,z/7+40); t=smooth((x-930)/18); return np.where(x<930,-.62+.18*w,-.62-(x-930)*.121+w*t+.18*w*(1-t))
LAKE=(-256,-192,168,220,-.8)
def lake(x,z):
    """(height, kind) in the pond of Sunset Park: 0 sand, 1 mud, 2 grass. The twin of Dunes.lake"""
    x=A(x,float); z=A(z,float); l=LAKE; dx=(x-(l[0]+l[1])/2)/((l[1]-l[0])/2-4); dz=(z-(l[2]+l[3])/2)/((l[3]-l[2])/2-4)
    far=np.sqrt(dx*dx+dz*dz)+.3*(noise(x/11+65,z/11+9)-.5)+.1*(noise(x/4.3+99,z/4.3)-.5); h=-.32-7.2*smooth((1-far)/.55); return h,np.where(h>-.62,2,np.where(h>-3.6,0,1))
def shore(a,y=-.9):
    """the place on the bank where the ground is y high, seen from the middle in direction a (radians)"""
    r=np.arange(2,40,.1); cx,cz=(LAKE[0]+LAKE[1])/2,(LAKE[2]+LAKE[3])/2; h=lake(cx+r*np.cos(a),cz+r*np.sin(a))[0]; k=int(np.argmax(h>y)); return float(cx+r[k]*np.cos(a)),float(cz+r[k]*np.sin(a))
def isle(q,x,z):
    x=A(x,float); z=A(z,float); far=np.sqrt((x-q[0])**2+(z-q[1])**2)/q[2]+.34*(noise(x/19+11,z/19+3)-.5)+.12*(noise(x/7,z/7)-.5); return -16+(q[3]+16)*smooth((1-far)/.62)+2.5*noise(x/9,z/9+30)
# ------------------------------------------------------------------ the lawns: cells of 4 x 4 studs
X0,Z0=-304,-600; NX,NZ=(908-X0)//4,(440-Z0)//4; K=4                      # K samples a stud
def is_lawn(p): return p['st']=='grass' and p['sh']=='Block' and abs(p['R'][1][1])>.999 and -.16<p['c'][1]+p['s'][1]/2<-.04 and p.get('nc')!=1
def lawns(P,X0=X0,Z0=Z0,NX=NX,NZ=NZ):
    n=lambda v:int(round(v*K)); W,H=NX*4*K,NZ*4*K; lawn=np.zeros((W,H),bool); over=np.zeros((W,H),bool); deep=np.zeros((W,H),bool)
    for p in P:
        R=np.abs(A(p['R'])); e=R@A(p['s'])/2; c=p['c']; lo=c[1]-e[1]; hi=c[1]+e[1]
        if lo>1.2 or hi<-12 or c[0]+e[0]<X0 or c[0]-e[0]>X0+NX*4 or c[2]+e[2]<Z0 or c[2]-e[2]>Z0+NZ*4: continue
        a,b_,q,r=[int(np.clip(n(v),0,m)) for v,m in((c[0]-e[0]-X0,W),(c[0]+e[0]-X0,W),(c[2]-e[2]-Z0,H),(c[2]+e[2]-Z0,H))]
        if is_lawn(p): lawn[a:b_,q:r]=True; continue
        if (e[0]<.5 or e[2]<.5) and hi>.4: continue                       # legs, posts and stems stand in the grass
        if p.get('nc') and lo>-.02 and hi>1 and p['sh']!='Block': continue                 # leaves and flowers
        if p.get('use')=='water' or hi<-.7 and lo<-1.6: deep[a:b_,q:r]=True; continue
        sl=np.s_[a:b_,q:r]
        if p['sh'] in('Cylinder','Ball','Oval') and abs(p['R'][1][0])>.9 or p['sh'] in('Ball','Oval'):                            # round things: only their round shape
            xs=(np.arange(a,b_)+.5)/K+X0-c[0]; zs=(np.arange(q,r)+.5)/K+Z0-c[2]; over[sl]|=(xs[:,None]/max(e[0],.01))**2+(zs[None]/max(e[2],.01))**2<1
        else: over[sl]=True
    cell=lambda m:m.reshape(NX,4*K,NZ,4*K).mean((1,3)); l,o,d=cell(lawn),cell(lawn&over),cell(deep&~lawn); any_=cell(over|deep|lawn)
    road=cell(~lawn&~over)                                              # nothing there at the height of the lawn: a road, a drive or the edge
    out=np.full((NX,NZ),0,int); out[(l>0)&(d<=0)&(road<=.02)]=1; out[(l>=.999)&(o<.012)]=2; return out,l
def main():
    d=json.load(open('out/city.json')); g,l=lawns(d['parts']); print('lawn cells with blades',int((g==2).sum()),'without',int((g==1).sum()),'lawn cells left as they are',int(((l>0)&(g==0)).sum()))
    json.dump(dict(cells=[''.join(map(str,r)) for r in g]),open('out/land.json','w'))
    # squares that stay as they are (a road or a pool begins in the middle of them): pieces of the flat lawn at the old height
    left=(l>0)&(g==0); E=[]
    for p in d['parts']:
        if not is_lawn(p): continue
        e=np.abs(A(p['R']))@A(p['s'])/2; c=p['c']; a,b,q,r=c[0]-e[0],c[0]+e[0],c[2]-e[2],c[2]+e[2]
        for i in range(max(0,int((a-X0)//4)),min(NX,int(np.ceil((b-X0)/4)))):
            j0=None
            for j in range(max(0,int((q-Z0)//4)),min(NZ,int(np.ceil((r-Z0)/4)))+1):
                on=j<NZ and j*4+Z0<r and left[i,j]
                if on and j0 is None: j0=j
                if not on and j0 is not None:
                    u,v,s,t=max(a,X0+4*i),min(b,X0+4*i+4),max(q,Z0+4*j0),min(r,Z0+4*j); j0=None
                    if v-u>.05 and t-s>.05: E.append([round(w,2) for w in(u,v,s,t)])
    print('flat edges',len(E))
    rows=[]
    for r in g:                                                          # one line for every row of cells: letter and how many times
        t='';i=0
        while i<len(r):
            j=i
            while j<len(r) and r[j]==r[i]: j+=1
            t+='.lg'[r[i]]+(str(j-i) if j-i>1 else ''); i=j
        rows.append(t)
    open('src/server/Lawns.luau','w').write('--!strict\n-- DREAM CITY: which squares of 4 by 4 studs are lawn. Made by land.py. g = grass with blades, l = short grass next to paths and walls, . = no lawn. The number is how often.\nreturn {\n\tx = %d,\n\tz = %d,\n\trows = {\n%s\n\t},\n\t-- pieces of flat lawn that stay: x from, x to, z from, z to\n\tedges = {\n%s\n\t},\n}\n'%(X0,Z0,'\n'.join(f'\t\t"{t}",' for t in rows),'\n'.join('\t\t{ %g, %g, %g, %g },'%tuple(e) for e in E)))
if __name__=='__main__': main()
