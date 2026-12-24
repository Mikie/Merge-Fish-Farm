from mixkit import *
SCALE=1
def make():
    f=Fish('CosmicMegalodon'); S='#2433a0';S2='#3346c8';N='#7a35e0';N2='#b44cf2';B='#f2f3ff';G='#ffc42e';C='#2fe6ea';K='=#0f0d2a';W='=#ffffff';R='=#3d1064';T_='=#ffffff'
    def space(p,n,i,j):
        """night-blue shark with one broad nebula sweeping over the back"""
        if n.z<-.75 and p.y>-1.2: return soft(B,p,.03)
        d=p.y+.45*abs(p.x)-.55*p.z+.2*(noise(i,j,7)-.5)
        if .1<d<.75: return soft(N2,p,.08)
        if -.55<d<1.6 or -3.1<d<-2.35: return soft(N,p,.08)
        return soft(S2 if n.z>.6 else S,p,.08)
    h=Body([(-3.45,.82,.92,.3,.12,.08,.08),(-3.2,1.05,1.14,.22,.14,.1,.1),(-2.1,1.78,1.8,.16,.2,.12,.12),(-1.1,1.9,2.0,.05,.24,.12,.12)])
    h.build(f,lambda i,k:R if k==4 else space,front=S)
    b=Body([(-1.12,1.89,1.99,-1.96,.24,.45,.36),(-.2,1.86,1.98,-1.72,.24,.5,.5),(.9,1.42,1.6,-1.25,.24,.42,.55),(1.9,.82,1.08,-.62,.18,.26,.36),(2.6,.46,.72,-.14,.12,.1,.12)])
    b.build(f,lambda i,k:B if k==4 or k in(3,5) and i>0 else space,front=R)
    j=Body([(-3.4,1.08,-.92,-1.62,.1,.12,.12),(-3.1,1.36,-.92,-1.95,.1,.3,.26),(-2.2,1.78,-.9,-2.05,.1,.4,.32),(-1.0,1.88,-.8,-1.95,.1,.45,.36)])
    j.build(f,lambda i,k:R if k==0 else B if k==4 else S,front=S)
    for s in (1,-1): f.box(M.Translation((s*1.66,-1.22,-.45)),.42,.62,1.5,'='+S,z0=-.75)
    f.box(M.Translation((0,-1.2,-.5)),3.3,.5,1.4,R,z0=-.7)
    f.box(M.Translation((0,-2.1,-.95)),1.5,1.7,.24,'=#ff5f9e',.86)
    teeth(f,[(0,-3.27),(.66,-3.27),(.92,-3.0),(1.6,-2.08),(1.7,-1.55)],.22,True,T_,.44,.06,.46); teeth(f,[(0,-3.24),(.92,-3.24),(1.22,-2.98),(1.6,-2.15),(1.68,-1.6)],-.9,False,T_,.44,.06,.4)
    def gtip(m,pts,t,a,b_):                                  # fin with a glowing tip
        slab(f,m,clip(pts,b_,a),t,space); f.glow=True; slab(f,m,clip(pts,a,b_),t*.96,C); f.glow=False
    gtip(SIDE,[(-.3,1.7),(.3,2.8),(1.1,3.65),(1.8,3.85),(1.55,2.6),(1.6,.9)],.66,(-1,3.3),(2,3.05))
    moon=[(2.3,.62),(2.75,1.45),(3.2,2.3),(3.55,2.65),(3.5,1.6),(3.12,.3),(3.4,-.75),(3.5,-1.4),(3.15,-1.3),(2.7,-.6),(2.3,-.08)]
    gtip(SIDE,clip(moon,(2,.3),(4,.3)),.8,(2,1.7),(4,1.7)); gtip(SIDE,clip(moon,(4,.3),(2,.3)),.8,(4,-.85),(2,-.85))
    for s in (1,-1):
        m=M.Translation((s*1.6,-.35,-.85))@M.Rotation(s*math.radians(16),4,'Y')
        gtip(m,[(s*x,y) for x,y in ((-.2,-.6),(.75,-.35),(1.4,.55),(1.5,1.25),(.7,.85),(-.2,.6))],.5,*((( .98,3),(.98,-3)) if s>0 else ((-.98,-3),(-.98,3))))
        pan=2 if s>0 else 6; p,n=h.surf(pan,-2.5,.45 if s>0 else .55); e=frame(p,n)@M.Scale(1.16,4); q=lambda pts:[(s*x,y) for x,y in pts]   # +x = away from the nose
        mark(f,e,q([(-.56,-.42),(.52,-.42),(.52,.5),(-.56,.16)]),K,.03); f.glow=True; mark(f,e,q([(-.46,-.33),(.42,-.33),(.42,.38),(-.46,.08)]),C,.055); f.glow=False
        mark(f,e,q([(-.17,-.2),(.15,-.2),(.15,.29),(-.17,.17)]),K,.08); mark(f,e,rect(.2,.2,s*.2,.1),W,.105)
        mark(f,e,q([(-.66,.1),(.6,.46),(.6,.68),(-.66,.34)]),'='+G,.16)                              # gold lid, slanted and tucked in
        f.glow=True
        for i in range(3): mark(f,frame((s*1.88,-.98+i*.27,.2),(s,0,0)),rect(.14,1.15-.22*i),C,.05)
        f.glow=False
        # star map: big gold stars over the flank and back
        for k,y,t,r in ((2,.2,.42,.44),(2,1.25,.55,.32),(0,-.55,.86,.36),(0,.62,.86,.3)):
            k2,t2=(k,t) if s>0 else ({2:6,0:0}[k],1-t); p,n=b.surf(k2,y,t2); mark(f,frame(p,n,spin=.2*s),star(r,k=.52),'='+G,.07)
    fr=frame((0,-2.62,1.46),(0,-.5,1),(0,-1,0)); f.plate(fr,[(-.46,-.42),(.46,-.42),(.5,.08),(0,.56),(-.5,.08)],.18,'='+G,z0=-.06); f.glow=True; f.box(fr,.44,.44,.36,C,.45,z0=.08); f.glow=False
    f.glow=True                                              # glowing crystals growing out of the back
    for x,y,z,h,a in ((.62,1.0,1.45,.8,24),(-.62,1.0,1.45,.8,-24),(.42,1.95,.95,.6,24),(-.42,1.95,.95,.6,-24)): f.box(TR(x,y,z,ry=a),.36,.36,h,C,.2,z0=-.05)
    f.glow=False
    # crown sitting on the head, with glowing crystals growing from it
    hm=M.Translation((0,-1.5,2.12))@M.Rotation(math.radians(9),4,'X'); ring(f,hm,1.12,.36,.4,'='+G,12); prism(f,hm,1.0,1.0,.3,'='+N,12,z0=-.2); f.glow=True
    for i in range(5): a=i*math.pi*.4-math.pi/2; f.box(hm@M.Translation((1.12*math.cos(a),1.12*math.sin(a),0))@M.Rotation(a,4,'Z')@M.Rotation(.16,4,'Y'),.46,.46,1.05 if i==0 else .8,C,.2,z0=.12)
    f.glow=False
    for p in f.v+f.gv: p.z+=.8                               # ride high so the jaw stays above water
    return f
