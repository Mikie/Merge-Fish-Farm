from mixkit_top import *
SCALE=.97
def make():
    """legendary: Santa hat, huge white beard, gold buckle belt and an open sack of presents with a lit star"""
    f=Fish('SantaSalmon'); R='#e02634';D='#a81522';S='#ffb49a';W='=#ffffff';W2='#e6edf8';K='=#241a1e';Y='#ffc928';B='#8f5a2e';BL='#b67a42'
    b=Body([(-2.3,1.34,1.14,-1.1,.24,.2,.2),(-1.95,1.56,1.34,-1.66,.32,.5,.5),(-.5,1.66,1.42,-1.76,.34,.55,.6),(.7,1.3,1.14,-1.36,.28,.42,.5),(1.5,.72,.76,-.72,.2,.24,.3),(2.05,.42,.5,-.34,.12,.12,.15)])
    b.build(f,lambda i,k:(lambda p,n,i,j:soft(R,p,.045)),front=S); F=-2.3
    eyes(f,F,.68,.42,.58,.74,K); cheeks(f,F,1.06,-.06,'=#ff6f6f',.36,.28); f.box(FRONT(F,.02),.44,.36,.26,'=#ff8a78',.8,z0=-.05)
    for s in (1,-1): f.box(FRONT(F,1.0,s*.68)@M.Rotation(-s*.16,4,'Z'),.74,.24,.2,W,z0=-.04)
    # beard: three stepped layers that hang below the chin, then a curled moustache
    for w,z0,z1,d,c in ((2.95,-.3,-1.0,.3,W2),(2.35,-.75,-1.6,.44,'#f4f8ff'),(1.5,-1.35,-2.12,.52,W)):
        f.plate(FRONT(F+.75,0),[(-w/2,z0),(-w/2,(z0+z1)/2),(-w*.36,z1),(w*.36,z1),(w/2,(z0+z1)/2),(w/2,z0)][::1],d+.75,c,z0=-.1)
    for s in (1,-1): f.plate(FRONT(F-.36,-.3),[(s*x,z) for x,z in ((.03,-.2),(.55,-.3),(1.05,-.1),(1.3,.28),(1.02,.26),(.8,.1),(.42,.16),(.03,.1))],.32,W,z0=-.1)
    smile(f,F-.42,-.5,.52,.46,K)
    # belt round the body with a gold buckle on each side
    for s in (1,-1):
        f.box(TR(s*1.6,-.1,-.1),.24,.62,2.4,K,z0=-1.2); q=frame((s*1.7,-.1,-.05),(s,0,0),(0,0,1)); f.box(q,.9,.86,.16,'='+Y); f.box(q,.5,.46,.2,K,z0=.02)
    f.box(TR(0,-.1,-1.6),2.2,.62,.16,K,z0=-.12)
    # Santa hat: fluffy band, bent cone and a big pompom
    f.box(TR(0,-1.62,1.38),3.06,1.62,.62,W,.97,z0=-.2)
    P=curve([(0,-1.6,1.7),(0,-1.55,2.5),(-.25,-1.3,3.1),(-1.0,-1.05,3.3),(-1.65,-.95,2.8)],3); tube(f,P,lambda t:1.06-.74*t,lambda i,k:R,up=(0,1,0)); ball(f,(-1.78,-.92,2.45),.54,lambda i,j:W,8,4)
    # golden sleigh on the back, loaded with presents, with a big lit star at the stern
    O='#e89a12'; m=TR(0,.55,1.12,rx=-7)
    for s in (1,-1):
        f.plate(m@TR(s*1.02,0,0)@SIDE,[(-.95,.05),(1.15,.05),(1.55,.5),(1.62,1.75),(1.3,1.75),(1.0,1.0),(-.45,.9),(-.85,1.3),(-1.3,1.15),(-1.3,.5)],.3,'#1f8f48',z0=-.15)
        f.plate(m@TR(s*1.05,0,0)@SIDE,[(-.42,.78),(1.05,.88),(1.32,1.62),(1.68,1.62),(1.66,1.95),(1.12,1.95),(.86,1.2),(-.42,1.1),(-.8,1.5),(-1.4,1.34),(-1.34,1.0),(-.92,1.1)],.4,'='+Y,z0=-.2)
        f.plate(m@TR(s*1.36,0,0)@SIDE,[(-1.15,-.42),(1.75,-.42),(1.95,-.2),(1.95,-.02),(1.65,-.14),(-1.1,-.14),(-1.4,.1),(-1.3,.42),(-1.5,.55),(-1.72,.1),(-1.5,-.3)],.3,'='+Y,z0=-.15)
        for y in (-.55,.75): f.box(m@TR(s*1.2,y,-.25),.36,.24,.6,'='+O)
    f.box(m@TR(0,.1,.05),2.0,2.2,.6,B); f.box(m@TR(0,1.42,.3,rx=-6),2.0,.3,1.6,'#1f8f48'); f.box(m@TR(0,-1.1,.35),2.0,.3,.75,'#1f8f48')
    def gift(x,y,z,w,h,c,r,a):
        q=m@TR(x,y,z,rz=a); f.box(q,w,w,h,'='+c); f.box(q,w+.06,.2,h+.05,'='+r); f.box(q,.2,w+.06,h+.05,'='+r)
    gift(-.46,-.35,.6,.82,.9,'#2f9e4c','#ffffff',8); gift(.44,-.45,.6,.8,.66,'#2f7fe0',Y,-10); gift(.4,.6,.6,.84,.95,'#9a4fe0','#ffffff',12); gift(-.45,.62,.6,.7,.7,'#ff8a2b','#ffffff',-8)
    f.glow=True; f.plate(m@TR(0,1.55,2.6)@M.Rotation(math.pi/2,4,'X'),star(.98,k=.52),.62,Y,z0=-.31); f.glow=False
    paddles(f,1.5,-1.35,-.85,R,'='+Y,.9)
    fantail(f,[(1.7,-.22),(1.7,.44),(2.4,1.45),(3.15,1.95),(3.45,1.7),(3.15,.15),(3.45,-1.0),(3.1,-1.25),(2.3,-.8)],R,'='+Y,2.95,.15)
    return f
