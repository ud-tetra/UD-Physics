import audit_v028 as a
import sympy as s
import numpy as np
from fractions import Fraction
J=a.adj.astype(int);L=np.diag(J.sum(axis=1))-J; w=J.sum(axis=1);den=int(w@w);ray=s.Rational(int(w@J@w),den); assert ray==s.Rational(2170,473)
G=s.Matrix(L[:-1,:-1].tolist()).inv(method='DM');p=s.Matrix([s.Rational(int(z*z),den) for z in w[:-1]])
vc=s.factor(sum(p[i]*G[i,i] for i in range(len(p)))-(p.T*G*p)[0]); E=-2*ray+vc+s.Rational(156,100);gap=-s.Rational(11,2)-E
assert gap>0
print('degree norm',den,'ray',ray,'Coulomb',vc,float(vc),'trial',E,float(E),'strict flat gap',gap,float(gap))
