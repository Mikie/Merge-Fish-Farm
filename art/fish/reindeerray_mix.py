from mixkit import *
SCALE=.98
def make():
    """broad brown ray with huge antlers, a lit red nose and a bell harness"""
    f=Fish('ReindeerRay'); B='#9a5a30';D='#6e3c1e';L='#f0d2a4';C='#e9bd72';R='#e0303a';Y='#ffc828';K='=#2a140c'
    def coat(p,n,i,j):
        if n.z<-.25: return soft(L,p,.03)
        # fawn spots, in tidy two by two groups
        if n.z>.4 and p.y>-.6 and (i//2+2*(j//2))%5==0: return L
        return soft(B,p,.05)
    b=Body([(-2.3,1.3,1.02,-.86,.2,.16,.16),(-1.9,1.5,1.24,-1.08,.28,.34,.3),(-.5,1.5,1.36,-1.12,.34,.4,.34),(.8,1.12,1.08,-.88,.3,.35,.28),(1.85,.5,.6,-.44,.14,.12,.12)])
    b.build(f,lambda i,k:L if k in(3,4,5) else coat,front=B); F=-2.3
    eyes(f,F,.82,.42,.62,.8,K)
    f.box(FRONT(F+.05,-.42),1.8,1.04,.42,L,.88,z0=-.06)                       # muzzle
    f.box(FRONT(F-.3,.0),.8,.66,.2,'=#b81824'); f.glow=True; f.box(FRONT(F-.44,.0),.68,.54,.34,'#ff2b2b',.78); f.glow=False
    smile(f,F-.36,-.47,.44,.42,K); cheeks(f,F,1.1,-.12,'=#ff8a72',.32,.24)
    # ears
    for s in (1,-1):
        a=[V((s*1.2,y,z)) for y,z in ((-1.75,.75),(-1.35,.75),(-1.35,1.12),(-1.75,1.12))]; e=[V((s*1.78,y,z)) for y,z in ((-1.72,1.3),(-1.42,1.3),(-1.42,1.6),(-1.72,1.6))]; hexa(f,a,e,'='+C)
    # wings: brown, dark edge, cream tips
    for s in (1,-1):
        sec=lambda x,y0,y1,z,t: [V((s*x,y0,z-t/2)),V((s*x,y1,z-t/2)),V((s*x,y1,z+t/2)),V((s*x,y0,z+t/2))]
        q=[sec(1.0,-1.6,1.5,-.12,1.2),sec(2.1,-1.0,1.45,-.12,.82),sec(3.0,-.35,1.15,.12,.6),sec(3.55,.1,.95,.72,.46)]
        for a,b_,c in zip(q,q[1:],(coat,coat,'='+C)): hexa(f,a,b_,c)
    # antlers: thick square beams with three points each
    def beam(a,b_,w0,w1,c): a,b_=V(a),V(b_); f.box(frame(a,b_-a,(0,1,0)),w0,w0,(b_-a).length,c,w1/w0,z0=-.06)
    for s in (1,-1):
        g=lambda x,y,z:(s*x,y,z)
        beam(g(.62,-1.35,1.1),g(1.1,-1.15,2.1),.52,.48,C); beam(g(1.08,-1.18,2.0),g(2.0,-.95,2.75),.5,.44,C); beam(g(1.94,-.97,2.68),g(2.25,-.8,3.7),.44,.3,C)
        beam(g(1.06,-1.2,2.05),g(1.0,-1.4,3.15),.42,.28,C); beam(g(1.6,-1.05,2.45),g(1.62,-1.15,3.4),.4,.28,C); beam(g(1.95,-.96,2.7),g(2.85,-1.0,3.0),.38,.26,C)
    # red harness that follows the body, with gold bells
    def strap(P):
        P=[b.surf(*q_) for q_ in P]
        for (a,na),(c,nc) in zip(P,P[1:]): nn=(na+nc).normalized(); f.box(frame(a,c-a,nn),.5,.3,(c-a).length+.12,R,z0=-.06)
    strap([(2,-.75,.12),(1,-.75,.5),(0,-.75,.95),(0,-.75,.05),(7,-.75,.5),(6,-.75,.9)])
    strap([(0,-.75,.5),(0,.1,.5),(0,.9,.5),(0,1.7,.5)])
    for t in (.1,.5,.9): p,nn=b.surf(0,-.75,t); prism(f,frame(p+nn*.12,nn),.3,.26,.34,'='+Y,8)
    # fluffy white tail
    P=[V((0,1.7,.1)),V((0,2.5,.2)),V((0,3.15,.55))]
    for a,c,w0,w1 in ((P[0],P[1],.62,.46),(P[1],P[2],.46,.36)): f.box(frame(a,c-a,(0,0,1)),w0,w0,(c-a).length+.08,D,w1/w0)
    m=frame(P[2],P[2]-P[1],(0,0,1)); prism(f,m,.34,.62,.3,'=#fff6e6',8,z0=-.12); prism(f,m,.62,.58,.3,'=#fff6e6',8,z0=.18); prism(f,m,.58,.12,.5,'=#fff6e6',8,z0=.48)
    return f
