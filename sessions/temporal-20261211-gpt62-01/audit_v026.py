import numpy as np
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.linalg import eigsh
from scipy.integrate import solve_ivp
from itertools import combinations
from pathlib import Path
import json

def graph(M):
 cells=[set(range(i,i+4)) for i in range(M)]
 S=sorted({s for t in cells for k in range(1,5) for s in combinations(sorted(t),k)},key=lambda x:(len(x),x)); n=len(S); ix={s:i for i,s in enumerate(S)}
 W=np.zeros((n,M)); edges=[]
 for j,s in enumerate(S):
  owners=[i for i,t in enumerate(cells) if set(s)<=t];W[j,owners]=1/len(owners)
  if len(s)>1:
   for k in range(len(s)):edges.append((ix[s[:k]+s[k+1:]],j,(-1)**k))
 I,J,b=np.array(edges).T;m=len(edges);R=np.zeros((n,m));R[I,np.arange(m)]=1;R[J,np.arange(m)]=-1
 adj=np.zeros((n,n));adj[I,J]=adj[J,I]=1;L=R@R.T;G=np.linalg.pinv(L,hermitian=True);res=np.diag(G)[:,None]+np.diag(G)[None,:]-2*G;res=np.maximum(res,0)
 C=[];ei={(i,j):k for k,(i,j,_) in enumerate(edges)}
 for k,t in enumerate(S):
  if len(t)<3:continue
  for q in combinations(t,len(t)-2):
   if not q:continue
   i=ix[q];mid=[ix[tuple(sorted(set(q)|{x}))] for x in t if x not in q];j,h=mid
   row=np.zeros(m);row[ei[i,j]]=row[ei[j,k]]=1;row[ei[i,h]]=row[ei[h,k]]=-1;C.append(row)
 C=np.array(C);assert np.max(abs(R@C.T))==0
 anchors=np.array([s[0] for s in S]); cuts=[np.count_nonzero((anchors[I]<=c)!=(anchors[J]<=c)) for c in range(M+2)];assert max(cuts)<=11 and np.max(abs(anchors[I]-anchors[J]))<=3 and adj.sum(1).max()<=6
 assert np.min(res-abs(anchors[:,None]-anchors[None,:])/33)>-1e-9
 ell=abs(np.arange(M)[:,None]-np.arange(M)[None,:]);D=W@ell@W.T;D2=W@(ell**2)@W.T;contact=W@W.T;tail=W@(ell>=3).astype(float)@W.T;center=W@np.arange(M);center2=W@(np.arange(M)**2);cm1=(center[:,None]+center[None,:])/2;cm2=(center2[:,None]+center2[None,:]+2*center[:,None]*center[None,:])/4
 return locals()

def obs(y,g):
 p=abs(y)**2;p=p/p.sum();d=float(np.sum(p*g['D']));cm=float(np.sum(p*g['cm1']));return dict(mean=d,var=float(np.sum(p*g['D2'])-d*d),contact=float(np.sum(p*g['contact'])),tail3=float(np.sum(p*g['tail'])),same_slot=float(np.trace(p)),center_variance=float(np.sum(p*g['cm2'])-cm*cm))

def frozen(M):
 g=graph(M);n=g['n'];A=csr_matrix(-g['adj']);K=kron(A,eye(n),format='csr')+kron(eye(n),A,format='csr');H=K+diags(g['res'].ravel()/2)
 e,v=eigsh(H,k=2,which='SA',tol=1e-11,v0=1+.01*np.cos(np.arange(n*n)+1));order=np.argsort(e);e=e[order];v=v[:,order];y=v[:,0].reshape(n,n);y*=np.sign(y.sum());r=np.linalg.norm(H@y.ravel()-e[0]*y.ravel());r2=np.linalg.norm(H@v[:,1]-e[1]*v[:,1]);ray=float(np.vdot(y.ravel(),H@y.ravel()).real/np.vdot(y,y).real);ev,u=np.linalg.eigh(-g['adj']);y0=np.outer(u[:,0],u[:,0])
 es,vs=eigsh(H,k=1,which='SA',tol=1e-11,v0=np.ones(n*n));assert abs(es[0]-e[0])<1e-8
 lock=np.eye(n)/np.sqrt(n);leak=float(np.linalg.norm((H@lock.ravel()).reshape(n,n)-np.diag(np.diag((H@lock.ravel()).reshape(n,n)))))
 out=dict(cells=M,n=n,links=g['m'],diamonds=len(g['C']),wedge=n*(n-1)//2,four_slot=(n*(n-1)//2)**2,max_cut=int(max(g['cuts'])),energy_upper=ray,eigenvalues=e.tolist(),residuals=[float(r),float(r2)],gap=float(e[1]-e[0]),replay_delta=float(abs(es[0]-e[0])),ground=obs(y,g),uncorrected=obs(y0,g),uncorrected_energy=float(2*ev[0]),locked=obs(lock,g),locked_energy=0,locked_leak=leak,coulomb=float(np.sum(abs(y)**2*g['res']/2)),min_amplitude=float(y.min()))
 return out,g,y

def active(g,y):
 n,m=g['n'],g['m'];I,J,b,R,C,G,res=[g[k] for k in ['I','J','b','R','C','G','res']];kap=.01;a=1;Cs=csr_matrix(C);Rs=csr_matrix(R);theta0=-b*np.pi/2
 def fields(theta,Y):
  U=np.exp(1j*theta);hval=-1j*b*U;h=csr_matrix((np.r_[hval,hval.conj()],(np.r_[I,J],np.r_[J,I])),shape=(n,n));pp=abs(Y)**2;q=pp.sum(1)-pp.sum(0);gp=G@q;V=a*(res/2-gp[:,None]+gp[None,:])
  jp=2*b*np.real(U*np.sum(Y[J,:]*Y[I,:].conj(),axis=1));jm=2*b*np.real(U.conj()*np.sum(Y[:,J]*Y[:,I].conj(),axis=0));KY=h@Y+(h.T@Y.T).T
  return q,V,jp,jm,KY
 def rhs(t,z):
  theta=z[:m].real;E=z[m:2*m].real;Y=z[2*m:].reshape(n,n);q,V,jp,jm,KY=fields(theta,Y);return np.r_[a*E,-kap*(Cs.T@np.sin(Cs@theta))-jp-jm,(-1j*(KY+V*Y)).ravel()]
 def o(z):
  theta=z[:m].real;E=z[m:2*m].real;Y=z[2*m:].reshape(n,n);q,V,jp,jm,KY=fields(theta,Y);energy=a/2*np.dot(E,E)+kap*np.sum(1-np.cos(Cs@theta))+np.vdot(Y,KY).real+a/2*(np.sum(abs(Y)**2*res)-q@G@q);return dict(energy=float(energy),norm=float(np.vdot(Y,Y).real),gauss=float(np.max(abs(Rs@E-q))),link_change=float(np.linalg.norm(theta-theta0)),**obs(Y,g))
 z=np.r_[theta0,np.zeros(m),y.ravel()].astype(complex);dz=rhs(0,z);zdy=dz[2*m:];yf=y.ravel();resid=float(np.linalg.norm(zdy-yf*np.vdot(yf,zdy)));stat=dict(link=float(np.linalg.norm(dz[:2*m])),matter_relative=resid,**o(z)); runs=[]
 for sign in [-1,1]:
  z0=z.copy();z0[m:2*m]=sign*.01*C[0]/np.linalg.norm(C[0]);start=o(z0)
  for tol in [1e-9,1e-11]:
   sol=solve_ivp(rhs,(0,8),z0,method='DOP853',rtol=tol,atol=tol/100,t_eval=np.linspace(0,8,65));assert sol.success
   tr=[o(q) for q in sol.y.T];runs.append(dict(sign=sign,tol=tol,nfev=sol.nfev,energy_drift=max(abs(q['energy']-start['energy']) for q in tr),norm_drift=max(abs(q['norm']-1) for q in tr),gauss_max=max(q['gauss'] for q in tr),link_change_max=max(q['link_change'] for q in tr),mean_min=min(q['mean'] for q in tr),mean_max=max(q['mean'] for q in tr),var_min=min(q['var'] for q in tr),var_max=max(q['var'] for q in tr),final=tr[-1]))
 return dict(kappa=kap,stationary=stat,runs=runs)

if __name__=='__main__':
 rows=[];active_result=None
 for M in [5,9,13,21]:
  r,g,y=frozen(M);rows.append(r);print(json.dumps(r),flush=True)
  if M==5:active_result=active(g,y);print('ACTIVE',json.dumps(active_result),flush=True)
 out=dict(frozen=rows,active=active_result);Path(__file__).with_name('results_v026.json').write_text(json.dumps(out,indent=2)+'\n')
