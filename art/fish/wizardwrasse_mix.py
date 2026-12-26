from mixkit import *
SCALE=.93
def make():
    f=Fish('WizardWrasse'); G='#b794ff';L='#eadfff';D='#6a45c9';H='#2f2fa0';H2='#4545c8';Y='#ffb52e';W='#ffffff';W2='#e3e8f6';C='#37e6e0';K='=#2a1c4c'
    def coat(p,n,i,j):
        """a purple rune band down the middle of the back"""
        if n.z>.3 and p.y>-.4 and abs(p.x)<.5 and (p.y+.4)%.9<.55: return soft(D,p,.03)
        return soft(G,p,.05)
    b=Body([(-2.1,1.14,1.12,-1.0,.22,.16,.16),(-1.75,1.28,1.26,-1.3,.26,.4,.42),(-.5,1.28,1.28,-1.36,.26,.44,.5),(.6,1.04,1.08,-1.08,.26,.36,.44),(1.5,.66,.74,-.62,.18,.24,.28),(2.05,.4,.5,-.32,.12,.12,.15)])
    b.build(f,lambda i,k:L if k in(3,4,5) and i<5 else coat,front=G); F=-2.1
    eyes(f,F,.6,.34,.58,.64,K); cheeks(f,F,.92,-.16,'=#ff8fb8',.28,.2)
    for s in (1,-1): f.plate(FRONT(F,.74,s*.58)@M.Rotation(-s*.2,4,'Z'),[(-.5,-.12),(.5,-.12),(.42,.2),(-.42,.2)],.36,W,z0=-.08)     # bushy brows
    # beard hanging below the belly in three steps, moustache on top
    for z,w,h,d in ((-.62,2.0,.8,.5),(-1.3,1.5,.75,.46),(-1.95,.9,.75,.4)):
        f.plate(FRONT(F,z),[(-w/2,h/2),(w/2,h/2),(w/2*.86,-h/2),(0,-h/2-.12),(-w/2*.86,-h/2)][::-1],d,W if d!=.46 else W2,z0=-.14)
    for s in (1,-1): f.plate(FRONT(F,-.28),[(s*x,z) for x,z in ((.03,-.14),(.62,-.3),(1.04,-.1),(.9,.14),(.4,.2),(.03,.12))],.58,W,z0=-.1)
    mark(f,FRONT(F-.36,-.56),rect(.44,.2),K,.02)
    # tall bent hat: wide brim, buckle band, two bends towards the back
    m=TR(0,-.95,1.24,rx=5); prism(f,m,1.62,1.62,.2,H,10,top=H2); prism(f,m,1.06,1.0,.44,Y,10,z0=.18)
    q=m@TR(0,0,.6); prism(f,q,1.0,.74,1.0,H,10); q=q@TR(0,0,.94,rx=-24); prism(f,q,.76,.48,.95,H,10,z0=-.1); q=q@TR(0,0,.8,rx=-42); prism(f,q,.5,.12,1.0,H2,8,z0=-.1)
    f.box(frame((0,-1.98,1.62),(0,-1,.08)),.56,.5,.16,'=#fff0b8',z0=-.02); f.box(frame((0,-1.98,1.62),(0,-1,.08)),.28,.24,.2,'='+H,z0=-.02)
    for x,y,z,n,r in ((.3,-1.76,2.35,(.25,-1,.25),.4),(-.86,-.7,2.3,(-1,-.1,.25),.4),(.86,-.6,2.35,(1,.05,.25),.4)): f.plate(frame((x,y,z),n),star(r,k=.5),.2,'='+Y,z0=-.12)
    # wand with a glowing block, held in one fin
    paddles(f,1.14,-.9,-.5,D,L,.85)
    m=TR(1.92,-.86,-.2,rx=10,ry=12); f.box(m,.24,.24,1.5,'=#7a4a28',z0=-.35); f.box(m,.36,.36,.18,'='+Y,z0=1.08); f.glow=True; f.box(m@M.Rotation(math.pi/4,4,'Z'),.56,.56,.56,C,z0=1.26); f.glow=False
    fantail(f,[(1.75,-.2),(1.75,.42),(2.35,1.15),(3.15,1.45),(3.4,1.25),(3.1,.15),(3.4,-.8),(3.1,-1.0),(2.35,-.7)],D,L,2.98,.15)
    tip(f,SIDE,[(.7,.9),(1.0,1.5),(1.55,1.62),(1.85,1.4),(1.75,.5)],.42,D,L,(-9,1.3),(9,1.3))
    return f
