from mixkit import *
SCALE=1
def make():
    f=Fish('RoboRay'); G='#4a58ad';L='#b9c6f5';S='#2b3154';D='=#17162e';C='#37e6e0';O='#ff8a2b'
    def plate(p,n,i,j):
        """big armour plates in two tones with a dark seam down the middle"""
        if n.z<-.25: return soft(L if abs(p.x)<1.2 else '#7f8fdc',p,.04)
        if abs(p.x)<.16 and p.y>.6: return S
        return soft(G,p,.05)
    b=Body([(-2.3,1.42,1.06,-.74,.14,.12,.12),(-1.9,1.6,1.28,-.98,.2,.3,.25),(-.5,1.55,1.44,-1.06,.34,.4,.3),(.8,1.15,1.12,-.86,.3,.35,.25),(1.85,.5,.62,-.46,.14,.12,.12)])
    b.build(f,lambda i,k:plate,front=S)
    mark(f,FRONT(-2.3,.16),rect(2.56,1.44),D,.05)
    f.glow=True
    for s in (1,-1): mark(f,FRONT(-2.3,.34,s*.82),rect(.5,.54),C,.09)
    for x,z,w in ((0,-.28,.5),(-.33,-.13,.17),(.33,-.13,.17)): mark(f,FRONT(-2.3,z,x),rect(w,.17),C,.09)
    f.glow=False
    studs4(f,-1.0,1.38,'='+L,.5,.44,.46)
    for s in (1,-1):
        sec=lambda x,y0,y1,z,t: [V((s*x,y0,z-t/2)),V((s*x,y1,z-t/2)),V((s*x,y1,z+t/2)),V((s*x,y0,z+t/2))]
        q=[sec(1.0,-1.8,1.45,.1,1.4),sec(2.1,-1.0,1.5,.36,.96),sec(3.0,.05,1.5,1.0,.62),sec(3.24,.42,1.62,1.4,.5),sec(3.48,.8,1.8,1.9,.36)]
        for a,b_,c in zip(q,q[1:],(plate,plate,G,O)): hexa(f,a,b_,c)
        f.glow=True                                          # one light line sweeping out along each wing
        l=[sec(1.5,-.42,-.06,.85,.16),sec(2.1,.02,.36,.87,.16),sec(2.9,.62,.92,1.26,.16)]
        for a,b_ in zip(l,l[1:]): hexa(f,a,b_,C)
        l=[sec(1.7,-.3,.1,-.36,.2),sec(2.1,0,.4,-.13,.2),sec(2.9,.55,.85,.6,.2)]  # and one under it for the side view
        for a,b_ in zip(l,l[1:]): hexa(f,a,b_,C)
        f.glow=False
        # manta horns beside the screen, so it reads as an animal
        hexa(f,[V((s*x,-1.8,z)) for x,z in ((1.2,-.5),(1.72,-.5),(1.72,.4),(1.2,.4))],[V((s*x,-2.4,z)) for x,z in ((1.28,-.46),(1.7,-.46),(1.7,.26),(1.28,.26))],G)
        hexa(f,[V((s*x,-2.38,z)) for x,z in ((1.28,-.46),(1.7,-.46),(1.7,.26),(1.28,.26))],[V((s*x,-2.72,z)) for x,z in ((1.38,-.4),(1.66,-.4),(1.66,.1),(1.38,.1))],O)
    # glowing power core on the back and two thrusters at the rear
    prism(f,TR(0,.12,1.3),.52,.46,.2,O,8,z0=-.06); f.glow=True; prism(f,TR(0,.12,1.32),.32,.26,.22,C,8); f.glow=False
    for s in (1,-1):
        m=frame((s*1.02,1.42,.1),(s*.25,1,0)); f.box(m,.56,.56,.5,S,.9,z0=-.2); f.glow=True; f.box(m,.36,.36,.12,C,z0=.26); f.glow=False
    # claw tail curling up, so it shows from the front and in the outline; light between the joints
    p=V((0,1.7,.1))
    for i,a in enumerate((8,30,52,72)):
        d=V((0,math.cos(math.radians(a)),math.sin(math.radians(a)))); w=.78-.05*i
        f.box(frame(p,d),w,w,.5,'='+(G if i%2 else L)); f.glow=True; f.box(frame(p+d*.46,d),w*.66,w*.66,.2,C); f.glow=False; p=p+d*.6
    d=V((0,math.cos(math.radians(80)),math.sin(math.radians(80))))
    f.box(frame(p,d),1.3,.62,.46,O)
    for s in (1,-1): f.box(frame(p+d*.4+V((s*.44,0,0)),d),.4,.54,.6,O,.7)
    return f
