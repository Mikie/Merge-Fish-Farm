from mixkit import *
SCALE=.92
def make():
    """a baked cookie: thick piped icing, gumdrops down the back, candy cane fin"""
    f=Fish('GingerbreadGuppy'); G='#c97b38';D='#a55c24';L='#e2a05a';W='#fffaf0';R='#e8303c';N='#35b85a';Y='#ffcb30'
    def coat(p,n,i,j): return soft(G,p,.05)
    b=Body([(-2.4,1.36,1.3,-.8,.22,.16,.16),(-2.05,1.52,1.46,-1.32,.28,.44,.5),(-.8,1.52,1.48,-1.42,.28,.46,.55),(.4,1.24,1.22,-1.16,.24,.4,.5),(1.3,.82,.86,-.74,.18,.26,.32),(1.95,.48,.54,-.34,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-2.4
    eyes(f,F,.74,.42,.7,.84,'=#3a1a0c'); cheeks(f,F,1.02,-.32,'=#ff7a80',.38,.26); smile(f,F,-.3,.48,.5,'=#3a1a0c')
    # icing wave across the forehead and round the face edge
    m=FRONT(F,1.12); f.plate(m,[(-1.1,.14),(-1.1,-.02),(-.82,-.2),(-.55,-.02),(-.28,-.2),(0,-.02),(.28,-.2),(.55,-.02),(.82,-.2),(1.1,-.02),(1.1,.14)],.2,'='+W,z0=-.08)
    # two unbroken zigzag bands of piped icing over the sides and the back
    for y0,h in ((-.72,.2),(.5,.17)):
        Q=[]
        for k,t,z in ((2,.9,1),(2,.6,-1),(2,.3,1),(2,.02,-1),(1,.02,-1),(0,.8,1),(0,.6,-1),(0,.4,1),(0,.2,-1),(0,0,1),(7,0,1),(6,.7,-1),(6,.4,1),(6,.1,-1)):
            p,n=b.surf(k,y0+z*h,t); n2=b.surf({(2,.02):1,(1,.02):0,(0,0):7,(7,0):6}.get((k,t),k),y0+z*h,.5)[1]; o=(n+n2).normalized(); Q.append([p-o*.06+V((0,-.17,0)),p-o*.06+V((0,.17,0)),p+o*.14+V((0,.13,0)),p+o*.14+V((0,-.13,0))])
        for a,c in zip(Q,Q[1:]): hexa(f,a,c,'='+W)
    # three fat gumdrops standing on the back
    for y,z,r,c in ((-1.62,1.42,.52,R),(-.2,1.4,.62,N),(1.05,.96,.42,Y)):
        m=TR(0,y,z); prism(f,m,r*1.12,r*1.12,.16,'='+W,8,z0=-.05); prism(f,m,r,r*.86,r*.8,c,8,z0=.08); prism(f,m,r*.86,r*.42,r*.42,'='+shade(c,1.12),8,z0=.08+r*.8)
    # cookie tail: two round lobes, a bite taken out of the top one, one thin line of piped icing
    TL=[(1.6,-.3),(1.6,.46),(2.1,1.3),(2.6,1.95),(2.95,2.1),(2.98,1.78),(3.2,1.72),(3.24,1.48),(3.52,1.42),(3.62,.95),(3.4,.45),(3.0,.15),(3.35,-.2),(3.5,-.65),(3.3,-1.15),(2.85,-1.35),(2.3,-1.0)]
    fantail(f,TL,D,None,None,None,.45,1.2)
    for s in (1,-1):
        L_=[(2.0,.62),(2.5,1.3),(2.85,1.42),(3.2,1.1),(3.05,.62),(2.55,.18),(3.0,-.3),(3.12,-.7),(2.85,-1.0),(2.4,-.75),(2.0,-.3)]; hw=lambda y:(.45+.75*(y-1.6)/2.02)/2
        for a_,c_ in zip(L_,L_[1:]):
            A=V((s*hw(a_[0]),a_[0],a_[1])); C=V((s*hw(c_[0]),c_[0],c_[1])); f.box(frame(A,C-A,(s,0,0)),.17,.17,(C-A).length+.08,'='+W,z0=-.04)
        f.box(TR(s*hw(2.25),2.2,.17),.2,.34,.34,'='+R,z0=-.17)
    # candy cane side fins
    for s in (1,-1):
        q=M.Translation((s*1.35,-1.5,-.72))@M.Rotation(-s*math.radians(8),4,'Y')@M.Rotation(s*math.radians(12),4,'Z')
        X=[(s*x,y) for x,y in ((-.1,-.4),(.85,-.55),(1.35,-.2),(1.3,.45),(.9,.66),(-.1,.42))]; tip(f,q,X,.46,D,'='+W,(s*.95,3*s),(s*.95,-3*s))
    return f
