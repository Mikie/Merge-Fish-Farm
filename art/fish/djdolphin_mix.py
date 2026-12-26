from mixkit import *
SCALE=.97
def make():
    f=Fish('DJDolphin'); B='#1f68d6';L='#d4ecff';D='#123f8c';S='#8fd6ff';E='#e4f1ff';B2='#4a90ee';K='#262634';K2='=#4b4b64';P='#ff4fb4';I='=#141428'
    WAVE=(.5,.95,.65,1.3,.8,1.1,.5,.8,.35)
    def coat(p,n,i,j):
        """a sound wave down the back: light bars of different width"""
        a=math.floor((p.y+2.1)/.3)
        if n.z>.25 and p.y>-.6 and a%2==0 and abs(p.x)<WAVE[(a//2)%9]: return soft(S,p,.02)
        return soft(B,p,.05)
    # one jumping arc: head high, back humped, tail down
    b=Body([(-1.9,1.14,1.24,-1.0,.22,.2,.2),(-1.55,1.32,1.46,-1.2,.3,.36,.4),(-.5,1.34,1.6,-1.24,.3,.4,.46),(.6,1.12,1.4,-1.06,.28,.36,.42),(1.5,.8,.86,-.98,.2,.26,.3),(2.2,.5,.16,-1.04,.14,.16,.18),(2.75,.36,-.4,-1.16,.1,.1,.12)])
    b.build(f,lambda i,k:L if k in(3,4,5) else coat,front=B); F=-1.9
    eyes(f,F,.62,.62,.66,.78,I); cheeks(f,F,.93,-.06,'=#ff7fb0',.3,.22)
    # beak: thick upper snout, open mouth, lower jaw
    q=lambda x,y,z0,z1:[(-x,y,z0),(x,y,z0),(x,y,z1),(-x,y,z1)]
    hexa(f,q(.6,-1.8,-.4,.14),q(.44,-2.66,-.36,.06),B2); hexa(f,q(.44,-2.65,-.36,.06),q(.3,-3.0,-.3,-.04),B2)
    mark(f,FRONT(F,0),[(-.8,-.3),(-.62,-.84),(.62,-.84),(.8,-.3),(.62,-.3),(-.62,-.3)],I,.03)       # corners of the smile
    hexa(f,q(.58,-1.8,-1.06,-.8),q(.34,-2.76,-.98,-.76),L)
    hexa(f,q(.3,-1.9,-.84,-.66),q(.22,-2.7,-.78,-.62),'=#ff7f9e')
    # huge headphones: band over the head, cups on the sides
    def arch(m,ro,ri,a0,a1,d,col,n=10):
        A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; g=lambda v,e:math.copysign(abs(v)**e,v)
        P=lambda a,r:(r[0]*g(math.cos(a),.72),r[1]*g(math.sin(a),.72))
        f.plate(m,[P(a,ro) for a in A]+[P(a,ri) for a in A[::-1]],d,col,z0=-d/2)
    m=frame((0,-.72,.4),(0,-1,0)); arch(m,(1.86,1.86),(1.44,1.14),0,180,.86,K)
    f.glow=True; arch(m,(1.93,1.93),(1.74,1.74),28,152,.26,P); f.glow=False
    for s in (1,-1):
        c=frame((s*1.2,-.72,.4),(s,0,0)); prism(f,c,1.0,1.0,.36,K2,8); prism(f,c,.98,.86,.52,K,8,z0=.34)
        f.glow=True; ring(f,c@M.Translation((0,0,.86)),.55,.24,.2,P,8); f.glow=False
        for n,(y,h) in enumerate(((.62,.5),(.95,.95),(1.28,.6))):            # sound bars
            p,nn=b.surf(2 if s>0 else 6,y,.5); f.glow=True; f.box(frame((p.x,y,.1-.18*n),nn),.2,h,.12,P,z0=-.04); f.glow=False
    # turntable carried on one fin, the other fin is up in the air
    t=TR(-2.02,.42,-1.0,ry=-22,rx=14); f.box(t,1.62,1.62,.34,'#4a4a68'); prism(f,t@M.Translation((-.08,.06,0)),.68,.68,.12,'=#0e0e16',12,z0=.33)
    prism(f,t@M.Translation((-.08,.06,0)),.28,.28,.08,'='+P,8,z0=.44); f.box(t@M.Translation((-.6,-.62,.34)),.24,.24,.16,WHITE,z0=-.03); f.box(t@M.Translation((-.5,-.32,.46))@M.Rotation(-.35,4,'Z'),.12,.66,.1,WHITE,z0=-.03); f.box(t@M.Translation((.6,-.62,.34)),.22,.22,.1,'='+P,z0=-.03)
    slab(f,TR(-.85,.42,-1.0,ry=-12),[(.1,-.42),(.1,.42),(-1.7,.62),(-2.25,.2),(-2.1,-.4),(-1.4,-.6)],.3,D)
    tip(f,TR(.95,.3,-.62,ry=-24),[(-.1,-.42),(.9,-.66),(1.8,-.42),(2.15,.2),(1.7,.62),(-.1,.5)],.42,D,E,(1.55,9),(1.55,-9))
    # swept back fin and flat sideways tail
    tip(f,SIDE,[(.25,1.2),(.75,2.2),(1.45,2.65),(1.75,2.5),(1.5,1.9),(1.45,.7)],.44,D,E,(-9,2.2),(9,2.2))
    h=[(.3,-.35),(.8,.1),(1.6,.55),(1.85,1.1),(1.6,1.2),(.8,.95),(0,.62)]
    for s in (1,-1):
        q=TR(0,2.72,-.78,rx=-14,ry=-s*6); X=[(s*x,y) for x,y in h]+[(0,-.35)]; tip(f,q,X,.42,D,E,(s*1.2,9*s),(s*1.2,-9*s))
    r=M.Rotation(math.radians(-9),4,'X'); f.v=[r@p for p in f.v]; f.gv=[r@p for p in f.gv]
    return f
