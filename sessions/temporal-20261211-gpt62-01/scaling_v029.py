import os,sys,json,types,time
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from pathlib import Path
from scipy.sparse.linalg import LinearOperator,cg
from scipy.sparse import eye
P=Path(__file__).parent;src=Path(os.environ.get('SPH028_DIR','/mnt/data/sph028'));code=(src/'audit_v028.py').read_text();base=np.load(src/'candidate_v028.npz');results=[]
def mod(M):
 a=types.ModuleType('sph'+str(M));a.__file__=str(P/'audit_v028.py');exec(compile(code.replace('M=5; kap=.01',f'M={M}; kap=.01').replace('T.shape==(104,58)','T.shape==(m,m-n+1)'),a.__file__,'exec'),a.__dict__);return a
A5=mod(5);p5=A5.T@base['l'];lookup={(A5.s[i],A5.s[j]):p5[k] for k,(i,j,_) in enumerate(A5.edges)}
for M in (9,13):
 A=mod(M);sft=(M-5)//2;phase=np.array([lookup.get((tuple(x-sft for x in A.s[i]),tuple(x-sft for x in A.s[j])),0.) for i,j,_ in A.edges]);rng=np.random.default_rng(290493+M);z=rng.normal(size=A.T.shape[1]);starts=[('center_embed',A.T.T@phase),('random',5*z/np.linalg.norm(z))];out=[]
 for name,l in starts:
  last=None;calls=0
  def f(x):
   global last,calls
   E,g,last,*_=A.solve(x,last,1e-11);calls+=1
   if calls%30==0:print(M,name,calls,E,np.linalg.norm(g),flush=True)
   return E,g
  opt=A.minimize(f,l,method='L-BFGS-B',jac=True,options={'gtol':1e-8,'ftol':1e-13,'maxiter':200,'maxls':40,'maxcor':20});E,g,y,ev,H,u,gf=A.solve(opt.x,last,1e-12,k=2)
  out.append(dict(start=name,energy=float(E),grad=float(np.linalg.norm(g)),matter_residual=float(np.linalg.norm(H@y-ev[0]*y)),gap=float(ev[1]-ev[0]),success=bool(opt.success),calls=calls,nit=int(opt.nit),l=opt.x.tolist(),message=str(opt.message)));print('done',M,name,{k:v for k,v in out[-1].items() if k!='l'},flush=True)
 best=min(out,key=lambda r:r['energy']);l=np.array(best['l']);E,g,y,ev,H,u,gf=A.solve(l,tol=1e-12,k=2);e=ev[0];Y=y.reshape(A.n,A.n);W=np.empty((A.N,A.m),complex)
 for k,(i,j,_) in enumerate(A.edges):
  v=-1j*u[k];Q=np.zeros_like(Y);Q[i,:]+=v*Y[j,:];Q[j,:]+=v.conjugate()*Y[i,:];Q[:,j]+=Y[:,i]*v;Q[:,i]+=Y[:,j]*v.conjugate();W[:,k]=Q.ravel()
 gamma=Y@Y.conj().T+Y.conj().T@Y;diag=2*np.real(u*gamma[A.J,A.I]);Wp=W@A.T;Wp-=y[:,None]*(y.conj()@Wp)[None,:];del W; D=H-e*eye(A.N,format='csr');op=LinearOperator(D.shape,matvec=lambda v:D@v+y*np.vdot(y,v),dtype=complex);pre=LinearOperator(D.shape,matvec=lambda v:v/D.diagonal(),dtype=complex);sol=np.empty_like(Wp);res=[];info=[]
 for k in range(Wp.shape[1]):
  v,inf=cg(op,Wp[:,k],M=pre,rtol=1e-10,atol=1e-13,maxiter=2000);sol[:,k]=v;res.append(float(np.linalg.norm(op@v-Wp[:,k])));info.append(int(inf))
 Mloop=A.T.T@(diag[:,None]*A.T)-A.kap*A.CT.T@(np.cos(A.CT@l)[:,None]*A.CT);S=Mloop-2*np.real(Wp.conj().T@sol);S=(S+S.T)/2;se=np.linalg.eigvalsh(S);p=abs(Y)**2;hol=-np.exp(1j*A.CT@l);ref=np.array([A.ix[tuple(sorted(M+2-v for v in z))] for z in A.s]);pm=p.sum(0)@A.Wown;flat=A.solve(A.T.T@(-A.theta0))[0];pi=A.solve(np.zeros(A.T.shape[1]))[0]
 r=dict(M=M,n=A.n,links=A.m,loops=A.T.shape[1],pair=A.N,diamonds=len(A.C),starts=out,best=best['start'],energy=float(E),grad=float(np.linalg.norm(g)),eigen_residual=float(np.linalg.norm(H@y-e*y)),gap=float(ev[1]-e),pi=float(pi),flat=float(flat),schur_min=float(se[0]),schur_max=float(se[-1]),negative=int(sum(se<-1e-9)),nearzero=int(sum(abs(se)<=1e-9)),cg_residual=max(res),cg_failures=int(sum(x!=0 for x in info)),response_orth=float(np.max(abs(y.conj()@sol))),nonbinary=int(sum(abs(hol.imag)>1e-6)),obs=A.obs(y),marginal=pm.tolist(),reflection_density=float(np.linalg.norm(p-p[np.ix_(ref,ref)])),charge_norm=float(np.linalg.norm(p.sum(1)-p.sum(0))));results.append(r);(P/'scaling_v029.json').write_text(json.dumps(results,indent=2));np.savez(P/f'candidate_{M}.npz',l=l,y=y,S=S,T=A.T);print('RESULT',json.dumps({k:v for k,v in r.items() if k!='starts'}),flush=True)
