from mixkit_top import *
SCALE=1
def make():
    f=Fish('KingKrakenfish'); S='#cf3a9b';D='#7a1a63';I='#ffb8e0';I2='#ff8fcb';G='#ffb52e';G2='#d98a14';C='#37e6e0';K='=#2a0a2c'
    def hide(p,n,i,j):
        """dark cap over the crown of the head, melting down in big steps"""
        if p.z>1.25+.35*math.sin(p.y*2.6) and p.y>-1.35: return soft(D,p,.06)
        return soft(S,p,.06)
    # tall round king's head, narrowing to a fish tail
    b=Body([(-1.95,1.2,1.85,-.35,.24,.12,.12),(-1.6,1.5,2.2,-.7,.42,.3,.3),(-.4,1.62,2.5,-.9,.5,.4,.4),(.7,1.3,2.1,-.7,.42,.4,.4),(1.6,.75,1.35,-.1,.26,.26,.26),(2.3,.4,1.05,.3,.12,.12,.12)])
    b.build(f,lambda i,k:hide,front=S); F=-1.95
    # one raised eyebrow, proud smile
    for s in (1,-1):
        mark(f,FRONT(F,.92,s*.6),rect(.56,.66),K); mark(f,FRONT(F,.92,s*.6),rect(.24,.25,.1,.12),WHITE,.055)
        f.box(FRONT(F,1.36 if s<0 else 1.62,s*.62)@M.Rotation(-.1 if s<0 else -.3,4,'Z'),.8,.22,.26,'='+D,z0=-.06)
    cheeks(f,F,.86,.32,'='+I2,.32,.22); mark(f,FRONT(F,.2),[(-.5,.02),(-.36,-.2),(.1,-.3),(.5,-.08),(.66,.24),(.5,.22),(.3,.04),(0,-.06)],K,.045)
    # six thick tentacles: out, then curling up, with big suckers on the outside of the curl
    def arm(P,r0,r1,at,sz=1):
        P=curve(P,2); fr=tube(f,P,lambda t:r0+(r1-r0)*t,lambda i,k:D if k in(1,2) else I if k in(5,6) else S,(0,0,1),8)
        for t in at:
            p,q,u,r=fr[round(t*(len(fr)-1))]; prism(f,frame(p-u*(r*.8),-u),r*.86*sz,r*.7*sz,r*.5,"="+I,8,top="="+I2)
        return fr
    for a,R,up in ((40,1.0,0),(94,.9,.35),(150,1.0,0),(210,1.0,.3),(266,.9,.1)):   # degrees from the nose, going round; the sixth holds the sceptre
        a=math.radians(a); e=V((-math.sin(a),-math.cos(a),0)); q=lambda r,z:e*r*R+V((0,.1,z))
        arm([q(.7,-.3),q(1.6,-1.0),q(2.5,-1.1),q(3.1,-.5),q(3.15,.35+up),q(2.7,.85+up),q(2.25,.6+up)],.7,.24,(.42,.58,.74))
    arm([(.6,-.6,-.4),(1.35,-1.3,-.9),(2.2,-1.6,-.8),(2.8,-1.75,-.1),(2.84,-1.95,.6),(2.6,-2.56,.95),(2.16,-2.5,1.15),(2.12,-2.08,1.3),(2.42,-1.9,1.42)],.66,.2,(.34,.48,.62))
    # sceptre
    x,y=2.42,-2.27
    beam(f,(x,y,-.8),(x,y,3.0),.26,.26,'='+G)
    for z,r in ((-1.0,.3),(2.2,.26)): prism(f,TR(x,y,z),r,r,.3 if z<0 else .2,'='+G2,8)
    prism(f,TR(x,y,2.9),.2,.56,.42,'='+G,8)
    for i in range(4): a=i*math.pi/2+math.pi/4; f.box(TR(x+.46*math.cos(a),y+.46*math.sin(a),3.25,rz=math.degrees(a)),.2,.26,.6,'='+G,.6)
    f.glow=True; crystal(f,(x,y,3.2),(0,0,1),.42,1.25,[C],None,.42); f.glow=False
    # small jaunty circlet: slim points, one gem
    m=TR(0,-.75,2.32,rx=8,ry=-6); prism(f,m,1.02,1.1,.42,G,10); prism(f,m,.84,.84,.08,'='+D,10,z0=.38)
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5; f.box(m@M.Translation((.95*math.cos(a),.95*math.sin(a),.34))@M.Rotation(a,4,'Z'),.28,.5,1.0 if i==0 else .72,'='+G,.2)
    f.glow=True; f.box(m@frame((0,-1.06,.3),(0,-1,0),spin=math.pi/4),.4,.4,.2,C,.6)
    # light rings down the back
    for yy,x in ((.55,-.62),(.55,.62),(1.3,0)):
        p,n=b.surf(0,yy,.5) if x==0 else b.surf(1 if x>0 else 7,yy,.5); ring(f,frame(p,n),.3,.14,.16,C,8)
    f.glow=False
    fantail(f,[(2.1,.35),(2.1,.98),(2.6,1.8),(3.2,2.3),(3.45,2.1),(3.15,.75),(3.4,-.35),(3.1,-.5),(2.6,-.1)],D,S,3.05)
    return f
