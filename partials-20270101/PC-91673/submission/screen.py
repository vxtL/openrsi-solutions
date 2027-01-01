"""Necessary coefficient-field tests for PC-91673. Input is a monic integer polynomial."""
import sys
import json

# Low coefficient first, the empty tuple represents zero. All operations mod 3.
def trim(a):
    p=[x%3 for x in a]
    while p and not p[-1]:
        p.pop()
    return tuple(p)

def mul(a,b):
    c=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return trim(c)

def div(a,b):
    if not b: raise ZeroDivisionError
    q=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        j=len(a)-len(b)
        q[j]=(a[-1]*b[-1])%3
        a=trim(list(a[:j])+[x-q[j]*y for x,y in zip(a[j:],b)])
    return trim(q),a

def gcd(a,b):
    while b:
        a,b=b,div(a,b)[1]
    return trim(x*a[-1] for x in a)

def screen(f):
    if (type(f) is not list or not 2<=len(f)<=65 or
        not all(type(x) is int and x.bit_length()<=512 for x in f) or f[-1]!=1):
        raise ValueError("expected monic integer polynomial of degree 1..64")
    n=len(f)-1
    if n%4:
        return {"excluded":True,"reason":"degree not divisible by four"}
    p=trim(f)
    u=(0,1)
    for r in range(1,n+1):
        u=div(mul(mul(u,u),u),p)[1]
        if r%2==0:continue
        diff=list(u)+[0,0]
        diff[1]-=1
        residue=p
        g=gcd(p,trim(diff))
        # At each stage g contains one copy of every remaining factor of
        # X^(3^r)-X. The factors are distinct. Strip them in pairs.
        while len(g)>1:
            residue,rem=div(residue,mul(g,g))
            if rem:
                return {"excluded":True,"reason":"odd multiplicity of an odd-degree factor mod 3",
                        "extension_degree":r}
            g=gcd(residue,g)
    return {"excluded":False,"reason":"inconclusive"}

if __name__=="__main__":
    try:
        if len(sys.argv)!=2:raise ValueError("usage: screen.py '[900,0,-112,0,1]'")
        print(json.dumps(screen(json.loads(sys.argv[1])),sort_keys=True))
    except (ValueError,RecursionError) as error:
        print("Invalid input:",str(error)[:150],file=sys.stderr)
        sys.exit(1)
