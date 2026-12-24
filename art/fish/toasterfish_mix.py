from mixkit import *
SCALE=1
def make():
    f=Fish('ToasterFish'); G='#d5dae8';S='#8a94ad';D='=#2a2c3c';O='#ff6a2b';Y='=#ffd9a0';T1='#f2b65c';T2='#a8622a';W=WHITE
    metal=lambda p,n,i,j: soft(O,p,.04) if -.72<p.z<-.36 and abs(n.z)<.5 else soft(G,p,.025)
    b=Body([(-2.2,1.36,1.0,-.86,.2,.14,.14),(-1.95,1.52,1.24,-1.16,.32,.2,.2),(1.25,1.52,1.24,-1.16,.32,.2,.2),(1.55,1.34,1.0,-.9,.2,.14,.14)])
    b.build(f,lambda i,k:S if k==4 else metal,front=G,back=S); F=-2.2
    eyes(f,F,.76,.34,.72,.84); cheeks(f,F,1.0,-.28); smile(f,F,-.2,.42,.5)
    # two dark slots, hot inside, with toast popping out at different heights
    for y,z,a in ((-.95,1.36,-5),(.42,.92,4)):
        f.box(M.Translation((0,y,1.2)),2.36,.86,.12,D); f.box(M.Translation((0,y,1.28)),2.16,.66,.08,'='+O)
        m=TR(0,y,z,ry=a)@M.Rotation(math.pi/2,4,'X')
        out=[(-.92,-.5),(.92,-.5),(.92,.92),(1.06,1.08),(1.06,1.42),(.84,1.62),(-.84,1.62),(-1.06,1.42),(-1.06,1.08),(-.92,.92)]
        inn=[(-.74,-.5),(.74,-.5),(.74,.98),(.87,1.14),(.87,1.36),(.75,1.45),(-.75,1.45),(-.87,1.36),(-.87,1.14),(-.74,.98)]
        slab(f,m,out,.4,'='+T2); slab(f,m,inn,.5,T1)
    # lever on one side, dial on the other, four little feet
    f.box(M.Translation((1.5,.45,.3)),.12,.24,1.2,D,z0=-.6); f.box(M.Translation((1.68,.45,.55)),.42,.6,.3,'='+O,z0=-.15)
    prism(f,frame((-1.5,.45,.3),(-1,0,0)),.46,.42,.2,D,8,z0=-.04); f.box(frame((-1.68,.45,.42),(-1,0,0)),.12,.3,.1,W,z0=-.04)
    for s in (1,-1):
        for y in (-1.5,.85): f.box(M.Translation((s*.95,y,-1.1)),.5,.5,.32,D,z0=-.3)
    paddles(f,1.42,-1.15,-.05,O,None,1.0,14)
    for z in (.62,.3): f.box(frame((0,1.55,z),(0,1,0)),1.7,.16,.12,D,z0=-.06)               # heat vents on the back
    for s in (1,-1): f.box(frame((s*.85,1.55,-.3),(0,1,0)),.34,.34,.12,'='+O,z0=-.06)
    # the cord is the tail and ends in the plug
    P=[(0,1.45,-.1),(.0,1.95,-.1),(.34,2.35,.1),(.1,2.8,.35),(-.2,3.15,.6)]
    for a,c in zip(P,P[1:]):
        a,c=V(a),V(c); f.box(frame((a+c)/2,c-a),.3,.3,(c-a).length+.16,D,z0=-(c-a).length/2-.08)
    m=frame((-.26,3.2,.64),(-.12,1,.35)); f.box(m,.95,.62,.62,'='+O,.86,z0=-.05)
    for s in (1,-1): f.box(m@M.Translation((s*.25,0,.5)),.17,.3,.5,'=#ffd23a')
    return f
