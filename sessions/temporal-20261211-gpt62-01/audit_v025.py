import numpy as np
import sympy as sy
from itertools import combinations
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
import json
from pathlib import Path

def run(M):
    cells=[set(range(i,i+4)) for i in range(M)]
    S=sorted({s for t in cells for k in range(1,5) for s in combinations(sorted(t),k)}, key=lambda x:(len(x),x)); n=len(S); ix={s:i for i,s in enumerate(S)}
    edges=[]; W=np.zeros((n,M))
    for i,s in enumerate(S):
        owners=[j for j,t in enumerate(cells) if set(s)<=t];W[i,owners]=1/len(owners)
        for k in range(len(s)):
            if len(s)>1:edges.append((ix[s[:k]+s[k+1:]],i))
    J=np.zeros((n,n),dtype=int)
    for i,j in edges:J[i,j]=J[j,i]=1
    L=np.diag(J.sum(1))-J; G=np.linalg.pinv(L,hermitian=True)
    ids=[ix[tuple(range(4))],ix[(0,1,2)],ix[tuple(range(M-1,M+3))],ix[tuple(range(M,M+3))]]
    assert np.allclose(W[ids],[np.eye(M)[0],np.eye(M)[0],np.eye(M)[-1],np.eye(M)[-1]])
    a,b,c,d=ids
    def exact(q):
        q=sy.Matrix(q.tolist()); x=sy.Matrix(L[:-1,:-1].tolist()).inv(method='DM')*q[:-1,0];return sy.factor((q[:-1,0].T*x)[0]/4)
    eye=np.eye(n,dtype=int); en=exact(eye[a]+eye[b]-eye[c]-eye[d]); ef=exact(eye[a]+eye[c]-eye[b]-eye[d]);assert en>ef
    pairs=list(combinations(range(n),2)); I,Jj=np.array(pairs).T; N=len(pairs); pi={p:i for i,p in enumerate(pairs)};rows=[];cols=[];vals=[]
    for col,(i,j) in enumerate(pairs):
        for x,y in [(k,j) for k in np.flatnonzero(J[i]) if k!=j]+[(i,k) for k in np.flatnonzero(J[j]) if k!=i]:
            row=pi[tuple(sorted((x,y)))];rows.append(row);cols.append(col);vals.append(-1 if x<y else 1)
    K=coo_matrix((vals,(rows,cols)),shape=(N,N)).tocsr();assert (K-K.T).nnz==0
    base=np.diag(G)[I]+np.diag(G)[Jj]+2*G[I,Jj]
    ell=np.abs(np.arange(M)[:,None]-np.arange(M)[None,:]); d1=np.sum((W@ell)[I]*W[Jj],axis=1);d2=np.sum((W@(ell**2))[I]*W[Jj],axis=1);contact=np.sum(W[I]*W[Jj],axis=1)
    def obs(z):
        p=abs(z)**2; m=np.bincount(I,weights=p,minlength=n)+np.bincount(Jj,weights=p,minlength=n);cvar=float(p@base-m@G@m);kin=float(2*np.vdot(z,K@z).real);dd=float(p@d1);v=float(p@d2-dd**2);pm=m@W/2
        return dict(energy=kin+cvar,kin=kin,coulomb=cvar,mean=dd,var=v,contact=float(p@contact),mean_over_diameter=dd/(M-1),end_stock=float(pm[0]+pm[-1]),norm=float(p.sum())),m
    e,V=np.linalg.eigh(-J);u,v=V[:,:2].T; z0=u[I]*v[Jj]-u[Jj]*v[I];z0/=np.linalg.norm(z0);o0,_=obs(z0);o0['energy_a0']=o0['kin']
    center=W@np.arange(M);left=center<(M-1)/2;u=np.where(left,J[:,left].sum(1),0.);v=np.where(~left,J[:,~left].sum(1),0.);u/=np.linalg.norm(u);v/=np.linalg.norm(v);zlr=u[I]*v[Jj]-u[Jj]*v[I]
    priv=np.flatnonzero((W[:,M//2]==1)); zc=np.zeros(N);zc[pi[tuple(priv[:2])]]=1;zf=np.zeros(N);zf[pi[tuple(sorted((a,c)))]]=1
    results=[]
    for name,z in [('a0ground',z0),('leftright',zlr),('central',zc),('endpoints',zf)]:
        z=z.copy();prev,m=obs(z); history=[prev['energy']];converged=False; mx=0
        for it in range(120):
            g=G@m; H=2*K+diags(base-2*(g[I]+g[Jj]));eig,vec=eigsh(H,k=1,which='SA',tol=1e-10,v0=z+1e-4*np.cos(np.arange(N)+1));z=vec[:,0];cur,m=obs(z);mx=max(mx,cur['energy']-prev['energy']);history.append(cur['energy'])
            if abs(cur['energy']-prev['energy'])<1e-10:converged=True;break
            prev=cur
        g=G@m;Hz=2*(K@z)+(base-2*(g[I]+g[Jj]))*z;res=np.linalg.norm(Hz-z*(z@Hz));cur.update(start=name,iterations=it+1,converged=converged,stationary_residual=float(res),max_energy_increase=mx);results.append(cur)
    return dict(cells=M,n=n,pair=N,links=len(edges),exact_near=str(en),exact_far=str(ef),exact_gap=str(en-ef),near=float(en),far=float(ef),a0=o0,runs=results)
if __name__=='__main__':
    result=[run(m) for m in [5,9,13]];print(json.dumps(result,indent=2));Path(__file__).with_name('results_v025.json').write_text(json.dumps(result,indent=2))
