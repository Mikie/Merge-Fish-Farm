from mixkit_top import *
SCALE=1
def make():
    f=Fish('DragonFish'); S='#e02a22';D='#8f1420';B='#ffd98a';B2='#f0b85c';G='#ffb52e';G2='#dd8a16';K='=#2e0a12';H='#ff6d10'
    def scales(p,n,i,j):
        """red scales, one dark stepped saddle along the back, cream belly plates"""
        if n.z<-.3: return shade(B,.8) if j%3==0 else soft(B,p,.03)
        d=abs(p.x)+.35*abs((p.y+3.0)%1.5-.75)
        if n.z>.5 and p.y>-2.2 and d<1.12: return soft(D,p,.05)
        return soft(S,p,.07)
    # head with an open mouth, lower jaw in the same red
    Body([(-2.75,1.18,1.36,.0,.2,.08,.08),(-2.45,1.38,1.56,-.04,.3,.1,.1),(-1.25,1.38,1.6,-.06,.32,.1,.1)]).build(f,lambda i,k:K if k==4 else scales,front=S); F=-2.75
    Body([(-2.72,1.0,-.72,-1.16,.1,.14,.14),(-2.45,1.24,-.68,-1.36,.12,.3,.3),(-1.25,1.3,-.62,-1.42,.12,.4,.4)]).build(f,lambda i,k:K if k==0 else B if k in(3,4,5) else S,front=S)
    Body([(-1.5,1.33,1.52,-1.44,.32,.45,.45),(-.3,1.26,1.46,-1.46,.32,.5,.5),(.8,.96,1.12,-1.18,.28,.36,.4),(1.7,.6,.68,-.8,.2,.22,.24)]).build(f,lambda i,k:scales,front=K)
    # muzzle with nostrils, one tooth, brave brows
    f.box(FRONT(F,.24),1.7,.5,.34,'='+S,.88,z0=-.06)
    for s in (1,-1):
        mark(f,FRONT(F-.28,.3,s*.42),rect(.22,.15),K,.03); mark(f,FRONT(F,.86,s*.74),rect(.62,.68),K); mark(f,FRONT(F,.86,s*.74),rect(.27,.27,.1,.15),WHITE,.055)
        f.box(FRONT(F,1.36,s*.74)@M.Rotation(s*.16,4,'Z'),.8,.24,.26,'='+D,z0=-.06)
        f.box(M.Translation((s*1.2,-1.45,-.36)),.36,.5,.8,'='+S,z0=-.4)
    f.box(M.Translation((-.92,F+.12,.06))@M.Rotation(math.pi,4,'X'),.3,.26,.44,WHITE,.6)
    # puff of fire, rooted deep in the open mouth
    f.glow=True; Z=-.36
    e=V((.42,-1,.04)).normalized(); o=V((.28,-1.9,Z)); at=lambda d,z=0,x=0:o+e*d+V((x,0,z))
    f.box(frame(at(0),e),.4,.4,.92,H,1.45); f.box(frame(at(.9),e),.58,.56,.26,H,1.5)
    for x,z,d,w,l in ((0,.02,(.42,-1,.35),.62,.62),(.26,-.12,(1,-.75,-.05),.42,.5),(-.2,-.16,(-.2,-1,-.3),.42,.42)): f.box(frame(at(1.08,z,x),d),w,w,l,H,.15,z0=-.12)
    f.glow=False
    # gold and ivory horns sweeping back and five spikes down the spine
    for s in (1,-1):
        P=curve([(s*.86,-2.0,1.4),(s*1.3,-1.8,1.95),(s*1.62,-1.25,2.3),(s*1.62,-.6,2.36)],2); tube(f,P,lambda t:.34-.27*t,lambda i,k:'=#fff0c0' if i%2 else '='+G2,(0,-1,1),6)
    for y,z,h in ((-1.5,1.5,.62),(-.75,1.4,.8),(.05,1.32,.8),(.8,1.02,.68),(1.5,.66,.54)): f.box(TR(0,y,z,rx=-14),.34,.62,h,'='+G,.16,z0=-.1)
    # wings: folded sheets between gold bones, three points each
    for s in (1,-1):
        q=lambda x,y,z:V((s*x,y,z)); Sh,Bk,W=q(.7,-.75,1.0),q(.6,1.0,.8),q(1.95,.1,4.0)
        T1,T2,T3=q(3.2,.75,3.86),q(3.2,1.25,2.15),q(2.4,1.6,.85); n1,n2,n3=q(2.95,.65,2.95),q(2.45,1.05,1.75),q(1.4,1.0,1.15)
        A,Bb='=#a3182a','=#7d1020'
        skin(f,[Sh,Bk,W,T1,n1,T2,n2,T3,n3],[(2,3,4),(2,4,5),(2,5,6),(2,6,7),(2,7,8),(2,8,1),(2,1,0)],(0,.3,.06),[A,Bb,A,Bb,A,Bb,A])
        beam(f,Sh,W,.5,.36,'='+G)
        for e in (T1,T2,T3): beam(f,W,e,.32,.2,'='+G); f.glow=True; f.box(frame(e,e-W),.34,.34,.42,H,.15,z0=-.14); f.glow=False
        f.box(frame(W,(s*.1,-.25,1)),.44,.44,.7,'='+G,.15,z0=-.12)
    # tail curls up and ends in a glowing spade
    P=curve([(0,1.35,-.06),(.2,2.05,-.28),(.5,2.65,.0),(.5,2.95,.75),(.2,2.85,1.5)],3)
    fr=tube(f,P,lambda t:.56-.3*t,lambda i,k:(D if i%4 in(1,2) else S) if k in(0,1,2) else B if k in(4,5,6) else S)
    m=M.Translation(fr[-1][0])@M.Rotation(math.radians(-28),4,'Z')@M.Rotation(math.pi/2,4,'X')@M.Rotation(.2,4,'Z')
    slab(f,m,[(-.2,-.1),(.2,-.1),(.3,.16),(.82,.1),(.66,.62),(0,1.5),(-.66,.62),(-.82,.1),(-.3,.16)],.46,'='+G); f.glow=True; slab(f,m,[(-.38,.4),(.38,.4),(.3,.66),(0,1.08),(-.3,.66)],.6,H); f.glow=False
    paddles(f,1.15,-.7,-.7,D,G,.85,-4)
    return f
