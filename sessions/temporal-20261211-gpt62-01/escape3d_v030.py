import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np,json,math
from pathlib import Path
from fractions import Fraction as F
from itertools import product,permutations,combinations
from scipy.sparse import csr_matrix,kron,eye,diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from scipy.linalg import cho_factor,cho_solve
P=Path(__file__).parent

def graph(M):
 tops=[]
 for x in product(range(M),repeat=3):
  for p in permutations(range(3)):
   v=list(x);t=[tuple(v)]
   for k in p:v[k]+=1;t.append(tuple(v))
   tops.append(tuple(t))
 s=sorted({q for t in tops for k in range(1,5) for q in combinations(t,k)},key=lambda q:(len(q),q));n=len(s);ix={q:i for i,q in enumerate(s)}
 edges=[(ix[q[:k]+q[k+1:]],j) for j,q in enumerate(s) if len(q)>1 for k in range(len(q))];I,J=np.array(edges).T;m=len(edges);A=csr_matrix((np.ones(2*m,dtype=np.int64),(np.r_[I,J],np.r_[J,I])),shape=(n,n));deg=np.asarray(A.sum(1)).ravel();L=diags(deg,format='csr',dtype=np.int64)-A
 nd=sum(math.comb(len(q),2) for q in s if len(q)>=3);X=np.array([q[0] for q in s]);d=np.max(abs(X[:,None,:]-X[None,:,:]),axis=2)
 return s,A,L,d,nd,len(tops),m,deg

def check(M,Q,r,ids,r2,scale,t):
 s,A,L,d,nd,nt,m,deg=graph(M);n=len(s);N=n*n;dmax=int(deg.max());imax=2**63-1;mag=F(nd,50)
 assert Q.shape==(n,n) and np.array_equal(Q,Q.T) and not np.any(Q[-1,:]) and not np.any(Q[:,-1]);assert r.shape==(N,);assert np.array_equal(ids,np.flatnonzero(d.ravel()>=(1 if M==1 else 2)))
 qmax=int(np.max(abs(Q)));assert 2*dmax*qmax+scale<imax and 4*qmax<imax
 rr=int(np.max(abs(L[:-1,:-1]@Q[:-1,:-1]-scale*np.eye(n-1,dtype=np.int64))));err=4*(n-1)**2*rr;Rnum=Q.diagonal()[:,None]+Q.diagonal()[None,:]-2*Q;assert 4*qmax+err<imax
 K=-(kron(A,eye(n,dtype=np.int64,format='csr'),format='csr')+kron(eye(n,dtype=np.int64,format='csr'),A,format='csr'));assert K.dtype==np.int64
 assert max(1,2*dmax)*N*int(np.max(abs(r)))**2<imax;den=int(r@r);assert den>0;kin=int(r@(K@r));vnum=sum(int(w)*int(z) for w,z in zip(r*r,Rnum.ravel()+err));upper=F(kin,den)+F(vnum,2*scale*den)+mag
 assert len(r2)==len(ids) and int(r2.min())>0 and 2*dmax*int(r2.max())<imax;Kesc=K[ids,:][:,ids];kr=Kesc@r2;loR=np.maximum(0,Rnum.ravel()[ids]-err)
 mi=min((2*scale*int(k)+int(v)*int(u))*t.denominator-2*scale*t.numerator*int(u) for k,v,u in zip(kr,loR,r2));assert mi>=0
 lower=t+mag;gap=lower-upper;assert gap>0
 return dict(M=M,n=n,integer_inverse_residual=rr,resistance_error=str(F(err,scale)),trial_upper=str(upper),escape_lower=str(lower),gap_lower=str(gap),min_component_margin=str(mi),gap_decimal=float(gap))

def run(M):
 s,A,L,d,nd,nt,m,deg=graph(M);n=len(s);N=n*n;mag=F(nd,50);L0=L[:-1,:-1].tocsr();inv=cho_solve(cho_factor(L0.toarray().astype(float)),np.eye(n-1));inv=(inv+inv.T)/2
 scale=2**45;Q=np.zeros((n,n),dtype=np.int64);Q[:-1,:-1]=np.rint(inv*scale).astype(np.int64);assert 2*int(deg.max())*int(np.max(abs(Q)))+scale<2**63-1
 R0=L0@Q[:-1,:-1]-scale*np.eye(n-1,dtype=np.int64);rr=int(np.max(abs(R0)));err=4*(n-1)**2*rr;Rnum=Q.diagonal()[:,None]+Q.diagonal()[None,:]-2*Q;Rv=Rnum/scale;assert np.min(Rnum)>=-err
 K=-(kron(A,eye(n,dtype=np.int64,format='csr'),format='csr')+kron(eye(n,dtype=np.int64,format='csr'),A,format='csr'));H=K.astype(float)+diags(Rv.ravel()/2,format='csr');e,v=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(N));y=v[:,0];y*=np.sign(y.sum());ground=float(e[0]);resid=float(np.linalg.norm(H@y-ground*y));p=y*y
 mask=d.ravel()>=(1 if M==1 else 2);ids=np.flatnonzero(mask);Kesc=K[ids,:][:,ids].tocsr();He=Kesc.astype(float)+diags(Rv.ravel()[ids]/2,format='csr');eE,vE=eigsh(He,k=1,which='SA',tol=1e-10,v0=np.ones(len(ids)));esc=float(eE[0]);escres=float(np.linalg.norm(He@vE[:,0]-esc*vE[:,0]));r=np.rint(y/max(abs(y))*2**17).astype(np.int64)
 for extra in (0.01,0.05,0.2,0.5):
  t=F(math.floor((esc-extra)*1000),1000);B=He-float(t)*eye(len(ids),format='csr');pr=LinearOperator(B.shape,matvec=lambda x:x/B.diagonal());x,info=cg(B,np.ones(len(ids)),M=pr,rtol=1e-10,atol=1e-12,maxiter=3000)
  if min(x)<=0:continue
  r2=np.rint(x/x.max()*2**25).astype(np.int64)
  try:cert=check(M,Q,r,ids,r2,scale,t);break
  except AssertionError:continue
 else:raise AssertionError('no escape certificate')
 np.savez_compressed(P/f'escape_fixture_{M}.npz',Q=Q,trial=r,escape_ids=ids,witness=r2,target_num=t.numerator,target_den=t.denominator,scale=scale)
 rho=float(eigsh(A.astype(float),k=1,which='LA',tol=1e-10,v0=np.ones(n),return_eigenvectors=False)[0]);free_escape=float(eigsh(Kesc.astype(float),k=1,which='SA',tol=1e-9,v0=np.ones(len(ids)),return_eigenvectors=False)[0])
 return dict(M=M,tetrahedra=nt,slots=n,links=m,diamonds=nd,pair_dimension=N,escape_threshold=1 if M==1 else 2,escape_slots=len(ids),energy=ground+float(mag),escape_energy=esc+float(mag),numeric_gap=esc-ground,ground_residual=resid,escape_residual=escres,escape_probability=float(p[mask].sum()),mean_anchor_distance=float(p@d.ravel()),rms_anchor_distance=float(np.sqrt(p@(d.ravel()**2))),free_gap=free_escape+2*rho,resistance_ranges=[dict(d=int(k),min=float(Rv[d==k].min()),max=float(Rv[d==k].max()),mean=float(Rv[d==k].mean())) for k in np.unique(d)],certificate=cert)
if __name__=='__main__':
 out=[]
 for M in (1,2,3):
  print('starting',M,flush=True);r=run(M);out.append(r);(P/'escape3d_v030.json').write_text(json.dumps(out,indent=2));print(json.dumps(r,indent=2),flush=True)
