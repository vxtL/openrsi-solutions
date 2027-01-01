import json
from pathlib import Path
from copy import deepcopy
from check import check,unique
example=json.loads(Path(__file__).with_name('example.json').read_text(),object_pairs_hook=unique)
count=0
def expect(a,ok=True):
    global count
    try:
        result=check(deepcopy(a))
    except (ValueError,ArithmeticError):
        if ok:raise
        count+=1
        return None
    if not ok:raise AssertionError("accepted invalid certificate")
    count+=1
    return result
def eq(a,b):
    global count
    if a!=b:raise AssertionError((a,b))
    count+=1
expect(dict(example,extra=1),False)
expect({},False)
expect(None,False)
try: json.loads('{"x":1,"x":2}',object_pairs_hook=unique)
except ValueError:count+=1
else:raise AssertionError('duplicate key')

eq(expect(example)['collisions'],3)
expect(dict(example,events=[]),False)
expect(dict(example,events=example['events'][:-1]),False)
expect(dict(example,end=3),False)
expect(dict(example,events=[None]),False)
expect(dict(example,events=[[1,1,0]]),False)
b=dict(positions=[[0,0],[2,1]],velocities=[[1,0],[0,0]],events=[],end=4)
expect(b,False)
expect(dict(b,events=[[2,0,1]]),False)
expect(dict(b,positions=[[0,0],[2,2]]))
expect(dict(b,positions=[[0,0],[1,0]]),False)
expect(dict(example,positions=[[0,0],[3,0],[5,0]]),False)
# Independent stress test by sorting the free ghost trajectories.
from fractions import Fraction
from itertools import combinations
m=16
cross=sorted((Fraction(2**j-2**i,j-i),i,j) for i,j in combinations(range(m),2))
if len({t for t,i,j in cross})!=len(cross):raise AssertionError('simultaneous crossings')
events=[]
for t,i,j in cross:
    r=sum((2**k-k*t)<(2**i-i*t) for k in range(m))
    events.append([str(t),r,r+1])
trial=dict(positions=[[2**i+i,0] for i in range(m)],velocities=[[-i,0] for i in range(m)],events=events,end=2**m)
eq(expect(trial)['collisions'],120)
expect(dict(trial,events=events[:86]+events[87:]),False)
print("passed",count,"checks")
