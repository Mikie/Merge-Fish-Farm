from mixkit import *
SCALE=1
def make():
    f=Fish('CoolCarp'); B='#2f8cf0';L='#e4f6ff';D='#1762c4';K='=#15151f';W=WHITE; O='#ff9a2b'
    def coat(p,n,i,j):
        """two racing stripes, like a cool car"""
        if n.z>.3 and .18<abs(p.x)<.6: return soft(L,p,.02)
        return soft(B,p,.05)
    b=Body([(-2.7,1.5,.78,-.62,.2,.12,.12),(-2.35,1.64,.98,-1.05,.26,.42,.4),(-1.0,1.66,1.06,-1.14,.26,.46,.44),(.4,1.4,.96,-1.0,.26,.42,.42),(1.5,.88,.7,-.62,.2,.26,.28),(2.2,.48,.48,-.32,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=B); F=-2.7
    studs4(f,-1.5,1.03,WHITE,.39,.4,.4)
    # wrap-around sunglasses, joined to the front and the sides
    for s in (1,-1):
        m=FRONT(F,.0); g=lambda pts:[(s*x,z) for x,z in pts]
        mark(f,m,g([(.12,.62),(1.5,.62),(1.5,.12),(1.3,-.16),(.6,-.16),(.3,.1),(.12,.36)]),K,.12)
        mark(f,m,[(x+s*.86,z) for x,z in ((-.42,-.02),(-.16,-.02),(.24,.5),(-.02,.5))],W,.15)
        f.box(M.Translation((s*1.6,-2.32,.23)),.26,.92,.78,K,z0=-.39); f.box(M.Translation((s*1.66,-1.4,.42)),.16,1.3,.26,K,z0=-.13)
    # one raised eyebrow and a one-sided grin
    f.box(FRONT(F+.1,.78,.8)@M.Rotation(math.radians(12),4,'Z'),.86,.2,.3,'='+D,z0=-.06)
    mark(f,FRONT(F,-.2),[(-.42,-.14),(.95,.0),(.86,-.3),(.5,-.46),(-.1,-.38)],INK,.04); mark(f,FRONT(F,-.2),[(-.2,-.15),(.84,-.04),(.78,-.2),(-.05,-.27)],W,.06)
    tip(f,SIDE,[(-.5,.8),(.1,1.5),(1.0,1.95),(1.55,1.95),(1.3,.5)],.5,D,O,(-9,1.62),(9,1.62))
    fantail(f,[(1.9,-.25),(1.9,.4),(2.6,1.25),(3.3,1.6),(3.7,1.5),(3.15,.1),(3.6,-.85),(3.2,-.95),(2.6,-.7)],D,O,3.12,.1)
    paddles(f,1.5,-1.0,-.45,D,O,1.0,8)
    return f
