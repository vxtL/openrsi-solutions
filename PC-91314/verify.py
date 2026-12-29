"""Fast dual certificates for PC-91314. See PROOF.md for the argument and credits."""
from functools import reduce
from pathlib import Path
import json
import re
import sys

from flint import arb as R, arb_poly as P, arb_mat as M, ctx


def upper(xs):
    return reduce(R.max, xs, R(0)).upper()


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def basis(j):
    # t^j (2j+1)(j+1) 2F1(-j, j+3/2 ; 2 ; t)
    row = [R(0)] * j + [R((2*j + 1)*(j + 1))]
    for k in range(j):
        row.append(-row[-1] * ((j-k)*(2*j+3+2*k)) / (2*(k+1)*(k+2)))
    return P(row)


def data(n, trial):
    need(type(trial) is list and len(trial) == n + 1, 'wrong number of entries')
    need(all(type(z) is str and re.fullmatch(r'0\.[0-9]{1,1200}|1(?:\.0+)?', z)
             and len(z) <= 1202 for z in trial), 'invalid coordinate')
    return [R(z).mid() for z in trial]


def certify(n, trial):
    need(type(n) is int and 1 <= n <= 256, "unsupported order")
    digits = 248
    ctx.prec = 4*digits + 12*n + 256
    c = data(n, trial)
    rad = R(10)**(-digits)
    box = [z + R(0, rad) for z in c]
    k = (n+1)//2
    fixed = [R(1)] if n % 2 == 0 else []
    t = box[:k] + fixed
    w = box[k:]
    need(t[0] > 0 and t[k-1] < 1 and all(a < b for a,b in zip(t,t[1:])), 'nodes')
    need(all(v > 0 for v in w), 'weights')
    b = [basis(j) for j in range(n+1)]
    x = c[:k] + fixed
    f = M([[sum(g(z)*u for z,u in zip(x,c[k:])) - int(j==0)]
           for j,g in enumerate(b)])
    rows = []
    for g in b:
        d = g.derivative()
        dd = d.derivative()
        delta = R(0, rad)
        slopes = [d(z0) + delta * dd(z) for z0,z in zip(x[:k],t)]
        values = [g(z0) + delta*s for z0,s in zip(x,slopes)]
        rows.append([s*v for s,v in zip(slopes,w)] + values + ([g(R(1))] if fixed else []))
    J = M(rows)
    C = J.mid().inv().mid()
    D = (C*J).tolist()
    rho = upper(sum(abs(v-int(i==j)) for j,v in enumerate(row)) for i,row in enumerate(D))
    residual = upper(abs(u) for u in (C*f).entries())
    need(rho < R(1)/4, 'contraction')
    need(residual < rad/2, 'root not certified')
    # First row of the exact inverse suffices for all dual coefficients.
    correction = rho/(1-rho)
    dual = [col[0] + R(0,correction*upper(abs(z) for z in col))
            for col in zip(*C.tolist())]
    need(dual[0].contains(0), 'dual mass')
    q = sum((a*g for a,g in zip(dual[1:],b[1:])), P([]))
    for z in [R(0)] + t + t[1:k]:
        q, rem = divmod(q, P([-z,1]))
        need(all(u.contains(0) for u in rem.coeffs()), 'remainder')
    if fixed:
        q = -q
    need(len(q.coeffs()) == n and all(v > 0 for v in q.coeffs()), 'cofactor coefficients')
    return (1/t[0]-1).sqrt()


def run(pair):
    n, trial = pair
    length = certify(n, trial)
    # Only decimal enclosures travel between parallel processes.
    return n, length.str(26)


def main():
    from concurrent.futures import ProcessPoolExecutor
    from argparse import ArgumentParser
    args = ArgumentParser(description=__doc__)
    args.add_argument('orders', nargs='*', type=int)
    args.add_argument('--jobs', type=int, default=1)
    opts = args.parse_args()
    trials = json.loads(Path(__file__).with_name('trials.json').read_text())
    need(type(trials) is list and len(trials) == 128, 'expected 128 trials')
    orders = sorted(set(opts.orders or range(1,129)))
    need(1 <= orders[0] and orders[-1] <= 128, 'orders must lie in [1,128]')
    pairs = [(n, trials[n-1]) for n in orders]
    ctx.prec = 160
    previous = R(0)
    with ProcessPoolExecutor(max_workers=opts.jobs) as pool:
        for n, text in pool.map(run, pairs):
            length = R(text)
            need(length > previous, 'growth not certified')
            previous = length
            print(n, text, flush=True)
    print(len(orders), 'certificates passed,', sum(orders), 'positive cofactor coefficients')


if __name__ == '__main__':
    main()
