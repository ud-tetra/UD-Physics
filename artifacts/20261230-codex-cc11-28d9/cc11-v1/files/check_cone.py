"""Open triangle v0.1. Standalone arithmetic and orientation checks."""
from fractions import Fraction as F
from collections import Counter
from math import sin,cos,pi,sqrt,acos,dist
from itertools import product
if not __debug__:
    raise SystemExit('Please run with assertions.')
# Unit side. r: inradius, b: panel altitude, h: tip height.
r2,b2=F(1,12),F(3,4)
assert b2==9*r2 and b2*(1-F(1,9))==F(2,3)
assert r2/(4*r2)==F(1,4)
def boundary(s):
    c=Counter()
    for t,k in s.items():
        for i in range(len(t)):
            c[t[:i]+t[i+1:]]+=k*(-1)**i
    return {t:k for t,k in c.items() if k}
faces={(0,1,2):1,(0,2,3):1,(0,1,3):-1}
rim=boundary(faces)
assert rim=={(1,2):1,(2,3):1,(1,3):-1} and not boundary(rim)
r,b=sqrt(r2),sqrt(b2)
end=acos(-1/3)
drift=0
for i in range(1001):
    alpha=end*i/1000
    tips=[]
    for j in range(3):
        phi=-pi/2+2*j*pi/3
        R=r+b*cos(alpha)
        tip=(R*cos(phi),R*sin(phi),b*sin(alpha))
        tips.append(tip)
        for a in (phi-pi/3,phi+pi/3):
            drift=max(drift,abs(dist(tip,(2*r*cos(a),2*r*sin(a),0))-1))
    assert (dist(tips[0],tips[1])<1e-12)==(i==1000)
assert drift<1e-14
# Round cone: sum of developed angles divided by 2pi is sin(half-angle).
q=F(3,6)
assert 1-q*q==F(3,4) and 4*q*q==1
# Euclidean chord in a 120 degree sector, exact squared interval.
for j in range(65):
    s=F(j,64)
    sq=(1-s)**2+s*s-s*(1-s)
    assert sq-1==-3*s*(1-s)
    assert (sq==1)==(j in (0,64))
# Use the two independent step directions as an integer basis.
states={(0,0)}
for n in range(1,65):
    states={(i+u,j+v) for (i,j),(u,v) in product(states,((1,0),(0,1),(-1,-1)))}
    assert len(states)==(n+1)*(n+2)//2
    assert ((0,0) in states)==(n%3==0)
    assert sum(min(n+2*i-j,n-i+2*j,n-i-j)==0 for i,j in states)==3*n
print('PASS: orientation, 1001 hinge samples, cone and null tests, 64 step fronts.')
print('Maximum unit-side drift',drift)
