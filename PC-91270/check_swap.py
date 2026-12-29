"""Exact local identities, dimensions and inequalities for PROOF.md."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

def check(cond):
    if not cond:
        raise AssertionError("identity failed")

def matmul(x, y):
    return [[sum(a*b for a, b in zip(row,col)) for col in zip(*y)] for row in x]

def transpose(x):
    return [list(col) for col in zip(*x)]

def trace(x):
    return sum(row[i] for i,row in enumerate(x))

def delta(i,j):
    return int(i==j)

def check_local():
    # Pauli entries are Gaussian integers, all intermediate real and
    # imaginary integer components have magnitude at most 4.
    p = [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]
    for a,b,c,d in product(range(3),repeat=4):
        tr = trace(matmul(matmul(p[a],p[c]),matmul(p[b],p[d])))
        check(tr == 2*(delta(a,c)*delta(b,d)-delta(a,b)*delta(c,d)+delta(a,d)*delta(b,c)))
    def unit(i,j):
        return [[delta(a,i)*delta(b,j) for b in range(3)] for a in range(3)]
    for i,j in product(range(3),repeat=2):
        x=unit(i,j)
        terms=[]
        for a,b in combinations(range(3),2):
            w=[[delta(k,a)*delta(l,b)-delta(k,b)*delta(l,a) for l in range(3)] for k in range(3)]
            terms.append(matmul(matmul(w,x),transpose(w)))
        for k,l in product(range(3),repeat=2):
            check(sum(t[k][l] for t in terms)==delta(i,j)*delta(k,l)-x[l][k])

def main():
    check_local()
    r={"0":F(-1,2),"A":F(0),"H":F(1)}
    for w in product(r,repeat=3):
        if w.count("A")%2 or w.count("0")==3:
            continue
        h=(1+prod(r[a] for a in w))/2
        check(h>0)
        diff=(1/h-1)-F(3*w.count("0")+2*w.count("A"),10)
        check(diff>=0)
        check((diff==0)==(w.count("H")==3 or (w.count("0")==2 and w.count("H")==1)))
    t=F(480,53)
    base=F(1,9)+F(13,60)-F(1,30)
    check(base==F(53,180) and 2*t*base==F(48,9))
    value=12+(24-t)**2/9+F(11,60)*t*t
    check(value==F(2748,53))
    check((value-42)/2==F(261,53))
    check((value-42)/210==F(87,1855)>F(21656,100000)**2)
    print("PASS 81 Pauli traces, 9 matrix units, all relevant tensor weights and equality types")
    print("PASS minimum 2748/53, pair sum threshold 261/53, delta^2 threshold 87/1855")

if __name__=="__main__":
    main()
