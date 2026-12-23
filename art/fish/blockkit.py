"""Block style for Merge Fish Farm (style B). Plain boxes, each face painted in small square patches.
1 unit = 1 stud, nose -Y, up +Z. One textured mesh per fish + one single-colour <Name>_Glow mesh (Neon in Roblox)."""
from fishkit import *
T=.25; PX=6; PAD=2                       # patch size in studs, pixels per patch, texture padding
FACES=dict(front=((1,0,0),(0,0,1),(0,-1,0)),back=((-1,0,0),(0,0,1),(0,1,0)),right=((0,1,0),(0,0,1),(1,0,0)),
           left=((0,-1,0),(0,0,1),(-1,0,0)),top=((1,0,0),(0,1,0),(0,0,1)),bottom=((1,0,0),(0,-1,0),(0,0,-1)))
def noise(*a):
    h=2166136261
    for v in a: h=((h^(int(round(v*16))&0xffffffff))*16777619)&0xffffffff; h^=h>>13
    return ((h*1274126177)&0xffffffff)/2**32
def shade(h,k): return '#%02x%02x%02x'%tuple(max(0,min(255,round(c*255*k+(255*(k-1)*.35 if k>1 else 0)))) for c in rgb(h))
def flat(h,amt=.07):
    """one colour in three close shades, in soft square patches"""
    S=(shade(h,1-amt),h,h,h,shade(h,1+amt))
    return lambda p,face,i,j,nx,ny: S[int(noise(p.x,p.y,p.z,3)*5)]
def art(rows,key,face,base):
    """pixel picture on one face (rows top to bottom), base paint elsewhere. '.' = base"""
    faces=face if isinstance(face,(list,tuple)) else (face,)
    def f(p,fc,i,j,nx,ny):
        if fc in faces and j<len(rows) and i<len(rows[j]) and rows[j][i]!='.': return key[rows[j][i]]
        return base(p,fc,i,j,nx,ny)
    return f

class Block:
    def __init__(s,name,scale=1): s.name=name; s.b=[]; s.scale=scale
    def box(s,x,y,z,paint,m=None,t=T,glow=False):
        """x,y,z are (min,max) ranges. m = extra tilt matrix in fish space"""
        s.b.append(dict(lo=V((x[0],y[0],z[0])),hi=V((x[1],y[1],z[1])),paint=flat(paint) if isinstance(paint,str) and not glow else paint,m=m,t=t,glow=glow))
    def pair(s,x,y,z,paint,m=None,**k):
        """the same box on both sides. m(side) gives the tilt; paint may be (right,left)"""
        for sd in (1,-1):
            s.box(x if sd>0 else (-x[1],-x[0]),y,z,paint[0 if sd>0 else 1] if isinstance(paint,tuple) else paint,m(sd) if m else None,**k)
def tilt(pivot,axis,deg): return M.Translation(pivot)@M.Rotation(math.radians(deg),4,axis)@M.Translation(-V(pivot))

def clashes(f):
    """same-direction faces of two untilted boxes lying in one plane would flicker"""
    out=[]; B=[b for b in f.b if b['m'] is None]
    for i,a in enumerate(B):
        for c in B[i+1:]:
            for k in range(3):
                o=[n for n in range(3) if n!=k]
                if all(min(a['hi'][n],c['hi'][n])-max(a['lo'][n],c['lo'][n])>.01 for n in o):
                    for e in ('lo','hi'):
                        if abs(a[e][k]-c[e][k])<.012: out.append((e,'xyz'[k],[round(v,2) for v in a[e]],[round(v,2) for v in c[e]]))
    return out

def finish_block(f,outdir):
    os.makedirs(outdir,exist_ok=True); rects=[]
    for b in f.b:
        c=(b['lo']+b['hi'])/2; d=b['hi']-b['lo']
        for nm,(u,v,n) in FACES.items():
            u,v,n=V(u),V(v),V(n); w=abs(d.dot(u)); h=abs(d.dot(v)); o=c+n*abs(d.dot(n))/2
            nx,ny=(1,1) if b['glow'] else (max(1,round(w/b['t'])),max(1,round(h/b['t'])))
            px=[[b['paint'] if b['glow'] else b['paint'](o+u*w*((i+.5)/nx-.5)+v*h*(.5-(j+.5)/ny),nm,i,j,nx,ny) for i in range(nx)] for j in range(ny)]
            vs=[o-u*w/2-v*h/2,o+u*w/2-v*h/2,o+u*w/2+v*h/2,o-u*w/2+v*h/2]
            if b['m']: vs=[b['m']@q for q in vs]
            vs=[q*f.scale for q in vs]
            rects.append(dict(nx=nx,ny=ny,px=px,v=vs,glow=b['glow']))
    for S in (256,512,1024):                                                # shelf packing, tallest first
        x=y=row=0; ok=True
        for r in sorted(rects,key=lambda r:(-r['ny'],-r['nx'])):
            w,h=r['nx']*PX+2*PAD,r['ny']*PX+2*PAD
            if x+w>S: x=0;y+=row;row=0
            if y+h>S: ok=False;break
            r['at']=(x,y); x+=w; row=max(row,h)
        if ok: break
    assert ok,'texture too small'
    import numpy as np
    A=np.ones((S,S,4),np.float32)
    for r in rects:
        q=np.array([[rgb(c) for c in l] for l in r['px']],np.float32).repeat(PX,0).repeat(PX,1); q=np.pad(q,((PAD,PAD),(PAD,PAD),(0,0)),'edge')
        x,y=r['at']; A[y:y+q.shape[0],x:x+q.shape[1],:3]=q
    img=bpy.data.images.new(f.name+'_Texture',S,S); img.pixels=A[::-1].ravel().tolist(); img.filepath_raw=os.path.join(outdir,f.name+'_Texture.png'); img.file_format='PNG'; img.save()
    out=[]; rep=dict(texture=S,boxes=len(f.b),clashes=clashes(f)); allv=[]
    for nm,gl in ((f.name,False),(f.name+'_Glow',True)):
        R=[r for r in rects if r['glow']==gl]
        if not R: continue
        mat=bpy.data.materials.new(nm); mat.use_nodes=True; nt=mat.node_tree; bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
        tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=img; nt.links.new(tx.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.6
        if gl: nt.links.new(tx.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.75
        bm=bmesh.new(); uv=bm.loops.layers.uv.new('UVMap')
        for k in range(0,len(R),6):
            pts=[]                                                          # weld the 8 corners of each box
            def vert(p):
                for q,bv in pts:
                    if (q-p).length<1e-4: return bv
                bv=bm.verts.new(p); pts.append((p,bv)); return bv
            for r in R[k:k+6]:
                fc=bm.faces.new([vert(p) for p in r['v']]); x,y=r['at']; x0,x1=(x+PAD)/S,(x+PAD+r['nx']*PX)/S; y0,y1=1-(y+PAD+r['ny']*PX)/S,1-(y+PAD)/S
                for l,q in zip(fc.loops,((x0,y0),(x1,y0),(x1,y1),(x0,y1))): l[uv].uv=q
        bmesh.ops.triangulate(bm,faces=bm.faces)
        rep[nm]=dict(tris=len(bm.faces),nonmanifold=sum(not e.is_manifold for e in bm.edges),volume=round(bm.calc_volume(signed=True),2)); allv+=[v.co.copy() for v in bm.verts]
        me=bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free(); me.materials.append(mat); o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o); out.append(o)
    rep['size_x_up_len']=[round(max(p[i] for p in allv)-min(p[i] for p in allv),2) for i in (0,2,1)]; rep['belly_z']=round(min(p.z for p in allv),2)
    return out,rep
