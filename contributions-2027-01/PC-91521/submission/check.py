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


def point(v):
    return tuple(map(q,arr(v,2)))
def plus(x,v,t):
    return (x[0]+t*v[0],x[1]+t*v[1])
def sub(x,y):
    return (x[0]-y[0],x[1]-y[1])
def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]

def check(a):
    fields(a,'positions velocities events end')
    need(type(a['positions']) is list and type(a['events']) is list)
    n=integer(len(a['positions']),2,128)
    need(n*n*(len(a['events'])+1)<=1000000,'work cap')
    x=list(map(point,a['positions']))
    v=list(map(point,arr(a['velocities'],n)))
    end=q(a['end']);last=0;old=None
    for k,ev in enumerate(a['events']+[None]):
        if k==len(a['events']):
            t=end
            new=None
        else:
            time,i,j=arr(ev,3)
            t=q(time)
            integer(i,0,n-1);integer(j,i+1,n-1)
            need(t<end)
            new=(i,j)
        dt=t-last
        need(dt>0)
        for u,w in itertools.combinations(range(n),2):
            r=sub(x[u],x[w]);b=sub(v[u],v[w])
            A=dot(b,b);B=dot(r,b);C=dot(r,r)-1
            D=A*dt**2+2*B*dt+C
            need((C==0 and B>0) if (u,w)==old else C>0,'bad initial separation')
            need((D==0 and B+A*dt<0) if (u,w)==new else D>0,'bad final separation or grazing')
            if -A*dt<B<0:
                need(A*C>B*B,'unreported contact')
        x=[plus(p,z,dt) for p,z in zip(x,v)]
        if new:
            normal=sub(x[i],x[j]);speed=dot(normal,sub(v[i],v[j]))
            v[i]=plus(v[i],normal,-speed)
            v[j]=plus(v[j],normal,speed)
        last=t;old=new
    return dict(disks=n,collisions=len(a['events']),bound='finite lower bound only')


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
