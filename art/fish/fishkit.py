"""Merge Fish Farm fish kit (Blender 5.2, headless). 1 unit = 1 stud.
Blender axes: nose -Y, up +Z. Pivot = body centre (0,0,0), belly at about z -1.5.
One mesh per fish + one <Name>_Glow mesh. Colour = shared-style palette PNG (one swatch per colour).
"""
import bpy, bmesh, math, os
from mathutils import Vector as V, Matrix as M

def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def frame(pos, normal, up=(0,0,1), spin=0):
    """matrix whose local +Z is `normal` and local +Y is as close to `up` as possible"""
    n=V(normal).normalized(); u=V(up); u=u-n*u.dot(n)
    if u.length<1e-4: u=V((0,-1,0)); u=u-n*u.dot(n)
    u.normalize(); r=u.cross(n)
    m=M((r,u,n)).transposed().to_4x4(); m.translation=V(pos)
    return m@M.Rotation(spin,4,'Z')

class Fish:
    def __init__(s,name): s.name=name; s.v=[]; s.f=[]; s.c=[]; s.gv=[]; s.gf=[]; s.gc=[]; s.glow=False
    def add(s,vs,fs,col,m=None):
        tv,tf,tc=(s.gv,s.gf,s.gc) if s.glow else (s.v,s.f,s.c)
        b=len(tv); tv+= [ (m@V(p) if m else V(p)) for p in vs]
        for i,f in enumerate(fs):
            tf.append([b+k for k in f]); tc.append(col[i] if isinstance(col,(list,tuple)) else col)
    # ---- primitives (local z = outward)
    def box(s,m,w,h,d,col,taper=1.0,z0=0):
        a,b=w/2,h/2;t=taper
        s.add([(-a,-b,z0),(a,-b,z0),(a,b,z0),(-a,b,z0),(-a*t,-b*t,z0+d),(a*t,-b*t,z0+d),(a*t,b*t,z0+d),(-a*t,b*t,z0+d)],
              [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col,m)
    def stud(s,m,w,col,h=.12):
        a=w/2;t=a*.78
        s.add([(-a,-a,-.03),(a,-a,-.03),(a,a,-.03),(-a,a,-.03),(-t,-t,h),(t,-t,h),(t,t,h),(-t,t,h)],
              [(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0)],col,m)
    def plate(s,m,pts,d,col,z0=0):
        """extruded polygon lying in local xy, rising along local z"""
        n=len(pts); s.add([(x,y,z0) for x,y in pts]+[(x,y,z0+d) for x,y in pts],
            [tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,m)
    def fin(s,m,pts,t,col,inset=.12,cuts=()):
        """bladed fin: full outline in the middle, faces pulled in so the rim is a clean angled edge.
        cuts = lines (a,b) where the fin continues in another piece: that edge stays flat so no notch shows"""
        n=len(pts); area=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n)); sg=1 if area>0 else -1; inn=[]
        def on(p,c): d=V(c[1])-V(c[0]); return abs(d.x*(p[1]-c[0][1])-d.y*(p[0]-c[0][0]))/d.length<1e-4
        def off(p,q): return 0 if any(on(p,c) and on(q,c) for c in cuts) else inset
        for i in range(n):
            p,a,b=V(pts[i]),V(pts[i-1]),V(pts[(i+1)%n]); e1=(p-a).normalized(); e2=(b-p).normalized()
            n1=V((-e1.y,e1.x))*sg; n2=V((-e2.y,e2.x))*sg; d1,d2=off(a,p),off(p,b); det=n1.x*n2.y-n1.y*n2.x
            x=V(((d1*n2.y-d2*n1.y)/det,(d2*n1.x-d1*n2.x)/det)) if abs(det)>.15 else (n1*d1+n2*d2)/2
            if x.length>inset*2.2: x*=inset*2.2/x.length
            inn.append(p+x)
        vs=[(p[0],p[1],0) for p in pts]+[(p[0],p[1],t/2) for p in inn]+[(p[0],p[1],-t/2) for p in inn]
        fs=[tuple(range(n,2*n)),tuple(range(3*n-1,2*n-1,-1))]
        for i in range(n):
            j=(i+1)%n; fs+=[(i,j,n+j,n+i),(j,i,2*n+i,2*n+j)]
        s.add(vs,fs,col,m)

class Loft:
    """body from 8-sided stations (y, halfwidth, top, bottom, cx, cz). cx/cz = how far corners are cut (0..1).
    panels: 0 top, 1 upper right cut, 2 right side, 3 lower right cut, 4 belly, 5,6,7 mirrored left"""
    def __init__(s,st): s.st=st
    def ring(s,q):
        y,w,t,b,cx,cz=q; h=(t-b); a=w*(1-cx); u=t-h*cz; l=b+h*cz
        return [V(p) for p in ((-a,y,t),(a,y,t),(w,y,u),(w,y,l),(a,y,b),(-a,y,b),(-w,y,l),(-w,y,u))]
    def at(s,y):
        for a,b in zip(s.st,s.st[1:]):
            if a[0]<=y<=b[0]:
                k=(y-a[0])/(b[0]-a[0]); return tuple(p+(q-p)*k for p,q in zip(a,b))
        raise ValueError(y)
    def surf(s,panel,y,t):
        """point + outward normal on a panel. t 0..1 across it"""
        e=.02; y0=min(max(y,s.st[0][0]+e),s.st[-1][0]-e)
        def P(yy,tt): r=s.ring(s.at(yy)); return r[panel].lerp(r[(panel+1)%8],tt)
        p=P(y0,t); du=P(y0,1)-P(y0,0); dy=P(y0+e/2,t)-P(y0-e/2,t); n=du.cross(dy).normalized()
        c=V((0,y0,(s.at(y0)[2]+s.at(y0)[3])/2))
        return p,(n if n.dot(p-c)>0 else -n)
    def build(s,f,col,front=None,back=None):
        R=[s.ring(q) for q in s.st]; n=len(R); vs=[p for r in R for p in r]; fs=[];cs=[]
        for i in range(n-1):
            for k in range(8):
                fs.append((i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k)); cs.append(col(i,k))
        fs+=[tuple(range(7,-1,-1)),tuple(range((n-1)*8,n*8))]; cs+=[front or col(0,2),back or col(n-2,2)]
        f.add(vs,fs,cs)
    def studs(s,f,panels,y0,y1,col,w=.36,pitch=.66,skip=None,margin=.16):
        n=max(1,round((y1-y0)/pitch)); 
        for k in panels:
            for i in range(n+1):
                y=y0+(y1-y0)*i/n; a,_=s.surf(k,y,0); b,_=s.surf(k,y,1); L=(b-a).length
                m=int((L-2*margin-w)/pitch)+1 if L>w+2*margin else 0
                for j in range(m):
                    t=.5+(j-(m-1)/2)*pitch/L; p,nn=s.surf(k,y,t)
                    if skip and skip(p): continue
                    # keep off the crease between two stations
                    c=col(p,k) if callable(col) else col
                    up=(b-a).normalized() 
                    f.stud(frame(p,nn,up),w,c)

def clip(pts,a,b):
    """keep the part of a polygon on the left of the line a->b"""
    side=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]); out=[]
    for p,q in zip(pts,pts[1:]+pts[:1]):
        sp,sq=side(p),side(q)
        if sp>=0: out.append(p)
        if sp*sq<0: t=sp/(sp-sq); out.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    return out
def tipped(f,m,pts,t,col,tip,a,b,inset=.13,cuts=()):
    """fin with a second colour beyond the line a->b (kept on its left)"""
    c=((a,b),)+tuple(cuts); f.fin(m,clip(pts,b,a),t,col,inset,c); f.fin(m,clip(pts,a,b),t,tip,inset,c)

def both(fn):
    fn(1); fn(-1)

def star(r,n=5,k=.48,rot=math.pi/2): return [((r if i%2==0 else r*k)*math.cos(rot+i*math.pi/n),(r if i%2==0 else r*k)*math.sin(rot+i*math.pi/n)) for i in range(2*n)]
def ngon(r,n,rot=0): return [(r*math.cos(rot+i*2*math.pi/n),r*math.sin(rot+i*2*math.pi/n)) for i in range(n)]

def ring(f,m,R,w,h,col,seg=16):
    """flat square-section ring around local z"""
    vs=[];fs=[]
    for i in range(seg):
        a=i*2*math.pi/seg+math.pi/seg;c,s_=math.cos(a),math.sin(a)
        for r,z in ((R-w/2,-h/2),(R+w/2,-h/2),(R+w/2,h/2),(R-w/2,h/2)): vs.append((r*c,r*s_,z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(4): fs.append((i*4+k,i*4+(k+1)%4,j*4+(k+1)%4,j*4+k))
    f.add(vs,fs,col,m)

# ---------------------------------------------------------------- finish
def finish(f,outdir):
    os.makedirs(outdir,exist_ok=True)
    cols=[]; [cols.append(c) for c in f.c+f.gc if c not in cols]
    n=max(4,math.ceil(math.sqrt(len(cols)))); px=16; S=64
    while n*px>S: S*=2
    img=bpy.data.images.new(f.name+'_Palette',S,S); buf=[1.0]*(S*S*4)
    for i,c in enumerate(cols):
        r=rgb(c);x0,y0=(i%n)*px,(i//n)*px
        for y in range(y0,y0+px):
            for x in range(x0,x0+px): buf[(y*S+x)*4:(y*S+x)*4+3]=r
    img.pixels=buf; img.filepath_raw=os.path.join(outdir,f.name+'_Palette.png'); img.file_format='PNG'; img.save()
    mat=bpy.data.materials.new(f.name); mat.use_nodes=True; nt=mat.node_tree
    b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Closest'
    nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45
    gm=mat.copy(); gm.name=f.name+'_Glow'; g=gm.node_tree; gb=next(x for x in g.nodes if x.type=='BSDF_PRINCIPLED'); gt=next(x for x in g.nodes if x.type=='TEX_IMAGE')
    g.links.new(gt.outputs[0],gb.inputs['Emission Color']); gb.inputs['Emission Strength'].default_value=.6
    out=[]; rep={}
    for nm,vs,fs,cs,mt in ((f.name,f.v,f.f,f.c,mat),(f.name+'_Glow',f.gv,f.gf,f.gc,gm)):
        if not vs: continue
        bm=bmesh.new(); bv=[bm.verts.new(p) for p in vs]; uv=bm.loops.layers.uv.new('UVMap'); lay=bm.faces.layers.int.new('c')
        for q,c in zip(fs,cs): fc=bm.faces.new([bv[i] for i in q]); fc[lay]=cols.index(c)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.triangulate(bm,faces=bm.faces,ngon_method='EAR_CLIP')
        for fc in bm.faces:
            i=fc[lay]; u=((i%n)*px+px/2)/S; w=((i//n)*px+px/2)/S
            for k,l in enumerate(fc.loops): l[uv].uv=(u+(.02,-.02,0)[k],w+(-.02,-.02,.02)[k])
        rep[nm]=dict(tris=len(bm.faces),nonmanifold=sum(not e.is_manifold for e in bm.edges),volume=round(bm.calc_volume(signed=True),2))
        me=bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free(); me.materials.append(mt)
        o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o); out.append(o)
    P=f.v+f.gv; rep['size_x_up_len']=[round(max(p[i] for p in P)-min(p[i] for p in P),2) for i in (0,2,1)]
    rep['belly_z']=round(min(p.z for p in P),2); rep['colours']=len(cols)
    return out,rep

def export(objs,path):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]
    bpy.ops.export_scene.fbx(filepath=path+'.fbx',use_selection=True,object_types={'MESH'},global_scale=1.0,apply_unit_scale=True,
        apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Z',axis_up='Y',bake_space_transform=True,use_mesh_modifiers=True,mesh_smooth_type='FACE',
        use_triangles=True,colors_type='NONE',add_leaf_bones=False,bake_anim=False,path_mode='COPY',embed_textures=True)

# ---------------------------------------------------------------- pictures
def stage():
    sc=bpy.context.scene; sc.unit_settings.system='NONE'; sc.render.engine='BLENDER_EEVEE'; sc.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; bg=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND')
    lp=w.node_tree.nodes.new('ShaderNodeLightPath'); mx=w.node_tree.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    lin=lambda h:tuple(c**2.2 for c in rgb(h))+(1,)
    mx.inputs[6].default_value=tuple(c*.95 for c in lin('#dbe8ff')[:3])+(1,); mx.inputs[7].default_value=lin('#c8e0f5')
    w.node_tree.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.node_tree.links.new(mx.outputs[2],bg.inputs['Color'])
    for d,e,c in (((-.5,.55,-1),2.7,(1,.97,.92)),((.8,-.9,-.35),1.0,(.75,.86,1))):
        l=bpy.data.lights.new('L','SUN'); l.energy=e; l.color=c; l.angle=.12; o=bpy.data.objects.new('L',l); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    cd=bpy.data.cameras.new('C'); c=bpy.data.objects.new('C',cd); sc.collection.objects.link(c); sc.camera=c; return c
VIEWS=dict(front=(0,-1,.08),side=(-1,0,.04),rear=(.35,1,.3),threeq=(-.8,-1,.35),game=(-.45,-.75,.75))
def shot(cam,path,d,size=700,target=(0,.1,.55),dist=16,fov=30):
    d=V(d).normalized(); cam.location=V(target)+d*dist; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); cam.data.angle=math.radians(fov)
    r=bpy.context.scene.render; r.resolution_x=r.resolution_y=size; r.filepath=path; r.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
