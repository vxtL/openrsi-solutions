"""Generate a proposal. Floating point here never enters the proof."""
from math import hypot
import json


def roots(sites):
    points = []
    for i in range(-16, 17):
        for j in range(-16, 17):
            x, y = i/8, j/8
            for _ in range(60):
                a, b, c = 1., 0., 1.
                gx, gy = x, y
                for u, v, m in sites:
                    dx, dy = x-u, y-v
                    r = hypot(dx, dy)
                    if r < 1.e-7:
                        break
                    f = m/r**3
                    gx -= f*dx
                    gy -= f*dy
                    a += f*(3*(dx/r)**2-1)
                    b += f*3*(dx/r)*(dy/r)
                    c += f*(3*(dy/r)**2-1)
                else:
                    det = a*c-b*b
                    if abs(det)<1.e-14:
                        break
                    if hypot(gx, gy)<1.e-12:
                        if not any(hypot(x-u, y-v)<1.e-6 for u, v in points):
                            points.append((x, y))
                        break
                    x, y = x+(b*gy-c*gx)/det, y+(b*gx-a*gy)/det
                    continue
                break
    return sorted({(round(x+0., 9) or 0., round(y+0., 9) or 0.) for x, y in points})


def build(n):
    import math
    from verify import verify, Inconclusive
    if n == 2:
        sites = [(-.5, 0, 1), (.5, 0, 1)]
        eps = "0.0001"
    elif n == 0:
        sites = [(1, 0, .58), (-.5, .866, .58), (-.5, -.866, .58)]
        eps = "0.0001"
    elif n == 3:
        sites = [(1, 0, 1), (-.5, .866, 1), (-.5, -.866, 1)]
        eps = "0.0001"
    else:
        cm,eps = {4: (.02, "1e-5"), 5: (.04, "1e-5"), 6: (.1, "1e-5"),
                  7: (.2, "1e-6"), 8: (.2, "1e-7"), 9: (.2, "1e-7")}[n]
        sites = [(round(math.cos(2*math.pi*j/(n-1)),6),
                  round(math.sin(2*math.pi*j/(n-1)),6),1) for j in range(n-1)]
        sites.append((0,0,cm))
    data = dict(sites=[[str(u) for u in row] for row in sites],
                error=eps, boxes=[])
    for x,y in roots(sites):
        for r in ("0.02", "0.01", "0.006", "0.003", "0.001", "0.0003", "0.0001", "0.00003"):
            box = [str(x), str(y), r, r]
            try:
                verify(dict(data,boxes=[box]))
            except Inconclusive:
                continue
            data['boxes'].append(box)
            break
        else:
            raise ValueError((x,y))
    verify(data)
    return data


if __name__ == '__main__':
    import sys
    print(json.dumps(build(int(sys.argv[1])), indent=2))
