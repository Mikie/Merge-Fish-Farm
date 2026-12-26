from mixkit_top import *
SCALE=1
def make():
    f=Fish('CrystalCarp'); G='#ffb52e';C='#7fe6ff';VI=['=#b28cff','=#d9c6ff','=#8a5ff0','=#c4a6ff','=#7a4be0','=#ece2ff']; K='=#1b2360'
    ICE=['=#f2fdff','=#7fe6ff','=#bff4ff','=#3aa7e8','=#a4eeff','=#dcfaff']
    TONE=['=#3c4fc0','=#2f74d8','=#3aa7e8','=#5fd0f8','=#7fe6ff','=#b9f3ff','=#f2fdff']
    # body cut like a gem: rings turned half a step, so every side is a flat triangle in one clean tone
    ST=[(-2.7,1.34,1.14,.0),(-2.2,1.62,1.42,.0),(-1.1,1.72,1.5,.0),(.1,1.52,1.34,.02),(1.2,1.0,.92,.06),(2.2,.44,.5,.1)]; vs=[]; fs=[]; cs=[]
    for i,(y,w,h,z) in enumerate(ST):
        for k in range(8):
            a=(k+.5*(i%2)+.5)*math.pi/4; vs.append(V((w*math.cos(a)*1.06,y,z+h*math.sin(a)*1.06)))
    for i in range(len(ST)-1):
        for k in range(8):
            a,b=i*8+k,i*8+(k+1)%8; c,d=(i+1)*8+k,(i+1)*8+(k+1)%8
            fs+=[(a,b,c),(b,d,c)] if i%2==0 else [(a,b,d),(a,d,c)]
    for t in fs:
        p,q,r=(vs[x] for x in t); n=(q-p).cross(r-p).normalized(); o=(p+q+r)/3; n=n if n.dot(o-V((0,o.y,0)))>0 else -n
        cs.append(TONE[max(0,min(6,round(2.8+2.4*n.z+1.9*(noise(o.x,o.y,o.z)-.5)*2)))])
    f.add(vs,fs+[tuple(range(7,-1,-1)),tuple(range(40,48))],cs+['=#a4eeff',TONE[1]]); F=-2.7
    # smooth, calm face
    for s in (1,-1): mark(f,FRONT(F,.24,s*.56),rect(.6,.74),K); mark(f,FRONT(F,.24,s*.56),rect(.26,.28,.12,.17),WHITE,.055)
    cheeks(f,F,.78,-.36,'=#c9a4ff',.3,.2); mark(f,FRONT(F,-.36),[(-.34,.06),(-.2,-.12),(.2,-.12),(.34,.06),(.2,.02),(-.2,.02)],K,.045)
    # gold setting round the neck, carrying one gem
    vv=[]
    for y,k in ((-1.75,1.0),(-1.75,1.13),(-1.25,1.15),(-1.25,1.0)): vv+=[(1.72*k*math.cos(a),y,1.5*k*math.sin(a)) for a in [(j+.5)*math.pi/8 for j in range(16)]]
    f.add(vv,[(i*16+j,i*16+(j+1)%16,((i+1)%4)*16+(j+1)%16,((i+1)%4)*16+j) for i in range(4) for j in range(16)],'='+G)
    prism(f,frame((0,-1.72,1.72),(0,-.75,.66)),.54,.5,.24,'='+G,6,z0=-.1); f.glow=True; prism(f,frame((0,-1.72,1.72),(0,-.75,.66)),.4,.14,.44,C,6,z0=.08); f.glow=False
    # the geode: crystals of different height growing out of the back
    for x,y,z,dx,dy,r,h,t,g in ((0,-.2,1.0,0,.14,.68,3.95,ICE,C),(-.62,-.62,.95,-.42,-.1,.46,2.3,VI,None),(.66,-.5,.95,.5,-.08,.46,2.0,ICE,C),(.55,.55,.85,.42,.42,.5,2.4,VI,None),(-.6,.5,.85,-.5,.36,.48,2.1,ICE,C),(0,1.05,.65,.02,.42,.4,1.5,ICE,C),(-1.0,.0,.75,-1.0,.1,.32,1.3,ICE,None)):
        crystal(f,(x,y,z),(dx,dy,1),r,h,t,g,spin=x+y)
    # tail: fan of three long shards, joined at the root. Side fins are shards too
    DEEP=['=#8a5ff0','=#b28cff','=#6a45d8','=#c4a6ff']
    prism(f,frame((0,1.75,.1),(0,1,0)),.72,.62,.3,'='+G,8)
    for d,h,w in (((0,.55,.95),2.75,.5),((0,1,.06),1.95,.44),((0,.62,-.85),2.2,.46)):       # broad kite shards with glowing points
        m=frame((0,1.75,.1),d,(1,0,0)); z=h*.62; kite=lambda a,b_,z:[m@V(p) for p in ((.0-b_,0,z),(0,-a,z),(b_,0,z),(0,a,z))]
        U=kite(.5,w*1.15,z); hexa(f,kite(.26,w*.45,0),U,[DEEP[1],DEEP[1]]+DEEP)
        f.glow=True; f.add(U+[m@V((0,0,h))],[(3,2,1,0),(0,1,4),(1,2,4),(2,3,4),(3,0,4)],C); f.glow=False
    for s in (1,-1): crystal(f,(s*1.35,-.7,-.45),(s*1,.5,-.12),.42,1.7,VI,None,.5); crystal(f,(s*1.3,-.25,-.55),(s*.7,.8,-.25),.32,1.3,ICE,None,.5)
    return f
