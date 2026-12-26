from mixkit import *
SCALE=1
def make():
    """two packed snowballs: big body, face in front; carrot nose, top hat, scarf and mitten fins"""
    f=Fish('SnowmanPuffer'); W='#f7fbff';I='#cfe2f8';K='=#23252f';H='#30344a';R='#e2303c';G='#2e9e4c';O='#ff8a1e';Y='#ffc928'
    def snow(p,n,i,j): return soft(I if n.z<-.3 else W,p,.022)
    b=Body([(-.9,1.4,1.25,-1.2,.4,.4,.4),(-.45,1.78,1.62,-1.5,.52,.52,.52),(1.0,1.78,1.62,-1.5,.52,.52,.52),(1.85,1.3,1.2,-1.1,.44,.44,.44),(2.2,.8,.72,-.62,.28,.28,.28)]); b.build(f,lambda i,k:snow,front=W,back=W)
    h=Body([(-2.55,1.12,1.2,-.98,.32,.32,.32),(-2.2,1.44,1.52,-1.3,.44,.44,.44),(-1.3,1.44,1.52,-1.3,.44,.44,.44),(-.9,1.2,1.25,-1.05,.36,.36,.36)]); h.build(f,lambda i,k:snow,front=W); F=-2.55
    eyes(f,F,.62,.52,.58,.74,K); cheeks(f,F,.98,-.02,'=#ff9db0',.3,.26)
    m=FRONT(F+.05,.04); f.box(m,.52,.52,.62,'='+O,.74); f.box(m,.386,.386,.62,'=#f0741a',.4,z0=.6)
    for x,z in ((-.66,-.34),(-.36,-.54),(0,-.62),(.36,-.54),(.66,-.34)): f.box(FRONT(F,z,x),.24,.24,.12,K,z0=-.05)
    # scarf in the gap between the balls, with two fringed ends blowing back
    n=10; A=ngon(1.72,n,math.pi/n); q=frame((0,-1.0,.05),(0,1,0)); prism(f,q,1.78,1.84,.66,R,10,z0=-.28)
    for i in range(0,10,2):
        a=(i+.5)*2*math.pi/10+math.pi/10; 
    for k,(z,y,l) in enumerate(((.55,-.75,2.0),(-.1,-.7,1.55))):
        mm=TR(1.8,y,z,rz=-10,ry=0); f.box(mm@M.Rotation(-math.pi/2,4,'X'),.3,.62,l*.6,R); f.box(mm@M.Translation((0,l*.6,0))@M.Rotation(-math.pi/2,4,'X'),.3,.62,l*.22,'=#ffffff'); f.box(mm@M.Translation((0,l*.82,0))@M.Rotation(-math.pi/2,4,'X'),.3,.62,l*.18,G)
    # tall top hat with a holly band
    m=TR(0,-1.75,1.46,rx=-4,ry=6); prism(f,m,1.42,1.42,.24,H,10,z0=-.06); prism(f,m,.98,1.06,1.5,H,10,z0=.15); prism(f,m,1.04,1.05,.36,R,10,z0=.18)
    q=m@FRONT(-1.0,.42,.0); 
    for s in (1,-1): f.plate(q,[(s*x,z) for x,z in ((0,0),(.28,.24),(.62,.2),(.74,0),(.6,-.18),(.26,-.2))],.2,'='+G,z0=-.02)
    f.box(q,.3,.3,.3,'=#ff3a44',z0=.0)
    # one lit snowflake set into the back with a coal button
    f.glow=True; f.plate(TR(0,.42,1.62),star(.98,k=.5,n=6),.3,'#58d0ff',z0=-.16); f.glow=False; 
    # big ice spikes that break the outline on every side
    for k,ys in ((1,(-.05,1.15)),(7,(-.05,1.15)),(2,(.95,)),(6,(.95,)),(3,(.45,)),(5,(.45,))):
        for y in ys: p,nn=b.surf(k,y,.5); f.box(frame(p,nn,(0,1,0)),.86,.86,.95,'=#4aaae8',.22,z0=-.1)
    p,nn=b.surf(0,1.5,.5); f.box(frame(p,nn+V((0,.35,0)),(0,1,0)),.8,.8,.9,'=#4aaae8',.22,z0=-.1)
    # stick arms with green mittens
    for s in (1,-1):
        a=V((s*1.4,-.45,-.25)); c=V((s*2.3,-1.0,.3)); f.box(frame(a,c-a),.26,.26,(c-a).length,'=#6b4326'); m=frame(c,c-a,(0,0,1)); f.box(m,.72,.66,.2,'=#ffffff',z0=-.12); f.box(m,.74,.62,.7,G,.86,z0=.06); f.box(m@M.Translation((0,.36,.2)),.26,.34,.36,G)
    fantail(f,[(2.0,-.2),(2.0,.4),(2.45,.95),(3.0,1.15),(3.2,.95),(3.0,.1),(3.2,-.65),(2.95,-.8),(2.45,-.6)],'#3f9fe0','=#bfe6ff',2.75,.1,.5,1.5)
    return f
