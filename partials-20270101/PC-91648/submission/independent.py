"""Second calculation using extra precedence constraints on row-major bit sets."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import lcm
from check import probability, profile, require

@lru_cache(None)
def structure(width,height):
    size=width*height
    parents=[((1<<(i-1)) if i%width else 0) |
             ((1<<(i-width)) if i>=width else 0) for i in range(size)]
    stack=[0]
    transitions={}
    while stack:
        seen=stack.pop()
        if seen in transitions:
            continue
        choices=[1<<i for i in range(size)
                 if seen>>i&1==0 and (seen&parents[i])==parents[i]]
        transitions[seen]=choices
        stack.extend(seen|v for v in choices)
    return sorted(transitions.items(),reverse=True),parents

def via_order(word):
    width=1+word.count('E')
    height=len(word)+2-width
    size=width*height
    transitions,parents=structure(width,height)
    extra={}
    target=1
    u=0
    for d in word:
        v=u+(1 if d=='E' else width)
        # The other parent must finish before the target parent.
        extra[1<<u]=parents[v]^(1<<u)
        target|=1<<v
        u=v
    den=lcm(*range(1,3*min(width,height)+1))
    accum={(1<<size)-1:1}
    for ideal,options in transitions:
        if not options:
            continue
        num=total=0
        for q in options:
            rate=1 if q&target else 3
            total+=rate
            if extra.get(q,0)&~ideal==0:
                num+=rate*accum[ideal|q]
        accum[ideal]=num*(den//total)
    return Fraction(accum[0],den**size)

def run():
    for L in (2,3,4,5,6,10):
        for steps in product('EN',repeat=L):
            word=''.join(steps)
            require(via_order(word)==probability(word))
        print('order comparison passed',L,2**L,flush=True)
    # The lost incidences for arbitrary binary turn labels are bounded
    # separately by the losses for all-one and alternating labels.
    for length in range(2,301):
        for span,loss in [(1,72),(2,56)]:
            avail=max(0,length-span)
            windows=max(0,length-9)
            require((10-span)*(avail-windows)<=loss)
    print('boundary check passed through length 300')
if __name__=='__main__':run()
