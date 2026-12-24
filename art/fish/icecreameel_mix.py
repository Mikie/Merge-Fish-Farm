from mixkit import *
SCALE=1
def make():
    f=Fish('IceCreamEel'); P='#ff8fc2';V_='#fff0c8';B='#7fd4ff';W1='#e09a4c';W2='#b0662a';K='=#4a1d2e';W='=#ffffff';R='#e0203a';T_='=#ff5a86'
    # three scoops, then a waffle cone that swims in an S and ends in the point
    def scoop(a,b,w,col):
        a,b=V(a),V(b); q=[(k,m) for k,m in ((-.08,.8),(.2,1),(.8,1),(1.08,.8))]
        Worm([tuple(a.lerp(b,k))+(w*m,w*m*.98) for k,m in q]).build(f,lambda i,k:col)
    scoop((.3,-1.72,0),(.86,-.86,0),1.12,V_); scoop((.86,-.86,0),(1.02,.12,0),1.06,B)
    waf=lambda p,n,i,j: W2 if i%3==0 or j%3==0 else soft(W1,p,.05)
    c=Worm([(1.03,.05,0,1.2,1.1),(.98,.42,0,1.16,1.06),(.72,1.1,0,.94,.9),(.12,1.85,.02,.74,.72),(-.62,2.45,.08,.54,.54),(-1.4,2.8,.2,.34,.36),(-2.1,2.75,.4,.12,.14)])
    c.build(f,lambda i,k:'='+W2 if i==0 else waf)
    h=Body([(-3.45,1.26,1.12,-.8,.24,.3,.3),(-3.1,1.42,1.34,-1.08,.34,.42,.4),(-1.95,1.42,1.36,-1.08,.34,.42,.4),(-1.5,1.12,1.06,-.82,.34,.4,.36)])
    h.build(f,lambda i,k:P,front=P)
    F=-3.45
    for s in (1,-1):                                         # sleepy, happy eyes
        mark(f,FRONT(F,.24,s*.74),rect(.66,.6),K); mark(f,FRONT(F,.18,s*.74),rect(.2,.2,.14,.08),W,.055); mark(f,FRONT(F,.5,s*.74),rect(.78,.26),'='+shade(P,.86),.09)
        mark(f,FRONT(F,-.2,s*.94),rect(.34,.2),T_,.03)
        q=M.Translation((s*1.25,-2.2,-.45))@M.Rotation(-s*math.radians(12),4,'Y'); slab(f,q,[(s*x,y) for x,y in ((-.1,-.3),(.7,-.3),(1.0,.1),(.8,.5),(-.1,.36))],.36,V_)
    mark(f,FRONT(F,-.08),[(-.3,.05),(.3,.05),(.3,-.1),(.16,-.24),(-.16,-.24),(-.3,-.1)],K,.04); f.box(FRONT(F,-.3,.05),.3,.42,.16,T_,z0=0)
    # cherry and wafer stick
    for z,w in ((1.3,.62),(1.46,.86),(1.98,.6)): f.box(M.Translation((-.12,-2.55,z)),w,w,.26 if w<.8 else .56,'='+R)
    f.box(M.Translation((-.3,-2.75,1.99)),.2,.2,.29,W); f.box(M.Translation((-.05,-2.5,2.2))@M.Rotation(.35,4,'Y'),.13,.13,.6,'=#5d8a2e')
    f.box(M.Translation((.72,-2.0,1.0))@M.Rotation(.42,4,'Y')@M.Rotation(-.25,4,'X'),.36,.36,1.75,'=#7a4424'); f.box(M.Translation((.72,-2.0,1.0))@M.Rotation(.42,4,'Y')@M.Rotation(-.25,4,'X'),.4,.4,.2,'=#fff0c8',z0=1.15)
    # chunky sprinkles, only on the pink scoop
    for i,(k,y,t,a) in enumerate(((0,-3.0,.14,.5),(0,-2.05,.2,-.6),(0,-3.0,.82,-.4),(2,-2.9,.72,.6),(2,-2.35,.35,-.5),(6,-2.9,.28,-.6),(6,-2.35,.65,.5),(1,-2.5,.5,.2),(7,-2.5,.5,.9))):
        p,n=h.surf(k,y,t); f.box(frame(p,n,spin=a),.46,.16,.13,'='+(Y_ if i%2 else B),z0=-.05)
    # flowing fin along the cone
    slab(f,M.Translation((.12,1.85,0))@M.Rotation(math.radians(38),4,'Z')@M.Translation((0,-1.85,0))@SIDE,[(1.0,.6),(1.3,1.5),(2.1,1.75),(2.75,1.35),(2.5,.45)],.4,P)
    return f
Y_='#fff27a'
