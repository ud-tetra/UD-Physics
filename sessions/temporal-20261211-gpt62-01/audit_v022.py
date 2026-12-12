import numpy as np
import sympy as sp
from itertools import combinations
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
import json
from pathlib import Path

cells=[tuple(range(i,i+4)) for i in range(5)]
s=sorted({q for t in cells for k in range(1,5) for q in combinations(t,k)},key=lambda q:(len(q),q)); n=len(s);ix={q:i for i,q in enumerate(s)}
D=np.zeros((n,n),dtype=int);edges=[]
for j,q in enumerate(s):
 if len(q)>1:
  for k in range(len(q)):
   i=ix[q[:k]+q[k+1:]];b=(-1)**k;D[i,j]=b;edges.append((i,j,b))
assert not np.any(D@D)
I,J,b=np.array(edges).T;m=len(edges); ei={(i,j):k for k,(i,j,_) in enumerate(edges)}
R=np.zeros((n,m),int);R[I,np.arange(m)]=1;R[J,np.arange(m)]=-1
C=[]
for i in range(n):
 for k in range(n):
  mids=np.flatnonzero(D[i,:]*D[:,k])
  if len(mids):
   assert len(mids)==2
   j,h=mids;assert D[i,j]*D[j,k]==-D[i,h]*D[h,k]
   row=np.zeros(m,int);row[ei[i,j]]=row[ei[j,k]]=1;row[ei[i,h]]=row[ei[h,k]]=-1;C.append(row)
C=np.array(C);assert not np.any(R@C.T);Cs=csr_matrix(C);A=D.T-D;Jabs=np.abs(A)
L=-A@A;z=sp.Symbol('z');factors=[]
for k in range(1,5):
 idx=[i for i,q in enumerate(s) if len(q)==k];factors.append(str(sp.factor(sp.Matrix(L[np.ix_(idx,idx)]).charpoly(z).as_expr())))
flat=float(np.linalg.eigvalsh(L)[-1]**.5)
rho,vec=np.linalg.eigh(Jabs);rho=float(rho[-1]);pf=np.abs(vec[:,-1]);assert np.min(pf)>0
# Hard support constraints apply equally to both species, without changing graph or diamond terms.
S=[np.array([i for i,q in enumerate(s) if set(q)<=set(t)]) for t in cells]
inter=np.intersect1d(S[0],S[3]);assert [s[i] for i in inter]==[(3,)]
groups={'full':[np.arange(n)],'central':[S[2]],'d4':[S[0],S[4]],'d3':[np.setdiff1d(S[0],inter),np.setdiff1d(S[3],inter)]}
for g in groups.values():
 if len(g)>1:assert not np.any(Jabs[np.ix_(*g)]) and not np.intersect1d(*g).size
rng=np.random.default_rng(220493);results={};ks=[0,1/16,1/4,1,4]
for name,g in groups.items():
 weights=np.ones(len(g))/len(g);loc=np.concatenate(g);slices=[];off=0;rad=[];rhos=[];polys=[]
 for ids,w in zip(g,weights):
  M=Jabs[np.ix_(ids,ids)];e,v=np.linalg.eigh(M);rhos.append(float(e[-1]));rad.extend(np.abs(v[:,-1])*np.sqrt(w));slices.append(slice(off,off+len(ids)));off+=len(ids)
  polys.append(str(sp.factor(sp.Matrix(M).charpoly(z).as_expr())))
 rad=np.array(rad);Mloc=len(loc);rho_s=float(np.dot(weights,rhos));rho_lb=-2*rho_s
 def unpack(y):
  q=y[:Mloc];r=np.zeros(n);norms=[]
  for sl,ids,w in zip(slices,g,weights):
   nn=np.linalg.norm(q[sl]);norms.append(nn);r[ids]=q[sl]*(np.sqrt(w)/max(nn,1e-15))
  return r,norms,y[Mloc:]
 def fun(y,kappa):
  r,ns,phi=unpack(y);cp=np.cos(phi);ss=np.sin(phi);x=Cs@phi
  E=kappa*np.sum(1+np.cos(x))-4*np.sum(r[I]*r[J]*cp)
  gr=-4*(np.bincount(I,weights=r[J]*cp,minlength=n)+np.bincount(J,weights=r[I]*cp,minlength=n))
  dq=np.zeros(Mloc)
  for sl,ids,w,nn in zip(slices,g,weights,ns):
   v=r[ids];g0=gr[ids];dq[sl]=np.sqrt(w)/max(nn,1e-15)*(g0-v*(v@g0)/w)
  gp=-kappa*(Cs.T@np.sin(x))+4*r[I]*r[J]*ss
  return E,np.r_[dq,gp]
 vals=[]
 for kap in ks:
  starts=[np.r_[rad,np.zeros(m)],np.r_[rad,b*np.pi/2]]+[np.r_[rng.uniform(.2,1,Mloc),rng.uniform(-np.pi,np.pi,m)] for _ in range(4)]
  # optimizer bound allows zero amplitudes, not all zero in block; normalized map checked after
  opts=[]
  for y in starts:
   o=minimize(fun,y,args=(kap,),jac=True,method='L-BFGS-B',bounds=[(0,None)]*Mloc+[(None,None)]*m,options={'maxiter':1500,'ftol':1e-13,'gtol':1e-8,'maxls':40})
   rr,nn,phi=unpack(o.x);assert min(nn)>1e-10
   p=rr.astype(complex);chi=np.conj(p);G=R@np.zeros(m)-abs(p)**2+abs(chi)**2;assert not np.any(G)
   # physical fixed-norm stationarity in radial coordinates, active lower bounds;
   cp=np.cos(phi);gr=-4*(np.bincount(I,weights=rr[J]*cp,minlength=n)+np.bincount(J,weights=rr[I]*cp,minlength=n));rrg=[]
   for ids,w in zip(g,weights):
    v=rr[ids];g0=gr[ids];v0=g0-v*(v@g0)/w;rrg.extend(np.where(v>1e-8,v0,np.minimum(v0,0)))
   gp=-kap*(Cs.T@np.sin(Cs@phi))+4*rr[I]*rr[J]*np.sin(phi)
   residual=float(max(np.max(np.abs(rrg)),np.max(np.abs(gp))))
   # test full physical matter eigen residual under neutral real preparation (incl imaginary)
   h=np.zeros((n,n),complex);h[I,J]=-np.exp(1j*phi);h[J,I]=np.conj(h[I,J]);lam=float(np.vdot(p,h@p).real);eigres=float(np.linalg.norm(h@p-lam*p))
   opts.append(dict(E=float(o.fun),success=bool(o.success),iterations=int(o.nit),residual=residual,fullMatterEigenResidual=eigres,gauss=float(np.max(abs(G))),norm=float(rr@rr),density=rr.tolist(),phases=phi.tolist()))
  best=min(opts,key=lambda o:o['E']);vals.append(dict(kappa=kap,best=best,energies=[o['E'] for o in opts],converged=sum(o['success'] for o in opts),maxResidual=max(o['residual'] for o in opts)))
  assert vals[-1]['best']['E']>=rho_lb-1e-8
  if kap==0:assert abs(best['E']-rho_lb)<1e-8
 results[name]=dict(supports=[g.tolist() for g in g],rho=rho_s,polynomials=polys,k0=rho_lb,smallKExclusion=(2*(rho-rho_s)/(2*len(C)) if name!='full' else None),trials=vals)
# original same-graph energy of flat minimum and full PF frustrated trial
summary=dict(cells=cells,counts=[sum(len(q)==k for q in s) for k in range(1,5)],n=n,links=m,diamonds=len(C),rankR=int(sp.Matrix(R).rank()),rankC=int(sp.Matrix(C).rank()),flatFactors=factors,flatLambda=-flat,flatEnergy=-2*flat,rho=rho,fullPFPolynomial=results['full']['polynomials'][0],results=results)
# Exact algebraic interval and small-kappa certificate.
poly=[sp.Poly(sp.sympify(q),z) for q in factors];root=sp.Poly(z**4-20*z**3+141*z**2-404*z+376,z)
assert root.count_roots(sp.Rational(7286,1000),sp.Rational(7287,1000))==1
assert root.count_roots(sp.Rational(7287,1000),sp.oo)==0
assert all(p.count_roots(sp.Rational(7287,1000),sp.oo)==0 for p in poly)
assert all(p.count_roots(sp.Rational(7286,1000),sp.Rational(7287,1000))==int(k<2) for k,p in enumerate(poly))
w=Jabs.sum(axis=1); ray=sp.Rational(int(w@Jabs@w),int(w@w));assert ray==sp.Rational(2170,473)
assert sp.Rational(19,5)**2>8+2*sp.sqrt(10) and sp.Rational(19,5)>1+sp.sqrt(7)
margin=2*(ray-sp.Rational(19,5))-sp.Rational(156,100);assert margin==sp.Rational(183,11825)>0
summary['exact_certificate']={'largest_squared_flat_root_interval':['7286/1000','7287/1000'],'degree_vector_Rayleigh':str(ray),'hard_support_exclusion_kappa_max':'1/100','strict_gap_lower':str(margin)}
with open(Path(__file__).with_name('results_v022.json'),'w') as f:json.dump(summary,f,indent=2)
print(json.dumps({k:v for k,v in summary.items() if k!='results'},indent=2))
for name,r in results.items():
 print(name,'rho',r['rho'],'k0',r['k0'],'smallK',r['smallKExclusion'],'polys',r['polynomials'])
 for q in r['trials']:
  b0=q['best']; print(q['kappa'],b0['E'],b0['residual'],b0['fullMatterEigenResidual'],q['converged'],q['energies'])
