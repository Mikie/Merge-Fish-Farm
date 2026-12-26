"""Extra shapes for the four top fish (Dragon, Alien, Crystal, Kraken). Builds on mixkit, changes nothing in it."""
from mixkit import *
def curve(P,n):
    """smooth path through the points, n steps between each pair"""
    P=[V(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; out=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(n): t=k/n; out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out+[P[-1]]
def tube(f,P,rad,col,up=(0,0,1),sides=8,flat=1.0):
    """thick tube along any path. rad(t) with t 0..1, col(i,k). Returns the frames (point, side, up, radius).
    up stays on the outside of the curl, so k near sides/4 is always the back of a tentacle"""
    P=[V(p) for p in P]; n=len(P); fr=[]; u=V(up)
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); u=(u-t*u.dot(t)).normalized(); fr.append((p,t.cross(u).normalized(),u.copy(),rad(i/(n-1))))
    vs=[p+(r*math.cos(a)+w*math.sin(a)*flat)*q for p,r,w,q in fr for a in [(k+.5)*2*math.pi/sides for k in range(sides)]]
    fs=[(i*sides+k,i*sides+(k+1)%sides,(i+1)*sides+(k+1)%sides,(i+1)*sides+k) for i in range(n-1) for k in range(sides)]
    f.add(vs,fs+[tuple(range(sides-1,-1,-1)),tuple(range((n-1)*sides,n*sides))],[col(i,k) for i in range(n-1) for k in range(sides)]+[col(0,0),col(n-2,0)]); return fr
def beam(f,a,b,w0,w1,col,up=(0,0,1)):
    """square bar between two points, w0 thick at a and w1 at b"""
    a,b=V(a),V(b); m=frame(a,b-a,up); f.box(m,w0,w0,(b-a).length,col,w1/w0)
def skin(f,P,tris,th,cols):
    """folded sheet (list of 3d points and faces) made solid by pushing it along th"""
    P=[V(p) for p in P]; n=len(P); th=V(th); E={}
    for t in tris:
        for a,b in zip(t,t[1:]+t[:1]): E[(a,b)]=1
    rim=[(a,b) for a,b in E if (b,a) not in E]
    f.add([p-th/2 for p in P]+[p+th/2 for p in P],list(tris)+[tuple(n+i for i in reversed(t)) for t in tris]+[(b,a,n+a,n+b) for a,b in rim],list(cols)+list(cols)+[cols[0]]*len(rim))
def crystal(f,base,d,r,h,tones,glow=None,tip=.34,sides=6,spin=.3,low=.72):
    """gem column: narrow foot, wide shoulder, pointed end. Every side is one clean tone. glow = colour of a glowing point"""
    m=frame(base,d,(0,-1,0),spin); A=[(r*low*math.cos(a),r*low*math.sin(a),0) for a in [k*2*math.pi/sides for k in range(sides)]]; z=h*(1-tip); B=[(x/low,y/low,z) for x,y,_ in A]
    side=[tones[k%len(tones)] for k in range(sides)]; q=[(k,(k+1)%sides,sides+(k+1)%sides,sides+k) for k in range(sides)]
    if glow:
        f.add(A+B,q+[tuple(range(sides-1,-1,-1)),tuple(range(sides,2*sides))],side+[tones[0]]*2,m); g=f.glow; f.glow=True
        f.add(B+[(0,0,h)],[(k,(k+1)%sides,sides) for k in range(sides)]+[tuple(range(sides-1,-1,-1))],glow,m); f.glow=g
    else: f.add(A+B+[(0,0,h)],q+[(sides+k,sides+(k+1)%sides,2*sides) for k in range(sides)]+[tuple(range(sides-1,-1,-1))],side+[tones[(k+1)%len(tones)] for k in range(sides)]+[tones[0]],m)
def lathe(f,m,prof,cols,n=16):
    """turned shape from (radius, height) steps, closed at both ends. cols = one per step, or function(step, side)"""
    k=len(prof); c=lambda i,j: cols(i,j) if callable(cols) else cols[i]
    f.add([(r*math.cos(a),r*math.sin(a),z) for r,z in prof for a in [(j+.5)*2*math.pi/n for j in range(n)]],
        [(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range((k-1)*n,k*n))],[c(i,j) for i in range(k-1) for j in range(n)]+[c(0,0),c(k-2,0)],m)
