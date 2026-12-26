from mixkit import *
SCALE=.97
def make():
    f=Fish('RocketTuna'); W='#f5f7fb';W2='#c3cad8';R='#e02b2b';R2='#b01a24';Y='#ffd23a';O='#ff8a1f';C='=#2fb4ff';G='=#f2b32a';N='=#39415c';K='=#1d2136'
    def coat(p,n,i,j):
        """racing stripe along the back"""
        if n.z>.8 and abs(p.x)<.45: return soft(R,p,.03)
        return soft(W,p,.02)
    b=Body([(-1.75,1.34,1.6,-1.56,.42,.46,.46),(-1.5,1.44,1.7,-1.66,.46,.5,.5),(.1,1.42,1.62,-1.56,.46,.5,.5),(1.0,1.14,1.24,-1.2,.38,.4,.4),(1.7,.84,.9,-.86,.28,.28,.28)])
    b.build(f,lambda i,k:W2 if k==4 else coat,front=W,back=N); F=-1.75; zc=-.24
    Body([(.02,1.5,1.7,-1.64,.48,.52,.52),(.55,1.36,1.52,-1.46,.45,.48,.48)]).build(f,lambda i,k:R,front=R,back=R)      # red belt
    eyes(f,F,.6,1.18,.66,.7,K)
    # stepped nose cone, with a gritted grin wrapped around its lower half
    m=FRONT(F,zc); z=0
    for r0,r1,h,c in ((1.0,.95,.34,R2),(.9,.78,.36,R),(.8,.76,.13,'=#ffffff'),(.68,.52,.42,R),(.42,.28,.36,R),(.2,.08,.26,Y)): prism(f,m,r0,r1,h+.05,c,8,z0=z-.05); z+=h
    sec=lambda r0,r1,a0,a1,n:[(r1*math.cos(math.radians(a0+(a1-a0)*i/n)),r1*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]+[(r0*math.cos(math.radians(a1-(a1-a0)*i/n)),r0*math.sin(math.radians(a1-(a1-a0)*i/n))) for i in range(n+1)]
    mark(f,m,sec(.95,1.35,190,350,12),K,.03)
    for i in range(6): a=196+i*25; mark(f,m,sec(1.04,1.25,a,a+20.5,2),WHITE,.08)
    # round windows
    for s in (1,-1):
        c=frame((s*1.42,-.82,.12),(s,0,0)); prism(f,c,.78,.7,.24,G,10,z0=-.05); prism(f,c,.52,.52,.1,C,10,z0=.16); f.box(c@M.Translation((-.16,.18,.24)),.2,.2,.06,WHITE)
        for y in (-1.4,-.25): f.box(frame((s*1.42,y,-.85),(s,0,0)),.2,.2,.1,'='+W2,z0=-.03)
    # three swept rocket fins
    fin=[(.35,.1),(1.2,1.25),(2.3,2.1),(2.65,2.0),(2.35,.8),(1.75,-.2),(1.6,-.75),(.35,-.5)]
    for a in (0,122,-122):
        q=M.Translation((0,0,.04))@M.Rotation(math.radians(a),4,'Y')@M.Translation((0,0,1.28))@SIDE
        tip(f,q,fin,.46,R,Y,(-9,1.45),(9,1.45))
    # nozzle and a stepped flame, joined to the body
    q=frame((0,1.62,.02),(0,1,0)); prism(f,q,.7,.98,.42,N,8)
    for k in range(6):
        a=k*math.pi/3+math.pi/6; u=q@M.Rotation(a,4,'Z'); L=1.4 if k%2 else 1.1
        hexa(f,[u@V(p) for p in ((.2,-.46,.43),(.88,-.46,.43),(.88,.46,.43),(.2,.46,.43))],[u@V(p) for p in ((.2,-.4,.72),(1.0,-.4,.72),(1.0,.4,.72),(.2,.4,.72))],O)
        hexa(f,[u@V(p) for p in ((.2,-.4,.7),(1.0,-.4,.7),(1.0,.4,.7),(.2,.4,.7))],[u@V(p) for p in ((.46,-.1,L),(.72,-.1,L),(.72,.1,L),(.46,.1,L))],O)
    prism(f,q,.86,.8,.5,O,8,z0=.3)
    f.glow=True; prism(f,q,.62,.56,1.0,Y,8,z0=.34); prism(f,q,.46,.12,.62,Y,8,z0=1.3); f.glow=False
    # tuna finlets between the top fin and the face
    for y in (-.95,-.5): slab(f,SIDE,[(y-.16,1.5),(y+.16,1.5),(y+.3,2.0),(y+.1,2.0)],.3,'='+Y)
    r=M.Rotation(math.radians(-8),4,'X'); f.v=[r@p for p in f.v]; f.gv=[r@p for p in f.gv]
    return f
