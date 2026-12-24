from mixkit import *
SCALE=.95
def make():
    f=Fish('BowBetta'); P='#ff62b0';L='#ffc9e4';D='#b8327f';R='#e8203f';R2='=#a8122c';G='=#ffb52e'
    def coat(p,n,i,j):
        """pale diamonds in a row down the back"""
        if n.z>.3 and p.y>-.6 and abs(p.x)+abs((p.y+.6)%1.1-.55)<.47: return soft(L,p,.03)
        return soft(P,p,.05)
    b=Body([(-2.4,1.1,1.12,-.6,.2,.12,.12),(-2.1,1.22,1.26,-1.1,.24,.4,.45),(-1.0,1.2,1.24,-1.2,.24,.42,.5),(.1,1.0,1.02,-1.0,.24,.36,.44),(1.0,.66,.72,-.6,.18,.24,.28),(1.6,.42,.5,-.3,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=P); F=-2.4
    eyes(f,F,.66,.46,.64,.8,'=#3a1030'); cheeks(f,F,.84,-.2,'=#ff2f7e',.34,.22); smile(f,F,-.1,.34,.42,'=#3a1030')
    for s in (1,-1):                                         # eyelashes
        for z,a in ((.93,34),(.68,12)): f.box(FRONT(F+.02,z,s*1.13)@M.Rotation(s*math.radians(a),4,'Z'),.3,.13,.14,'=#3a1030',z0=-.06)
    # the giant bow, as wide as the body
    m=TR(0,-1.5,1.62,rx=-8)
    for s in (1,-1):
        pt=lambda x,h,d:[m@V((s*x,y,z)) for y,z in ((-d,-h),(d,-h),(d,h),(-d,h))]
        hexa(f,pt(.18,.2,.26),pt(.95,.62,.42),R); hexa(f,pt(.94,.62,.42),pt(1.42,.46,.36),R)
        for d in (1,-1): f.plate(m@M.Translation((s*.72,d*.36,0))@M.Rotation(math.pi/2,4,'X'),[(s*x,z) for x,z in ((-.28,-.1),(.4,-.26),(.4,.26),(-.28,.1))],.16,R2,z0=-.08)
        slab(f,m@TR(s*.34,.34,-.12,rx=-28,rz=s*18),[(-.2,0),(.2,0),(.3,.95),(0,.76),(-.3,.95)],.2,R)
    f.box(m,.62,.86,.62,G,z0=-.31)
    # flowing fan tail in three drooping steps, and a skirt fin
    fantail(f,[(1.3,-.2),(1.3,.4),(1.95,1.45),(2.9,1.6),(3.5,1.05),(3.25,.4),(3.7,-.1),(3.4,-.6),(3.5,-1.3),(2.6,-1.4),(1.9,-.75)],D,L,2.75)
    tip(f,SIDE,[(-1.2,-1.0),(1.1,-.6),(1.7,-1.35),(1.0,-1.3),(.75,-1.7),(.1,-1.5),(-.2,-1.75),(-.8,-1.45)][::-1],.36,D,L,(9,-1.38),(-9,-1.38))
    tip(f,SIDE,[(-.35,1.0),(.2,1.75),(1.0,1.95),(1.45,1.7),(1.2,.6)],.4,D,L,(-9,1.55),(9,1.55))
    paddles(f,1.08,-1.1,-.45,D,L,.85)
    return f
