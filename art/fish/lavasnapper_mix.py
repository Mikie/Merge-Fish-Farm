from mixkit import *
SCALE=1
class Plate_(Body):
    """rock plate: first and last ring are broken edges (zigzag in y)"""
    def __init__(s,st,a=0,b=0): s.st=st; s.a=a; s.b=b
    def ring(s,q):
        r=Body.ring(s,q); d=s.a if q is s.st[0] else s.b if q is s.st[-1] else 0
        return [p+V((0,d*(1,-1,1,-1,1,-1,1,-1)[i]*(1 if p.x>0 else -1),0)) for i,p in enumerate(r)]
def make():
    f=Fish('LavaSnapper'); R='#4a3036';R2='#2c1c22';E_='#7d5650';L='#ff6a12';H='=#ffd23a';K='=#1d1014'
    def rock(p,n,i,j): return soft(E_ if n.z>.6 and noise(i,j,4)>.55 else R,p,.08)
    def cone_(p,n,i,j): return soft('#7a5048' if p.z<2.15 else '#5e3c3c',p,.12)
    dark=lambda p,n,i,j:soft(R2,p,.13)
    # glowing core, only seen in the wide cracks between the rock plates
    f.glow=True; Body([(-1.5,1.9,1.56,-1.4,.4,.5,.46),(-.4,1.91,1.57,-1.41,.42,.52,.47),(.7,1.66,1.36,-1.22,.38,.47,.47),(1.6,1.08,1.1,-.82,.27,.34,.34),(2.2,.62,.62,-.5,.15,.15,.15)]).build(f,lambda i,k:L); f.glow=False
    h=Plate_([(-2.75,1.62,1.2,.02,.26,.1,.1),(-2.4,1.86,1.5,-.02,.34,.1,.1),(-1.16,2.0,1.66,-.1,.42,.12,.12)],0,.16); h.build(f,lambda i,k:'=#5a1c10' if k==4 else rock,front=R)
    b=Plate_([(-.78,2.0,1.66,-1.5,.42,.55,.5),(-.1,2.0,1.66,-1.5,.44,.55,.5),(.72,1.76,1.46,-1.32,.4,.5,.5)],.16,.16); b.build(f,lambda i,k:dark if k in(3,4,5) else rock)
    c=Plate_([(1.1,1.64,1.5,-1.16,.36,.46,.46),(1.85,1.12,1.3,-.8,.3,.34,.34),(2.45,.6,.66,-.44,.14,.14,.14)],.16,0); c.build(f,lambda i,k:dark if k in(3,4,5) else rock)
    # big under-bite jaw, four square teeth, light from inside
    j=Body([(-3.05,1.5,-.62,-1.38,.12,.26,.26),(-2.75,1.84,-.6,-1.6,.12,.4,.36),(-1.7,2.04,-.55,-1.66,.12,.45,.4),(-1.16,1.98,-.5,-1.56,.12,.45,.4)]); j.build(f,lambda i,k:'=#ffb52e' if k==0 else dark if k in(3,4,5) else rock,front=R)
    for s in (1,-1): f.box(TR(s*1.7,-1.5,-.66),.56,.7,.8,R,z0=0)
    f.glow=True; f.box(TR(0,-2.0,-.62),3.0,1.0,.8,L); f.glow=False
    for x,w,l in ((-1.18,.56,.62),(-.42,.5,.42),(.42,.5,.42),(1.18,.56,.62)): f.box(TR(x,-2.82,-.66),w,.32,l,WHITE,.8)
    # cross but cute eyes
    F=-2.75
    for s in (1,-1):
        q=lambda P:[(s*x,y) for x,y in P]; m=FRONT(F,.72,s*.88)
        mark(f,m,rect(1.0,.98),K,.03); mark(f,m,rect(.76,.74,0,-.02),'=#ffb52e',.06); mark(f,m,rect(.34,.5,-s*.1,-.08),K,.09); mark(f,m,rect(.18,.18,-s*.1+.12,.12),WHITE,.12)
        f.plate(m,q([(-.62,.14),(.62,.5),(.62,.86),(-.62,.52)]),.34,'=#2c1c22',z0=-.1)
    # volcano
    v=TR(0,.26,1.28,rx=-3); prism(f,v,1.86,1.46,.8,cone_,8,z0=0); prism(f,v,1.4,1.06,1.2,cone_,8,z0=.76); prism(f,v,1.28,1.16,.4,'=#2c1c22',8,z0=1.86)
    # open crater: lava pool, bright yellow middle and fat bubbles
    f.glow=True; prism(f,v,.96,.96,.3,L,8,z0=2.06); f.glow=False; prism(f,v,.7,.62,.2,H,8,z0=2.28)
    f.glow=True
    for x,y,r,z in ((.26,.24,.5,2.4),(-.42,.0,.34,2.36),(.14,-.44,.28,2.36)): prism(f,v@TR(x,y,z),r*.8,r,r*.55,L,6); prism(f,v@TR(x,y,z),r,r*.5,r*.6,L,6,z0=r*.5)
    f.glow=False
    def stream(P,side,w):
        """lava ribbon; P=(point, outward), w = widths"""
        cut=[]
        for (p,o),ww in zip(P,w):
            p,o,s_=V(p),V(o).normalized(),V(side); cut.append([p-s_*ww/2-o*.18,p+s_*ww/2-o*.18,p+s_*ww/2+o*.13,p-s_*ww/2+o*.13])
        f.glow=True; [hexa(f,a,b_,L) for a,b_ in zip(cut,cut[1:])]; f.glow=False
    for s in (1,-1):                                         # widens on the way down, then splits in a long and a short drip
        stream([((s*1.09,.3,3.6),(s,0,.5)),((s*1.34,.3,2.16),(s,0,.6)),((s*1.7,.12,1.42),(s,0,1)),((s*1.98,.0,1.06),(s,0,.5)),((s*2.0,-.06,.72),(s,0,0))],(0,1,0),(.46,.6,.96,1.26,1.2))
        stream([((s*2.0,-.38,.8),(s,0,0)),((s*2.0,-.36,-.1),(s,0,0)),((s*1.99,-.36,-.4),(s,0,0))],(0,1,0),(.56,.52,.34)); stream([((s*1.98,.28,.8),(s,0,0)),((s*1.95,.3,.34),(s,0,0)),((s*1.95,.3,.1),(s,0,0))],(0,1,0),(.5,.44,.28))
    stream([((0,1.42,3.6),(0,1,.5)),((0,1.7,2.2),(0,1,.6)),((0,2.05,1.24),(0,.7,1)),((0,2.5,.72),(0,.3,1))],(1,0,0),(.5,.6,.8,.66))
    # rock flame tail with a lava edge
    fl=[(2.1,-.4),(2.1,.55),(2.7,1.25),(2.95,2.2),(3.3,1.65),(3.85,2.0),(3.6,1.1),(3.95,.75),(3.5,.2),(3.8,-.55),(3.2,-.55),(2.9,-1.15),(2.55,-.75)]
    fl=[(y,.1+(z-.1)*1.2) for y,z in fl]
    f.glow=True; fantail(f,fl,L,None,None,None,.5,1.1); f.glow=False
    cx,cy=2.75,.25; fantail(f,[(cx+(y-cx)*.7-.05,cy+(z-cy)*.68) for y,z in fl],rock,None,None,None,.75,1.35)
    for s in (1,-1):
        m=TR(s*1.9,-.55,-.75,ry=-s*12,rz=s*16); X=[(s*x,y) for x,y in ((-.1,-.5),(.85,-.62),(1.3,-.1),(1.15,.55),(.75,.72),(-.1,.5))]
        slab(f,m,clip(X,(s*.85,-9*s),(s*.85,9*s)),.5,R); f.glow=True; slab(f,m,clip(X,(s*.85,9*s),(s*.85,-9*s)),.46,L); f.glow=False
    return f
