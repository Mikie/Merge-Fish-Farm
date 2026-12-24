from mixkit import *
SCALE=1
def make():
    f=Fish('TopHatTrout'); G='#4fc23a';L='#e2fac4';D='#1f7f2c';K='#2a2a3a';K2='#3d3d52';R='#e0304a';Y='=#ffc42e';W=WHITE
    def coat(p,n,i,j):
        """broad trout bands that run over the back and down the sides"""
        if p.y>-1.35 and p.z>-.55 and (p.y+1.0)%1.05<.45: return soft(D,p,.04)
        return soft(G,p,.05)
    b=Body([(-2.1,1.02,1.42,-1.0,.2,.12,.12),(-1.8,1.14,1.58,-1.5,.24,.36,.42),(-.7,1.14,1.6,-1.58,.24,.4,.5),(.4,.98,1.34,-1.32,.24,.36,.46),(1.3,.66,.92,-.8,.18,.24,.3),(1.9,.4,.58,-.36,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-2.1
    eyes(f,F,.56,.62,.6,.78,'=#20202c'); smile(f,F,-.06,.34,.38,'=#20202c'); cheeks(f,F,.78,-.12,'=#ff8a8a',.3,.2)
    # monocle: thick gold ring on one eye with a short chain
    ring(f,FRONT(F-.06,.62,.56),.56,.15,.18,Y,10)
    for i in range(3): f.box(M.Translation((1.08,F+.02+i*.03,.18-i*.26)),.11,.11,.17,Y)
    # white bow tie under the chin
    for s in (1,-1): f.plate(FRONT(F,-.84),[(s*x,z) for x,z in ((.08,-.1),(.6,-.32),(.6,.32),(.08,.1))],.3,W,z0=-.1)
    f.box(FRONT(F,-.84),.26,.3,.4,'=#dfe6f2',z0=-.1)
    # the very tall hat
    m=TR(0,-1.02,1.56,rx=4); prism(f,m,1.32,1.32,.18,K,10,top=K2); prism(f,m,.86,.86,.5,R,10,z0=.16); prism(f,m,.8,.96,1.5,K,10,z0=.6,top=K2)
    fantail(f,[(1.6,-.3),(1.6,.5),(2.2,1.25),(3.0,1.5),(3.25,1.35),(2.95,.15),(3.2,-.75),(2.9,-.9),(2.2,-.8)],D,L,2.88,.15)
    tip(f,SIDE,[(.45,1.0),(.75,1.6),(1.35,1.72),(1.7,1.5),(1.6,.5)],.42,D,L,(-9,1.45),(9,1.45))
    paddles(f,1.02,-.9,-.5,D,L,.85)
    return f
