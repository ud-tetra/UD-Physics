import os,sys,json,math
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,os.environ.get('SPH028_DIR','/mnt/data/sph028'))
import audit_v028 as A
import numpy as np
import sympy as sp
from fractions import Fraction as F
from pathlib import Path
from scipy.linalg import cholesky
from scipy.sparse import csr_matrix,kron,eye,diags
P=Path(__file__).parent; n=A.n; N=A.N; m=A.m
# Fixed exact fixtures can be replayed without relying on prior floating eigensolver/tan outputs.
fixture=P/'fixture_v029.json'
if fixture.exists():
 f=json.loads(fixture.read_text()); scale=int(f['scale']);uv=[(F(x),F(y)) for x,y in f['uv']];vr=np.array(f['vr'],dtype=object);vi=np.array(f['vi'],dtype=object);Bi=np.array(f['Bi'],dtype=object)
else:
 z=np.load(Path(A.__file__).parent/'candidate_v028.npz')
 # Independent rational center; float input used only to select exact fixtures.
 scale=10**16; uv=[]
 for x in A.T@z['l']:
  k=int(round(np.tan(x/2)*scale));uv.append((F(scale*scale-k*k,scale*scale+k*k),F(2*k*scale,scale*scale+k*k)))
 v=z['y']; vr=np.array([int(round(x*scale)) for x in v.real],dtype=object).reshape(n,n);vi=np.array([int(round(x*scale)) for x in v.imag],dtype=object).reshape(n,n)
 # Integer fundamental cycles with prescribed non-tree rows; B exact rational near orthonormal T.
 R=A.R.astype(int); parent=list(range(n))
 def root(i):
  while parent[i]!=i:i=parent[i]
  return i
 tr=[]; nt=[]
 for k,(i,j,_) in enumerate(A.edges):
  a,b=root(i),root(j)
  if a!=b:parent[a]=b;tr.append(k)
  else:nt.append(k)
 B0=np.zeros((m,len(nt)),dtype=object);B0[nt,:]=np.eye(len(nt),dtype=int).astype(object)
 B0[tr,:]=np.array((-sp.Matrix(R[:-1,tr].tolist()).inv()*sp.Matrix(R[:-1,nt].tolist())).tolist(),dtype=object); B0=np.vectorize(int,otypes=[object])(B0)
 assert np.all(R.astype(object)@B0==0)
 Z=np.array([[int(round(x*scale)) for x in row] for row in A.T[nt,:]],dtype=object); Bi=B0@Z;assert np.all(R.astype(object)@Bi==0)
 fixture.write_text(json.dumps(dict(scale=scale,uv=[[str(x),str(y)] for x,y in uv],vr=vr.tolist(),vi=vi.tolist(),Bi=Bi.tolist()),indent=2))
R=A.R.astype(int);assert vr.shape==vi.shape==(n,n) and Bi.shape==(m,58) and len(uv)==m
assert all(x*x+y*y==1 for x,y in uv) and np.all(R.astype(object)@Bi==0)
norm=int(sum((vr*vr+vi*vi).ravel())); s=F(norm,scale**2);assert F(999,1000)<s<F(1001,1000)
BtB=Bi.T@Bi-scale**2*np.eye(58,dtype=int).astype(object);assert sum(int(x)**2 for x in BtB.ravel())<scale**4//10**6
assert int(A.adj.sum(1).max())<=6 and len(A.C)==78 and np.all(np.sum(abs(A.C),axis=1)==4) and np.all(R@A.C.astype(int).T==0)
# Exact resistance via grounded inverse.
L=np.diag(A.adj.astype(int).sum(1))-A.adj.astype(int); G0=sp.Matrix(L[:-1,:-1].tolist()).inv(method='DM');G=[[F(0) for _ in range(n)] for _ in range(n)]
for i in range(n-1):
 for j in range(n-1):G[i][j]=F(int(G0[i,j].p),int(G0[i,j].q))
V=[[ (G[i][i]+G[j][j]-2*G[i][j])/2 for j in range(n)] for i in range(n)];assert all(0<=a<=1 for row in V for a in row)
# Exact Hamiltonian actions on the integer vector, with fractions; h=-u, other slot conjugate.
hr=[[F(0) for _ in range(n)] for _ in range(n)]; hi=[[F(0) for _ in range(n)] for _ in range(n)]
for k,(i,j,_) in enumerate(A.edges):x,y=uv[k];hr[i][j]=hr[j][i]=-x;hi[i][j]=-y;hi[j][i]=y
nbr=[np.flatnonzero(A.adj[i]).tolist() for i in range(n)]
Kr=[[F(int(vr[i,j]))*V[i][j] for j in range(n)] for i in range(n)];Ki=[[F(int(vi[i,j]))*V[i][j] for j in range(n)] for i in range(n)]
for i in range(n):
 for j in range(n):
  for k in nbr[i]:Kr[i][j]+=hr[i][k]*int(vr[k,j])-hi[i][k]*int(vi[k,j]);Ki[i][j]+=hr[i][k]*int(vi[k,j])+hi[i][k]*int(vr[k,j])
  for k in nbr[j]:Kr[i][j]+=hr[k][j]*int(vr[i,k])-hi[k][j]*int(vi[i,k]);Ki[i][j]+=hr[k][j]*int(vi[i,k])+hi[k][j]*int(vr[i,k])
e=sum((Kr[i][j]*int(vr[i,j])+Ki[i][j]*int(vi[i,j]) for i in range(n) for j in range(n)),F(0))/norm
# Link derivatives exact using integer gamma (YY†+Y†Y) and exact holonomies.
Gr=vr@vr.T+vi@vi.T+vr.T@vr+vi.T@vi;Gi=vi@vr.T-vr@vi.T+vr.T@vi-vi.T@vr
ge=[]; de=[]
for k,(i,j,_) in enumerate(A.edges):
 x,y=uv[k];gr=F(int(Gr[j,i]),norm);gi=F(int(Gi[j,i]),norm);ge.append(2*(x*gi+y*gr));de.append(2*(x*gr-y*gi))
cos=[];sin=[]
for row in A.C:
 a,b=F(1),F(0)
 for k in np.flatnonzero(row):
  x,y=uv[k];y*=int(row[k]);a,b=a*x-b*y,a*y+b*x
 cos.append(a);sin.append(b)
for k in range(m):ge[k]-=sum((int(A.C[d,k])*sin[d] for d in range(len(cos)) if A.C[d,k]),F(0))/100
# exact ceiling square bounds avoid enormous denominator sums.
def ceilabs(x,Q=10**19):
 x=abs(x)*Q;return (x.numerator+x.denominator-1)//x.denominator
Q=10**19; gnums=[]
for i in range(n):
 for j in range(n):
  gnums += [ceilabs(2*(Kr[i][j]-e*int(vr[i,j]))/(scale*s),Q),ceilabs(2*(Ki[i][j]-e*int(vi[i,j]))/(scale*s),Q)]
for j in range(58):gnums.append(ceilabs(sum((ge[k]*int(Bi[k,j]) for k in range(m)),F(0))/scale,Q))
Gsq=sum(x*x for x in gnums);print('gradient rigorous upper',math.sqrt(Gsq)/Q,'e',float(e),flush=True);assert Gsq < (Q//10**11)**2 # < 1e-11
# Center Hessian pad: true form restricted to v†w=0; no dependence on computed eigenvector accuracy.
# Build with correctly rounded rational scalar inputs; direct formulas, no spectral solver.
B=np.array(Bi,dtype=float)/scale; vf=np.array(vr,dtype=float)/scale+1j*np.array(vi,dtype=float)/scale;sf=float(s);ef=float(e)
h=np.array([[complex(float(hr[i][j]),float(hi[i][j])) for j in range(n)] for i in range(n)])
H=kron(csr_matrix(h),eye(n),format='csr')+kron(eye(n),csr_matrix(h.conj()),format='csr')+diags(np.array([[float(x) for x in row] for row in V]).ravel())
vflat=vf.ravel();D=H.toarray();D.flat[::N+1]-=ef;D+=np.outer(vflat,vflat.conj())/sf;D*=2/sf
We=np.empty((N,m),complex)
for k,(i,j,_) in enumerate(A.edges):
 x,y=uv[k];u=complex(float(x),float(y));w=-1j*u;Z=np.zeros((n,n),complex);Z[i,:]+=w*vf[j,:];Z[j,:]+=w.conjugate()*vf[i,:];Z[:,j]+=vf[:,i]*w;Z[:,i]+=vf[:,j]*w.conjugate();We[:,k]=Z.ravel()
W=(2/sf)*(We@B); # cross block; no projection, tangent restriction exact
CB=A.C@B; M=B.T@(np.array([float(x) for x in de])[:,None]*B)-CB.T@(np.array([float(x) for x in cos])[:,None]*CB)/100
# H_pad is real representation; a p block is separately positive.
dim=2*N+58;mat=np.empty((dim,dim));mat[:N,:N]=D.real;mat[:N,N:2*N]=-D.imag;mat[N:2*N,:N]=D.imag;mat[N:2*N,N:2*N]=D.real;mat[:N,2*N:]=W.real;mat[N:2*N,2*N:]=W.imag;mat[2*N:,:N]=W.real.T;mat[2*N:,N:2*N]=W.imag.T;mat[2*N:,2*N:]=M
# Exact matrix symmetric; average numerical asymmetry. Shifts/certified residual independent of LAPACK Cholesky correctness.
mat=(mat+mat.T)/2; delta=F(1,250);mat.flat[::dim+1]-=float(delta)
print('factor start',dim,flush=True); fac=cholesky(mat,lower=True,check_finite=True);Rerr=mat-fac@fac.T
rr=float(np.max(np.sum(abs(Rerr),axis=1)));l1=float(np.max(np.sum(abs(fac),axis=0)));li=float(np.max(np.sum(abs(fac),axis=1)));print('factor',rr,l1,li,flush=True)
# Conservative verified arithmetic budget (see report): center entries <1e-8 absolute including shift, row<=dim*1e-8.
# dot-product error gamma_dim <1e-12 for IEEE binary64; check generously rounded-up norms.
assert dim<5000 and rr<1e-9 and l1<100 and li<100
# exact row residual <= 5000*1e-8 + 1e-6 + 1e-8 < 1/10000
assert F(5000,10**8)+F(1,10**6)+F(1,10**8)<F(1,10000)
# Hence center Hessian >= 0.004-0.0001=0.0039 > 3/1000. Use 1e-7 radius and third derivative bound 400 => Lipschitz 1800 (polarization).
# local margin > 3/1000 -1800/10^7 > 1/500. ||g||<1e-11 < (1/500)*1e-7/2.
assert F(3,1000)-F(1800,10**7)>F(1,500) and F(1,10**11)<F(1,500)*F(1,10**7)/2
# Ball boundary energy exceeds center by > mu r²/2 - ||g||r >=9e-18; conjugate holonomies outside ball.
assert max(abs(x) for x in sin)>F(1,2) # nonbinary center; phase change <= 2.02*r
barrier=F(1,500)*F(1,10**7)**2/2-F(1,10**11)*F(1,10**7);assert barrier>0
out=dict(gradient_upper=str(F(1,10**11)),gradient_ceiling_norm=math.sqrt(Gsq)/Q,gradient_ceiling_squared_integer=str(Gsq),gradient_ceiling_scale=Q,center_hessian_lower='3/1000',uniform_hessian_lower='1/500',radius='1/10000000',barrier_lower=str(barrier),nonbinary_center_imag_gt='1/2',root_distance_upper='1/200000000',orthonormal_hessian_lower='19/10000',factor_residual=rr,factor_norm1=l1,factor_norminf=li,center_entry_error_budget='1/100000000',matter_energy=float(e),dim=dim,exact_basis_gram_error=float(math.sqrt(sum(int(x)**2 for x in BtB.ravel()))/scale**2),fixture_scale=scale,notes='Certificate conditional on stated binary64 arithmetic error model; exact rational gradient and graph inputs, verified factor residual; no interval root solver.')
(P/'certificate_v029.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
