"""Sample endpoint identities and a Gram determinant with rational invariants."""
import math
from fractions import Fraction as F
from itertools import permutations
s,c=math.sqrt(2/3),math.sqrt(1/3)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
err=0
for i in range(60):
    u=i/7-3
    for j in range(1,100):
        d=j*math.pi/100
        v=u+2*d
        D=math.hypot(c,s*math.cos(d))
        n=[c*math.cos(d+u)/D,c*math.sin(d+u)/D,-s*math.cos(d)/D]
        for t,sign in [(u,1),(v,-1)]:
            co,si=math.cos(t),math.sin(t)
            err=max(err,abs(dot(n,[s*co,s*si,c])),abs(dot(n,n)-1),
                    abs(dot(n,[c*co,c*si,-s])-math.cos(d)/D),
                    abs(dot(n,[-si,co,0])-sign*c*math.sin(d)/D))
if err>1e-12:raise ArithmeticError(err)
rows=[]
for t in [F(i,10) for i in range(1,6)]:
    x,y=2*t/(1+t*t),(1-t*t)/(1+t*t)
    rows.append([x,y,x*x,x*y,y*y])
def det(a):
    return sum((-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))*
               math.prod(a[i][p[i]] for i in range(5)) for p in permutations(range(5)))
gram=[[sum(r[i]*r[j] for r in rows) for j in range(5)] for i in range(5)]
if not det(gram)==det(rows)**2>0:raise ArithmeticError('Gram')
print('11880 endpoints, maximum error',err,'one exact positive Gram determinant',det(gram))

# Check the linear probe p(n)=n_x by integrating in the observer frame.
# Average at opposite azimuths and their quarter turns integrates degree two.
def frame(t):
    a,b=math.cos(t),math.sin(t)
    return [s*a,s*b,c],[-b,a,0],[c*a,c*b,-s]
def probe(t):
    d,e,f=frame(t)
    # 3-node Gauss quadrature in the normal coordinate integrates degree <=5.
    out=[0.,0.,0.]
    for xi,w in [(-math.sqrt(.6),5/18),(0,4/9),(math.sqrt(.6),5/18)]:
        u=(1+xi)/2
        r=math.sqrt(1-u*u)
        for x,y in [(r,0),(-r,0),(0,r),(0,-r)]:
            nx=u*d[0]+x*e[0]+y*f[0]
            for i,a in enumerate([1,x,y]):
                out[i]+=w*.5*u*nx*a
    return out
for j in range(50):
    t=j*.17
    exact=(2*s*math.cos(t)/3,-math.sin(t)/4,c*math.cos(t)/4)
    if max(abs(a-b) for a,b in zip(probe(t),exact))>1e-12:raise ArithmeticError('probe')
print('50 hemisphere probe phases passed')

# Independent checks of the half-angle transport and odd-coefficient argument.
for i in range(-7,8):
    x=F(i,5)
    for j in range(-6,7):
        y=F(j,4)
        X,Y,Z=1-x*y,x+y,-(1+x*y)  # N has third coordinate sqrt(2)*Z
        D=(1+x*x)*(1+y*y)+2*(1+x*y)**2
        assert X*X+Y*Y+2*Z*Z==D
        for z in (x,y):
            assert (1-z*z)*X+2*z*Y+(1+z*z)*Z==0
        for u,v,w in [(1,2,3),(-3,4,0),(1,-2,-3)]:
            assert (u-2*w)+v*(x+y)+(-u-2*w)*x*y==u*X+v*Y+2*w*Z
series=[F(1),F(5,4)]
for n in range(1,80):
    series.append(((F(5,2)-n)*series[-1]+n*series[-2])/(2*(n+1)))
assert all(x>0 for x in series[:12])
assert all(x*(-1)**(j+1)>0 for j,x in enumerate(series) if j>=12)
print('195 tangent pairs, symmetric lift increments and first 81 kernel coefficients passed')
