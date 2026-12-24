from mixkit import *
SCALE=.88                                                    # the starter is the smallest
def make():
    f=Fish('Guppy'); O='#ff8420';L='#ffd02e';B='#ffe9bd';R='#f4431f';Y='#ffd02e';K='=#35160c';W='=#ffffff';P='=#ff7f86';C='#25c7d9'
    def coat(p,n,i,j):
        """gold chevrons over the back, orange sides"""
        if n.z<-.3: return soft(B,p,.03)
        if p.z>.45 and p.y>-1.0 and ((p.y-abs(p.x)*.55)%1.2)<.62: return soft(L,p,.03)
        return soft(O,p,.05)
    b=Body([(-2.45,1.34,1.28,-.7,.2,.12,.12),(-2.1,1.45,1.4,-1.3,.24,.42,.5),(-.9,1.45,1.42,-1.42,.24,.45,.55),
            (.2,1.24,1.22,-1.22,.24,.4,.5),(1.2,.8,.86,-.78,.18,.26,.32),(1.95,.46,.54,-.34,.12,.12,.15)])
    b.build(f,lambda i,k:B if k in(3,4,5) and i<5 else coat,front=O)
    studs4(f,-1.62,1.4,'='+O)
    F=-2.45
    for s in (1,-1):
        mark(f,FRONT(F,.42,s*.84),rect(.66,.84),K); mark(f,FRONT(F,.42,s*.84),rect(.26,.28,.12,.2),W,.055); mark(f,FRONT(F,-.2,s*.98),rect(.38,.24),P,.03)
    arc=lambda r,ry,n=8:[(r*math.cos(math.pi+math.pi*i/n),ry*math.sin(math.pi+math.pi*i/n)) for i in range(n+1)]
    mark(f,FRONT(F,.1),arc(.5,.66),K,.04); mark(f,FRONT(F,-.3),[(-.3,.05),(-.26,-.12),(-.12,-.2),(.12,-.2),(.26,-.12),(.3,.05),(.14,.12),(-.14,.12)],P,.06)
    tip(f,SIDE,[(-.78,1.1),(-.1,2.45),(.75,3.3),(1.6,3.55),(1.36,2.3),(1.2,.75)],.66,R,Y,(-1,2.7),(2,2.5))
    # fan tail: two blades opened like a V, so it is wide from behind too
    fan=lambda p,n,i,j: soft(C if abs(p.y-2.72)<.27 and abs(p.z-.95)<.27 else R,p)
    pts=[(1.7,-.25),(1.7,.42),(2.4,1.5),(3.3,2.0),(3.55,1.85),(3.55,.95),(3.02,.12),(3.55,-.6),(3.45,-1.45),(2.45,-1.1)]
    for s in (1,-1):
        m=M.Translation((s*.12,1.7,0))@M.Rotation(-s*math.radians(17),4,'Z')@M.Translation((0,-1.7,0))@SIDE
        for half in (clip(pts,(4,.12),(1,.12)),clip(pts,(1,.12),(4,.12))): tip(f,m,half,.36,fan,Y,(3.12,3),(3.12,-3))
        q=M.Translation((s*1.3,-1.2,-.5))@M.Rotation(-s*math.radians(16),4,'Y')@M.Rotation(s*math.radians(14),4,'Z')
        X=[(s*x,y) for x,y in ((-.1,-.36),(.85,-.56),(1.3,-.2),(1.25,.45),(.9,.64),(-.1,.4))]; tip(f,q,X,.44,O,Y,(s*.92,3*s),(s*.92,-3*s))
    return f
