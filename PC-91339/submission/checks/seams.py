"""Exact audit of the exponent partition and selected strict error margins.

Normalize g to 1. All cut lines are homogeneous in (d,f,g). The coordinate
pair below is (d/g,f/g). Intersect the closed triangle with each prescribed
sign condition. The relative interior passes every strict test iff the mean
of the retained intersection points does. No bound on d or e is used.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations

# Each triple denotes a*d+b*f+c*g. Include all faces of the starting triangle.
cuts = [(1,0,0), (-1,1,0), (0,-1,1), (-2,0,1), (-2,1,0),
        (-3,1,0), (0,-2,1), (-1,-1,1), (-3,0,1), (-5,1,1)]

def vertices():
    for (a,b,c), (u,v,w) in combinations(cuts, 2):
        det = a*v-b*u
        if det:
            x, y = Q(b*w-c*v, det), Q(c*u-a*w, det)
            if 0 <= x <= y <= 1:
                yield x, y

def mean(points):
    return tuple(sum(xs)/len(points) for xs in zip(*points))

def sign(x):
    return int(x>0)-int(x<0)

def cells(points, signs=()):
    i = len(signs)
    if i == len(cuts):
        x,y = mean(points)
        if tuple(sign(a*x+b*y+c) for a,b,c in cuts) == signs:
            yield points
        return
    a,b,c = cuts[i]
    def side(point):
        x,y = point
        return sign(a*x+b*y+c)
    for s in (-1,0,1):
        part = {p for p in points if side(p) in (0,s)}
        if part and side(mean(part)) == s:
            yield from cells(part, signs+(s,))

def route(d,f):
    g = Q(1)
    if g < 2*d:
        return 'quad: g<2d'
    if f == d:
        return 'quad + parabola: f=d'
    if f < 2*d:
        if g == 2*d:
            return 'general I-II: g=2d'
        if g > 2*f:
            return 'general III: g>2f'
        if g == 2*f:
            return 'general IV: g=2f'
        if g < d+f:
            return 'middle II: g<d+f'
        return 'middle III-IV: g>=d+f'
    if f == 2*d:
        if g == 2*d:
            return 'double: f=g=2d'
        if g < 3*d:
            return 'algebra + lower: 2d<g<3d'
        return 'algebra + contact: g>=3d'
    if f > 3*d:
        return 'triple: f>3d'
    if f+g > 5*d:
        return 'upper: f+g>5d'
    if f+g == 5*d:
        return 'boundary: f+g=5d'
    return 'small: f+g<5d'

def margins(name, d, f):
    g = Q(1)
    e = 3*g  # worst permitted error in the anchor and its diagonal correction
    section = name.split(':')[0]
    if section == 'quad':
        return e-2*d, 2*d-g
    base = [e-4*d]
    if section == 'general I-II':
        k = f-d
        # h*k is the error in the last two independent directions, k^2 and h.
        return base+[k,d-k,e-(3*d+k)]
    if section.startswith('middle'):
        m = g-2*d if section=='middle II' else f-d
        s,h,r = m/2,d-m,f-d-m
        # s^-6 per row and division of F by h^4.
        tests = base+[s,h,h-r,e-12*s-4*h,e-3*f,2*f-g]
        if section == 'middle II':
            # (7.6). Here h,r denote valuations. Compare diagonal
            # corrections with their own coefficients, the mixed one with hr.
            tests += [5*r-2*r, (2*h-r)-h, (h+2*r)-(h+r)]
        return tests
    if section == 'algebra + lower':
        s = (g-2*d)/2
        h = d-2*s
        # s^-7 per row and division of F by h^4.
        return base+[s,h,e-14*s-4*h]
    if section == 'algebra + contact':
        return base+[e-7*d]
    if section == 'upper':
        return base+[e-5*d,f+g-5*d]
    if section == 'boundary':
        return base+[e-6*d,3*d-g]
    if section == 'small':
        s = (f+g-4*d)/2
        h = d-2*s
        return base+[s,h,3*d-g,e-10*s-4*h]
    if section == 'general IV':
        return base+[g-f,e-3*f]
    return base

routes = Counter()
all_checks = 0
for points in cells(set(vertices())):
    x,y = mean(points)
    if not x:
        continue
    name = route(x,y)
    routes[name] += 1
    # Every margin is affine on this cell. Zero on an excluded face is OK.
    at_center = margins(name,x,y)
    assert min(at_center) > 0, (name,x,y,at_center)
    for a,b in points:
        assert min(margins(name,a,b)) >= 0, (name,a,b)
    all_checks += len(at_center)
assert len(routes)==14
for k,n in sorted(routes.items()):
    print(k,n)
print('cells incl. boundaries:',sum(routes.values()),'strict affine tests:',all_checks)
