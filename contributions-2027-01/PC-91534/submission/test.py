"""Exact elementary consistency tests for PC-91534."""
from fractions import Fraction as Q
from itertools import product
from math import comb

# For n odd take the logical X,Z to products of all X,Z.
# For n even take all but the last site. The overlap is odd.
# A reversible binary map with first column u and inverse first row v
# is built from u followed by a basis of v-perp. Such a map is Clifford.
for n in (24,25,28,49,64):
    u = (1 << (n if n%2 else n-1))-1
    v = u
    dot = lambda a,b: bin(a&b).count("1") % 2
    cols = [u]+[(1<<i)|dot(1<<i,v) for i in range(1,n)]
    assert [dot(v,x) for x in cols] == [1]+[0]*(n-1)
    assert all((cols[i]>>1)==1<<(i-1) for i in range(1,n))
    assert all(bin(w).count("1")*4>=n for w in (u,v,u|v))
print("Logical Pauli weight verified for explicit one-register decoders.")

for k in range(2,17):
    n=8*max(k,3)*3
    r=3
    count=sum(comb(n,j)*3**j for j in range(n//4+1))
    assert (4**r-1)*count < 4**n-1
    assert 2**(max(3,k)*r)*Q(2,3)**(n//4)<1
print("Counting and moment exponents checked for k=2,...,16.")

# The Bell state Phi+ has XX=ZZ=1, YY=-1 and all off-axis
# two-body correlations zero. Signed axes reproduce Haar covariance.
axes = list(product(range(3),(-1,1)))
for i,j in product(range(3),repeat=2):
    assert Q(sum(s*s*(i==a)*(j==a) for a,s in axes),6)==Q(int(i==j),3)
def bell(a,b):
    return a[1]*b[1]*(1,-1,1)[a[0]]*(a[0]==b[0])
assert Q(sum(bell(a,b)**2 for a,b in product(axes, repeat=2)),36)==Q(3,9)
print("Bloch covariance and entangled input second moment verified.")
