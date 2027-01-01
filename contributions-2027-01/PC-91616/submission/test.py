"""Exact subset checks with the Python 3 standard library."""
from fractions import Fraction
from math import comb
from itertools import combinations
from functools import lru_cache

@lru_cache(None)
def sets(n,s):
    return [sum(1 << x for x in c) for c in combinations(range(n),s)]

def harmonic(a,r):
    x = 1
    for j in range(r):
        x *= ((a >> (2*j)) & 1) - ((a >> (2*j+1)) & 1)
    return x

def verify(n,r):
    allbits = (1<<n)-1
    f = {a:harmonic(a,r) for a in range(1<<n)}
    norm = {}
    for s in range(n+1):
        norm[s] = Fraction(sum(f[a]**2 for a in sets(n,s)),comb(n,s))
        assert norm[s] == (Fraction(2**r * comb(n-2*r,s-r),comb(n,s)) if r<=s<=n-r else 0)
        for a in sets(n,s):
            assert f[allbits^a] == (-1)**r*f[a]
            if s>r:
                assert sum(f[a^(1<<i)] for i in range(n) if (a>>i)&1)==(s-r)*f[a]
            if r<=s<n:
                assert sum(f[a|(1<<i)] for i in range(n) if not (a>>i)&1)==(n-s-r)*f[a]
    count = 0
    for s in range(r,n-r+1):
        for t in range(1,n):
            for nested in [True,False]:
                if (nested and t>s) or (not nested and t+s>n):
                    continue
                for b in sets(n,t):
                    av = [f[a] for a in sets(n,s) if (a&b)==(b if nested else 0)]
                    m = Fraction(sum(av),len(av))
                    count += 1
                    if not f[b]:
                        assert m == 0
                        continue
                    rho2 = Fraction(1)
                    for j in range(r):
                        if nested: rho2 *= Fraction((t-j)*(n-s-j),(s-j)*(n-t-j))
                        else: rho2 *= Fraction((s-j)*(t-j),(n-t-j)*(n-s-j))
                    assert m*m*norm[t]==rho2*f[b]**2*norm[s]
                    assert m*f[b]*(1 if nested else (-1)**r)>0
    return count

if __name__=='__main__':
    print("Conditional averages:",sum(verify(n,r) for n in range(2,10) for r in range(1,1+n//2)))
