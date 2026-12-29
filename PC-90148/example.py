"""Generate a complete, deliberately nonisospectral MUB in C^3 tensor C^3."""
import json
from pathlib import Path
from itertools import product


def specimen(cubic=True):
    # Every nontrivial amplitude is twice a cube root of unity.
    phases = [2, [-1, [0, 1]], [-1, [0, -1]]]
    pairs = list(product(range(3), repeat=2))
    bases = [[ [phases[(a*(x*x-y*y)+b*x*y+m*x+n*y+int(cubic)*x*x*y) % 3]
                for x,y in pairs] for m,n in pairs] for a,b in pairs]
    bases.append([[int(i == j) for i in range(9)] for j in range(9)])
    return {"format": "pc90148-v1", "polynomial": [-3, 0, 1],
            "interval": [[1, 1], [2, 1]], "bases": bases}


if __name__ == "__main__":
    Path(__file__).with_name("nine_equal.json").write_text(
        json.dumps(specimen(), separators=(",", ":"))+"\n", encoding="utf-8")
