from mixkit_top import *
SCALE=1
def make():
    f=Fish('AlienAngler'); S='#5fe05a';D='#1f8a4a';L='#7dff5f';P='#6a35c8';P2='#8a55ea';M1='#c3cad8';M2='#eef1f8';K='=#1c1238'
    def skin_(p,n,i,j):
        """plain green"""
        return soft(S,p,.05)
    b=Body([(-1.95,1.55,2.45,-.7,.24,.1,.1),(-1.6,1.78,2.72,-.8,.36,.3,.3),(-.3,1.72,2.62,-.8,.36,.4,.4),(.8,1.16,2.0,-.6,.3,.3,.3),(1.7,.66,1.45,-.1,.2,.2,.2),(2.3,.42,1.28,.32,.12,.12,.12)])
    b.build(f,lambda i,k:skin_,front=S); F=-1.95
    for k,y,t,r in ((0,-1.0,.16,.4),(0,-.75,.86,.46),(0,.15,.4,.5),(0,.85,.8,.3),(2,-.75,.3,.44),(2,.2,.5,.52),(2,1.05,.35,.34),(6,-.75,.7,.44),(6,.2,.5,.52),(6,1.05,.65,.34)):   # big round spots
        p,n=b.surf(k,y,t); prism(f,frame(p,n),r,r*.94,.12,D,8,z0=-.07)
    # three eyes in a row, the middle one biggest
    for x,z,w,h in ((-1.08,1.5,.6,.68),(1.08,1.5,.6,.68)): mark(f,FRONT(F,z,x),rect(w,h),K); mark(f,FRONT(F,z,x),rect(.25,.27,.1,.14),WHITE,.055)
    m=FRONT(F,1.66); mark(f,m,[(-.56,-.36),(-.36,-.56),(.36,-.56),(.56,-.36),(.56,.36),(.36,.56),(-.36,.56),(-.56,.36)],WHITE,.06); mark(f,m,rect(.72,.82),K,.09); mark(f,m,rect(.32,.34,.13,.17),WHITE,.12)
    cheeks(f,F,1.36,1.03,'=#ff9fb0',.24,.16)
    # wide friendly underbite with six square teeth
    m=FRONT(F,.52); mark(f,m,[(-1.22,.36),(-1.0,-.12),(-.66,-.34),(.66,-.34),(1.0,-.12),(1.22,.36),(.66,.26),(-.66,.26)],K,.04)
    f.plate(m,[(-1.36,.24),(-1.06,-.44),(-.7,-.66),(.7,-.66),(1.06,-.44),(1.36,.24),(1.18,.3),(.94,-.08),(.62,-.3),(-.62,-.3),(-.94,-.08),(-1.18,.3)],.36,'='+D,z0=-.08)
    for i,(x,z) in enumerate(((-.93,-.12),(-.6,-.34),(-.2,-.34),(.2,-.34),(.6,-.34),(.93,-.12))): f.box(FRONT(F,.52+z+.13,x),.25,.28,.24,WHITE,.9,z0=-.05)
    # stalk growing from the forehead, with the lure hanging in front
    Pp=curve([(0,-.7,2.5),(0,-.65,3.45),(0,-1.2,4.2),(0,-2.05,4.3),(0,-2.55,3.96)],3); tube(f,Pp,lambda t:.3-.16*t,lambda i,k:'='+D if i%4<2 else '='+S,(0,1,0),6)
    prism(f,TR(0,-2.62,3.78),.3,.2,.2,'='+P,8); f.glow=True; ball(f,(0,-2.64,3.38),.56,lambda i,j:L,8,4); f.glow=False
    # flying saucer: purple tub, silver rim, four round lights
    c=TR(0,.12,0)
    def paint(i,j):
        if i==0: return '='+M1
        if i==1: return P
        if i==2: return '#9aa4ba'
        if i==3: return M1
        if i==4: return P2 if (j//2)%2 else P
        return '='+M2
    lathe(f,c,[(1.1,-1.85),(1.6,-1.6),(3.2,-.98),(3.38,-.8),(3.2,-.62),(2.25,-.06),(2.05,-.02),(1.95,-.5)],paint,16)
    f.glow=True; prism(f,TR(0,.12,-2.0),.9,.9,.2,L,8)
    for a in (45,135,225,315):
        a=math.radians(a); q=V((math.cos(a),math.sin(a),0)); prism(f,frame(q*2.74+V((0,.12,-.34)),q*.51+V((0,0,.86))),.42,.34,.2,L,8,z0=-.06)
    f.glow=False
    # fins: hands on the rim of the tub, a spiky sail and a tail
    for s in (1,-1): slab(f,TR(s*1.5,-.95,.42,ry=s*22,rz=s*-8),[(s*x,y) for x,y in ((-.1,-.4),(.85,-.55),(1.25,-.3),(1.1,0),(1.3,.3),(.8,.5),(-.1,.4))],.36,D)
    slab(f,SIDE,[(-.1,2.4),(.2,3.35),(.65,2.9),(1.1,3.2),(1.35,2.5),(1.85,2.6),(1.8,1.3),(.6,1.8)],.46,D)
    fantail(f,[(2.1,.42),(2.1,1.2),(2.6,2.1),(3.3,2.6),(3.45,2.3),(3.2,.95),(3.45,-.1),(3.2,-.35),(2.6,-.1)],D,L,3.02)
    return f
