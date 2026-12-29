"""Integer-only verifier of Bernstein bounds for a half-filled periodic exclusion chain."""
from itertools import combinations
from fractions import Fraction as F


def need(ok, why):
    if not ok:
        raise ValueError(why)


class Chain:
    def __init__(self, n):
        self.n = n
        size = 2*n
        self.states = [sum(1 << i for i in t) for t in combinations(range(size), n)]
        self.N = len(self.states)
        index = {x:i for i,x in enumerate(self.states)}
        self.jump = []
        for x in self.states:
            moves = []
            for i in range(size):
                a,b = 1<<i, 1<<((i+1)%size)
                if x & a and not x & b:
                    moves.append((i,index[x^a^b]))
            self.jump.append(moves)
        self.activity = [len(moves) for moves in self.jump]
        self.edges = [[j for _,j in moves] for moves in self.jump]
        need(sum(self.activity)*(size-1)==self.N*n*n,"uniform current")

    def split(self, d):
        slow = [[j for i,j in row if i==0 or i==d] for row in self.jump]
        fast = [[j for i,j in row if i!=0 and i!=d] for row in self.jump]
        return fast,slow


def check_vector(v, count):
    need(len(v)==count and all(type(k) is int for k in v),"integer vector required")


def apply(rows, v):
    return [sum(v[j]-v[i] for j in row) for i,row in enumerate(rows)]


def low(chain,d):
    # Exact coboundary regularizing the jammed states at zero rate.
    fast,slow = chain.split(d)
    # Python 3.9 does not yet expose int.bit_count.
    popcount = getattr(int, "bit_count", lambda x: bin(x).count("1"))
    k = [popcount((x>>1)&((1<<d)-1)) for x in chain.states]
    p = [i*(d-i) for i in k]
    need(not any(apply(fast,p)),"fast invariance")
    f = [(d+1)*len(row)+delta for row,delta in zip(slow,apply(slow,p))]
    need(all(f[i]==2*d for i,row in enumerate(fast) if not row),"jammed limit")
    return f,d+1,F(0)


def defect(chain, v, target):
    # Bound oscillation of the Poisson solution error, in scaled units.
    check_vector(v,chain.N)
    rhs = [a-b for a,b in zip(target,apply(chain.edges,v))]
    shift = sum(rhs)
    return F(chain.n**2 * sum(abs(chain.N*a-shift) for a in rhs),chain.N)


def high(chain,d,u,v,scale):
    need(type(scale) is int and scale>0,"positive integer scale required")
    _,slow = chain.split(d)
    eu = defect(chain,u,[scale*x for x in chain.activity])
    ru = apply(slow,u)
    ev = defect(chain,v,ru) + 4*chain.n**2*chain.N*eu
    return apply(slow,v),scale,2*ev/scale


def enclose(chain,d,observable,lo,hi,ctrl,scale):
    """Enclose stationary expectation coefficient by coefficient over [lo,hi]."""
    f,den,err = observable
    need(type(scale) is int and scale>0 and 0<=lo<hi<=1,"bad domain")
    fast,slow = chain.split(d)
    deg = len(ctrl)
    need(deg>=1,"missing Bernstein coefficients")
    # The common denominator of the endpoints need only be a multiple of both.
    unit = lo.denominator*hi.denominator
    a,b = int(lo*unit),int(hi*unit)
    divisor = deg*unit*scale*den
    fixed = [x*(deg*unit*scale) for x in f]
    last = [0]*chain.N
    bounds = []
    for i,v in enumerate(ctrl):
        check_vector(v,chain.N)
        fast_part,slow_part = apply(fast,v),apply(slow,v)
        values = [base+back+(deg-i)*den*(unit*x+a*y)
                  for base,back,x,y in zip(fixed,last,fast_part,slow_part)]
        bounds.append((F(min(values),divisor)-err,F(max(values),divisor)+err))
        last = [(i+1)*den*(unit*x+b*y) for x,y in zip(fast_part,slow_part)]
    values = [x+y for x,y in zip(fixed,last)]
    bounds.append((F(min(values),divisor)-err,F(max(values),divisor)+err))
    return bounds


def margins(curves):
    need(len(curves)>=2 and len(set(map(len,curves)))==1,"incompatible bounds")
    mirrored = curves+[curves[-2]]
    return [min(2*y[0]-x[1]-z[1] for x,y,z in zip(*mirrored[j-1:j+2]))
            for j in range(1,len(curves))]
