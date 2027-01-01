"""Local exact certificate validator. See README.md for semantics and limits."""
import sys,json,re,math,itertools
from fractions import Fraction as F

def need(condition,why='invalid certificate'):
    if not condition:
        raise ValueError(why)

def integer(v,lo=0,hi=10**60):
    need(type(v) is int and lo<=v<=hi,'integer out of range')
    return v

def q(v):
    if type(v) is int:
        return F(integer(v,-10**60))
    need(type(v) is str and len(v)<=125 and re.fullmatch(r'-?[0-9]{1,60}(/[1-9][0-9]{0,59})?',v),'expected integer or rational')
    return F(v)

def arr(v,n):
    need(type(v) is list and len(v)==n,'wrong length')
    return v

def fields(a,names):
    need(type(a) is dict and set(a)==set(names.split()),'unexpected or missing field')

def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'duplicate key')
    return d


def pauli(key):
    need(type(key) is str and len(key)==4 and set(key)<=set('IXYZ'),'bad Pauli word')
    return key

def check(v):
    fields(v,'observed witness')
    need(type(v['observed']) is list and type(v['witness']) is dict)
    measured=set(map(pauli,v['observed']))
    need('IIII' in measured and len(measured)==len(v['observed']))
    # Realify the complex operator in a 32 by 32 integer matrix.
    u=[[0]*32 for _ in range(32)]
    for w,z in v['witness'].items():
        need(pauli(w) not in measured)
        z=integer(z,-10**60)
        for j in range(16):
            i=j
            phase=0
            for r,p in enumerate(reversed(w)):
                if p in 'XY':i^=1<<r
                if p in 'ZY' and j>>r&1:phase+=2
                if p=='Y':phase+=1
            re,im=[(z,0),(0,z),(-z,0),(0,-z)][phase%4]
            u[i][j]+=re;u[i+16][j+16]+=re
            u[i+16][j]+=im;u[i][j+16]-=im
    def mm(a,b):
        return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
    sq=mm(u,u)
    tr=sum(sq[i][i] for i in range(32))
    need(tr>0 and all(4*z==tr*y for r,s in zip(mm(sq,u),u) for z,y in zip(r,s)),'no rank-two witness')
    return dict(claim='not injective',measured=len(measured),eigenvalue_squared=F(tr,4))


if __name__=='__main__':
    try:
        need(len(sys.argv)==2,'usage: python3 check.py INPUT.json')
        with open(sys.argv[1],'rb') as f:
            data=f.read(1000001)
        need(len(data)<=1000000,'size cap')
        print(json.dumps(check(json.loads(data,object_pairs_hook=unique)),sort_keys=True,default=str))
    except (OSError,ValueError,IndexError,ArithmeticError,TypeError,RecursionError,KeyError) as exc:
        print('NO CERTIFICATE:',str(exc)[:180],file=sys.stderr)
        sys.exit(1)
