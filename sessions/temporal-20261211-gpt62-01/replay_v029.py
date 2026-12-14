import os,sys,json
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,os.environ.get('SPH028_DIR','/mnt/data/sph028'))
import audit_v028 as A
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from pathlib import Path
P=Path(__file__).parent; src=Path(A.__file__).parent
z=np.load(src/'candidate_v028.npz'); l=z['l']; y=z['y']; E,g,y,ev,H,u,S,*_=A.hessian(l,y)
prev=json.loads((src/'results_v028.json').read_text()); la=np.array(next(r['l'] for r in prev['starts'] if r['name']=='mode+'))
for k in range(4):
 ea,ga,ya,eva,Ha,ua,Sa,*_=A.hessian(la); eig=np.linalg.eigvalsh(Sa)
 if np.linalg.norm(ga)<1e-11:break
 la-=np.linalg.solve(Sa,ga)
branchA=dict(energy=ea,gradient=float(np.linalg.norm(ga)),matter_residual=float(np.linalg.norm(Ha@ya-eva[0]*ya)),matter_gap=float(eva[1]-eva[0]),schur_min=float(eig[0]),schur_max=float(eig[-1]),negative=int(sum(eig<-1e-9)),nearzero=int(sum(abs(eig)<=1e-9)),positive=int(sum(eig>1e-9)),nonbinary=int(sum(abs(np.sin(A.CT@la))>1e-6)),obs=A.obs(ya))
print('A',branchA,flush=True);np.savez(P/'candidate_A.npz',l=la,y=ya,S=Sa)
n=A.n;m=A.m;R=A.R;G=A.G;C=A.C;T=A.T;I=A.I;J=A.J;b=A.b;Cs=csr_matrix(C);Rs=csr_matrix(R);theta=A.theta0+T@l;Y=y.reshape(n,n); basep=abs(Y)**2;evs,vs=eigh(S);soft=vs[:,0];di=C[0]/np.linalg.norm(C[0]);kap=A.kap

def fields(theta,Y):
 u=np.exp(1j*theta);hval=-1j*b*u;h=csr_matrix((np.r_[hval,hval.conj()],(np.r_[I,J],np.r_[J,I])),shape=(n,n));pp=abs(Y)**2;q=pp.sum(1)-pp.sum(0);gp=G@q;V=A.res/2-gp[:,None]+gp[None,:];jp=2*b*np.real(u*np.sum(Y[J,:]*Y[I,:].conj(),axis=1));jm=2*b*np.real(u.conj()*np.sum(Y[:,J]*Y[:,I].conj(),axis=0));KY=h@Y+(h.T@Y.T).T;return q,V,jp,jm,KY

def rhs(t,z):
 th=z[:m].real;E=z[m:2*m].real;Y=z[2*m:].reshape(n,n);q,V,jp,jm,KY=fields(th,Y);return np.r_[E,-kap*(Cs.T@np.sin(Cs@th))-jp-jm,(-1j*(KY+V*Y)).ravel()]

def obs(z):
 th=z[:m].real;E=z[m:2*m].real;Y=z[2*m:].reshape(n,n);q,V,jp,jm,KY=fields(th,Y);p=abs(Y)**2;energy=.5*(E@E)+kap*np.sum(1-np.cos(Cs@th))+np.vdot(Y,KY).real+.5*(np.sum(p*A.res)-q@G@q);return np.array([energy,np.vdot(Y,Y).real,np.max(abs(Rs@E-q)),np.linalg.norm(T.T@(th-theta)),np.linalg.norm(p-basep),np.sum(p*A.DD),np.sum(p*A.D2)-np.sum(p*A.DD)**2,np.linalg.norm(T.T@E)])
q=(abs(Y)**2).sum(1)-(abs(Y)**2).sum(0);Ebase=R.T@G@q; runs=[]
for kind in ('soft_loop','diamond_momentum'):
 for sign in (-1,1):
  th=theta.copy(); EE=Ebase.copy()
  if kind=='soft_loop':th+=sign*1e-4*(T@soft)
  else:EE+=sign*1e-4*di
  z0=np.r_[th,EE,y].astype(complex);start=obs(z0)
  for tol in (1e-9,1e-11):
   sol=solve_ivp(rhs,(0,24),z0,method='DOP853',rtol=tol,atol=tol/100,t_eval=np.linspace(0,24,97));assert sol.success
   tr=np.array([obs(zz) for zz in sol.y.T]);rec=dict(kind=kind,sign=sign,tol=tol,nfev=sol.nfev,energy_drift=float(np.max(abs(tr[:,0]-start[0]))),norm_drift=float(np.max(abs(tr[:,1]-1))),gauss=float(tr[:,2].max()),max_loop=float(tr[:,3].max()),max_density_change=float(tr[:,4].max()),mean_range=[float(tr[:,5].min()),float(tr[:,5].max())],var_range=[float(tr[:,6].min()),float(tr[:,6].max())],max_transverse_momentum=float(tr[:,7].max()),energy_offset=float(start[0]-E),trace=tr.tolist());runs.append(rec);print('run',{k:v for k,v in rec.items() if k!='trace'},flush=True)
   (P/'replay_v029.json').write_text(json.dumps(dict(branchA=branchA,branchB_E=E,runs=runs),indent=2))
