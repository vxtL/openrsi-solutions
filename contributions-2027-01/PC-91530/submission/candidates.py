"""Produce numerical inputs only. verify.py does not import this module."""

from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
import json
from pathlib import Path

# Decimal seeds for diagnostics, informed by Galias & Tucker (2015), Fig. 9
# and Sec. III.D. In the latter case use the negative sign for the y seed.
SEEDS = {
    "saddle": ("1.4", ".3", ".631", ".19", 1, 40, 28),
    "near18": ("1.3999769102", ".3", "1.2712815481903694", "-0.02065813262506344", 18, 60, 35),
    "near115": (
        "1.39999999999999999999968839903277301984563091568983",
        "0.29999999999999999999944845519288458244332946957783",
        "1.23191959384926226532131781265934404733808581535128",
        "-0.01403915747656180003694910349822656821409905478998",
        115,
        140,
        68,
    ),
}


def make(a, b, x, y, p, n, accuracy):
    with localcontext() as context:
        context.prec = 3 * n + 128
        context.rounding = ROUND_HALF_EVEN
        a, b, x, y = map(D, (a, b, x, y))
        for _ in range(15):
            xs = []
            u, v = x, y
            m, w, k, l = D(1), D(0), D(0), D(1)
            for _ in range(p):
                xs.append(u)
                m, w, k, l = -2 * a * u * m + k, -2 * a * u * w + l, b * m, b * w
                u, v = 1 + v - a * u * u, b * u
            if u == x and v == y:
                break
            det = (m - 1) * (l - 1) - k * w
            x, y = (
                x - ((l - 1) * (u - x) - w * (v - y)) / det,
                y - ((m - 1) * (v - y) - k * (u - x)) / det,
            )
        return {
            "schema": "pc91530-v1",
            "places": n,
            "centers": [str(int((s * 10**n).to_integral_value())) for s in xs],
            "radii": [str(10 ** (n - accuracy))] * p,
        }


if __name__ == "__main__":
    for title, args in SEEDS.items():
        path = Path(__file__).with_name(title + ".json")
        path.write_text(json.dumps(make(*args), indent=2) + "\n", encoding="ascii")
