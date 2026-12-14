import audit_v028 as A
import sympy as sp
from fractions import Fraction as F
import numpy as np
import json
from pathlib import Path
# All rational operations below exact after converting numerical trial coordinates to rational fixtures.
n=A.n; N=A.N
L=np.diag(A.adj.astype(int).sum(1))-A.adj.astype(int)
G0=sp.Matrix(L[:-1,:-1].tolist()).inv(method='DM'); G=[[F(0) for j in range(n)] for i in range(n)]
for i in range(n-1):
 for j in range(n-1):G[i][j]=F(int(G0[i,j].p),int(G0[i,j].q))
V=[[(G[i][i]+G[j][j]-2*G[i][j])/2 for j in range(n)] for i in range(n)]
# Collatz-Wielandt lower bound for the real pi background: positive rational witness r.
_,_,y0,_,_,_,_=A.solve(np.zeros(58)); r=np.round(np.abs(y0.reshape(n,n))*10**12).astype(np.int64);assert r.min()>0
J=A.adj.astype(np.int64); B=-(J@r+r@J); lower=min(F(int(B[i,j]),int(r[i,j]))+V[i][j] for i in range(n) for j in range(n))+F(39,25)
assert lower>F(-15,2)
# Candidate rational trial: exact unit phases using rational stereographic circle parametrization.
z=np.load(Path(__file__).with_name('candidate_v028.npz'));Y=z['y'].reshape(n,n);phi=A.T@z['l']; r=np.round(Y.real*10**10).astype(np.int64); t=np.round(Y.imag*10**10).astype(np.int64)
# use Python ints to avoid int64 overflow in Gram products
r=r.astype(object); t=t.astype(object); p=r*r+t*t;norm=sum(p.ravel());
Gr=r@r.T+t@t.T+r.T@r+t.T@t; Gi=t@r.T-r@t.T+r.T@t-t.T@r
unit=[]; scale=10**9
for x in phi:
 k=int(round(np.tan(x/2)*scale));unit.append((F(scale*scale-k*k,scale*scale+k*k),F(2*k*scale,scale*scale+k*k)))
assert all(x*x+y*y==1 for x,y in unit)
kin=F(0)
for k,(i,j,_) in enumerate(A.edges):
 x,y=unit[k];kin-=2*(x*int(Gr[j,i])-y*int(Gi[j,i]))/int(norm)
vc=sum((V[i][j]*int(p[i,j]) for i in range(n) for j in range(n)),F(0))/int(norm)
mag=F(0)
for row in A.C:
 re,im=F(1),F(0)
 for k in np.flatnonzero(row):
  x,y=unit[k]; y*=int(row[k]);re,im=re*x-im*y,re*y+im*x
 mag+=(1+re)/100
E=kin+vc+mag
assert E<F(-77,10)
assert lower-E>F(1,5)
# classical Gauss can be reconstructed exactly for any normalized trial from charge means; p_T=0, covariance cancellation gives this reduced energy.
print('old_pi_lower',float(lower),'new_trial',float(E),'kin',float(kin),'vc',float(vc),'mag',float(mag),'strict_gain_lower',float(lower-E))
out={'rounding_scales':{'pi_positive':10**12,'matter':10**10,'stereographic':scale},'pi_lower_gt':'-15/2','trial_upper_lt':'-77/10','guaranteed_gain_gt':'1/5','pi_lower_decimal':float(lower),'trial_decimal':float(E),'kinetic_decimal':float(kin),'coulomb_decimal':float(vc),'magnetic_decimal':float(mag),'pi_positive_min':int(np.round(np.abs(y0)*10**12).min()),'trial_norm_int':str(norm),'rational_unit_phases':[[str(x),str(y)] for x,y in unit],'matter_integer_real':[[int(x) for x in row] for row in r],'matter_integer_imag':[[int(x) for x in row] for row in t]}
Path(__file__).with_name('certificate_v028.json').write_text(json.dumps(out,indent=2))
