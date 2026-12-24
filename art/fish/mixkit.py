"""Mixed style for Merge Fish Farm (style C): chunky flat-faced head + thick shaped fins + few flat colours.
Uses the palette, export and camera code from fishkit. 1 unit = 1 stud, nose -Y, up +Z."""
from fishkit import *
SIDE=M(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))          # polygon (y,z), thickness along x

class Body(Loft):
    """stations (y, halfwidth, top, bottom, top cut, belly cut in, belly cut up). Cuts are in studs."""
    def ring(s,q):
        y,w,t,b,tc,bx,bz=q
        return [V(p) for p in ((-w+tc,y,t),(w-tc,y,t),(w,y,t-tc),(w,y,b+bz),(w-bx,y,b),(-w+bx,y,b),(-w,y,b+bz),(-w,y,t-tc))]

def slab(f,m,pts,t,col): f.plate(m,pts,t,col,z0=-t/2)
def tip(f,m,pts,t,col,c2,a,b):
    """thick fin whose part left of the line a->b has a second colour"""
    slab(f,m,clip(pts,b,a),t,col); slab(f,m,clip(pts,a,b),t,c2)
def mark(f,m,pts,col,h=.03): f.plate(m,pts,.1+h,col,z0=-.1)   # flat painted-on shape, standing h proud
def rect(w,h,x=0,y=0): return [(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]
def hexa(f,a,b,col):
    """solid between two 4-point ends"""
    f.add(list(a)+list(b),[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
def studs4(f,y,z,col,dx=.48,dy=.42,w=.46):
    for x in (-dx,dx):
        for yy in (y-dy,y+dy): f.box(M.Translation((x,yy,z)),w,w,.23,col,z0=-.05)
FRONT=lambda y,z,x=0: frame((x,y,z),(0,-1,0))

# ---------------------------------------------------------------- round 2: painted patches on any shape
# A colour can be '#hex' (soft square patches on big faces), '=#hex' (always one flat colour) or paint(p,n,i,j)->'#hex'
T=.3; PX=6; PAD=2
def noise(*a):
    h=2166136261
    for v in a: h=((h^(int(round(v*16))&0xffffffff))*16777619)&0xffffffff; h^=h>>13
    return ((h*1274126177)&0xffffffff)/2**32
def shade(h,k): return '#%02x%02x%02x'%tuple(max(0,min(255,round(c*255*k+(255*(k-1)*.35 if k>1 else 0)))) for c in rgb(h))
def soft(h,p,amt=.075): return (shade(h,1-amt),h,h,h,shade(h,1+amt))[int(noise(p.x,p.y,p.z,3)*5)]
def patch(h,amt=.075): return lambda p,n,i,j: soft(h,p,amt)
def teeth(f,line,z,down,col,w=.42,gap=.05,l=.42,m0=None):
    """even row of square teeth along half a jaw line (x>=0), mirrored"""
    seg=[(V(a),V(b)) for a,b in zip(line,line[1:])]; L=sum((b-a).length for a,b in seg); d=(w+gap)/2
    while d<L:
        r=d
        for a,b in seg:
            if r<=(b-a).length: break
            r-=(b-a).length
        t=(b-a).normalized(); q=a+t*r
        for s in (1,-1): f.box(M.Translation((s*q.x,q.y,z))@M.Rotation(s*math.atan2(t.y,t.x),4,'Z')@M.Rotation(math.pi if down else 0,4,'X'),w,.26,l,col,.78,z0=-.05)
        d+=w+gap
class Worm(Loft):
    """body that follows a path: stations (x, y, z, halfwidth, halfheight)"""
    def __init__(s,st):
        s.st=st; s.R=[]
        for i,q in enumerate(st):
            a,b=V(st[max(i-1,0)][:3]),V(st[min(i+1,len(st)-1)][:3]); t=(b-a).normalized(); r=V((t.y,-t.x,0)).normalized()*-1; u=V((0,0,1)); w,h=q[3:]; c=V(q[:3])
            s.R.append([c+r*x*w+u*y*h for x,y in ((-.62,1),(.62,1),(1,.62),(1,-.62),(.62,-1),(-.62,-1),(-1,-.62),(-1,.62))])
    def ring(s,q): return s.R[s.st.index(q)]

def finish_mix(f,outdir,scale=1):
    """palette and patches packed in one texture; painting costs no triangles"""
    import numpy as np
    os.makedirs(outdir,exist_ok=True); sets=((f.name,f.v,f.f,f.c),(f.name+'_Glow',f.gv,f.gf,f.gc)); rects=[]; flat={}; faces=[]
    for gl,(nm,vs,fs,cs) in enumerate(sets):
        bt=bmesh.new(); tv=[bt.verts.new(p) for p in vs]; tf=[bt.faces.new([tv[i] for i in q]) for q in fs]   # true outward directions
        if tf: bmesh.ops.recalc_face_normals(bt,faces=tf)
        for q,c,face in zip(fs,cs,tf):
            P=[vs[i] for i in q]; n=V((0,0,0))
            for a,b in zip(P,P[1:]+P[:1]): n+=a.cross(b)
            area=n.length/2; n=n.normalized() if area>1e-9 else V((0,0,1))
            if n.dot(face.normal)<0: n=-n
            if isinstance(c,str) and (gl or c[0]=='=' or area<.55):
                c=c.lstrip('='); 
                if c not in flat: flat[c]=dict(nx=1,ny=1,px=[[c]]); rects.append(flat[c])
                faces.append((gl,q,flat[c],None)); continue
            fn=patch(c) if isinstance(c,str) else c
            c0=sum(P,V((0,0,0)))/len(P)
            u=V((1,0,0)) if abs(n.z)>.75 else V((-n.y,n.x,0)); u=(u-n*u.dot(n)).normalized(); v=n.cross(u)
            if v.z<0 or (abs(v.z)<1e-3 and v.y<0): v=-v
            A=[(p.dot(u)/T,p.dot(v)/T) for p in P]; x0,y0=math.floor(min(a[0] for a in A)+1e-4),math.floor(min(a[1] for a in A)+1e-4)
            nx=max(1,math.ceil(max(a[0] for a in A)-x0-1e-4)); ny=max(1,math.ceil(max(a[1] for a in A)-y0-1e-4)); o=n*c0.dot(n)
            r=dict(nx=nx,ny=ny,px=[[fn(o+u*(x0+i+.5)*T+v*(y0+j+.5)*T,n,x0+i,y0+j) for i in range(nx)] for j in range(ny)]); rects.append(r)
            faces.append((gl,q,r,[(a-x0,b-y0) for a,b in A]))
        bt.free()
    for S in (256,512,1024):
        x=y=row=0; ok=True
        for r in sorted(rects,key=lambda r:(-r['ny'],-r['nx'])):
            w,h=r['nx']*PX+2*PAD,r['ny']*PX+2*PAD
            if x+w>S: x=0;y+=row;row=0
            if y+h>S: ok=False;break
            r['at']=(x,y); x+=w; row=max(row,h)
        if ok: break
    assert ok,'texture too small'
    A=np.ones((S,S,4),np.float32)
    for r in rects:
        q=np.array([[rgb(c) for c in l] for l in r['px']],np.float32).repeat(PX,0).repeat(PX,1); q=np.pad(q,((PAD,PAD),(PAD,PAD),(0,0)),'edge'); x,y=r['at']; A[y:y+q.shape[0],x:x+q.shape[1],:3]=q
    img=bpy.data.images.new(f.name+'_Texture',S,S); img.pixels=A.ravel().tolist(); img.filepath_raw=os.path.join(outdir,f.name+'_Texture.png'); img.file_format='PNG'; img.save()
    out=[]; rep=dict(texture=S); allv=[]
    for gl,(nm,vs,fs,cs) in enumerate(sets):
        if not vs: continue
        mat=bpy.data.materials.new(nm); mat.use_nodes=True; nt=mat.node_tree; bs=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=img
        nt.links.new(tx.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.55
        if gl: nt.links.new(tx.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.7; rep['glow_colours']=sorted(set(cs))
        bm=bmesh.new(); bv=[bm.verts.new(p*scale) for p in vs]; uv=bm.loops.layers.uv.new('UVMap')
        for g,q,r,a in faces:
            if g!=gl: continue
            fc=bm.faces.new([bv[i] for i in q]); x,y=r['at']
            for k,l in enumerate(fc.loops):
                if a: l[uv].uv=((x+PAD+a[k][0]*PX)/S,(y+PAD+a[k][1]*PX)/S)
                else: l[uv].uv=((x+PAD+PX/2+(k%2)*.6)/S,(y+PAD+PX/2+(k//2%2)*.6)/S)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.triangulate(bm,faces=bm.faces,ngon_method='EAR_CLIP')
        rep[nm]=dict(tris=len(bm.faces),nonmanifold=sum(not e.is_manifold for e in bm.edges),volume=round(bm.calc_volume(signed=True),2)); allv+=[v.co.copy() for v in bm.verts]
        me=bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free(); me.materials.append(mat); o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o); out.append(o)
    rep['size_x_up_len']=[round(max(p[i] for p in allv)-min(p[i] for p in allv),2) for i in (0,2,1)]; rep['belly_z']=round(min(p.z for p in allv),2)
    return out,rep
