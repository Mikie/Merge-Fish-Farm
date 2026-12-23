from fishkit import *
def make():
    f=Fish('CosmicMegalodon'); S='#2b2a8f';S2='#3a3cb4';N='#7b3fe0';N2='#b04cf0';D='#17143f';B='#f4f6ff';B2='#cdd6fb'
    G='#ffb52e';G2='#ffd95a';C='#37e6e0';K='#120f30';W='#ffffff';R='#a3204a'
    side=M(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
    band=lambda i,k:{0:S2,4:B,3:B,5:B}.get(k,S)
    # snout / upper jaw
    h=Loft([(-3.45,.78,.86,.22,.4,.34),(-3.05,1.2,1.24,.06,.38,.3),(-2.25,1.6,1.66,-.02,.38,.28),(-1.2,1.78,1.88,-.1,.38,.27)])
    h.build(f,lambda i,k:{0:S2,3:S,5:S,4:R}.get(k,S),front=S)
    # body. nebula steps diagonally down the flank
    b=Loft([(-1.22,1.775,1.875,-1.5,.38,.27),(-.55,1.8,1.92,-1.55,.38,.27),(.3,1.62,1.78,-1.42,.38,.27),(1.15,1.2,1.42,-1.02,.38,.28),(2.0,.72,.98,-.5,.38,.28),(2.75,.4,.68,-.12,.36,.28)])
    def bc(i,k):
        if k in(3,4,5): return B
        up={0:0,1:0,7:0,2:1,6:1}[k]; j=i-up-(1 if k==0 else 0)
        return N2 if j==1 else N if j in(0,2) else (S2 if k==0 else S)
    b.build(f,bc,front=R)
    def sc(p,k):
        for i,(a,q) in enumerate(zip(b.st,b.st[1:])):
            if a[0]<=p.y<=q[0]: return bc(i,k)
    b.studs(f,(1,7),-.88,1.6,sc,w=.36,pitch=.62)
    b.studs(f,(0,),-.88,-.7,sc,w=.36,pitch=.62)
    h.studs(f,(1,7),-1.55,-1.5,S,w=.36,pitch=.62)
    # lower jaw, tongue
    j=Loft([(-3.0,.78,-.86,-1.16,.38,.3),(-2.5,1.22,-.86,-1.46,.36,.3),(-1.15,1.6,-.62,-1.52,.36,.28)])
    j.build(f,lambda i,k:R if k==0 else (B if k in(1,7,2,6) else B2),front=B)
    f.box(M.Translation((0,-2.0,-.78)),1.1,1.3,.2,'#ff6f91',.86)
    f.box(M.Translation((0,-1.42,-.4)),2.9,.4,1.0,R,z0=-.5)
    # teeth: two rows of chunky wedges following the jaws
    def tooth(p,n,w,l,down):
        z=-1 if down else 1; m=frame(p,(0,0,z),n); f.box(m,w,.2,l,W,.38,z0=-.08)
    for x in (-.5,0,.5): tooth((x,-3.24,.17),(0,-1,0),.44,.44,True)
    for x in (-.28,.28): tooth((x,-2.88,-.9),(0,-1,0),.4,.4,False)
    for s in (1,-1):
        for y,x in ((-3.0,.98),(-2.5,1.3),(-2.0,1.5),(-1.55,1.6)): tooth((s*x,y,.08),(s,-.35,0),.42,.4,True)
        for y,x in ((-2.62,.9),(-2.15,1.2),(-1.7,1.36)): tooth((s*x,y,-.82),(s,-.35,0),.38,.36,False)
    # tail: tall moon shape
    moon=[(2.3,.75),(2.8,1.5),(3.3,2.5),(3.6,2.85),(3.55,1.7),(3.2,.6),(3.16,.05),(3.45,-.8),(3.45,-1.55),(3.2,-1.35),(2.72,-.55),(2.3,-.12)]
    up=clip(moon,(2,.3),(4,.3)); lo=clip(moon,(4,.3),(2,.3))
    mid=((2,.3),(4,.3))
    tipped(f,side,up,.46,N,C,(2,1.85),(4,1.85),.14,(mid,)); tipped(f,side,lo,.46,N,C,(4,-.85),(2,-.85),.14,(mid,))
    # back fin, tall and swept
    tipped(f,side,[(-.55,1.7),(.05,2.75),(.75,3.6),(1.22,3.72),(1.0,2.6),(1.2,1.2)],.52,S2,C,(-1,2.95),(2,2.95),.15)
    f.fin(side,[(1.55,1.1),(1.95,1.62),(2.2,1.62),(2.15,.8)],.3,N,.09)
    def pair(s):
        a=M.Translation((s*1.5,-.2,-.72))@M.Rotation(s*math.radians(24),4,'Y')
        P=[(s*x,y) for x,y in ((0,-.55),(.6,-.3),(1.0,.5),(1.08,1.15),(.55,.75),(0,.55))]
        tipped(f,a,P,.4,S2,C,*(((s*.78,2*s),(s*.78,-2*s))),.12)
        q=M.Translation((s*.62,1.25,-.8))@M.Rotation(s*math.radians(18),4,'Y')@side
        f.fin(q,[(-.3,.1),(.3,.1),(.62,-.45),(.2,-.38)],.26,S2,.08)
        # eye: friendly but proud. dark frame, white, cyan iris, pupil, glint, slanted gold lid
        e=frame((s*1.46,-2.48,.82),(s*1,-.72,.16))
        f.box(e,1.06,.98,.34,K,.95,z0=-.22)
        f.box(e,.88,.8,.05,W,.97,z0=.12)
        f.box(e@M.Translation((-s*.06,-.04,0)),.6,.68,.05,C,.97,z0=.16)
        f.box(e@M.Translation((-s*.06,-.04,0)),.42,.54,.05,K,.97,z0=.2)
        f.box(e@M.Translation((-s*.06-.07,.1,0)),.18,.2,.05,W,1,z0=.24)
        f.box(e@M.Translation((0,.47,0))@M.Rotation(s*.1,4,'Z'),1.2,.24,.44,G,.94,z0=-.2)
        # stars on the flank joined like a star map
        pts=[(2,-.1,.72,.36),(1,-.12,.42,.3),(2,.73,.34,.3),(2,1.55,.62,.24),(1,1.55,.4,.22)]
        Q=[]
        for k,y,t,r in pts:
            k2,t2=(k,t) if s>0 else ({2:6,1:7}[k],1-t)
            p,n=b.surf(k2,y,t2); (k==2) and Q.append((p,n)); f.plate(frame(p,n,spin=.2),star(r,k=.52),.16,G2,z0=-.02)
        for (p,n),(q,n2) in zip(Q,Q[1:]):
            d=q-p; f.box(frame((p+q)/2+(n+n2)*.05,n+n2,d),.08,max(.1,d.length-.5),.2,G2,1,z0=-.06)
        f.glow=True
        for i in range(3):
            p,n=b.surf(2 if s>0 else 6,-1.2+i*.0,.5); y=-1.12+i*.2
            p=V((s*1.77,y-.02,.18-.05*i)); f.box(frame(p,(s,0,0),(0,.18,1)),.1,1.0-.16*i,.1,C,.8,z0=-.03)
        f.glow=False
    both(pair)
    # forehead armour with the one cyan gem
    fr=frame((0,-2.62,1.47),*[(0,-.42,1),(0,-1,0)])
    f.plate(fr,[(-.62,-.62),(.62,-.62),(.72,.1),(.34,.62),(0,.86),(-.34,.62),(-.72,.1)],.17,G,z0=-.05)
    f.plate(fr,[(-.42,-.42),(.42,-.42),(.48,.08),(.2,.44),(0,.58),(-.2,.44),(-.48,.08)],.07,G2,z0=.12)
    f.glow=True; f.plate(fr@M.Translation((0,.02,0)),ngon(.27,6,math.pi/6),.2,C,z0=.14); f.glow=False
    # halo with planets, tipped back
    hm=M.Translation((0,-1.75,2.42))@M.Rotation(math.radians(9),4,'X')
    ring(f,hm,1.02,.24,.2,G2,14)
    for a,r,c in ((2.55,.24,N2),(.45,.19,C),(-1.35,.16,'#ff7ab8')):
        p=hm@V((1.02*math.cos(a),1.02*math.sin(a),0)); f.box(M.Translation(p)@M.Rotation(.5,4,'Z'),2*r,2*r,2*r,c,1,z0=-r)
    return f
