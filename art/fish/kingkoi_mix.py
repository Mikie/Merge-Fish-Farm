from mixkit import *
SCALE=1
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
    cheeks(f,F,.92,-.16,'=#ff9aa2',.3,.2); mark(f,FRONT(F,-.28),[(-.36,0),(-.3,-.12),(.1,-.2),(.42,.1),(.36,.2),(.1,-.04)],K,.05)
    for s in (1,-1):                                         # two whiskers
        m=M.Translation((s*.66,F-.02,-.42)); hexa(f,[m@V((x,y,z)) for x,y,z in ((-.1,.1,-.1),(.1,.1,-.1),(.1,.1,.1),(-.1,.1,.1))],[m@V((s*.42+x,-.42,-.4+z)) for x,z in ((-.09,-.09),(.09,-.09),(.09,.09),(-.09,.09))],'='+Y)
        hexa(f,[m@V((s*.42+x,-.42,-.4+z)) for x,z in ((-.09,-.09),(.09,-.09),(.09,.09),(-.09,.09))],[m@V((s*.86+x,-.3,-.28+z)) for x,z in ((-.06,-.06),(.06,-.06),(.06,.06),(-.06,.06))],'='+Y)
    # royal cape draped over the back, lifting at the end, with thick white fur
    Body([(-1.15,1.46,1.42,-.3,.3,.1,.1),(.3,1.4,1.4,-.42,.3,.1,.1),(1.2,1.2,1.24,-.4,.3,.1,.1),(1.7,1.06,1.24,-.3,.28,.1,.1)]).build(f,lambda i,k:R,front=R,back=R)
    Body([(-1.5,1.56,1.52,-.42,.34,.14,.14),(-1.08,1.58,1.56,-.44,.34,.14,.14)]).build(f,lambda i,k:'#fdfbff',front='#fdfbff',back='#fdfbff')
    Body([(1.62,1.16,1.38,-.4,.32,.14,.14),(1.94,1.2,1.5,-.34,.32,.14,.14)]).build(f,lambda i,k:'#fdfbff',front='#fdfbff',back='#fdfbff')
    for x,y in ((-.8,-.5),(.8,-.5),(0,.1),(-.8,.75),(.8,.75)): f.box(TR(x,y,1.42 if y<.5 else 1.34,rz=45),.34,.34,.12,'='+Y,z0=-.06)
    # crown with five square points and one cyan gem
    m=TR(0,-1.98,1.2); prism(f,m,.86,.9,.5,Y,10); ring(f,m@TR(0,0,.08),.9,.16,.2,Y2,10)
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5; f.box(m@M.Translation((.72*math.cos(a),.72*math.sin(a),.46))@M.Rotation(a,4,'Z'),.3,.42,.62,'='+Y,.8); f.box(m@M.Translation((.72*math.cos(a),.72*math.sin(a),1.06))@M.Rotation(a,4,'Z'),.26,.28,.2,Y2 if i else '='+Y)
    prism(f,m,.6,.6,.12,'='+R,8,z0=.44)
    f.glow=True; f.box(frame((0,-2.82,1.5),(0,-1,0),spin=math.pi/4),.4,.4,.16,C,.7); f.glow=False
    paddles(f,1.2,-1.9,-.55,O,W,.8)
    fantail(f,[(2.15,-.2),(2.15,.42),(2.8,1.15),(3.6,1.4),(3.85,1.2),(3.5,.15),(3.85,-.85),(3.5,-1.05),(2.75,-.7)],O,W,3.4,.15)
    return f
