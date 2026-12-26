from mixkit import *
SCALE=1
def tube(f,P,R,col,n=6):
    """thick bent rod in the x-z plane: one closed shape through points P with radii R"""
    P=[V(p) for p in P]; vs=[]
    for i,(p,r) in enumerate(zip(P,R)):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=t.cross(V((0,1,0))).normalized(); b=t.cross(a)
        vs+=[p+(a*math.cos(k*2*math.pi/n+math.pi/n)+b*math.sin(k*2*math.pi/n+math.pi/n))*r for k in range(n)]
    m=len(P); f.add(vs,[tuple(range(n-1,-1,-1)),tuple(range((m-1)*n,m*n))]+[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(m-1) for k in range(n)],[col[0],col[-1]]+[col[i] for i in range(m-1) for k in range(n)])
def make():
    f=Fish('VikingPike'); G='#79ab63';L='#e4edc0';D='#356033';I='#9aa3b5';I2='#c3cbdb';H='#f5e3bd';H2='#dcbf85';O='#e8742c';O2='#c4551c';Y='=#ffc23a';W=WHITE;K='=#20291f';B='#9a6236'
    def coat(p,n,i,j):
        """dark pike arrows across the back, pointing to the nose"""
        if p.z>-.35 and p.y>-.3 and (p.y-abs(p.x)*.5+.2)%.9<.42: return soft(D,p,.04)
        if abs(n.z)<.75 and abs(n.x)>.5 and i%2==0 and (j+i//2)%2==0: return '#c3dc8c'     # pale pike spots on the sides
        return soft(G,p,.05)
    b=Body([(-2.2,1.2,1.0,-.95,.2,.2,.2),(-1.85,1.38,1.14,-1.12,.26,.36,.38),(-.5,1.34,1.12,-1.14,.28,.4,.42),(.9,1.06,.98,-.94,.26,.34,.36),(2.0,.7,.74,-.6,.18,.24,.26),(2.7,.42,.5,-.32,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-2.2
    # flat wide pike snout, dark mouth, lower jaw that sticks out with two square teeth
    Body([(-2.76,1.04,.0,-.42,.12,.08,.08),(-2.1,1.2,.1,-.44,.1,.08,.08)]).build(f,lambda i,k:patch(G,.05),front=G)
    f.box(M.Translation((0,-2.45,-.62)),1.86,.78,.3,K)
    Body([(-3.0,1.08,-.52,-.9,.08,.12,.12),(-2.0,1.22,-.52,-1.1,.08,.12,.12)]).build(f,lambda i,k:L,front=L)
    for s in (1,-1):
        f.box(M.Translation((s*.62,-2.88,-.56)),.3,.2,.4,W,.9)
    eyes(f,F,.62,.5,.62,.66,K)
    # beard: broad under the jaw, then one braid with a gold ring
    m=FRONT(-2.52,0)
    f.plate(m,[(-1.36,-.8),(-1.26,-1.2),(-.7,-1.46),(.7,-1.46),(1.26,-1.2),(1.36,-.8)],1.1,lambda p,n,i,j:soft(O2 if i%3==0 else O,p,.03),z0=-.66)
    for z,w in ((-1.56,1.12),(-2.06,.9)): f.box(M.Translation((0,-2.58,z))@M.Rotation(math.pi/4,4,'Y'),w*.8,.74,w*.8,'='+O if z<-2 else '='+O2,z0=-w*.4)
    f.box(M.Translation((0,-2.58,-2.38)),.7,.8,.22,Y,z0=-.1); f.box(M.Translation((0,-2.58,-2.46)),.5,.56,.4,'='+O,1.4,z0=-.4)
    # iron helmet: thick rim, bowl, one ridge, rivets
    m=m0=TR(0,-.98,1.02,rx=3); prism(f,m,1.5,1.5,.34,I2,10); prism(f,m,1.36,1.22,.62,I,10,z0=.3); prism(f,m,1.22,.7,.46,I,10,z0=.92)
    f.plate(m@SIDE,[(-1.5,.2),(-1.42,.98),(-.78,1.56),(.78,1.56),(1.42,.98),(1.5,.2)],.34,I2,z0=-.17)
    for a in (-60,-30,30,60): a=math.radians(a-90); f.box(m@frame((1.42*math.cos(a),1.42*math.sin(a),.17),(math.cos(a),math.sin(a),0)),.18,.18,.12,Y)
    # the big horns, out and up in three steps
    for s in (1,-1):
        q=lambda x,z:(s*x,-.98,z); prism(f,frame(q(1.05,1.62),(s,0,.05)),.7,.7,.36,I2,8,z0=0)
        tube(f,[q(1.2,1.6),q(2.15,1.62),q(2.85,2.2),q(3.05,3.2)],[.56,.6,.5,.15],[H2,H,H])
    # one round wooden shield on each side, like on a longship
    for s in (1,-1):
        m=frame((s*1.18,.55,.02),(s,.2,.12)); w=lambda p,n,i,j:soft('#b5773f' if j%2 else '#93592c',p,.03)
        prism(f,m,.92,.92,.2,I2,10); prism(f,m,.76,.76,.1,w,10,z0=.18); prism(f,m,.3,.2,.2,I2,8,z0=.26)
        f.glow=True
        for x,y,w_,h_ in ((0,.52,.12,.3),(0,-.52,.12,.3),(.52,0,.3,.12),(-.52,0,.3,.12)): f.box(m@M.Translation((x,y,.26)),w_,h_,.08,'#5af0ff')
        f.glow=False
    paddles(f,1.26,-1.15,-.5,D,L,.8)
    f.glow=True; f.box(m0@frame((0,-1.5,.62),(0,-1,.1),spin=math.pi/4),.34,.34,.14,'#5af0ff',.7); f.glow=False
    fantail(f,[(2.4,-.2),(2.4,.42),(2.95,1.1),(3.65,1.3),(3.85,1.1),(3.55,.15),(3.85,-.75),(3.6,-.95),(2.9,-.65)],D,L,3.42,.15)
    tip(f,SIDE,[(1.25,.75),(1.5,1.4),(2.1,1.62),(2.5,1.4),(2.35,.45)],.42,D,L,(-9,1.3),(9,1.3))
    return f
