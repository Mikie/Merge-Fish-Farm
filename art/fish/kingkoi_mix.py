from mixkit import *
SCALE=.97
def make():
    f=Fish('KingKoi'); W='#ffffff';O='#ff6a24';Y='#ffb52e';Y2='=#d98a14';R='#c8202c';C='#37e6e0';K='=#2a1a22'; I='#f1ecff'
    def coat(p,n,i,j):
        """three big calm koi patches, no small spots"""
        if p.z>-.35 and ((p.y+1.95)**2/.5+(p.x-.75)**2/.6<1 or (1.1<p.y<2.0)): return soft(O,p,.04)
        return soft(W,p,.02)
    b=Body([(-2.65,1.16,1.08,-.86,.22,.16,.16),(-2.3,1.32,1.24,-1.16,.28,.4,.42),(-.9,1.32,1.26,-1.2,.28,.42,.46),(.6,1.06,1.06,-.96,.26,.36,.4),(1.7,.7,.76,-.6,.18,.24,.28),(2.45,.42,.5,-.32,.12,.12,.15)])
    b.build(f,lambda i,k:I if k==4 else coat,front=W); F=-2.65
    # orange mask on one side of the face, then a calm, slightly smug look
    mark(f,FRONT(F,.62,.62),rect(.98,.72),O,.02)
    for s in (1,-1):
        mark(f,FRONT(F,.36,s*.62),rect(.62,.66),K,.05); mark(f,FRONT(F,.36,s*.62),rect(.26,.24,.1,.08),WHITE,.08); f.box(FRONT(F,.7,s*.62),.74,.2,.16,'='+O if s>0 else '=#d8d2ea',z0=-.02)
    cheeks(f,F,.92,-.16,'=#ff9aa2',.3,.2); smile(f,F,-.2,.5,.52,K)
    for s in (1,-1):                                         # two whiskers
        hexa(f,[(s*.62+x,F+.1,-.62+z) for x,z in ((-.15,-.15),(.15,-.15),(.15,.15),(-.15,.15))],[(s*1.2+x,F-.42,-.92+z) for x,z in ((-.13,-.13),(.13,-.13),(.13,.13),(-.13,.13))],'='+Y)
        hexa(f,[(s*1.2+x,F-.42,-.92+z) for x,z in ((-.13,-.13),(.13,-.13),(.13,.13),(-.13,.13))],[(s*1.62+x,F-.3,-.62+z) for x,z in ((-.09,-.09),(.09,-.09),(.09,.09),(-.09,.09))],'='+Y)
    # royal cape draped over the back, lifting at the end, with thick white fur
    Body([(-1.15,1.46,1.42,-.3,.3,.1,.1),(-.1,1.5,1.42,-.34,.32,.1,.1),(.85,1.6,1.44,-.1,.36,.1,.1)]).build(f,lambda i,k:R,front=R,back=R)
    Body([(-1.5,1.56,1.52,-.42,.34,.14,.14),(-1.08,1.58,1.56,-.44,.34,.14,.14)]).build(f,lambda i,k:'#fdfbff',front='#fdfbff',back='#fdfbff')
    Body([(.78,1.68,1.56,-.18,.4,.14,.14),(1.1,1.72,1.6,-.1,.42,.14,.14)]).build(f,lambda i,k:'#fdfbff',front='#fdfbff',back=R)
    for x,l in ((-1.05,.62),(-.35,.95),(.35,.62),(1.05,.95)): f.box(TR(x,1.0,1.4,rx=-104),.62,.36,l,'#fdfbff',.7,z0=-.05)   # wavy hem
    for s in (1,-1):
        for z,l in ((.75,.55),(.2,.85)): f.box(TR(s*1.5,1.0,z,rx=-98),.34,.52,l,'#fdfbff',.7,z0=-.05)
    for x,y in ((-.75,-.65),(.75,-.65),(0,-.2),(-.75,.3),(.75,.3)): f.box(TR(x,y,1.43 if y<.5 else 1.46,rz=45),.34,.34,.12,'='+Y,z0=-.06)
    # crown with five square points and one cyan gem
    m=TR(0,-1.95,1.2); prism(f,m,1.0,1.08,.56,Y,10); ring(f,m@TR(0,0,.08),1.06,.18,.24,Y2,10)
    for i in range(5):                                       # five clean points with a ball on each
        a=-math.pi/2+i*2*math.pi/5; q=m@M.Translation((.9*math.cos(a),.9*math.sin(a),.46))@M.Rotation(a,4,'Z')@M.Rotation(math.radians(8),4,'Y'); f.box(q,.32,.84,1.05,'='+Y,.3); f.box(q@M.Translation((0,0,.95))@M.Rotation(math.pi/4,4,'Z'),.36,.36,.36,Y2 if i else '=#ffe08a')
    prism(f,m,.8,.8,.14,'='+R,8,z0=.5)
    f.glow=True; f.box(frame((0,-2.98,1.52),(0,-1,0),spin=math.pi/4),.5,.5,.18,C,.7); f.glow=False
    paddles(f,1.2,-1.9,-.55,O,W,.8)
    fantail(f,[(2.15,-.22),(2.15,.44),(2.75,1.4),(3.45,1.95),(3.8,1.75),(3.45,.2),(3.8,-1.2),(3.45,-1.45),(2.7,-1.0)],O,W,3.3,.15)
    return f
