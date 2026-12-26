from mixkit import *
SCALE=.97
def make():
    f=Fish('AstroAngelfish'); B='#2a4aa8';W='#f4f6ff';W2='=#c4cee6';Y='#ffcf33';Y2='=#d99a18';C='#5ff0ff';K='=#1a1e3c';R='=#e8323c'
    b=Body([(-1.9,.92,1.0,-.95,.2,.2,.2),(-1.5,1.12,1.3,-1.25,.28,.34,.34),(-.3,1.2,1.5,-1.4,.3,.38,.38),(.7,1.0,1.36,-1.24,.28,.34,.34),(1.4,.66,.86,-.74,.2,.22,.22),(1.9,.4,.5,-.42,.12,.12,.12)])
    b.build(f,lambda i,k:'#4d78e0' if i==0 else W if i==1 else (lambda p,n,a,c:soft(W if p.y<.12 else B,p,.03)),front='#4d78e0'); F=-1.9
    eyes(f,F,.5,.24,.56,.72,K); cheeks(f,F,.68,-.32,'=#ff8fa8',.28,.2); smile(f,F,-.24,.32,.36,K)
    # open helmet: thick gold neck ring, white rim around the face, clear in front, two shine marks
    ring(f,frame((0,-1.36,.04),(0,-1,0)),1.52,.36,.42,Y,12)
    ring(f,frame((0,-1.95,.04),(0,-1,0)),1.5,.2,.26,'#ffffff',12)
    for a in (45,135,225,315):
        m=frame((1.5*math.cos(math.radians(a)),-1.7,.04+1.5*math.sin(math.radians(a))),(0,-1,0)); f.box(m,.34,.3,.5,'=#bfefff',z0=-.25)
    # chest pack with one light, air tank studs on the back
    f.box(M.Translation((0,-.55,1.42)),1.3,1.15,.62,W,.9); f.box(M.Translation((0,-.55,2.02)),.86,.72,.14,W2)
    f.glow=True; f.box(M.Translation((0,-.55,2.12)),.46,.4,.14,C); f.glow=False
    for s in (1,-1):
        prism(f,TR(s*.98,-.2,1.12,rx=-90),.34,.34,.92,'=#aeb9d6',8,z0=-.2); prism(f,TR(s*.98,-.2,1.12,rx=-90),.22,.16,.26,Y2,8,z0=.7)
        f.glow=True; f.box(frame((s*1.18,-.35,.1),(s,0,0)),.62,.24,.12,C,z0=-.02); f.glow=False
    f.box(TR(.42,-1.75,1.42,rx=8),.1,.1,.62,W2); prism(f,TR(.42,-1.84,2.02),.2,.2,.32,R,6)
    # angelfish outline: one tall sail above, one below
    tip(f,SIDE,[(.15,1.2),(.75,2.5),(1.7,3.35),(2.0,3.2),(1.75,2.1),(1.45,.6)],.46,Y,'#fff0a8',(-9,2.75),(9,2.75))
    tip(f,SIDE,[(.2,-1.1),(1.3,-.5),(1.65,-1.7),(1.8,-2.5),(1.55,-2.65),(.85,-2.0)],.46,Y,'#fff0a8',(9,-2.2),(-9,-2.2))
    for s in (1,-1):
        for y,z,r in ((.62,.55,.42),(1.12,-.18,.32),(.5,-.6,.3)):
            p,n=b.surf(2 if s>0 else 6,y,(.5)); q=frame((p.x,y,z),(s,.25,0)); f.plate(q,star(r,k=.52),.16,'='+Y,z0=-.08)
    paddles(f,1.12,-.55,-.62,W,Y,.85)
    fantail(f,[(1.6,-.3),(1.6,.38),(2.2,1.05),(3.0,1.3),(3.25,1.1),(2.95,.05),(3.25,-.95),(2.95,-1.15),(2.2,-.9)],Y,'#fff0a8',2.86,.05)
    return f
