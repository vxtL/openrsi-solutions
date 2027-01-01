"""Regression including independent formulas for the weight ratios and constants."""
from fractions import Fraction as Q
from math import prod, factorial
from check import certify, weights, require
from range_check import analytic, upper_exp

def failed(t,L,part):
    try:
        certify(t,L)
    except ValueError as e:
        require(part in str(e),str(e))
        return
    raise RuntimeError("unexpected pass")

def run():
    for t,L in [(6,0),(10,1),(19,3),(75,3),(76,3)]:
        S=10**32
        f=weights(t,L,S)
        d=2*t-L
        # Telescoped product of the two infinite tails and one finite product.
        ratio=Q(1)
        for x in range(t+1):
            if x:
                ratio*=Q((t-x+1)*(t-x+2),(t+x)*(t+x+1))
            z=ratio*prod(Q(u*u-(d*x)**2,u*u) for u in range(t*d+1,(t+1)*d+1))
            require(f[-x]==f[x] and f[x]**2<=S*S*z<(1+f[x])**2,"weight identity")
    print("squared weights agree with the interpolation product")
    for t,L in [(25,1),(50,2)]:
        failed(t,L,"fixed-point")
    for t,L in [(True,0),(0,0),(1001,0),(1,0),(75,-1),(75,19),(400,65),(200,8.0)]:
        failed(t,L,"grid" if type(t) is int and t==1 else "range" if 1<t<=1000 else "must be")
    print("two insufficient phase tests and eight invalid inputs rejected")
    for t,n,b in [(75,22197,[0,1]),(100,39396,[2,3]),(200,157192,[9,10]),(250,245490,[12,13])]:
        c=certify(t,t//25)
        require((c["length"],c["distance_at_least"],c["external_bound_bits"])==(n,2*t+1,b),"direct test")
        print("direct",t,n,b)
    for x,target in [(Q(825,1000),Q(365,160)),(Q(145,100),Q(68,16))]:
        require(sum(x**i/factorial(i) for i in range(7))>target,"logarithm")
    require(72*1000*41*upper_exp(Q(-16))<1,"analytic tail")
    require(Q(9637,10000)<analytic(250)<Q(963765,1000000),"transition")
    require(analytic(999)<1,"last value")
    print("logarithmic constants, transition and tail passed")

if __name__=="__main__":
    run()
