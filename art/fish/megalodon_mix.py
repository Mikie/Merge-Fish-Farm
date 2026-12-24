from mixkit import *
def make():
    f=Fish('CosmicMegalodon'); S='#2a35a0';S2='#3a49c4';N='#7a35e0';B='#f2f3ff';G='#ffc42e';C='#2fe6ea';K='#120f30';W='#ffffff';R='#4a1470';T='#fff6e2'
    # upper head: wide tapered snout, eyes sit on its slanted cheeks
    h=Body([(-3.45,.82,.92,.3,.1,.08,.08),(-3.2,1.05,1.12,.22,.12,.1,.1),(-2.1,1.78,1.78,.16,.16,.12,.12),(-1.1,1.9,2.0,.05,.2,.12,.12)])
    h.build(f,lambda i,k:{0:S2,4:R}.get(k,S),front=S)
    b=Body([(-1.12,1.89,1.99,-1.96,.2,.45,.36),(-.2,1.86,1.98,-1.72,.2,.5,.5),(.9,1.42,1.6,-1.25,.2,.42,.55),(1.9,.82,1.08,-.62,.14,.26,.36),(2.6,.42,.72,-.14,.1,.1,.12)])
    # violet flank steps up over the back so it shows from above
    b.build(f,lambda i,k:B if (k==4 or k in(3,5) and i>0) and i<3 else N if i in(1,2) and k in(1,2,6,7) or (i==2 and k==0) else (S2 if k==0 else S),front=R)
    # strong lower jaw: same blue as the head so it never fades out, pale only underneath
    j=Body([(-3.4,1.08,-.92,-1.62,.1,.12,.12),(-3.1,1.36,-.92,-1.95,.1,.3,.26),(-2.2,1.78,-.9,-2.05,.1,.4,.32),(-1.0,1.88,-.8,-1.95,.1,.45,.36)])
    j.build(f,lambda i,k:R if k==0 else B if k==4 else S,front=S)
    for s in (1,-1): f.box(M.Translation((s*1.66,-1.22,-.45)),.42,.62,1.5,S,z0=-.75)   # cheek that joins both jaws
    f.box(M.Translation((0,-1.2,-.5)),3.3,.5,1.4,R,z0=-.7)
    def tooth(x,y,z,w,l,down,yaw=0): f.box(M.Translation((x,y,z))@M.Rotation(yaw,4,'Z')@M.Rotation(math.pi if down else 0,4,'X'),w,.26,l,T,.8,z0=-.08)
    for x in (-.52,.0,.52): tooth(x,-3.2,.24,.4,.46,True)
    for x in (-.7,.7): tooth(x,-3.12,-.92,.4,.44,False)
    for s in (1,-1):
        for y,x in ((-2.75,1.18),(-2.05,1.6)): tooth(s*x,y,.2,.42,.46,True,s*math.radians(62))
        for y,x in ((-2.5,1.42),(-1.85,1.6)): tooth(s*x,y,-.92,.4,.42,False,s*math.radians(72))
    # it is eating a star
    f.glow=True; f.plate(FRONT(-2.75,-.36),star(.6,k=.5),.3,G,z0=-.15); f.glow=False
    # fins
    tip(f,SIDE,[(-.75,1.8),(-.1,2.9),(.8,3.75),(1.5,3.95),(1.2,2.7),(1.3,1.1)],.55,S,C,(-1,3.25),(2,3.0))
    moon=[(2.3,.62),(2.75,1.45),(3.2,2.3),(3.55,2.65),(3.5,1.6),(3.12,.3),(3.4,-.75),(3.5,-1.4),(3.15,-1.3),(2.7,-.6),(2.3,-.08)]
    up=clip(moon,(2,.3),(4,.3)); lo=clip(moon,(4,.3),(2,.3))
    tip(f,SIDE,up,.5,S,C,(2,1.65),(4,1.65)); tip(f,SIDE,lo,.5,S,C,(4,-.8),(2,-.8))
    for s in (1,-1):
        m=M.Translation((s*1.6,-.35,-.85))@M.Rotation(s*math.radians(20),4,'Y')
        P=[(s*x,y) for x,y in ((-.2,-.6),(.75,-.35),(1.4,.55),(1.5,1.25),(.7,.85),(-.2,.6))]
        l=((s*.85,-3*s),(s*1.0,3*s)); tip(f,m,P,.44,S,C,l[1],l[0])
        pan=2 if s>0 else 6
        p,n=h.surf(pan,-2.55,.42 if s>0 else .58); e=frame(p,n)
        mark(f,e,rect(1.0,.8),K,.03); mark(f,e,rect(.72,.62,0,-.02),C,.055); mark(f,e,rect(.42,.44,-s*.08,.07),K,.08); mark(f,e,rect(.2,.2,-s*.08+.1,.18),W,.105)
        f.box(e@M.Translation((0,.5,0))@M.Rotation(s*math.radians(9),4,'Z'),1.08,.24,.24,S2,z0=-.12)
        for i in range(3):                                   # gills, painted
            y=-.98+i*.27; q=frame((s*1.88,y,.2),(s,0,0)); mark(f,q,[(s*a,c) for a,c in ((-.07,.55),(.07,.55),(.17,0),(.07,-.5),(-.07,-.5),(.03,0))],C,.05)
        for y,r in ((.28,.46),(1.1,.38),(1.75,.27)):
            p,n=b.surf(pan,y,.5); mark(f,frame(p,n),star(r,k=.5),G,.06)
    ring(f,M.Translation((0,-2.05,2.5))@M.Rotation(math.radians(8),4,'X'),.95,.3,.26,G,10)
    for p in f.v+f.gv: p.z+=.8                               # ride high so the jaw stays above water
    return f
