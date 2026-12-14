import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np, scipy.linalg as la, json, sys
from pathlib import Path
from itertools import permutations,combinations,product
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
P=Path(__file__).parent
# simplex translation types: translate coordinatewise minimum to zero, lexicographic vertices
origin=np.zeros(3,int);tet=[]
for perm in permutations(range(3)):
 q=[origin.copy()];v=origin.copy()
 for k in perm:v=v.copy();v[k]+=1;q.append(v)
 tet.append(q)
def normalize(v):
 a=np.array(v);z=a.min(axis=0);return tuple(map(tuple,sorted(map(tuple,a-z)))),tuple(z)
types=sorted({normalize(s)[0] for t in tet for k in range(1,5) for s in combinations(t,k)},key=lambda x:(len(x),x));idx={t:i for i,t in enumerate(types)};m=len(types);assert m==26
edges=[]
for b,t in enumerate(types):
 if len(t)>1:
  for k in range(len(t)):
   q,delta=normalize(t[:k]+t[k+1:]);a=idx[q];edges.append((b,a,delta));edges.append((a,b,tuple(-v for v in delta)))
assert len(set(edges))==len(edges)
deg=np.bincount([a for a,b,d in edges],minlength=m);assert sum(deg)==2*74 # 7 edges*2+12 faces*3+6 tet*4=74? check
def run(L):
 shape=(L,L,L);R=L**3;rs=np.array(list(product(range(L),repeat=3)));Gk=np.zeros(shape+(m,m),complex);maxres=0.
 for k in rs:
  B=np.diag(deg.astype(complex));ph=2*np.pi*k/L
  for a,b,d in edges:B[a,b]-=np.exp(1j*np.dot(ph,d))
  e,U=la.eigh(B);keep=e>1e-10;assert keep.sum()==m-(1 if np.all(k==0) else 0);Gi=(U[:,keep]/e[keep])@U[:,keep].conj().T;Gk[tuple(k)]=Gi;maxres=max(maxres,float(np.max(abs(B@Gi-U[:,keep]@U[:,keep].conj().T))))
 gr=np.fft.fftn(Gk,axes=(0,1,2))/R;assert np.max(abs(gr.imag))<1e-10;gr=gr.real.reshape(R,m,m);d0=np.diag(gr[0]);V=(d0[None,:,None]+d0[None,None,:]-2*gr)/2;assert V.min()>-1e-10;V=np.maximum(V,0.)
 # coordinate (r,a,b), with first anchor 0 and second at r
 grid=np.arange(R*m*m).reshape(R,m,m);rows=[];cols=[]
 for a,b,d in edges:
  rr=np.ravel_multi_index(((rs-np.array(d))%L).T,shape);rows.append(grid[:,a,:].ravel());cols.append(grid[rr,b,:].ravel());rr=np.ravel_multi_index(((rs+np.array(d))%L).T,shape);rows.append(grid[:,:,a].ravel());cols.append(grid[rr,:,b].ravel())
 row=np.concatenate(rows);col=np.concatenate(cols);K=coo_matrix((-np.ones(len(row)),(row,col)),shape=(grid.size,grid.size)).tocsr();assert (K-K.T).nnz==0;assert np.array_equal(-np.asarray(K.sum(1)).ravel().reshape(R,m,m)[0],deg[:,None]+deg[None,:]);del row,col,rows,cols
 dist=np.max(np.minimum(rs,L-rs),axis=1);ds=np.broadcast_to(dist[:,None,None],grid.shape).ravel();ids=np.flatnonzero(ds>=2);esc=K[ids][:,ids];v=V.ravel();out={'L':L,'tetra':6*R,'n':m*R,'full_pair':(m*R)**2,'reduced_pair':grid.size,'escape_dim':len(ids),'bloch_residual':maxres,'resistance_min':float(2*v.min()),'resistance_max':float(2*v.max()),'resistance_by_d':[{'d':int(x),'mean':float(2*v[ds==x].mean()),'max':float(2*v[ds==x].max()),'min':float(2*v[ds==x].min())} for x in np.unique(ds)],'cases':[]}
 for a in [0,1]:
  H=K+diags(a*v);He=esc+diags(a*v[ids]);e,y=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(grid.size));ee,ye=eigsh(He,k=1,which='SA',tol=1e-10,v0=np.ones(len(ids)));y=y[:,0];ye=ye[:,0];p=abs(y)**2;mean=float(p@ds);var=float(p@(ds**2)-mean*mean);o=dict(a=a,E=float(e[0]),Eescape=float(ee[0]),gap=float(ee[0]-e[0]),residual=float(np.linalg.norm(H@y-e[0]*y)),escapeResidual=float(np.linalg.norm(He@ye-ee[0]*ye)),mean=mean,var=var,rms=float(np.sqrt(p@(ds**2))),escapeProb=float(p[ids].sum()),same_slot=float(np.sum(p.reshape(R,m,m)[0].diagonal())));out['cases'].append(o);print(L,o,flush=True);np.savez_compressed(P/f'torus_{L}_a{a}.npz',y=y,ye=ye,resistance=2*v,escape_ids=ids)
 out['addedGap']=out['cases'][1]['gap']-out['cases'][0]['gap'];(P/f'torus_{L}.json').write_text(json.dumps(out,indent=2));print('RESULT',json.dumps(out),flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
