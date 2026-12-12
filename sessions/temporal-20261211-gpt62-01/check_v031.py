import composite_v031 as A
import numpy as np,json
from pathlib import Path
from scipy.sparse import coo_matrix
P=Path(__file__).parent;n=A.n;i,j=np.triu_indices(n,1);D=len(i);idx=np.zeros((n,n),int);idx[i,j]=idx[j,i]=np.arange(D)
rows=[]
for f in ['composite_2_5_arch.npz','composite_0_6_arch.npz','composite_3_3_arch.npz']:
 z=np.load(P/f);Q=z['Q'];l=z['l'];c=z['z'];r,s=np.triu_indices(8,1);B=Q[i[:,None],r]*Q[j[:,None],s]-Q[i[:,None],s]*Q[j[:,None],r];Y=B@c.reshape(28,28)@B.conj().T;h,u=A.hfull(l);wrow=[];wcol=[];wval=[]
 for p,(a,b) in enumerate(zip(i,j)):
  for k in np.flatnonzero(h[:,a]):
   if k!=b:wrow.append(idx[k,b]);wcol.append(p);wval.append(h[k,a]*(1 if k<b else -1))
  for k in np.flatnonzero(h[:,b]):
   if a!=k:wrow.append(idx[a,k]);wcol.append(p);wval.append(h[k,b]*(1 if a<k else -1))
 H=coo_matrix((wval,(wrow,wcol)),shape=(D,D)).tocsr();assert np.max(abs((H-H.conj().T).data),initial=0)<1e-13
 HY=H@Y+(H.T@Y.T).T;selfv=(A.G[i,i]+A.G[j,j]+2*A.G[i,j])/2
 # chunk V and compute exact projected full amplitude without 4-slot dense Hamiltonian
 vp=0.;pp=abs(Y)**2;pn=pp.sum(1);mn=pp.sum(0);q=np.bincount(i,weights=pn-mn,minlength=n)+np.bincount(j,weights=pn-mn,minlength=n)
 for k in range(0,D,64):
  sl=slice(k,min(k+64,D));v=selfv[sl,None]+selfv[None,:]-A.G[i[sl,None],i[None,:]]-A.G[i[sl,None],j[None,:]]-A.G[j[sl,None],i[None,:]]-A.G[j[sl,None],j[None,:]];vp+=float(np.sum(pp[sl]*v));HY[sl]+=v*Y[sl]
 e=float(np.vdot(Y,HY).real);mag=A.kap*np.sum(1+np.cos(A.CT@l));res=float(np.linalg.norm(HY-e*Y));mask=(np.isin(i,A.W[0])&np.isin(j,A.W[6]))|(np.isin(j,A.W[0])&np.isin(i,A.W[6]));hard=float(pp[np.ix_(mask,mask)].sum());El=A.A.R.T@A.G@q
 row={'file':f,'energy':e+mag,'coulomb':vp,'mag':mag,'kinetic':e-vp,'full_matter_residual':res,'norm':float(pp.sum()),'charge_norm':float(np.linalg.norm(q)),'gauss_residual':float(np.max(abs(A.A.R@El-q))),'hard_endpoint_probability':hard};rows.append(row);print(row,flush=True)
 del Y,HY,pp,H
(P/'full_check_v031.json').write_text(json.dumps(rows,indent=2))
