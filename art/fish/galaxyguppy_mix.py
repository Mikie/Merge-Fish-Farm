from mixkit import *
SCALE=1
def swirl(rot,r0=.1,r1=1.0,turns=.8,n=10):
    """one galaxy arm as a flat outline: fat in the middle, pointed at the end"""
    a=[];b=[]
    for i in range(n+1):
        t=i/n; g=rot+2*math.pi*turns*t; r=r0+(r1-r0)*t**.8; w=.03+.2*math.sin(math.pi*min(1,.25+.75*t))**.8
        for o,k in ((a,r+w),(b,r-w)): o.append((k*math.cos(g),.84*k*math.sin(g)))
    return a+b[::-1]
def make():
    f=Fish('GalaxyGuppy'); N='#4329ae';U='#6a38dc';P='#ff6fd8';P2='#c94be6';B='#38b4ff';G='#ffe27a';K='=#140c3a'
    def space(p,n,i,j):
        """night body, one pink and purple galaxy band rolling over the back like the first Guppy's chevrons"""
        if n.z<-.5: return soft(U,p,.05)
        if n.z>.35 and p.y>-1.35:
            e=(p.y-abs(p.x)*.6+1.25)%1.75
            if e<.42: return soft(P,p,.03)
            if e<.85: return soft(P2,p,.03)
        return soft(N,p,.07)
    b=Body([(-2.05,1.36,1.42,-.92,.22,.16,.16),(-1.7,1.56,1.62,-1.3,.28,.46,.46),(.1,1.56,1.62,-1.36,.28,.48,.5),(1.05,1.16,1.2,-1.08,.26,.4,.46),(1.8,.7,.78,-.62,.18,.2,.24),(2.25,.44,.52,-.34,.1,.1,.12)])
    b.build(f,lambda i,k:space,front='#4a2fbc'); F=-2.05
    # face: the friendly Guppy, with star glints
    for s in (1,-1):
        mark(f,FRONT(F,.62,s*.76),rect(.8,.92),K); mark(f,FRONT(F,.7,s*.76+.06),star(.31,4,.42),WHITE,.06)
        mark(f,FRONT(F,-.08,s*1.0),rect(.36,.24),'='+P,.03)
    smile(f,F,-.02,.46,.56,K,'=#ff8fb8')
    # galaxy swirl and a tidy set of big star blocks on each side
    for s in (1,-1):
        k=2 if s>0 else 6; m=frame((s*1.56,-.78,.62),(s,0,0)); [f.plate(m,[(s*x,y) for x,y in swirl(r)],.17,c,z0=-.08) for r,c in ((.3,'='+P),(.3+math.pi,'=#ffb3ea'))]
        mark(f,m,ngon(.27,8),'='+G,.12)
        for y,z,r in ((.72,.92,.42),(1.24,.36,.3),(.1,-.72,.36),(.98,-.55,.3)):
            p,n=b.surf(k,y,max(.08,min(.92,.5))); q=frame((p.x,y,z),n); f.plate(q,star(r,4,.46),.16,'='+G,z0=-.07)
    # Saturn ring round the waist: low in front so the face stays free, high behind where it meets the tail
    m=TR(0,.2,.0,rx=23,ry=-9)
    ring(f,m,2.48,.36,.2,'='+P2,20); f.glow=True; ring(f,m,3.02,.62,.3,B,20); f.glow=False
    ring(f,m,2.72,.16,.26,'=#ffffff',20)
    for s in (1,-1): f.box(m@TR(s*1.2,0,0),1.0,.4,.2,'='+P2,z0=-.1); f.box(m@TR(s*2.0,0,0),1.0,.4,.2,'='+P2,z0=-.1)
    # little moon and star riding on the ring
    a=math.radians(228); ball(f,m@V((3.0*math.cos(a),3.0*math.sin(a),.26)),.42,lambda i,j:'=#ffd23a' if i!=2 else '=#ff9a3a',8,4)
    # tall sail in three steps, purple to pink
    sail=[(-1.0,1.3),(-.55,2.5),(.15,3.35),(1.0,3.75),(1.35,3.55),(1.05,2.6),(1.0,1.0)]
    slab(f,SIDE,clip(sail,(9,2.15),(-9,2.15)),.7,U); slab(f,SIDE,clip(clip(sail,(-9,2.15),(9,2.15)),(9,2.95),(-9,2.95)),.7,P2); slab(f,SIDE,clip(sail,(-9,2.95),(9,2.95)),.7,P)
    tail=[(1.9,-.28),(1.9,.42),(2.5,1.5),(3.1,2.05),(3.5,1.95),(3.45,1.0),(3.1,.15),(3.45,-.6),(3.35,-1.15),(2.5,-.95)]
    fantail(f,clip(tail,(2.75,-9),(2.75,9)),U,None,None,None,.4,.85); 
    fantail(f,clip(tail,(2.75,9),(2.75,-9)),P2,'#ff6fd8',3.12,None,.85,1.3)
    paddles(f,1.42,-1.0,-.62,U,P,.86,14)
    return f
