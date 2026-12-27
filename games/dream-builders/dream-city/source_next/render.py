"""python3 render.py building shot[,shot] [w h samples] : preview pictures with Blender. Colours and materials are the ones in the Roblox file (see mats.py). They are not screenshots of Roblox."""
import bpy, json, sys, math, os, glob, warnings, numpy as np
warnings.filterwarnings('ignore')
from mathutils import Vector, Matrix
import shots as SHX, geo, mats
NAME=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.environ.get('SCENE') or f'{HERE}/out/{NAME}.json'
SH=dict(SHX.S.get(NAME,{})); FONT=f'{HERE}/out/font.ttf'
def lin(h): return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(1,3,5))]
LOOK={ # mode: sun strength, sun colour, sun direction (as the light travels, Roblox axes), sky strength, exposure, haze (per stud, colour, strength)
 'day':(5.2,(1,.93,.82),(.55,-.62,-.62),.135,.12,(1/4200,(.66,.79,.94),.95)),
 'dusk':(1.3,(1,.50,.26),(.62,-.20,-.62),.05,.75,(1/2400,(.80,.52,.42),.32)),
 'night':(.05,(.6,.7,1),(.5,-.8,-.4),.004,1.5,(1/2500,(.03,.05,.10),.4)),
 'in':(4.2,(1,.93,.82),(.55,-.62,-.62),.09,.35,None),'cut':(2.2,(1,.97,.92),(.4,-1.6,-.5),.1,0,None)}
LOOK['room']=(*LOOK['in'][:4],.95,None); LOOK['film']=(*LOOK['in'][:4],1.5,None)
def seen_ones():
    """the buildings that can be in the picture (with a little room around it, for shadows)"""
    ix=json.load(open(f'{HERE}/out/parts/index.json')); out=set()
    for n in sys.argv[2].split(','):
        eye,tgt,lens,clip,mode=SH[n]; e=np.array(eye,float); f=np.array(tgt,float)-e; f/=np.linalg.norm(f); W,H=(map(int,sys.argv[3:5]) if len(sys.argv)>5 else (640,360)); half=math.atan(math.hypot(18,18*H/W)/lens)+.06
        for g,(lo,hi,k) in ix['index'].items():
            lo,hi=np.array(lo),np.array(hi); c=(lo+hi)/2; rad=np.linalg.norm(hi-lo)/2; near=np.linalg.norm(np.maximum(np.maximum(lo-e,e-hi),0)); v=c-e; L=np.linalg.norm(v)
            if near<260 or math.acos(max(-1,min(1,float(v@f)/max(L,.01))))-math.asin(min(1,rad/max(L,rad+.001)))<half: out.add(g)
    d=dict(styles=ix['styles'],parts=[]); [d['parts'].extend(json.load(open(f'{HERE}/out/parts/{g}.json'))) for g in sorted(out)]; return d
def load():
    d=seen_ones() if NAME=='city' and not os.environ.get('SCENE') and os.path.exists(f'{HERE}/out/parts/index.json') else json.load(open(SRC)); ST=d.get('styles',{}); P=[]
    if NAME=='city' and os.path.exists(f'{HERE}/out/traffic.json'): import roads; roads.drive_in(d['parts'])
    if NAME=='city' and not os.environ.get('NOLAND'):
        import land
        d['parts']=[p for p in d['parts'] if p['n']!='PondLid']+[dict(c=[q[0],-8.05,q[1]],s=[2*q[2],8,2*q[2]],R=[[1,0,0],[0,1,0],[0,0,1]],st='water',sh='Block',n='PondWater',path='Pond') for q in land.PONDS]
    for p in d['parts']:
        if p.get('tr')==1: continue
        q=ST.get(p.get('st')) or {}; lv=(p.get('ua') or {}).get('Level')
        if lv is not None: t=p['c'][1]+p['s'][1]/2-lv; p['s']=[p['s'][0],p['s'][1]-t,p['s'][2]]; p['c']=[p['c'][0],p['c'][1]-t/2,p['c'][2]]          # the water stands lower than its basin
        p['_h']=p.get('hx') or q.get('hex'); p['_m']=p.get('mat') or q.get('mat'); p['_t']=p.get('tr',q.get('tr',0)) or 0; p['_r']=q.get('refl',0)
        P.append(p)
    return d,P
D,PARTS=load()
WATER=('sea','water_deep','water','water_clear')
def sky(mode):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; s=mats.T(w.node_tree); bg=s.n['Background']; look=LOOK[mode]; d=look[2]; el=math.atan2(-d[1],math.hypot(d[0],d[2]))
    t=s.node('TexSky',sky_type='MULTIPLE_SCATTERING'); t.sun_disc=False; t.sun_elevation=max(el,.02) if mode!='night' else -.2; t.sun_rotation=math.atan2(-d[0],d[2]); t.air_density=1.; t.aerosol_density=.8 if mode!='dusk' else 2.; t.ozone_density=2.2
    g=s.node('TexCoord').outputs['Generated']; x=s.node('SeparateXYZ'); s.l.new(g,x.inputs[0]); up=s.math('MAXIMUM',x.outputs[2],.012); y=s.node('CombineXYZ'); s.l.new(s.math('DIVIDE',x.outputs[0],s.math('ADD',up,.13)),y.inputs[0]); s.l.new(s.math('DIVIDE',x.outputs[1],s.math('ADD',up,.13)),y.inputs[1])
    a=s.noise(y.outputs[0],.62,9,.56,.25); big=s.noise(y.outputs[0],.21,3); c=s.ramp(s.math('ADD',a,s.math('MULTIPLY',s.math('SUBTRACT',big,.5),.55)),.535,.70); c=s.math('MULTIPLY',c,s.ramp(x.outputs[2],.015,.10)); lit=s.ramp(a,.52,.80,1.,.74)
    white={'dusk':(11,6.6,5.2,1),'night':(.1,.12,.2,1)}.get(mode,(12.5,12.8,13.4,1)); v=s.node('CombineColor'); [s.l.new(lit,v.inputs[i]) for i in range(3)]; cl=s.mix(1.,white,v.outputs[0],'MULTIPLY')
    low={'dusk':(2.2,1.5,1.6,1),'night':(.02,.03,.06,1)}.get(mode,(4.6,4.9,5.2,1)); s.l.new(s.mix(s.ramp(x.outputs[2],-.004,.004),low,s.mix(s.math('MULTIPLY',c,.88),t.outputs[0],cl)),bg.inputs[0]); bg.inputs[1].default_value=look[3]
def ext(p): return np.abs(np.array(p['R']))@np.array(p['s'])/2
def run(name,W,H,SA):
    eye,tgt,lens,clip,mode=SH[name]; inside=mode in('in','room','film'); base='in' if inside else mode; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; look=LOOK[mode]; eye_=np.array(eye,float); fw=np.array(tgt,float)-eye_; fw/=np.linalg.norm(fw); px=36/lens/W   # how big one pixel is, one stud away
    half=math.atan(math.hypot(18,18*H/W)/lens)+.12; by={}; M={}; ALL=PARTS
    if NAME=='city' and not inside and mode!='cut' and not os.environ.get('NOLAND'):          # the huge world: its ground, its plants, and the sea
        import land_view, kit; ST={**{k:v for k,v in kit.STY.items()},**D.get('styles',{})}
        more=land_view.world(sc,eye_,fw,half,lambda mt,st='':M.setdefault((mt,0,0,st),mats.make(mt,0,0,mode,look[5],st)),geo,lin,tuple(map(int,os.environ.get('REACH','120,340,760').split(','))))
        I=[[1,0,0],[0,1,0],[0,0,1]]; more+=[dict(c=[(x0+x1)/2,-4.5,(z0+z1)/2],s=[x1-x0,1,z1-z0],R=I,st='sea',sh='Block',n='Sea',path='Sea') for x0,x1,z0,z1 in((906,3584,-4096,4096),(-4608,-304,-4096,4096),(-304,906,-4096,-600),(-304,906,440,4096))]
        for p in more: q=ST[p['st']]; p['_h']=p.get('hx') or q['hex']; p['_m']=p.get('mat') or q['mat']; p['_t']=p.get('tr',q.get('tr',0)) or 0; p['_r']=q.get('refl',0)
        ALL=PARTS+more
    for p in ALL:
        c=np.array(p['c']); e=ext(p) if inside else 0
        if clip:
            if inside: ok=clip[0]<=c[0]+e[0] and c[0]-e[0]<=clip[1] and clip[2]<=c[1]<=clip[3] and clip[4]<=c[2]+e[2] and c[2]-e[2]<=clip[5] or p['path'].split('/')[0]=='Site'
            else: ok=clip[0]<=c[0]<=clip[1] and clip[2]<=c[1]<=clip[3] and clip[4]<=c[2]<=clip[5]
            if not ok: continue
        if mode=='cut' and (c[1]+ext(p)[1]*-1>clip[3]-3.5 or p['n']=='CabinZone'): continue
        v=c-eye_; r=max(p['s'])*.87; dist=max(np.linalg.norm(v)-r,.1)
        if max(p['s'])/dist<px*.9 and p['_m']!='Neon': continue                              # smaller than a pixel
        if dist>170 and not inside and math.acos(max(-1,min(1,float(v@fw)/max(np.linalg.norm(v),.01))))-math.asin(min(1,r/max(np.linalg.norm(v),r+.001)))>half: continue   # behind the camera
        sh='Ball' if p['sh']=='Oval' else p['sh']; q=0
        if sh in('Cylinder','Ball'): z=max(sorted(p['s'])[1:]) if sh=='Ball' else p['s'][1]; z=z/dist/px; q=10 if z<9 else 16 if z<40 else 28 if z<140 else 56
        by.setdefault((p['_m'],p['_t'],p['_r'],p['st'] if p.get('st') in WATER else '',sh,q),[]).append(p)
    rg=np.random.default_rng(4)
    for (mt,tr,rf,st,sh,q),L in by.items():
        k=(mt,tr,rf,st)
        if k not in M: M[k]=mats.make(mt,tr,rf,mode if not inside else 'in',look[5],st)
        C=np.array([p['c'] for p in L],float); S=np.array([p['s'] for p in L],float); R=np.array([p['R'] for p in L],float); col=np.array([lin(p['_h']) for p in L])
        S=S+rg.random((len(L),1))*.006                                                       # two faces on exactly one plane would be black
        if sh=='Cylinder' and not L[0].get('mesh'): S=np.column_stack([S[:,0],np.minimum(S[:,1],S[:,2]),np.minimum(S[:,1],S[:,2])])
        me=geo.mesh(mt+sh,sh,q,C,S,R,col,rg.random(len(L))); me.materials.append(M[k]); sc.collection.objects.link(bpy.data.objects.new(mt+sh,me))
    see=lambda p,far=1e9:(not clip or (clip[0]<=p['c'][0]<=clip[1] and clip[2]<=p['c'][1]<=clip[3] and clip[4]<=p['c'][2]<=clip[5])) and np.linalg.norm(np.array(p['c'])-eye_)<far
    lampy=inside or mode in('dusk','night')
    if lampy:                                              # the lamps of the game
        N=[p for p in PARTS if 'light' in p and see(p,1e9 if inside else 190)]; N.sort(key=lambda p:np.linalg.norm(np.array(p['c'])-eye_))
        for p in N[:90]:
            c=p['c']; l=bpy.data.lights.new('l','POINT'); l.energy=p['light'][0]**2*p['light'][1]*(.9 if inside else 1.5); l.color=(1,.86,.68) if 'white' in p.get('st','') or not p.get('st','').startswith('neon') else tuple(lin(p['_h'])); l.shadow_soft_size=.7; ob=bpy.data.objects.new('l',l); dn=.9 if p['n'] in('Downlight',) else 0; ob.location=(c[0],-c[2],c[1]-dn); sc.collection.objects.link(ob)
    font=bpy.data.fonts.load(FONT) if os.path.exists(FONT) else None
    for p in PARTS:
        if 'text' in p and mode!='cut' and see(p):
            c=np.array(p['c']); R=np.array(p['R']); n=R@np.array([0,0,-1.]); lines=p['text'].split('\n'); size=min(p['s'][1]*.8/len(lines),p['s'][0]*.94/max(len(q) for q in lines)*1.5)
            if n@(eye_-c)<0 or size/np.linalg.norm(c-eye_)<px*3: continue
            t=bpy.data.curves.new('t','FONT'); t.body=p['text']; t.align_x='CENTER'; t.align_y='CENTER'; t.size=size; m=bpy.data.materials.new('t'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(p['tc']),1); b.inputs['Emission Color'].default_value=(*lin(p['tc']),1); b.inputs['Emission Strength'].default_value=.25 if mode=='day' else .9; t.materials.append(m)
            if font: t.font=font
            ob=bpy.data.objects.new('t',t); sc.collection.objects.link(ob); pos=c+n*(p['s'][2]/2+.03); right=-(R@np.array([1.,0,0])); g=lambda v:Vector((v[0],-v[2],v[1])); X=g(right);Z=g(n);Y=Z.cross(X); T_=Matrix((X,Y,Z)).transposed().to_4x4(); T_.translation=g(pos); ob.matrix_world=T_
            bpy.context.view_layer.update(); w_=ob.dimensions.x
            if w_>p['s'][0]*.95: t.size*=p['s'][0]*.95/w_
    # screens that are switched on: the picture the game really draws there (see screens.py)
    PIC={k:sorted(glob.glob(f'{HERE}/out/screens/{v}')) for k,v in dict(tv='tv_*.png',pc='pc_*.png',fish='fish_*.png',arcade='arcade_*.png',quiz='board_*.png',film1='film_1_*.png',film2='film_2_*.png',trips='trips_*.png',flights='flights_*.png',radar='radar_*.png',bowl='bowl_*.png',match='match_*.png',laps='laps_*.png').items()}; seen={}
    for p in PARTS:
        u=p.get('use'); kind=(p.get('ua') or {}).get('Kind','tv') if u in('tv','screen') else None if u in('trips','flights','radar','bowl','match','laps') else u
        if kind=='cinema': kind='film%d'%(p['ua'].get('Film') or 1)
        if mode=='cut' or not PIC.get(kind) or p['n']=='Cabinet' or not see(p,220): continue
        c=np.array(p['c']); R=np.array(p['R']); k=seen[kind]=seen.get(kind,int(abs(c[0]*3+c[2]))%7)+1; f=PIC[kind][(k*7)%len(PIC[kind])]
        if kind=='arcade': f=[q for q in PIC[kind] if q.endswith('_%d.png'%p['ua']['Game'])][0]
        if 'NewsStudio' in p['path']: f=f'{HERE}/out/screens/tv_1_21.png'                                           # the studio's own show (E changes the show)
        if kind in('trips','flights'): f=[q for q in PIC[kind] if q.endswith({'trips':'_4.png','flights':'_3.png'}[kind])==(p['s'][0]/p['s'][1]<2.4)][0]
        if kind=='quiz': f=PIC[kind][dict(English=1,Science=2,History=3,Music=4).get((p.get('ua') or {}).get('Subject'),0)]
        n=R@np.array([0,0,-1.]); right=-(R@np.array([1.,0,0])); up=R@np.array([0,1.,0]); pos=c+n*(p['s'][2]/2+.02); a,b=p['s'][0]/2,p['s'][1]/2
        V=[pos-right*a-up*b,pos+right*a-up*b,pos+right*a+up*b,pos-right*a+up*b]; me=bpy.data.meshes.new('screen'); me.from_pydata([(v[0],-v[2],v[1]) for v in V],[],[(0,1,2,3)]); uv=me.uv_layers.new()
        for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=q
        m=bpy.data.materials.new('screen'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=1.15; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(t.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],o.inputs[0]); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('screen',me))
    if not inside and mode!='cut':
        if not os.environ.get('NOLAND'): import land_view; land_view.add(sc,PARTS,eye_,fw,half,px,clip,lambda mt,st='':M.setdefault((mt,0,0,st),mats.make(mt,0,0,mode,look[5],st)),geo,lin,NAME)
    sky(mode if mode in('day','dusk','night') else 'day'); sc.world.node_tree.nodes['Background'].inputs[1].default_value=look[3]
    d=look[2]; s=bpy.data.lights.new('s','SUN'); s.energy=look[0]; s.angle=.012 if mode!='cut' else .3; s.color=look[1]; ob=bpy.data.objects.new('s',s); ob.rotation_euler=Vector((d[0],-d[2],d[1])).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(ob)
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=16000; c.clip_start=.1; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; g=lambda v:Vector((v[0],-v[2],v[1])); co.location=g(eye); co.rotation_euler=(g(tgt)-g(eye)).to_track_quat('-Z','Y').to_euler()
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SA; cy.use_denoising=True; cy.max_bounces=6; cy.transparent_max_bounces=16; cy.diffuse_bounces=3; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4
    sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=look[4]
    if os.environ.get('ONE'): sc.render.threads_mode='FIXED'; sc.render.threads=1
    sc.render.filepath=os.environ.get('PIC') or f'{HERE}/shots/{NAME}_{name}.png'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=sys.argv[2].split(','); W,H,SA=map(int,sys.argv[3:6]) if len(sys.argv)>5 else (640,360,16)
    for n in a: run(n,W,H,SA)
