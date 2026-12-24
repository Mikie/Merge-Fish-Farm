"""Mixed style for Merge Fish Farm (style C): chunky flat-faced head + thick shaped fins + few flat colours.
Uses the palette, export and camera code from fishkit. 1 unit = 1 stud, nose -Y, up +Z."""
from fishkit import *
SIDE=M(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))          # polygon (y,z), thickness along x

class Body(Loft):
    """stations (y, halfwidth, top, bottom, top cut, belly cut in, belly cut up). Cuts are in studs."""
    def ring(s,q):
        y,w,t,b,tc,bx,bz=q
        return [V(p) for p in ((-w+tc,y,t),(w-tc,y,t),(w,y,t-tc),(w,y,b+bz),(w-bx,y,b),(-w+bx,y,b),(-w,y,b+bz),(-w,y,t-tc))]

def slab(f,m,pts,t,col): f.plate(m,pts,t,col,z0=-t/2)
def tip(f,m,pts,t,col,c2,a,b):
    """thick fin whose part left of the line a->b has a second colour"""
    slab(f,m,clip(pts,b,a),t,col); slab(f,m,clip(pts,a,b),t,c2)
def mark(f,m,pts,col,h=.03): f.plate(m,pts,.1+h,col,z0=-.1)   # flat painted-on shape, standing h proud
def rect(w,h,x=0,y=0): return [(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]
def hexa(f,a,b,col):
    """solid between two 4-point ends"""
    f.add(list(a)+list(b),[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
def studs4(f,y,z,col,dx=.48,dy=.42,w=.46):
    for x in (-dx,dx):
        for yy in (y-dy,y+dy): f.box(M.Translation((x,yy,z)),w,w,.23,col,z0=-.05)
FRONT=lambda y,z,x=0: frame((x,y,z),(0,-1,0))
