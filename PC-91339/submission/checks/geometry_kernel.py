"""Independent comparison with the anchor Schur complement in F_23, before re-scaling."""
from geometry_regular import P,poly,stride,deg,inv
h,t,s,y,z,u,v,d=[P({j:1}) for j in stride]
def cut(f):
    return P({m:c for m,c in f.items() if deg(m,0)<=4})
def times(*args):
    f=poly(1)
    for g in args:f=cut(f*g)
    return f
def anchor(B,N,M):
    # Norms of the two inputs are 1+N and 1+M, pointwise inner product 1+B.
    g=1+B
    k=32*times(g,g,g)-12*times(g,1+N,1+M)
    k-=inv(20)*times(20-12*N,20-12*M)
    def denominator(n):
        a=poly(1)
        for _ in range(4):a=1+times(a,n)*inv(7)
        return a
    return times(k,denominator(N),denominator(M))
def lower():
    # left (t,y,z), right (s,u,v).
    A=384*inv(5); D=96*inv(5); C=32-96*inv(7)
    R=y*u+z*v
    N=y*y+z*z
    M=u*u+v*v
    f=anchor(h*t*s+h*h*R,h*t*t+h*h*N,h*s*s+h*h*M)
    assert f.c(0,1)==84*t*s
    assert f.c(0,2)==A*t*t*s*s+84*R
    assert f.c(0,3)==C*t**3*s**3+192*t*s*R-D*(t*t*M+N*s*s)+A*inv(7)*(t**4*s*s+t*t*s**4)
    def survived(m,idx):
        e=tuple(deg(m,i) for i in idx)
        return e not in [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1)]
    l=P({m:c for m,c in f.c(0,4).items() if survived(m,[1,3,4]) and survived(m,[2,5,6])})
    q=(-D*N+A*inv(7)*t**4)*(-D*M+A*inv(7)*s**4)*inv(A)
    out=l-q
    assert out==96*R**2-24*N*M+(96-96*inv(7))*t*t*s*s*R
    assert (72+96-96*inv(7))%23==13
    print("Section 9, two lifts, diagonal obstructions PASS")
    # double at weighted leading terms
    r=anchor(h*t*s+h*h*t**2*s**2,h*t*t+h*h*t**4,h*s*s+h*h*s**4)
    j=r.c(0,3).c(1,4).c(2,2)[0]
    w=r.c(0,4).c(1,4).c(2,4)[0]
    assert (j,w,(j*j*inv(84*5)+w)%23)==(22,9,13)
    print("Section 6 j,W,obstruction",j,w,13)
def parabolic():
    D2=-48*inv(35)
    def f(a,b):
        x=t*t+a*h*t**5; xp=s*s+a*h*s**5
        Z=t**3+b*h*t**6; Zp=s**3+b*h*s**6
        return anchor(h*(x*s+t*xp)+h*h*D2*Z*Zp,2*h*x*t+h*h*D2*Z**2,2*h*xp*s+h*h*D2*Zp**2)
    j=f(0,0).c(0,3)
    assert j.c(1,4).c(2,5)==poly(7)
    assert j.c(1,3).c(2,6)==poly(1)
    # Keep alpha and beta as polynomial indeterminates in the special model.
    alpha,beta=y,z
    F=f(alpha,beta)
    def entry(i,j):
        return F.c(1,i).c(2,j)
    def corrected(i):
        return cut(entry(i,5)-h*alpha*entry(i,2))
    for i in (1,2):
        for value,order in ((entry(i,3),2),(entry(i,4),2),
                            (corrected(i),3),(entry(i,6),3)):
            assert all(not value.c(0,k) for k in range(order))
    assert entry(4,5).c(0,3)==poly(7) and entry(4,2).c(0,2)==poly(96)
    eq45=corrected(4).c(0,3)
    eq36=entry(3,6).c(0,3)
    assert eq45==7-96*alpha
    assert eq36==1+84*D2*(beta-alpha)
    a=7*inv(96)%23; b=(a-inv(84*D2))%23
    assert not eq45.rem(alpha-a,3)
    assert not eq36.rem(alpha-a,3).rem(beta-b,4)
    print("Section 6.1 adjusted row: pivot cross orders >= 2,2,3,3 and both cubic equations PASS")
    c=f(a,b).c(0,4).c(1,6).c(2,6)[0]
    assert (a,b,c)==(19,1,10)
    print("Sections 6-7 leading corrections, obstruction",a,b,c)
def twisted():
    # Set the leading axis coefficient a=1 by scaling the form.
    for n in (1,2,3):
        g=t**n+s**n
        if n>=2:g+=d*t*s*(1 if n==2 else t+s)
        norm=2 if n==1 else 2+d if n==2 else 2+2*d
        k=32*g**3-12*norm**2*t**n*s**n*g
        assert k.c(1,3*n).c(2,0)==poly(32)
        assert k.c(1,2*n).c(2,n).c(7,0)==poly(48)
        if n>=2:assert k.c(1,3*n-1).c(2,1)==96*d
    w=s**3+d*t*s
    z=32*w**3-12*d**2*t*t*s*s*w
    assert z==32*s**9+96*d*t*s**7+84*d**2*t*t*s**5+20*d**3*t**3*s**3
    print("Section 4 four leading coefficients for every root type PASS")
if __name__=='__main__':
    lower()
    parabolic()
    twisted()
    print("PASS")
