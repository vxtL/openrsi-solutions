"""Rigorous interval checks for PC-91314 using python-flint. See ORDERS.md."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import reduce
import json
from pathlib import Path
import re

from flint import arb as R, arb_poly as Poly, arb_mat as Mat, ctx

ORDERS = (*range(128, 225), 256, 320)


def require(condition, why):
    if not condition:
        raise ArithmeticError(why)


def vmax(items):
    return reduce(R.max, items, R(0)).upper()


def centers(n, row):
    require(n in ORDERS and len(row) == n+1, 'order or dimension')
    require(all(isinstance(z, str) and re.fullmatch(r'0\.[0-9]{1,1100}', z)
                for z in row), 'decimal coordinates')
    ctx.prec = 18*n+400
    radius = R(10)**(-248 if n<=129 else -round(2.55*n))
    mid = [R(z).mid() for z in row]
    return mid, radius


def taylor(n, t):
    # Even coefficients and their t derivatives. The odd coefficients
    # are represented after removing sqrt(t*(1-t)).
    v, d, o, h = R(1), R(0), R(3), R(0)
    values, slopes = [v], [d]
    for m in range(2, 2*n+1, 2):
        a = ((2*m+1)*(1-t)*o - (m+1)*v) / m
        b = ((2*m+1)*((1-t)*h-o) - (m+1)*d) / m
        v, d = t*a, a+t*b
        values.append(v)
        slopes.append(d)
        o, h = (((2*m+3)*v-(m+2)*t*o)/(m+1),
                ((2*m+3)*d-(m+2)*(o+t*h))/(m+1))
    return values, slopes


def polynomial(j):
    # b_j(t) by its power series at t=0.
    terms = [R(0)]*j + [R((2*j+1)*(j+1))]
    for k in range(j):
        terms.append(-terms[-1]*(j-k)*(2*j+3+2*k)/(2*(k+1)*(k+2)))
    return Poly(terms)


def certify(item):
    n, data = item
    mid, radius = centers(n, data)
    k = (n+1)//2
    fixed = [] if n%2 else [R(1)]
    delta = R(0, radius)
    free = [t+delta for t in mid[:k]]
    weights = [v+delta for v in mid[k:]]
    require(free[0]>0 and free[-1]<1 and all(t<u for t,u in zip(free,free[1:])), 'positions')
    require(all(v>0 for v in weights), 'masses')
    values, slopes = zip(*(taylor(n,t) for t in mid[:k]+fixed))
    residual = Mat(values).transpose()*Mat([[v] for v in mid[k:]])
    residual[0,0] -= 1
    # Both b'_j and b''_j are bounded by this constant throughout [0,1].
    margin = R(0, radius*16*(2*n+1)**7*(n+1))
    pos = [[(s+margin)*v for s in col] for col,v in zip(slopes[:k],weights)]
    mass = [[b+margin for b in col] for col in values]
    J = Mat(pos+mass).transpose()
    C = J.mid().inv().mid()
    prod = (C*J).tolist()
    rho = vmax(sum(abs(v-int(i==j)) for j,v in enumerate(row)) for i,row in enumerate(prod))
    err = vmax(abs(v) for v in (C*residual).entries())
    require(rho < R(1)/4 and err < radius/2, f'contraction at {n}')
    # Negative of the first row of the inverse at the exact root.
    w = rho/(1-rho)
    v = [-col[0]+R(0,w*vmax(map(abs,col))) for col in zip(*C.tolist())]
    require(v[0].contains(0) and all(x>0 for x in v[1:]), f'multipliers at {n}')
    contact = sum((v[j]*polynomial(j) for j in range(1,n+1)),Poly([]))
    require(contact.degree()==2*n and contact[0].is_zero(), 'degree')
    factor = Poly([0,1])
    for t in free+free[1:]+fixed:
        factor *= Poly([1,-1/t])
    coeff = (contact//factor).coeffs()
    require(len(coeff)==n and all(c>0 for c in coeff), f'quotient at {n}')
    gap = reduce(R.min, (1-x*z/y**2 for x,y,z in zip(coeff,coeff[1:],coeff[2:])))
    require(gap>0, f'log concavity at {n}')
    length = (1/free[0]-1).sqrt()
    return f'{n} {length.str(24)} {rho.str(6)} {(err/radius).str(6)} {gap.lower().str(9)}'


def triples(orders, table):
    num = 0
    for n in orders:
        mid, radius = centers(n, table[str(n)])
        x = [(1/(t+R(0,radius))-1).sqrt() for t in mid[:(n+1)//2]]
        physical = x+([] if n%2 else [R(0)])+[-t for t in reversed(x)]
        if n-1 in orders:
            require(all(a>b>c for a,b,c in zip(physical,previous,physical[1:])), 'interlacing')
            num += n
        previous = physical
    return num


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('orders',type=int,nargs='*')
    args = parser.parse_args()
    orders = sorted(set(args.orders or ORDERS))
    table = json.loads(Path(__file__).with_name('centers.json').read_text())
    require(set(map(str, ORDERS))==set(table), 'wrong input order list')
    print('n half_length rho error_over_radius min_relative_gap_lower_bound', flush=True)
    jobs = [(n,table[str(n)]) for n in orders]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for line in pool.map(certify,jobs):
            print(line, flush=True)
    print(f'{len(orders)} orders, {sum(orders)} positive quotient coefficients, '
          f'{sum(orders)-2*len(orders)} strict log concavity tests, '
          f'{triples(orders,table)} strict interlacing triples')

