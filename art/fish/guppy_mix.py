from mixkit import *
def make():
    f=Fish('Guppy'); O='#ff7f0e';B='#ffe6b0';R='#f4431f';Y='#ffcf2e';K='#35160c';W='#ffffff';P='#ff7f86'
    b=Body([(-2.45,1.4,1.3,-.72,.1,.1,.1),(-2.12,1.42,1.36,-1.3,.1,.42,.5),(-.75,1.42,1.36,-1.42,.1,.45,.55),
            (-.6,1.2,1.24,-1.34,.1,.4,.5),(.5,1.08,1.1,-1.14,.1,.4,.5),(.62,.9,.98,-1.0,.1,.34,.44),(1.45,.52,.62,-.5,.08,.2,.25),(1.95,.4,.52,-.3,.08,.12,.15)])
    b.build(f,lambda i,k:B if k in(3,4,5) and 0<=i<6 else O,front=O)
    studs4(f,-1.62,1.36,O)
    # face: big, flat and on the front
    F=-2.45
    for s in (1,-1):
        mark(f,FRONT(F,.42,s*.9),rect(.66,.84),K); mark(f,FRONT(F,.42,s*.9),rect(.24,.26,.12,.2),W,.055)
    arc=lambda r,ry,n=8:[(r*math.cos(math.pi+math.pi*i/n),ry*math.sin(math.pi+math.pi*i/n)) for i in range(n+1)]
    mark(f,FRONT(F,.14),arc(.5,.68),K); mark(f,FRONT(F,-.27),[(-.3,.05),(-.26,-.12),(-.12,-.21),(.12,-.21),(.26,-.12),(.3,.05),(.14,.12),(-.14,.12)],P,.055)
    # the tall sail is the one thing you remember
    tip(f,SIDE,[(-.72,1.1),(-.1,2.45),(.75,3.3),(1.6,3.55),(1.34,2.3),(1.2,.75)],.52,R,Y,(-1,2.95),(2,2.75))
    # notched fan tail on a narrow root
    slab(f,SIDE,[(1.75,-.2),(1.75,.42),(2.4,1.45),(3.3,1.95),(3.5,1.8),(3.5,.95),(3.02,.12),(3.5,-.6),(3.42,-1.4),(2.45,-1.05)],.46,R)
    for s in (1,-1):                                         # little waving paddles
        m=M.Translation((s*1.3,-1.25,-.5))@M.Rotation(-s*math.radians(14),4,'Y')@M.Rotation(s*math.radians(14),4,'Z')
        slab(f,m,[(s*x,y) for x,y in ((-.1,-.34),(.85,-.52),(1.25,-.2),(1.2,.42),(.9,.6),(-.1,.36))],.42,O)
    return f
