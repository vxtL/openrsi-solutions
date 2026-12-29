"""One-sided PC-91156 verifier. Offline, standard library, no floating point."""
import argparse
import json
import re
import sys
from fractions import Fraction
from itertools import combinations
from math import isqrt
from pathlib import Path

S = 1 << 128
ONE = (S, S)
ZERO = (0, 0)


class Inconclusive(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Inconclusive(message)


def rat(s):
    require(type(s) is str and len(s) <= 100 and
            re.fullmatch(r'-?(?:[0-9]+/[1-9][0-9]*|[0-9]+(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]{1,2})?)', s),
            'expected bounded rational string')
    return Fraction(s)


def floor(a):
    return (a*S).__floor__()


def ceil(a):
    return -floor(-a)


def point(x):
    return x, x


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def mul(a, b):
    l, h = a
    u, v = b
    t = l*u, l*v, h*u, h*v
    return min(t)//S, -(-max(t)//S)


def div(a, b):
    require(b[0] > 0, 'nonpositive divisor')
    return mul(a, (S*S//b[1], -((-S*S)//b[0])))


def magnitude(a):
    return max(-a[0], a[1])


def square(a):
    return max(a[0], -a[1], 0)**2//S, -((-magnitude(a)**2)//S)


def sqrt(a):
    require(a[0] >= 0, 'negative radicand')
    return isqrt(S*a[0]), isqrt(S*a[1])+1


def mid(a):
    return (a[0]+a[1])//2


def disjoint(a, b):
    return any(h < u or v < l for (l,h), (u,v) in zip(a[:2], b[:2]))


def parse(data):
    require(type(data) is dict and set(data) == {'sites', 'error', 'boxes'}, 'invalid keys')
    eps = rat(data['error'])
    require(eps >= 0, 'negative error')
    raw = data['sites']
    require(type(raw) is list and 2 <= len(raw) <= 1000, 'invalid site count')
    sites = []
    for row in raw:
        require(type(row) is list and len(row) == 3, 'invalid site')
        p = tuple((floor(a-eps),ceil(a+eps)) for a in map(rat,row))
        require(p[2][0] > 0, 'nonpositive mass')
        sites.append(p)
    require(all(disjoint(a,b) for a,b in combinations(sites,2)), 'sites may coincide')
    raw = data['boxes']
    require(type(raw) is list and 1 <= len(raw) <= 5000, 'invalid box count')
    boxes = []
    for row in raw:
        require(type(row) is list and len(row) == 4, 'invalid box')
        x,y,r,t = map(rat,row)
        outer = ((floor(x-r),ceil(x+r)), (floor(y-t),ceil(y+t)))
        require(all(l < h for l,h in outer) and min(r,t)>0, 'nonpositive radius')
        require(all(disjoint(outer,p) for p in sites), 'box may meet a center')
        require(all(disjoint(outer,p) for p in boxes), 'overlapping boxes')
        boxes.append(outer)
    return sites, boxes


def evaluate(q, sites, second):
    gx, gy = q
    a, b, c = ONE, ZERO, ONE
    for u,v,m in sites:
        x,y = sub(q[0],u), sub(q[1],v)
        xx,yy = square(x), square(y)
        d = add(xx,yy)
        require(d[0] > 0, 'distance too small to resolve')
        f = div(m, mul(d,sqrt(d)))
        gx,gy = sub(gx,mul(f,x)), sub(gy,mul(f,y))
        if second:
            k = div(mul(point(3*S),f), d)
            a = add(a,sub(mul(k,xx),f))
            b = add(b,mul(k,mul(x,y)))
            c = add(c,sub(mul(k,yy),f))
    return (gx,gy), (a,b,c)


def isolate(box, sites, inner):
    p = tuple(mid(v) for v in box)
    g,_ = evaluate(tuple(map(point,p)),sites,False)
    _,(a,b,c) = evaluate(box,sites,True)
    det = sub(mul(a,c),square(b))
    require(det[0]>0 or det[1]<0, 'uncertified Hessian signature')
    aa,bb,cc = map(mid,(a,b,c))
    dd = aa*cc-bb*bb
    require(dd != 0, 'singular midpoint Hessian')
    A,B,C = [point(u*S*S//dd) for u in (cc,-bb,aa)]
    require(A[0]*C[0]!=B[0]*B[0], 'singular preconditioner')
    h = ((a,b),(b,c))
    radii = [max(z-l,u-z) for z,(l,u) in zip(p,box)]
    for i,(s,t) in enumerate(((A,B),(B,C))):
        def dot(v):
            return add(mul(s,v[0]),mul(t,v[1]))
        err = magnitude(dot(g))*S
        for j in range(2):
            e = sub(ONE if i==j else ZERO,dot(h[j]))
            err += magnitude(e)*radii[j]
        l,u = inner[i]
        require(err < S*min(p[i]-l,u-p[i]), 'no strict contraction into box')
    return 'minimum' if det[0]>0 else 'saddle'


def excluded(q, sites):
    ds = [add(square(sub(q[0],u)),square(sub(q[1],v))) for u,v,_ in sites]
    # A pole in the cell is harmless if its force dominates everywhere else.
    if any(d[0]==0 for d in ds):
        for i,d in enumerate(ds):
            if d[0] or not d[1] or any(not e[0] for j,e in enumerate(ds) if j!=i):
                continue
            lhs = sites[i][2][0]*S//d[1]
            rhs = sum(map(magnitude,q))+sum(-((-sites[j][2][1]*S)//e[0])
                                             for j,e in enumerate(ds) if j!=i)
            if lhs>rhs:
                return 'pole'
        return None
    if min(d[0]*isqrt(S*d[0]) for d in ds)<S:
        return None
    g,_ = evaluate(q,sites,False)
    if any(l>0 or u<0 for l,u in g):
        return 'gradient'
    # If q contains a root, the mean-value enclosure must meet zero
    # after multiplication by every constant matrix, including adj(mid H).
    p = tuple(mid(v) for v in q)
    radii = [max(z-l,u-z) for z,(l,u) in zip(p,q)]
    _,(a,b,c) = evaluate(q,sites,True)
    gc,_ = evaluate(tuple(map(point,p)),sites,False)
    for s,t in ((point(mid(c)),point(-mid(b))), (point(-mid(b)),point(mid(a)))):
        def dot(v):
            return add(mul(s,v[0]),mul(t,v[1]))
        offset = dot(gc)
        size = magnitude(dot((a,b)))*radii[0]+magnitude(dot((b,c)))*radii[1]
        if max(offset[0],-offset[1])*S > size:
            return 'linear'
    return None


def exhaust(sites, boxes, budget):
    A = max(magnitude(x)+magnitude(y) for x,y,_ in sites)
    M = sum(m[1] for _,_,m in sites)
    R = S
    while R <= A or R*(R-A)**2 <= M*S*S:
        R *= 2
    stack = [(((-R,R),(-R,R)),0)]
    counts = dict(gradient=0,linear=0,pole=0,isolated=0,visited=0)
    while stack:
        q,depth = stack.pop()
        counts['visited'] += 1
        require(counts['visited'] <= budget, 'coverage budget exhausted')
        tag = excluded(q,sites)
        if tag:
            counts[tag] += 1
            continue
        if any(all(a<=l and h<=b for (a,b),(l,h) in zip(box,q)) for box in boxes):
            counts['isolated'] += 1
            continue
        require(depth<80, 'unresolved coverage cell')
        x,y = q
        for i in [(x[0],mid(x)),(mid(x),x[1])]:
            for j in [(y[0],mid(y)),(mid(y),y[1])]:
                stack.append(((i,j),depth+1))
    return counts


def verify(data, complete=False, budget=250000):
    sites,boxes = parse(data)
    kinds = []
    for idx,(box,raw) in enumerate(zip(boxes,data['boxes'])):
        x,y,r,t = map(rat,raw)
        inner = ((ceil(x-r),floor(x+r)),(ceil(y-t),floor(y+t)))
        try:
            kinds.append(isolate(box,sites,inner))
        except Inconclusive as exc:
            raise Inconclusive('box %d, %s' % (idx+1,exc)) from exc
    p,s,n = kinds.count('minimum'), kinds.count('saddle'), len(sites)
    lower = max(2*p+n-1, 2*s-n+1)
    ans = dict(n=n, minima=p, saddles=s, types=kinds, generic_lower_bound=lower,
               target=5*n-5, counterexample=lower>5*n-5, complete=False)
    if complete:
        ans['coverage'] = exhaust(sites,boxes,budget)
        require(p-s==1-n, 'index check failed')
        ans.update(complete=True,exact_count=p+s)
    return ans


def unique(pairs):
    require(len(dict(pairs))==len(pairs), 'duplicate JSON key')
    return dict(pairs)


def load(path):
    with Path(path).open('rb') as handle:
        raw = handle.read(2_000_001)
    require(len(raw)<=2_000_000, 'file too long')
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    parser.add_argument('--complete',action='store_true',help='require proof of no other roots')
    parser.add_argument('--budget',type=int,default=250000)
    args = parser.parse_args()
    try:
        result = verify(load(args.file),args.complete,args.budget)
    except (ArithmeticError,ValueError,OSError,RecursionError) as exc:
        print('INCONCLUSIVE',exc,file=sys.stderr)
        return 2
    print(json.dumps(result,sort_keys=True))
    return 0 if result['counterexample'] else 1


if __name__ == '__main__':
    sys.exit(main())
