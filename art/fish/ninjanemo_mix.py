from mixkit import *
SCALE=.95
def ribbon(f,P,w,t,col):
    """cloth strip through points (x,y,z); standing on edge, one closed shape"""
    P=[V(p) for p in P]; vs=[]; c=len(P)
    for i,p in enumerate(P):
        d=(P[min(i+1,c-1)]-P[max(i-1,0)]).normalized(); r=V((-d.y,d.x,0)).normalized()*t/2; u=r.cross(d).normalized(); u=(u if u.z>0 else -u); u=M.Rotation(math.radians(38),3,d)@u*w[i]/2; r=d.cross(u).normalized()*t/2
        vs+=[p-r-u,p+r-u,p+r+u,p-r+u]
    f.add(vs,[(3,2,1,0),tuple(range(4*c-4,4*c))]+[(i*4+k,i*4+(k+1)%4,i*4+4+(k+1)%4,i*4+4+k) for i in range(c-1) for k in range(4)],col)
def make():
    f=Fish('NinjaNemo'); G='#3c4274';E='#7a83bd';L='#9aa4dc';R='#ea2b38';R2='#b81a28';S='#d5dbea';S2='#99a2bd';K='=#15161f';W=WHITE;Y='#ffc23a'
    def coat(p,n,i,j):
        """cloth wraps: slanted lighter bands round the dark body"""
        if p.y>-1.0 and (p.y+abs(p.z)*.45+.9)%.95<.32: return soft(E,p,.04)
        return soft(G,p,.06)
    b=Body([(-2.1,1.3,1.56,-1.06,.26,.2,.2),(-1.8,1.44,1.7,-1.22,.32,.32,.32),(-.7,1.34,1.46,-1.14,.3,.36,.36),(.5,.92,.88,-.78,.24,.28,.3),(1.7,.52,.56,-.44,.16,.18,.2),(2.6,.3,.36,-.22,.09,.09,.1)])
    b.build(f,lambda i,k:L if k==4 else E if k in(1,3,5,7) else coat,front=G); F=-2.1
    # open band in the mask with two narrowed eyes
    f.box(FRONT(F,.24),2.3,.98,.07,'=#dfe5fa',z0=-.05)
    for s in (1,-1):
        f.glow=True; mark(f,FRONT(F-.03,-.14),[(s*x,z) for x,z in ((.14,.0),(1.04,.0),(1.06,.8),(.14,.44))],'#ffffff',.03); f.glow=False; mark(f,FRONT(F-.03,-.14),[(s*x,z) for x,z in ((.26,.0),(.76,.0),(.76,.66),(.26,.48))],K,.06); mark(f,FRONT(F-.03,-.14),[(s*.5+x,z) for x,z in ((.0,.3),(.2,.3),(.2,.5),(.0,.5))],'=#ffffff',.09)
    # cloth mask over the mouth: a soft raised panel with two folds
    Body([(-2.32,.92,-.2,-.94,.16,.16,.16),(-1.9,1.3,-.14,-1.06,.16,.16,.16)]).build(f,lambda i,k:E,front=E)
    for z,w,s0 in ((-.42,1.5,1),(-.68,1.2,-1)): mark(f,FRONT(-2.32,z),[(-w/2,.05*s0),(-w/2,-.05+.05*s0),(0,-.14+.05*s0),(w/2,-.05+.05*s0),(w/2,.05*s0),(0,-.04+.05*s0)],"=#454c86",.03)
    # red headband with steel plate and two long tails
    Body([(-2.2,1.42,1.34,.78,.06,.06,.06),(-1.8,1.56,1.34,.78,.06,.06,.06),(-.85,1.48,1.34,.78,.06,.06,.06)]).build(f,lambda i,k:R,front=R,back=R)
    f.box(FRONT(-2.2,1.06),1.2,.52,.14,'='+S,.94,z0=-.02); mark(f,FRONT(-2.32,1.06),rect(.2,.3),'='+S2,.03)
    f.box(M.Translation((-1.44,-.8,1.05)),.5,.56,.56,R2,z0=-.23)
    ribbon(f,[(-1.4,-.8,1.15),(-1.5,-.1,1.65),(-1.45,.6,1.95),(-1.5,1.3,2.35),(-1.4,2.1,2.6)],[.36,.56,.66,.74,.84],.22,R)
    ribbon(f,[(-1.4,-.8,.95),(-1.9,-.1,1.0),(-2.2,.6,.95),(-2.5,1.4,1.05),(-2.65,2.0,1.1)],[.34,.52,.62,.72,.8],.22,R2)
    # sword strapped across the back, handle up
    Body([(.05,1.16,1.2,-1.0,.3,.36,.36),(.5,1.0,.98,-.86,.27,.33,.33)]).build(f,lambda i,k:L,front=L,back=L)
    m=M.Translation((0,.35,1.42))@frame((0,0,0),(.42,-.7,.5),up=(0,0,1))
    f.box(m,.2,.42,2.0,'='+S,z0=-1.2); f.box(m,.24,.14,1.9,'='+S2,z0=-1.18); prism(f,m,.44,.44,.18,'='+Y,8,z0=.62)
    for i in range(4): f.box(m,.26,.32,.27,'='+R2 if i%2 else K,z0=.78+i*.26)
    f.box(m,.32,.38,.16,'='+Y,z0=1.8)
    # sharp swept fins
    for s in (1,-1): tip(f,M.Translation((s*1.15,-.7,-.45))@M.Rotation(-s*math.radians(12),4,'Y'),[(s*x,y) for x,y in ((-.1,-.45),(.5,-.2),(1.5,1.1),(1.35,1.2),(.4,.65),(-.1,.5))],.32,E,R,(s*.95,9*s),(s*.95,-9*s))
    fantail(f,[(2.3,-.12),(2.3,.28),(2.75,.95),(3.45,1.5),(3.65,1.35),(3.1,.1),(3.55,-1.0),(3.35,-1.1),(2.75,-.6)],R2,R,2.95,.1,.3,.8)
    a=M.Rotation(math.radians(-5),4,'X'); f.v=[a@p for p in f.v]; f.gv=[a@p for p in f.gv]
    return f
