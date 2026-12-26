from mixkit_top import *
SCALE=1
def make():
    """a real eel dressed as Santa's helper: one green body from nose to tail, red cap, elf ears, candy cane bands, wavy red fin"""
    f=Fish('ElfEel'); G='#45cc70';L='#d2f7ae';E='#2f9f55';R='#e6303a';W='#fff6ea';Y='#ffc928';K='=#1d2b1c'
    # body: starts as wide as the head and never stops tapering; swings out, back across, then the tail lifts
    Q=curve([(0,-2.0,1.05),(.1,-1.35,.62),(.55,-.55,.0),(1.1,.45,-.25),(.75,1.6,-.1),(-.5,2.55,.3),(-1.5,3.15,1.1),(-1.65,3.25,2.1),(-1.05,3.05,2.8)],8)
    D_=[0]
    for u,v in zip(Q,Q[1:]): D_.append(D_[-1]+(v-u).length)
    tot=D_[-1]; m_=30; E_=[]
    for i in range(m_+1):
        x=tot*i/m_; j=max(k for k in range(len(D_)-1) if D_[k]<=x+1e-6); E_.append(Q[j].lerp(Q[j+1],(x-D_[j])/(D_[j+1]-D_[j])))
    rad=lambda t:.98-.24*min(1,t/.3)-.46*max(0,(t-.3)/.7)**1.2
    band={}                                                                              # wide candy cane bands
    for a in (3,11,19): band.update({a:R,a+1:'='+W,a+2:'='+W,a+3:R})
    fr=tube(f,E_,rad,lambda i,k:band.get(i,'='+L if k in(5,6) and i<24 else G),sides=8)
    # even round scallops down the back, each a bit smaller than the last
    for n in range(5):
        cut=[]
        for j in range(5):
            i=6+n*4+j; c0,r,u,w=fr[i]; h_=.14+(.6-.07*n)*math.sin(math.pi*(j+.35)/4.7)**.75; t=.34-.03*n; o=c0+u*w*.85; cut.append([o-r*t/2,o+r*t/2,o+r*t/2+u*h_,o-r*t/2+u*h_])
        for a,b in zip(cut,cut[1:]): hexa(f,a,b,R)
    # leaf shaped tail fin with a bell on the end
    d=(E_[-1]-E_[-3]).normalized(); r=fr[-1][1]; u=r.cross(d); u=u if u.dot(fr[-1][2])>0 else -u; e=E_[-1]
    q=M.Translation(e-d*.25)@M(((d.x,u.x,r.x,0),(d.y,u.y,r.y,0),(d.z,u.z,r.z,0),(0,0,0,1)))
    # the tail wears an elf shoe: white cuff, curled toe, bell on the tip
    slab(f,q,[(-.15,-.42),(-.15,.36),(.4,.4),(.85,.72),(1.0,1.25),(1.35,1.3),(1.42,.7),(1.15,.05),(.7,-.36)],.62,R); prism(f,frame(e-d*.32,d,u),.5,.5,.3,'='+W,8); ball(f,tuple(q@V((1.2,1.5,0))),.32,lambda i,j:'='+Y,8,4)
    # head: same green, so it is one animal
    n0=len(f.v); F=-3.35; h=Body([(F,1.12,1.0,-.86,.24,.26,.26),(-3.0,1.26,1.2,-1.08,.32,.38,.36),(-2.1,1.26,1.2,-1.08,.32,.38,.36),(-1.6,1.12,1.06,-1.0,.34,.4,.38)])
    h.build(f,lambda i,k:'='+L if k in(3,4,5) else (lambda p,n,i,j:soft(G,p,.018)),front='='+G,back='='+G)
    f.box(FRONT(F+.1,-.36),1.6,.82,.24,'='+L,.8,z0=-.06)                                  # pale snout
    eyes(f,F,.64,.34,.62,.74,K); cheeks(f,F,.98,-.2,'=#ff8f8f',.28,.22)
    mark(f,FRONT(F-.09,-.3),[(-.52,.1),(-.36,-.2),(-.08,-.34),(.24,-.3),(.46,-.1),(.56,.22),(.28,.1)],K,.04)
    mark(f,FRONT(F-.09,-.3),[(-.2,-.18),(.02,-.1),(.26,-.16),(.16,-.27),(-.06,-.28)],'=#ff7f86',.06); mark(f,FRONT(F-.09,-.3),rect(.2,.15,-.05,.03),WHITE,.07)
    for s in (1,-1):                                                                     # gills
        # elf ears in the eel's own colour, with a gold ring
        a=[V((s*1.1,y,z)) for y,z in ((-2.95,-.2),(-2.3,-.2),(-2.3,.66),(-2.95,.66))]; b=[V((s*2.1,y,z)) for y,z in ((-2.72,.42),(-2.3,.42),(-2.3,1.12),(-2.72,1.12))]; c=[V((s*2.95,y,z)) for y,z in ((-2.48,1.5),(-2.28,1.5),(-2.28,1.7),(-2.48,1.7))]
        hexa(f,a,b,G); hexa(f,b,c,'='+E); f.box(TR(s*1.95,-2.5,.16),.36,.36,.36,'='+Y)
    # red cap with a white band, folded to the side so the back stays free
    f.box(TR(0,-2.5,1.18),2.56,1.95,.56,'='+W,.98,z0=-.16)
    tube(f,curve([(0,-2.45,1.45),(0,-2.4,2.1),(-.3,-2.35,2.75),(-1.0,-2.4,3.1),(-1.8,-2.45,3.0)],3),lambda t:.92-.64*t,lambda i,k:R if (i//3)%2==0 else '#f2525a',up=(0,1,0)); ball(f,(-2.05,-2.45,2.92),.42,lambda i,j:'='+Y,8,4)
    o=V((0,-1.7,-.1))                                                                    # head and cap a size smaller, so the body shows
    for i in range(n0,len(f.v)): f.v[i]=o+(V(f.v[i])-o)*.86+V((0,0,.95))
    return f
