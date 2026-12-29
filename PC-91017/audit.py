"""Check one PC-91017 certificate using only the Python standard library."""
import argparse
from fractions import Fraction as F
from gzip import open as open_gzip
import json
from time import monotonic

from rigor import Chain, low, high, enclose, margins, need

LARGE = 10**26
SCALE = 10**12


def certify(chain, panels, m, vectors):
    """Read U, one V per spacing, then m controls per (panel, spacing)."""
    start = monotonic()
    n = chain.n
    need(2 <= n <= 10 and panels >= 2 and panels % 2 == 0 and m >= 2, "bad domain")
    ds = range(1, n+1)
    stream = iter(vectors)

    def take():
        v = next(stream, None)
        need(type(v) is list and len(v) == chain.N, "missing or misshapen vector")
        return v

    u = take()
    hi_obs = [high(chain, d, u, take(), LARGE) for d in ds]
    lo_obs = [low(chain, d) for d in ds]
    print("n", n, "states", chain.N, "uniform error up to",
          float(max(x[-1] for x in hi_obs)), flush=True)
    results = []
    for step in range(panels):
        lo, hi = F(step, panels), F(step+1, panels)
        family = lo_obs if hi <= F(1, 2) else hi_obs
        curves = [enclose(chain, d, f, lo, hi, [take() for _ in range(m)], SCALE)
                  for d, f in zip(ds, family)]
        gaps = margins(curves)
        results.append(gaps)
        print(lo, hi, "min", float(min(gaps)), "at", 2+gaps.index(min(gaps)),
              "elapsed", round(monotonic()-start, 2), flush=True)
    end = object()
    need(next(stream, end) is end, "trailing vectors")
    need(min(map(min, results[:panels//2])) > F(1, 1000), "low-rate bound failed")
    need(min(map(min, results[panels//2:])) > F(7, 1000), "high-rate bound failed")
    print("PASS all spacings, all 0 < r < 1, gap > (7/20000) r (1-r)^2")
    record = {"n": n, "panels": panels, "degree": m-1, "unit": "1e-8",
              "margin_floors": [[x*10**8//1 for x in row] for row in results]}
    print(json.dumps(record, separators=(",", ":")))
    return results


def read_vectors(src, count):
    # The generator writes one compact JSON array of signed integers per line.
    limit = 80*count + 3
    while line := src.readline(limit):
        need(line.endswith(b"\n"), "unterminated or oversized vector")
        v = json.loads(line)
        need(type(v) is list, "expected array")
        yield v


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=range(2, 11))
    parser.add_argument("certificate")
    args = parser.parse_args()
    chain = Chain(args.n)
    with open_gzip(args.certificate, "rb") as src:
        certify(chain, 4, 9, read_vectors(src, chain.N))


if __name__ == "__main__":
    main()
