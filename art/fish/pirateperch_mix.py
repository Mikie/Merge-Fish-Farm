from mixkit import *
SCALE=1
def tube(f,m,P,R,col,n=6):
    """thick bent rod lying in the local x-y plane, one closed shape"""
    P=[V((x,y,0)) for x,y in P]; vs=[]; Z=V((0,0,1))
    for i,(p,r) in enumerate(zip(P,R)):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=t.cross(Z)
        vs+=[p+(a*math.cos(k*2*math.pi/n)+Z*math.sin(k*2*math.pi/n))*r for k in range(n)]
    c=len(P); f.add(vs,[tuple(range(n-1,-1,-1)),tuple(range((c-1)*n,c*n))]+[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(c-1) for k in range(n)],col,m)
def make():
    f=Fish('PiratePerch'); G='#1fc4aa';L='#d3f8ea';D='#0b7468';T_='#a4f0d6';R='#e02a34';R2='#b01824';Y='#ffb92e';W=WHITE;K='=#1d2030';K2='#2b2f45'
    def coat(p,n,i,j):
        """broad dark perch bars over the back"""
        if p.z>-.5 and p.y>-.2 and (p.y+.1)%.95<.42: return soft(D,p,.04)
        return soft(G,p,.05)
    def cloth(p,n,i,j): return '#fff1e6' if i%3==0 and j%3==0 else soft(R,p,.04)
    b=Body([(-1.95,1.22,1.25,-1.15,.22,.2,.2),(-1.55,1.48,1.46,-1.52,.32,.46,.46),(-.4,1.52,1.52,-1.62,.34,.52,.56),(.7,1.22,1.24,-1.28,.3,.42,.48),(1.5,.72,.8,-.7,.2,.24,.3),(2.05,.42,.5,-.34,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-1.95
    # bandana wrapped tight round the head: cloth, rolled edge, knot with two tails
    Body([(-1.99,1.27,1.36,.98,.26,.05,.05),(-1.56,1.58,1.62,.86,.36,.05,.05),(-.4,1.6,1.66,.8,.38,.05,.05),(-.1,1.42,1.5,.8,.36,.05,.05)]).build(f,lambda i,k:cloth,front=cloth,back=R)
    Body([(-2.05,1.33,1.18,.9,.06,.06,.06),(-1.6,1.66,1.14,.82,.06,.06,.06),(-.4,1.7,1.04,.7,.06,.06,.06),(-.04,1.52,1.0,.68,.06,.06,.06)]).build(f,lambda i,k:R2,front=R2,back=R2)
    m=frame((1.6,-.25,.98),(1,.55,.1)); f.box(m,.62,.6,.5,R2,.8,z0=-.1)
    for a,l in ((-30,1.6),(22,1.5)):
        q=M.Translation((1.72,-.05,.98))@M.Rotation(math.radians(-48),4,'Z')@SIDE@M.Rotation(math.radians(a),4,'Z'); slab(f,q,[(0,-.16),(l*.55,-.34),(l,-.5),(l*.84,0),(l,.5),(l*.55,.34),(0,.16)],.34,R)
    # one huge eye, one patch with its strap going back under the bandana
    mark(f,FRONT(F,.3,-.6),rect(.84,.84),K); mark(f,FRONT(F,.3,-.6),rect(.36,.34,.15,.17),W,.055)
    f.plate(FRONT(F,.32,.62),[(-.42,.4),(.42,.4),(.42,-.1),(.2,-.42),(-.2,-.42),(-.42,-.1)][::-1],.16,K,z0=-.05)
    f.plate(FRONT(F,.0,0),[(.1,.86),(.3,.86),(.42,.6),(.28,.52)][::-1],.1,K,z0=-.05)
    hexa(f,[V((x,y,z)) for x,y,z in ((1.0,-2.0,.36),(1.0,-2.0,.58),(1.0,-1.9,.58),(1.0,-1.9,.36))],[V((x,y,z)) for x,y,z in ((1.36,-1.94,.4),(1.36,-1.94,.62),(1.2,-1.8,.62),(1.2,-1.8,.4))],K)
    f.box(TR(1.48,-1.1,.6,rx=8),.14,1.7,.22,K)
    # wide grin with one gold tooth
    n=8; mark(f,FRONT(F,-.46),[(-.86,.12)]+[(.86*math.cos(math.pi+math.pi*i/n),.56*math.sin(math.pi+math.pi*i/n)) for i in range(1,n)]+[(.86,.12)],K,.04)
    for i,x in enumerate((-.57,-.19,.19,.57)): f.box(FRONT(F,-.51,x),.34,.3 if abs(x)>.5 else .34,.12,'='+Y if i==2 else W)
    # earring
    ring(f,frame((-1.6,-.1,.38),(-1,0,0)),.36,.17,.17,'='+Y,8)
    # gold hook in a dark cuff instead of the left fin
    m=TR(-1.42,-1.0,-.5,ry=-72); prism(f,m,.36,.5,.62,K2,8); prism(f,m,.54,.54,.18,'='+Y,8,z0=.56)
    m=M.Translation((-2.15,-1.0,-.28))@M.Rotation(math.pi/2,4,'X')
    tube(f,m,[(0,0),(-.42,.12)]+[(-.5+.68*math.cos(math.radians(a)),.92+.68*math.sin(math.radians(a))) for a in (-90,-140,-190,-240,-290,-335)],[.25,.27,.27,.27,.26,.24,.19,.07],'='+Y)
    q=TR(1.4,-.95,-.5)@M.Rotation(-math.radians(15),4,'Y')@M.Rotation(math.radians(14),4,'Z'); tip(f,q,[(x*.9,y*.9) for x,y in ((-.1,-.36),(.8,-.5),(1.2,-.1),(1.15,.5),(.8,.66),(-.1,.4))],.42,D,L,(.76,9),(.76,-9))
    # tall top fin like a torn sail with four square points
    tip(f,SIDE,[(y+max(0,z-1.5)*.17,z) for y,z in [(-.05,1.3),(-.12,3.6),(.38,3.66),(.42,2.75),(.6,2.75),(.74,3.3),(1.2,3.26),(1.12,2.35),(1.28,2.35),(1.5,2.8),(1.92,2.68),(1.74,1.85),(1.86,1.85),(2.12,2.2),(2.46,2.0),(1.9,.45),(.6,.9)][::-1]],.52,D,T_,(-9,3.0),(9,3.0))
    fantail(f,[(1.75,-.2),(1.75,.42),(2.3,1.1),(3.05,1.35),(3.25,1.2),(2.95,.15),(3.25,-.75),(2.95,-.95),(2.25,-.65)],D,T_,2.86,.15)
    return f
