"""Search for rational certificates numerically, verify with rigor.py on Python integers."""
import math
import argparse
from gzip import open as open_gzip
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator, bicgstab, lgmres
from audit import certify, LARGE, SCALE
from rigor import Chain, apply, low, need

def matrix(edges):
    count = len(edges)
    i,j = zip(*((i,j) for i,row in enumerate(edges) for j in row))
    diag = np.arange(count)
    return coo_matrix((np.r_[np.ones(len(i)),[-len(a) for a in edges]],
                       (np.r_[i,diag],np.r_[j,diag])),shape=(count,count)).tocsc()


def uniform_solve(chain,solve,target):
    # Successive integer corrections. The verifier does not trust convergence.
    result = [0]*chain.N
    for _ in range(3):
        delta = [a-b for a,b in zip(target,apply(chain.edges,result))]
        s = sum(delta)
        rhs = np.array([float(v*chain.N-s)/chain.N for v in delta])
        corr = solve(rhs)
        result = [x+round(float(y)) for x,y in zip(result,corr)]
    return result


def approx(Q, rhs):
    M = -Q.tocsr()
    op = LinearOperator(M.shape, matvec=lambda a: M@a + a.mean(),dtype=float)
    x,info = bicgstab(op,rhs,rtol=8e-13,maxiter=450)
    if info or np.max(np.abs(rhs-op@x)) > 1.e-9 * max(abs(rhs)):
        x,info = lgmres(op,rhs,rtol=8.e-13,atol=0.,maxiter=120)
    need(not info,"iteration did not converge")
    return x


def local_solver(chain,d,obs):
    A,B = map(matrix,chain.split(d))
    f = np.asarray([x/obs[1] for x in obs[0]])
    return lambda r: approx(A+r*B,f-f.mean())


def interpolate(m):
    t = (1-np.cos((np.arange(m)+.5)*np.pi/m))/2
    V = np.column_stack([math.comb(m-1,j)*t**j*(1-t)**(m-1-j) for j in range(m)])
    return t,np.linalg.inv(V)


def search(chain, panels, m):
    ds = range(1, chain.n+1)
    U = matrix(chain.edges)
    solve = lambda b: approx(U, -b)
    u = uniform_solve(chain, solve, [k*LARGE for k in chain.activity])
    yield u
    hi_obs = []
    for d in ds:
        slow = chain.split(d)[1]
        v = uniform_solve(chain, solve, apply(slow, u))
        yield v
        hi_obs.append((apply(slow, v), LARGE))
    lo_obs = [low(chain, d) for d in ds]
    t, inv = interpolate(m)
    for step in range(panels):
        family = lo_obs if step < panels//2 else hi_obs
        for d, f in zip(ds, family):
            sample = local_solver(chain, d, f)
            sampled = np.stack([sample((step+p)/panels) for p in t])
            coeff = np.rint((inv@sampled)*SCALE)
            need(np.max(np.abs(coeff)) < 2**62, "coefficient overflow")
            yield from coeff.astype(np.int64).tolist()


def save(stream, dst):
    for v in stream:
        dst.write(json.dumps(v, separators=(",", ":")).encode("ascii") + b"\n")
        yield v


def main(n, panels=4, m=9, path=None):
    chain = Chain(n)
    vectors = search(chain, panels, m)
    if path is None:
        return certify(chain, panels, m, vectors)
    need((panels, m) == (4, 9), "export supports the reference settings only")
    with open_gzip(path, "xb", compresslevel=1) as dst:
        return certify(chain, panels, m, save(vectors, dst))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=range(2, 11))
    parser.add_argument("panels", type=int, nargs="?", default=4)
    parser.add_argument("m", type=int, nargs="?", default=9)
    parser.add_argument("--save", help="export to a new .jsonl.gz file")
    args = parser.parse_args()
    main(args.n, args.panels, args.m, args.save)
