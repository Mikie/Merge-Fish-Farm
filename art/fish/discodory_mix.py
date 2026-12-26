from mixkit import *
SCALE=.97
def make():
    f=Fish('DiscoDory'); G='#8b4dff';L='#c7a6ff';D='#5a26c4';P='#ff5fd2';C='#37e6e0';K='=#22104a'
    LIGHT={(-3,1),(0,2),(3,-1),(5,1),(-1,-2)}
    def coat(p,n,i,j):
        """big square light spots, as if the ball is throwing them"""
        a,b_=math.floor((p.y+2.1)/.62),math.floor((p.z+1.9)/.62)
        if abs(n.x)>.4 or n.z>.4:
            h=(a*2+b_*3+(1 if p.x>0 else 0))%7
            if h==0: return soft(P,p,.02)
            if h==3: return soft(L,p,.02)
        return soft(G,p,.05)
    # tall coin: narrow from the front, big and round from the side
    b=Body([(-1.95,.98,1.05,-1.05,.2,.2,.2),(-1.6,1.08,1.55,-1.5,.26,.3,.3),(-.7,1.1,2.02,-1.95,.3,.34,.34),(.4,1.02,2.0,-1.92,.3,.34,.34),(1.3,.76,1.4,-1.3,.24,.26,.26),(1.85,.42,.62,-.55,.14,.14,.14)])
    b.build(f,lambda i,k:coat,front=G); F=-1.95
    cheeks(f,F,.74,-.42,'=#ff5fa8',.3,.22); smile(f,F,-.32,.44,.54,K)
    # big star glasses worn over the eyes
    for s in (1,-1):
        q=FRONT(F,.42,s*.66); f.plate(q,star(.98,k=.6),.24,'='+P,z0=-.02); f.plate(q,star(.74,k=.62),.08,'=#ffe3f8',z0=.2)
        mark(f,FRONT(F-.26,.4,s*.6),rect(.5,.62),K,.05); mark(f,FRONT(F-.26,.4,s*.6),rect(.2,.22,.1,.14),WHITE,.08)
    # the mirror ball on its stalk: square tiles in three greys, some lit up
    prism(f,TR(0,-.25,1.9),.86,.62,.34,'=#ffc23a',10); prism(f,TR(0,-.25,2.2),.42,.36,.3,'=#5a5f78',8)
    tiles=('=#ffffff','=#c3cde0','=#93a0bb','=#dfe6f5'); glow={(1,7):C,(2,2):C,(3,9):C,(2,5):C,(3,4):C,(1,11):C}
    ball(f,(0,-.25,3.3),1.16,lambda i,j:{0:'=#ff8fdc',5:'=#ffd35c',3:'=#b58cff'}.get((i*5+j*3)%7) or tiles[(i*3+j*2+i*j)%4],12,6,glow)
    # dance pose: one fin up, one down
    for s,a in ((1,-52),(-1,34)):
        q=M.Translation((s*.98,-.75,-.25))@M.Rotation(s*math.radians(a),4,'Y')
        tip(f,q,[(s*x,y) for x,y in ((-.1,-.4),(.8,-.72),(1.5,-.5),(1.62,.3),(1.2,.8),(-.1,.45))],.42,D,'#ff9be6',(s*1.05,9*s),(s*1.05,-9*s))
    fantail(f,[(1.6,-.35),(1.6,.5),(2.2,1.5),(3.0,1.75),(3.3,1.5),(3.0,.15),(3.3,-1.15),(2.95,-1.4),(2.2,-1.1)],D,'#ff9be6',2.88,.15)
    return f
