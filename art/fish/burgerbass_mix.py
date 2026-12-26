from mixkit import *
SCALE=.92
H=[(.62,-1),(.88,-.86),(1,-.56),(1,.56),(.88,.86),(.62,1)]; OL=H+[(-x,y) for x,y in H[::-1]]; SX,SY=2.1,1.95
def ringat(z,k,ol=OL): return [V((x*SX*k,y*SY*k,z)) for x,y in ol]
LEAF=[(1.7,-.75),(1.7,.35),(2.15,1.2),(2.45,1.2),(2.8,2.0),(3.15,1.85),(3.65,2.3),(3.75,1.65),(4.15,1.45),(3.85,.85),(4.2,.4),(3.85,-.05),(4.05,-.6),(3.6,-.8),(3.5,-1.3),(3.0,-1.1),(2.65,-1.35),(2.4,-.95),(2.1,-1.05)]
def stack(f,rings,cols):
    n=len(rings[0]); vs=[p for r in rings for p in r]; fs=[tuple(range(n-1,-1,-1)),tuple(range((len(rings)-1)*n,len(rings)*n))]; cs=[cols[0],cols[-1]]
    for a in range(len(rings)-1):
        for i in range(n): fs.append((a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i)); cs.append(cols[a])
    f.add(vs,fs,cs)
def make():
    f=Fish('BurgerBass'); B='#e8a046';B2='#f4c67c';T='#cf7a2a';S='=#fff3d2';G='#5fd03c';G2='#b4f07a';P='#6a3a20';C='=#ffc933';R='#e8392f';K='=#35160c'
    stack(f,[ringat(-1.55,.8),ringat(-1.32,.98),ringat(-.78,1.0)],[B,B2,B2])
    # wavy lettuce: every other point out and up
    W=[]
    for i,(x,y) in enumerate(OL):
        a=OL[(i+1)%12]; W+=[(x,y),((x+a[0])/2,(y+a[1])/2)] if abs(x-a[0])+abs(y-a[1])<1 else [(x,y),(x*.67+a[0]*.33,y*.67+a[1]*.33),(x*.33+a[0]*.67,y*.33+a[1]*.67)]
    if len(W)%2: W.append(((W[-1][0]+W[0][0])/2,(W[-1][1]+W[0][1])/2))
    wav=lambda z,k,d:[V((x*SX*(k+(.13 if i%2 else 0)),y*SY*(k+(.13 if i%2 else 0)),z+(d if i%2 else -d))) for i,(x,y) in enumerate(W)]
    stack(f,[wav(-.86,1.02,-.08),wav(-.66,1.08,-.1),wav(-.46,1.02,-.08)],[G,G2,G])
    stack(f,[ringat(-.6,1.0),ringat(-.5,1.05),ringat(-.12,1.05),ringat(-.04,1.0)],[P]*3)
    stack(f,[ringat(-.08,1.08),ringat(.1,1.08)],[C])
    for s in (1,-1): f.plate(frame((s*SX*1.06,-.55,.08),(s,0,0)),[(-.95,0),(0,-.95),(.95,0)],.14,C)
    f.plate(frame((.55,SY*1.06,.08),(0,1,0)),[(-.95,0),(0,-.95),(.95,0)],.14,C)
    stack(f,[ringat(.08,1.0),ringat(.14,1.04),ringat(.32,1.04),ringat(.38,1.0)],['='+R]*3)
    # the top bun is hinged at the back, so the burger opens into a laughing mouth
    m=M.Translation((0,SY,.34))@M.Rotation(math.radians(-12.5),4,'X')@M.Translation((0,-SY,0))
    stack(f,[ringat(.3,.95),[m@p for p in ringat(.1,.95)]],['=#3c0a22'])
    f.box(M.Translation((0,-1.75,.36)),.95,.95,.2,'=#ff7f86'); hexa(f,[(-.47,-2.02,.56),(.47,-2.02,.56),(.47,-2.24,.56),(-.47,-2.24,.56)],[(-.36,-2.1,-.3),(.36,-2.1,-.3),(.36,-2.3,-.3),(-.36,-2.3,-.3)],'=#ff7f86')
    t=Fish('t'); lv=[(0,.96),(.2,1.03),(1.18,1.03),(1.56,.88),(1.86,.6),(1.96,.36)]; Rg=[ringat(z,k) for z,k in lv]
    stack(t,Rg,[B2,B,T,T,T]); F=-SY*1.03
    eyes(t,F,.7,.72,.76,.88,K); cheeks(t,F,1.08,.2,'=#ff7f66',.34,.22)
    for s in (1,-1): t.box(FRONT(-1.86,.06,s*.24)@M.Rotation(math.pi,4,'Z'),.46,.74,.18,WHITE,z0=-.08)
    def seed(r,k,u,v,a):
        A,B_,C_,D=Rg[r][k],Rg[r][(k+1)%12],Rg[r+1][(k+1)%12],Rg[r+1][k]; p=(A.lerp(B_,u)).lerp(D.lerp(C_,u),v); n=(B_-A).cross(D-A).normalized()
        n=n if n.dot(p-V((0,0,.6)))>0 else -n; t.box(frame(p,n,spin=a),.36,.56,.17,S,.7,z0=-.05)
    for q in ((2,11,.2,.5,.3),(2,11,.8,.55,-.4),(3,11,.5,.6,1.2),(2,2,.15,.5,.5),(2,2,.8,.5,-.3),(3,2,.45,.5,1.3),(2,8,.15,.5,.5),(2,8,.8,.5,-.3),(3,8,.5,.5,1.2),(2,5,.25,.5,.2),(2,5,.75,.5,-.5),(3,5,.5,.6,1.3)): seed(*q)
    # toothpick flag
    t.box(M.Translation((0,.1,1.85)),.17,.17,1.55,'=#f3d9a0'); slab(t,TR(0,.1,0,rz=50)@SIDE,[(0,3.35),(0,2.45),(1.3,2.9)],.2,'='+R); t.box(M.Translation((0,.1,3.36)),.28,.28,.24,S)
    f.add(t.v,t.f,t.c,m)
    # leaf fins and leaf tail
    for s in (1,-1):
        q=M.Translation((s*2.0,.35,-.62))@M.Rotation(-s*math.radians(24),4,'Y')@M.Rotation(s*math.radians(10),4,'Z')
        tip(f,q,[(s*x,y) for x,y in ((-.1,-.45),(.4,-.72),(.65,-.55),(.95,-.66),(1.08,-.22),(1.28,.05),(1.04,.32),(1.0,.68),(.65,.6),(.35,.76),(-.1,.45))],.36,G,G2,(s*.8,9*s),(s*.8,-9*s))
    fantail(f,LEAF,G,G2,3.5,None,.6,1.3)
    for a in (1.7,.62,-.5): fantail(f,[(1.7,-.32),(1.7,.0),(3.42,a+.14),(3.42,a-.14)],'='+G2,None,None,None,.66,1.24)   # leaf veins
    return f
