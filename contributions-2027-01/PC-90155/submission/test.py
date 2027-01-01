"""Semantic tamper tests. Run from any directory."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
d = json.loads((here / "example.json").read_text())
bad = [5, [1, 32]]


def test():
    cases = [
        d,
        dict(d, input=[22, [2**43]], claim={'k': 21, 'distance': 1, 'logical': 1, 'ratio_squared': '1/22'}),
        dict(d, input=bad),
        dict(d, claim={}),
        dict(d, pc=d["pc"] + 1),
        dict(d, extra=0),
        dict(d, input=[True]),
        dict(d, input=[1.0]),
        dict(d, input=[]),
        dict(d, input=[2**44]),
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
            if i in (0, 1):
                if r.returncode != 0 or json.loads(r.stdout)["verified"] != c["claim"]:
                    raise ValueError((i, r.stderr))
            elif r.returncode != 1 or r.stdout:
                raise ValueError((i, r.stdout))
    print(d["pc"], len(cases), "controls passed")


if __name__ == "__main__":
    test()
