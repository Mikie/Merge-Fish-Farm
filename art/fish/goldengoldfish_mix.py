from mixkit import *
SCALE=.97
def make():
    f=Fish('GoldenGoldfish'); G='#ffc21f';H='#fff2a8';D='#d47a08';D2='#b8660a';C='#37e6e0';K='=#4a2208'
    def coat(p,n,i,j):
        """polished statue: two slanted gleams across the whole body, amber saddle on the back"""
        a=p.y+p.z
        if -.9<a<-.1: return soft(H,p,.02)
        if n.z>.35 and p.y>-.9: return soft(D,p,.04)
        return soft(G,p,.03)
    b=Body([(-2.1,1.2,1.1,-.9,.24,.2,.2),(-1.75,1.46,1.4,-1.3,.34,.4,.4),(-.8,1.66,1.64,-1.64,.42,.5,.5),(.3,1.4,1.46,-1.4,.38,.44,.44),(1.1,.86,.96,-.78,.24,.28,.28),(1.6,.5,.56,-.36,.14,.14,.14)])
    b.build(f,lambda i,k:coat,front=G); F=-2.1
    eyes(f,F,.66,.36,.68,.84,K); cheeks(f,F,.92,-.3,'=#ff8a3c',.34,.24); smile(f,F,-.18,.44,.56,K)
    # giant double tail: two thick ribbed veils spreading like a dress
    P=[(0,-.4),(0,.45),(.9,1.65),(2.2,2.5),(3.4,2.45),(3.1,1.5),(3.7,.75),(3.2,.0),(3.55,-.95),(2.6,-1.6),(1.0,-1.2)]
    for s in (1,-1):
        t=Fish('t'); fantail(t,P,D,'#ffdb70',2.85,None,.42,1.15)
        for a,z in ((1.95,0),(1.0,0),(0,0),(-.95,0)):
            fantail(t,[(0,-.05),(0,.12),(2.84,a+.18),(2.84,a-.18)],'='+G,None,None,None,.54,1.12)
        f.add(t.v,t.f,t.c,TR(s*.1,1.15,.1,rz=-s*34)@M.Rotation(-s*math.radians(14),4,'Y'))
    # tall ribbed top fin
    tip(f,SIDE,[(-.75,1.35),(-.45,2.6),(.0,3.0),(.25,2.75),(.65,2.95),(.8,2.55),(1.2,2.55),(1.25,2.0),(1.15,.7)],.42,D,H,(-9,2.4),(9,2.4))
    for a,b_ in ((-.35,-.1),(.15,.5),(.6,1.0)): slab(f,SIDE,[(a-.1,1.2),(a+.1,1.2),(b_+.1,2.42),(b_-.1,2.42)],.56,'='+G)
    # gems: forehead, chest and along the back
    def gem(m,w):
        f.box(m,w*1.42,w*1.42,.16,'='+D2,z0=-.08); f.glow=True; f.box(m,w,w,.22,C,.62,z0=.04); f.glow=False
    gem(frame((0,-1.93,1.26),(0,-.65,.76),spin=math.pi/4),.44)
    for s in (1,-1):
        for y in (-.35,.5): p,n=b.surf(1 if s>0 else 7,y,.5); gem(frame(p,n,(0,1,0),spin=math.pi/4),.34)
        for x,y,z in ((1.32,-1.93,-.5),(1.02,-1.98,-.8),(.62,-1.95,-1.0)): f.box(TR(s*x,y,z,ry=s*35),.34,.3,.24,'='+H,z0=-.12)
    gem(frame((0,-1.95,-1.12),(0,-1,-.25),spin=math.pi/4),.5)
    paddles(f,1.46,-1.1,-.5,D,H,.95)
    return f
