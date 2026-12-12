import audit_v028 as A
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.sparse import eye,bmat,csr_matrix
from pathlib import Path
import json
z=np.load(Path(__file__).with_name('candidate_v028.npz'));l=z['l'];E,g,y,ev,H,u,S,resid,proj,gf=A.hessian(l,z['y']);n=A.n;N=A.N;Y=y.reshape(n,n);D=H-ev[0]*eye(N,format='csr');W=np.empty((N,A.m),complex)
for k,(i,j,_) in enumerate(A.edges):
 v=-1j*u[k];Q=np.zeros_like(Y);Q[i,:]+=v*Y[j,:];Q[j,:]+=v.conjugate()*Y[i,:];Q[:,j]+=Y[:,i]*v;Q[:,i]+=Y[:,j]*v.conjugate();W[:,k]=Q.ravel()
W=W@A.T;W-=y[:,None]*(y.conj()@W)[None,:];gamma=Y@Y.conj().T+Y.conj().T@Y;diag=2*np.real(u*gamma[A.J,A.I]);M=A.T.T@(diag[:,None]*A.T)-A.kap*A.CT.T@(np.cos(A.CT@l)[:,None]*A.CT)
yc=csr_matrix(y[:,None]);from scipy.sparse.linalg import splu
B=bmat([[D,yc],[yc.conj().T,csr_matrix((1,1),dtype=complex)]],format='csc');sol=splu(B).solve(np.vstack([W,np.zeros((1,58),complex)]))[:N];beta=np.linalg.norm(sol,2);mS=np.linalg.eigvalsh(S)[0];dmin=ev[1]-ev[0];lower=min(2*dmin,mS,1)/(1+beta)**2
# Stabilize eliminated gauge/norm directions at unit curvature in padded operator: actual physical Hessian on orthogonal tangent unchanged.
def mat(x):
 w=x[:N]+1j*x[N:2*N];ell=x[2*N:];ph=y*np.vdot(y,w);ww=w-ph;z=2*(D@ww+W@ell)+ph;g=M@ell+2*np.real(W.conj().T@ww);return np.r_[z.real,z.imag,g]
O=LinearOperator((2*N+58,2*N+58),matvec=mat,dtype=float);e,v=eigsh(O,k=3,which='SA',tol=1e-10,v0=np.cos(np.arange(O.shape[0])+1));res=[np.linalg.norm(O@v[:,i]-e[i]*v[:,i]) for i in range(3)]; print('beta',beta,'lower (numerical ingredients)',lower,'full H smallest',e,'residuals',res)
out={'response_norm':float(beta),'congruence_lower_estimate':float(lower),'hessian_min_eigenvalues':e.tolist(),'hessian_residuals':list(map(float,res)),'padded_dim':O.shape[0],'physical_dim_with_p':2*(N-1)+116}
Path(__file__).with_name('hessian_v028.json').write_text(json.dumps(out,indent=2))
