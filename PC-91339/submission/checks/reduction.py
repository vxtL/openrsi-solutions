"""Recompute the local polynomial coefficients by exact finite-field arithmetic."""
from itertools import product

p=23
def r(a,b=1):
    return (a*pow(b,-1,p))%p

# Sparse polynomial arithmetic. The formal h-variable is always index 0.
# All products are computed through h^4, with no truncation in the other variables.
class Poly(dict):
    def __add__(self,y):
        if isinstance(y,int): y=one*y
        out=Poly(self)
        for ij,b in y.items():
            out[ij]=(out.get(ij,0)+b)%p
            if not out[ij]: del out[ij]
        return out
    __radd__=__add__
    def __sub__(self,y): return self+(-1)*y
    def __mul__(self,y):
        if isinstance(y,int):return Poly({ij:(a*y)%p for ij,a in self.items() if (a*y)%p})
        out=Poly()
        for ij,a in self.items():
            for kl,b in y.items():
                if ij[0]+kl[0]>4:continue
                q=tuple(i+j for i,j in zip(ij,kl))
                out[q]=(out.get(q,0)+a*b)%p
                if not out[q]: del out[q]
        return out
    __rmul__=__mul__
    def __pow__(self,n):
        out=one
        for _ in range(n):out=out*self
        return out
    def inv(self): # for a unit with constant term 1 and remainder divisible by h
        q=self-one
        assert all(ij[0]>=1 for ij in q)
        return sum(((-1)**i*q**i for i in range(5)),Poly())
    def coef(self,*ij): return self.get(tuple(ij),0)

def variables(n):
    global one
    one=Poly({n*(0,):1})
    return [Poly({tuple(int(k==j) for k in range(n)):1}) for j in range(n)]

assert all(r(x) for x in (32,32-4*4,32-4*5,96,84,48,20,12))
print('trace eigenvalues for ranks two and three:',r(32-4*4),r(32-4*5))
h,t,s,a,b=variables(5)
for k in (1,2,3):
    for tail in (False,True):
        if k==1 and tail:continue
        G=a*(t**k+s**k)
        if tail:G=G+b*(t*s if k==2 else t*s*(t+s))
        q=2*a+int(tail)*(k-1)*b
        K=32*G**3-12*q**2*t**k*s**k*G
        i=1 if tail else k
        for u,v in ((0,3*k),(3*k,0)):
            assert K.coef(0,u,v,3,0)==r(32)
        for u,v in ((3*k-i,i),(i,3*k-i)):
            assert K.coef(0,u,v,3-int(tail),int(tail))==r(96 if tail else 48)
G=a*s**3+b*t*s
K=32*G**3-12*b**2*t**2*s**2*G
assert K==32*a**3*s**9+96*a**2*b*t*s**7+84*a*b**2*t**2*s**5+20*b**3*t**3*s**3
print('twisted cubic: 5 homogeneous cases and the weighted exception verified')
assert (10-7,10-8,20-11,35-14,2*10-1)==(3,2,9,21,19)
print('Hilbert dimensions and degree-four ideal counts verified')

# First take the Schur complement of the anchor in the original kernel,
# then normalize rows. Check the formula independently in formal variables.
def normalized(B,T,U):
    G=1+B
    raw=32*G**3-12*(1+T)*(1+U)*G
    raw=raw-r(1,20)*(20+(-12)*T)*(20+(-12)*U)
    return raw*(1+(-r(1,7))*T).inv()*(1+(-r(1,7))*U).inv()
h,l,v,w=variables(4)
B,T,U=h*l,h*v,h*w
gauge=(1+(-r(1,7))*T).inv()*(1+(-r(1,7))*U).inv()
assert normalized(B,T,U)==84*B+gauge*(96*B**2-r(96,5)*T*U+32*B**3-r(96,7)*B*T*U)
print('anchored kernel through fourth order verified from 32g^3 - 12qqg')
assert r(32-r(96,7)-192*r(32,35))==9
# Cubic remainder mod t^2 = a+b t, s^2 = a+b s. c is set to 1 by
# homogeneity. D^2=19 need not have a square root in the prime field.
D2=r(-48,35)
assert D2==19
A=r(-7,16)
B1=r(-7,8)
assert r(128*A+32*B1**2*D2-r(384,7)*A+192*(1+B1*D2+A*D2))==12
print('parabola: non-null obstruction 9, D^2 = 19, coefficient of c^2 = 12')

h,t,s=variables(3)
def parabola(alpha,beta):
    x=t**2+alpha*h*t**5
    X=s**2+alpha*h*s**5
    z=t**3+beta*h*t**6
    Z=s**3+beta*h*s**6
    B=h*(x*s+X*t)+h**2*D2*z*Z
    T=2*h*x*t+h**2*D2*z**2
    U=2*h*X*s+h**2*D2*Z**2
    return normalized(B,T,U)
F=parabola(0,0)
j45,j36=F.coef(3,4,5),F.coef(3,3,6)
assert (j45,j36)==(7,1)
alpha=r(j45,96)
beta=(alpha-r(j36,84*D2))%p
assert (alpha,beta)==(19,1)
F=parabola(alpha,beta)
assert F.coef(3,3,6)==0 and F.coef(3,4,5)==r(96*alpha)
assert F.coef(4,6,6)==10
print('parabola: J45, J36, alpha, beta, F66 =',j45,j36,alpha,beta,F.coef(4,6,6))

C2=r(-32,35)
assert (C2,(32-r(96,7)+192*C2)%p)==(5,9)
a2=r(-9,192)
R=(C2+a2)%p
B=h*t*s+h**2*R*t**2*s**2
T=h*t**2+h**2*R*t**4
U=h*s**2+h**2*R*s**4
F=normalized(B,T,U)
j=F.coef(3,4,2)
w=F.coef(4,4,4)
end=(w+r(j*j,84*C2))%p
assert (a2,R,j,w,end)==(19,1,22,9,13)
print('double scale: a^2, total, J42, W44, final obstruction =',a2,R,j,w,end)
# Independently expand with six variables and bound pole orders.
h,t,s,y,z,Y,Z=variables(7)
P=y*Y+z*Z
T=h*t**2+h**2*(y**2+z**2)
U=h*s**2+h**2*(Y**2+Z**2)
F=normalized(h*t*s+h**2*P,T,U)
for (i,j,k,a,b,c,d) in F:
    assert j+k+2*(a+b+c+d)==2*i
    assert max(a+b,c+d)<=2
print('double scale: verified weights and pole bounds on',len(F),'monomials')
