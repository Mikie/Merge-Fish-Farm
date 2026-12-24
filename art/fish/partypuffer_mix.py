from mixkit import *
SCALE=1
def make():
    f=Fish('PartyPuffer'); Y='#ffd23a';L='#fff6c8';O='#f08a1c';P='#ff5fb0';C='#2fb6f5';W=WHITE
    def coat(p,n,i,j):
        """plain yellow: the tidy orange spikes are the pattern"""
        return soft(Y,p,.035)
    b=Body([(-2.05,1.12,1.0,-.86,.3,.2,.2),(-1.72,1.52,1.42,-1.3,.46,.46,.46),(-.9,1.72,1.62,-1.46,.52,.52,.52),(.5,1.72,1.62,-1.46,.52,.52,.52),(1.3,1.42,1.32,-1.16,.44,.44,.44),(1.75,.86,.8,-.66,.28,.28,.28)])
    b.build(f,lambda i,k:L if k in(3,4,5) else coat,front=Y,back=Y); F=-2.05
    eyes(f,F,.66,.5,.66,.86); 
    for s in (1,-1): f.box(FRONT(F+.06,-.26,s*.98),.62,.5,.32,'=#ffb08a',.8,z0=-.06)      # puffed cheeks
    # party blower: striped tube that curls up at the end
    prism(f,FRONT(F,-.3),.3,.3,.12,INK,8,z0=-.04)
    for i in range(3): f.box(FRONT(F-.06-i*.34,-.3),.34+.03*i,.34+.03*i,.36,'='+(P if i%2 else C))
    m=M.Translation((-.21,F-1.32,-.18))@M.Rotation(math.pi/2,4,'Y')                  # the rolled-up end
    prism(f,m,.46,.46,.42,'='+P,8); prism(f,m,.27,.27,.5,'='+C,8,z0=-.04); prism(f,m,.1,.1,.56,'='+P,6,z0=-.07)
    # twelve big square spikes in tidy rows
    for k,ys in ((1,(-.55,.75)),(7,(-.55,.75)),(2,(-.75,.55)),(6,(-.75,.55)),(3,(-.2,)),(5,(-.2,)),(0,(.62,))):
        for y0 in ys:
            for t in ((.2,.8) if k==0 else (.5,)): p,n=b.surf(k,y0,t); f.box(frame(p,n),.5,.5,.5,'='+O,.35,z0=-.06)
    # tall stepped party hat with a fluffy ball
    m=TR(0,-.72,1.56,ry=7,rx=4); z=0
    for i,r in enumerate((.86,.68,.5,.32)): prism(f,m,r,r-.13,.44,'='+(P if i%2==0 else C),8,z0=z); z+=.42
    prism(f,m,.2,.34,.16,W,8,z0=z-.04); prism(f,m,.34,.34,.2,W,8,z0=z+.12); prism(f,m,.34,.18,.16,W,8,z0=z+.32)
    fantail(f,[(1.55,-.2),(1.55,.4),(2.0,.95),(2.6,1.1),(2.75,.95),(2.55,.1),(2.75,-.65),(2.5,-.75),(2.0,-.6)],O,P,2.42,.1)
    paddles(f,1.62,-.85,-.35,O,None,.62,12,.34)
    return f
