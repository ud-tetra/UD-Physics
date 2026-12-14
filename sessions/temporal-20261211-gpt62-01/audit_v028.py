import os
os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import null_space, eigh, eigvalsh
from scipy.sparse import csr_matrix, kron, eye, diags, bmat
from scipy.sparse.linalg import eigsh, splu
from scipy.optimize import minimize
from itertools import combinations
from pathlib import Path
import json
M=5; kap=.01
cells=[set(range(i,i+4)) for i in range(M)]
s=sorted({q for t in cells for k in range(1,5) for q in combinations(sorted(t),k)},key=lambda q:(len(q),q)); n=len(s); ix={q:i for i,q in enumerate(s)}
edges=[(ix[q[:k]+q[k+1:]],j,(-1)**k) for j,q in enumerate(s) if len(q)>1 for k in range(len(q))]; I,J,b=np.array(edges).T; m=len(edges); N=n*n
R=np.zeros((n,m));R[I,np.arange(m)]=1;R[J,np.arange(m)]=-1;adj=np.zeros((n,n));adj[I,J]=adj[J,I]=1;G=np.linalg.pinv(R@R.T,hermitian=True);res=np.diag(G)[:,None]+np.diag(G)[None,:]-2*G
C=[];ei={(i,j):k for k,(i,j,_) in enumerate(edges)}
for k,t in enumerate(s):
 if len(t)<3:continue
 for q in combinations(t,len(t)-2):
  if not q:continue
  i=ix[q];j,h=[ix[tuple(sorted(set(q)|{x}))] for x in t if x not in q];row=np.zeros(m);row[ei[i,j]]=row[ei[j,k]]=1;row[ei[i,h]]=row[ei[h,k]]=-1;C.append(row)
C=np.array(C); T=null_space(R); CT=C@T;assert T.shape==(104,58) and np.max(abs(R@C.T))==0
Id=eye(n,format='csr'); V=diags(res.ravel()/2,format='csr'); theta0=-b*np.pi/2
Wown=np.array([[1/sum(set(q)<=u for u in cells) if set(q)<=t else 0 for t in cells] for q in s]); ell=abs(np.arange(M)[:,None]-np.arange(M)[None,:]); DD=Wown@ell@Wown.T; D2=Wown@(ell**2)@Wown.T; contact=Wown@Wown.T; center=Wown@np.arange(M); cm1=(center[:,None]+center[None,:])/2; ce2=Wown@(np.arange(M)**2); cm2=(ce2[:,None]+ce2[None,:]+2*center[:,None]*center[None,:])/4

def makeH(l):
 phi=T@l; u=np.exp(1j*phi); h=csr_matrix((np.r_[-u,-u.conj()],(np.r_[I,J],np.r_[J,I])),shape=(n,n)); H=kron(h,Id,format='csr')+kron(Id,h.conj(),format='csr')+V; return H,u

def solve(l,v0=None,tol=1e-12,k=1):
 H,u=makeH(l); e,v=eigsh(H,k=k,which='SA',v0=np.ones(N,dtype=complex) if v0 is None else v0,tol=tol); order=np.argsort(e); e=e[order]; y=v[:,order[0]]; Y=y.reshape(n,n); gamma=Y@Y.conj().T+Y.conj().T@Y; g=2*np.imag(u*gamma[J,I])-kap*C.T@np.sin(CT@l); E=float(e[0]+kap*np.sum(1+np.cos(CT@l))); return E,T.T@g,y,e,H,u,g

def hessian(l,y=None):
 E,g,y,ev,H,u,gfull=solve(l,y,k=2); e=ev[0]; Y=y.reshape(n,n); W=np.empty((N,m),complex)
 for k,(i,j,_) in enumerate(edges):
  v=-1j*u[k]; Q=np.zeros_like(Y);Q[i,:]+=v*Y[j,:];Q[j,:]+=v.conjugate()*Y[i,:];Q[:,j]+=Y[:,i]*v;Q[:,i]+=Y[:,j]*v.conjugate(); W[:,k]=Q.ravel()
 gamma=Y@Y.conj().T+Y.conj().T@Y; diag=2*np.real(u*gamma[J,I]);
 Wp=W@T; Wp-=y[:,None]*(y.conj()@Wp)[None,:]
 yc=csr_matrix(y[:,None]); B=bmat([[H-e*eye(N,format='csr'),yc],[yc.conj().T,csr_matrix((1,1),dtype=complex)]],format='csc'); rhs=np.vstack([Wp,np.zeros((1,58),complex)]); sol=splu(B).solve(rhs)[:N]; Mloop=T.T@(diag[:,None]*T)-kap*CT.T@(np.cos(CT@l)[:,None]*CT); S0=Mloop-2*np.real(Wp.conj().T@sol); S0=(S0+S0.T)/2
 residual=np.linalg.norm((H-e*eye(N))@sol-Wp,axis=0).max(); proj=np.max(abs(y.conj()@sol)); return E,g,y,ev,H,u,S0,float(residual),float(proj),gfull

def optimize(l,name):
 last=None; calls=0
 def f(x):
  nonlocal last,calls
  E,g,last,_,_,_,_=solve(x,last,1e-11);calls+=1;return E,g
 opt=minimize(f,l,method='L-BFGS-B',jac=True,options={'gtol':1e-9,'ftol':1e-15,'maxiter':500,'maxls':40,'maxcor':20}); E,g,y,*_=solve(opt.x,last,1e-13);print(name,'energy',E,'grad',np.linalg.norm(g),'nit',opt.nit,'calls',calls,'success',opt.success,flush=True)
 return dict(name=name,energy=E,grad=float(np.linalg.norm(g)),maxgrad=float(np.max(abs(g))),nit=int(opt.nit),calls=calls,success=bool(opt.success),message=str(opt.message),l=opt.x.tolist())

def obs(y):
 p=abs(y.reshape(n,n))**2; d=float(np.sum(p*DD)); ds=float(np.sum(p*D2)); cm=float(np.sum(p*cm1)); return dict(mean=d,var=ds-d*d,rms=ds**.5,contact=float(np.sum(p*contact)),same_slot=float(np.trace(p)),center_var=float(np.sum(p*cm2)-cm*cm))

def main():
 E,g,y,ev,H,u,S0,resid,proj,gf=hessian(np.zeros(58)); print('pi',E,ev,np.linalg.eigvalsh(S0)[:4],flush=True); vals,vec=eigh(S0); rng=np.random.default_rng(280493); starts=[('pi',np.zeros(58)),('identity',T.T@(-theta0)),('mode+',.2*vec[:,0]),('mode-',-.2*vec[:,0])];
 for i in range(6):
  z=rng.normal(size=58);starts.append((f'random{i}',z/np.linalg.norm(z)*(2 if i%2==0 else 5)))
 results=[]
 for name,l in starts:
  results.append(optimize(l,name));Path(__file__).with_name('progress.json').write_text(json.dumps(results,indent=2))
 best=min(results,key=lambda r:r['energy']);l=np.array(best['l']);polish=[]
 for i in range(5):
  E,g,y,ev,H,u,S,resid,proj,gf=hessian(l); se=eigvalsh(S);polish.append(dict(E=E,grad=float(np.linalg.norm(g)),minS=float(se[0])));print('polish',i,E,np.linalg.norm(g),se[0],flush=True)
  if np.linalg.norm(g)<1e-10 or se[0]<=0:break
  d=-np.linalg.solve(S,g); new=solve(l+d,y,1e-13)
  if new[0]>E+1e-12:break
  l+=d
 E,g,y,ev,H,u,S,resid,proj,gf=hessian(l);se=eigvalsh(S); Y=y.reshape(n,n); p=abs(Y)**2; q=p.sum(1)-p.sum(0); Efield=R.T@G@q; phi=CT@l; hol=-np.exp(1j*phi); eigres=np.linalg.norm(H@y-ev[0]*y); sym=np.array([ix[tuple(sorted(M+2-v for v in z))] for z in s]); pref=p[np.ix_(sym,sym)]; refl_edges=[]
 for row in C:
  rr=np.zeros(m)
  for k,sg in enumerate(row):
   if sg: rr[ei[int(sym[I[k]]),int(sym[J[k]])]]=sg
  dists=np.linalg.norm(C-rr,axis=1); j=int(np.argmin(dists)); sign=1
  if dists[j]>1e-8: j=int(np.argmin(np.linalg.norm(C+rr,axis=1))); sign=-1;assert np.linalg.norm(C[j]+rr)<1e-8
  refl_edges.append((j,sign))
 href=np.array([hol[j] if sign==1 else hol[j].conjugate() for j,sign in refl_edges]);fd=[]
 for i in range(6):
  d=rng.normal(size=58);d/=np.linalg.norm(d);ana=d@S@d;errs=[]
  for step in [1e-2,1e-3,1e-4]:
   ep,gp,*_=solve(l+step*d,y,1e-13);em,gm,*_=solve(l-step*d,y,1e-13);errs.append(dict(h=step,gradient_hessian_error=float(np.linalg.norm((gp-gm)/(2*step)-S@d)),energy_hessian_error=float(abs((ep+em-2*E)/step**2-ana))))
  fd.append(errs)
 ident=solve(T.T@(-theta0));duplicates=[]
 for r in results:
  h=-np.exp(1j*CT@np.array(r['l']));duplicates.append(dict(name=r['name'],energy=r['energy'],hol_dist=float(np.linalg.norm(h-hol)),conjugate_dist=float(np.linalg.norm(h-hol.conj())),reflection_dist=float(np.linalg.norm(h-href)),reflection_conj_dist=float(np.linalg.norm(h-href.conj()))))
 out=dict(n=n,links=m,diamonds=len(C),loopdim=58,pi_energy=float(results[0]['energy']),identity_energy=ident[0],starts=results,best=best['name'],polish=polish,energy=E,ground=ev.tolist(),gap=float(ev[1]-ev[0]),eigres=float(eigres),grad=float(np.linalg.norm(g)),fullgrad=float(np.linalg.norm(gf)),gauge_gradient=float(np.linalg.norm(R@gf)),schur_eigs=se.tolist(),schur_res=resid,schur_proj=proj,gauss=float(np.max(abs(R@Efield-q))),charge=float(np.linalg.norm(q)),Efield=float(np.linalg.norm(Efield)),matter_stationarity=float(np.linalg.norm(H@y-ev[0]*y)),n_nonbinary=int(sum(abs(hol.imag)>1e-6)),nonflat_norm=float(np.linalg.norm(hol-1)),pi_dist=float(np.linalg.norm(hol+1)),max_abs_sin=float(np.max(abs(hol.imag))),magnetic=float(kap*np.sum(1+np.cos(phi))),reflection_density_diff=float(np.linalg.norm(p-pref)),reflection_hol_diff=float(np.linalg.norm(hol-href)),reflection_conj_hol_diff=float(np.linalg.norm(hol-href.conj())),obs=obs(y),fd=fd,duplicates=duplicates,l=l.tolist(),holonomy=[[float(z.real),float(z.imag)] for z in hol],density=p.tolist())
 Path(__file__).with_name('results_v028.json').write_text(json.dumps(out,indent=2));np.savez(Path(__file__).with_name('candidate_v028.npz'),l=l,y=y,S=S,T=T);print(json.dumps({k:v for k,v in out.items() if k not in ('starts','density','l','holonomy','fd','schur_eigs')},indent=2),flush=True)
if __name__=='__main__':main()
