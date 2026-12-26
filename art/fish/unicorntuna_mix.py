from mixkit import *
SCALE=1
RB=('#ff5a5a','#ff9a3c','#ffe14a','#5fd65a','#4aa8ff','#a86bff')
def make():
    f=Fish('UnicornTuna'); W='#ffffff';S='#d9d2f5';G='#ffb52e';K='=#33204e';P='=#ff9cc8'
    coat=lambda p,n,i,j:soft('#f7f5ff',p,.03)
    shade_=lambda p,n,i,j:soft(S,p,.03)
    # horse in a jump: head high, chest forward, back falling to the tail
    b=Body([(-1.75,1.0,1.9,-.5,.24,.3,.3),(-1.3,1.24,2.0,-.98,.3,.42,.46),(-.2,1.3,1.5,-1.26,.34,.46,.5),(.9,1.04,.92,-1.06,.28,.38,.42),(1.7,.62,.5,-.66,.18,.2,.22),(2.15,.42,.32,-.42,.1,.1,.1)])
    b.build(f,lambda i,k:shade_ if k in(3,4,5) else coat,front='#f7f5ff')
    h=Body([(-2.75,1.1,2.3,.42,.22,.24,.24),(-2.4,1.28,2.5,.22,.3,.34,.34),(-1.4,1.28,2.52,.2,.3,.34,.34),(-1.05,1.05,2.3,.4,.28,.3,.3)]); h.build(f,lambda i,k:shade_ if k==4 else coat,front='#f7f5ff'); F=-2.75
    # short muzzle carries the smile, eyes above it
    f.box(FRONT(F,.78),1.5,.72,.3,'=#ffe3f0',.88,z0=-.05)
    for s in (1,-1):
        mark(f,FRONT(F-.25,1.0,s*.46),rect(.16,.14),'=#e58ab8',.03)
        mark(f,FRONT(F,1.62,s*.68),rect(.62,.8),K); mark(f,FRONT(F,1.62,s*.68),rect(.26,.3,.1,.18),WHITE,.055)
        for i,a in enumerate((18,46)): f.box(FRONT(F,1.86-.1*i+.0,s*(1.0-.02*i))@M.Rotation(-s*math.radians(90-a),4,'Z'),.12,.42,.12,K,z0=0)
        mark(f,FRONT(F,.98,s*.95),rect(.26,.22),P,.03)
        # ears
        m=TR(s*.86,-1.75,2.4,ry=s*14); f.box(m,.5,.36,.84,W,.35); f.box(m@TR(0,-.15,.06),.28,.12,.58,P,.4)
    smile(f,F-.25,.74,.26,.26,K,None)
    # gold horn, twisted in steps, and the forehead gem
    m=TR(0,-2.2,2.36,rx=24); prism(f,m,.6,.6,.22,'=#d98f14',6)
    for i in range(4):
        r=.5-.1*i; prism(f,m@M.Rotation(i*.5,4,'Z'),r,r-.14,.56,'='+G,6,z0=.18+i*.52)
        f.glow=True; prism(f,m@M.Rotation(i*.5,4,'Z'),r+.05,r+.05,.13,'#ffe98a',6,z0=.12+i*.52) if i else None; f.glow=False
    f.box(FRONT(F+.02,2.12)@M.Rotation(math.pi/4,4,'Z'),.34,.34,.2,'=#37e6e0',.6)
    # mane: broad rainbow locks from the head down the back
    Z=((-1.75,2.4,1.0),(-1.2,2.3,1.05),(-.65,1.95,1.0),(-.1,1.55,.92),(.42,1.2,.82),(.92,.9,.7))
    for i,(y,z,k) in enumerate(Z): slab(f,M.Translation((0,y,z))@SIDE,[(x*k,q*k) for x,q in ((-.42,-.4),(-.3,.55),(.2,1.0),(.95,1.08),(.72,.5),(.62,-.5))],1.02-.09*i,RB[i])
    # the same locks fall down both sides of the neck, side by side
    for s in (1,-1):
        for i,(y,w,top,l) in enumerate(((-.98,1.27,1.88,1.3),(-.46,1.29,1.62,1.45),(.06,1.27,1.4,1.05))):
            a=lambda X,Z,h,ox,oz,dy=0:[V((s*(X-ox),y+dy-h,Z-oz)),V((s*(X+ox),y+dy-h,Z+oz)),V((s*(X+ox),y+dy+h,Z+oz)),V((s*(X-ox),y+dy+h,Z-oz))]
            c0,c1,c2,c3=a(.3,top+.12,.27,.06,.16),a(w-.1,top-.1,.27,.1,.12),a(w+.06,top-.5,.27,.14,.02,.06),a(w+.05,top-l,.15,.11,0,.24)
            hexa(f,c0,c1,RB[i+1]); hexa(f,c1,c2,RB[i+1]); hexa(f,c2,c3,RB[i+1])
    # back fins stretched out like hind legs in the jump
    for s in (1,-1): tip(f,TR(s*.72,1.25,-.5,ry=s*16),[(s*x,y) for x,y in ((-.1,-.4),(.55,-.1),(1.15,.75),(1.0,1.15),(.5,.85),(-.1,.45))],.36,W,'='+G,(-9,.62),(9,.62))
    # flowing tail in the same stripes
    n=5
    def pt(t,e): c=V((0,1.95+1.75*t,-.1+1.15*math.sin(t*2.3))); H=.62+2.15*t**.8; return c+V((0,-.28*(e*e*4)*t,e*H))
    for k in range(6):
        e0,e1=.5-k/6,.5-(k+1)/6; end=(.92,1,.9,1.02,.9,.96)[k]; cut=[]
        for i in range(n+1):
            t=end*i/n; x=.2+.4*t; cut.append([pt(t,e1)+V((-x,0,0)),pt(t,e1)+V((x,0,0)),pt(t,e0)+V((x,0,0)),pt(t,e0)+V((-x,0,0))])
        [hexa(f,a,c,RB[k]) for a,c in zip(cut,cut[1:])]
    # front fins like jumping legs, gold hooves
    for s in (1,-1):
        A=lambda x,y,z,w,q:[V((s*(x-w),y,z-q)),V((s*(x+w),y,z-q)),V((s*(x+w),y,z+q)),V((s*(x-w),y,z+q))]
        u=.35 if s>0 else 0
        a,c,d=A(1.15,-.9,-.45,.22,.42),A(1.5,-1.9,-.62+u,.24,.34),A(1.62,-2.45,-.6+u*1.6,.28,.38); hexa(f,a,c,W); hexa(f,c,d,'='+G)
    # tuna finlets
    for i in range(3): slab(f,M.Translation((0,.2+.55*i,-1.12+.2*i))@SIDE,[(-.24,.2),(.34,.2),(.72,-.42),(.4,-.5)],.36,'='+G)
    return f
