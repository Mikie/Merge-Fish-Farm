from blockkit import *
def make():
    f=Block('Guppy'); O='#ff8c1a';L='#ffae2e';B='#ffeebf';R='#ff4b2b';Y='#ffd93b';C='#25c7d9';K='#2a1712';W='#ffffff';P='#ff7f7a'
    top,mid,bel=flat(L),flat(O),flat(B,.03)
    def coat(lo,hi):
        """bright back, orange sides, cream belly with a stepped edge"""
        def g(p,*a):
            if p.z>hi: return top(p,*a)
            return bel(p,*a) if p.z<lo else mid(p,*a)
        return g
    body=coat(-.55,.95)
    def side(p,fc,*a):                                                      # two turquoise guppy spots
        if fc in('left','right'):
            for y,z in ((.3,.4),(1.1,.0)):
                if abs(p.y-y)<.3 and abs(p.z-z)<.3: return flat(C)(p,fc,*a)
        return body(p,fc,*a)
    head=coat(-.7,1.1)
    def cheek(p,fc,*a):
        if fc in('left','right') and -1.45<p.y<-.95 and -.6<p.z<-.3: return P
        return head(p,fc,*a)
    # rounded head: a core box with a smaller step on the top, belly and face
    f.box((-1.38,1.38),(-2.1,-.3),(-1.12,1.14),cheek)
    f.box((-1.08,1.08),(-1.85,-.2),(-1.5,1.5),cheek)
    smile=["","","","","","...K.....K...",".PPKKKKKKKPP.","....KPPPK....",".....KKK....."]
    f.box((-1.34,1.34),(-2.5,-2.0),(-.9,.95),art(smile,{'K':K,'P':'#ff7a78'},'front',head),t=.206)
    f.box((-1.06,1.06),(-.45,1.3),(-1.2,1.22),side)
    f.box((-.62,.62),(1.2,2.05),(-.7,.78),O)
    # dark glossy eyes set into the front corners, one glint that wraps round, warm lower rim
    e={'K':K,'W':W,'O':'#8a3a10'}
    inn=["KKW","KKW","KKK","KOO"]; outr=[r[::-1] for r in inn]
    f.pair((.8,1.4),(-2.56,-1.96),(-.12,.7),(art(inn,e,'front',art(outr,e,'right',flat(K,0))),art(outr,e,'front',art(inn,e,'left',flat(K,0)))),t=.2)
    # huge flag tail: the one thing you remember about a guppy
    def fan(p,fc,*a):
        if p.y>3.3 or abs(p.z-.1)>(1.95 if p.y>2.5 else 9): return flat(Y)(p,fc,*a)
        if fc in('left','right') and any(abs(p.y-y)<.26 and abs(p.z-z)<.26 for y,z in ((2.4,.35),(3.0,1.3),(3.0,.1),(3.0,-1.1))): return flat(C)(p,fc,*a)
        return flat(R)(p,fc,*a)
    f.box((-.27,.27),(1.85,2.6),(-1.1,1.3),fan)
    f.box((-.33,.33),(2.5,3.3),(-2.25,2.45),fan)
    f.box((-.27,.27),(3.2,3.8),(-1.5,1.7),fan)
    # sail fin in steps, leaning back
    f.box((-.27,.27),(-.95,1.0),(1.1,1.9),R); f.box((-.23,.23),(-.4,1.35),(1.8,2.45),lambda p,*a:flat(Y if p.z>2.2 else R)(p,*a)); f.box((-.27,.27),(.35,1.6),(2.35,2.8),Y)
    f.pair((.95,2.05),(-.45,.55),(-.75,-.43),(lambda p,*a:flat(Y if p.x>1.65 else R)(p,*a),lambda p,*a:flat(Y if p.x<-1.65 else R)(p,*a)),lambda s:tilt((s*1.0,0,-.6),'Y',s*28)@tilt((s*1.0,0,-.6),'Z',s*18))
    f.pair((.3,.6),(.1,.8),(-1.7,-1.1),R)
    return f
