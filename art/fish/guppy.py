from fishkit import *
SIDE=M(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))      # fin plane: local x = length (tail +), y = up
def make():
    f=Fish('Guppy'); O='#ff8a1f';L='#ffb636';B='#ffe9bd';D='#c9430d';F='#f4511e';T='#ffd43b';K='#3a1a14';W='#ffffff'
    # y, halfwidth, top, bottom, cut x, cut z.  The second station is far out, so both cheeks are big angled planes for the eyes
    b=Loft([(-2.55,.74,.78,-.95,.36,.3),(-1.7,1.55,1.4,-1.42,.38,.27),(-.7,1.66,1.55,-1.52,.38,.27),(.2,1.45,1.42,-1.4,.38,.27),
            (1.0,.92,.98,-.9,.38,.28),(1.6,.5,.6,-.48,.36,.28)])
    b.build(f,lambda i,k:{0:L,1:O,7:O,2:O,6:O,3:B,5:B,4:B}[k],front=O)
    b.studs(f,(0,),-1.35,.75,L,skip=lambda p:abs(p.x)<.3 and p.y>-.9)
    b.studs(f,(1,7),-1.25,.75,O)
    b.studs(f,(2,6),-.05,.75,O)
    # tail: broad guppy fan with a sunny edge
    f.box(M.Translation((0,1.55,.06)),.8,.5,.86,D,z0=-.43)
    fan=[(1.55,.42),(2.1,1.15),(2.7,1.85),(3.12,1.95),(2.98,1.1),(2.76,.72),(3.06,.3),(3.06,-.2),(2.76,-.6),(2.98,-.98),(3.1,-1.62),(2.7,-1.55),(2.1,-.98),(1.55,-.3)]
    tipped(f,SIDE,fan,.46,F,T,(2.62,3),(2.62,-3))
    # sail fin, leaning back
    sail=[(-1.0,1.3),(-.55,2.2),(.1,2.78),(.95,2.95),(1.18,2.72),(.8,2.0),(.86,.9)]
    tipped(f,SIDE,sail,.46,F,T,(-1,2.35),(1.4,2.35))
    def pair(s):
        a=M.Translation((s*1.45,-.35,-.55))@M.Rotation(s*math.radians(-30),4,'Y')
        P=[(s*x,y) for x,y in ((0,-.38),(.5,-.42),(.84,-.05),(.86,.5),(.45,.62),(0,.42))]
        c=(s*.52,-2*s),(s*.52,2*s)
        tipped(f,a,P,.32,F,T,c[1],c[0],.1)
        q=M.Translation((s*.6,.1,-1.25))@M.Rotation(s*math.radians(14),4,'Y')@SIDE
        f.fin(q,[(-.35,.1),(.35,.1),(.7,-.42),(.15,-.38)],.26,F,.08)
        # eye lies flat on the cheek plane: thin dark frame, white, big pupil, warm iris, one glint
        p,n=b.surf(2 if s>0 else 6,-2.1,.36 if s>0 else .64)
        e=frame(p,n); 
        f.box(e,1.04,1.2,.17,K,.93,z0=-.1)
        f.box(e,.9,1.06,.05,W,.97,z0=.06)
        f.box(e@M.Translation((-s*.07,-.03,0)),.7,.88,.05,K,.97,z0=.1)
        f.box(e@M.Translation((-s*.07,-.29,0)),.54,.24,.04,'#f58a1f',.97,z0=.14)
        f.box(e@M.Translation((-s*.07-.13,.2,0)),.27,.29,.05,W,1,z0=.14)
        # cheek
        p,n=b.surf(2 if s>0 else 6,-1.62,.93 if s>0 else .07); f.box(frame(p,n),.42,.24,.08,'#ff7566',.85,z0=-.02)
    both(pair)
    # big open smile
    m=frame((0,-2.55,-.36),(0,-1,0))
    f.plate(m,[(-.5,.22),(-.38,-.16),(-.18,-.34),(.18,-.34),(.38,-.16),(.5,.22)],.09,K,z0=-.04)
    f.plate(m,[(-.26,-.1),(-.14,-.27),(.14,-.27),(.26,-.1)],.05,'#ff6b6b',z0=.05)
    f.plate(m,[(-.36,.17),(-.31,.03),(.31,.03),(.36,.17)],.05,W,z0=.05)
    return f
