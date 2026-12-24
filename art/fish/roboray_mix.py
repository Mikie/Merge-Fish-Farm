from mixkit import *
def make():
    f=Fish('RoboRay'); G='#b9c2d3';S='#7f8ba3';D='#1c1a3a';C='#37e6e0';O='#ff8a2b'
    b=Body([(-2.3,1.42,.52,-.62,.1,.12,.12),(-1.95,1.6,.72,-.78,.12,.3,.25),(-.6,1.6,.86,-.8,.3,.4,.3),(.7,1.25,.7,-.66,.25,.35,.25),(1.75,.5,.42,-.36,.1,.12,.12)])
    b.build(f,lambda i,k:S if k in(3,4,5) else G,front=S)
    # screen face right across the front
    mark(f,FRONT(-2.3,-.05),rect(2.6,.92),D,.05)
    for s in (1,-1): mark(f,FRONT(-2.3,.03,s*.8),rect(.4,.46),C,.09)
    for x,z,w in ((0,-.24,.5),(-.32,-.12,.14),(.32,-.12,.14)): mark(f,FRONT(-2.3,z,x),rect(w,.14),C,.09)
    studs4(f,-.75,.8,G,.55,.5,.5)
    for s in (1,-1):
        # wide wing rising to the tip, with a darker rear plate so it is not one grey sheet
        def sec(x,y0,y1,z,t): return [V((s*x,y0,z-t/2)),V((s*x,y1,z-t/2)),V((s*x,y1,z+t/2)),V((s*x,y0,z+t/2))]
        hexa(f,sec(1.3,-1.85,.35,.02,.86),sec(3.0,-.25,.62,.5,.4),G)
        hexa(f,sec(1.0,.35,1.3,.0,.72),sec(3.0,.62,1.1,.5,.34),S)
        hexa(f,sec(2.95,-.36,1.2,.52,.56),sec(3.4,-.02,1.32,.98,.5),O)
    # square-link tail with a claw
    y=1.7
    for i in range(4):
        w=.52-.05*i; z=.05+.13*i; f.box(M.Translation((0,y+.3,z)),w,.5,w,S if i%2 else G,z0=-w/2)
        f.box(M.Translation((0,y+.3,z)),w*.55,.8,w*.55,D,z0=-w*.275); y+=.53
    f.box(M.Translation((0,y+.18,.6)),.72,.36,.4,O,z0=-.2)
    for s in (1,-1): f.box(M.Translation((s*.26,y+.5,.6)),.22,.5,.34,O,z0=-.17)
    return f
