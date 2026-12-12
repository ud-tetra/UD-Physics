import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np, scipy.linalg as la, json, types, sys
from scipy.sparse import csr_matrix,kron,eye,diags
from scipy.sparse.linalg import eigsh
from scipy.optimize import minimize
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).parent
src=(P/'sph028/audit_v028.py').read_text()
def module(M):
 a=types.ModuleType('graph'+str(M));a.__file__=str(P/'sph028/audit_v028.py');exec(compile(src.replace('M=5; kap=.01',f'M={M}; kap=.01').replace('T.shape==(104,58)','T.shape==(m,m-n+1)'),a.__file__,'exec'),a.__dict__);return a
A=module(9);n=A.n;T=A.T;I,J,b=A.I,A.J,A.b;G=A.G;V=A.res/2;kap=.01;CT=A.CT
old=np.load(P/'sph029/candidate_9.npz');arch=T.T@(old['T']@old['l'])
assert n==79 and len(A.C)==138
W=[np.array([i for i,q in enumerate(A.s) if any(set(q)<=t for t in A.cells[k:k+3])]) for k in range(7)]
assert all(len(w)==31 for w in W)
def hfull(l):
 u=np.exp(1j*(T@l));h=np.zeros((n,n),complex);h[I,J]=-u;h[J,I]=-u.conj();return h,u
def pair(l,k):
 w=W[k];h,_=hfull(l);h=h[np.ix_(w,w)];m=len(w);H=kron(csr_matrix(h),eye(m))+kron(eye(m),csr_matrix(h.conj()))+diags(V[np.ix_(w,w)].ravel());e,y=eigsh(H,k=1,which='SA',tol=1e-12,v0=np.ones(m*m,dtype=complex));Y=np.zeros((n,n),complex);Y[np.ix_(w,w)]=y[:,0].reshape(m,m);return float(e[0]),Y

def product(X,Y):
 i,j=np.triu_indices(X.shape[0],1);return X[i[:,None],i[None,:]]*Y[j[:,None],j[None,:]]-X[i[:,None],j[None,:]]*Y[j[:,None],i[None,:]]-X[j[:,None],i[None,:]]*Y[i[:,None],j[None,:]]+X[j[:,None],j[None,:]]*Y[i[:,None],i[None,:]]
def lift(h):
 d=h.shape[0];a,b=np.triu_indices(d,1);return h[a[:,None],a[None,:]]*(b[:,None]==b[None,:])-h[a[:,None],b[None,:]]*(b[:,None]==a[None,:])-h[b[:,None],a[None,:]]*(a[:,None]==b[None,:])+h[b[:,None],b[None,:]]*(a[:,None]==a[None,:])
def gamma(rho,d):
 a,b=np.triu_indices(d,1);idx=np.zeros((d,d),int);sg=np.zeros((d,d),int);idx[a,b]=idx[b,a]=np.arange(len(a));sg[a,b]=1;sg[b,a]=-1
 return np.sum(rho[idx[:,None,:],idx[None,:,:]]*sg[:,None,:]*sg[None,:,:],axis=2)
def active(k,l):
 eA,Y1=pair(arch,k);eB,Y2=pair(arch,l);union=np.union1d(W[k],W[l]);a=la.svd(Y1[np.ix_(union,union)],full_matrices=False)[0];bb=la.svd(Y2[np.ix_(union,union)],full_matrices=False)[0];B=a[:,:8] if k==l else np.c_[a[:,:4],bb[:,:4]];Q0=la.svd(B,full_matrices=False)[0];Q=np.zeros((n,8),complex);Q[union]=Q0[:,:8];assert np.linalg.norm(Q.conj().T@Q-np.eye(8))<1e-10
 i,j=np.triu_indices(n,1);r,s=np.triu_indices(8,1);D=len(r);Qw=Q[i[:,None],r]*Q[j[:,None],s]-Q[i[:,None],s]*Q[j[:,None],r];assert np.linalg.norm(Qw.conj().T@Qw-np.eye(D))<1e-9
 diag=(G[i,i]+G[j,j]+2*G[i,j])/2;Pself=Qw.conj().T@(diag[:,None]*Qw);VV=np.kron(Pself,np.eye(D))+np.kron(np.eye(D),Pself.conj());ev,vec=la.eigh(G);fl=vec[:,ev>1e-10]*np.sqrt(ev[ev>1e-10]);
 for f in fl.T:
  B=Qw.conj().T@((f[i]+f[j])[:,None]*Qw);VV-=np.kron(B,B.conj())
 VV=(VV+VV.conj().T)/2;assert la.eigvalsh(VV,subset_by_index=[0,0])[0]>-1e-8
 prod=product(Q.conj().T@Y1@Q,Q.conj().T@Y2@Q);proj_norm=np.linalg.norm(prod);assert proj_norm>1e-9;prod/=proj_norm
 x=A.Wown@np.arange(9);lo=np.minimum(x[i],x[j]);hi=np.maximum(x[i],x[j]);dist=(hi[:,None]+hi[None,:]-lo[:,None]-lo[None,:])/2
 def solve(l,last=None):
  h,u=hfull(l);hh=lift(Q.conj().T@h@Q);H=VV+np.kron(hh,np.eye(D))+np.kron(np.eye(D),hh.conj());e,z=eigsh(H,k=1,which='SA',tol=1e-10,v0=prod.ravel() if last is None else last);z=z[:,0];X=z.reshape(D,D);gp=gamma(X@X.conj().T,8);gm=gamma(X.T@X.conj(),8);Gam=Q@(gp+gm.conj())@Q.conj().T;g=2*np.imag(u*Gam[J,I])-kap*A.C.T@np.sin(CT@l);mag=kap*np.sum(1+np.cos(CT@l));return float(e[0]+mag),T.T@g,z,float(np.linalg.norm(H@z-e[0]*z)),float(mag),H
 def obs(z):
  Z=Qw@z.reshape(D,D)@Qw.conj().T;p=abs(Z)**2;mean=float(np.sum(p*dist));var=float(np.sum(p*dist**2)-mean**2);return dict(mean=mean,var=var,norm=float(p.sum()))
 E0,g,z,res,mag,H=solve(arch);productE=float(np.vdot(prod.ravel(),H@prod.ravel()).real+mag)
 rtest=np.random.default_rng(310493);d=rtest.normal(size=T.shape[1]);d/=np.linalg.norm(d);eps=1e-4;fd=(solve(arch+eps*d,z)[0]-solve(arch-eps*d,z)[0])/(2*eps);fd_error=float(abs(fd-g@d));assert fd_error<1e-6,(fd,g@d)
 init=[('arch',arch),('pi',np.zeros(T.shape[1]))]
 if (k,l)==(0,6):
  A5=module(5);p5=A5.T@np.load(P/'sph028/candidate_v028.npz')['l'];lookup={(A5.s[ii],A5.s[jj]):p5[kk] for kk,(ii,jj,_) in enumerate(A5.edges)};phase=[]
  for ii,jj,_ in A.edges:
   val=[lookup[(tuple(x-off for x in A.s[ii]),tuple(x-off for x in A.s[jj]))] for off in (0,4) if (tuple(x-off for x in A.s[ii]),tuple(x-off for x in A.s[jj])) in lookup];phase.append(np.mean(val) if val else 0.)
  init.append(('two_pocket',T.T@phase))
 runs=[]
 for name,l0 in init:
  last=None;calls=0
  def fun(lv):
   nonlocal last,calls
   E,g,last,*_=solve(lv,last);calls+=1;return E,g
  opt=minimize(fun,l0,method='L-BFGS-B',jac=True,options={'gtol':1e-7,'ftol':1e-12,'maxiter':150,'maxls':40,'maxcor':20});E,g,z,rr,mag,_=solve(opt.x,last);out=dict(start=name,E=E,grad=float(np.linalg.norm(g)),residual=rr,iterations=int(opt.nit),calls=calls,success=bool(opt.success),message=str(opt.message),mag=mag,**obs(z));runs.append(out);np.savez_compressed(P/f'composite_{k}_{l}_{name}.npz',Q=Q,l=opt.x,z=z,prod=prod,windows=[k,l]);print('RUN',k,l,out,flush=True)
 return dict(windows=[k,l],support=len(union),active_orbitals=8,active_dimension=D*D,projected_product_norm=float(proj_norm),productE=productE,fixed_active_E=E0,fixed_res=res,fd_error=fd_error,runs=runs)
def bound():
 L=(A.R@A.R.T).astype(np.int64);n0=n-1;scale=2**45;G0=np.zeros((n,n));G0[:-1,:-1]=np.linalg.inv(L[:-1,:-1]);Q=np.rint(G0*scale).astype(np.int64);assert int(np.max(abs(L)))*int(np.max(abs(Q)))*n < 2**63
 r=int(np.max(abs(L[:-1,:-1]@Q[:-1,:-1]-scale*np.eye(n0,dtype=np.int64))));err=F(n0*n0*r,scale);erR=4*err;vals=[];witness=[]
 for k in [0,6]:
  w=W[k];_,Y=pair(np.zeros(T.shape[1]),k);v=np.rint(abs(Y[np.ix_(w,w)])*10**12).astype(np.int64);assert v.min()>0;J0=A.adj[np.ix_(w,w)].astype(np.int64);K=-J0@v-v@J0;low=min(F(int(K[i,j]),int(v[i,j]))+max(F(0),F(int(Q[x,x])+int(Q[y,y])-2*int(Q[x,y]),scale)-erR)/2 for i,x in enumerate(w) for j,y in enumerate(w));vals.append(low);witness.append(v)
 w=W[0];z=W[6];g=Q[np.ix_(w,z)];cross=g[:,None,:,None]-g[:,None,None,:]-g[None,:,:,None]+g[None,:,None,:];loW=F(int(cross.min()),scale)-4*err;lower=sum(vals)+loW
 np.savez_compressed(P/'separated_bound_witness.npz',Q=Q,vA=witness[0],vB=witness[1],slotsA=w,slotsB=z)
 return dict(inverse_residual=r,entry_error=str(err),pair_lowers=[str(x) for x in vals],cross_lower=str(loW),total_lower=str(lower),decimal=float(lower),pair_lower_decimals=list(map(float,vals)),cross_decimal=float(loW))
if __name__=='__main__':
 if sys.argv[1]=='bound':
  out=bound();(P/'bound_v031.json').write_text(json.dumps(out,indent=2));print('BOUND',out,flush=True)
 else:
  k,l=map(int,sys.argv[1:]);out=active(k,l);(P/f'composite_{k}_{l}.json').write_text(json.dumps(out,indent=2));print('ARCHIVED',k,l,flush=True)
