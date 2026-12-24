from mixkit import *
SCALE=1
def make():
    f=Fish('RoboRay'); G='#454e80';L='#a9b6e6';S='#2b3154';D='=#17162e';C='#37e6e0';O='#ff8a2b'
    def plate(p,n,i,j):
        """big armour plates in two tones with a dark seam down the middle"""
        if n.z<-.25: return soft(L,p,.04)
        d=p.y-abs(p.x)*.5
        if abs(p.x)<.16 and p.y>.6: return S
        return soft(O if n.z>.3 and .0<d<.5 else L if -.95<d<-.5 or .95<d<1.4 else G,p,.05)
    b=Body([(-2.3,1.38,.52,-.62,.1,.12,.12),(-1.9,1.6,.84,-.8,.2,.3,.25),(-.5,1.55,1.02,-.86,.34,.4,.3),(.8,1.15,.82,-.7,.3,.35,.25),(1.85,.5,.48,-.4,.14,.12,.12)])
    b.build(f,lambda i,k:plate,front=S)
    mark(f,FRONT(-2.3,-.05),rect(2.5,.92),D,.05)
    f.glow=True
    for s in (1,-1): mark(f,FRONT(-2.3,.04,s*.78),rect(.42,.48),C,.09)
    for x,z,w in ((0,-.25,.5),(-.32,-.13,.14),(.32,-.13,.14)): mark(f,FRONT(-2.3,z,x),rect(w,.14),C,.09)
    f.glow=False
    studs4(f,-.62,1.0,'='+L,.5,.44,.46)
    for s in (1,-1):
        sec=lambda x,y0,y1,z,t: [V((s*x,y0,z-t/2)),V((s*x,y1,z-t/2)),V((s*x,y1,z+t/2)),V((s*x,y0,z+t/2))]
        q=[sec(1.0,-1.8,1.45,.06,1.14),sec(2.1,-1.0,1.5,.24,.84),sec(2.95,-.05,1.5,.66,.54),sec(3.4,.75,1.75,1.2,.34)]
        for a,b_,c in zip(q,q[1:],(plate,plate,O)): hexa(f,a,b_,c)
        f.glow=True                                          # one light line sweeping out along each wing
        l=[sec(1.5,-.42,-.06,.66,.16),sec(2.1,.02,.36,.68,.16),sec(2.9,.62,.92,.94,.16)]
        for a,b_ in zip(l,l[1:]): hexa(f,a,b_,C)
        f.glow=False
        # manta horns beside the screen, and pop-up eyes so it has a face from above
        hexa(f,[V((s*x,-1.8,z)) for x,z in ((1.2,-.5),(1.72,-.5),(1.72,.4),(1.2,.4))],[V((s*x,-2.75,z)) for x,z in ((1.36,-.42),(1.66,-.42),(1.66,.12),(1.36,.12))],O)
        f.box(M.Translation((s*.92,-1.5,.8)),.62,.62,.5,S,.86); f.glow=True; f.box(M.Translation((s*.92,-1.56,1.28)),.36,.36,.07,C); f.box(frame((s*.92,-1.79,1.08),(0,-1,.1)),.36,.26,.08,C,z0=-.04); f.glow=False
    y=1.75
    for i in range(3):
        w=.66-.07*i; z=.08+.16*i; f.box(M.Translation((0,y+.32,z)),w,.54,w,'='+(G if i%2 else L),z0=-w/2); f.box(M.Translation((0,y+.32,z)),w*.6,.8,w*.6,D,z0=-w*.3); y+=.57
    f.box(M.Translation((0,y+.18,.58)),.96,.4,.5,O,z0=-.25)
    for s in (1,-1): f.box(M.Translation((s*.34,y+.56,.58)),.28,.5,.42,O,z0=-.21)
    return f
