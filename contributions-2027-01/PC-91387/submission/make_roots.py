"""Untrusted helper. Supply {"states": ..., "k": ...}. The checker needs no NumPy."""

from itertools import combinations, chain
import numpy as np
import json, sys


def candidate(data):
    groups = data["states"]

    def certificate(S):
        x = np.array([[complex(a, b) for a, b in v] for i in S for v in groups[i]]).T
        vals, vecs = np.linalg.eigh(x.conj().T @ x)
        k = 10**12
        y = (vecs * (k * np.sqrt(np.maximum(vals, 0)))) @ vecs.conj().T
        n = len(vals)
        a = [[[0, 0] for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(i + 1):
                r = round(float(y[i, j].real))
                t = round(float(y[i, j].imag)) if i != j else 0
                a[i][j] = [r, t]
                a[j][i] = [r, -t]
            a[i][i][0] += 2 * n
        return dict(Y=a, denominator=k)

    ids = range(len(groups))
    return dict(
        states=groups,
        k=data["k"],
        roots=[certificate(S) for S in chain([ids], combinations(ids, data["k"]))],
    )


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        print(json.dumps(candidate(json.load(f)), separators=(",", ":")))
