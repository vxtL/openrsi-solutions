"""Exact finite tests of the interlaced phase-grid construction. Python >= 3.9."""
from fractions import Fraction as Q
from math import prod, factorial, comb, isqrt
import sys,json

def require(condition, reason):
    if not condition:raise ValueError(reason)

def weights(t,L,S):
    # Floor S*A_i/A_t by taking a single integer square root.
    d=2*t-L
    b=[comb(2*t+1,i) for i in range(2*t+2)]
    c=[comb(d*(i+1),d) for i in range(2*t+1)]
    a=[b[i]*b[i+1]*c[i]*c[2*t-i] for i in range(t+1)]
    require(0<min(a) and max(a)==a[t],"weights")
    return {x:isqrt(S*S*a[t-abs(x)]//a[t]) for x in range(-t,t+1)}

def grid(p,L,imaginary):
    base=p+4*int(imaginary)
    start=(4-base-4*L)//8
    return [base+8*(start+j) for j in range(L+1)]

def certify(t,L):
    require(type(t) is int and 1<=t<=1000, "t must be in 1..1000")
    require(type(L) is int and 0<=L<t and 4*L<=t and L<=64, "L outside range")
    S=10**200
    w=weights(t,L,S)
    u=isqrt(2*S*S)
    cosine=[2*S,u,0,-u,-2*S,-u,0,u]
    report=[]
    for p in (0,1):
        X=range(-t+((-t-p)%2),t+1,2)
        real=grid(p,L,False)
        imag=grid(p,L,True)
        require(set(real+imag)<=set(X) and len(set(real+imag))==2*(L+1),"bad grid")
        require(min(w[x] for x in real+imag)>0,"rounding limit")
        beta=Q(0)
        T=max(Q(S,w[x]) for x in real+imag)
        for G,H,phase in ((real,imag,2),(imag,real,0)):
            # Real-grid variables cancel imaginary moments and conversely.
            data=[]
            for x in X:
                prod_all=prod(x-y for y in G)
                component=cosine[(3*((x-p)//2)-phase)%8]
                data.append((x,prod_all,w[x]*component))
            for r,y in enumerate(G):
                den=8**L*factorial(r)*factorial(L-r)
                signed=err=0
                cross=Q(0)
                for x,z,value in data:
                    if x==y:num=(-1)**(L-r)*den
                    else:num=z//(x-y)
                    signed+=num*value
                    err+=abs(num)
                    if x in H:cross+=Q(abs(num)*S,w[x])
                beta=max(beta,Q(abs(signed)+4*S*err,2*S*S*den))
                T=max(T,cross/den)
        factor=4*beta*T
        require(factor<1,"no fixed-point certificate for parity %d"%p)
        b=factor.denominator.bit_length()-factor.numerator.bit_length()
        report.append(b if (factor.numerator<<b)<=factor.denominator else b-1)
    return dict(t=t,L=L,length=(2*t-L)*(2*t+1),distance_at_least=2*t+1,
                strict_test_passed=True,external_bound_bits=report)

if __name__=="__main__":
    try:
        require(len(sys.argv)==3,"usage: python3 -B check.py t L")
        print(json.dumps(certify(*map(int,sys.argv[1:])),sort_keys=True))
    except (ValueError, ArithmeticError) as exc:
        print("Uncertified:",str(exc),file=sys.stderr)
        sys.exit(1)
