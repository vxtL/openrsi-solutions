"""Rational checks covering the transition to the analytic large-t estimate."""
from math import factorial as fac,prod
from fractions import Fraction as Q
from functools import lru_cache
from check import certify,grid,require

def ceildiv(a,b):return -(-a//b)

@lru_cache(maxsize=4096)
def upper_exp(x):
    # exp(x) <= (1-x/2^20)^(-2^20), round every operation upward.
    scale=1<<500
    d=x.denominator<<20
    require(d>x.numerator,"exponential range")
    v=ceildiv(scale*d,d-x.numerator)
    for _ in range(20):v=ceildiv(v*v,scale)
    return Q(v,scale)

def analytic(t):
    L=t//25
    require(250<=t<1000 and 4*L+4<=Q(176,1000)*t,"analytic range")
    def norm(a):
        return (Q(a*t,800))**L/(fac(L//2)*fac(L-L//2))
    beta=2*t*(norm(38)*upper_exp(-Q(173*t,1000))+2*norm(68)*upper_exp(-Q(t,4)))
    T=Q(1)
    def inv(x):
        return upper_exp(Q(2*x*x*t,t*t-x*x))
    for p in (0,1):
        for imag in (False,True):
            G=grid(p,L,imag)
            H=grid(p,L,not imag)
            require(all(abs(x)<=4*L+4 for x in G+H),"node range")
            # H contains points halfway between the nodes of G or just outside.
            factors=[abs(prod(x-z for z in G)) for x in H]
            vals=[inv(x) for x in H]
            for r,y in enumerate(G):
                den=8**L*fac(r)*fac(L-r)
                value=sum((j//abs(x-y))*v for j,x,v in zip(factors,H,vals))/den
                T=max(T,value,inv(y))
    return 4*beta*T

if __name__=='__main__':
    worst=max((analytic(t),t) for t in range(250,1000))
    print("250..999, largest 4 beta T at",worst[1],"at most",ceildiv(worst[0].numerator*10**6,worst[0].denominator),"/ 1000000",flush=True)
    require(worst[0]<1,"analytic check failed")
    for t in range(75,250):
        v=certify(t,t//25)
        if t%25==0:print(t,"through",t+24,"starting exponent bounds",v["external_bound_bits"],flush=True)
    print("75..249 both parities passed at every size")
