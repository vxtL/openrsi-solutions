"""Attack the passage from length >=7 to the one-parameter case at C=1."""
from geometry_special import T, U, S, W, P, deg, tensor

# In B = F_23[T,U]/(T^4,U^3,TU^2) with weights 1 and 3, all monomials
# of weight >6 vanish. The two sides of a tensor use (T,U) and (S,W).
basis = {(i,j) for i in range(4) for j in range(3) if j<2 or i==0}
assert len(basis)==9 and max(i+3*j for i,j in basis)==6

def quotient(f):
    return P({m:c for m,c in f.items()
              if (deg(m,0),deg(m,1)) in basis and (deg(m,3),deg(m,4)) in basis})

# Y=T^2+U. Use a full lift of the tangent relation for V=Z/4, not merely V=U.
D=quotient(tensor(T**2+U,U+12*T**2*U+10*U**2))
assert not D.c(0,0).c(1,1)  # even the entire U row passes
r=D.c(0,3).c(1,0)
assert r==8*S*W+12*S**3*W and r
print('length 9: U row vanishes, T^3 row = 8*S*W+12*S^3*W != 0')
