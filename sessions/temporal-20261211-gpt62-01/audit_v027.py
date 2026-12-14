import numpy as np
from scipy.linalg import eigh, null_space, eigvalsh
from scipy.sparse import csr_matrix, kron, eye, diags
from scipy.sparse.linalg import eigsh
from scipy.integrate import solve_ivp
from itertools import combinations
import json
from pathlib import Path

def setup():
 M=5; cells=[set(range(i,i+4)) for i in range(M)]
 s=sorted({q for t in cells for k in range(1,5) for q in combinations(sorted(t),k)},key=lambda q:(len(q),q)); n=len(s); ix={q:i for i,q in enumerate(s)}
 edges=[(ix[q[:k]+q[k+1:]],j,(-1)**k) for j,q in enumerate(s) if len(q)>1 for k in range(len(q))]; I,J,b=np.array(edges).T;m=len(edges)
 R=np.zeros((n,m));R[I,np.arange(m)]=1;R[J,np.arange(m)]=-1;adj=np.zeros((n,n));adj[I,J]=adj[J,I]=1;G=np.linalg.pinv(R@R.T,hermitian=True);res=np.diag(G)[:,None]+np.diag(G)[None,:]-2*G;res=np.maximum(res,0)
 C=[];ei={(i,j):k for k,(i,j,_) in enumerate(edges)}
 for k,t in enumerate(s):
  if len(t)<3:continue
  for q in combinations(t,len(t)-2):
   if not q:continue
   i=ix[q];j,h=[ix[tuple(sorted(set(q)|{x}))] for x in t if x not in q];row=np.zeros(m);row[ei[i,j]]=row[ei[j,k]]=1;row[ei[i,h]]=row[ei[h,k]]=-1;C.append(row)
 C=np.array(C);assert np.max(abs(R@C.T))==0;T=null_space(R);assert T.shape==(104,58)
 A=csr_matrix(-adj);H=kron(A,eye(n),format='csr')+kron(eye(n),A,format='csr')+diags(res.ravel()/2);e,v=eigsh(H,k=1,which='SA',v0=np.ones(n*n),tol=1e-13);e=e[0];y=v[:,0];y*=np.sign(y.sum());Y=y.reshape(n,n)
 assert np.max(abs(Y-Y.T))<1e-10
 W=np.zeros((n*n,m));diag=[]
 for k,(i,j,_) in enumerate(edges):
  B=np.zeros((n,n));B[i,j]=-1;B[j,i]=1;W[:,k]=(B@Y+Y@B).ravel();diag.append(2*(Y[i]@Y[j]+Y[:,i]@Y[:,j]))
 Mmat=np.diag(diag); Mmag=C.T@C
 sym=[];anti=[]
 for i in range(n):
  z=np.zeros(n*n);z[i*n+i]=1;sym.append(z)
  for j in range(i+1,n):
   z=np.zeros(n*n);z[i*n+j]=1/np.sqrt(2);z[j*n+i]=1/np.sqrt(2);sym.append(z);z=z.copy();z[j*n+i]*=-1;anti.append(z)
 S=np.array(sym).T;Q=np.array(anti).T; ds,vs=eigh(S.T@(H@S));da,va=eigh(Q.T@(H@Q));ds=ds-e;da=da-e
 assert ds[1]>0 and da[0]>0
 sym_res=np.linalg.norm(H@(S@vs)-(S@vs)*(ds+e),axis=0).max();anti_res=np.linalg.norm(H@(Q@va)-(Q@va)*(da+e),axis=0).max()
 U=Q@va;Wq=U.T@W@T;assert np.max(abs(S.T@W))<1e-10
 D=da;Cloop=T.T@Mmag@T;Mloop=T.T@Mmat@T;S0=Mloop-2*(Wq.T/D)@Wq
 g=R.T
 gauge=np.array([((np.eye(n)[i,:,None]-np.eye(n)[i,None,:])*Y).ravel() for i in range(n)]).T
 assert np.max(abs((H@gauge)-e*gauge+W@g))<1e-10
 gauge_res=float(np.max(abs((H@gauge)-e*gauge+W@g)))
 gauge_link_res=float(np.max(abs(Mmat@g+2*W.T@gauge)))
 print('setup',n,m,len(C),e,ds[1],da[0],gauge_res,gauge_link_res,flush=True)
 rng=np.random.default_rng(270493);fd=[]
 def energy(l,x,z,kappa):
  theta=T@l; Z=(y+x+1j*z);Z/=np.linalg.norm(Z); Z=Z.reshape(n,n);hh=np.zeros((n,n),complex);hh[I,J]=-np.exp(1j*theta);hh[J,I]=hh[I,J].conj();return np.vdot(Z,hh@Z+Z@hh).real+np.sum(abs(Z)**2*res/2)+kappa*np.sum(1+np.cos(C@theta))
 for k in range(6):
  l=rng.normal(size=58);x=rng.normal(size=n*n);z=rng.normal(size=n*n);x-=y*(y@x);z-=y*(y@z);scale=np.sqrt(l@l+x@x+z@z);l/=scale;x/=scale;z/=scale
  ana=l@(Mloop-.01*Cloop)@l+2*x@(H@x-e*x)+2*z@(H@z-e*z)+4*z@W@T@l
  errs=[]
  for step in (1e-2,1e-3,1e-4):
   num=(energy(step*l,step*x,step*z,.01)+energy(-step*l,-step*x,-step*z,.01)-2*energy(l*0,x*0,z*0,.01))/step**2;errs.append(float(abs(num-ana)))
  fd.append(errs)
 out={'n':n,'links':m,'diamonds':len(C),'loopdim':58,'matter_tangent':n*n-1,'phase_energy':float(e),'ground_residual':float(np.linalg.norm(H@y-e*y)),'gap_sym':float(ds[1]),'gap_anti':float(da[0]),'gauge_res':gauge_res,'gauge_link_res':gauge_link_res,'eig_res_sym':float(sym_res),'eig_res_anti':float(anti_res),'mag_min':float(eigvalsh(Cloop)[0]),'mag_max':float(eigvalsh(Cloop)[-1]),'mag_rank':int(np.linalg.matrix_rank(Cloop)), 'thresholds':eigh(S0,Cloop,eigvals_only=True).tolist(),'fd_abs_errors':fd,'cases':[]}
 for kap in (0,.01):
  M=Mloop-kap*Cloop;sch=S0-kap*Cloop; se,svec=eigh(sch);mat=np.block([[np.diag(D**2),np.sqrt(2*D)[:,None]*Wq],[(np.sqrt(2*D)[:,None]*Wq).T,M]])
  fre,fv=eigh(mat); fres=float(np.max(np.linalg.norm(mat@fv-fv*fre,axis=0)))
  hess=np.block([[2*np.diag(D),2*Wq],[2*Wq.T,M]]);he=eigvalsh(hess)
  q={'kappa':kap,'schur_eigs':se.tolist(),'squared_frequency_eigs':fre.tolist(),'symmetric_decoupled_squared_freqs':(ds[1:]**2).tolist(),'coupled_hessian_eigs':he.tolist(),'schur_inertia':[int(sum(se< -1e-9)),int(sum(abs(se)<=1e-9)),int(sum(se>1e-9))],'negative_freqs':int(sum(fre< -1e-9)),'min_squared_freq':float(min(fre[0],ds[1]**2)),'min_hessian':float(min(he[0],2*ds[1],1)),'frequency_residual':fres,'growth_rate':float(np.sqrt(max(0,-fre[0])))}
  if kap==.01:
   gamma=q['growth_rate'];mode=fv[:,0];zmode=U@(np.sqrt(D/2)*mode[:len(D)]);lmode=mode[len(D):];xmode=-gamma*U@((np.sqrt(D/2)*mode[:len(D)])/D);pmode=gamma*lmode
   scale=np.sqrt(zmode@zmode+xmode@xmode+lmode@lmode+pmode@pmode); zmode/=scale;xmode/=scale;lmode/=scale;pmode/=scale
   q['mode_residual']=float(np.linalg.norm(mat@mode-fre[0]*mode));q['growth_initial_linear_residual']=float(np.linalg.norm((H@xmode-e*xmode)+gamma*zmode))
   theta0=-b*np.pi/2;Cs=csr_matrix(C);Rs=csr_matrix(R)
   def fields(theta,Y):
    uu=np.exp(1j*theta);hv=-1j*b*uu;hh=csr_matrix((np.r_[hv,hv.conj()],(np.r_[I,J],np.r_[J,I])),shape=(n,n));pp=abs(Y)**2;charge=pp.sum(1)-pp.sum(0);gp=G@charge;V=res/2-gp[:,None]+gp[None,:];jp=2*b*np.real(uu*np.sum(Y[J,:]*Y[I,:].conj(),axis=1));jm=2*b*np.real(uu.conj()*np.sum(Y[:,J]*Y[:,I].conj(),axis=0));KY=hh@Y+(hh.T@Y.T).T
    return charge,V,jp,jm,KY
   def rhs(t,Z):
    theta=Z[:m].real;E=Z[m:2*m].real;Y=Z[2*m:].reshape(n,n);charge,V,jp,jm,KY=fields(theta,Y);return np.r_[E,-kap*(Cs.T@np.sin(Cs@theta))-jp-jm,(-1j*(KY+V*Y)).ravel()]
   def observe(Z):
    theta=Z[:m].real;E=Z[m:2*m].real;Y=Z[2*m:].reshape(n,n);charge,V,jp,jm,KY=fields(theta,Y);p=abs(Y)**2;energy=.5*(E@E)+kap*np.sum(1-np.cos(Cs@theta))+np.vdot(Y,KY).real+.5*(np.sum(p*res)-charge@G@charge);d=T.T@(theta-theta0);return [float(energy),float(np.vdot(Y,Y).real),float(np.max(abs(Rs@E-charge))),float(np.linalg.norm(d)),float(abs(lmode@d)/np.linalg.norm(lmode)),float(np.sqrt(max(0,1-abs(np.vdot(y,Y.ravel()))**2)))]
   runs=[]
   for sign in (-1,1):
    amp=sign*1e-4;Y=(y+amp*(xmode+1j*zmode));Y/=np.linalg.norm(Y);Y=Y.reshape(n,n);charge=(abs(Y)**2).sum(1)-(abs(Y)**2).sum(0);E=T@(amp*pmode)+R.T@(G@charge);theta=theta0+T@(amp*lmode);Z=np.r_[theta,E,Y.ravel()].astype(complex);base=observe(Z)
    for tol in (1e-9,1e-11):
     sol=solve_ivp(rhs,(0,24),Z,method='DOP853',rtol=tol,atol=tol/100,t_eval=np.linspace(0,24,49));assert sol.success
     tr=np.array([observe(zz) for zz in sol.y.T]);growth=np.log(tr[-1,4]/tr[0,4])/24
     runs.append({'sign':sign,'tol':tol,'initial':base,'final':tr[-1].tolist(),'energy_drift':float(np.max(abs(tr[:,0]-base[0]))),'norm_drift':float(np.max(abs(tr[:,1]-1))),'gauss_max':float(np.max(tr[:,2])),'growth_fit_endpoint':float(growth),'amplification':float(tr[-1,4]/tr[0,4]),'trace':tr.tolist()})
   q['unstable_mode_runs']=runs
   print('active',[(r['sign'],r['tol'],r['amplification'],r['growth_fit_endpoint'],r['gauss_max']) for r in runs],flush=True)
  out['cases'].append(q);print('case',kap, 'schur',se[0],se[-1],q['schur_inertia'],'minfreq',fre[0],'growth',q['growth_rate'],'hess',q['min_hessian'],flush=True)
 print('threshold',out['thresholds'][:3], 'fd',fd,flush=True)
 Path(__file__).with_name('results_v027.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':setup()
