"""Finite exact real-algebraic witnesses for PC-91673. Standard Python 3.9+."""
import json, sys

def require(ok, why):
    if not ok:
        raise ValueError(why)

def integer(x):
    require(type(x) is int and x.bit_length()<=512, "bounded integer expected")
    return x

def unique(pairs):
    obj=dict(pairs)
    require(len(pairs)==len(obj), "duplicate object key")
    return obj

def validate(doc, *, demo=False):
    require(type(doc) is dict and set(doc)=={"d","n","polynomial","interval","scale","states"}, "object keys")
    d,n,D=map(integer,(doc["d"],doc["n"],doc["scale"]))
    rank=d*(d-1)+1
    require(2<=d<=7 and rank<=n<2*rank and n<=64 and D>0, "parameters")
    require(demo or (d,n)==(7,43),"production requires d=7, n=43")
    f=doc["polynomial"]
    require(type(f) is list and 2<=len(f)<=65 and all(integer(v)==v for v in f) and f[-1]==1, "monic polynomial")
    m=len(f)-1
    ab=doc["interval"]
    require(type(ab) is list and len(ab)==4,"interval")
    a,b,c,e=map(integer,ab)
    require(b>0 and e>0 and a*e<c*b,"ordered endpoints")
    def value(u,v):
        y=1
        power=v
        for j in range(m-1,-1,-1):
            y=y*u+power*f[j]
            power*=v
        return y
    require(value(a,b)*value(c,e)<0, "no strict sign change")
    zero=(0,)*m
    def scalar(x):
        return (x,)+(0,)*(m-1)
    def coeff(v):
        require(type(v) is list and len(v)<=m, "polynomial degree")
        return tuple(map(integer,v))+(0,)*(m-len(v))
    def pair(z):
        require(type(z) is list and len(z)==2,"complex polynomial")
        return coeff(z[0]),coeff(z[1])
    def add(x,y,sgn=1):
        return tuple(u+sgn*v for u,v in zip(x,y))
    def mul(x,y):
        a=[0]*(2*m-1)
        for j,u in enumerate(x):
            if u:
                for l,v in enumerate(y):
                    if v:a[j+l]+=u*v
        for j in range(2*m-2,m-1,-1):
            if a[j]:
                for l in range(m):
                    if f[l]:a[j-m+l]-=a[j]*f[l]
        return tuple(a[:m])
    def cmul(x,y):
        a,b=x
        c,d=y
        return add(mul(a,c),mul(b,d),-1),add(mul(a,d),mul(b,c))
    def unit(x):
        a,b=x
        return add(mul(a,a),mul(b,b))==scalar(D*D)
    def dot(xs,ys):
        # Accumulate the real and imaginary parts before taking the norm.
        a=b=zero
        for (u,v),(r,s) in zip(xs,ys):
            a=add(a,add(mul(u,r),mul(v,s)))
            b=add(b,add(mul(v,r),mul(u,s),-1))
        return a,b
    Z=doc["states"]
    require(type(Z) is list and len(Z)==n,"state count")
    rows=[]
    for row in Z:
        require(type(row) is list and len(row)==d,"dimension")
        vs=[pair(x) for x in row]
        require(all(map(unit,vs)),"nonunit coordinate")
        rows.append(vs)
    tests=0
    if n==rank:
        target=scalar((d-1)*D**4)
        for i,x in enumerate(rows):
            for j in range(i):
                a,b=dot(x,rows[j])
                require(add(mul(a,a),mul(b,b))==target,"overlap failed at %d,%d"%(j,i))
                tests+=1
        mode="tight row overlaps"
    else:
        columns=[[cmul(z[i],z[j]) for z in rows] for i in range(d) for j in range(i,d)]
        for i,x in enumerate(columns):
            for j in range(i):
                require(dot(x,columns[j])==(zero,zero),"second moment failed")
                tests+=1
        mode="unordered pair moments"
    return dict(scope="control only" if demo else "PC-91673 existence",d=d,n=n,degree=m,
                mode=mode,checks=tests,unit_checks=n*d)

def read(raw):
    require(len(raw)<=1048576,"oversize input")
    return json.loads(raw.decode("utf8"),object_pairs_hook=unique)

if __name__=="__main__":
    try:
        demo=len(sys.argv)==3 and sys.argv[1]=="--demo"
        require(demo or len(sys.argv)==2,"usage: verify.py [--demo] file.json")
        with open(sys.argv[-1],"rb") as f:
            out=validate(read(f.read(1048577)),demo=demo)
        print(json.dumps(out,sort_keys=True))
    except (TypeError, ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print("Uncertified:",str(exc)[:160],file=sys.stderr)
        sys.exit(1)
