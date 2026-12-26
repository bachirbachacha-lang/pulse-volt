"""python3 render.py shot[,shot] [w h samples] : preview pictures from tower.json with Blender"""
import bpy, json, sys, math, numpy as np
from mathutils import Vector
import importlib
NAME=sys.argv[1]; sys.argv.pop(1); d=json.load(open(f'out/{NAME}.json')); ST=d['styles']
SH={ # eye, target, lens(mm), clip box (x0,x1,y0,y1,z0,z1) or None, mode
 'outside':((-150,34,-205),(4,74,0),27,None,'day'),
 'dusk':((-126,9,-184),(6,74,0),23,None,'dusk'),
 'lobby':((14,8,-33.5),(-32,7,-10),17,(-70,70,-4,29,-52,40),'in'),
 'lobby2':((-26,18,-7),(26,3,-26),16,(-70,70,-4,29,-52,40),'in'),
 'apt':((-1.5,35,-34),(-24,32,-18),16,(-70,2,27,42,-46,0),'in'),
 'aptbed':((-42.5,34.5,-13.5),(-52,31,-32),16,(-70,2,27,42,-46,0),'in'),
 'aptbath':((-45.2,34.6,-11.4),(-51.5,30.4,-5),14,(-70,2,27,42,-46,0),'in'),
 'aptrear':((-31,49,14),(-52,45,-2),16,(-70,2,41,56,-6,40),'in'),
 'sky':((-39,105,-13.5),(-6,101,-27),16,(-70,2,97,112,-46,40),'in'),
 'spa':((-29,104.5,34),(-6,101,26),15,(-70,2,97,112,20,40),'in'),
 'great':((-27,120,-8),(8,119,-30),16,(-60,60,111,141,-46,5),'in'),
 'gallery':((-19,133,-4),(6,120,-34),17,(-60,60,111,141,-46,5),'in'),
 'kitchen9':((-31.5,119,-11),(-52,114.5,4),16,(-60,-20,111,126,-20,7),'in'),
 'terrace':((-25,139,14),(-48,127,-22),17,(-70,70,100,152,-40,40),'day'),'terrace2':((-34,137,-33),(-46,126,22),15,(-70,70,100,152,-40,40),'day'),
 'cinema':((34,121,-33),(54,117,-20),16,(29,57,111,126,-37,-11),'in'),
 'gym':((-20,22,33),(-50,17,8),16,(-57,-16,13,28,3,37),'in'),
 'cut_apt':((0,150,-62),(0,29,-1),42,(-70,70,27,40.5,-46,40),'cut'),
 'cut_ph9':((0,235,-75),(0,113,-2),40,(-70,70,111,124.5,-46,40),'cut'),
 'cut_ph10':((0,250,-62),(0,127,-1),42,(-70,70,125,138.5,-46,40),'cut'),
 'cut_sky':((0,220,-75),(0,99,-2),40,(-70,70,97,110.5,-46,40),'cut'),
 'cut_lobby':((0,125,-85),(0,1,-4),40,(-70,70,-4,12.5,-52,40),'cut'),
 'cut_l2':((0,136,-75),(0,15,-2),40,(-70,70,13,26.5,-46,40),'cut'),
}
import shots as SHX
SH.update(SHX.S.get(NAME,{}))
def lin(h): return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(1,3,5))]
CUBE=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)]); CF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def cylm(n=20):
    v=[];f=[]
    for x in(-.5,.5):
        for i in range(n): a=2*math.pi*i/n; v.append((x,.5*math.cos(a),.5*math.sin(a)))
    for i in range(n): j=(i+1)%n; f.append((i,j,n+j,n+i))
    f+= [tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]; return np.array(v),f
def ballm(n=16,m=9):
    v=[(0,.5,0)];f=[]
    for k in range(1,m):
        t=math.pi*k/m
        for i in range(n): a=2*math.pi*i/n; v.append((.5*math.sin(t)*math.cos(a),.5*math.cos(t),.5*math.sin(t)*math.sin(a)))
    v.append((0,-.5,0)); L=len(v)-1
    for i in range(n):
        j=(i+1)%n; f.append((0,1+j,1+i)); f.append((L,1+(m-2)*n+i,1+(m-2)*n+j))
        for k in range(m-2): a=1+k*n; f.append((a+i,a+j,a+n+j,a+n+i))
    return np.array(v),f
WV=np.array([[-.5,-.5,-.5],[.5,-.5,-.5],[-.5,-.5,.5],[.5,-.5,.5],[-.5,.5,.5],[.5,.5,.5]]); WF=[(0,1,3,2),(2,3,5,4),(0,4,5,1),(0,2,4),(1,5,3)]
PR={'Block':(CUBE,CF),'Truss':(CUBE,CF),'Cylinder':cylm(),'Ball':ballm(),'Wedge':(WV,WF)}
def run(name,W,H,SA):
    eye,tgt,lens,clip,mode=SH[name]; bright={'room':.75,'film':1.4}.get(mode,0); mode='in' if bright else mode; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    by={}
    for p in d['parts']:
        if p.get('tr')==1: continue
        c=np.array(p['c']); 
        ex=np.abs(np.array(p['R']))@np.array(p['s'])/2 if mode=='in' else np.zeros(3)
        if clip and not(clip[0]<=c[0]+ex[0] and c[0]-ex[0]<=clip[1] and clip[2]<=c[1]<=clip[3] and clip[4]<=c[2]+ex[2] and c[2]-ex[2]<=clip[5]) : 
            if mode!='in' or p['path'].split('/')[0] not in('Site',): continue
        s=np.array(p['s'])
        if mode=="cut" and (c[1]-abs(np.array(p['R'])[1]@s)/2>clip[3]-3.5 or p['n'] in('CabinZone',) ): continue
        by.setdefault((p['st'],p['sh']),[]).append(p)
    mats={}
    def mat(st):
        if st in mats: return mats[st]
        q=ST[st]; m=bpy.data.materials.new(st); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; col=(*lin(q['hex']),1); b.inputs['Base Color'].default_value=col
        ro={'Metal':.3,'Glass':.05,'Marble':.18,'SmoothPlastic':.5,'Fabric':.95,'Carpet':1,'Wood':.45,'WoodPlanks':.4,'Granite':.35,'CeramicTiles':.25}.get(q['mat'],.85); b.inputs['Roughness'].default_value=ro
        if q['mat']=='Metal': b.inputs['Metallic'].default_value=1
        if st=='mirror': b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.02
        if q['mat']=='Neon': b.inputs['Emission Color'].default_value=col; b.inputs['Emission Strength'].default_value=5 if mode!='day' else 1.5
        if q['mat'] in('WoodPlanks','Brick','CeramicTiles','ClayRoofTiles','RoofShingles','Cobblestone'):
            t=n.nodes.new('ShaderNodeTexBrick'); g=n.nodes.new('ShaderNodeNewGeometry'); mp=n.nodes.new('ShaderNodeMapping'); 
            if q['mat']=='WoodPlanks': n.links.new(g.outputs['Position'],mp.inputs['Vector'])
            else:                                                 # lay the pattern on upright faces too
                sx=n.nodes.new('ShaderNodeSeparateXYZ'); cb=n.nodes.new('ShaderNodeCombineXYZ'); ad=n.nodes.new('ShaderNodeMath'); n.links.new(g.outputs['Position'],sx.inputs[0]); n.links.new(sx.outputs[0],ad.inputs[0]); n.links.new(sx.outputs[1],ad.inputs[1]); n.links.new(ad.outputs[0],cb.inputs[0]); n.links.new(sx.outputs[2],cb.inputs[1]); n.links.new(cb.outputs[0],mp.inputs['Vector'])
            n.links.new(mp.outputs['Vector'],t.inputs['Vector'])
            t.inputs['Scale'].default_value=1; BW,RH,MS={'WoodPlanks':(6,.8,.015),'Brick':(1.1,.4,.03),'CeramicTiles':(1,1,.03),'ClayRoofTiles':(.9,.7,.05),'RoofShingles':(1,.6,.04),'Cobblestone':(1.3,1,.08)}[q['mat']]; t.inputs['Brick Width'].default_value=BW; t.inputs['Row Height'].default_value=RH; t.inputs['Mortar Size'].default_value=MS; t.inputs['Color1'].default_value=col; t.inputs['Color2'].default_value=(*[c*.8 for c in col[:3]],1); t.inputs['Mortar'].default_value=(*[c*.45 for c in col[:3]],1); n.links.new(t.outputs['Color'],b.inputs['Base Color'])
        if q['tr']>0:
            t=n.nodes.new('ShaderNodeBsdfTransparent'); x=n.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=1-q['tr'] if st!='glass_ext' else .22; t.inputs[0].default_value=(*[.6+.4*c for c in col[:3]],1); o=n.nodes['Material Output']; n.links.new(t.outputs[0],x.inputs[1]); n.links.new(b.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0])
        mats[st]=m; return m
    for (st,sh),L in by.items():
        v0,f0=PR[sh]; V=[];F=[];o=0
        for p in L: R=np.array(p['R']); w=(v0*np.array(p['s']))@R.T+np.array(p['c']); V.append(np.column_stack([w[:,0],-w[:,2],w[:,1]])); F+=[tuple(i+o for i in f) for f in f0]; o+=len(v0)
        me=bpy.data.meshes.new(st+sh); me.from_pydata(np.concatenate(V).tolist(),[],F); me.materials.append(mat(st))
        if sh!='Block':
            for q in me.polygons: q.use_smooth=len(q.vertices)<=4
        ob=bpy.data.objects.new(st+sh,me); sc.collection.objects.link(ob)
    if mode=='in':                                                # lamps from the game, as small spheres
        for p in d['parts']:
            if 'light' in p:
                c=p['c']
                if clip[0]<=c[0]<=clip[1] and clip[2]<=c[1]<=clip[3] and clip[4]<=c[2]<=clip[5]:
                    l=bpy.data.lights.new('l','POINT'); l.energy=p['light'][0]**2*p['light'][1]*.9; l.color=(1,.86,.68); l.shadow_soft_size=.7; ob=bpy.data.objects.new('l',l); dn=.9 if c[1]%14>11 else 0; ob.location=(c[0],-c[2],c[1]-dn); sc.collection.objects.link(ob)
    for p in d['parts']:
        if 'text' in p and mode!='cut' and p['s'][0]>1.5:
            c=np.array(p['c'])
            if clip and not(clip[0]<=c[0]<=clip[1] and clip[2]<=c[1]<=clip[3] and clip[4]<=c[2]<=clip[5]): continue
            R=np.array(p['R']); t=bpy.data.curves.new('t','FONT'); t.body=p['text']; t.align_x='CENTER'; t.align_y='CENTER'; t.size=min(p['s'][1]*.9,p['s'][0]/len(p['text'])*1.35); m=bpy.data.materials.new('t'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(p['tc']),1); b.inputs['Emission Color'].default_value=(*lin(p['tc']),1); b.inputs['Emission Strength'].default_value=.8; t.materials.append(m)
            ob=bpy.data.objects.new('t',t); sc.collection.objects.link(ob); n=R@np.array([0,0,-1.]); pos=c+n*(p['s'][2]/2+.03); right=-(R@np.array([1.,0,0]))
            from mathutils import Matrix
            g=lambda v:Vector((v[0],-v[2],v[1])); X=g(right);Z=g(n);Y=Z.cross(X); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=g(pos); ob.matrix_world=M
    # screens that are switched on: the picture the game really draws there (see screens.py)
    import glob, os
    PIC={k:sorted(glob.glob(f'/home/user/dream-city/source/out/screens/{v}')) for k,v in dict(tv='tv_*.png',pc='pc_*.png',fish='fish_*.png',arcade='arcade_*.png',quiz='board_*.png',film1='film_1_*.png',film2='film_2_*.png',trips='trips_*.png',flights='flights_*.png',radar='radar_*.png',bowl='bowl_*.png',match='match_*.png',laps='laps_*.png').items()}; seen={}
    for p in d['parts']:
        u=p.get('use'); kind=(p.get('ua') or {}).get('Kind','tv') if u in('tv','screen') else None if u in('trips','flights','radar','bowl','match','laps') else u
        if kind=='cinema': kind='film%d'%(p['ua'].get('Film') or 1)
        if mode=='cut' or not PIC.get(kind) or p['n']=='Cabinet': continue
        c=np.array(p['c'])
        if clip and not(clip[0]<=c[0]<=clip[1] and clip[2]<=c[1]<=clip[3] and clip[4]<=c[2]<=clip[5]): continue
        if np.linalg.norm(c-np.array(eye))>220: continue
        R=np.array(p['R']); k=seen[kind]=seen.get(kind,int(abs(c[0]*3+c[2]))%7)+1; f=PIC[kind][(k*7)%len(PIC[kind])]
        if kind=='arcade': f=[q for q in PIC[kind] if q.endswith('_%d.png'%p['ua']['Game'])][0]
        if 'NewsStudio' in p['path']: f='/home/user/dream-city/source/out/screens/tv_1_21.png'  # the studio's own show (E changes the show)
        if kind in('trips','flights'): f=[q for q in PIC[kind] if q.endswith({'trips':'_4.png','flights':'_3.png'}[kind])==(p['s'][0]/p['s'][1]<2.4)][0]
        if kind=='quiz': f=PIC[kind][dict(English=1,Science=2,History=3,Music=4).get((p.get('ua') or {}).get('Subject'),0)]
        n=R@np.array([0,0,-1.]); right=-(R@np.array([1.,0,0])); up=R@np.array([0,1.,0]); pos=c+n*(p['s'][2]/2+.02); a,b=p['s'][0]/2,p['s'][1]/2
        V=[pos-right*a-up*b,pos+right*a-up*b,pos+right*a+up*b,pos-right*a+up*b]; me=bpy.data.meshes.new('screen'); me.from_pydata([(v[0],-v[2],v[1]) for v in V],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
        for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=q
        m=bpy.data.materials.new('screen'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=1.15; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(t.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],o.inputs[0]); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('screen',me))
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; 
    tc=w.node_tree.nodes.new('ShaderNodeTexCoord'); sp=w.node_tree.nodes.new('ShaderNodeSeparateXYZ'); rp=w.node_tree.nodes.new('ShaderNodeValToRGB'); w.node_tree.links.new(tc.outputs['Generated'],sp.inputs[0]); w.node_tree.links.new(sp.outputs['Z'],rp.inputs[0]); w.node_tree.links.new(rp.outputs[0],bg.inputs[0])
    lo,hi,k={'dusk':((.95,.55,.35,1),(.10,.16,.36,1),.55),'cut':((.9,.93,1,1),(.9,.93,1,1),.9)}.get(mode,((.80,.89,.98,1),(.25,.48,.85,1),1.0)); e=rp.color_ramp.elements; e[0].color=lo; e[1].color=hi; e[0].position=.0; e[1].position=.5; bg.inputs[1].default_value=k
    s=bpy.data.lights.new('s','SUN'); s.energy={'dusk':.5,'cut':2.2,'in':3}.get(mode,3.6); s.angle=.02 if mode!='cut' else .3; s.color=(1,.93,.82) if mode!='dusk' else (1,.6,.4); ob=bpy.data.objects.new('s',s); ob.rotation_euler=(Vector((.55,.75,-.75)) if mode!='cut' else Vector((.4,.5,-1.6))).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(ob)
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=2000; c.clip_start=.1; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; g=lambda v:Vector((v[0],-v[2],v[1])); co.location=g(eye); co.rotation_euler=(g(tgt)-g(eye)).to_track_quat('-Z','Y').to_euler()
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SA; cy.use_denoising=True; cy.max_bounces=6; cy.transparent_max_bounces=16; cy.diffuse_bounces=3; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4
    sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast' ; sc.view_settings.exposure=bright if bright else {'in':.1,'dusk':.6}.get(mode,0)
    if os.environ.get('ONE'): sc.render.threads_mode='FIXED'; sc.render.threads=1
    sc.render.filepath=f'/home/user/dream-city/source/shots/{NAME}_{name}.png'; bpy.ops.render.render(write_still=True)
a=sys.argv[1].split(','); W,H,SA=map(int,sys.argv[2:5]) if len(sys.argv)>4 else (640,360,12)
for n in a: run(n,W,H,SA)
