from mixkit import *
SCALE=1
def make():
    f=Fish('GhostGrouper'); W='#f4f6ff';A='#d9dcfc';S='#adb0f2';T2='#8281e0';K='=#2a1838';C='=#8fe6ff';G='#ffb52e';D='#8a5a14';L='#ffd84a'
    def fade(p,wave=0):
        """clean steps from white to spirit blue, towards the tail and the hem"""
        k=max((p.y+.3*abs(p.x)+.15)/.62, (-.3-p.z)/.45)
        return W if k<0 else A if k<1 else S if k<2 else T2
    sheet=lambda p,n,i,j:soft(fade(p),p,.025)
    b=Body([(-2.45,1.62,1.75,-1.0,.44,.2,.2),(-2.05,1.94,2.14,-1.2,.62,.2,.2),(-.7,2.0,2.28,-1.2,.66,.2,.2),(.5,1.76,1.94,-1.1,.56,.2,.2),(1.4,1.3,1.3,-1.0,.42,.2,.2),(2.05,.8,.55,-.8,.26,.16,.16)])
    b.build(f,lambda i,k:K if k==4 else sheet,front=W); F=-2.45
    # hem: one skirt all the way round, flared, with square waves
    R=[(0,-2.46),(.86,-2.46),(1.62,-2.4),(1.98,-1.8),(2.02,-1.0),(1.96,-.2),(1.78,.55),(1.45,1.3),(.85,1.95),(0,2.05)]; R=R+[(-x,y) for x,y in R[-2:0:-1]]; n=len(R)
    def out(i): 
        a,c=V(R[i-1]),V(R[(i+1)%n]); d=(c-a).normalized(); return V((d.y,-d.x))
    for i in range(n):
        j=(i+1)%n; p,q=V(R[i]),V(R[j]); o,u=out(i),out(j); top=-.62; long_=i%2==0; l=1.95 if long_ else 1.5
        P=lambda v,o,z,k:V((v.x+o.x*k,v.y+o.y*k,z))
        hexa(f,[P(p,o,-l,-.02),P(q,u,-l,-.02),P(q,u,-l,.3),P(p,o,-l,.3)],[P(p,o,top,-.4),P(q,u,top,-.4),P(q,u,top,.02),P(p,o,top,.02)],[('='+W if long_ else '='+S) if R[i][1]<-.6 else ('='+S if long_ else '='+T2)]*6)
    # face: huge friendly O with thick grouper lips
    for s in (1,-1):
        mark(f,FRONT(F,1.02,s*.8),rect(.86,1.02),K); mark(f,FRONT(F,1.02,s*.8),rect(.36,.4,.14,.22),C,.055); mark(f,FRONT(F,.18,s*1.24),rect(.4,.26),'=#ffa6c8',.03)
    m=FRONT(F,-.3); ring(f,m,.74,.32,.62,T2,10); mark(f,m,ngon(.64,10,math.pi/10),K,.06); f.box(m@TR(0,-.32,.05),.58,.3,.12,'=#ff7f9e')
    # the sheet trails off into a ragged three-point ghost tail
    fantail(f,[(1.5,-.6),(1.5,.6),(2.3,1.35),(3.5,2.35),(3.35,1.25),(3.85,.55),(3.25,.0),(3.55,-1.15),(2.4,-1.0)],S,T2,2.95,None,.7,1.35)
    # tall back fin with three waves
    tip(f,SIDE,[(-1.15,1.95),(-.75,3.0),(-.3,2.75),(.1,3.3),(.5,2.7),(.95,2.85),(1.25,2.0),(1.3,1.2)],.7,S,T2,(-9,2.6),(9,2.6))
    # sheet arms: one waves, one holds the lantern
    for s in (1,-1):
        E=lambda x,z,w,h,y=-1.35:[V((s*x,y-w,z-h)),V((s*x,y+w,z-h)),V((s*x,y+w,z+h)),V((s*x,y-w,z+h))]
        z=.6 if s<0 else 1.0; hexa(f,E(1.7,.15,.5,.42),E(2.45,z*.75,.42,.3),A); hexa(f,E(2.45,z*.75,.42,.3),E(3.2,z,.36,.26),S)
    c=TR(-2.95,-1.4,.0); f.box(c,.14,.3,.42,'='+D,z0=0); f.box(c,.3,.14,.3,'='+D,z0=-.22)
    prism(f,c,.78,.28,.38,'='+G,4,z0=-.55); prism(f,c,.8,.8,.14,'='+D,4,z0=-.66); prism(f,c,.8,.8,.22,'='+G,4,z0=-1.86); f.glow=True; f.box(c,.82,.82,1.06,L,z0=-1.7); f.glow=False
    for x in (-.45,.45):
        for y in (-.45,.45): f.box(c@TR(x,y,0),.17,.17,1.16,'='+G,z0=-1.76)
    for d in ((0,-1,0),(-1,0,0),(0,1,0)): f.plate(frame(c@(V(d)*.41+V((0,0,-1.2))),d),[(-.17,-.28),(.17,-.28),(.22,-.02),(.02,.36),(-.2,.04)],.08,'=#ff8a1c',z0=-.04)
    return f
