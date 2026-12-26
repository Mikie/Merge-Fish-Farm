from mixkit import *
SCALE=.97
def make():
    f=Fish('ChefSalmon'); G='#ff7f6b';L='#ffe0d4';D='#c94b45';R='#e02f3a';W='#ffffff';W2='#dfe6f2';K='=#3a1c22';S='#7d8798'
    def coat(p,n,i,j):
        """wide darker grill bands across the back"""
        if p.y>-1.2 and p.z>.1 and (p.y+1.2)%1.15<.42: return soft(D,p,.04)
        return soft(G,p,.05)
    # pear shape: low and wide in front, small at the tail
    b=Body([(-2.2,1.3,1.1,-1.1,.24,.2,.2),(-1.85,1.5,1.28,-1.66,.3,.5,.5),(-.6,1.5,1.28,-1.74,.3,.55,.6),(.55,1.12,1.02,-1.3,.26,.42,.5),(1.4,.66,.7,-.7,.18,.24,.3),(1.95,.4,.48,-.32,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-2.2
    eyes(f,F,.7,.5,.6,.76,K); cheeks(f,F,1.02,-.12,'=#ff4f55',.34,.24); smile(f,F,-.44,.34,.34,K)
    # curled moustache, two chunky steps each side
    for s in (1,-1):
        f.plate(FRONT(F,-.2),[(s*x,z) for x,z in ((.04,-.16),(.5,-.24),(.92,-.06),(1.02,.2),(.8,.2),(.68,.04),(.4,.1),(.04,.14))],.26,K,z0=-.06)
    # neck scarf with a knot and two ends
    f.box(M.Translation((0,-1.55,-1.12)),3.24,1.0,.42,R,.96,z0=-.21)
    m=FRONT(-2.05,-1.12); f.box(m,.54,.5,.42,'=#b51f2c',z0=-.05)
    for s in (1,-1): f.plate(m@M.Rotation(s*.5,4,'Z'),[(-.18,-.1),(.18,-.1),(.3,-.78),(-.3,-.78)],.28,R,z0=-.04)
    # chef hat: straight band, then three big puffs that are wider than the head
    m=TR(0,-.95,1.2,rx=3); prism(f,m,1.16,1.2,.85,W2,10); prism(f,m,1.24,1.24,.16,R,10,z0=.08)
    for x,y,z,r in ((-.78,-.1,1.35,.92),(.78,-.1,1.35,.92),(0,.35,1.5,.95),(0,-.3,1.8,.98)):
        q=m@M.Translation((x,y,z)); prism(f,q,r*.72,r,.4,W,8,z0=-.55); prism(f,q,r,r,.42,W,8,z0=-.15); prism(f,q,r,r*.62,.36,W,8,z0=.27)
    # frying pan held in one fin
    paddles(f,1.34,-.85,-.5,D,L,.85)
    m=TR(2.12,-.82,-.1,rx=6,ry=14); f.box(m,.24,.26,1.0,'=#6b3a22',z0=-.35); q=m@TR(0,0,1.25,rx=90); prism(f,q,.72,.82,.3,S,10,z0=-.15,top='='+'#3c4454'); prism(f,q,.4,.4,.1,'=#fff6e0',8,z0=.12); prism(f,q,.2,.16,.12,'=#ffc42e',6,z0=.2)
    fantail(f,[(1.65,-.2),(1.65,.42),(2.25,1.1),(3.0,1.35),(3.2,1.2),(2.95,.15),(3.2,-.75),(2.9,-.9),(2.2,-.65)],D,L,2.86,.15)
    tip(f,SIDE,[(.45,.85),(.8,1.5),(1.4,1.62),(1.7,1.4),(1.6,.5)],.42,D,L,(-9,1.32),(9,1.32))
    return f
