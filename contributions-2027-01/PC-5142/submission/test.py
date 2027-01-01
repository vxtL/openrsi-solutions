"""Semantic tamper tests. Run from any directory."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
d = json.loads((here / "example.json").read_text())
bad = [
    [
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 4, 8, 12, 16, 0, 4, 8, 12, 16],
        [0, 8, 16, 4, 12, 0, 8, 16, 4, 12],
        [0, 12, 4, 16, 8, 0, 12, 4, 16, 8],
        [0, 16, 12, 8, 4, 0, 16, 12, 8, 4],
        [0, 0, 0, 0, 0, 10, 10, 10, 10, 10],
        [0, 4, 8, 12, 16, 10, 14, 18, 2, 6],
        [0, 8, 16, 4, 12, 10, 18, 6, 14, 2],
        [0, 12, 4, 16, 8, 10, 2, 14, 6, 18],
        [0, 16, 12, 8, 4, 10, 6, 2, 18, 14],
    ],
    [
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 4, 8, 12, 16, 0, 4, 8, 12, 16],
        [0, 8, 16, 4, 12, 0, 8, 16, 4, 12],
        [0, 12, 4, 16, 8, 0, 12, 4, 16, 8],
        [0, 16, 12, 8, 4, 0, 16, 12, 8, 4],
        [0, 0, 0, 0, 0, 10, 10, 10, 10, 10],
        [0, 4, 8, 12, 16, 10, 14, 18, 2, 6],
        [0, 8, 16, 4, 12, 10, 18, 6, 14, 2],
        [0, 12, 4, 16, 8, 10, 2, 14, 6, 18],
        [0, 16, 12, 8, 4, 10, 6, 2, 18, 14],
    ],
]


def test():
    cases = [
        d,
        dict(d, input=bad),
        dict(d, claim={}),
        dict(d, pc=d["pc"] + 1),
        dict(d, extra=0),
        dict(d, input=[True]),
        dict(d, input=[1.0]),
        dict(d, input=[]),
        dict(d, input=[10**13]),
        '{"pc":1,"pc":2}',
        json.dumps(d)[:-1] + ',"pc":' + str(d["pc"]) + "}",
        json.dumps(d)[:-1],
    ]
    with tempfile.TemporaryDirectory() as folder:
        for i, c in enumerate(cases):
            path = Path(folder) / "sample.json"
            path.write_text(c if type(c) is str else json.dumps(c))
            r = subprocess.run(
                [sys.executable, "-B"]
                + (["-O"] if not __debug__ else [])
                + [str(here / "check.py"), str(path)],
                timeout=75,
                capture_output=True,
            )
            if i == 0:
                if r.returncode != 0 or json.loads(r.stdout)["verified"] != d["claim"]:
                    raise ValueError((i, r.stderr))
            elif r.returncode != 1 or r.stdout:
                raise ValueError((i, r.stdout))
    print(d["pc"], len(cases), "controls passed")


if __name__ == "__main__":
    test()
