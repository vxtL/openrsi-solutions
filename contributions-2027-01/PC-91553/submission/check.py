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


def enclosure(T,N):
    # Fixed point lower endpoints for Catalan(n)/4^n.
    den=1<<96
    h=den
    sums=[0]*T
    for n in range(1,N+1):
        h=h*(2*n-1)//(2*n+2)
        sums[n%T]+=h
    # Error for each term < n units. At most (N+1)^2 units in total.
    err=(N+1)**2
    tail=den-sum(sums)
    next_hi=h+N+1
    return [(F(v,den)+max(F(0),F(tail-err,T*den)-F(next_hi,den)),
             F(v+err+next_hi,den)+F(tail,T*den)) for v in sums]

def check(a):
    fields(a,'period sites trial balanced steps')
    T=integer(a['period'],2,300)
    need(type(a['sites']) is list)
    k=integer(len(a['sites']),1,T)
    A=[integer(i,0,T-1) for i in a['sites']]
    need(len(set(A))==k)
    B=[i*T//k for i in range(k)]
    box=enclosure(T,integer(a['steps'],20,2000000))
    def pf(loc,w):
        w=[integer(x,1,10**20) for x in arr(w,k)]
        return [opt(sum(box[(j-i)%T][r]*v for j,v in zip(loc,w))/u for i,u in zip(loc,w))
                for r,opt in enumerate((min,max))]
    lo,hi=pf(A,a['trial'])
    l,h=pf(B,a['balanced'])
    if hi<l:return dict(result='strict reversal',A_upper=hi,B_lower=l)
    if h<lo:return dict(result='strictly favors balanced',A_lower=lo,B_upper=h)
    raise ValueError('overlapping enclosures')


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
