"""Exact polynomial and linear-inequality checks. No sampling or extra modules."""
from math import comb, gcd
from fractions import Fraction
from collections import defaultdict

p = 23
# Polynomials with integer coefficients. Use u,z,U,Z or v,w,b,c.
class Poly(dict):
    def __add__(self, rhs):
        q = Poly(self)
        for a,x in rhs.items():
            q[a]=q.get(a,0)+x
            if not q[a]: del q[a]
        return q
    def __mul__(self,rhs):
        if isinstance(rhs,int): return Poly({a:x*rhs for a,x in self.items() if x*rhs})
        q=defaultdict(int)
        for a,x in self.items():
            for b,y in rhs.items():
                q[tuple(i+j for i,j in zip(a,b))]+=x*y
        return Poly({a:x for a,x in q.items() if x})
    __rmul__=__mul__
    def __sub__(self,rhs): return self+(-1)*rhs
    def __pow__(self,n):
        q=Poly({(0,0,0,0):1})
        for _ in range(n): q=q*self
        return q

def kernel(m,s,t): return 32*m**3-12*m*s*t

assert 32**2*Fraction(9,192)-2*32*12*Fraction(1,8)+12**2*Fraction(1,4)==-12
assert 32**2*Fraction(6,192)==32
print("kernel composition via polarized moments: -12 t + 32 t^3")
u,z,U,Z=[Poly({tuple(int(i==j) for i in range(4)):1}) for j in range(4)]
P=kernel(z+Z+u*U,2*z+u**2,2*Z+U**2)
mix={a:c for a,c in P.items() if any(a[:2]) and any(a[2:])}
blocks=[([(1,0)],[(1,2)],[[96]]),
        ([(0,1),(2,0)],[(0,2),(2,1)],[[48,-24],[-24,84]]),
        ([(3,0),(1,1)],[(3,0),(1,1)],[[20,-24],[-24,144]])]
terms={}
dets=[]
for rows,cols,C in blocks:
    det=C[0][0] if len(C)==1 else C[0][0]*C[1][1]-C[0][1]*C[1][0]
    assert det%p
    dets.append(det%p)
    for i,a in enumerate(rows):
        for j,b in enumerate(cols):
            terms[a+b]=terms[b+a]=C[i][j]
assert terms==mix
print('mixed coefficients',len(mix),'block determinants mod 23',dets)

v,w,b,c=u,z,U,Z
Q=kernel(v*w+b,v**2+b,w**2+b)
assert Q[(2,2,1,0)]==84 and Q[(3,3,0,0)]==20
assert not any(a[:2] in [(2,3),(3,2)] for a in Q)
R=kernel(v*w+c,v**2,b)
assert Poly({a:x for a,x in R.items() if a[0] in (1,2)}) == 96*v*w*c**2+v**2*(96*w**2-12*b)*c
# Double difference when the transverse squared distances vanish.
assert 4*(v+w)**3-6*v*w*(v+w) == 4*(v**3+w**3)+6*v*w*(v+w)
print('affine line, omitted rows, and repeated transverse coordinate verified')

# A Euclidean algorithm excludes common roots of f(X), f(1-X) over the algebraic closure.
def trim(f):
    f=[a%p for a in f]
    while f and f[-1]==0: f.pop()
    return f
def remainder(f,g):
    f=trim(f)
    while len(f)>=len(g):
        k=len(f)-len(g)
        a=f[-1]*pow(g[-1],-1,p)
        for j,x in enumerate(g): f[k+j]-=a*x
        f=trim(f)
    return f
F=trim([-400,144,-768,1024])
G=trim([sum((-1)**i*comb(j,i)*x for j,x in enumerate(F) if j>=i) for i in range(len(F))])
assert F==trim([-9,9-3,3-12,12])
assert (-3*pow(12,-1,p))%p==17
assert sum(x*pow(2,-i,p) for i,x in enumerate(F))%p==p-1
a,b=F,G
while b: a,b=b,remainder(a,b)
assert len(a)==1
print('central polynomial',F,'reflected',G,'monic gcd = 1')
for i in (2,3,4,5,6):
    assert all(comb(i,j)%p for j in range(i+1))
assert all(x%p for x in (2,3,4,6,12,20,32,64,84,96))
assert all(2*min(k,7)-7>3 for k in range(6,24))
assert all(2*min(k-1,5)-5>1 for k in range(5,24))
assert 2*10-16>3 and 2*5-8>1
print('nonvanishing constants, Veronese and centered rank thresholds verified')
# All inequalities are homogeneous in valuations. A strict expression >0
# can be rescaled to >=1 simultaneously for the finitely many strict rows.
# Tuple (a,b) represents a dot x >= b. Eliminate a variable using
# all lower/upper-bound pairs (Fourier-Motzkin, integer arithmetic).
class Lin(tuple):
    def __add__(self,y): return Lin(a+b for a,b in zip(self,y))
    def __sub__(self,y): return Lin(a-b for a,b in zip(self,y))
    def __neg__(self): return Lin(-a for a in self)
    def __rmul__(self,n): return Lin(n*a for a in self)

def feasible(rows):
    while True:
        unique={}
        for a,b in rows:
            if not any(a):
                if b>0:return False
                continue
            d=gcd(*a, b)
            a=Lin(t//d for t in a)
            unique[a]=max(unique.get(a,0),b//d)
        if not unique: return True
        rows=list(unique.items())
        i=min(range(len(rows[0][0])),key=lambda i:
              sum(a[i]>0 for a,b in rows)*sum(a[i]<0 for a,b in rows))
        def drop(a): return Lin(a[:i]+a[i+1:])
        out=[(drop(a),b) for a,b in rows if not a[i]]
        for a,b in rows:
            if a[i]<=0: continue
            for u,v in rows:
                if u[i]<0:
                    out.append((drop(a[i]*u-u[i]*a),a[i]*v-u[i]*b))
        rows=out

M,D,E,k,J,R,S,L=[Lin(int(i==j) for i in range(8)) for j in range(8)]
num=0
def prove(name,weak,strict,targets,positive=False):
    global num
    rows=[(x,0) for x in weak]+[(x,1) for x in strict]
    assert feasible(rows),name
    for x in targets:
        assert not feasible(rows+[(-x,int(not positive))]),(name,x)
        num+=1
prove('cross estimates',[M-D,M-E],[D,E],
      [M+D-(D+E),M+E-(D+E),2*M-(D+E),3*(D+E)-2*(D+E)])
prove('central precise comparison',[M-D,D-J,R-k],[k,J-k],
      [2*M+k-(2*k+J),3*D-(2*k+J),M+D+3*k-(2*k+J),
       3*(D+R)-2*(2*k+J)],True)
prove('bad central leading order',[E-D,M-E,R-k],[k,D-k],
      [3*D-3*k,M+D+3*k-3*k,3*(D+R)-6*k,D-(2*k-D)],True)
for minimum in (M,2*k):
    prove('two central samples',[M-E,E-D,S,S-(2*k-D),R-minimum],
          [k,D-k],[R+S-2*k])
prove('two thick groups',[M-2*k,M-2*L],[k,L],
      [2*M-k-L,2*k+2*L-k-L],True)
prove('rank four pair',[M-2*k,M-2*L],[k,L],
      [M+2*k-3*k,2*M-3*k,2*k+2*L-k-L])
print('homogeneous valuation comparisons via exact elimination:',num)
