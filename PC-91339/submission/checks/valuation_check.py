"""Independent checks on the local and boundary computations. Standard Python 3.9+."""
from itertools import product
from functools import lru_cache
from fractions import Fraction
from math import prod
P=23
def inv(a):
    return pow(a, -1, P)

# F23[b,u,w,v], or F23[h,t,t',z] for the second group of tests
zero=(0,0,0,0)
class Poly(dict):
    def __init__(self,a=0):
        if isinstance(a,int): a={zero:a}
        super().__init__((k,x%P) for k,x in a.items() if x%P)
    def __add__(a,b):
        x=dict(a)
        for k,y in Poly(b).items(): x[k]=x.get(k,0)+y
        return Poly(x)
    __radd__=__add__
    def __neg__(a): return Poly({k:-v for k,v in a.items()})
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return b+(-a)
    def __mul__(a,b):
        if isinstance(b,int): return Poly({k:x*b for k,x in a.items()})
        d={}
        for i,x in a.items():
            for j,y in b.items():
                k=tuple(m+n for m,n in zip(i,j))
                d[k]=d.get(k,0)+x*y
        return Poly(d)
    __rmul__=__mul__
    def __pow__(a,n):
        r=Poly(1)
        for _ in range(n): r=r*a
        return r
    def degree(a,j): return max((k[j] for k in a),default=-1)
    def coef(a,j,i):
        return Poly({k[:j]+(0,)+k[j+1:]:x for k,x in a.items() if k[j]==i})
    def as_list(a,j):
        assert all(sum(k)==k[j] for k in a)
        return [a.coef(j,i).get(zero,0) for i in range(a.degree(j)+1)]
def var(j): return Poly({tuple(int(k==j) for k in range(4)):1})
b,u,w,v=map(var,range(4))
def res(f,g,j):
    m,n=f.degree(j),g.degree(j)
    assert m>0 and n>0
    rows=[]
    for h,degree,copies in ((f,m,n),(g,n,m)):
        for shift in range(copies):
            rows.append([h.coef(j,degree-i+shift) for i in range(m+n)])
    @lru_cache(None)
    def det(cols):
        if not cols: return Poly(1)
        return sum(((-1)**i * rows[len(rows)-len(cols)][j] * det(cols[:i]+cols[i+1:]) for i,j in enumerate(cols)
                    if rows[len(rows)-len(cols)][j]),Poly())
    return det(tuple(range(m+n)))
def coprime(a,b):
    while b:
        while len(a)>=len(b):
            r=a[-1]*inv(b[-1])
            for i in range(1,len(b)+1): a[-i]=(a[-i]-r*b[-i])%P
            while a and not a[-1]: a.pop()
        a,b=b,a
    return len(a)==1

# Direct bivariate convolution, independent of recurrences in the manuscript.
def kernel(G,n=6):
    idx=list(product(range(n+1),repeat=2))
    A={(i,j):Poly(G(i,j)) if min(i,j)>=2 else Poly(int(i==j and i<=1)) for i,j in idx}
    def mul(a,b):
        ans={ij:Poly() for ij in idx}
        for (i,j),x in a.items():
            if x:
                for (k,l),y in b.items():
                    if y and i+k<=n and j+l<=n: ans[i+k,j+l]+=x*y
        return ans
    Q=[sum((x for (i,j),x in A.items() if i+j==d),Poly()) for d in range(n+1)]
    B=mul(A,A)
    return mul(A,{ij:32*B[ij]-12*Q[ij[0]]*Q[ij[1]] for ij in idx})
def eliminate(K,indices):
    for m in indices:
        piv=K[m,m]
        assert set(piv)=={zero}
        K={(i,j):a-K[i,m]*K[m,j]*inv(piv[zero]) for (i,j),a in K.items()}
    return K
def boundary():
    X=[0,0,b,0,0,0,0]
    Y=[0,0,0,1,u,w,v]
    def get():
        return eliminate(kernel(lambda i,j:X[i]*Y[j]+Y[i]*X[j]),[0,1,2])
    for j in range(3,7):
        X[j]=-get()[3,j]*inv(168 if j==3 else 84)
    D=get()
    assert all(not D[3,j] for j in range(7))
    assert D[4,4]==15*u*u+7*b*u+15+3*b*b
    assert D[4,5]==15*(u+b)*w+15*b*u*u+(11+3*b*b)*u+17*b
    R=res(D[4,4],res(D[4,5],D[5,5],2),1).as_list(0)
    S=res(D[4,4],res(D[4,5],res(D[4,6],D[5,6],3),2),1).as_list(0)
    print("Section 8, equality R,S (ascending):",R,S)
    assert R==[8,0,8,0,14,0,12,0,4] and S==[0,0,15,0,21,0,16,0,16,0,7,0,5]
    assert (len(R),len(S))==(9,13) and coprime(R,S)
    vec={2:(0,0),3:(1,0),4:(0,1),5:(u,0)}
    D=eliminate(kernel(lambda i,j:-sum(x*y for x,y in zip(vec[i],vec[j])),5),[0,1,2])
    print("Section 8, upper range D35,D55:",D[3,5].as_list(1),D[5,5].as_list(1))
    assert D[3,5]==8*u-11 and D[5,5]==8*u*u+u


# h-adic expansion, using the original kernel with the anchor removed directly.
def series():
    h,t,s,_=map(var,range(4))
    def trunc(a):
        return Poly({k:v for k,v in a.items() if k[0]<=4 and max(k[1:])<=12})
    def coeff(f,i,j,k): return f.get((i,j,k,0),0)
    def schur(dot):
        B=dot(t,s)
        X=dot(t,t)
        Y=dot(s,s)
        K=32*(1+B)**3-12*(1+B)*(1+X)*(1+Y)
        K=trunc(K-(20-12*X)*(20-12*Y)*inv(20))
        for expr in [X,Y]:
            factor=1
            for _ in range(4): factor=1+trunc(factor*expr*inv(7))
            K=trunc(K*factor)
        return K
    # D does not need to lie in the prime field, only D squared is used.
    D2=-48*inv(35)
    def para(t,s,alpha,beta):
        x=lambda z:z**2+alpha*h*z**5
        y=lambda z:z**3+beta*h*z**6
        return h*(x(t)*s+t*x(s))+h*h*D2*y(t)*y(s)
    J=schur(lambda t,s:para(t,s,0,0))
    c45,c36=coeff(J,3,4,5),coeff(J,3,3,6)
    alpha=c45*inv(96)%P
    beta=(alpha-c36*inv(84*D2))%P
    result=coeff(schur(lambda t,s:para(t,s,alpha,beta)),4,6,6)
    print("parabola/middle J45,J36,alpha,beta,F66:",c45,c36,alpha,beta,result)
    assert (c45,c36,alpha,beta,result)==(7,1,19,1,10)
    K=schur(lambda t,s:h*t*s+h*h*t*t*s*s)
    j,d=coeff(K,3,4,2),coeff(K,4,4,4)
    r=(j*j*inv(84*5)+d)%P
    print("Section 6 j,W44,residue:",j,d,r)
    assert (j,d,r)==(22,9,13)
    D,A,C=96*inv(5),384*inv(5),32-96*inv(7)
    for B in range(1,23):
        Q=84*inv(A)*B*B
        for x in range(23):
            alpha=x*B
            norm=(Q-2*alpha*B)
            assert ((C*alpha*alpha+192*norm)*inv(C*B*B)-(x*x+2*x-9))%P==0
            val=(192-4*D-4*D*D*inv(A))*B*B+(96-96*inv(7))*norm
            assert (val*inv(B*B)-2-3*x)%P==0
            assert (x*x+2*x-9)%23 or (2+3*x)%23
    print("Section 8, lower range: both degree <=2 identities by interpolation")

def adic():
    # Verify the eight mixed coefficients in Section 3 via the raw form.
    U,Z,T,V=map(var,range(4))
    g=Z+V+U*T
    K=32*g**3-12*(2*Z+U*U)*(2*V+T*T)*g
    mixed={(i,j,k,l):c for (i,j,k,l),c in K.items() if i+j and k+l}
    keys=[(1,0),(0,1),(2,0),(3,0),(1,1),(0,2),(2,1),(1,2)]
    assert all(k[:2] in keys and k[2:] in keys for k in mixed)
    M=[[mixed.get(x+y,0) for y in keys] for x in keys]
    for j in range(8):
        i=next(i for i in range(j,8) if M[i][j])
        M[j],M[i]=M[i],M[j]
        for i in range(j+1,8):
            a=M[i][j]*inv(M[j][j])
            M[i]=[(x-a*y)%P for x,y in zip(M[i],M[j])]
    f=U*(32*U-12)**2-400
    g=(1-U)*(32*(1-U)-12)**2-400
    assert coprime(f.as_list(0),g.as_list(0))
    print("Section 3: rank eight and gcd(f(t),f(1-t))=1")
    # Scores of valuation estimates in Section 3. The grids supplement the proof.
    count=0
    for m in range(1,25):
        for D in range(1,m+1):
            for k in range(1,D):
                J=D  # worst endpoint in k < J <= D
                R=k  # can only improve
                assert min(2*m+k,3*D,m+D+3*k,Fraction(3*(D+R),2))>2*k+J
                assert min(m,2*k)+max(0,2*k-D)>=2*k
                count+=1
    print("Section 3 endpoint checks:",count)
    # In a local model, lifting the order-four coefficient functional requires
    # changes on the original seven indices as well as on their complement.
    # Work modulo pi, a^2=19 in an unramified extension. At the seven chosen indices
    # z=a*t^2 + pi*t^4, so the only residual independent of a is pi*mu(t^4).
    ts=list(range(7))
    mu=[(t-7)**2*inv(prod(t-u for u in ts if u!=t)) for t in ts]
    assert [sum(x*t**j for t,x in zip(ts,mu))%P for j in range(5)]==[0,0,0,0,1]
    assert all(sum(x*inv(t-7)**j for t,x in zip(ts,mu))%P==0 for j in (1,2))
    print("Section 6 seven-point functional:",[i%P for i in mu])

def special():
    # 1) C=1 nonzero cubic. Laurent substitution into the raw kernel.
    ui=Poly({(0,-1,0,0):1})
    X={2:1,3:u,4:17+20*u*u,5:10*ui+18*u+9*u**3,6:16*ui**2+9+6*u*u+19*u**4}
    Y={2:0,3:u,4:3+20*u*u,5:5*ui+14*u+9*u**3,6:8*ui**2+6+5*u*u+19*u**4}
    D=eliminate(kernel(lambda i,j:X[i]*X[j]+16*Y[i]*Y[j]),[0,1,2])
    assert all(not D[i,j] for i in (3,4) for j in range(i,7))
    f=u*u*D[5,5]
    g=u**3*D[5,6]
    assert f==17*u**4+12*u*u+9 and g==12*u**6+19*u**4+17*u*u+19
    assert coprime(f.as_list(1),g.as_list(1))
    # 2) C=5 nonzero cubic. Here A=b, g=u, d=w, k=v.
    X={2:1,3:0,4:3,5:0,6:-6*b-8}
    Y={2:0,3:1,4:u,5:w,6:v}
    L=eliminate(kernel(lambda i,j:5*X[i]*X[j]+b*Y[i]*Y[j]),[0,1])
    assert all(not L[2,j] for j in range(7))
    minors=lambda i,j:L[3,3]*L[i,j]-L[3,i]*L[3,j]
    assert minors(4,4)==5*b*b-3*b*u*u-8*b-2
    assert minors(4,5)==b*u*(5*b-3*w-9)
    assert minors(4,6)==5*b*b*w-6*b*b+3*b*w-3*b*u*v+7*b*u*u+4*b+11
    bi=Poly({(-1,0,0,0):1})
    ug2=(5*b*b-8*b-2)*inv(3)*bi
    wd=(5*b-9)*inv(3)
    uk=(5*b*b*wd-6*b*b+3*b*wd+7*b*ug2+4*b+11)*inv(3)*bi
    def reduce(poly):
        assert all(j>=l and (j-l)%2==0 for i,j,k,l in poly)
        return sum(x*b**i*ug2**((j-l)//2)*wd**k*uk**l for (i,j,k,l),x in poly.items())
    assert reduce(minors(5,5))==11*(b-4)*(b+4)
    assert reduce(u*minors(5,6))==13*(b-6)*(b-4)**2
    def at(f,A,d):
        return sum(x*pow(A,i,P)*pow(d,k,P) for (i,j,k,l),x in f.items() if j==l==0)%P
    assert [at(L[i,j],4,19) for i,j in [(3,3),(3,5),(4,4),(4,5),(5,5)]]==[0,0,19,0,12]
    assert [at(L[i,j],16,21) for i,j in [(4,4),(4,6)]]==[0,0]
    assert at(minors(5,5),16,21)*inv(at(L[3,3],16,21))%P==16
    for C,yy,zz in [(5,3,7),(1,5,9)]:
        X={2:1,3:0,4:yy,5:0,6:w}
        Y={2:0,3:0,4:1,5:0,6:v}
        D=eliminate(kernel(lambda i,j:C*X[i]*X[j]+zz*Y[i]*Y[j]),[0,1,3 if C==5 else 2])
        assert D[5,5]==Poly(6)
    print("Section 10: C=1,5 terminal equations verified")

def tangent():
    # Both sides have independent formal variables T,U with weights 1,3.
    T,U,t,z=map(var,range(4))
    def trunc(p):
        return Poly({(i,j,k,l):x for (i,j,k,l),x in p.items() if i+3*j<=6 and k+3*l<=6})
    def point(T,U):
        return [1,T,T*T+U,4*(U+19*T**4+19*T**6+12*T*T*U+10*U*U)]
    def dot(X,Y): return trunc(sum(x*y for x,y in zip(X,Y)))
    X,Y=point(T,U),point(t,z)
    B=dot(X,Y)
    K=trunc(B*trunc(32*B*B-12*dot(X,X)*dot(Y,Y)))
    for i in range(3):
        left=K.coef(2,i).coef(3,0)
        right=K.coef(0,i).coef(1,0)
        K-=left*right*inv(K[i,0,i,0])
    assert not K.coef(0,0).coef(1,1)
    assert K.coef(0,3).coef(1,0)==6*t**5+8*t*z+12*t**3*z
    def reduce(i,j):
        if i and j: return (i+4,0),5 if j==1 and i<=2 else 0
        return (i,j),1
    d={}
    for (i,j,k,l),c in K.items():
        ix,x=reduce(i,j)
        iy,y=reduce(k,l)
        d[ix+iy]=d.get(ix+iy,0)+x*y*c
    keys=[(4,0),(5,0),(6,0),(0,2)]
    expected=[[13,0,17,10],[0,16,0,0],[17,0,16,21],[10,0,21,16]]
    assert Poly(d)==Poly({x+y:expected[i][j] for i,x in enumerate(keys) for j,y in enumerate(keys)})
    print("Section 9 tangent: D3 and residual tensor verified")

if __name__=="__main__":
    boundary()
    series()
    adic()
    tangent()
    special()
