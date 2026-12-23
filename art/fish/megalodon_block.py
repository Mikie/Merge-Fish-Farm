from blockkit import *
def make():
    f=Block('CosmicMegalodon',.82); BT=.3; N='#2b2a86';U='#5a35d6';G='#b24cf0';K='#14102e';W='#ffffff';B='#dfe6ff';C='#38f2ff';GOLD='#ffc832';M1='#8c1f4b';PK='#ff6fae'
    hues=[flat(c,.08) for c in ('#23226f',N,'#4330b4',U,'#8440ea',G)]
    def space(p,fc,i,j,nx,ny):
        """a purple cloud drifting along the body in big square patches, with star patches"""
        q=lambda v:math.floor(v/.5)*.5
        s=noise(p.x,p.y,p.z,11)
        if s>.987: return W
        if s>.97: return '#ffe37a'
        k=math.sin(q(p.y)*1.15+q(p.z)*.9+.6)*1.5+math.sin(q(p.y)*.6-q(p.x)*1.3+2)*.9+noise(q(p.x),q(p.y),q(p.z),5)*1.3+2.2
        return hues[max(0,min(5,int(k)))](p,fc,i,j,nx,ny)
    def fin(p,fc,*a):                                                       # fins get brighter toward the tip so they never read as black
        if noise(p.x,p.y,p.z,11)>.975: return W
        return hues[max(2,min(5,int(2+abs(p.z)*.75+abs(p.x)*.5+noise(p.y,p.z,2)*.9)))](p,fc,*a)
    def belly(z):
        w=flat(B,.04)
        return lambda p,*a: w(p,*a) if p.z<z else space(p,*a)
    # head: heavy upper block, stepped snout, dropped jaw
    f.box((-1.85,1.85),(-2.9,-.3),(-.15,1.75),space)
    f.box((-1.5,1.5),(-3.6,-2.8),(-.05,1.1),space)
    f.box((-1.45,1.45),(-2.75,-.5),(-1.2,-.12),M1)                            # mouth inside
    f.box((-1.0,1.0),(-3.0,-1.0),(-1.12,-.92),PK,tilt((0,-.6,-1.2),'X',9))
    J=tilt((0,-.5,-1.2),'X',9)
    f.box((-1.7,1.7),(-3.35,-.45),(-1.85,-1.2),flat(B,.04),J)
    for x in (-1.12,-.38,.38,1.12): f.box((x-.2,x+.2),(-3.5,-3.12),(-.5,.0),flat(W,.02))
    for y in (-2.62,-1.98,-1.34): f.pair((1.4,1.76),(y-.2,y+.2),(-.6,-.1),flat(W,.02))
    for x in (-1.3,-.65,0,.65,1.3): f.box((x-.18,x+.18),(-3.28,-2.96),(-1.25,-.82),flat(W,.02),J)
    for y in (-2.45,-1.8,-1.15): f.pair((1.3,1.63),(y-.18,y+.18),(-1.25,-.85),flat(W,.02),lambda s:J)
    # eyes: dark sockets on the corners, glowing slits, heavy gold brows sloping down to the nose
    f.pair((1.0,1.97),(-3.02,-1.85),(.35,1.15),flat(K,0))
    f.pair((1.25,2.03),(-3.08,-2.2),(.5,.88),C,glow=True)
    f.pair((.8,2.12),(-3.2,-1.7),(1.0,1.36),GOLD,lambda s:tilt((s*1.4,-2.4,1.15),'Y',-s*13))
    # body
    f.box((-1.6,1.6),(-.4,1.7),(-1.5,1.6),belly(-.75))
    f.box((-1.1,1.1),(1.6,3.0),(-1.0,1.2),belly(-.55))
    f.box((-.6,.6),(2.9,3.7),(-.45,.75),space)
    for y in (-.05,.35,.75): f.pair((1.5,1.67),(y-.09,y+.09),(-.55,.6),C,glow=True)     # gills
    # tail: tall crescent
    f.box((-.27,.27),(3.45,4.15),(-1.0,1.5),fin)
    f.box((-.24,.24),(3.95,4.6),(1.2,2.5),fin); f.box((-.2,.2),(4.4,4.95),(2.35,3.2),C,glow=True)
    f.box((-.24,.24),(3.95,4.5),(-1.8,-.7),fin); f.box((-.2,.2),(4.3,4.75),(-2.3,-1.7),C,glow=True)
    # back fin
    f.box((-.32,.32),(.5,2.3),(1.5,2.4),fin); f.box((-.28,.28),(1.0,2.6),(2.3,3.2),fin); f.box((-.24,.24),(1.6,2.8),(3.1,3.9),C,glow=True)
    # side fins
    def F(s): return tilt((s*1.5,-.1,-1.0),'Y',s*26)@tilt((s*1.5,-.1,-1.0),'Z',s*14)
    f.pair((1.35,2.7),(-.35,.7),(-1.18,-.82),fin,F); f.pair((2.6,3.15),(-.1,.68),(-1.14,-.86),C,F,glow=True)
    f.pair((.4,.7),(2.0,2.7),(-1.5,-.9),space)
    # planet ring round the body, the thing that makes it the top prize
    A=M.Translation((0,.55,.15))@M.Rotation(math.radians(26),4,'X'); n=12; r=2.72; w=2*r*math.tan(math.pi/n)
    for i in range(n):
        m=A@M.Rotation(i*2*math.pi/n,4,'Y')
        f.box((-w/2,w/2),(-.38-.02*(i%2),.38+.02*(i%2)),(r-.16-.02*(i%2),r+.16+.02*(i%2)),GOLD if i%2 else '#ffab2b',m)
        if i in (2,9): f.box((-.42,.42),(-.52,.52),(r-.42,r+.42),C,m,glow=True)     # two glowing moons
        if i in (5,11): f.box((-.36,.36),(-.48,.48),(r-.36,r+.36),PK,m)
    for b in f.b: b['t']=BT
    return f
