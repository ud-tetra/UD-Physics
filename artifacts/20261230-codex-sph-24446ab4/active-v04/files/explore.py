import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import combinations,permutations,product
import numpy as np
import scipy.sparse as ss
from scipy.sparse.linalg import eigsh
from scipy.optimize import minimize
def mesh(n=6,core=0):
 z=(0,0,0)
 def add(x,i):return tuple(t+int(k==i) for k,t in enumerate(x))
 def subs(a):return [a[:j]+a[j+1:] for j in range(len(a))]
 def adj(a):
  if len(a)>1:yield from subs(a)
  if len(a)==4:return
  for p in product(range(-1,2),repeat=3):
   x=tuple(u+v for u,v in zip(a[0],p))
   if x in a:continue
   b=tuple(sorted(a+(x,)))
   if any(any(u>v or v>u+1 for u,v in zip(s,t)) for s,t in zip(b,b[1:])):continue
   if all(v<=u+1 for u,v in zip(b[0],b[-1])):yield b
 root=[(z,), (z,(1,1,1)),(z,(1,0,0)),(z,(1,0,0),(1,1,0)), (z,(1,0,0),(1,1,0),(1,1,1))][core]
 layer={root:0};fr={root}
 for r in range(1,n+3):
  fr={b for a in fr for b in adj(a) if b not in layer}
  layer.update({a:r for a in sorted(fr)})
 vlist=list(layer);ix={a:i for i,a in enumerate(vlist)}
 edge=[(x,y,(-1)**j) for x in vlist if len(x)>1 for j,y in enumerate(subs(x)) if y in ix]
 e={(a,b):i for i,(a,b,_) in enumerate(edge)}
 cur=[]
 for x in vlist:
  if len(x)<3:continue
  for p,q in combinations(subs(x),2):
   l=tuple(sorted(set(p)&set(q)))
   if all(t in ix for t in [l,p,q]):
    cur.append([e[x,p],e[p,l],e[x,q],e[q,l]])
 G=[.11677776,.19530576,.24445198,.30044366,.37548284]
 def typ(v):return (1 if sum(v[-1])-sum(v[0])!=2 else 2) if len(v)==2 else (0 if len(v)==1 else len(v))
 g=np.array([G[typ(v)] for v in vlist]);N=sum(i<=n for i in layer.values())
 di=np.array([max(layer[x],layer[y]) for x,y,h in edge]);a,b,u=np.array([(ix[x],ix[y],s) for x,y,s in edge],int).T
 mask=di<=n
 C=ss.csr_matrix((np.tile([1.,1.,-1.,-1.],len(cur)),(np.repeat(np.arange(len(cur)),4),np.ravel(cur))),shape=(len(cur),len(edge)))
 assert (u[np.array(cur)].prod(1)==-1).all()
 return N,g[:N],a[mask],b[mask],u[mask],C[:,mask].tocsr(),di[mask],vlist[:N],edge
def solve(n=5,r=3,core=0,seed=5):
 N,g,a,b,u,C,di,verts,edges=mesh(n,core)
 ids=np.where(di<=r)[0];L=len(ids);D=C[:,ids];D=D[D.getnnz(axis=1)>0]
 def loc(p):
  z=u.astype(complex);z[ids]*=np.exp(1j*p)
  return z
 def start(p):
  z=loc(p)
  h=ss.csr_matrix((-z,(a,b)),shape=(N,N));h=h+h.T.conjugate()+ss.diags(g/2)
  w,V=eigsh(h,k=1,which='SA',tol=1e-7,v0=np.ones(N))
  return np.r_[p,V[:,0].real,V[:,0].imag]
 def E(X):
  p=X[:L];y=X[L:L+N]+1j*X[L+N:];l=np.linalg.norm(y);y=y/l
  h=loc(p);f=g*y;np.add.at(f,a,-2*h*y[b]);np.add.at(f,b,-2*h.conj()*y[a])
  z=D@p;T=np.real(np.vdot(y,f));M=.01*np.sum(1-np.cos(z))
  d=4*(y[a].conj()*h*y[b]).imag[ids]+.01*(D.T@np.sin(z));dy=2*(f-T*y)/l
  return T+M,np.r_[d,dy.real,dy.imag]
 rng=np.random.default_rng(seed)
 for k in [1,2,3,0,4]:
  p=np.zeros(L)
  if k>0 and k<4:p[(u[ids]<0)&(di[ids]<=k)]=np.pi
  if k==4:p[:]=rng.uniform(-np.pi,np.pi,L)
  x=start(p+rng.normal(size=L)*.035)
  opt=minimize(E,x,jac=True,method='L-BFGS-B',options=dict(maxiter=430,ftol=5e-13,maxcor=12))
  X=opt.x;y=X[L:L+N]+1j*X[L+N:];y/=np.linalg.norm(y)
  print(n,r,core,N,L,k,opt.fun,opt.nit,abs(y).max(),.01*np.sum(1-np.cos(D@X[:L])),flush=True)
  np.savez(f'trial{n}-{r}-{core}-{k}.npz',y=y,u=loc(X[:L]),p=X[:L],ids=ids,energy=opt.fun)
if __name__=='__main__':
 import sys
 solve(*map(int,sys.argv[1:]))

