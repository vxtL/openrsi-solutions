"""Exact finite comparison checks. Python 3 standard library."""
from fractions import Fraction as Q
from math import comb, log

# K7 on Z/7 with pairs +/- 1,2,3. Fiber Z/5 times the two-bit group.
# Each fiber transition averages over three increments in Z/5 and a line.
# The Z/5 support excludes +/-1 or +/-2. Its nonconstant Fourier modulus
# is at most (1+sqrt(5))/6 < 1/sqrt(3). Verify via squared row forms below.
W,E=5,4
m=W*E
def neighbors(x,u,a):
    for d in range(1,7):
        i=min(d,7-d)
        omit=1+i%2
        for j in range(W):
            if j in (omit,W-omit): continue
            for e in [0,i]:
                yield ((x+d)%7,(u+j)%W,a^e)

# For each parity character, the averaged M M^t has a 5 by 5 circulant
# block. Its row autocorrelation is alpha + 2 b cos(theta)+2 c cos(2 theta).
# Check the two possible nonconstant modes using rational bounds on sqrt(5).
def symbol(h):
    row=[Q(0)]*W
    for i in [1,2,3]:
        if bin(i & h).count("1")%2: continue
        A=[j for j in range(W) if j not in (1+i%2,W-1-i%2)]
        for a in A:
            for b in A: row[(a-b)%W]+=Q(1,27)
    return row
for h in range(4):
    v=symbol(h)
    assert v[1]==v[4] and v[2]==v[3]
    assert sum(v)==(1 if h==0 else Q(1,3))
    for lo in [Q(2),Q(9,4)]:
        c1,c2=(lo-1)/4,(-lo-1)/4
        assert v[0]+2*v[1]*c1+2*v[2]*c2<=Q(1,3)
        assert v[0]+2*v[2]*c1+2*v[1]*c2<=Q(1,3)
for i in [1,2,3]:
    assert sum(bin(i&h).count("1")%2==0 for h in [1,2,3])==1

vertices=[(x,u,a)for x in range(7)for u in range(W)for a in range(E)]
adj={z:list(neighbors(*z))for z in vertices}
degree=36
assert all(len(set(v))==len(v)==degree and all(z in adj[y]for y in v) for z,v in adj.items())
def tv(arr,den):
    N=len(arr)
    return Q(sum(abs(N*q-den)for q in arr),2*N*den)
v={z:int(z==(0,0,0))for z in vertices}
den=1
checks=0
for t in range(51):
    base=[sum(v[x,u,a]for u in range(W)for a in range(E))for x in range(7)]
    assert sum(base)==den
    diff=tv(list(v.values()),den)-tv(base,den)
    assert diff>=0
    cumulative=0
    for b in range(t+1):
        residual=max(0,diff-Q(cumulative,2**t))
        assert 4*residual**2<=Q(m-1,3**b)
        checks+=1
        cumulative+=comb(t,b)
    v={z:degree*v[z]+sum(v[y]for y in adj[z]) for z in vertices}
    den*=2*degree
assert Q(14,30)**2<Q(1,3)
assert 5**2<3**3
assert Q(2*6*(6**2+4*6-4),4**3)==Q(21,2)
assert (720/358)*2/log(359)<3/log(5)
print(checks,"finite quotient comparisons and 4 parity blocks verified")
