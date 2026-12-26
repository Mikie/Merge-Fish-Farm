from mixkit import *
SCALE=1
def skin(f,m,R,col,cap0,cap1):
    """closed shape through rings with the same number of points"""
    n=len(R[0]); c=len(R); f.add([p for r in R for p in r],[tuple(range(n-1,-1,-1)),tuple(range((c-1)*n,c*n))]+[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(c-1) for k in range(n)],[cap0,cap1]+[col[i] for i in range(c-1) for k in range(n)],m)
def make():
    f=Fish('CowboyCod'); G='#dda254';L='#fff6e4';D='#a5662f';H='#7d4a28';H2='#9a6138';H3='#54301a';B='#2f86ea';B2='#1f62b8';Y='#ffbf2e';K='=#33190f';W=WHITE
    def coat(p,n,i,j):
        """big cow hide patches on the back and sides"""
        for y,x,z,r in ((1.0,-.3,.9,.6),(-.45,-1.5,.35,.75),(.75,1.0,.1,.62),(-1.0,1.5,-.2,.62),(.7,-.9,-.5,.45),(1.65,.5,.4,.4)):
            if (p-V((x,y,z))).length<r: return soft(L,p,.02)
        return soft(G,p,.05)
    b=Body([(-2.0,1.4,1.1,-1.3,.24,.24,.24),(-1.65,1.62,1.26,-1.8,.3,.5,.5),(-.6,1.5,1.26,-1.74,.3,.52,.56),(.55,1.02,1.02,-1.16,.26,.36,.44),(1.4,.62,.7,-.62,.18,.22,.28),(1.95,.38,.46,-.3,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-2.0
    # relaxed eyes, lids half down
    eyes(f,F,.68,.4,.66,.7,K)
    for s in (1,-1): f.box(FRONT(F,.66,s*.68),.8,.32,.17,'='+D,z0=-.03)
    cheeks(f,F,1.04,-.12,'=#ff9478',.3,.22)
    mark(f,FRONT(F,-.3),[(-.44,-.02),(-.3,-.16),(.1,-.2),(.46,.1),(.38,.2),(.08,-.04),(-.26,-.02),(-.4,.1)],K,.04)
    # straw of wheat in the corner of the mouth
    m=frame((.36,F-.02,-.22),(.75,-.62,.3)); f.box(m,.1,.1,.95,'=#d9a526')
    for i in range(3): f.box(m@M.Rotation(i*.8,4,'Z'),.3-.04*i,.3-.04*i,.24,'='+Y,.6,z0=.75+i*.2)
    # neckerchief: band round the neck and a big point in front, with the sheriff star on it
    Body([(-2.08,1.5,-.62,-.98,.1,.1,.1),(-1.65,1.74,-.62,-1.02,.1,.1,.1),(-.95,1.7,-.58,-.98,.1,.1,.1)]).build(f,lambda i,k:B,front=B,back=B)
    f.plate(FRONT(F,0),[(-1.3,-.66),(1.3,-.66),(.12,-2.0),(-.12,-2.0)][::-1],.22,B,z0=-.02)
    f.plate(FRONT(F-.2,-1.18),star(.74,k=.5),.2,'='+Y,z0=-.04); f.plate(FRONT(F-.36,-1.18),ngon(.24,8),.08,'=#fff0b0',z0=-.02)
    # hat: brim rolled up left and right, so it makes a U from the front
    m=TR(0,-.75,1.26,rx=3); S=[]
    for x,z,y0,y1,tx,tz in ((-2.16,1.36,-.85,.85,.14,.05),(-2.04,.72,-1.15,1.15,.14,.08),(-1.5,.14,-1.42,1.42,.08,.14),(-.8,0,-1.6,1.6,0,.13),(.8,0,-1.6,1.6,0,.13),(1.5,.14,-1.42,1.42,-.08,.14),(2.04,.72,-1.15,1.15,-.14,.08),(2.16,1.36,-.85,.85,-.13,.05)):
        d=.14 if abs(x)<1.6 else .06
        S.append([(x-tx,y0,z-tz-d),(x-tx,0,z-tz),(x-tx,y1,z-tz-d),(x+tx,y1,z+tz-d),(x+tx,0,z+tz),(x+tx,y0,z+tz-d)])
    skin(f,m,S,[H]*7,H2,H2)
    O=((.42,-1.12),(.86,-.72),(.98,0),(.86,.76),(.44,1.1)); O=[(x,y) for x,y in O]+[(-x,y) for x,y in O[::-1]]
    r=lambda k,z,kx=1:[(x*k*kx,y*k,z+(.16*abs(y)/1.1 if z>1 else 0)) for x,y in O]
    skin(f,m,[r(1.05,.02),r(1.05,.42)],[H3],H3,H3); skin(f,m,[r(1,.3),r(.93,1.3),r(.8,1.62),r(.74,1.6,.52),r(.72,1.34,.2)],[H2,H2,H2,H],H,H)
    f.box(m@FRONT(-1.14,.24),.42,.34,.12,'='+Y)
    paddles(f,1.42,-.6,-.45,D,L,.85)
    fantail(f,[(1.65,-.2),(1.65,.4),(2.15,.95),(2.8,1.15),(3.0,1.0),(2.75,.1),(3.0,-.65),(2.75,-.8),(2.1,-.55)],D,L,2.62,.1,.4,1.1)
    tip(f,SIDE,[(.75,.8),(.95,1.4),(1.45,1.55),(1.75,1.3),(1.6,.4)],.4,D,L,(-9,1.25),(9,1.25))
    return f
