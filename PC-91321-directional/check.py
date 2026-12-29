"""Normalization checks for a disk. No discrete model is used in the proof."""
from math import sin,pi,isclose,fsum,sqrt
from fractions import Fraction as Q

def check(x,y):
    if not isclose(x,y,abs_tol=1e-10,rel_tol=1e-10):
        raise AssertionError((x,y))

def integral(f):
    # Composite Simpson with b/r = cos(s) and both signs of the offset.
    n=2048
    step=(pi/2)/n
    vals=(f(2*i*step)*sin(i*step)*(1 if i in (0,n) else (4 if i%2 else 2))
          for i in range(n+1))
    return 4*pi*step*fsum(vals)/3

def main():
    check(integral(lambda b:1),4*pi)
    check(integral(lambda b:b),8*pi)
    check(integral(lambda b:b/pi),8)
    check(integral(lambda b:2*sin(b/2)),2*pi**2)
    check(integral(lambda b:4*sin(b/2)**2)*3/(32*pi),1)
    if Q(22,7)/3-Q(1,9)>=1:
        raise AssertionError("tangent endpoint bound")
    for m in [3,4,5,10,64,100,999]:
        t=2/m
        for i in range(4097):
            b=pi*i/4096
            if sin(b/2)**2+1e-14 < sin(t/2)**2+sin(t)*(b-t)/2:
                raise AssertionError((m,b))
        if 1.5*sqrt(m)*sin(1/m)**2 < 6/(pi**2*m**1.5):
            raise AssertionError("weaker bound")
    # The alternative supporting tangent for m=2, and the segment flux.
    a=pi/4
    two=1.5*sqrt(2)*(sin(a/2)**2+sin(a)*(1-a)/2)
    check(two,0.75*(sqrt(2)-pi/4))
    if two<=0.4716 or sin(a/2)**2+sin(a)*(pi-a)/2>=1:
        raise AssertionError("two-component constant")
    check(integral(lambda b:1)/pi,4)
    a=Q(81,100)
    U=a*a/4-a**4/48+a**6/1440
    V=(a-a**3/6+a**5/120)/2
    if U+(Q(355,113)-a)*V>=1 or Q(141421,100000)**2 >= 2:
        raise AssertionError("rational tangent test")
    lower=Q(3,2)*Q(141421,100000)*(U-a**8/80640+(1-a)*(V-a**7/10080))
    if lower<=Q(47529,100000):
        raise AssertionError("rational lower bound")
    print("PASS at most two components: F > 0.47529")
    print("PASS unit disk H=4pi, total angle=8pi, N=8, I=2pi^2, F=1, tangent checks")

if __name__=="__main__":
    main()
