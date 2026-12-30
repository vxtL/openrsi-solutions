"""Test the two row-selection repairs using exact local data, not designs."""
from fractions import Fraction as Q
from math import prod

P=23
def scalar(a):
    return a.numerator*pow(a.denominator,-1,P)%P
def dot(row,col):
    return sum(a*b for a,b in zip(row,col))
def sub(a,b,m):
    return [x-m*y for x,y in zip(a,b)]
def values(j):
    return [Q(i**j) for i in range(8)]

# t=0,...,6 plus the pole t=7. Repeating the pole makes 23 indices if desired.
# z = a*t^2 + delta_7 + h*t^4, a^2 = 19 in the residue field. Since t^2
# already has to vanish, use z-a*t^2. h is left symbolic in the proof.
mu=[Q((t-7)**2,prod(t-u for u in range(7) if u!=t)) for t in range(7)]+[Q(0)]
assert [dot(mu,values(i)) for i in range(5)]==[0,0,0,0,1]
for j in (1,2):
    assert not dot(mu,[Q(1,(t-7)**j) for t in range(7)])
# Outside the seven rows, t=7 forces any total correction to vanish.
# Instead, d=e7 minus extrapolation on 1,2,3, exact for t,t^2,t^3.
d=[Q(0)]*8
d[7]=Q(1)
for i in (1,2,3):
    d[i]=-Q(7,i)*prod(Q(7-j,i-j) for j in (1,2,3) if j!=i)
assert all(dot(d,values(i))==0 for i in (1,2,3))
w=dot(d,values(4))
assert w==840
# mu(z)=h, d(z)=1+840h. Check the cancellation as polynomial coefficients.
assert dot(mu,values(4))==d[7]==1 and mu[7]==0
assert all(a.denominator%P for a in mu+d)
print("double: correction -h/(1+840h) on (1,2,3,7), t,t^2,z,t^3 annihilated")

# Exact model for the scaled X-row. t=0..7, s=23, X=s^2*t^2,
# Y=X-s^3*t^3, Z=s^3*(t^4+t^2). We only test the pre-rank hypotheses.
def coefficient(i):
    out=[]
    for j in range(8):
        f=[Q(1)]
        for k in range(8):
            if k==j:continue
            f=[(a-k*b)/(j-k) for a,b in zip([Q(0)]+f,f+[Q(0)])]
        out.append(f[i])
    assert [dot(out,values(n)) for n in range(8)]==[int(n==i) for n in range(8)]
    return out
def scaled(i,j):
    return [a/P**j for a in coefficient(i)]
r1,r2,r3,zeta=scaled(1,1),scaled(2,2),scaled(3,3),scaled(4,3)
T,X,Y,Z=([P*t for t in values(1)],[P**2*t for t in values(2)],
         [P**2*t*t-P**3*t**3 for t in values(1)],[P**3*(t**4+t*t) for t in values(1)])
fixed=[sub(r,zeta,dot(r,Z)) for r in (r1,r2)]
bad=sub(fixed[1],r3,-1)
def reads(row):
    return [dot(row,c) for c in (values(0),T,X,Z)]
assert reads(fixed[0])==[0,1,0,0] and reads(zeta)==[0,0,0,1]
assert reads(bad)==reads(fixed[1])==[0,0,1,0]
assert [scalar(dot(r,Y)) for r in [bad,*fixed]]==[0,0,1]
print("lower: two X-duals with identical 1,T,X,Z readings, Y readings 0 and 1")

# Exact support of the fourth-order kernel. Use the raw variables B,T,T'
# before division, then replace them by h*b+h^2*P, h*x+h^2*N, h*x'+h^2*N'.
# b=tt', x=t^2, x'=t'^2. Track P,N,N' as *blocks*.
from collections import defaultdict
from itertools import product
from math import comb

raw=defaultdict(Q)
for i in range(4):
    raw[i,0,0]+=32*comb(3,i)
for i,j,k in product(range(2),repeat=3):
    raw[i,j,k]-=12
    if i==0:
        raw[i,j,k]-=Q((20,-12)[j]*(20,-12)[k],20)
coef=defaultdict(Q)
for (i,j,k),c in raw.items():
    for l,m in product(range(5),repeat=2):
        # Geometric factors from the two denominators
        r=i+j+k+l+m
        if r>4 or not c:
            continue
        for a,b,e in product(range(i+1),range(j+l+1),range(k+m+1)):
            if r+a+b+e!=4:
                continue
            left=i-a+2*(j+l-b)
            right=i-a+2*(k+m-e)
            coef[left,right,a,b,e]+=c*comb(i,a)*comb(j+l,b)*comb(k+m,e)/7**(l+m)
coef={t:c for t,c in coef.items() if c}
assert {t:c for t,c in coef.items() if sum(t[2:])>=2}=={
    (0,0,2,0,0):Q(96), (0,0,0,1,1):Q(-96,5)}
for i,j,a,b,e in coef:
    assert max(a+2*b,a+2*e)<=2
    assert i+j+4*(a+b+e)==8
# On the top terms of weight four per side, c^2+a^2=1 in the residue field.
answer=sum(c for (i,j,a,b,e),c in coef.items() if i+2*a+4*b==4)
assert scalar(answer)==9
print("double: W support",len(coef),"terms, max 2 transverse factors per side, W44=9")


# Section 6. Test why the original error and the series tail need separate bounds.
# On a diagonal with B=T=z the anchored kernel has numerator
# 20*(1+z)^3 - (20-12*z)^2/20, up to the original diagonal error.
num=[Q(0),Q(84),60-Q(144,20),Q(20),Q(0),Q(0)]
series=[]
for i,x in enumerate(num):
    if i>=1:
        x+=Q(2,7)*series[i-1]
    if i>=2:
        x-=Q(1,49)*series[i-2]
    series.append(x)
assert series[5]==Q(3456,1715) and scalar(series[5])==4
# In a field with pi^12=23 take z=pi=h*b. The first omitted term
# has valuation 5 before any row scaling. Lower each row valuation by loss.
for vh,loss,valid in [(2,0,False),(1,1,False),(1,0,True)]:
    assert 12-2*loss>4*vh
    assert (5-2*loss>4*vh)==valid
print("Section 6 tail: fifth coefficient 3456/1715 = 4 mod 23, two failed bounds and one control PASS")
