from mixkit import *
SCALE=.94
def make():
    f=Fish('IceCreamEel'); P='#ff8fc2';V_='#fff0c8';B='#5fe0b0';W1='#eba85a';W2='=#a8602a';K='=#4a1d2e';W='=#ffffff';R='#e0203a';T_='=#ff5a86';Y='#ffe14a'
    # one smooth S, sampled finely: x swings left and right while the body gets thinner
    def at(t): return V((1.25*math.sin(2.05*math.pi*t),-2.1+5.75*t,.32*max(0,t-.7)/.3))
    N=400; L=[0]
    for i in range(N): L.append(L[-1]+(at((i+1)/N)-at(i/N)).length)
    def by(s): i=min(range(N+1),key=lambda k:abs(L[k]-s)); return at(i/N)
    total=L[-1]; wid=lambda s:1.0-.1*s/total if s<.45*total else 1.0-.045-(.72*((s/total-.45)/.55)**1.25)
    q=lambda s,k=1: tuple(by(s))+(wid(s)*k,wid(s)*k*.96)
    # vanilla and mint scoops
    Worm([q(.0,.86),q(.22,1.04),q(.75,1.04),q(.98,.9)]).build(f,lambda i,k:V_)
    Worm([q(.9,.9),q(1.12,1.1),q(1.95,1.1),q(2.2,.98)]).build(f,lambda i,k:B)
    # waffle cone: real rings and edge strips, so the grid is always even
    st=[]; kind=[]; s=2.05
    while s<total-.35:
        st+=[q(s,1.07),q(s+.17,1.07)]; kind+=['ring','gap']; s+=.17; g=.5*max(.7,wid(s)); st+=[q(s,1.0),q(min(s+g,total-.1),1.0)]; kind+=['wafer','gap']; s+=g
    st.append(q(total)); 
    def cone(i,k):
        if kind[i] in('ring','gap'): return W2
        if (i==2 and k in(0,2,6)) or (i==6 and k==0): return B                # mint drips running down the cone
        if k==0: return P                                                    # pink icing all the way down the back
        return W2 if k in(1,3,5,7) else W1
    Worm(st).build(f,cone,back=W2)
    h=Body([(-3.42,1.12,1.14,-.78,.24,.28,.28),(-3.1,1.26,1.34,-1.02,.32,.4,.38),(-2.05,1.26,1.36,-1.02,.32,.4,.38),(-1.65,1.0,1.06,-.8,.32,.38,.34)])
    h.build(f,lambda i,k:P,front=P); F=-3.42
    for s in (1,-1):                                         # wide awake
        mark(f,FRONT(F,.46,s*.66),rect(.64,.76),K); mark(f,FRONT(F,.46,s*.66),rect(.27,.3,.11,.17),W,.055); mark(f,FRONT(F,-.2,s*.8),rect(.32,.22),T_,.03)
        hexa(f,[V((s*1.1,y,z)) for y,z in ((-2.85,-.62),(-2.1,-.62),(-2.1,-.2),(-2.85,-.2))],[V((s*2.05,y,z)) for y,z in ((-2.45,-.42),(-1.75,-.42),(-1.75,-.12),(-2.45,-.12))],B)
    mark(f,FRONT(F,-.13),[(-.38,.06),(.38,.06),(.34,-.18),(.19,-.36),(-.19,-.36),(-.34,-.18)],K,.04); f.box(FRONT(F,-.42,.0),.38,.42,.16,T_,z0=0)
    # cherry, wafer stick and the rare part: a glowing star
    for z,w in ((1.3,.62),(1.46,.86),(1.98,.6)): f.box(M.Translation((-.22,-2.6,z)),w,w,.26 if w<.8 else .56,'='+R)
    f.box(M.Translation((-.4,-2.8,1.99)),.2,.2,.29,W); f.box(M.Translation((-.15,-2.55,2.2))@M.Rotation(.35,4,'Y'),.13,.13,.6,'=#5d8a2e')
    m=M.Translation((.56,-2.4,1.0))@M.Rotation(.3,4,'Y'); f.box(m,.36,.36,1.75,'=#7a4424'); f.box(m,.4,.4,.2,'=#fff0c8',z0=1.15)
    f.glow=True; f.plate(M.Translation((1.1,-2.5,2.95))@M.Rotation(math.pi/2,4,'X'),star(.66,k=.52),.34,Y,z0=-.17); f.glow=False
    for i,(k,y,t,a) in enumerate(((0,-3.0,.14,.5),(0,-2.05,.2,-.6),(0,-3.0,.82,-.4),(2,-2.9,.72,.6),(2,-2.35,.35,-.5),(6,-2.9,.28,-.6),(6,-2.35,.65,.5),(1,-2.5,.5,.2),(7,-2.5,.5,.9))):
        p,n=h.surf(k,y,t); f.glow=i%2==0; f.box(frame(p,n,spin=a),.5,.19,.15,Y if f.glow else W,z0=-.05); f.glow=False
    # glowing sprinkles on the icing
    for n_,s in enumerate((2.75,3.05,3.85,4.25,5.2,5.6)):
        c=by(s); f.glow=n_%2==0; f.box(TR(c.x+(.28 if n_%2 else -.28)*wid(s),c.y,c.z+wid(s)*.96,rz=n_*53),.44,.18,.16,Y if f.glow else W,z0=-.04); f.glow=False
    # wavy frill that follow the spine
    for s,k in ((1.55,1.0),(3.3,.95),(4.7,.8),(5.95,.6)):
        a,b=by(s-.1),by(s+.1); c=by(s); d=(b-a).normalized(); m=M.Translation(c+V((0,0,wid(s)*.9)))@M.Rotation(math.atan2(-d.x,d.y),4,'Z')@SIDE
        slab(f,m,[(u*k,w*k) for u,w in ((-.55,-.25),(-.42,.6),(.25,1.18),(.66,.96),(.5,-.25))],.44*k,B)
    return f
